# Ideal Customer Profiles — v1 (HYPOTHESIS)

> Status: **v1 — HYPOTHESIS (pending Brianna review)**
> Sources: 6,567 scraped items, 1,350 Google autocomplete, 20 Google Trends signals, 52 JTBDs (brand/03_jtbd.md), competitive market map (research/competitor_research/market_map.md)
> Used for: Beachhead selection, landing page targeting, ad audiences, guide recruitment, playbook prioritization

---

## Section 1: Broad ICP Segments

IlluminAIry serves two macro-segments with different buying patterns, motivations, and acquisition channels. Both share the same core problem: they know AI matters, they can't bridge the gap from awareness to implementation alone.

---

### Segment A: Business Owners

**Who they are:** Owners or operators of small-to-mid businesses (1-50 employees) who make their own purchasing decisions. They don't have a CTO, an AI team, or a dedicated tech person. They ARE the decision-maker, the buyer, and the user.

**What they buy:** Outcomes. "More leads." "Fewer missed calls." "Higher conversion." "Less time on admin." They don't care about the AI — they care about the result.

**How they search:** "[outcome] for [my business type]" — e.g., "how to use AI to get more clients for my law firm," "AI for restaurant reviews," "automate my bookkeeping."

**Price sensitivity:** Medium. They spend on things that make money or save time. Already paying for CRMs, marketing tools, lead gen, Yelp ads, Angi leads. Will pay if ROI is clear and fast.

**Acquisition:** Google search, YouTube, vertical-specific communities, trade associations, word of mouth from other owners.

**Core JTBDs:** 1 (personalized plan), 5 (close the last 10%), 8 (run solo business with AI), 10-22 (all vertical-specific jobs).

#### Segment A Verticals (ranked by signal strength)

| Vertical | Reddit Signal | Google Trends | Autocomplete | WTP | Reach | Key Job |
|---|---|---|---|---|---|---|
| **Marketing / Digital Marketing** | 1,998 (highest) | 9.5 | 95 | HIGH | Easy — online, vocal, on Reddit/LinkedIn | Automate marketing workflow (Job 10) |
| **Sales / B2B** | 1,214 | 35.2 | 80 | HIGH | Easy — on LinkedIn, active in communities | Generate and convert leads (Job 11) |
| **Small Business / Solopreneur** | 1,251 | 23.5 | 75 | MEDIUM | Moderate — broad, less concentrated | Run one-person business with AI (Job 8) |
| **Real Estate** | 210 | 54.9 (highest) | 56 | HIGH | Moderate — local associations, Zillow forums | AI for leads and follow-up (Job 12) |
| **Restaurant** | Low | 45.0 | 87 | MEDIUM | Hard — not online communities | AI for operations (Job 13) |
| **Dental** | 406 | 4.2 | Low | HIGH | Moderate — practice owner forums, associations | Patient acquisition (Job 16) |
| **Accounting / CPA** | Low | 29.9 | 43 | HIGH | Moderate — CPA societies, niche forums | Modernize practice (Job 15) |
| **Trades / Home Services** | Low | Growing | Verbatim autocomplete | MEDIUM | Hard — trade shows, local networks | Local leads, estimates (Jobs 17, 27) |
| **Salon / Spa** | Low | Growing | Moderate | MEDIUM | Hard — similar to restaurant | Marketing and booking (Job 19) |
| **Insurance** | Low | Growing | Low | HIGH | Moderate — agent associations | Lead scoring, retention (Job 21) |
| **Ecommerce / Shopify** | Low | 15x YoY growth | Moderate | MEDIUM-HIGH | Easy — Shopify communities, Twitter | Conversion and sales (Job 20) |
| **Recruiting / Staffing** | 362 | Moderate | Moderate | MEDIUM | Moderate — LinkedIn, HR communities | Automate sourcing (Job 14) |

**Segment A behavioral patterns:**
- They try ChatGPT first, get vague results, give up (830 mentions)
- They buy courses, don't finish them, feel burned (1,704 mentions)
- They hire freelancers on Upwork, get output without understanding, stay dependent (224 mentions)
- They follow gurus, get generic advice, lose trust (359 mentions)
- They WANT someone who has done it in their vertical, not a generalist (631 mentions)

---

### Segment B: Professionals

**Who they are:** Employed professionals using AI within their existing role. They work at companies ranging from startups to enterprise. Often NOT the buyer — their company, manager, or L&D department is.

**What they buy:** Capability. "Don't fall behind." "Be the AI person on my team." "Do my job faster so I can focus on strategy." They care about career safety and advancement.

**How they search:** "How to use AI as a [role]" — e.g., "how to use AI as a product manager," "AI for sales reps," "AI tools for teachers."

**Price sensitivity:** High for individual purchases (their own wallet). Low for B2B2C (company pays). The B2B2C motion is the real revenue path here.

**Acquisition:** LinkedIn, role-specific communities (r/ProductManagement, r/sales, r/Teachers), professional development budgets, HR/L&D partnerships.

