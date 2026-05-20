"""YouTube comments scraper — pulls comments from AI-course-review and AI-application videos.

Two-step:
  1. youtube/v3/search to find videos for each query.
  2. youtube/v3/commentThreads to pull top-N comments per video.

Reads:  YOUTUBE_API_KEY from .env
Writes: data/raw/youtube.json
"""

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

from config import LOOKBACK_DAYS

HERE = Path(__file__).parent
load_dotenv(HERE / ".env", override=True)

YT_KEY = os.environ.get("YOUTUBE_API_KEY", "").strip()
if not YT_KEY:
    print("ERROR: YOUTUBE_API_KEY not set in .env", file=sys.stderr)
    sys.exit(1)

OUT_PATH = HERE / "data" / "raw" / "youtube.json"

CUTOFF_ISO = (datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)).isoformat()

# Search queries to find AI-course-review and application-pain videos
SEARCH_QUERIES = [
    "Coursera review honest",
    "Udemy AI course review",
    "is Maven worth it",
    "DeepLearning.AI review",
    "Mentorcruise review",
    "AI course waste of money",
    "AI course outdated",
    "I tried learning AI",
    "AI for my small business",
    "AI agency course scam",
    "tried ChatGPT for my business",
    "AI training scam",
    "applying AI failed",
]

VIDEOS_PER_QUERY = 8
COMMENTS_PER_VIDEO = 50


def search_videos(query):
    r = requests.get(
        "https://www.googleapis.com/youtube/v3/search",
        params={
            "part": "snippet",
            "q": query,
            "type": "video",
            "maxResults": VIDEOS_PER_QUERY,
            "order": "relevance",
            "publishedAfter": CUTOFF_ISO,
            "key": YT_KEY,
        },
        timeout=20,
    )
    if r.status_code != 200:
        print(f"  ! search '{query}': {r.status_code} {r.text[:200]}")
        return []
    return r.json().get("items", [])


def get_comments(video_id):
    r = requests.get(
        "https://www.googleapis.com/youtube/v3/commentThreads",
        params={
            "part": "snippet",
            "videoId": video_id,
            "maxResults": COMMENTS_PER_VIDEO,
            "order": "relevance",
            "textFormat": "plainText",
            "key": YT_KEY,
        },
        timeout=20,
    )
    if r.status_code != 200:
        # often 403 for videos with comments disabled — skip silently
        return []
    return r.json().get("items", [])


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out = []
    seen_video_ids = set()
    seen_comment_ids = set()

    for qi, query in enumerate(SEARCH_QUERIES, 1):
        print(f"[{qi}/{len(SEARCH_QUERIES)}] search '{query}'")
        videos = search_videos(query)
        for v in videos:
            vid = v.get("id", {}).get("videoId")
            if not vid or vid in seen_video_ids:
                continue
            seen_video_ids.add(vid)
            v_snippet = v.get("snippet", {})
            title = v_snippet.get("title", "")
            channel = v_snippet.get("channelTitle", "")
            comments = get_comments(vid)
            new = 0
            for c in comments:
                cid = c.get("id")
                if not cid or cid in seen_comment_ids:
                    continue
                seen_comment_ids.add(cid)
                cs = c.get("snippet", {}).get("topLevelComment", {}).get("snippet", {})
                text = cs.get("textOriginal") or cs.get("textDisplay") or ""
                out.append({
                    "source": "youtube",
                    "query": query,
                    "id": cid,
                    "video_id": vid,
                    "video_title": title,
                    "video_channel": channel,
                    "video_url": f"https://youtube.com/watch?v={vid}",
                    "title": title,  # for analyze.py compatibility
                    "text": text,
                    "url": f"https://youtube.com/watch?v={vid}&lc={cid}",
                    "score": cs.get("likeCount", 0),
                    "num_comments": cs.get("totalReplyCount", 0),
                    "author": cs.get("authorDisplayName"),
                    "created_at": cs.get("publishedAt"),
                })
                new += 1
            print(f"    · video {vid[:11]} [{title[:60]}] → {new} comments")
        time.sleep(1)

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {len(out)} YouTube comments from {len(seen_video_ids)} videos to {OUT_PATH}")


if __name__ == "__main__":
    main()
