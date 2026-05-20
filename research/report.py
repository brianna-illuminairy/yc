"""Aggregate enriched posts into a frequency-mapped customer voice markdown report.

Reads:  data/enriched/*.json
Writes: reports/customer_voice_YYYY-MM-DD.md
"""

import datetime
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ENRICHED_DIR = HERE / "data" / "enriched"
REPORTS_DIR = HERE / "reports"


def load_relevant():
    posts = []
    for fp in ENRICHED_DIR.glob("*.json"):
        with open(fp) as f:
            posts.extend(json.load(f))
    return [p for p in posts if p.get("analysis", {}).get("is_relevant")]


def top_n(counter, n=15):
    return counter.most_common(n)


def main():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    relevant = load_relevant()
    today = datetime.date.today().isoformat()
    out_path = REPORTS_DIR / f"customer_voice_{today}.md"

    if not relevant:
        out_path.write_text("# Customer Voice — no relevant posts found\n")
        print(f"wrote empty report to {out_path}")
        return

    professions = Counter()
    verticals = Counter()
    sizes = Counter()
    pains = Counter()
    fears = Counter()
    hopes = Counter()
    failed = Counter()
    icp_tags = Counter()

    quotes = []  # (vertical, profession, quote, url, source)

    for p in relevant:
        a = p.get("analysis", {})
        if a.get("profession"):
            professions[a["profession"]] += 1
        if a.get("vertical"):
            verticals[a["vertical"]] += 1
        if a.get("business_size"):
            sizes[a["business_size"]] += 1
        if a.get("pain"):
            pains[a["pain"]] += 1
        if a.get("fear"):
            fears[a["fear"]] += 1
        if a.get("hope"):
            hopes[a["hope"]] += 1
        for alt in a.get("tried_and_failed") or []:
            failed[alt] += 1
        for tag in a.get("icp_tags") or []:
            icp_tags[tag] += 1
        if a.get("gold_quote"):
            quotes.append(
                (
                    a.get("vertical") or "?",
                    a.get("profession") or "?",
                    a["gold_quote"].strip(),
                    p.get("url", ""),
                    p.get("source", "?"),
                )
            )

    def write_counter_section(f, title, counter, n=15):
        f.write(f"## {title}\n\n")
        for k, v in top_n(counter, n):
            f.write(f"- **{v}** — {k}\n")
        f.write("\n")

    with open(out_path, "w") as f:
        f.write(f"# Customer Voice Report — {today}\n\n")
        f.write(f"**Sample:** {len(relevant)} relevant posts across {len({p.get('source') for p in relevant})} sources.\n\n")
        f.write("---\n\n")

        write_counter_section(f, "Top verticals", verticals)
        write_counter_section(f, "Top professions (specific)", professions, n=20)
        write_counter_section(f, "Business size distribution", sizes)
        write_counter_section(f, "Pain themes (top)", pains, n=20)
        write_counter_section(f, "Fears (top)", fears)
        write_counter_section(f, "Hopes / desired outcomes (top)", hopes)
        write_counter_section(f, "Tried-and-failed alternatives", failed, n=25)
        write_counter_section(f, "ICP tags (raw)", icp_tags, n=25)

        f.write("---\n\n## Verbatim gold quotes\n\n")
        for vertical, prof, quote, url, source in quotes[:60]:
            f.write(f"> \"{quote}\"\n")
            f.write(f"— *{prof}* · {vertical} · [{source}]({url})\n\n")

    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