**Core JTBDs:** 29 (boss said use AI), 30 (don't get replaced), 42-52 (all role-specific jobs).

#### Segment B Roles (ranked by signal strength + WTP)

| Role | Signal | WTP (Individual) | WTP (B2B2C) | Key Barrier | Key Job |
|---|---|---|---|---|---|
| **Sales Reps / SDRs** | HIGH | HIGH | HIGH | Tools exist, implementation gap is wide. Entire "AI SDR" category funded. | Personalize outreach at scale (Job 46) |
| **Teachers / Educators** | MEDIUM-HIGH | LOW | MEDIUM (school/district) | 40% already using AI. But teachers don't buy — schools do. FERPA/COPPA. | Save 10 hrs/week on planning (Job 49) |
| **Product Managers** | MEDIUM-HIGH | HIGH | HIGH | Tech-forward, may self-serve. Atlassian/Coda publishing guides. | 10x PM work (Job 42) |
| **Financial Analysts** | MEDIUM-HIGH | HIGH | HIGH | 58% adoption. Compliance slows. Institutional buyer. | Automate analysis/reporting (Job 45) |
| **Lawyers** | MEDIUM-HIGH | HIGH | HIGH | Highest WTP. Most conservative. Compliance-gated. | Contract review, legal research (Job 44) |
| **Project Managers** | MEDIUM | MEDIUM | MEDIUM | Tools embedding AI natively. Less external guidance needed. | Automate PM busywork (Job 43) |
| **Recruiters / HR** | MEDIUM | MEDIUM | MEDIUM | "Boss said use AI" persona. Corporate buyer = longer cycle. | Streamline onboarding (Job 47) |
| **Executive Assistants** | MEDIUM | LOW | LOW | Real need, no budget authority. | Manage calendar/email (Job 48) |
| **Designers** | LOW-MEDIUM | MEDIUM | MEDIUM | Tools already embedded (Figma, Canva). | Speed up iteration (Job 50) |
| **Customer Success** | LOW-MEDIUM | MEDIUM | MEDIUM | Emerging. Not enough search demand yet. | Predict churn (Job 51) |

**Segment B behavioral patterns:**
- "My boss told me to use AI" with no plan or support (541 mentions)
- Fear of being replaced by AI or by someone who uses AI (159 + 617 adjacent mentions)
- Stuck in tutorial hell — completed courses, never implemented (215 mentions)
- Already using AI secretly but can't get budget for more (ROI proof gap)
- Wants to be seen as forward-thinking, capable, the person who "gets it"

---

### Segment A vs B: Key Differences

| Dimension | A: Business Owners | B: Professionals |
|---|---|---|
| **Motivation** | Revenue, efficiency, competitive survival | Career safety, advancement, capability |
| **Buyer** | They ARE the buyer | Company/manager often buys |
| **Decision speed** | Fast — they decide today | Slow — budget approvals, HR, L&D |
| **Revenue model** | Direct subscription or per-playbook | B2B2C, team licenses, enterprise |
| **Willingness to pay** | High if ROI is clear | Low individual, high corporate |
| **Copy angle** | "Get more leads with AI this month" | "Become the AI person on your team" |
| **Acquisition** | Google search, vertical communities, word of mouth | LinkedIn, professional dev budgets, HR partnerships |
| **Guide supply** | Need vertical practitioners (real estate agent who uses AI) | Need role practitioners (PM who uses AI daily) |
| **Expansion** | Vertical adjacency (dental → medical → veterinary) | Role adjacency (sales → marketing → CS) + team expansion |
| **Playbook shape** | Outcome × vertical (lead gen for dentists) | Capability × role (AI for product managers) |

---

### Meta-Segment: AI Agency Builders

**Who they are:** A small but vocal segment (Job 33) — people who want to start an AI automation agency that serves local businesses. They're not buying AI for themselves; they're buying AI implementation skills to resell.

**Why they matter:** They could become Luminaries. They're building the exact skill set IlluminAIry needs on the supply side. They're also a high-WTP segment willing to invest in capability development.

**Signal:** Recurring in r/automation, dedicated community forming. Not large enough to be a beachhead but worth tracking as a supply-side pipeline.

---

## Section 2: Beachhead Selection

One vertical. One persona. One job. First 100 customers.

### The Fork

Before we pick a vertical, we need to pick a macro-segment: **Business owners or professionals first?**

| Factor | Business Owners (Segment A) | Professionals (Segment B) |
|---|---|---|
| **Speed to first revenue** | FAST — they buy today, for themselves | SLOW — need corporate approval or low individual WTP |
| **Simplicity of sale** | Buyer = user = decision-maker | Buyer ≠ user (except individual purchasers) |
| **Guide supply** | Harder — need vertical practitioners | Easier — can start with Brianna's network (tech, AI) |
| **Landing page clarity** | Sharp — "AI for [your business]" writes itself | Blurry — "AI for [your role]" feels like a course |
| **Founder-market fit** | Brianna built training companies, knows the mechanic | Brianna IS this persona (the professional who 10x'd with AI) |
| **WTP** | HIGH if outcome is clear | LOW individual, HIGH B2B2C (but B2B2C is slow) |
| **TAM** | 33M small businesses in the US | 160M+ employed professionals in the US |
| **Expansion path** | Vertical → vertical (dental → medical → vet) | Role → role (PM → designer → CS) + team → company |
| **Competitive landscape** | Nobody in lane 4 for business owners | LinkedIn Learning, Coursera for Business exist (but generic) |
| **YC story** | "AI implementation for small business" — clear, sharp | "AI upskilling for professionals" — sounds like Coursera |

### Beachhead Candidates (if Business Owners)

| Candidate | Density of Pain | Ease of Reach | WTP | Expansion Potential | Guide Supply (5 in 2 weeks?) | Score |
|---|---|---|---|---|---|---|
| **Marketing / Digital** | HIGH (1,998) | HIGH (Reddit, LinkedIn, Twitter) | HIGH | Broad but horizontal — everything is marketing-adjacent | YES — Brianna's network is marketing/growth-heavy | Strong reach + signal, but too broad for a wedge |
| **Real Estate** | HIGH (54.9 Trends — highest) | MEDIUM (local associations, Zillow, NAR) | HIGH | Medium — adjacent to mortgage, insurance, property mgmt | MAYBE — need agents who've actually implemented AI | Highest search demand, concentrated, identifiable buyers |
| **Restaurant** | MEDIUM-HIGH (45.0 Trends, 87 autocomplete) | LOW (not online, busy, tech-averse) | MEDIUM | Medium — adjacent to hospitality, food service | HARD — very few "restaurant owner who implemented AI" | Surprise demand signal, but hard to reach and supply |
| **Sales / B2B** | HIGH (1,214) | HIGH (LinkedIn, sales communities) | HIGH | HIGH — bridges to marketing, CS, ops | YES — SDR/sales AI practitioners are findable | Strong signal but overlaps marketing, may not feel distinct |
| **Small Business (general)** | HIGH (1,251) | MEDIUM (broad, unfocused) | MEDIUM | N/A — this IS the broad category | YES — general AI practitioners | Too vague for a wedge. "Small business" isn't a vertical. |
| **Dental** | MEDIUM (406) | MEDIUM (practice owner forums, associations) | HIGH | HIGH — dental → medical → veterinary → all practice owners | MAYBE — concentrated but niche | Clear buyer, clear outcome, small TAM, strong expansion |
| **Accounting / CPA** | MEDIUM (29.9 Trends) | MEDIUM (CPA societies) | HIGH | HIGH — accounting → financial services → professional services | MAYBE — compliance is a real barrier | Sleeper vertical. High WTP. Compliance-gated. |
| **Trades / HVAC** | MEDIUM (growing) | LOW (trade shows, not online) | MEDIUM | MEDIUM — adjacent trades (plumbing, electrical, landscaping) | HARD — very niche | Strong demand signal, hard to reach, hard to supply |

### Beachhead Candidates (if Professionals)

| Candidate | Density of Pain | Ease of Reach | WTP | Expansion Potential | Guide Supply | Score |
|---|---|---|---|---|---|---|
| **Sales Reps / SDRs** | HIGH | HIGH (LinkedIn, sales communities) | HIGH individual + B2B2C | HIGH — sales → marketing → CS → full GTM team | YES — AI SDR practitioners are vocal | Strongest professional segment by every metric |
| **Product Managers** | MEDIUM-HIGH | HIGH (tech community, Brianna's network) | HIGH | MEDIUM — PMs → designers → eng → product org | YES — Brianna's network | Tech-forward, may self-serve. But close to home. |
| **Lawyers** | MEDIUM-HIGH | LOW (conservative, slow to adopt) | HIGHEST | MEDIUM — legal → compliance → risk | HARD — need lawyers who've actually adopted AI | Highest WTP but hardest to reach and slowest to convert |
| **Financial Analysts** | MEDIUM-HIGH | MEDIUM (institutional) | HIGH B2B2C | HIGH — analysts → FP&A → treasury → CFO org | HARD — institutional, not individual | 58% adoption already — may be too far along |

---

### Decision Framework

**Pick the beachhead that maximizes:**
1. Speed to first 10 paying customers (not 1,000 — just 10)
2. Brianna can personally reach 50 candidates within 2 weeks
3. Guide supply exists or can be sourced from Brianna's network
4. The landing page writes itself in one sentence
5. Winning here unlocks the next 3 verticals without a pivot

**The landing page test:** If you can't finish "IlluminAIry helps _______ use AI to _______" with a specific vertical and outcome, the wedge isn't sharp enough.

---

*Created: 2026-05-19. Feeds: Module 5 (Empathy Map), Module 6-7 (Value Prop), Module 10 (Wedge & Distribution), Module 14 (StoryBrand).*
