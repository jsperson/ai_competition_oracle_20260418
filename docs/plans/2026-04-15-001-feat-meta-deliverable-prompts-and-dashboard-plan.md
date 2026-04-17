---
title: "feat: Meta-Deliverable Prompt Generator + HTML Dashboard"
type: feat
status: active
date: 2026-04-15
origin: docs/brainstorms/2026-04-15-meta-deliverable-prompts-requirements.md
---

# Meta-Deliverable Prompt Generator + HTML Dashboard

## Overview

Build two new pipeline prompts and update the playbook to support multi-format deliverable production on competition day. The meta-prompt reads what Claude Code already produced and generates paste-ready prompts for Claude in Excel and Claude in PowerPoint. The dashboard prompt has Claude Code generate a self-contained HTML visualization. Both pull from synthesis.md to ensure numerical consistency across all artifacts.

## Problem Statement

The Oracle pipeline produces core deliverables (deck, one-pager, diagrams) but judges reward volume, polish, and consistency. Scott's edge is systematic production — the same story told through complementary formats (slides, spreadsheet, dashboard) signals rigor. Currently there's no bridge from the pipeline's outputs to the specialized Office add-in tools, and no HTML dashboard capability at all.

(see origin: `docs/brainstorms/2026-04-15-meta-deliverable-prompts-requirements.md`)

## Proposed Solution

Three deliverables, ordered by dependency:

### Deliverable 1: `prompts/05d_dashboard.md` — HTML Dashboard Prompt

Standard pipeline prompt. Claude Code executes directly during Phase 5 (Produce).

**What it does:**
- Reads synthesis.md + any API/dataset outputs in `research/`
- Instructs Claude Code to generate a single self-contained HTML file
- Chart.js via CDN (`chart.js@4.4.7` from jsDelivr) — zero install
- Apple/Ive aesthetic: CSS custom properties, system font stack, card-based layout, subtle shadows
- Data embedded as inline JavaScript arrays (no fetch, no external files)
- Reads `team/theme.json` for brand colors if available, tasteful defaults if not

**Dashboard components** (meta-prompt recommends which to include, but standard set):
- Summary cards grid (3-4 key metrics from synthesis.md `Key Metrics` section)
- Primary chart (type depends on challenge — line for trends, bar for comparisons, doughnut for allocation)
- Secondary chart (different view of same data)
- Data table (sortable, from dataset or synthesis numbers)
- Interactive controls (filter pills, chart type toggle) if data supports it

**Proven pattern to replicate:** Scott's utility bill analyzer dashboard at:
`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/scott/Archive/Education/Newman/March 5 2026 Meetup Talk "Be your own data engineer"/2 - bill_analysis/index_all.html`

Key patterns from that file:
- Single HTML file, 1,119 lines, all inline
- Chart.js 4.4.7 via jsDelivr CDN
- `:root` CSS custom properties for theming
- Global state object → `renderAll()` on state change
- Charts destroyed and recreated on state change
- `responsive: true, maintainAspectRatio: false` in fixed-height wrapper divs
- Pill-style toggle controls for filtering

**Output:** `out/dashboard.html` — opens in any browser, no server needed.

**Prompt format:** Match existing conventions — header block (When/Time budget/Input/Output), step-based instructions, structured output block, quality checklist.

### Deliverable 2: `prompts/10_meta_deliverables.md` — Meta-Prompt Generator

Runs after Phase 5 production is complete. Reads everything produced so far and generates paste-ready prompts.

**What it does:**

Step 1 — **Inventory**: Scan `research/synthesis.md` and `out/` directory. Catalog what exists (deck, one-pager, diagrams, dashboard, budget, P&L, timeline).

Step 2 — **Recommend**: Based on challenge type and what was produced, recommend additional artifacts:

| If synthesis.md contains... | Recommend |
|---|---|
| 3-Year Financial Projection | Excel: Interactive P&L model (judges change assumptions, numbers recalculate) |
| Budget Allocation | Excel: Budget allocation workbook with category breakdown and contingency calculator |
| ROI metrics | Excel: ROI scenario calculator (plug different inputs, see impact) |
| Market Size (TAM/SAM/SOM) | Excel: Market sizing model with adjustable parameters |
| Dataset/API data | Excel: Data analysis workbook with pivot-style summaries |
| Any slide deck | PowerPoint: Context-aware polish prompt (replaces generic 08_polish.md) |

Step 3 — **Sequence**: Order recommendations by priority with time estimates:
```
RECOMMENDED ARTIFACTS:
Priority 1: PowerPoint deck polish (5-10 min) — highest visual impact
Priority 2: [Most relevant Excel model] (10-15 min) — backs up the deck
Priority 3: [Second Excel model if applicable] (10-15 min) — depth signal
Stop here if < 15 min remain.
Priority 4: [Additional artifact] (10 min) — bonus
```

Step 4 — **Generate prompts**: For each recommended artifact, produce a paste-ready prompt block.

**PowerPoint prompt generation:**
- Read the actual slide headlines and content from the deck (via synthesis.md slide copy or by scanning `out/*.pptx`)
- Generate slide-specific polish instructions referencing real content, not placeholders
- Include the Instructions field text (set once in sidebar) and the main prompt
- Reference the product name, industry, color palette from synthesis.md/theme.json
- Subsumes `08_polish.md` entirely (see origin: R8)

**Claude in Excel prompt generation:**
- Include exact numbers from synthesis.md (revenue figures, budget line items, KPI targets)
- Specify cell layout, formula logic, chart types
- Include formatting instructions (number formats, headers, conditional formatting)
- Each prompt is self-contained — paste into Claude in Excel and it builds the model

