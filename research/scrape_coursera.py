"""Coursera-focused scraper — beginner/business-professional AI courses.

Three-pronged:
  1. Firecrawl-scrape Coursera course pages (review sections) for top beginner AI courses.
  2. Firecrawl-scrape external review sites (Class Central, Reddit threads, blogs)
     where negative Coursera reviews actually live.
  3. Reddit JSON search for Coursera-specific complaints (no Firecrawl, free).

Bias toward courses a business owner / professional would actually start with —
not intermediate/advanced ML coursework.

Reads:  FIRECRAWL_API_KEY from .env
Writes: data/raw/coursera.json
"""

import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

from config import LOOKBACK_DAYS, RATE_LIMIT_SECONDS, USER_AGENT

HERE = Path(__file__).parent
load_dotenv(HERE / ".env", override=True)

FIRECRAWL_KEY = os.environ.get("FIRECRAWL_API_KEY", "").strip()
if not FIRECRAWL_KEY:
    print("ERROR: FIRECRAWL_API_KEY not set in .env", file=sys.stderr)
    sys.exit(1)

OUT_PATH = HERE / "data" / "raw" / "coursera.json"
CUTOFF_TS = int((datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)).timestamp())

# Beginner / business-professional AI courses on Coursera
# These are the ones a non-technical person would actually enroll in
COURSERA_COURSES = [
    ("ai-for-everyone", "AI for Everyone (Andrew Ng)"),
    ("generative-ai-for-everyone", "Generative AI for Everyone (Andrew Ng)"),
    ("chatgpt-advanced-data-analysis", "ChatGPT Advanced Data Analysis"),
    ("prompt-engineering-for-chatgpt", "Prompt Engineering for ChatGPT (Vanderbilt)"),
    ("google-ai-essentials", "Google AI Essentials"),
    ("introduction-to-generative-ai", "Introduction to Generative AI (Google)"),
    ("ai-for-business-specialization", "AI for Business (UPenn)"),
    ("generative-ai-with-llms", "Generative AI with LLMs (DeepLearning.AI)"),
    ("machine-learning", "Machine Learning (Andrew Ng - Stanford)"),
    ("ai-product-management-specialization", "AI Product Management (Duke)"),
]

# External review pages to scrape via Firecrawl
# Class Central has the richest review corpus for Coursera courses
EXTERNAL_REVIEW_URLS = [
    ("https://www.classcentral.com/course/ai-for-everyone-12502", "classcentral", "AI for Everyone reviews"),
    ("https://www.classcentral.com/course/generative-ai-for-everyone-158545", "classcentral", "Generative AI for Everyone reviews"),
    ("https://www.classcentral.com/course/machine-learning-835", "classcentral", "Machine Learning reviews"),
    ("https://www.classcentral.com/course/prompt-engineering-for-chatgpt-127389", "classcentral", "Prompt Engineering reviews"),
    ("https://www.classcentral.com/course/google-ai-essentials-218891", "classcentral", "Google AI Essentials reviews"),
    ("https://www.classcentral.com/report/best-ai-courses/", "classcentral", "Best AI Courses ranking + comments"),
    ("https://www.classcentral.com/report/best-free-online-courses/", "classcentral", "Best Free Courses ranking"),
    ("https://www.reddit.com/r/coursera/search/.json?q=AI+course+review&sort=new&t=year&limit=50", "reddit-search", "r/coursera AI reviews"),
    ("https://www.reddit.com/r/learnmachinelearning/search/.json?q=coursera+review&sort=new&t=year&limit=50", "reddit-search", "r/learnmachinelearning Coursera reviews"),
]

