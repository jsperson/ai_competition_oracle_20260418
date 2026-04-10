# Prompt 08 — PowerPoint Polish via Claude in PowerPoint

**When:** After deck is built and opened in PowerPoint (minute 110-120)
**Time budget:** 5-10 minutes
**Input:** The completed deck open in PowerPoint
**Output:** Polished, visually professional deck ready for submission

---

## What Claude in PowerPoint Can Do

Claude reads the slide master, layouts, fonts, and colors already in the deck. Key capabilities:

- **Convert bullets to visuals** — process flows, diagrams, charts (native editable objects, not images)
- **Generate native charts** — bar, line, pie charts from data
- **Edit specific slides** — refine layout, spacing, text without regenerating
- **Template-aware** — respects existing formatting, fonts, colors
- **Simplify text** — reduce word count while preserving meaning
- **Add visual elements** — shapes, connectors, layout improvements

**Models:** Switch to **Opus 4.6** for complex restructuring, **Sonnet 4.6** for light edits.

**Limitations:** 30MB file limit. No waterfall/Mekko/Gantt charts. Review all changes before finalizing.

---

## How to Use

1. Open the deck in PowerPoint
2. Activate Claude add-in (Tools > Add-ins on Mac, Home > Add-ins on Windows)
3. Sign in with Claude credentials
4. Set Instructions (sidebar) with brand/style preferences
5. Paste the polish prompt below
6. Review and accept changes slide by slide

---

## Instructions Field (Set Once)

Paste this into the **Instructions** field in the Claude add-in sidebar. It persists across the session:

```
You are polishing an investor pitch deck for a competition. Rules:
- Minimum font size: 24pt body, 36pt headlines, 14pt source citations
- Sans-serif fonts only (Helvetica Neue, Calibri, or whatever's in the template)
- Left-align body text, center headlines and large numbers
- 3-color palette: use the primary, secondary, and accent colors already in the deck
- NO bullet point lists — convert any remaining bullets to icon grids, metric callouts, or process flows
- Every slide must communicate its message through visual hierarchy, not reading
- Audience: competition judges spending ~10 seconds per slide
```

---

## Polish Prompt Template

Generate this prompt customized to the actual deck built. Scott pastes it into Claude in PowerPoint:

```
Polish this [N]-slide pitch deck for [PRODUCT NAME]. It's a [INDUSTRY] startup
pitching to competition judges. The deck already has content — I need visual
refinement, not content changes.

For each slide, please:

SLIDE 1 — TITLE ([PRODUCT NAME]):
- Ensure product name is dominant (60pt+), tagline is secondary
- Clean background with subtle depth (gradient or texture)
- Add an accent line or separator between name and tagline

SLIDE 2 — PROBLEM:
- The big statistic should be the visual anchor — make it huge (100pt+)
- Supporting text centered below, clean and readable
- Small metric callouts at bottom should feel secondary
- Convert any bullet points into metric callout boxes

SLIDE 3 — SOLUTION:
- Convert any bullet points into a 2x3 icon grid or process flow diagram
- Each capability should be: icon + bold title + one-line description
- Use cards or boxes to separate capabilities visually
- Equal spacing and alignment across all items

SLIDE 4 — MARKET:
- TAM/SAM/SOM should be large metric callout cards, not text
- Dollar amounts are the visual anchor (48pt+)
- Add concentric circles diagram or size comparison visual
- Growth rate callout should be prominent but below the main metrics

SLIDE 5 — HOW IT WORKS:
- Convert to a numbered process flow with connected steps
- Use native PowerPoint shapes with connectors/arrows
- 4-5 steps maximum, left-to-right flow
- Each step: number + title + one phrase

SLIDE 6 — FINANCIALS:
- Create a line chart showing revenue/GMV trajectory across 3 years
- Or use year-over-year metric cards with Year 3 highlighted
- Key takeaway number (Revenue by Y3, breakeven point) should be prominent
- Remove any dense tables — simplify to key numbers only

SLIDE 7 — THE ASK:
- Funding amount should be enormous (80pt+), centered
- Convert use-of-funds to a horizontal bar chart or donut chart
- Milestones as clean callout cards below
- Forward-looking statement at the bottom

GLOBAL FIXES:
- Add subtle fade transitions between slides
- Add slide numbers (small, bottom-right, skip slide 1)
- Ensure no text overflows containers
- Check all cards/shapes have consistent corner radius and shadow
- Verify high contrast for readability from 10 feet away
```

---

## Slide-Specific Quick Prompts

If the full prompt is too much at once, use these one-at-a-time:

| Select Slide | Prompt |
|---|---|
| Slide 2 | "Make the 42% statistic much larger — it should be the dominant visual element. Shrink the supporting text. Convert the bottom metrics into three clean callout boxes." |
| Slide 3 | "Turn these features into a 2×3 grid of cards. Each card should have an icon, bold title, and one-line description. Equal spacing." |
| Slide 4 | "Convert the market data into three large metric callout cards. Dollar amounts should be 48pt+. Add a growth arrow or trend indicator." |
| Slide 5 | "Convert this into a horizontal process flow with 4 connected steps using native shapes and connectors." |
| Slide 6 | "Create a line chart showing the revenue trajectory from Y1 through Y3. Highlight the breakeven point. Remove the table." |
| Slide 7 | "Make the $750K enormous. Convert the fund allocation into a horizontal bar chart. Add milestone callout boxes below." |

---

## Generating the Prompt on Competition Day

When the deck is ready and Scott opens it in PowerPoint:

1. Read the current deck structure (slide count, headlines, visual patterns)
2. Reference the color palette from the deck or `team/theme.json`
3. Customize the template above with actual product name, industry, slide content
4. Hand to Scott as a ready-to-paste block
5. **Say:** "Here's your polish prompt for Claude in PowerPoint. Paste the Instructions first, then the main prompt. Use Opus 4.6 for best results."

---

## Fallback: Manual Polish Checklist

If Claude in PowerPoint isn't available or produces poor results:

- [ ] All text readable at arm's length (no squinting)
- [ ] Consistent spacing between elements on every slide
- [ ] No text overflowing its box
- [ ] Slide numbers present (bottom-right, not on title slide)
- [ ] Colors consistent across all slides
- [ ] One clear focal point per slide
- [ ] Headlines tell a story when read in sequence
- [ ] Source citations present but not distracting
- [ ] No orphaned words (single word on a line by itself)
- [ ] No bullet lists anywhere — every list converted to a visual

---

## Sources

- [Claude for PowerPoint — Help Center](https://support.claude.com/en/articles/13521390-use-claude-for-powerpoint)
- [Claude for PowerPoint — Anthropic](https://claude.com/claude-for-powerpoint)
- [Claude for PowerPoint — Microsoft Marketplace](https://marketplace.microsoft.com/en-us/product/office/wa200010001)
