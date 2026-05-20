"""Udemy AI-course scraper via Firecrawl.

Two-step:
  1. Firecrawl-scrape Udemy search pages for AI-application-focused queries
     (Claude, Cursor, vibecoding, ChatGPT-for-business, etc.).
  2. From the search markdown, extract course detail-page URLs and Firecrawl those
     to capture the embedded reviews block.

Bias toward courses business owners / professionals would actually start with —
not technical ML/CS coursework.

Reads:  FIRECRAWL_API_KEY from .env
Writes: data/raw/udemy.json
"""

import json
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

HERE = Path(__file__).parent
load_dotenv(HERE / ".env", override=True)

FIRECRAWL_KEY = os.environ.get("FIRECRAWL_API_KEY", "").strip()
if not FIRECRAWL_KEY:
    print("ERROR: FIRECRAWL_API_KEY not set in .env", file=sys.stderr)
    sys.exit(1)

OUT_PATH = HERE / "data" / "raw" / "udemy.json"

# Queries chosen to surface the tools/topics a non-technical professional or
# business owner would actually search for when learning to apply AI.
SEARCH_QUERIES = [
    "claude ai",
    "cursor ai",
    "vibecoding",
    "vibe coding",
    "chatgpt for business",
    "ai for entrepreneurs",
    "ai for small business",
    "ai for marketing",
    "ai lead generation",
    "ai automation business",
    "ai for solopreneurs",
]

COURSES_PER_QUERY = 4    # detail pages per search query
RATE_SECONDS = 2


def firecrawl_scrape(url, wait_for_ms=2500):
    r = requests.post(
        "https://api.firecrawl.dev/v1/scrape",
        headers={
            "Authorization": f"Bearer {FIRECRAWL_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "url": url,
            "formats": ["markdown"],
            "onlyMainContent": True,
            "waitFor": wait_for_ms,
        },
        timeout=180,
    )
    if r.status_code != 200:
        return None, f"status {r.status_code}: {r.text[:300]}"
    return r.json().get("data", {}).get("markdown", ""), None


COURSE_URL_RE = re.compile(r"https?://(?:www\.)?udemy\.com/course/([a-z0-9\-]+)/?")


def extract_course_urls(markdown):
    """Extract unique Udemy course URLs from search-page markdown."""
    seen = set()
    out = []
    for m in COURSE_URL_RE.finditer(markdown):
        slug = m.group(1)
        if slug in seen:
            continue
        seen.add(slug)
        out.append(f"https://www.udemy.com/course/{slug}/")
    return out


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    pages_used = 0
    out = []

    for qi, query in enumerate(SEARCH_QUERIES, 1):
        # most-reviewed sort biases toward courses with bigger samples
        search_url = (
            f"https://www.udemy.com/courses/search/?q={query.replace(' ', '+')}"
            "&sort=most-reviewed"
        )
        print(f"[{qi}/{len(SEARCH_QUERIES)}] search: {query}")
        md, err = firecrawl_scrape(search_url)
        pages_used += 1
        if err:
            print(f"  ! search {err}")
            continue

        course_urls = extract_course_urls(md)[:COURSES_PER_QUERY]
        print(f"  found {len(course_urls)} unique courses")

        for cu in course_urls:
            time.sleep(RATE_SECONDS)
            print(f"  → {cu}")
            detail_md, err = firecrawl_scrape(cu, wait_for_ms=3000)
            pages_used += 1
            if err:
                print(f"    ! {err}")
                continue
            out.append({
                "source": "udemy",
                "query": query,
                "url": cu,
                "title": cu.rstrip("/").split("/")[-1].replace("-", " "),
                "markdown": detail_md,
                "length": len(detail_md),
            })
            print(f"    ✓ {len(detail_md)} chars")

        time.sleep(RATE_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {len(out)} Udemy course pages to {OUT_PATH}  ({pages_used} Firecrawl pages used)")


if __name__ == "__main__":
    main()