# Reddit queries specifically for Coursera complaints (free, no Firecrawl)
REDDIT_COURSERA_QUERIES = [
    ("coursera", "AI for Everyone review"),
    ("coursera", "course outdated"),
    ("coursera", "waste of time"),
    ("coursera", "refund"),
    ("coursera", "didn't learn anything"),
    ("coursera", "DeepLearning.AI review"),
    ("coursera", "Andrew Ng course review"),
    ("coursera", "generative AI course"),
    ("learnmachinelearning", "coursera worth it"),
    ("learnmachinelearning", "coursera vs"),
    ("learnprogramming", "coursera AI course"),
    ("Entrepreneur", "coursera AI"),
    ("smallbusiness", "coursera"),
    ("OnlineLearning", "coursera AI outdated"),
    ("OnlineLearning", "coursera review"),
    ("OnlineLearning", "AI course disappointed"),
]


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


def reddit_search(subreddit, query, retries=3):
    url = f"https://www.reddit.com/r/{subreddit}/search.json"
    headers = {"User-Agent": USER_AGENT}
    params = {
        "q": query,
        "sort": "new",
        "t": "year",
        "limit": 50,
        "restrict_sr": "on",
    }
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, headers=headers, params=params, timeout=20)
            if r.status_code == 429:
                wait = 30 * attempt
                print(f"    429 — waiting {wait}s (attempt {attempt}/{retries})")
                time.sleep(wait)
                continue
            if r.status_code != 200:
                return [], f"status {r.status_code}"
            return r.json().get("data", {}).get("children", []), None
        except Exception as e:
            return [], str(e)
    return [], "max retries"


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out = []
    firecrawl_pages = 0

    # --- Prong 1: Coursera course pages via Firecrawl ---
    print("=== Coursera course pages (Firecrawl) ===")
    for slug, label in COURSERA_COURSES:
        url = f"https://www.coursera.org/learn/{slug}"
        print(f"→ {label}")
        md, err = firecrawl_scrape(url, wait_for_ms=3000)
        firecrawl_pages += 1
        if err:
            print(f"  ! {err}")
            time.sleep(2)
            continue
        out.append({
            "source": "coursera_direct",
            "course_slug": slug,
            "label": label,
            "url": url,
            "markdown": md,
            "length": len(md),
        })
        print(f"  ✓ {len(md)} chars")
        time.sleep(2)

    # --- Prong 2: External review sites via Firecrawl ---
    print("\n=== External review sites (Firecrawl) ===")
    for url, site, label in EXTERNAL_REVIEW_URLS:
        if site == "reddit-search":
            continue  # handle reddit separately below
        print(f"→ {label}")
        md, err = firecrawl_scrape(url)
        firecrawl_pages += 1
        if err:
            print(f"  ! {err}")
            time.sleep(2)
            continue
        out.append({
            "source": f"coursera_review_{site}",
            "site": site,
            "label": label,
            "url": url,
            "markdown": md,
            "length": len(md),
        })
        print(f"  ✓ {len(md)} chars")
        time.sleep(2)

    # --- Prong 3: Reddit search (free, no Firecrawl) ---
    print("\n=== Reddit Coursera-specific search ===")
    seen_ids = set()
    for qi, (sub, query) in enumerate(REDDIT_COURSERA_QUERIES, 1):
        print(f"[{qi}/{len(REDDIT_COURSERA_QUERIES)}] r/{sub} · '{query}'")
        children, err = reddit_search(sub, query)
        if err:
            print(f"  ! {err}")
            time.sleep(RATE_LIMIT_SECONDS)
            continue
        new = 0
        for child in children:
            d = child.get("data", {})
            pid = d.get("id")
            if not pid or pid in seen_ids:
                continue
            created = d.get("created_utc", 0)
            if created < CUTOFF_TS:
                continue
            seen_ids.add(pid)
            text = d.get("selftext", "")
            title = d.get("title", "")
            out.append({
                "source": "reddit_coursera",
                "subreddit": sub,
                "query": query,
                "id": pid,
                "title": title,
                "text": text,
                "url": f"https://reddit.com{d.get('permalink', '')}",
                "score": d.get("score", 0),
                "num_comments": d.get("num_comments", 0),
                "created_utc": created,
            })
            new += 1
        print(f"  → {new} new posts")
        time.sleep(RATE_LIMIT_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {len(out)} items to {OUT_PATH}  ({firecrawl_pages} Firecrawl pages used)")


if __name__ == "__main__":
    main()
