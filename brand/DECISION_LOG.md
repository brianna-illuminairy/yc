# Decision Log

*Living document. Decisions accumulate forward. When new data challenges a prior decision, we don't assume linear progression — we loop back and update. Every decision has a "revisit trigger" that names the specific condition under which it should be reopened.*

---

## How to use this log

- **LOCKED** = Brianna reviewed and approved. Change only with explicit re-review.
- **HYPOTHESIS** = Best current answer given available data. Expected to evolve.
- **REVISIT** = Flagged for re-evaluation. Triggered by new data or downstream contradiction.
- **REVERSED** = Was one thing, now another. Old decision preserved for context.

---

## Decisions Made

### D-001: Problem statement
**Date:** 2026-05-19
**Status:** HYPOTHESIS (v3 — pending Brianna review)
**Decision:** "There is no fast path from 'I know I need to apply AI to my work' to 'I shipped this in my business.'" Core framing unchanged. v3 adds the 90% problem, Google demand evidence ("how to use AI" 2.5× "AI course"), data-backed YC stress test, Graveyard 4 (AI productivity tool), and Brianna's Nerdy closed-loop system.
**Artifact:** [brand/01_problem_statement.md](01_problem_statement.md)
**Evidence:** 6,567 items confirm every alternative fails at the application step. 1,704 mentions of staleness (#1 pain). "90% problem" named explicitly in r/ClaudeAI (260 ↑). 1,350 Google autocomplete suggestions all follow "[outcome] for [my business]" pattern.
**Revisit trigger:** Discovery interviews reveal a different framing that resonates more strongly with paying customers.

---

### D-002: Five non-negotiable beliefs
**Date:** 2026-05-19
**Status:** HYPOTHESIS (v2 — pending Brianna review)
**Decision:** (1) Applied outcomes > knowledge. (2) Near-peer > world-class. (3) Live 1:1 > recorded/group. (4) Interactive joint application > floundering alone. (5) **Always-current > ever-published** (NEW — was implicit in v1, now named as a standalone belief). All four originals confirmed by data. Fifth belief grounded in 1,704 staleness mentions (#1 pain) + 2,295 "something actually current" mentions (#1 hope) — this is the structural core of the listening layer and the primary competitive moat.
**Artifact:** [brand/00_beliefs.md](00_beliefs.md)
**Evidence:** Each belief now cites specific mention counts and verbatim quotes from 6,567-item customer voice.
**Revisit trigger:** A belief is contradicted by discovery interview data or by a pricing/conversion test. Specifically: if Belief #5 creates confusion about what IlluminAIry IS (content platform vs. mentorship platform), revisit whether it belongs as a standalone belief or stays folded into #3.

---

### D-003: Discovery methodology = listening-primary, interviews-secondary
**Date:** 2026-05-19
**Status:** LOCKED (v2)
**Decision:** Automated web scraping and social listening at scale (Track A) as primary method. Validation interviews (Track B) triggered by signal, not scheduled in advance.
**Artifact:** [brand/02_discovery_plan.md](02_discovery_plan.md)
**Evidence:** 6,567 items collected in one session. Web listening yields volume; interviews yield depth. Both needed but in that order.
**Revisit trigger:** Listening data hits diminishing returns (3 consecutive autoresearch iterations with zero new signal) OR we need depth on a specific segment that Reddit/YouTube can't provide.

---

### D-004: Product architecture = playbook matrix (outcome × model × vertical) + mentor
**Date:** 2026-05-19
**Status:** HYPOTHESIS
**Decision:** The product is a 3-axis knowledge base of AI playbooks. Each cell (e.g., "lead gen × local services × dental") is a specific playbook, always-updating, paired with a mentor who's run that exact play. Learning plans are personalized versions of the playbook.
**Evidence:** Google autocomplete confirms demand structure — people search "[outcome] for [vertical]." Reddit confirms playbook-shaped gaps (specific use-case advice > generic courses). Structurally solves top 5 pains simultaneously.
**Revisit trigger:** First 10 mentee sessions reveal that the playbook structure doesn't match how people actually want to learn. OR mentor supply is so thin in a vertical that the cell can't be filled.

---

### D-005: Listening layer = real-time playbook updates from session signal
**Date:** 2026-05-19
**Status:** HYPOTHESIS
**Decision:** IlluminAIry listens in on mentor/mentee sessions. When a method stops working, the playbook updates in near real-time as signal gains. The content IS the network.
**Evidence:** Brianna built this exact architecture at Nerdy (call transcripts → AI-generated assets → ML-optimized outcomes). The "courses go stale" pain (1,704 mentions) confirms the structural need.
**Revisit trigger:** Privacy/consent concerns from mentors or mentees during onboarding. OR the signal-to-noise ratio from sessions is too low to drive useful updates.

---

### D-006: Hero UX = dual-axis slot machine → lead form → dynamic page
**Date:** 2026-05-19
**Status:** HYPOTHESIS
**Decision:** Landing page hero is a dual-axis animation (vertical × outcome) that the user "locks in." Selecting their combination becomes the lead form, the page dynamically updates to their use case.
**Evidence:** 1,350 Google autocomplete suggestions map directly to the rotation options. The hero mirrors literal search behavior.
**Revisit trigger:** Usability testing shows confusion, low lock-in rate, or bounce. OR SEO analysis shows the dynamic page approach hurts indexing.

---

### D-007: Brand naming decomposition = You + LuminAIry (guide) + ILLUMINATE (playbook) = Goal
**Date:** 2026-05-19
**Status:** HYPOTHESIS
**Decision:** The brand name encodes the product: LuminAIry = your mentor/guide; ILLUMINATE = to make clear, the playbook that makes the path visible.
**Evidence:** Brianna's creative direction. Aligns with "abstract to concrete and visceral" principle.
**Revisit trigger:** Customer testing shows confusion about the name, or the decomposition doesn't land in copy.

---

### D-008: Jobs to Be Done — 41 jobs across 4 categories
**Date:** 2026-05-19
**Status:** HYPOTHESIS (v1 — pending Brianna review)
**Decision:** 41 distinct JTBDs identified across 4 categories: 9 core platform jobs, 13 vertical-specific jobs, 6 task-specific jobs, 13 situation-specific jobs. Core insight: every vertical-specific job is the same core job ("help me implement AI for [outcome] in [my vertical]") — confirms the playbook matrix. Jobs 1, 3, 4, 5, 38 cluster into the onboarding flow. New verticals surfaced: insurance, salons, ecommerce/Shopify, trades/HVAC. New competitor found: idontknowhowtouseai.com (free AI implementation path — no guide, no accountability).
**Artifact:** [brand/03_jtbd.md](03_jtbd.md)
**Evidence:** 6,567 scraped items + 1,350 Google autocomplete + 20 Trends signals + web research across vertical-specific AI tools/guides.
**Revisit trigger:** Discovery interviews reveal jobs we missed, or the ranking changes based on willingness-to-pay data.

---

### D-009: Product model — plan + guide for AI implementation
**Date:** 2026-05-19
**Status:** HYPOTHESIS (pending formal capture)
**Decision:** IlluminAIry is a platform that provides a plan and a guide to implement AI in your business. Not a course, not a tutor, not a coach, not a consultant, not done-for-you. Guides (Luminaries) are vetted per-playbook. Supply sets price. In-region only. Platform provides continuous AI monitoring of engagement quality with proactive intervention. Playbooks are continuously updated from session/engagement data.
**Evidence:** Competitive market map (24+ companies, none occupy "lane 4"), customer voice (6,567 items), Google search demand patterns, marketplace pricing research.
**Revisit trigger:** First 10 customer engagements reveal the model doesn't work, or guide supply is too thin.

---

### D-010: Beliefs v3 — rewritten in customer language
**Date:** 2026-05-19
**Status:** LOCKED (Brianna-approved)
**Decision:** Five beliefs rewritten from product-design language to customer language: (1) Learn by doing, not by watching. (2) A step-by-step plan so you always know what's next. (3) Guided by someone who's actually done it. (4) Content that updates itself. (5) Not done until you've hit your goal.
**Artifact:** [brand/00_beliefs.md](00_beliefs.md)
**Evidence:** Each belief maps directly to customer voice data. v2 comparisons (X > Y) replaced with customer-facing statements.
**Revisit trigger:** Landing page testing shows beliefs don't resonate, or customer interviews surface a belief we're missing.

---

### D-011: Problem statement v4
**Date:** 2026-05-19
**Status:** LOCKED (Brianna-approved)
**Decision:** v4 adds IlluminAIry thesis line ("provides the plan and the guide to implement AI"), search traffic evidence ("How to use AI to [XYZ]" exploding + "AI Coach" demand surging), ChatGPT vagueness differentiation, and founder-market fit stress test. Dropped "I would know" paragraph from body (lives in FMF doc instead).
**Artifact:** [brand/01_problem_statement.md](01_problem_statement.md)
**Revisit trigger:** Discovery interviews challenge the framing or the search demand data changes.

---

## Key Decisions Still Open

### O-001: Beachhead vertical
**Status:** OPEN — data collected, decision pending (Module 4)
**Candidates:**
| Vertical | Reddit signal | Google Trends | Autocomplete | Pros | Cons |
|---|---|---|---|---|---|
| Marketing | 1,998 | 9.5 | 95 | Loudest signal, active AI users, budget holders | Broad, competitive, may be too horizontal |
| Small business | 1,251 | 23.5 | 75 | Emotional core, high willingness to pay | Vague, hard to target precisely |
| Real estate | 210 | 54.9 | 56 | Highest Google demand, concentrated, identifiable | Low Reddit signal, may be less online |
| Restaurant | low | 45.0 | 87 | Surprise demand, specific playbooks, huge market | No Reddit signal, different audience |
| Dental | 406 | 4.2 | low | Concentrated pain, practice owners, clear JTBD | Small TAM, low search volume |
| Sales/B2B | 1,214 | 35.2 | 80 | Adjacent to marketing, lead gen is bridge | Overlaps marketing, may not be distinct |
**Decision depends on:** Module 3 (JTBD) narrowing + Module 4 analysis (density of pain × ease of reach × WTP × expansion). May also depend on mentor supply — which vertical can Brianna source 5 mentors for in 2 weeks?

---

### O-002: Revenue model
**Status:** OPEN — decision pending (Module 8-9)
**Candidates:** Marketplace commission, subscription, prepaid packages, B2B2C, outcomes-based pricing, freemium + paid mentorship layer.
**Decision depends on:** Beachhead choice, mentor economics, first-revenue speed.

---

### O-003: "AI coaching" vs "AI mentorship" as category name
**Status:** OPEN — data collected, decision pending (Module 13)
**Evidence:** "AI coaching" has 21.7 Google Trends avg; "AI mentorship" has 0.4. But "mentorship" is the more accurate description of the product (near-peer, ongoing, outcome-oriented) while "coaching" has broader search capture.
**Decision depends on:** SEO strategy, brand voice testing, whether we lead with the familiar term and educate toward the precise one.

---

### O-004: First playbook cell to build
**Status:** OPEN — depends on O-001
**Candidates:** Lead gen × local services × [beachhead vertical], marketing automation × solo/freelance × [beachhead vertical], etc.
**Decision depends on:** Beachhead vertical + which outcome has the most validated demand in that vertical + mentor supply.

---

## Backward-Applicable Triggers (loop-back rules)

These are conditions that, if met in later modules, require us to revisit and potentially update earlier decisions:

| Trigger | If this happens... | Loop back to... |
|---|---|---|
| **JTBD mismatch** | Module 3 reveals the functional job is different from what pain data suggests | D-001 (problem statement), D-004 (playbook architecture) |
| **ICP surprise** | Module 4 beachhead analysis reveals a vertical we didn't scrape | Module 2 (run targeted scrape for that vertical) |
| **Mentor supply constraint** | Can't find 5 mentors in chosen beachhead within 2 weeks | O-001 (beachhead), O-004 (first playbook cell) |
| **Pricing kills conversion** | Module 8 modeling shows chosen model can't hit $X MRR in 90 days | O-002 (revenue model), O-001 (may need higher-WTP vertical) |
| **Discovery interviews contradict** | First 10 validation calls challenge a LOCKED decision | Reopen that decision with REVISIT status |
| **Playbook structure rejected** | First mentees don't engage with playbook format | D-004 (architecture), D-005 (listening layer) |
| **Brand name confusion** | Testing shows "IlluminAIry" doesn't land | D-007 (naming), Module 13 (visual positioning) |
| **SEO vs dynamic page conflict** | Hero UX concept hurts search indexing | D-006 (hero UX), need static + dynamic hybrid |

---

*Updated: 2026-05-19. This log is append-only for decisions, but statuses change as we progress.*
