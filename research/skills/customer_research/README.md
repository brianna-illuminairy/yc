# Customer Research Autonomous Loop — README

A research skill that an agent (Claude / Codex / any code agent) can pick up and run autonomously to harvest customer voice toward a specific frequency target.

Pattern adapted from [karpathy/autoresearch](https://github.com/karpathy/autoresearch).

---

## Status

**Installed, not yet deployed.** v0 customer voice harvest is being done via the manual parallel-agent + Python-script pattern. This skill exists for **later** runs — once we know where the gaps are.

---

## When to deploy it

After the v0 customer voice report lands and Brianna reviews it. Likely uses:

- **Beachhead deep-dive.** "Find 50+ verbatim quotes from [chosen vertical] practice owners about applying AI to [chosen JTBD]." Tightens the empathy map.
- **Differentiation evidence.** "Find 20+ verbatim complaints about [specific competitor] — specifically [specific failure mode] — within the last 90 days."
- **Customer-language refresh.** "Top 30 verbatim phrases used by [ICP] in the last 30 days." Re-run monthly for landing-page-copy freshness.

---

## How to deploy

### 1. Set the objective

Create `research/skills/customer_research/targets.json`:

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

### 2. Invoke an agent

From the `research/` directory, prompt an agent:

> "Look at `skills/customer_research/program.md` and start a new research run targeting the objective in `skills/customer_research/targets.json`. Iterate the customer-voice pipeline until the objective is hit or the budget is exhausted. Log every iteration. Do not fabricate."

The agent reads `program.md`, runs the loop, edits `config.py`, runs scrapers / analyzer / reporter, and logs to `log.md`.

### 3. Review the output

When the agent stops, check:
- `log.md` — what happened, in order
- `reports/customer_voice_YYYY-MM-DD.md` — final frequency-mapped report
- `../brand/02_customer_voice.md` — the agent's proposed delta into the canonical brand artifact (marked `HYPOTHESIS` for Brianna to review/lock)

---

## Files in this skill

- `program.md` — the bare-bones instructions the agent reads. **Edit this** to evolve the research protocol over time.
- `README.md` — this file
- `targets.json` — current objective (created per-run, not committed)
- `log.md` — append-only iteration log (created per-run)

---

## Differences from karpathy/autoresearch

| Karpathy original | IlluminAIry adaptation |
|---|---|
| Edits `train.py` (single file) | Edits `config.py` (single file) |
| Metric: `val_bpb` (lower better) | Metric: count of relevant verbatim quotes meeting persona/vertical criteria (higher better) |
| 5-min training experiments | Variable-length scraping iterations (Reddit ~3 min, Firecrawl ~30s/page, YouTube ~1 min) |
| Goal: better LLM | Goal: tighter customer voice |
| Loop runs nightly | Loop runs ad-hoc when a frequency gap appears |
