"""Course-platform-focused supplementary scrape.

Reuses scrape_reddit.search_subreddit() but targets:
  - COURSE_SUBREDDITS × all queries (HORIZONTAL+VERTICAL+COURSE_QUERIES)
  - all HORIZONTAL+VERTICAL subs × COURSE_QUERIES (specifically the platform-named queries)

Writes to data/raw/reddit_courses.json (separate file so we can audit signal source).
"""

import json
import time
from pathlib import Path

from config import (
    COURSE_QUERIES,
    COURSE_SUBREDDITS,
    HORIZONTAL_SUBREDDITS,
    RATE_LIMIT_SECONDS,
    SEARCH_QUERIES,
    VERTICAL_SUBREDDITS,
)
from scrape_reddit import search_subreddit

HERE = Path(__file__).parent
OUT_PATH = HERE / "data" / "raw" / "reddit_courses.json"


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    posts = []

    # Course-platform subreddits × course-platform-named queries.
    # Main scrape already covers general subs with general AI-complaint queries.
    # This pass uniquely captures r/Udemy, r/coursera, r/edX etc. — which main scrape misses entirely.
    combos = [(s, q) for s in COURSE_SUBREDDITS for q in COURSE_QUERIES]

    print(f"Total combos: {len(combos)} (course-sub × course-q)")

    for i, (sub, query) in enumerate(combos, 1):
        results = search_subreddit(sub, query)
        new = 0
        for p in results:
            if p["id"] and p["id"] not in seen:
                seen.add(p["id"])
                posts.append(p)
                new += 1
        print(f"[{i}/{len(combos)}] r/{sub} · {query!r} → {len(results)} ({new} new)")
        time.sleep(RATE_LIMIT_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(posts, f, indent=2)
    print(f"\nWrote {len(posts)} unique course-related posts to {OUT_PATH}")


if __name__ == "__main__":
    main()
