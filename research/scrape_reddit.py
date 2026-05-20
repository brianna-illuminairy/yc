"""Scrape Reddit search results across configured subreddits + queries.

Uses Reddit's public JSON endpoints (append .json to any URL). No auth required,
but we send a real User-Agent and sleep between requests to stay polite.

Outputs: data/raw/reddit.json
"""

import json
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from config import (
    LIMIT_PER_QUERY,
    LOOKBACK_DAYS,
    RATE_LIMIT_SECONDS,
    SEARCH_QUERIES,
    SORT,
    SUBREDDITS,
    TIME_FILTER,
    USER_AGENT,
)

HERE = Path(__file__).parent
OUT_PATH = HERE / "data" / "raw" / "reddit.json"

CUTOFF_TS = (datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)).timestamp()


def search_subreddit(sub, query):
    """One Reddit search call. Returns list of post dicts."""
    url = f"https://www.reddit.com/r/{sub}/search.json"
    params = {
        "q": query,
        "restrict_sr": "on",
        "sort": SORT,
        "limit": LIMIT_PER_QUERY,
        "t": TIME_FILTER,
    }
    headers = {"User-Agent": USER_AGENT}
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, headers=headers, timeout=20)
            if r.status_code == 429:
                backoff = 30 * (attempt + 1)
                print(f"  · 429 on {sub}/{query!r}, sleeping {backoff}s (attempt {attempt + 1}/3)")
                time.sleep(backoff)
                continue
            r.raise_for_status()
            break
        except requests.RequestException as e:
            print(f"  ! {sub}/{query!r}: {e}")
            return []
    else:
        print(f"  ! {sub}/{query!r}: gave up after 3 attempts of 429")
        return []

    data = r.json().get("data", {}).get("children", [])
    posts = []
    for item in data:
        d = item.get("data", {})
        created = d.get("created_utc") or 0
        if created < CUTOFF_TS:
            continue  # older than LOOKBACK_DAYS — drop
        posts.append(
            {
                "source": "reddit",
                "subreddit": sub,
                "query": query,
                "id": d.get("id"),
                "title": d.get("title", ""),
                "text": d.get("selftext", ""),
                "url": f"https://reddit.com{d.get('permalink', '')}",
                "score": d.get("score", 0),
                "num_comments": d.get("num_comments", 0),
                "created_utc": created,
                "created_iso": datetime.fromtimestamp(created, tz=timezone.utc).isoformat() if created else None,
                "author": d.get("author"),
            }
        )
    return posts


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    all_posts = []
    seen_ids = set()

    # resume support — if reddit.json already exists, load it and skip combos we already harvested.
    if OUT_PATH.exists():
        with open(OUT_PATH) as f:
            all_posts = json.load(f)
        for p in all_posts:
            seen_ids.add(p.get("id"))
        print(f"resuming with {len(all_posts)} existing posts loaded")

    total_pairs = len(SUBREDDITS) * len(SEARCH_QUERIES)
    pair_n = 0
    SAVE_EVERY = 50  # write to disk every N combos

    for sub in SUBREDDITS:
        for query in SEARCH_QUERIES:
            pair_n += 1
            posts = search_subreddit(sub, query)
            new = 0
            for p in posts:
                if p["id"] and p["id"] not in seen_ids:
                    seen_ids.add(p["id"])
                    all_posts.append(p)
                    new += 1
            print(f"[{pair_n}/{total_pairs}] r/{sub} · {query!r} → {len(posts)} ({new} new)")
            if pair_n % SAVE_EVERY == 0:
                with open(OUT_PATH, "w") as f:
                    json.dump(all_posts, f, indent=2)
                print(f"  · checkpoint: {len(all_posts)} posts saved")
            time.sleep(RATE_LIMIT_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(all_posts, f, indent=2)

    print(f"\nWrote {len(all_posts)} unique posts to {OUT_PATH}")


if __name__ == "__main__":
    main()
