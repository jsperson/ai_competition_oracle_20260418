# Prompt: Build Oracle Track Templates in PowerPoint

Paste this into Claude-for-PowerPoint (or any agent that can drive PowerPoint directly). It will produce the template files this framework needs.

---

## Context

I'm building a template library for a competition where I'll generate pitch decks, one-pagers, and business documents under a 3-hour time pressure. The actual challenge topic and required deliverables are unknown until competition day. The templates must:

1. Look professional and investor-credible
2. Have **deterministic, replaceable marker colors** so I can swap brand colors in 10 seconds via a script (details below)
3. Use **only explicit RGB values** on every shape — never theme colors, never "Accent 1", never "Background 2". Direct hex only.
4. Work with `python-pptx` content fill via named placeholders

## Critical Rule: Marker Colors

Do not use PowerPoint theme colors anywhere. Instead, use these exact hex values as placeholders throughout the templates:

| Role | Marker Hex | What it represents |
|---|---|---|
| Primary (brand/headers) | `#FF00FF` (magenta) | Main brand color |
| Secondary (accent fills) | `#00FFFF` (cyan) | Secondary brand color |
| Accent (highlights, CTAs) | `#FFFF00` (yellow) | Pop/accent color |
| Text (body/headlines) | `#111111` (near-black) | Body text |
| Background | `#FFFFFF` (white) | Slide background |

These deliberately ugly marker colors will be find-and-replaced at competition time with the team's actual brand palette. **Every colored shape, text run, line, and fill must use one of these exact values.** No gradients, no theme references, no "use darker variant."

## Fonts

- Headers: **Inter** (or Aptos/Calibri as fallback — pick one and use it consistently)
- Body: same family, smaller
- No more than 2 font sizes per slide when possible

## Slide Dimensions

Widescreen 16:9 (13.33" × 7.5") for all decks and the one-pager uses 16:9 landscape at the same dimensions.

---

## Deliverable 1: `deck_5slide.pptx`

A 5-slide investor pitch deck template. Slides:

1. **Title** — product name (large), tagline (smaller), subtle brand color block
2. **Problem / Solution** — two-column layout, problem left, solution right, header band in primary color
3. **Market & Differentiation** — top half market sizing (room for a TAM/SAM/SOM visual or 3-bullet summary), bottom half competitive differentiation (3-4 bullets)
4. **3-Year P&L** — table placeholder: Year 1 broken into 4 quarters + Years 2 and 3 annual. Rows for Revenue, Gross Margin, OpEx, EBITDA. Clean, no clutter.
5. **Funding Ask** — big number (ask amount), use of funds (3-4 bullets), 18-month runway statement, team credibility note at bottom

## Deliverable 2: `deck_10slide.pptx`

Full Sequoia-style 10-slide pitch deck for challenges with no slide-count restriction. Slides:

1. Title
2. Problem
3. Solution
4. Why Now
5. Market Size
6. Competition
7. Product
8. Business Model
9. Team
10. Funding Ask

Same visual language as the 5-slide version — consistent headers, marker colors, and placeholder conventions.

## Deliverable 3: `deck_flex.pptx`

Minimal 3-slide skeleton for arbitrary challenges — title, one blank content slide, closing/CTA. I'll duplicate the content slide as needed at competition time.

## Deliverable 4: `onepager.pptx`

Landscape one-page executive summary. Single slide, dense but clean:

- Header band: product name + tagline
- Left column (~60%): Problem → Solution → Why Now narrative
- Right column (~40%): 3-year P&L mini-table, ask amount, contact placeholder
- Footer: sources/citations line

## Deliverable 5: `diagram_frame.pptx`

Single-slide template containing just a header band and a large centered picture placeholder (roughly 10" × 5.5"). I'll drop externally-rendered diagram PNGs into this placeholder.

---

## Placeholder Naming

Every text placeholder and picture placeholder should have a **descriptive name** I can find via `python-pptx`. Examples:
- `title_product_name`
- `title_tagline`
- `problem_bullets`
- `solution_bullets`
- `pnl_table` (use an actual table shape, not text)
- `funding_ask_number`
- `funding_use_of_funds`
- `onepager_narrative`
- `onepager_pnl`
- `diagram_image`

Rename the placeholders in the Selection Pane if PowerPoint gives them generic names like "TextPlaceholder 3".

---

## What to Produce

Create all five files and save them to the current folder:

1. `deck_5slide.pptx`
2. `deck_10slide.pptx`
3. `deck_flex.pptx`
4. `onepager.pptx`
5. `diagram_frame.pptx`

After each file, show me one representative slide as a screenshot or description so I can verify the marker colors and layout before moving to the next.

## Constraints & Taste Notes

- **Clean over clever.** These are investor-credible templates, not design showcases. Lots of whitespace. No decorative noise.
- **No stock imagery, no icons yet** — icons can come in a later pass once we know the challenge.
- **No animations, no transitions.** Judges open and read.
- **No footers with slide numbers on the title/closing slides**, but yes on content slides.
- **High contrast.** Marker text color on marker background must be WCAG AA readable.

## Verification Checklist

After building, confirm:

- [ ] Every colored element uses one of the 5 marker hex values exactly
- [ ] No theme color references anywhere (check the XML if you can)
- [ ] All placeholders have descriptive names
- [ ] Both decks share the same visual language
- [ ] Opens cleanly in PowerPoint with no format warnings

---

## Why All These Rules

This template pairs with a Python script (`scripts/swap_theme.py`) that unzips the .pptx, runs find-and-replace on the marker hex values across all XML files, and rezips. If a shape sneaks in with a theme color reference or an off-brand hex value, the swap fails silently and we end up with magenta in our final deliverable. The ugly marker colors are a feature — they make mistakes impossible to miss during dry runs.
