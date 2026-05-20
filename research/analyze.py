"""Analyze each scraped post with Claude. Extract profession, pain, fear, hope,
failed alternatives, and the gold quote.

Reads:  data/raw/*.json
Writes: data/enriched/*.json
"""

import json
import os
import sys
import time
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

from config import ANALYZER_MAX_TOKENS, ANALYZER_MODEL

# Load API keys from research/.env into the environment.
load_dotenv(Path(__file__).parent / ".env", override=True)

HERE = Path(__file__).parent
RAW_DIR = HERE / "data" / "raw"
ENRICHED_DIR = HERE / "data" / "enriched"

SYSTEM = """You analyze a social media post to find evidence of professionals or small-business owners struggling to apply AI to their work. Be skeptical. Many posts are irrelevant — say so honestly. Reply with JSON only. No prose."""

USER_TEMPLATE = """Analyze this post.

Title: {title}
Body:  {body}

Reply with a JSON object exactly matching this schema:
{{
  "is_relevant": true | false,
  "relevance_reason": "one short sentence",
  "profession": "specific job title or business type" | null,
  "business_size": "solo" | "small_team" | "owner_smb" | "employee_midmarket" | "employee_enterprise" | null,
  "vertical": "dental, legal, ecom, agency, saas, marketing, sales, real-estate, accounting, trades, healthcare, finance, other" | null,
  "pain": "in their own words, what's frustrating them" | null,
  "fear": "what they're afraid of" | null,
  "hope": "what they wish they had" | null,
  "tried_and_failed": ["specific alternatives they tried"],
  "gold_quote": "single best verbatim line from the post" | null,
  "icp_tags": ["short tags"]
}}

Rules:
- If post is not about applying AI / learning AI / being stuck on AI — return is_relevant: false.
- gold_quote must be a verbatim substring of the post, not paraphrased.
- profession should be specific (e.g. "dental practice owner" not "business owner") when possible.
- Respond with ONLY the JSON object. No preamble.
"""


def load_client():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ERROR: set ANTHROPIC_API_KEY env var.", file=sys.stderr)
        sys.exit(1)
    return Anthropic()


def analyze_one(client, post):
    title = (post.get("title") or "").strip()
    body = (post.get("text") or "").strip()
    if not title and not body:
        return {"is_relevant": False, "relevance_reason": "empty post"}
    # truncate body to keep token cost predictable
    body = body[:4000]

    msg = client.messages.create(
        model=ANALYZER_MODEL,
        max_tokens=ANALYZER_MAX_TOKENS,
        system=SYSTEM,
        messages=[{"role": "user", "content": USER_TEMPLATE.format(title=title, body=body)}],
    )
    text = msg.content[0].text.strip()
    # tolerate fenced JSON
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:].lstrip()
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        return {"is_relevant": False, "relevance_reason": f"parse error: {e}", "_raw": text[:200]}


def process(source_name):
    raw_path = RAW_DIR / f"{source_name}.json"
    out_path = ENRICHED_DIR / f"{source_name}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if not raw_path.exists():
        print(f"skip {source_name}: {raw_path} not found")
        return

    with open(raw_path) as f:
        posts = json.load(f)

    client = load_client()
    enriched = []
    for i, p in enumerate(posts, 1):
        try:
            result = analyze_one(client, p)
        except Exception as e:
            result = {"is_relevant": False, "relevance_reason": f"api error: {e}"}
        enriched.append({**p, "analysis": result})
        if i % 10 == 0:
            print(f"  [{source_name}] {i}/{len(posts)}")
        # small jitter to avoid hammering
        time.sleep(0.3)

    with open(out_path, "w") as f:
        json.dump(enriched, f, indent=2)
    print(f"wrote {out_path} ({len(enriched)} analyzed)")


def main():
    for source in ("reddit", "hn", "reddit_courses", "reddit_brianna_flagged",
                    "reddit_targeted", "reddit_coursera", "youtube", "coursera"):
        process(source)


if __name__ == "__main__":
    main()
