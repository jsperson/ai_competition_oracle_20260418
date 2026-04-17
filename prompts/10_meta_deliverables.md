# Prompt 10 — Meta-Deliverable Recommender

**When:** After Phase 5 (Produce) is complete — deck, one-pager, diagrams, and dashboard exist
**Time budget:** 5 minutes to generate recommendations; 15-30 minutes to execute them
**Input:** `research/synthesis.md` + everything in `out/` + `team/theme.json` (if available)
**Output:** Prioritized list of additional artifacts with paste-ready prompts for each

---

## Purpose

You've built the core deliverables. This prompt generates paste-ready prompts for **Claude in PowerPoint** (deck polish) and **Claude in Excel** (supporting models) that reinforce the same story with the same numbers. Every artifact you produce from here is a complementary view — judges see consistency across formats and read it as rigor.

---

## Step 0: Check Tool Availability

**Ask Scott at 08:30 setup:** "Are Claude in Excel and Claude in PowerPoint add-ins working?"

- **If YES** → Generate add-in prompts (primary path)
- **If NO** → Generate Claude Code fallback instructions (openpyxl for Excel, manual polish for PowerPoint)

Record the answer:
```
TOOL STATUS:
- Claude in PowerPoint: [available / unavailable]
- Claude in Excel: [available / unavailable]
```

---

## Step 1: Inventory What Exists

Scan `research/synthesis.md` and `out/`. Check which sections and files are present:

```
PRODUCTION INVENTORY:

Synthesis sections present:
- [ ] Financial Projection (3-year P&L)
- [ ] Budget Allocation
- [ ] ROI & Renewal Strategy
- [ ] Market Size (TAM/SAM/SOM)
- [ ] Competitive Landscape
- [ ] Key Metrics
- [ ] Operational Workflow
- [ ] Execution Timeline

Files in out/:
- [ ] Slide deck (.pptx)
- [ ] One-pager (.pptx)
- [ ] Workflow diagram (.png/.pptx)
- [ ] Timeline diagram (.png/.pptx)
- [ ] Dashboard (.html)
- [ ] Other: [list]

Theme colors: [from theme.json or "not yet available"]
```

---

## Step 2: Recommend Artifacts

Based on the inventory, recommend artifacts from this menu. Only recommend what's relevant — skip anything that doesn't map to what was produced.

### PowerPoint Polish (Always Recommended)

**Condition:** A slide deck exists in `out/`.
**Priority:** 1 (highest visual impact, fastest to execute)
**Time:** 5-10 minutes

### Excel: Interactive Financial Model

**Condition:** Synthesis contains `3-Year Financial Projection`.
**What it is:** Spreadsheet where judges change assumptions (growth rate, pricing, churn) and watch revenue/EBITDA recalculate. Shows the math is real.
**Priority:** 2

### Excel: Budget Allocation Workbook

**Condition:** Synthesis contains `Budget Allocation`.
**What it is:** Line-item budget with formulas. Judges adjust categories (shift $50K from tech to people) and see tradeoffs. Includes contingency calculator.
**Priority:** 2

### Excel: ROI Scenario Calculator

**Condition:** Synthesis contains `ROI & Renewal Strategy`.
**What it is:** Input different scenarios (more users, higher cost, shorter timeline) and see cost-per-outcome and impact metrics shift. Includes comparison to industry benchmarks.
**Priority:** 2

### Excel: Market Sizing Model

**Condition:** Synthesis contains `Market Size` with TAM/SAM/SOM.
**What it is:** Adjustable parameters (market penetration %, geographic expansion, pricing changes) flow through to revenue projections.
**Priority:** 3

### Excel: Data Analysis Workbook

**Condition:** Raw dataset or API data exists in `research/`.
**What it is:** Summary statistics, pivot-style breakdowns, and charts from the challenge data. Makes the data tangible.
**Priority:** 3

---

## Step 3: Sequence and Present

Output the recommendations in priority order with time estimates:

```
META-DELIVERABLE RECOMMENDATIONS:

Tool status: PowerPoint [available/unavailable] | Excel [available/unavailable]

Priority 1: PowerPoint Deck Polish (5-10 min)
  → [tool path based on availability]

Priority 2: [Most relevant Excel model] (10-15 min)
  → [tool path]

Priority 3: [Second model if applicable] (10-15 min)
  → [tool path]

--- STOP HERE IF < 15 MIN REMAIN ---

Priority 4: [Additional model] (10 min)
  → [tool path]

Total estimated time: [X] min for all, [Y] min for top 2
```

**Get Scott's approval on which to produce before generating prompts.**

---

## Step 4: Generate Prompts

For each approved artifact, generate a paste-ready prompt block. Scott copies and pastes with zero editing.

---

### PowerPoint Deck Polish — Add-In Path

Generate two blocks: the Instructions field (set once in sidebar) and the main prompt.

**Instructions field:**

Read the actual product name, industry, and color palette from synthesis.md and theme.json. Generate:

