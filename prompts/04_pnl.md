# Prompt 04 — P&L Validation & Refinement

**When:** After synthesis (minute 75-85)
**Time budget:** 10 minutes
**Input:** `research/synthesis.md` (specifically the Financial Projection section)
**Output:** Validated P&L that passes the smell test

---

## Instructions

Review the 3-year financial projection from synthesis.md against the appropriate P&L skeleton in `reference/pnl_skeletons/`. Make sure the numbers are internally consistent and credible.

### Validation Checklist

#### Math Check
- [ ] Revenue - COGS = Gross Margin (in dollars)
- [ ] Gross Margin / Revenue = Gross Margin % (matches stated %)
- [ ] Gross Margin - OpEx = EBITDA
- [ ] Quarterly numbers sum to annual totals
- [ ] Year-over-year growth rate is consistent with narrative

#### Benchmark Check (use P&L skeleton for the business type)
- [ ] Gross margin % is in range for business type
  - SaaS: 80-90%
  - Marketplace: 60-75%
  - Hardware: 40-60%
  - Services: 50-70%
- [ ] OpEx split is reasonable (R&D + S&M + G&A)
- [ ] Revenue growth rate is ambitious but defensible
- [ ] Path to profitability visible (or explained why not)

#### Credibility Check
- [ ] Customer acquisition assumptions are stated
- [ ] Pricing is benchmarked against competitors
- [ ] No "hockey stick" without explanation
- [ ] Y1 revenue isn't zero (shows some traction/pipeline)
- [ ] Y3 isn't wildly optimistic (10x is aggressive, 100x is fantasy)

#### Funding Ask Alignment
- [ ] Ask amount ≈ Y1 total expenses (burn rate × months of runway)
- [ ] Use of funds percentages roughly match OpEx line items
- [ ] Runway matches stated months (Ask / monthly burn = months)

### Common Fixes

| Problem | Fix |
|---|---|
| Gross margin too high for business type | Adjust COGS — probably forgot payment processing, support, or hosting |
| Revenue growth too steep | Flatten Q1-Q2, steepen Q3-Q4 (show a ramp, not a cliff) |
| EBITDA positive Y1 | Unusual for startups — add more S&M or R&D spend |
| Funding ask doesn't match burn | Adjust ask or extend/shorten runway |
| No revenue in Q1 | Add nominal revenue ($5K-$20K) — shows some motion |

### Output
Update the Financial Projection section of `research/synthesis.md` with corrected numbers. Note any changes made and why.

```
P&L VALIDATION:
- Business type: [type]
- Skeleton used: [file]
- Issues found: [list]
- Changes made: [list]
- Confidence: [high / medium / low]
```

If confidence is low, flag to Scott — the numbers might need a different business model framing.
