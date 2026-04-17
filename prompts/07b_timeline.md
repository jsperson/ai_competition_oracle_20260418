# Prompt 07b — Execution Timeline / Phased Plan

**When:** After or parallel with workflow diagram, when the challenge requires a time-bound execution plan
**Time budget:** 10 minutes
**Input:** `research/synthesis.md` (operational plan, budget allocation)
**Output:** Phased timeline as Mermaid Gantt + structured table, rendered to PNG

---

## When to Use This (Instead of 07_workflow.md)

| Challenge asks for... | Use |
|---|---|
| Process flow, escalation path, how-it-works | `07_workflow.md` (flowchart) |
| 30/60/90-day plan, implementation roadmap, execution timeline | This prompt (Gantt/timeline) |
| Both | Use both — they answer different questions |

---

## Instructions

### Step 1: Define Phases

Break the execution timeline into 3-5 phases. Common patterns:

**30/60/90-Day Plan:**
| Phase | Days | Focus |
|---|---|---|
| Foundation | 1-30 | Hire, build, partnerships |
| Launch | 31-60 | Go live, first users, iterate |
| Scale | 61-90 | Expand, optimize, prove ROI |

**Sprint-Based (Agile):**
| Phase | Duration | Focus |
|---|---|---|
| Discovery | Week 1-2 | Research, design, stakeholder alignment |
| Build | Week 3-6 | Core product, MVP |
| Pilot | Week 7-8 | Limited launch, feedback |
| Launch | Week 9-10 | Full rollout |
| Measure | Week 11-12 | KPI collection, reporting |

Adapt to the challenge's specific timeline. If they say "60 days to prove viability," your phases must fit in 60 days.

### Step 2: Populate Each Phase

For each phase, define:
- **Milestone:** What's done when this phase ends? (one sentence)
- **Key activities:** 3-5 specific tasks
- **Dependencies:** What must be true before this phase starts?
- **Budget burn:** How much of the total budget is consumed? (should match `04b_budget.md`)
- **Success signal:** How do you know this phase succeeded?

### Step 3: Generate Mermaid Gantt

```mermaid
gantt
    title [Project Name] — [N]-Day Execution Plan
    dateFormat YYYY-MM-DD
    axisFormat %b %d

    section Phase 1: Foundation
    Hire core team           :a1, 2026-01-01, 14d
    Partner agreements       :a2, 2026-01-01, 21d
    Technology setup         :a3, after a1, 7d
    Milestone: Team + tech ready :milestone, after a3, 0d

    section Phase 2: Launch
    Pilot deployment         :b1, after a3, 14d
    User onboarding          :b2, after a3, 21d
    Feedback collection      :b3, after b1, 7d
    Milestone: First users live  :milestone, after b2, 0d

    section Phase 3: Scale
    Expand coverage          :c1, after b2, 14d
    Optimize operations      :c2, after b3, 14d
    ROI reporting            :c3, after c2, 7d
    Milestone: Renewal-ready     :milestone, after c3, 0d
```

Adapt dates, durations, and labels to the actual challenge. Use realistic durations — judges know you can't hire a team in 3 days.

### Step 4: Generate Structured Table (Slide-Friendly)

The Gantt is for detail. The table is for the slide:

```markdown
## Execution Timeline

| Phase | Timeline | Milestone | Budget |
|---|---|---|---|
| 1. Foundation | Days 1-20 | Team hired, tech deployed, 3 partnerships signed | $X (XX%) |
| 2. Launch | Days 21-40 | Service live in [N] locations, [N] users onboarded | $X (XX%) |
| 3. Scale | Days 41-60 | Full coverage, KPIs measured, renewal report delivered | $X (XX%) |
| **Total** | **60 days** | **[Summary outcome]** | **$X (100%)** |
```

### Step 5: Render

Save Mermaid to `research/timeline.mmd`, render to PNG:
```bash
npx -p @mermaid-js/mermaid-cli mmdc -i research/timeline.mmd -o out/timeline.png -t neutral -w 2400
```

Width 2400 for Gantt charts — they need more horizontal space than flowcharts.

### Step 6: Integrate

- Add the structured table to `research/synthesis.md`
- The table feeds into `05_slides.md` (execution/roadmap slide)
- The Gantt PNG goes into `diagram_frame.pptx` or as a supplemental visual
- Budget column must reconcile with `04b_budget.md` totals

### Quality Checks

- [ ] Phases are sequential and don't overlap without reason
- [ ] Dependencies make sense (can't onboard users before the platform exists)
- [ ] Budget per phase sums to total budget
- [ ] Timeline fits the challenge constraint exactly (not 65 days for a 60-day plan)
- [ ] Every phase has a concrete, measurable milestone
- [ ] No phase is "do everything" — each has a clear focus

### Fallback

If Mermaid Gantt rendering is ugly or broken (Gantt charts can be finicky):
- Use the structured table as the primary visual
- Style it as a horizontal timeline in PowerPoint (Phase 1 → Phase 2 → Phase 3 with callout boxes)
- The table communicates the same information and is easier to polish
