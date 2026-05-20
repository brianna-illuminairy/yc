"""Local analysis engine — keyword/pattern extraction + frequency counting.

No external API needed. Reads all raw JSON files, extracts:
  - Pain signals (frustration, waste, overwhelm, failure)
  - Fear signals (falling behind, obsolete, scam)
  - Hope signals (wanting to apply, looking for guidance)
  - Alternatives tried (courses, tools, consultants)
  - Profession/vertical mentions
  - Gold quotes (high-signal sentences with pain/hope)

Writes: customer_discovery/enriched/analysis.json
        customer_discovery/reports/customer_voice_YYYY-MM-DD.md
"""

import json
import re
import os
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
RAW_DIR = HERE / "customer_discovery" / "raw"
OUT_ENRICHED = HERE / "customer_discovery" / "enriched"
OUT_REPORTS = HERE / "customer_discovery" / "reports"

# --- Signal patterns ---

PAIN_PATTERNS = {
    "courses_go_stale": r"(?:outdated|stale|old|behind|not updated|out of date|obsolete course|already changed)",
    "cant_apply": r"(?:can.?t apply|couldn.?t apply|don.?t know how to apply|no idea how to use|didn.?t help me apply|theoretical|too academic|not practical)",
    "overwhelm": r"(?:overwhelm|too many|don.?t know where to start|information overload|confused|paralyz|analysis paralysis|drowning in)",
    "waste_money": r"(?:waste.{0,10}money|waste.{0,10}time|not worth|refund|regret|scam|rip.?off|overpriced|money.{0,5}back|threw.{0,10}away)",
    "generic_content": r"(?:generic|one.?size|not personalized|cookie.?cutter|everyone gets the same|surface.?level|too basic|too broad|shallow)",
    "no_accountability": r"(?:no accountability|no follow.?up|no support|on your own|alone|no one to ask|no feedback|stuck|abandoned)",
    "outdated_quickly": r"(?:already outdated|changed since|tools changed|UI changed|different now|no longer works|deprecated)",
    "imposter_syndrome": r"(?:imposter|behind|falling behind|left behind|replaced|fear.{0,10}replac|worried.{0,10}job|anxious about ai)",
    "too_technical": r"(?:too technical|over my head|programming|coding required|need to code|developer background|math heavy|prerequisite)",
    "guru_skepticism": r"(?:guru|fake|influencer|selling a dream|making money off|course creator|not actually|fraud|snake.?oil)",
}

HOPE_PATTERNS = {
    "want_to_apply_ai": r"(?:want.{0,10}apply ai|looking.{0,10}learn ai|how.{0,10}use ai|get started.{0,10}ai|learn.{0,10}ai.{0,10}business)",
    "want_mentorship": r"(?:mentor|coach|guide|someone.{0,10}show me|hand.?hold|tutor|1.?on.?1|one.?on.?one|personali[sz]ed)",
    "want_practical": r"(?:practical|hands.?on|real.?world|actionable|specific to my|applied|use case|implement)",
    "want_accountability": r"(?:accountab|follow.?through|structured|disciplin|roadmap|plan|step.?by.?step|path|curriculum)",
    "want_current": r"(?:up.?to.?date|current|latest|2024|2025|cutting.?edge|state of the art|new|recent)",
}

FEAR_PATTERNS = {
    "falling_behind": r"(?:falling behind|left behind|everyone.{0,5}using|competitors.{0,5}using|miss.{0,5}out|fomo|too late)",
    "job_replacement": r"(?:replac.{0,10}(?:me|job|role|position)|automat.{0,10}(?:my|job)|obsolete|irrelevant|laid off.{0,10}ai)",
    "wasting_money": r"(?:another.{0,10}waste|keep paying|subscription.{0,10}never|paid.{0,10}never finished|don.?t want.{0,10}waste)",
    "scam_fear": r"(?:scam|too good|is it legit|sounds fake|money grab|cash grab|grift)",
}

ALTERNATIVES = {
    "coursera": r"(?:coursera)",
    "udemy": r"(?:udemy)",
    "youtube": r"(?:youtube|yt)",
    "chatgpt_direct": r"(?:chatgpt|chat\s?gpt|openai)",
    "claude_direct": r"(?:claude|anthropic)",
    "cursor": r"(?:cursor)",
    "maven": r"(?:maven)",
    "mentorcruise": r"(?:mentorcruise|mentor\s?cruise)",
    "upwork_fiverr": r"(?:upwork|fiverr|freelanc)",
    "cohort_course": r"(?:cohort|bootcamp|boot\s?camp)",
    "deeplearning_ai": r"(?:deeplearning\.?ai|andrew ng|deep learning specialization)",
    "linkedin_learning": r"(?:linkedin learning|lynda)",
    "reforge": r"(?:reforge)",
    "edx": r"(?:edx|ed\.?x)",
    "growthmentor": r"(?:growthmentor|growth mentor)",
    "adplist": r"(?:adplist|adp\s?list)",
    "google_cert": r"(?:google.{0,5}cert|google.{0,5}course|google ai essentials)",
    "books": r"(?:book|textbook|reading)",
    "podcast": r"(?:podcast|listen)",
    "blog_article": r"(?:blog|article|medium|substack)",
}

