# Claude Design Prompt — Before/After Section

*Copy-paste this into Claude with design mode / artifact generation enabled.*

---

## PROMPT:

Design a landing page section for a brand called **IlluminAIry** — an AI mentorship platform. This section is a **before/after split** showing the pain of trying to learn AI alone (left) vs. what changes with IlluminAIry (right).

Each row maps a real customer pain to a real customer hope, answered by a specific solution. The left side uses verbatim quotes from real people. The right side is the brand voice answering.

### Layout

- Full-width section, split vertically down the middle
- **Left side ("Before"):** dark, heavy, slightly desaturated — confusion, isolation, frustration
- **Right side ("After"):** warm, luminous, clear — clarity, guidance, outcomes
- **Vertical divider:** a soft gradient transition from dark to warm/golden, not a hard line. The divider itself tells the visual story of going from lost to illuminated
- Section header centered above the split
- Each row has a small label above the quote: the pain name on the left, the hope name on the right

### Color palette

- Left side: deep charcoal (#1a1a2e or similar), muted/cool tones, subtle noise or grain texture
- Right side: warm amber/gold glow (#f4a261 → #e6c87f gradient), deep indigo accents (#2b2d42), clean and luminous
- Divider gradient: transitions from left palette to right, like light breaking through
- Text: off-white on left (#e0e0e0), dark on right (#1a1a2e)
- Quote marks on left: large, serif or slightly hand-drawn style, low opacity (~20%), human not corporate
- Pain/hope labels: small caps, muted, above each quote

### Content (7 rows)

**Row 1 — "It's already outdated" → "Something that's actually current"**
- Left: "You're trying to keep up, but the moment you feel like you understand something… it's already outdated." — r/EntrepreneurRideAlong
- Right: Your playbook updates every week from live mentor sessions. When a tool changes or a tactic stops working, the playbook reflects it — because the mentors are still doing the work, right now.

**Row 2 — "I feel like I'm falling behind" → "Someone who's actually done this"**
- Left: "My computer skills are limited to excel and email. Now I'm seeing everyone around me talk about AI." — r/AI_India · 39 ↑
- Right: Your mentor was where you are six months ago. They're not an expert on a stage — they're a near-peer who navigated from your exact starting point to the outcome you want.

**Row 3 — "I keep paying and getting nothing" → "Hands-on, for MY situation"**
- Left: "Sourcing with AI is absolutely pointless. You'll waste more time reviewing people who don't match than you'd spend doing sourcing the regular way." — r/recruiting
- Right: You're not paying for another tool or course. You're paying for someone who's applied AI to your exact job, in your exact industry, to walk you through what actually worked.

**Row 4 — "I'm on my own" → "A structured path with accountability"**
- Left: "Your management should have some sort of workshop for this tbh. It's very hard when you are stuck with an archaic ATS system as well." — r/recruiting
- Right: A plan that tells you what to do next. A mentor who checks if you did it. Not a course you watch alone — a person who knows your context and holds you to it.

**Row 5 — "I don't know where to start" → "A structured path with accountability"**
- Left: "Feels like every month there's a new top 20 AI tools for marketers list and googling top AI tools for marketers just gives you the same SEO fluff stuff!!!" — r/DigitalMarketing
- Right: No listicles. No rabbit holes. One plan, built for your vertical and your outcome, with the exact tools and steps. You know what to do Monday morning.

**Row 6 — "I don't trust the people selling this" → "Someone who's actually done this"**
- Left: "Do AI consultants even know everything about AI, or are they desperately trying to sell on the hype?" — r/consulting · 224 ↑
- Right: Your mentor isn't selling AI. They're using it — in their own business, for their own results, this week. You learn from someone in the arena, not someone in the audience.

**Row 7 — "It's too generic for my situation" → "Hands-on, for MY situation"**
- Left: "AI tools without your business context are basically useless. Using a fancy SEO tool or content generator without feeding it your actual data is no different than having a generic GPT conversation." — r/AskMarketing
- Right: Your playbook is built for your vertical, your business model, your specific outcome. Not "AI for marketers." AI for lead gen for your dental practice.

### Section header

Center above the split: **"We listened to 6,567 real conversations about learning AI. Here's what we heard — and what we built."**

### Row structure

Each row should show:
- A small label in the upper-left of the pain side (e.g., "IT'S ALREADY OUTDATED · 1,704 mentions") in small caps, muted
- A small label in the upper-right of the solution side (e.g., "SOMETHING THAT'S ACTUALLY CURRENT") in small caps, warm gold
- The quote below the label on the left
- The solution statement below the label on the right
- Source attribution (subreddit + upvote count) under the quote in small monospace, low opacity

### Typography

- Left side quotes: slightly larger, serif or editorial serif (Playfair Display or Lora). Italicized. Real human voices, not marketing copy.
- Right side statements: clean sans-serif (Inter or DM Sans). Regular weight. Confident and calm.
- Pain/hope labels: small caps, tracked out, low opacity
- Source attribution: small, monospace, low opacity — metadata not focus
- Upvote count: "↑ 224" in a subtle pill/badge

### Interactions & animation

- On scroll into view: left side starts slightly blurred/noisy, sharpens as section enters viewport
- Right side illuminates — soft golden glow that fades in on scroll, like a light turning on
- Vertical divider gradient animates subtly, light slowly crossing from right to left
- On hover over any row: that row subtly highlights, left dims slightly, right brightens — the "illumination" metaphor as micro-interaction
- Rows stagger on scroll (left appears first, right slides/fades in 200ms later — the "answer" arriving)

### Mobile behavior

- Stack vertically: pain quote on top, gain statement below
- Each pair is a card. Swipe or tap to "flip" from before to after
- Flip animation: card goes from dark/heavy to warm/golden — turning on a light
- Show 5 pairs on mobile (drop rows 4 and 5, which share the same hope)

### What this section is NOT

- Not a feature comparison table. No checkmarks and X marks.
- Not clinical or corporate. The left side should feel raw and emotional — real people venting real frustration.
- Not symmetric. The left is messy, human, varied quote lengths. The right is clean, structured, consistent. Asymmetry is intentional — chaos vs. clarity.
- No stock photography. No AI-generated imagery. No robot hands. No gradient mesh blobs. Typography and layout do the work.

### Brand context

IlluminAIry = an AI mentorship platform. The name encodes the product: LuminAIry = your guide/mentor, ILLUMINATE = to make clear, the playbook. The brand metaphor is literally bringing light to confusion. This section IS that transition — from dark/confused/alone to warm/clear/guided. The vertical divider is the moment of illumination.

The product has three axes: **vertical** (dental, real estate, marketing...) × **business model** (local services, solo/freelance, enterprise B2B...) × **outcome** (lead gen, automation, content production...). Each intersection = a specific playbook paired with a mentor who's run that exact play. Playbooks update in real-time because the mentors are still doing the work and IlluminAIry listens to sessions for signal.

Please generate this as a React component (Tailwind CSS) with the scroll animations, hover interactions, row labels, and mobile responsive behavior described above.
