# Prompt 01c — Live API Ingestion

**When:** After triage, if the challenge provides API endpoints (parallel with framing)
**Time budget:** 15 minutes
**Input:** API endpoint list from challenge brief
**Output:** Structured summary of available data, key findings, and citation-ready facts

---

## Instructions

The challenge may provide live REST API endpoints instead of (or in addition to) static files. Your job is to hit every endpoint, catalog the data, and extract usable facts — fast.

### Step 1: Inventory Endpoints

List every endpoint provided:
- URL, HTTP method (assume GET unless stated)
- Query parameters / filters available
- Expected data format (JSON unless stated)

### Step 2: Pull Data

For each endpoint:
```bash
curl -s "https://example.com/api/endpoint" | python3 -m json.tool > research/api_[name].json
```

If filters are available, pull both unfiltered and filtered views for high-priority segments:
```bash
# Unfiltered
curl -s "https://example.com/api/data" > research/api_data_all.json
# Filtered by key dimension
curl -s "https://example.com/api/data?zip=64127" > research/api_data_64127.json
```

Save raw responses to `research/` — these are your source files for citations.

### Step 3: Analyze Each Dataset

For each endpoint response:
- **Record count** — how many rows/records?
- **Schema** — what fields are present? Types?
- **Key quantitative facts** with exact values
- **Geographic coverage** — what areas/regions?
- **Temporal coverage** — what date range?
- **Notable patterns** — clusters, outliers, gaps
- **Cross-endpoint connections** — do fields in one dataset link to another? (e.g., ZIP codes across demographics + pantry locations)

### Step 4: Citation Format

API data must be citable. Use this format:
```
[Claim] [Source: API /endpoint-path, field "field_name", retrieved YYYY-MM-DD]
```

Examples:
- 12,400 residents affected by Save-A-Lot closure [Source: API /store-closures, field "people_affected", retrieved 2026-04-18]
- ZIP 66101 has 48% vehicle-less households [Source: API /demographics?zip=66101, field "no_vehicle_pct", retrieved 2026-04-18]

### Step 5: Flag Gaps

What's NOT available from the APIs that you'll need to find through web research?
- Missing time series data (only current snapshot?)
- Missing cost/financial data
- Missing outcome/impact metrics
- Geographic blind spots

### Step 6: Output

```
API DATA SUMMARY:
Endpoints: [count] endpoints, [total records] records

ENDPOINT INVENTORY:
1. /endpoint-name — [description], [N records], filters: [list]
2. /endpoint-name — [description], [N records], filters: [list]
...

KEY FACTS (citation-ready):
1. [fact] [Source: API /path, field, date]
2. [fact] [Source: API /path, field, date]
...

CROSS-ENDPOINT INSIGHTS:
- [insight linking data from multiple endpoints]

GAPS (need research):
- [what's missing]

Recommended next: prompts/02_research.md (to fill gaps)
```

## Tips

- **Parallelize pulls.** If there are 8 endpoints, don't wait for one to finish before starting the next.
- **Filter strategically.** If the challenge highlights specific geographies or populations, pull filtered views for those first.
- **Don't over-analyze.** 15 minutes total. Catalog, extract top facts, move on. Deep analysis happens in synthesis.
- **API down?** Flag to Scott immediately. Check if challenge brief has a static data fallback. If not, pivot to web research for equivalent data.
