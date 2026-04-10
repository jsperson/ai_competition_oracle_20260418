# Prompt 05 — Slide Copy Generation

**When:** After synthesis is approved (minute 85-100)
**Time budget:** 15 minutes
**Input:** `research/synthesis.md` + selected deck template
**Output:** Slide-by-slide copy ready to paste/fill into the template
**Design reference:** `reference/slide_design_guide.md`

---

## The Prime Directive

**NO BULLET LISTS.** Investors spend 10 seconds per slide and 3:44 on the entire deck. Bullet points signal "I didn't think about how to present this." Every slide must be a visual statement with ≤ 30-40 words.

Read `reference/slide_design_guide.md` before generating any copy. The design patterns there override everything below when they conflict.

---

## Universal Slide Rules

1. **One idea per slide.** Two points = two slides. No exceptions.
2. **Headline IS the story.** Read just headlines in order — they must form a complete narrative arc.
3. **≤ 30-40 words per slide.** If you're writing more, you're cramming.
4. **Data > claims.** "$2M ARR" beats "fast-growing." One devastating stat beats five mild ones.
5. **Source everything.** Small citation text below data. Judges notice unsourced claims.
6. **Minimum 24pt font.** If it won't fit at 24pt, there's too much text.

---

## Visual Content Patterns (Use Instead of Bullets)

### For Features/Capabilities → Icon Grid
```
headline: "Complete Pet Care in One App"
visual: 2x3 icon grid

🔍 Smart Match     🏥 Vet Telehealth    📱 One-Tap Book
AI-powered pairing  Built-in escalation   Instant confirm

✅ Vetted Providers  📊 Care Reports     ⭐ Quality Scored
Background checked   Photos + notes       4.0 minimum
```
Each cell: icon + 2-3 word label + one phrase. No sentences.

### For Statistics/Market Data → Metric Callouts
```
headline: "$30B Market, Ready for Disruption"
visual: 3 large number callouts

    $30.3B              86.9M              42%
    US Pet Care         Pet-Owning         Delay Travel
    Services Market     Households         Due to Care
    [IBISWorld '25]     [APPA '24]         [APPA '24]
```
One number per callout. Source as small text. The number dominates.

### For Problem Statement → Single Devastating Stat
```
headline: "Pet Owners Deserve Better"
visual: Full-slide statement

         42% of pet owners
         delay travel because
         they can't find
         trustworthy care.

                    — APPA, 2024
```
One stat. One source. Maximum emotional impact.

### For Competitive Positioning → Quadrant Chart
```
headline: "The Trust Gap in Pet Care"
visual: 2x2 positioning matrix

                    High Trust
                        │
                        │     ★ PawPath
         ┌──────────────┤──────────────┐
         │              │              │
Narrow ──┤   Rover      │              ├── Full Service
         │   Wag        │              │
         └──────────────┤──────────────┘
                        │
                    Low Trust
```

### For Process/Journey → Numbered Flow
```
headline: "How PawPath Works"
visual: 4-step horizontal flow

  ①              ②              ③              ④
Profile  →   AI Match  →   Book & Pay  →   Care Report
Your Pet      Top 3          Confirm         Photos +
              Providers      Provider        Vet Alert
```
Max 5 steps. Title + one phrase per step.

### For Financials → Single Chart + Takeaway
```
headline: "Path to $2.5M Revenue by Year 3"
visual: Line chart (Revenue trajectory) with breakeven callout

[Clean line chart: GMV and Revenue curves, breakeven marked at Q2 Y2]

    Breakeven: Q2 Year 2  |  81% Gross Margin by Y3
```
Do NOT put the full P&L table on a slide. Put it in the one-pager or appendix.

### For Funding Ask → Big Number + Donut
```
headline: "$750K to Launch the Standard"
visual: Large dollar amount + use-of-funds donut/bar + milestones

                $750K
         ████████ 50% Engineering
         ████     25% Marketing
         ███      15% Operations
         █        10% Reserve

   → 500 providers · 5K owners · 3 metros · Series A ready
```

---

## Slide-by-Slide Design (Standard Pitch Deck)

### Slide 1 — Title
- Product name: 44-60pt, dominant
- Tagline: 24-30pt, underneath
- Clean background (solid color, subtle gradient, or hero image)
- **Nothing else.** No date, no team name, no logo.

### Slide 2 — Problem
- **Best:** Single devastating statistic as full-slide statement
- **Good:** 3 metric callout boxes quantifying the pain
- **Never:** 5 bullet points explaining the problem

### Slide 3 — Solution
- **Best:** Product screenshot/mockup with 3 callout labels
- **Good:** Icon grid showing 4-6 capabilities (icon + 2-3 words each)
- **Alt:** Before/After side-by-side comparison
- **Never:** A paragraph or bullet list describing features

### Slide 4 — Market
- **Best:** Concentric circles (TAM → SAM → SOM) with dollar amounts
- **Good:** 3 metric callout boxes with market numbers + CAGR arrow
- **Never:** Bullet list defining TAM/SAM/SOM

### Slide 5 — How It Works
- **Best:** 4-5 step numbered horizontal flow
- **Good:** Product screenshots with annotation callouts
- **Never:** Text description of the user journey

### Slide 6 — Competition
- **Best:** 2x2 quadrant positioning matrix
- **Good:** Feature comparison grid (checkmarks, not text)
- **Never:** Bullet list of competitor weaknesses

### Slide 7 — Financials
- **Best:** Single line chart (revenue trajectory) + breakeven callout
- **Good:** 3 metric callouts (Y1 Rev, Y2 Rev, Y3 Rev) with GM%
- **Table OK only if:** ≤ 4 columns, ≤ 4 rows, large font, one highlight color
- **Never:** 6x6 P&L table crammed on a slide

### Slide 8+ — The Ask
- **Big number centered** ($750K) — this is the focal point
- Use of funds as horizontal bar or simple donut
- 2-3 milestone bullets max (these are the only acceptable "bullets" in the entire deck)
- Forward-looking close: "Positioned for Series A at $8-10M"

---

## Output Format

For each slide, output a structured spec that Claude (on competition day) or fill_presentation.py can consume:

```yaml
slides:
  - layout: "Title Slide"
    headline: "PawPath"
    subhead: "Trusted pet care, one tap away"
    visual: none

  - layout: "Title and Content"
    headline: "42% of Pet Owners Can't Find Reliable Care"
    visual: "statement"
    content: |
      42% of pet owners delay travel
      because they can't find
      trustworthy care.
      — APPA, 2024

  - layout: "Title and Content"
    headline: "Complete Pet Care in One App"
    visual: "icon_grid_2x3"
    content: |
      🔍 Smart Match — AI-powered provider pairing
      🏥 Vet Telehealth — Built-in escalation
      📱 One-Tap Booking — Instant confirmation
      ✅ Vetted Providers — Background checked
      📊 Care Reports — Photos + notes
      ⭐ Quality Scored — 4.0 minimum maintained
```

---

## Quality Check Before Handoff

- [ ] **Headline test:** Read just the headlines in order — do they tell a complete story?
- [ ] **Word count:** No slide exceeds 40 words (excluding source citations)
- [ ] **Zero bullet lists:** Every slide uses a visual pattern (callouts, icon grid, flow, chart, statement)
- [ ] **Data sourced:** Every number has a [Source] citation
- [ ] **Font test:** Would all text be legible at 24pt? If not, cut words
- [ ] **Squint test:** Squint at the slide — can you get the message from the visual shape alone?
- [ ] **P&L consistency:** Financial numbers match synthesis.md exactly
- [ ] **Product name + tagline:** Consistent across all slides
