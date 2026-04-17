# Prompt 04b — Budget Allocation (Contract / Grant / Fixed Fund)

**When:** After synthesis, when the challenge provides a fixed dollar amount to allocate
**Time budget:** 10 minutes
**Input:** `research/synthesis.md` + challenge budget constraints
**Output:** Line-item budget with justification, integrated back into synthesis.md

---

## When to Use This (Instead of 04_pnl.md)

Use this prompt when the challenge says:
- "You have $X to spend"
- "Allocate this budget"
- "How would you deploy these funds"
- Government contract, grant, or fixed operating budget

Use `04_pnl.md` when the challenge says:
- "Build a business" / "pitch to investors"
- "3-year financial projection"
- "Revenue model" / "funding ask"

**They can coexist.** A challenge might give you $500K to allocate AND ask for a sustainability/renewal pitch. Use this for the budget, `04_pnl.md` for the long-term financials.

---

## Instructions

### Step 1: Extract Constraints

From the challenge brief, identify:
- **Total budget:** $X
- **Timeline:** How long must this money last? (30 days? 60 days? 1 year?)
- **Restrictions:** Any mandated spending categories? Matching requirements? Prohibited uses?
- **Success criteria:** What does the funder want to see? (people served, outcomes achieved, cost efficiency)

### Step 2: Build the Budget

Use this structure. Adapt categories to the challenge domain.

```markdown
## Budget Allocation — $[TOTAL] over [TIMELINE]

### Personnel — $X (XX%)
| Role | FTE | Monthly Rate | Duration | Total |
|---|---|---|---|---|
| [role] | [count] | $X | [months] | $X |
| [role] | [count] | $X | [months] | $X |
**Subtotal:** $X

### Technology & Infrastructure — $X (XX%)
| Item | Unit Cost | Qty | Total |
|---|---|---|---|
| [item] | $X | [N] | $X |
**Subtotal:** $X

### Operations & Logistics — $X (XX%)
| Item | Cost | Notes |
|---|---|---|
| [item] | $X | [justification] |
**Subtotal:** $X

### Outreach & Communications — $X (XX%)
| Item | Cost | Notes |
|---|---|---|
| [item] | $X | [justification] |
**Subtotal:** $X

### Contingency & Reserve — $X (5-10%)
Unallocated buffer for unexpected costs. Industry standard: 5-10% of total budget.

### TOTAL: $[must equal budget exactly]
```

### Step 3: Validate

#### Math Check
- [ ] All line items sum to category subtotals
- [ ] All subtotals sum to total budget
- [ ] Total equals the amount given in the challenge (not $1 more, not $1 less)
- [ ] Timeline math works (monthly rates x months = totals)

#### Credibility Check
- [ ] Personnel rates are reasonable for the role and region (research if unsure)
- [ ] Technology costs are benchmarked (not pulled from thin air)
- [ ] No single category exceeds 50% without strong justification
- [ ] Contingency is 5-10% (too low = naive, too high = padding)
- [ ] Every line item has a clear connection to the stated success criteria

#### Efficiency Check
- [ ] Cost-per-outcome is calculated (e.g., $X per person served, $X per meal delivered)
- [ ] Compare to industry benchmarks if available
- [ ] Flag any line items that judges might question ("Why $X for Y?")

### Step 4: Output

Update `research/synthesis.md` with the budget allocation section. Replace or supplement the Financial Projection section as appropriate.

```
BUDGET VALIDATION:
- Total allocated: $X / $X available (must be 100%)
- Largest category: [name] at XX%
- Cost-per-outcome: $X per [unit]
- Contingency: XX%
- Issues found: [list or "none"]
- Confidence: [high / medium / low]
```

## Common Mistakes

| Mistake | Fix |
|---|---|
| Budget doesn't add up to the exact amount | Adjust contingency to absorb the difference |
| No contingency line | Add 5-10% — cutting it signals inexperience |
| Vague line items ("misc operations: $50K") | Break into specific items judges can evaluate |
| Overspending on tech, underspending on people | Most civic/social programs are people-heavy — flip the ratio |
| Forgetting overhead (office, insurance, admin) | Add a G&A line or fold into operations |
| Round numbers everywhere ($50K, $100K, $25K) | Mix in specific numbers ($47,500, $12,800) — signals you actually calculated |
