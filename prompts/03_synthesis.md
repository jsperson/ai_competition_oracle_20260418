# Prompt 03 — Synthesis

**When:** After research (minute 50-75)
**Time budget:** 20-25 minutes
**Input:** Problem frame + research dossier + dataset summary (if applicable)
**Output:** `research/synthesis.md` — the single content file that feeds all deliverables

---

## Instructions

Synthesize everything gathered so far into one structured content document. This file is the **single source of truth** for all deliverables — slides, one-pager, diagrams, and written reports all pull from this.

### synthesis.md Structure

```markdown
# [Product Name] — Synthesis Document

## Meta
- Product: [name]
- Tagline: [tagline]
- Business type: [SaaS / marketplace / hardware / services]
- Date: [competition date]

## Problem Statement
[2-3 sentences. Clear, specific, quantified if possible.]

## Solution
[2-3 sentences. What the product does, for whom, and how.]

## Why Now
[1-2 sentences. The timing argument.]

## Market Size
- TAM: $[X] — [definition + source]
- SAM: $[X] — [definition + source]
- SOM: $[X] — [definition + source]
- Growth: [X]% CAGR [source]

## Target Customer
- Primary: [who, how many, what they look like]
- Secondary: [if applicable]
- Persona: [one-sentence description of the ideal first customer]

## Competitive Landscape
| Competitor | What They Do | Weakness | Our Advantage |
|---|---|---|---|
| [name] | [description] | [gap] | [our edge] |
| [name] | [description] | [gap] | [our edge] |
| Status quo / do nothing | [what people do today] | [pain] | [improvement] |

## Differentiators
1. [Primary differentiator — one sentence]
2. [Secondary differentiator]
3. [Tertiary differentiator]

## Revenue Model
- Primary stream: [description, pricing]
- Secondary stream: [if applicable]
- Pricing: [specific — "$X/mo per user" not "subscription"]

## 3-Year Financial Projection

### Year 1 (Quarterly)
| | Q1 | Q2 | Q3 | Q4 | Y1 Total |
|---|---|---|---|---|---|
| Revenue | $X | $X | $X | $X | $X |
| COGS | $X | $X | $X | $X | $X |
| Gross Margin | X% | X% | X% | X% | X% |
| OpEx | $X | $X | $X | $X | $X |
| EBITDA | ($X) | ($X) | ($X) | ($X) | ($X) |

### Years 2-3 (Annual)
| | Year 2 | Year 3 |
|---|---|---|
| Revenue | $X | $X |
| COGS | $X | $X |
| Gross Margin | X% | X% |
| OpEx | $X | $X |
| EBITDA | ($X) | $X |

### Key Assumptions
- [assumption 1 — e.g., "10% MoM user growth"]
- [assumption 2 — e.g., "Gross margin converges to 80% by Q4"]
- [assumption 3 — e.g., "CAC decreases 20% Y1→Y2 via organic growth"]

## Funding Ask
- Amount: $[X]
- Runway: [X] months
- Use of funds:
  - [X]% Engineering / Product
  - [X]% Sales & Marketing
  - [X]% Operations / G&A
- Milestones this buys:
  1. [milestone 1]
  2. [milestone 2]
  3. [milestone 3]

## Operational Workflow
[If a workflow diagram is required]
- Trigger: [what kicks off the process]
- Steps: [ordered list of process steps]
- Decision points: [where does the flow branch?]
- Escalation: [severity levels, who handles what]
- End state: [what "done" looks like]

## Key Metrics (for slides)
- [Metric 1]: [value] [source]
- [Metric 2]: [value] [source]
- [Metric 3]: [value] [source]

## Sources
1. [Source with URL/document ref]
2. [Source with URL/document ref]
...
```

### Quality Checks Before Saving

- [ ] Every number has a source or is explicitly labeled "estimated"
- [ ] P&L math adds up (Revenue - COGS = Gross Margin; GM - OpEx = EBITDA)
- [ ] Funding ask matches Y1 OpEx + COGS (should be in the same ballpark)
- [ ] Market sizing is bottom-up AND top-down consistent
- [ ] Competitive landscape includes "do nothing" as a competitor
- [ ] Differentiators are specific, not generic ("AI-powered" alone is not a differentiator in 2026)

### Handoff
Save to `research/synthesis.md` in the repo. This file feeds:
- `prompts/04_pnl.md` → validates and refines the financial projection
- `prompts/05_slides.md` → generates slide-by-slide copy
- `prompts/06_onepager.md` → generates one-pager copy
- `prompts/07_workflow.md` → generates Mermaid diagram code

Show Scott the synthesis for review before generating deliverables. This is the last checkpoint before production.