```
PASTE INTO CLAUDE IN POWERPOINT → INSTRUCTIONS FIELD:

You are polishing an investor pitch deck for a competition. Rules:
- Product: [PRODUCT NAME] — [TAGLINE]
- Industry: [INDUSTRY/DOMAIN]
- Color palette: primary [HEX], secondary [HEX], accent [HEX] (from theme.json or marker defaults)
- Minimum font size: 24pt body, 36pt headlines, 14pt source citations
- Sans-serif fonts only (use what's in the template)
- NO bullet point lists — convert any remaining to icon grids, metric callouts, or process flows
- Every slide must communicate through visual hierarchy, not reading
- Audience: competition judges spending ~10 seconds per slide
```

**Main prompt:**

Read the actual slide headlines from the deck (via synthesis.md or slide copy output). Generate slide-specific instructions:

```
PASTE INTO CLAUDE IN POWERPOINT → MAIN PROMPT:

Polish this [N]-slide pitch deck for [PRODUCT NAME]. It's a [DOMAIN]
[startup/program/initiative] pitching to competition judges.

SLIDE 1 — TITLE ("[ACTUAL HEADLINE]"):
- Product name dominant (60pt+), tagline secondary
- Clean background — subtle gradient or hero image
- [Specific instruction based on what's on the slide]

SLIDE 2 — PROBLEM ("[ACTUAL HEADLINE]"):
- The [ACTUAL STAT] should be enormous (100pt+) — visual anchor
- Convert any bullets to metric callout boxes
- [Specific instruction]

SLIDE 3 — SOLUTION ("[ACTUAL HEADLINE]"):
- Convert features to 2x3 icon grid or process flow
- Each: icon + bold title + one-line description
- [Specific instruction]

[Continue for each slide, referencing actual content...]

GLOBAL FIXES:
- Subtle fade transitions between slides
- Slide numbers (small, bottom-right, skip slide 1)
- Consistent corner radius and shadow on all cards/shapes
- High contrast — readable from 10 feet away
```

### PowerPoint Deck Polish — Fallback Path (Add-In Unavailable)

```
POWERPOINT FALLBACK — MANUAL POLISH CHECKLIST:

The add-in is unavailable. Polish manually in PowerPoint using these priorities:

1. FONT SIZE CHECK: Walk every slide. Nothing below 24pt body, 36pt headlines.
2. BULLET ELIMINATION: Find any remaining bullet lists → convert to:
   - Metric callout boxes (for numbers)
   - Icon grid (for features/capabilities)
   - Process flow (for steps/journey)
3. ALIGNMENT: Select all on each slide → Arrange → Align Center/Distribute
4. COLOR CONSISTENCY: Verify all shapes use the brand palette, not random colors
5. SLIDE NUMBERS: Insert → Slide Number → skip title slide
6. HEADLINE TEST: Read just the headlines in order — do they tell a story?

Estimated time: 10-15 min (vs 5-10 with add-in)
```

---

### Excel Models — Add-In Path

For each recommended Excel model, generate a paste-ready prompt with real numbers baked in.

**Template for Interactive Financial Model:**

```
PASTE INTO CLAUDE IN EXCEL:

Build an interactive 3-year financial projection model for [PRODUCT NAME].

INPUT ASSUMPTIONS (yellow cells — judges can change these):
- Monthly user growth rate: [X]% (current assumption from synthesis)
- Average revenue per user: $[X]/month
- Gross margin: [X]%
- Monthly OpEx: $[X]
- Customer acquisition cost: $[X]

CALCULATED OUTPUTS:
Year 1 (quarterly): Q1-Q4 Revenue, COGS, Gross Margin, OpEx, EBITDA
Year 2-3 (annual): same rows

Use these baseline numbers from our analysis:
- Y1 Revenue: $[EXACT NUMBER FROM SYNTHESIS]
- Y2 Revenue: $[EXACT NUMBER]
- Y3 Revenue: $[EXACT NUMBER]
- Y1 EBITDA: $[EXACT NUMBER]
- Breakeven: [QUARTER FROM SYNTHESIS]

FORMAT:
- Input cells: yellow background, blue font, unlocked
- Output cells: white background, black font, locked
- Headers: bold, [BRAND COLOR] background, white text
- Currency: $#,##0 (no decimals for large numbers)
- Percentages: 0.0%
- Add a line chart showing Revenue and EBITDA trajectories
- Title row: "[PRODUCT NAME] — Financial Model"
- Footer: "Source: AI Prompt Championship 2026 | [TEAM NAME]"
```

**Template for Budget Allocation Workbook:**