**Fallback path (R9):**
- Step 0 asks: "Are Claude in Excel and Claude in PowerPoint add-ins available? (Check at 08:30 setup)"
- If YES → generate add-in prompts (primary path)
- If NO → generate Claude Code instructions instead:
  - Excel fallback: Python script using openpyxl to produce formatted `.xlsx` with charts
  - PowerPoint fallback: Manual polish checklist + specific python-pptx enhancement instructions

**Output format:**
```
META-DELIVERABLE RECOMMENDATIONS:

Add-in status: [available / unavailable]

## Priority 1: PowerPoint Deck Polish
Time: 5-10 min
Tool: Claude in PowerPoint [or: Manual polish + python-pptx]

### Instructions Field (paste into sidebar):
[text block]

### Prompt (paste into chat):
[text block]

---

## Priority 2: [Excel Model Name]
Time: 10-15 min
Tool: Claude in Excel [or: Claude Code with openpyxl]

### Prompt:
[text block]

---
[etc.]
```

### Deliverable 3: PLAYBOOK.md + Pipeline Updates

**PLAYBOOK.md changes:**
- Add `05d_dashboard.md` to the prompts list and Phase 5 (Produce)
- Add `10_meta_deliverables.md` as a new Phase 5c (after production, before theme swap)
- Remove `08_polish.md` from Phase 6 (subsumed by meta-prompt)
- Update priority order: (1) slide deck, (2) one-pager, (3) diagram, (4) dashboard, (5) Excel models, (6) video
- Add to pre-flight checklist: openpyxl installed, Claude in Excel/PowerPoint add-in availability check, Chart.js CDN accessible
- Add to emergency procedures: "Add-ins unavailable" fallback

**requirements.txt:**
- Add `openpyxl>=3.1.0`

**00_triage.md:**
- Add dashboard recommendation to triage output (new field: `Dashboard: [yes with chart types / no]`)

## Acceptance Criteria

- [ ] `prompts/05d_dashboard.md` follows existing prompt conventions (header block, steps, quality checklist)
- [ ] `prompts/05d_dashboard.md` references the utility bill analyzer pattern explicitly
- [ ] `prompts/10_meta_deliverables.md` reads synthesis.md structure and adapts recommendations to challenge type
- [ ] `prompts/10_meta_deliverables.md` generates paste-ready prompts with real numbers baked in (no placeholders requiring manual fill)
- [ ] `prompts/10_meta_deliverables.md` includes dual-path (add-in primary, Claude Code fallback)
- [ ] `prompts/10_meta_deliverables.md` sequences recommendations with time estimates
- [ ] PowerPoint prompt output replaces `08_polish.md` with context-aware instructions
- [ ] PLAYBOOK.md updated with new prompts in execution sequence
- [ ] `requirements.txt` includes openpyxl
- [ ] openpyxl installs cleanly in the existing venv
- [ ] `00_triage.md` updated with dashboard recommendation field

## Implementation Phases

### Phase 1: Dependencies + Dashboard Prompt (30 min)

1. Add openpyxl to `requirements.txt` and install in venv
2. Read the utility bill analyzer HTML file for pattern extraction
3. Write `prompts/05d_dashboard.md`
4. Verify prompt follows conventions

### Phase 2: Meta-Deliverable Prompt (45 min)

1. Write `prompts/10_meta_deliverables.md` — the most complex deliverable
2. Include the recommendation engine logic (synthesis.md field → artifact mapping)
3. Include PowerPoint prompt generation templates
4. Include Excel prompt generation templates
5. Include fallback path instructions
6. Include sequencing and time estimate guidance

### Phase 3: Pipeline Integration (15 min)

1. Update PLAYBOOK.md — add new prompts, remove 08_polish.md reference, update priority order, update pre-flight checklist
2. Update `00_triage.md` — add dashboard recommendation field
3. Verify all cross-references are consistent

### Phase 4: Verification (10 min)

1. Read through all new/modified files for consistency
2. Verify synthesis.md section references match the actual schema
3. Verify the prompt numbering and naming is consistent across PLAYBOOK.md and the prompts directory

## Dependencies & Risks

- **openpyxl charts**: openpyxl can produce formatted spreadsheets with formulas, but chart generation is limited compared to Excel native. The fallback path may produce functional-but-ugly spreadsheets. Acceptable — judges care more about the numbers than Excel aesthetics.
- **Chart.js CDN**: Requires internet on competition day. Groover Labs has WiFi but if it's flaky, the dashboard won't render charts. Mitigation: include a `<noscript>` fallback with a static data table, or inline the Chart.js source (adds ~200KB to the file).
- **Claude in Excel/PowerPoint outage**: Active OAuth outage as of 2026-04-15. Fallback path exists. Scott checks add-in availability at 08:30 setup.
- **Time pressure**: The meta-prompt adds a new phase (~15-20 min for paste-and-run). Must be worth the time. The priority sequencing addresses this — Scott stops when time runs out.

## Sources & References

### Origin

- **Origin document:** [docs/brainstorms/2026-04-15-meta-deliverable-prompts-requirements.md](../brainstorms/2026-04-15-meta-deliverable-prompts-requirements.md) — Key decisions: meta-prompt recommends (not auto-generates), paste-ready prompts, dual-path execution, volume = same story multiple formats, 08_polish.md subsumed.

### Internal References

- Utility bill analyzer (dashboard pattern): `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/scott/Archive/Education/Newman/March 5 2026 Meetup Talk "Be your own data engineer"/2 - bill_analysis/index_all.html`
- Synthesis.md schema: `prompts/03_synthesis.md`
- Current polish prompt (being replaced): `prompts/08_polish.md`
- Slide design guide: `reference/slide_design_guide.md`
- Template strategy: `templates/TEMPLATE_STRATEGY.md`
- Existing scripts: `scripts/fill_presentation.py`, `scripts/swap_theme.py`