VERTICALS = {
    "real_estate": r"(?:real\s?estate|realtor|broker|property|wholesale|listing agent|commercial real estate|CRE)",
    "dental": r"(?:dent(?:al|ist)|practice|hygien|oral)",
    "marketing": r"(?:market(?:ing|er)|digital market|content market|SEO|PPC|social media|ads|advertising|agency)",
    "sales": r"(?:sales|selling|B2B|cold.?(?:call|email|outreach)|prospecting|lead.?gen|pipeline|SDR|BDR|AE|account exec)",
    "small_business": r"(?:small business|SMB|solopreneur|solo.?preneur|entrepreneur|own.{0,5}business|my business|startup|founder)",
    "recruiting": r"(?:recruit|hiring|talent|HR|staffing|headhunt)",
    "legal": r"(?:law(?:yer|firm)?|attorney|legal|paralegal)",
    "healthcare": r"(?:health|medical|doctor|physician|clinic|patient|nurse|therap)",
    "ecommerce": r"(?:ecommerce|e.?commerce|shopify|etsy|amazon seller|online store|dropship)",
    "saas": r"(?:saas|software|tech startup|app)",
    "consulting": r"(?:consult(?:ant|ing)|advisor|freelance|independent)",
    "education": r"(?:educat|teacher|professor|university|school|academ|student|PhD|learning)",
    "finance": r"(?:financ|CPA|account(?:ant|ing)|bookkeep|tax)",
    "construction": r"(?:construct|HVAC|plumb|contractor|trade)",
}


def get_text(item):
    """Extract searchable text from any raw item."""
    parts = []
    for key in ["text", "selftext", "title", "markdown", "body"]:
        v = item.get(key, "")
        if v:
            parts.append(v)
    return " ".join(parts)


def get_url(item):
    """Extract the source URL."""
    return item.get("url", "")


def get_id(item):
    return item.get("id", item.get("post_id", item.get("url", "")))


def extract_sentences(text, pattern, window=300):
    """Extract sentences/fragments around pattern matches."""
    matches = []
    for m in re.finditer(pattern, text, re.IGNORECASE):
        start = max(0, m.start() - window)
        end = min(len(text), m.end() + window)
        fragment = text[start:end].strip()
        fragment = re.sub(r'\s+', ' ', fragment)
        if len(fragment) > 50:
            matches.append(fragment)
    return matches


def score_post(text):
    """Score a post by how many pain/hope/fear signals it contains."""
    score = 0
    for patterns in [PAIN_PATTERNS, HOPE_PATTERNS, FEAR_PATTERNS]:
        for p in patterns.values():
            if re.search(p, text, re.IGNORECASE):
                score += 1
    return score