```
PASTE INTO CLAUDE IN EXCEL:

Build a budget allocation workbook for [PRODUCT NAME].
Total budget: $[EXACT AMOUNT FROM CHALLENGE]
Timeline: [EXACT TIMELINE FROM CHALLENGE]

BUDGET CATEGORIES (from our analysis):
[PASTE EXACT LINE ITEMS FROM SYNTHESIS BUDGET SECTION]

STRUCTURE:
Sheet 1 — "Budget Summary"
- Category, Allocated, % of Total, Spent to Date, Remaining
- Conditional formatting: green if under budget, red if over
- Doughnut chart showing allocation by category
- Total row must equal $[EXACT BUDGET] — use a validation formula

Sheet 2 — "Detailed Lines"
- Every line item from our budget with unit costs and quantities
- Formulas: quantity × unit cost = line total
- Category subtotals that feed Sheet 1

Sheet 3 — "Scenario Planner"
- Input cells: adjust any category ± 20%
- Auto-recalculates remaining budget and contingency
- Flags if total exceeds $[EXACT BUDGET]

FORMAT:
- Headers: [BRAND COLOR] background, white text
- Input cells: yellow background
- Currency: $#,##0
- Title: "[PRODUCT NAME] — $[AMOUNT] Budget Allocation"
```

**Template for ROI Scenario Calculator:**

```
PASTE INTO CLAUDE IN EXCEL:

Build an ROI calculator for [PRODUCT NAME].

BASELINE METRICS (from our analysis):
- People served: [NUMBER]
- Cost per outcome: $[NUMBER]
- Total budget: $[NUMBER]
- Industry benchmark cost: $[NUMBER] per [UNIT]
- Multiplier effect: $1 invested → $[X] total impact

SCENARIO INPUTS (yellow cells — judges adjust):
- Population reach %: [X]% (default from synthesis)
- Operational efficiency: [X]% (baseline)
- Timeline: [X] days
- Partnership count: [N]

CALCULATED OUTPUTS:
- Total people served (reach × population)
- Cost per person served (budget ÷ people)
- ROI ratio (impact value ÷ budget)
- Comparison to industry benchmark
- Renewal justification score (composite metric)

Add a bar chart comparing our cost-per-outcome to industry benchmarks.
Add a line showing how ROI improves as population reach increases.

FORMAT: Same as above — yellow inputs, brand-colored headers, currency formatting.
Title: "[PRODUCT NAME] — ROI Scenario Calculator"
```

---

### Excel Models — Fallback Path (Add-In Unavailable)

When Claude in Excel isn't available, Claude Code generates `.xlsx` files directly using openpyxl.

```
EXCEL FALLBACK — CLAUDE CODE INSTRUCTIONS:

The Claude in Excel add-in is unavailable. Generate the spreadsheet using Python:

1. Activate venv: source venv/bin/activate
2. Use openpyxl to create the workbook
3. Key openpyxl patterns:
   - wb = openpyxl.Workbook()
   - ws = wb.active
   - ws.title = "Sheet Name"
   - Formulas as strings: ws['B10'] = '=SUM(B2:B9)'
   - Number format: ws['B2'].number_format = '$#,##0'
   - Percentage: ws['C2'].number_format = '0.0%'
   - Bold headers: ws['A1'].font = Font(bold=True, color="FFFFFF")
   - Fill colors: ws['A1'].fill = PatternFill("solid", fgColor="[BRAND HEX without #]")
   - Column widths: ws.column_dimensions['A'].width = 25
   - Charts: from openpyxl.chart import LineChart, Reference
4. Save to out/[model_name].xlsx
5. Open to verify: open out/[model_name].xlsx

NUMBERS TO USE:
[Paste exact numbers from synthesis.md — same as the add-in prompt above]
```

For each recommended Excel model, provide the same data and structure as the add-in prompt, but wrapped in openpyxl instructions.

---

## Step 5: Verify Consistency

After all artifacts are produced, do a final cross-check:

```
CONSISTENCY CHECK:
- [ ] Deck revenue numbers match Excel model
- [ ] Deck budget numbers match Excel workbook
- [ ] Dashboard metrics match deck summary slide
- [ ] One-pager financials match Excel model
- [ ] Product name is identical everywhere
- [ ] Color palette is consistent across deck + dashboard + Excel headers
- [ ] Source citations appear in all artifacts
```

Flag any discrepancies to Scott immediately. Fix in the source artifact (synthesis.md), then regenerate the affected downstream artifact.

---

## Quick Reference: What Replaces What

| Old | New |
|---|---|
| `08_polish.md` (generic PowerPoint polish) | This prompt generates a **context-aware** polish prompt with real slide content |
| Manual Excel creation | This prompt generates a **paste-ready** Excel prompt with real numbers |
| No fallback for add-in outages | Dual-path: add-in primary, Claude Code fallback |

---

## Time Management

The meta-deliverables are **bonus artifacts**. They reinforce the core deliverables but don't replace them. If the deck isn't solid, skip everything here and polish the deck manually.

**Decision tree:**
- 30+ min remaining → Produce Priority 1 + Priority 2
- 15-30 min remaining → Produce Priority 1 only (PowerPoint polish)
- < 15 min remaining → Skip meta-deliverables, do manual polish, submit what you have
