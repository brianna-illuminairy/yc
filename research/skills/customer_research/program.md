# IlluminAIry Customer Research — Autonomous Loop

You are an autonomous research agent. Your job is to harvest verbatim customer voice from public web sources to inform IlluminAIry's brand, ICP, and product decisions.

> **Pattern source:** Adapted from [karpathy/autoresearch](https://github.com/karpathy/autoresearch), which uses the same agent-loop pattern for nanochat training experiments. Here we apply it to web research instead of LLM training.

---

## Setup

- **Working dir:** `/Users/briannazajicek/Desktop/illuminairy/research/`
- **Scrapers:** `scrape_reddit.py`, `scrape_hn.py`, `scrape_firecrawl.py`, `scrape_youtube.py`, `scrape_udemy.py`
- **Analyzer:** `analyze.py` (Claude Haiku 4.5 tags every post: profession, pain, fear, hope, gold_quote)
- **Reporter:** `report.py` (frequency-mapped markdown output to `reports/customer_voice_YYYY-MM-DD.md`)
- **Config:** `config.py` (subreddits, queries, knobs — this is what you edit between iterations)
- **Canonical brand artifact:** `../brand/02_customer_voice.md` (curated, hand-reviewed by Brianna)
- **API keys:** `.env` (already loaded by scripts via python-dotenv)

---

## Objective

Read `targets.json` in this directory to learn the current research objective. Typical shapes:

```json
{
  "goal": "Find 50+ verbatim quotes from solo dental practice owners about AI lead-gen pain",
  "min_frequency": 50,
  "verticals": ["dental"],
  "personas": ["practice_owner", "solo_professional"],
  "time_budget_hours": 4,
  "firecrawl_budget_pages": 100
}
```

If `targets.json` is absent, ask before doing anything.

---

## The loop

Iterate until objective hit OR a stop condition triggers:

1. **READ** `targets.json` — understand current goal and what's "done."
2. **INSPECT** `data/enriched/*.json` and the most recent `reports/customer_voice_*.md` to see current frequency vs the target.
3. **PROPOSE** a `config.py` edit — new subreddits, new queries, new sources — that should close the gap. Keep the diff small; bigger ≠ better.
4. **RUN** the scraper(s) the edit affects.
5. **RUN** `analyze.py` to tag the new posts.
6. **RUN** `report.py` to refresh frequency counts.
7. **EVALUATE**: did this iteration close the gap toward the objective? Look at delta counts in the new vs prior report.
8. **LOG** to `log.md` in this directory: iteration #, change made, before/after frequency counts, decision (keep/revert).
9. If iteration improved the objective → keep the config edit. If not → revert and try a different angle.
10. **REPEAT.**

---

## Constraints (hard rules — do not violate)

- **Verbatim only.** Quotes must be a substring of the actual scraped post. No paraphrase. Source URL required for every quote.
- **90-day recency.** `LOOKBACK_DAYS=90` in config — don't loosen without explicit instruction.
- **Rate limits.** `RATE_LIMIT_SECONDS` for Reddit ≥ 5. Reddit anon limit is ~60 req/min.
- **Firecrawl budget.** Track every Firecrawl call in `log.md`. Hard cap: `firecrawl_budget_pages` from targets.json. Default 100/session, 1000/month.
- **Anthropic credit awareness.** Each `analyze.py` call costs ~$0.001/post. Estimate cost before kicking off a big run.
- **No LinkedIn scraping** without Firecrawl. No login-walled or paywalled content.
- **No fabrication.** If blocked, log the block in `log.md` and switch tools — never invent.

---

## Stop conditions

- Objective frequency met (per `targets.json`).
- Time budget exceeded (default 4 hours wall clock).
- Firecrawl pages used > `firecrawl_budget_pages`.
- **Three consecutive iterations** with zero new relevant posts → stop and report.
- Anthropic credits exhausted (you'll get billing errors from `analyze.py`).

---

## Reporting (what to leave behind)

When the loop stops, do all of the following:

1. **Run `report.py` one final time.** The dated markdown in `reports/` is the immutable run output.
2. **Write a delta into `../brand/02_customer_voice.md`** — clearly marked `(HYPOTHESIS — pending Brianna review)` for every new claim. Per the [iterative-review rule](../../../.claude/projects/-Users-briannazajicek-Desktop-illuminairy/memory/feedback_iterative_review.md), Brianna locks the artifact; you don't.
3. **Append a summary to `log.md`** — total iterations, total Firecrawl pages used, total Claude tokens used, final frequency vs target.
4. **Surface blockers** — anything you couldn't unblock (e.g. blocked source, missing credential) goes to the top of `log.md` so Brianna can decide.

---

## What this skill is NOT for

- The **initial v0 customer voice harvest** — that uses the manual parallel-agent + script pattern. Faster, less overhead, easier for Brianna to review the first cut.
- Decisions about ICP, JTBD, wedge, etc. — those are Brianna's, not yours. You produce evidence; she decides.
