# Prompt 05 — Slide Copy Generation

**When:** After synthesis is approved (minute 85-100)
**Time budget:** 15 minutes
**Input:** `research/synthesis.md` + selected deck template
**Output:** Slide-by-slide copy ready to paste/fill into the template

---

## Instructions

Generate the text content for every slide in the selected deck template. Each slide should have a clear headline, supporting points, and any data callouts.

### Universal Slide Rules

1. **One idea per slide.** If you're making two points, you need two slides.
2. **Headline tells the story.** Read just the headlines in order — they should form a complete narrative.
3. **Data > claims.** "$2M ARR" beats "fast-growing." "87% retention" beats "sticky product."
4. **6 bullets max per slide.** If you need more, you're cramming.
5. **No full sentences in bullets.** Fragments with punch. The presenter talks; the slide supports.
6. **Source everything.** [Source: X] on every data point. Judges notice.

### Template: 5-Slide Deck (`deck_5slide.pptx`)

**Slide 1 — Title**
- Product name (from synthesis)
- Tagline (from synthesis)
- No other text

**Slide 2 — Problem & Solution**
- Left column (Problem): 3-4 bullets quantifying the pain
- Right column (Solution): 3-4 bullets describing the product
- Each bullet starts with a number or strong verb

**Slide 3 — Market & Differentiation**
- Top: TAM/SAM/SOM with numbers and one-line source
- Bottom: 3-4 differentiators, each one sentence

**Slide 4 — 3-Year P&L**
- Table fills directly from synthesis financial projection
- No additional copy needed — the numbers speak
- Optional: one-line annotation below table ("Path to profitability in Y3")

**Slide 5 — The Ask**
- Big number (funding amount)
- Use of funds (3-4 bullets with percentages)
- Runway statement
- Team credibility one-liner

### Template: 10-Slide Deck (`deck_10slide.pptx`)

**Slide 1 — Title:** Name + tagline
**Slide 2 — Problem:** 3-5 pain points, quantified
**Slide 3 — Solution:** Product description + key features (3-4)
**Slide 4 — Why Now:** 2-3 timing factors
**Slide 5 — Market Size:** TAM/SAM/SOM with sources
**Slide 6 — Competition:** Positioning matrix or "us vs. them" table
**Slide 7 — Product:** How it works (user journey or 3-step process)
**Slide 8 — Business Model:** Revenue streams + pricing + key metrics
**Slide 9 — Team:** Who and why they're credible (1 line each)
**Slide 10 — The Ask:** Amount + use of funds + milestones

### Template: Flex Deck (`deck_flex.pptx`)

Generate slides to match whatever the challenge requires. Use the content slide as a repeatable unit. Specify:
- How many content slides to create
- Title and content for each
- Which slide to put the closing CTA on

### Output Format

For each slide, output:

```
SLIDE [N]: [Template placeholder names]
---
headline: [slide title]
[placeholder_name]: |
  • Bullet one
  • Bullet two [Source: X]
  • Bullet three
[placeholder_name_2]: |
  • Content
```

This format maps directly to template placeholder names so fill_deck.py can consume it.

### Quality Check Before Handoff
- [ ] Read just the headlines in order — do they tell a story?
- [ ] Every data point has a source
- [ ] No slide has more than 6 bullets
- [ ] P&L table numbers match synthesis.md exactly
- [ ] Product name and tagline are consistent across all slides