def main():
    OUT_ENRICHED.mkdir(parents=True, exist_ok=True)
    OUT_REPORTS.mkdir(parents=True, exist_ok=True)

    # Load all raw data
    all_items = []
    for f in sorted(RAW_DIR.iterdir()):
        if not f.name.endswith(".json"):
            continue
        data = json.load(open(f))
        if isinstance(data, list):
            for item in data:
                item["_file"] = f.name
                all_items.append(item)
    print(f"Loaded {len(all_items)} items from {len(list(RAW_DIR.glob('*.json')))} files")

    # Analyze each item
    pain_counter = Counter()
    hope_counter = Counter()
    fear_counter = Counter()
    alt_counter = Counter()
    vertical_counter = Counter()
    source_counter = Counter()

    gold_quotes = []
    enriched = []

    for item in all_items:
        text = get_text(item)
        if not text or len(text) < 30:
            continue

        url = get_url(item)
        source = item.get("source", item.get("_file", "unknown"))
        source_counter[source] += 1

        text_lower = text.lower()

        # Match patterns
        pains = []
        for name, pat in PAIN_PATTERNS.items():
            if re.search(pat, text_lower):
                pains.append(name)
                pain_counter[name] += 1

        hopes = []
        for name, pat in HOPE_PATTERNS.items():
            if re.search(pat, text_lower):
                hopes.append(name)
                hope_counter[name] += 1

        fears = []
        for name, pat in FEAR_PATTERNS.items():
            if re.search(pat, text_lower):
                fears.append(name)
                fear_counter[name] += 1

        alts = []
        for name, pat in ALTERNATIVES.items():
            if re.search(pat, text_lower):
                alts.append(name)
                alt_counter[name] += 1

        verts = []
        for name, pat in VERTICALS.items():
            if re.search(pat, text_lower):
                verts.append(name)
                vertical_counter[name] += 1

        sig_score = len(pains) + len(hopes) + len(fears)

        enriched_item = {
            "source": source,
            "url": url,
            "title": item.get("title", ""),
            "pains": pains,
            "hopes": hopes,
            "fears": fears,
            "alternatives_mentioned": alts,
            "verticals": verts,
            "signal_score": sig_score,
            "text_length": len(text),
        }
        enriched.append(enriched_item)

        # Gold quote extraction: high-signal posts get their best fragments pulled
        if sig_score >= 3:
            for cat_name, patterns in [("pain", PAIN_PATTERNS), ("hope", HOPE_PATTERNS), ("fear", FEAR_PATTERNS)]:
                for pname, pat in patterns.items():
                    fragments = extract_sentences(text, pat, window=200)
                    for frag in fragments[:2]:
                        gold_quotes.append({
                            "category": cat_name,
                            "signal": pname,
                            "quote": frag,
                            "url": url,
                            "source": source,
                            "title": item.get("title", ""),
                            "signal_score": sig_score,
                        })

    # Sort gold quotes by signal score
    gold_quotes.sort(key=lambda x: -x["signal_score"])

    # Save enriched data
    with open(OUT_ENRICHED / "analysis.json", "w") as f:
        json.dump(enriched, f, indent=2)

    with open(OUT_ENRICHED / "gold_quotes.json", "w") as f:
        json.dump(gold_quotes, f, indent=2)

    print(f"\nEnriched {len(enriched)} items, extracted {len(gold_quotes)} gold quote fragments")

    # --- Generate report ---
    today = datetime.now().strftime("%Y-%m-%d")
    report_lines = []
    report_lines.append(f"# Customer Voice Report — {today}")
    report_lines.append(f"\n**Sources:** {len(all_items)} items across {len(source_counter)} source types")
    report_lines.append(f"**Items with signal (score >= 1):** {sum(1 for e in enriched if e['signal_score'] >= 1)}")
    report_lines.append(f"**High-signal items (score >= 3):** {sum(1 for e in enriched if e['signal_score'] >= 3)}")
    report_lines.append(f"**Gold quotes extracted:** {len(gold_quotes)}")

    report_lines.append("\n---\n")
    report_lines.append("## Source Breakdown\n")
    for src, cnt in source_counter.most_common():
        report_lines.append(f"- **{src}**: {cnt}")

    report_lines.append("\n---\n")
    report_lines.append("## Pain Frequency\n")
    report_lines.append("| Pain Signal | Count |")
    report_lines.append("|---|---|")
    for name, cnt in pain_counter.most_common():
        label = name.replace("_", " ").title()
        report_lines.append(f"| {label} | {cnt} |")

    report_lines.append("\n## Hope Frequency\n")
    report_lines.append("| Hope Signal | Count |")
    report_lines.append("|---|---|")
    for name, cnt in hope_counter.most_common():
        label = name.replace("_", " ").title()
        report_lines.append(f"| {label} | {cnt} |")

    report_lines.append("\n## Fear Frequency\n")
    report_lines.append("| Fear Signal | Count |")
    report_lines.append("|---|---|")
    for name, cnt in fear_counter.most_common():
        label = name.replace("_", " ").title()
        report_lines.append(f"| {label} | {cnt} |")

    report_lines.append("\n---\n")
    report_lines.append("## Alternatives Mentioned\n")
    report_lines.append("| Alternative | Mentions |")
    report_lines.append("|---|---|")
    for name, cnt in alt_counter.most_common():
        label = name.replace("_", " ").title()
        report_lines.append(f"| {label} | {cnt} |")

    report_lines.append("\n---\n")
    report_lines.append("## Vertical / Profession Frequency\n")
    report_lines.append("| Vertical | Mentions |")
    report_lines.append("|---|---|")
    for name, cnt in vertical_counter.most_common():
        label = name.replace("_", " ").title()
        report_lines.append(f"| {label} | {cnt} |")

    report_lines.append("\n---\n")
    report_lines.append("## Top Gold Quotes (by signal density)\n")
    seen_quotes = set()
    quote_count = 0
    for gq in gold_quotes:
        if quote_count >= 80:
            break
        short = gq["quote"][:100]
        if short in seen_quotes:
            continue
        seen_quotes.add(short)
        cat = gq["category"].upper()
        sig = gq["signal"].replace("_", " ").title()
        title = gq["title"][:80] if gq["title"] else ""
        url = gq["url"]
        q = gq["quote"].replace("\n", " ").strip()
        if len(q) > 500:
            q = q[:500] + "..."

        report_lines.append(f"\n### [{cat}] {sig}")
        if title:
            report_lines.append(f"**Thread:** {title}")
        report_lines.append(f"**Source:** [{url}]({url})")
        report_lines.append(f"\n> {q}\n")
        quote_count += 1

    report_path = OUT_REPORTS / f"customer_voice_{today}.md"
    with open(report_path, "w") as f:
        f.write("\n".join(report_lines))

    print(f"Report written to {report_path}")
    print(f"\n=== Quick stats ===")
    print(f"Top pains: {', '.join(f'{n}({c})' for n, c in pain_counter.most_common(5))}")
    print(f"Top hopes: {', '.join(f'{n}({c})' for n, c in hope_counter.most_common(5))}")
    print(f"Top fears: {', '.join(f'{n}({c})' for n, c in fear_counter.most_common(5))}")
    print(f"Top verticals: {', '.join(f'{n}({c})' for n, c in vertical_counter.most_common(5))}")
    print(f"Top alternatives: {', '.join(f'{n}({c})' for n, c in alt_counter.most_common(5))}")


if __name__ == "__main__":
    main()
