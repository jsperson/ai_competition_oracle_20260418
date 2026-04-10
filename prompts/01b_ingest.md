# Prompt 01b — Dataset Ingestion

**When:** After triage, if a dataset is provided (parallel with or before framing)
**Time budget:** 15 minutes
**Input:** Raw dataset files (CSV, PDF, JSON, text, Excel)
**Output:** Structured summary of what the data contains, key findings, and citation-ready facts

---

## Instructions

### Step 1: Inventory
List every file/dataset provided:
- Filename, format, approximate size
- What it appears to contain (scan headers, first/last rows, structure)
- Data quality notes (missing values, obvious errors, date ranges)

### Step 2: Extract Key Facts
For each dataset, pull out:
- **Quantitative facts** with exact numbers and source attribution
- **Trends** (growing/shrinking/stable, over what period)
- **Outliers or anomalies** worth calling out
- **Contradictions** between datasets (if multiple sources)

### Step 3: Citation Format
Every fact must be citable. Use this format:
```
[Claim] [Source: filename, location (row/page/column)]
```

Examples:
- Revenue grew 23% YoY [Source: financials.csv, row 42, "Annual Revenue"]
- 15,000 active users as of Q3 [Source: metrics.pdf, p.3, "User Counts"]
- Customer satisfaction rated 4.2/5 [Source: survey_results.xlsx, Sheet "Summary", B14]

### Step 4: Flag Gaps
What's NOT in the data that we'll need to find through research?
- Missing time periods
- Missing metrics (revenue but no costs, users but no retention)
- Geographic gaps
- Demographic gaps

### Step 5: Output
```
DATASET SUMMARY:
Files: [count] files, [formats]

KEY FACTS (citation-ready):
1. [fact] [Source: ...]
2. [fact] [Source: ...]
...

TRENDS:
- [trend with data support]

CONTRADICTIONS:
- [if any]

GAPS (need research):
- [what's missing]

Recommended next: prompts/02_research.md (to fill gaps) or prompts/03_synthesis.md (if data is sufficient)
```

## Oracle Mantras (from November)
- **"Cite or die"** — every claim needs a source
- **"The noise is the challenge"** — filtering is your superpower
- **"Contradictions are insights"** — don't hide them, analyze them
- **"Precision over poetry"** — clear and accurate beats eloquent but vague
