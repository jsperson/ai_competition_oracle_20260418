# Prompt 06 — One-Pager / Executive Summary

**When:** After slide copy (minute 100-110)
**Time budget:** 10 minutes
**Input:** `research/synthesis.md`
**Output:** Copy for the one-pager template (`onepager.pptx`) or a standalone Markdown document

---

## Instructions

Generate a dense, single-page executive summary. This is the "leave-behind" — the thing a judge reads after the competition to remind themselves what you pitched. Every word must earn its space.

### One-Pager Structure

**Header:**
- Product name + "Executive Summary"

**Left column (60% width) — The Narrative:**

**PROBLEM** (2-3 sentences max)
- What's broken, for whom, quantified
- Use the strongest stat from research

**SOLUTION** (2-3 sentences max)
- What the product does
- Key differentiator in one phrase

**WHY NOW** (1-2 sentences)
- The timing argument
- Link to market shift or opportunity window

**Right column (40% width) — The Numbers:**

**3-YEAR PROJECTION** (mini table)
| | Y1 | Y2 | Y3 |
|---|---|---|---|
| Revenue | $X | $X | $X |
| EBITDA | ($X) | ($X) | $X |

(Simplified — just revenue and EBITDA, not full P&L)

**THE ASK**
- Amount + runway
- 2-3 milestone bullets

**Footer:**
- Source citations (abbreviated — "[1] Source, [2] Source...")

### Writing Rules

1. **No filler.** Every sentence must contain information. "We are excited to present" = delete.
2. **Lead with the number.** "$47B market growing 12% annually" not "The market is large and growing."
3. **Active voice.** "[Product] reduces X by Y%" not "X can be reduced by Y%."
4. **Specific > vague.** "Serves 50,000 SMBs in the Midwest" not "Targets small businesses."
5. **One page means one page.** If it doesn't fit, cut — don't shrink the font.

### Alternative Output: Markdown Document

If the challenge calls for a written exec summary instead of a slide:

```markdown
# [Product Name] — Executive Summary

## The Opportunity
[Problem + market size in 2-3 sentences]

## Our Solution
[Product description + differentiation in 2-3 sentences]

## Market
[TAM/SAM/SOM + growth rate]

## Financial Summary
[Simplified 3-year projection table]

## The Ask
[$X for Y months — milestone-driven]

## Team
[1 sentence per team member]

---
Sources: [numbered list]
```

Convert to PDF via Pandoc if needed:
```bash
pandoc research/exec_summary.md -o out/exec_summary.pdf --pdf-engine=wkhtmltopdf
```

### Output
Provide copy mapped to onepager.pptx placeholder names:
```
onepager_title: "[Product Name] — Executive Summary"
onepager_problem: [problem text]
onepager_solution: [solution text]
onepager_why_now: [why now text]
onepager_pnl: [mini table data]
onepager_ask_number: "$X.XM"
onepager_ask_detail: [use of funds + runway]
onepager_citations: [abbreviated source list]
```
