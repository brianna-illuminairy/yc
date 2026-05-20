"""Google search demand signals — autocomplete + trends.

Two data sources (both free, no API key):
  1. Google Autocomplete API — what Google suggests when someone types a query.
     Reveals real search intent and long-tail phrasing.
  2. Google Trends (via pytrends) — relative search interest over time.
     Shows which queries have rising vs declining demand.

Writes: data/raw/google_demand.json
        customer_discovery/raw/google_demand.json
"""

import json
import time
from datetime import datetime
from pathlib import Path

import requests

HERE = Path(__file__).parent
OUT_PATH = HERE / "data" / "raw" / "google_demand.json"
CD_OUT = HERE / "customer_discovery" / "raw" / "google_demand.json"

# Seed queries — the phrases a professional/business-owner types into Google
# when trying to figure out how to apply AI to their work
SEED_QUERIES = [
    # Direct application intent
    "how to use AI for my",
    "AI for small business",
    "AI for my business",
    "apply AI to my",
    "AI tools for",
    "best AI course for",
    "learn AI for",
    "AI mentor",
    "AI coach",
    "AI consultant for",
    # Pain-driven searches
    "AI course worth it",
    "AI course waste of",
    "are AI courses worth",
    "AI overwhelm",
    "too many AI tools",
    "which AI tool should I",
    "AI for beginners business",
    # Vertical-specific
    "AI for marketing",
    "AI for real estate",
    "AI for dentist",
    "AI for dental practice",
    "AI for sales",
    "AI for recruiting",
    "AI for small business owner",
    "AI for solopreneur",
    "AI for freelancer",
    "AI for consultant",
    "AI for ecommerce",
    "AI for accounting",
    "AI for law firm",
    # Tool-specific application
    "ChatGPT for my business",
    "Claude AI for business",
    "how to use ChatGPT for",
    "ChatGPT for marketing",
    "ChatGPT for sales",
    "cursor AI for",
    # Mentorship / learning
    "AI mentorship",
    "AI coaching",
    "learn to apply AI",
    "AI training for professionals",
    "personalized AI learning",
    "1 on 1 AI training",
    # Competitor-adjacent
    "coursera AI course review",
    "udemy AI course review",
    "maven AI course",
    "AI bootcamp worth it",
]

# Suffixes to append for deeper long-tail discovery
SUFFIXES = ["", " for", " how", " best", " vs", " review", " worth"]


def google_autocomplete(query):
    """Hit Google's autocomplete API. Returns list of suggestion strings."""
    url = "https://suggestqueries.google.com/complete/search"
    params = {
        "client": "firefox",
        "q": query,
        "hl": "en",
        "gl": "us",
    }
    try:
        r = requests.get(url, params=params, timeout=10)
        if r.status_code != 200:
            return []
        data = r.json()
        if isinstance(data, list) and len(data) >= 2:
            return data[1]
        return []
    except Exception:
        return []


def get_trends_data(keywords_batch):
    """Get Google Trends interest-over-time for a batch of up to 5 keywords."""
    try:
        from pytrends.request import TrendReq
        pytrends = TrendReq(hl="en-US", tz=360)
        pytrends.build_payload(keywords_batch, timeframe="today 3-m", geo="US")
        df = pytrends.interest_over_time()
        if df.empty:
            return {}
        result = {}
        for kw in keywords_batch:
            if kw in df.columns:
                vals = df[kw].tolist()
                result[kw] = {
                    "avg": round(sum(vals) / len(vals), 1) if vals else 0,
                    "latest": vals[-1] if vals else 0,
                    "max": max(vals) if vals else 0,
                    "trend": "rising" if len(vals) >= 4 and vals[-1] > vals[0] else "declining" if len(vals) >= 4 and vals[-1] < vals[0] else "stable",
                }
        return result
    except Exception as e:
        print(f"  ! trends error: {e}")
        return {}


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    CD_OUT.parent.mkdir(parents=True, exist_ok=True)

    all_suggestions = []
    seen = set()

    # --- Pass 1: Autocomplete suggestions ---
    print("=== Google Autocomplete ===")
    for qi, seed in enumerate(SEED_QUERIES, 1):
        for suffix in SUFFIXES:
            query = seed + suffix
            suggestions = google_autocomplete(query)
            new = 0
            for s in suggestions:
                s_lower = s.lower().strip()
                if s_lower in seen:
                    continue
                seen.add(s_lower)
                all_suggestions.append({
                    "source": "google_autocomplete",
                    "seed_query": seed,
                    "suffix": suffix.strip(),
                    "suggestion": s,
                })
                new += 1
            time.sleep(0.3)
        if qi % 5 == 0:
            print(f"  [{qi}/{len(SEED_QUERIES)}] {len(all_suggestions)} unique suggestions so far")

    print(f"\nTotal unique autocomplete suggestions: {len(all_suggestions)}")

    # --- Pass 2: Google Trends for top seed queries ---
    print("\n=== Google Trends (relative interest) ===")
    trends_queries = [
        "AI for small business",
        "AI course",
        "AI mentor",
        "AI tools for marketing",
        "how to use ChatGPT",
    ]
    trends_queries_2 = [
        "AI for real estate",
        "AI for dentist",
        "AI for recruiting",
        "AI coaching",
        "learn AI",
    ]
    trends_queries_3 = [
        "AI consulting",
        "AI for sales",
        "AI bootcamp",
        "AI overwhelm",
        "apply AI",
    ]
    trends_queries_4 = [
        "coursera AI",
        "udemy AI",
        "AI mentorship",
        "personalized AI",
        "AI training",
    ]

    all_trends = {}
    for batch in [trends_queries, trends_queries_2, trends_queries_3, trends_queries_4]:
        print(f"  Querying: {batch}")
        result = get_trends_data(batch)
        all_trends.update(result)
        time.sleep(2)

    trends_items = []
    for kw, data in sorted(all_trends.items(), key=lambda x: -x[1].get("avg", 0)):
        trends_items.append({
            "source": "google_trends",
            "keyword": kw,
            **data,
        })
        print(f"  {kw:30s}  avg={data['avg']:>5}  latest={data['latest']:>3}  trend={data['trend']}")

    # --- Combine and save ---
    output = {
        "generated_at": datetime.now().isoformat(),
        "autocomplete_count": len(all_suggestions),
        "trends_count": len(trends_items),
        "autocomplete": all_suggestions,
        "trends": trends_items,
    }

    for path in [OUT_PATH, CD_OUT]:
        with open(path, "w") as f:
            json.dump(output, f, indent=2)

    print(f"\nWrote {len(all_suggestions)} suggestions + {len(trends_items)} trend signals to {OUT_PATH}")

    # --- Quick analysis: most common words in suggestions ---
    print("\n=== Top words in autocomplete suggestions ===")
    from collections import Counter
    words = Counter()
    for s in all_suggestions:
        for w in s["suggestion"].lower().split():
            if len(w) > 3 and w not in ("that", "this", "with", "from", "your", "what", "they", "have", "been", "into", "will", "does", "should"):
                words[w] += 1
    for w, c in words.most_common(30):
        print(f"  {w:20s} {c:>4}")


if __name__ == "__main__":
    main()
