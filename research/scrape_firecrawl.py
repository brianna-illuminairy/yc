"""Firecrawl-based scraping for sites blocked by direct HTTPS.

Targets Trustpilot review pages for AI courses, freelance marketplaces, mentor marketplaces,
and guru-course platforms. Firecrawl handles the anti-bot layer.

Reads:  FIRECRAWL_API_KEY from .env
Writes: data/raw/firecrawl_trustpilot.json
"""

import json
import os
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

OUT_PATH = HERE / "data" / "raw" / "firecrawl_trustpilot.json"

# Trustpilot review URLs we want — 1-3 star filter to bias toward negative voice.
# We scrape multiple pages per target to capture more reviews.
TRUSTPILOT_BASE = [
    # Static courses
    ("coursera.org", "static-course"),
    ("udemy.com", "static-course"),
    ("edx.org", "static-course"),
    ("cxl.com", "static-course"),
    # Mentor marketplaces
    ("mentorcruise.com", "mentor-marketplace"),
    ("growthmentor.io", "mentor-marketplace"),
    # Freelancer marketplaces
    ("toptal.com", "freelancer-marketplace"),
    ("upwork.com", "freelancer-marketplace"),
    # Guru / AI-agency courses
    ("aaaaccelerator.com", "guru-course"),
    # Cohort
    ("maven.com", "cohort"),
    # Subscription tutorials
    ("reforge.com", "subscription"),
    # Generic
    ("skool.com", "guru-community"),
]

PAGES_PER_TARGET = 3  # pages 1, 2, 3 of low-star reviews


def scrape(url):
    """Single Firecrawl /v1/scrape call. Returns markdown string."""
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
            "waitFor": 1500,
        },
        timeout=120,
    )
    if r.status_code != 200:
        return None, f"status {r.status_code}: {r.text[:200]}"
    data = r.json().get("data", {})
    return data.get("markdown", ""), None


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out = []
    pages_used = 0

    for domain, category in TRUSTPILOT_BASE:
        for page in range(1, PAGES_PER_TARGET + 1):
            # stars=1,2,3 = only low-star reviews
            page_qs = f"&page={page}" if page > 1 else ""
            url = f"https://www.trustpilot.com/review/{domain}?stars=1&stars=2&stars=3{page_qs}"
            print(f"→ {domain} page {page} ({category})")
            md, err = scrape(url)
            pages_used += 1
            if err:
                print(f"  ! {err}")
                # don't keep failed pages
                time.sleep(2)
                continue
            out.append({
                "source": "trustpilot",
                "platform": domain,
                "category": category,
                "page": page,
                "url": url,
                "markdown": md,
                "length": len(md),
            })
            print(f"  ✓ {len(md)} chars")
            time.sleep(2)  # politeness

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {len(out)} pages to {OUT_PATH}  ({pages_used} Firecrawl pages used)")


if __name__ == "__main__":
    main()
