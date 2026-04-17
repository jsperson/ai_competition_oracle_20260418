# Prompt 00 — Challenge Triage

**When:** Immediately after challenge drops (09:30)
**Time budget:** 5 minutes
**Input:** Raw challenge text from organizers
**Output:** Triage decision — which templates, frameworks, P&L skeleton, and pipeline to use

---

## Instructions

Read the challenge text carefully. Answer these questions:

### 1. What are the required deliverables?
List every deliverable mentioned. For each one, identify which template to use:

| Deliverable Type | Template |
|---|---|
| Pitch deck (5 slides or "short") | `templates/deck_5slide.pptx` |
| Pitch deck (no slide limit or 8+) | `templates/deck_10slide.pptx` |
| Presentation (vague/unknown count) | `templates/deck_flex.pptx` |
| Executive summary / one-pager | `templates/onepager.pptx` |
| Workflow / architecture / diagram | `templates/diagram_frame.pptx` + Mermaid |
| Business plan / research report | Markdown → Pandoc → PDF |
| Technical walkthrough | Markdown → Pandoc → PDF |

### 2. What type of business is this?
Pick the closest P&L skeleton:

| Business Type | Skeleton |
|---|---|
| Software subscriptions, recurring revenue | `reference/pnl_skeletons/saas.md` |
| Two-sided platform, transactions | `reference/pnl_skeletons/marketplace.md` |
| Physical product, manufacturing | `reference/pnl_skeletons/hardware.md` |
| Consulting, agency, professional services | `reference/pnl_skeletons/services.md` |
| Government/nonprofit | Adapt services.md (grants replace revenue) |
| Hybrid | Pick primary + note secondary revenue stream |

### 3. Is there a dataset provided?
- **Static files (CSV, PDF, Excel) → File mode.** Use `prompts/01b_ingest.md` to process data first, then research.
- **Live API endpoints → API mode.** Use `prompts/01c_api_ingest.md` to pull and catalog data.
- **Both files + APIs →** Run both `01b` and `01c` in parallel.
- **No data → Research mode.** Use `prompts/02_research.md` to gather data from web sources.
- **Data + research needed →** Ingest first, then supplement with research.

### 4. What analysis frameworks apply?
Check all that fit:
- [ ] TAM/SAM/SOM (market sizing asked for or implied)
- [ ] SWOT (strategic analysis or competitive positioning)
- [ ] Porter's Five Forces (industry analysis)
- [ ] JTBD (customer/problem framing)

### 5. Time allocation
Given the deliverables, propose a time split. Standard template:

| Phase | Minutes | Notes |
|---|---|---|
| Triage | 5 | This prompt |
| Research / Ingest | 30-40 | Heaviest phase |
| Synthesis | 20-30 | Structure all findings |
| Deliverable generation | 20-30 | Fill templates, render diagrams |
| Review + polish | 15-20 | Scott reviews, adjusts |
| Theme swap + final render | 5 | After Kelly/DJ drop colors |
| **Total** | ~120 min | Leave buffer for surprises |

### 6. What financial framing does the challenge need?

| Challenge says... | Use |
|---|---|
| "Build a business" / "investor pitch" / "funding ask" / "3-year projection" | `prompts/04_pnl.md` (startup/investor) |
| "Allocate $X" / "budget" / "how would you spend" / government contract | `prompts/04b_budget.md` (fixed-fund allocation) |
| "Demonstrate ROI" / "justify renewal" / "prove viability" | `prompts/04c_roi.md` (renewal/impact) |
| Combination | Use multiple — they're complementary |

### 7. Does the challenge need a timeline or a workflow (or both)?

| Challenge asks for... | Use |
|---|---|
| Process flow, escalation path, how-it-works | `prompts/07_workflow.md` (flowchart) |
| 30/60/90-day plan, execution roadmap, phased timeline | `prompts/07b_timeline.md` (Gantt/timeline) |
| Both | Use both |

### 8. Should we build a dashboard?

A dashboard is worth building when there's data to visualize — numbers, trends, comparisons. Skip if the challenge is purely qualitative.

- **Yes** → `prompts/05d_dashboard.md` during Phase 5. Note which chart types match the data (line for trends, doughnut for allocation, bar for comparison).
- **No** → Skip. Don't build a dashboard just to have one.

### 9. Output
State the plan clearly:
```
TRIAGE RESULT:
- Deliverables: [list with template assignments]
- Business type: [type] → [skeleton file]
- Data mode: [files / APIs / both / research only]
- Financial framing: [investor / budget allocation / ROI / combo]
- Diagram type: [workflow / timeline / both / none]
- Dashboard: [yes — chart types: line, doughnut, etc. / no]
- Frameworks: [list]
- Time plan: [as above, adjusted]
- Key risk: [one thing most likely to go wrong]

Ready to proceed with: [next prompt number]
```

Get Scott's approval on the triage before moving to the next step.
