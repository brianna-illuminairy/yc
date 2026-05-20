"""Targeted thread + subreddit deep-dive scraper.

Two passes:
  1. Scrape specific high-signal threads (full post + all comments).
  2. Broad sweep of newly discovered subreddits with AI-application queries.

All via Reddit JSON API (free, no Firecrawl).

Writes: data/raw/reddit_targeted.json
"""

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

from config import LOOKBACK_DAYS, RATE_LIMIT_SECONDS, USER_AGENT

HERE = Path(__file__).parent
load_dotenv(HERE / ".env", override=True)

OUT_PATH = HERE / "data" / "raw" / "reddit_targeted.json"
CUTOFF_TS = int((datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)).timestamp())
HEADERS = {"User-Agent": USER_AGENT}

# Specific threads Brianna flagged as high-signal
THREADS = [
    "https://www.reddit.com/r/automation/comments/1iuwnuh/anyone_having_success_with_an_ai_automation/",
    "https://www.reddit.com/r/AI_India/comments/1sotwfp/recommend_best_ai_course_for_someone_in_a_95_with/",
    "https://www.reddit.com/r/learnmachinelearning/comments/1r4tb8m/any_recommendations_for_ai_courses_that_are/",
    "https://www.reddit.com/r/learnmachinelearning/comments/1pas4wl/what_is_the_best_ai_course_for_a_serious_career/",
    "https://www.reddit.com/r/learnmachinelearning/comments/1ov20jx/which_is_the_best_generative_ai_course_for/",
    "https://www.reddit.com/r/b2b_sales/comments/1svhsw1/developing_ai_course_for_sales_people/",
    "https://www.reddit.com/r/smallbusiness/comments/1q8tjvt/looking_for_real_world_ai_learning_resources/",
    "https://www.reddit.com/r/AiForSmallBusiness/comments/1t2k15t/advice_for_whos_learning_ai_from_scratch/",
    "https://www.reddit.com/r/AiForSmallBusiness/comments/1rirgw8/what_sources_do_you_trust_most_for_practical_ai/",
    "https://www.reddit.com/r/CommercialRealEstate/comments/1oui48f/is_anyone_actually_using_ai_in_real_estate_yet_or/",
    "https://www.reddit.com/r/RealEstateWholesaling/comments/1qbqm5i/best_ai_tools_for_real_estate_agents/",
    "https://www.reddit.com/r/RealEstateWholesaling/comments/1ssrblc/whats_everyone_using_for_the_best_email_ai_for/",
]

# Deep-dive subreddits — go broad with many queries
DEEP_SUBS = [
    "AiForSmallBusiness",
    "AIforEntrepreneurs",
    "CommercialRealEstate",
    "RealEstateWholesaling",
    "automation",
    "AI_India",
    "b2b_sales",
]

DEEP_QUERIES = [
    "AI course",
    "AI tools",
    "AI for business",
    "ChatGPT",
    "Claude",
    "AI failed",
    "AI help",
    "AI learning",
    "mentor",
    "consultant AI",
    "applied AI",
    "AI waste",
    "AI actually works",
    "AI recommendation",
    "AI overwhelm",
    "which AI",
]


def fetch_json(url, retries=3):
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code == 429:
                wait = 30 * attempt
                print(f"    429 — waiting {wait}s (attempt {attempt})")
                time.sleep(wait)
                continue
            if r.status_code != 200:
                return None, f"status {r.status_code}"
            return r.json(), None
        except Exception as e:
            if attempt < retries:
                time.sleep(10)
                continue
            return None, str(e)
    return None, "max retries"


def flatten_comments(obj, depth=0):
    """Recursively extract all comments from a Reddit thread JSON."""
    comments = []
    if isinstance(obj, dict):
        kind = obj.get("kind")
        data = obj.get("data", {})
        if kind == "t1":
            comments.append({
                "id": data.get("id"),
                "author": data.get("author"),
                "body": data.get("body", ""),
                "score": data.get("score", 0),
                "created_utc": data.get("created_utc", 0),
                "depth": depth,
            })
            replies = data.get("replies")
            if isinstance(replies, dict):
                comments.extend(flatten_comments(replies, depth + 1))
        elif "children" in data:
            for child in data["children"]:
                comments.extend(flatten_comments(child, depth))
    elif isinstance(obj, list):
        for item in obj:
            comments.extend(flatten_comments(item, depth))
    return comments


def scrape_thread(url):
    json_url = url.rstrip("/") + ".json"
    data, err = fetch_json(json_url)
    if err:
        return None, err
    if not isinstance(data, list) or len(data) < 2:
        return None, "unexpected format"

    post_data = data[0].get("data", {}).get("children", [{}])[0].get("data", {})
    comments = flatten_comments(data[1])

    return {
        "post_id": post_data.get("id"),
        "subreddit": post_data.get("subreddit"),
        "title": post_data.get("title"),
        "selftext": post_data.get("selftext", ""),
        "score": post_data.get("score", 0),
        "num_comments": post_data.get("num_comments", 0),
        "created_utc": post_data.get("created_utc", 0),
        "url": url,
        "comments": comments,
    }, None


def search_subreddit(sub, query):
    url = f"https://www.reddit.com/r/{sub}/search.json?q={query.replace(' ', '+')}&sort=new&t=year&limit=50&restrict_sr=on"
    data, err = fetch_json(url)
    if err:
        return [], err
    return data.get("data", {}).get("children", []), None


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out = []

    # --- Pass 1: Specific threads (full post + all comments) ---
    print("=== Targeted threads ===")
    for i, url in enumerate(THREADS, 1):
        slug = url.split("/comments/")[1][:40] if "/comments/" in url else url[-40:]
        print(f"[{i}/{len(THREADS)}] {slug}")
        thread, err = scrape_thread(url)
        if err:
            print(f"  ! {err}")
            time.sleep(RATE_LIMIT_SECONDS)
            continue
        ccount = len(thread["comments"])
        combined_text = thread["selftext"] + "\n\n" + "\n".join(
            c["body"] for c in thread["comments"]
        )
        out.append({
            "source": "reddit_targeted_thread",
            "subreddit": thread["subreddit"],
            "id": thread["post_id"],
            "title": thread["title"],
            "text": combined_text,
            "url": url,
            "score": thread["score"],
            "num_comments": thread["num_comments"],
            "comments_scraped": ccount,
            "created_utc": thread["created_utc"],
        })
        print(f"  ✓ {ccount} comments, {len(combined_text)} chars")
        time.sleep(RATE_LIMIT_SECONDS)

    # --- Pass 2: Deep-dive subreddit search ---
    print("\n=== Deep-dive subreddit sweeps ===")
    seen_ids = set(item.get("id") for item in out)
    combo = 0
    total_combos = len(DEEP_SUBS) * len(DEEP_QUERIES)

    for sub in DEEP_SUBS:
        for query in DEEP_QUERIES:
            combo += 1
            print(f"[{combo}/{total_combos}] r/{sub} · '{query}'")
            children, err = search_subreddit(sub, query)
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
                    "source": "reddit_targeted_deep",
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
            if new:
                print(f"  → {new} new posts")
            time.sleep(RATE_LIMIT_SECONDS)

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {len(out)} items to {OUT_PATH}")


if __name__ == "__main__":
    main()
