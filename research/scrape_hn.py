"""Scrape Hacker News via Algolia search API. No auth, no rate limit headaches.

Outputs: data/raw/hn.json
"""

import json
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from config import HN_QUERIES, LIMIT_PER_QUERY, LOOKBACK_DAYS, RATE_LIMIT_SECONDS

HERE = Path(__file__).parent
OUT_PATH = HERE / "data" / "raw" / "hn.json"

CUTOFF_TS = int((datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)).timestamp())


def search_hn(query, hits=None):
    """One HN Algolia search call. Returns list of hit dicts within LOOKBACK_DAYS."""
    url = "https://hn.algolia.com/api/v1/search_by_date"  # date-sorted endpoint
    params = {
        "query": query,
        "hitsPerPage": hits or LIMIT_PER_QUERY,
        "tags": "(story,comment)",
        "numericFilters": f"created_at_i>{CUTOFF_TS}",
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
    except requests.RequestException as e:
        print(f"  ! {query!r}: {e}")
        return []

    out = []
    for h in r.json().get("hits", []):
        title = h.get("title") or h.get("story_title") or ""
        text = h.get("story_text") or h.get("comment_text") or ""
        out.append(
            {
                "source": "hn",
                "query": query,
                "id": h.get("objectID"),
                "title": title,
                "text": text,
                "url": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "score": h.get("points") or 0,
                "num_comments": h.get("num_comments") or 0,
                "created_utc": None,
                "created_at": h.get("created_at"),
                "author": h.get("author"),
            }
        )
    return out


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    all_posts = []
    seen = set()
    for n, q in enumerate(HN_QUERIES, 1):
        hits = search_hn(q)
        new = 0
        for h in hits:
            if h["id"] and h["id"] not in seen:
                seen.add(h["id"])
                all_posts.append(h)
                new += 1
        print(f"[{n}/{len(HN_QUERIES)}] HN · {q!r} → {len(hits)} ({new} new)")
        time.sleep(RATE_LIMIT_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(all_posts, f, indent=2)
    print(f"\nWrote {len(all_posts)} unique posts to {OUT_PATH}")


if __name__ == "__main__":
    main()
