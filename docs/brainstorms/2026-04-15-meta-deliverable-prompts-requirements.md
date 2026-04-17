---
date: 2026-04-15
topic: meta-deliverable-prompts
---

# Meta-Deliverable Prompt Generator + HTML Dashboard Prompt

## Problem Frame

The Oracle pipeline produces core deliverables (deck, one-pager, diagrams, budget/P&L) via Claude Code, but the competition rewards volume, polish, and consistency across multiple formats. Judges spend seconds per artifact — multiple complementary views of the same story (spreadsheet that backs the deck, dashboard that visualizes the data, polished slides) signal rigor and depth.

Scott's edge is systematic production, not MBA expertise. The pipeline already generates consistent content from a single synthesis.md. What's missing is a bridge that takes those outputs and generates ready-to-paste prompts for Claude in PowerPoint (polish) and Claude in Excel (supporting models), plus a standard pipeline prompt for Claude Code to produce HTML dashboards.

## Requirements

- R1. **Meta-deliverable prompt (`10_meta_deliverables.md`)** reads synthesis.md and all production outputs, then recommends which additional artifacts to create based on the challenge type (investor pitch, government contract, hybrid, etc.)
- R2. For each recommended artifact, the meta-prompt generates a **ready-to-paste prompt** — Scott copies it directly into Claude in PowerPoint or Claude in Excel with zero editing.
- R3. Recommendations are **sequenced by priority with time estimates**, so Scott knows what to produce first and where to stop if time runs out.
- R4. Every generated prompt **pulls numbers and content from synthesis.md**, ensuring all artifacts tell the same story with the same figures. No prompt should require Scott to manually re-enter data.
- R5. The meta-prompt covers **Claude in PowerPoint** prompts (deck polish, visual enhancement, chart generation) and **Claude in Excel** prompts (P&L models, budget allocations, ROI calculators, data analysis workbooks — whichever are relevant).
- R6. **HTML dashboard prompt (`05d_dashboard.md`)** is a standard pipeline prompt that Claude Code executes directly — not part of the meta-prompt. Produces a self-contained HTML file with embedded CSS/JS that visualizes key data from the challenge.
- R7. The meta-prompt's recommendations adapt to what was actually produced. If there's no P&L (because it was a budget allocation challenge), it doesn't recommend an investor P&L model in Excel.
- R8. The existing `08_polish.md` PowerPoint prompt is subsumed by the meta-prompt's PowerPoint output. The meta-prompt should generate a more targeted polish prompt based on the actual deck content, not a generic template.
- R9. **Fallback path:** If Claude in Excel or Claude in PowerPoint add-ins are unavailable (OAuth outage, etc.), the meta-prompt generates alternative prompts for Claude Code to produce the same artifacts directly — `.xlsx` via openpyxl, deck polish via python-pptx. Same recommendations, different execution path.

## Success Criteria

- On competition day, running the meta-prompt after production takes < 5 minutes and produces paste-ready prompts
- Every Excel/PowerPoint artifact is numerically consistent with the deck and one-pager
- A judge who reads the deck, opens the spreadsheet, and views the dashboard sees the same story reinforced three ways
- Scott never has to manually transcribe numbers between artifacts
- If add-ins are down, the fallback path produces equivalent artifacts with no more than 5 minutes additional overhead

## Scope Boundaries

- The meta-prompt does not produce content itself — it generates prompts for other tools (or fallback instructions for Claude Code)
- The HTML dashboard prompt (05d) is a separate, standalone pipeline prompt
- No changes to prompts 00-07b or 09 — this layers on top of existing pipeline
- Does not cover Muse or Architect track deliverables

## Key Decisions

- **Meta-prompt recommends, Scott approves:** The prompt analyzes outputs and suggests artifacts, not auto-generates. Scott picks which to produce based on time remaining.
- **Excel and PowerPoint prompts are paste-ready:** Zero editing required. The meta-prompt bakes in product names, dollar amounts, KPIs, and chart specifications.
- **HTML dashboard is a Claude Code prompt, not a meta-prompt output:** Claude Code builds it directly because Scott already has a proven workflow for this (utility bill analyzer pattern).
- **Volume strategy is "same story, multiple formats":** Not more deliverables covering more ground, but the same content presented through complementary lenses.
- **08_polish.md is replaced by meta-prompt output:** The meta-prompt generates a context-aware PowerPoint polish prompt that's better than a static template.
- **Dual-path execution:** Primary path uses Claude in Excel/PowerPoint add-ins. Fallback path uses Claude Code with openpyxl/python-pptx. Scott checks add-in availability at setup (08:30) and tells the meta-prompt which path to use.

## Dependencies / Assumptions

- Claude in Excel and Claude in PowerPoint add-ins are installed (confirmed 2026-04-15)
- Add-in availability is uncertain — OAuth outage active as of 2026-04-15. May or may not be resolved by 2026-04-18.
- synthesis.md structure remains stable (the meta-prompt parses it)
- Scott has PowerPoint and Excel installed locally (confirmed)
- openpyxl is available in the repo venv (needs verification — may need to add to requirements.txt)

## Outstanding Questions

### Resolve Before Planning

*None — blocking question resolved. Add-ins installed, fallback path covers outage risk.*

### Deferred to Planning

- [Affects R6][Needs research] What's the best HTML dashboard pattern for competition use? Single-file with Chart.js? The utility bill analyzer approach? Need to look at what Scott built before and replicate the pattern.
- [Affects R5][Needs research] What are Claude in Excel's actual capabilities and limits in 2026? Can it build formulas, charts, pivot tables? The prompt needs to stay within what the tool can do.
- [Affects R2][Technical] How much of synthesis.md content should the meta-prompt inline into generated prompts vs. reference by section? Inlining is safer (paste-ready) but verbose.
- [Affects R9][Technical] Verify openpyxl is in requirements.txt and can produce formatted spreadsheets with charts.

## Next Steps

→ `/ce:plan` for implementation — three deliverables: `10_meta_deliverables.md`, `05d_dashboard.md`, and PLAYBOOK.md updates.
