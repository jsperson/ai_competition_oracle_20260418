# Prompt 05d — Interactive HTML Dashboard

**When:** During Phase 5 (Produce), parallel with slides/one-pager/diagrams
**Time budget:** 15-20 minutes
**Input:** `research/synthesis.md` + any API/dataset outputs in `research/`
**Output:** `out/dashboard.html` — self-contained, opens in any browser

---

## Instructions

Build a single-file HTML dashboard that visualizes the key data from the challenge. This gives judges an interactive way to explore the same numbers that appear in the deck and one-pager. The dashboard doesn't need to be exhaustive — it needs to look polished and reinforce the story.

### Step 1: Identify What to Visualize

Read `research/synthesis.md` and determine what data is worth charting:

| Synthesis Section | Dashboard Component |
|---|---|
| Market Size (TAM/SAM/SOM) | Metric cards + bar or concentric chart |
| 3-Year Financial Projection | Line chart (revenue trajectory) + summary cards |
| Budget Allocation | Doughnut chart (category breakdown) + table |
| ROI metrics / KPIs | Metric cards with targets vs. baselines |
| Competitive Landscape | Comparison table or radar chart |
| Key Metrics | Summary cards (the "hero numbers") |
| Dataset/API data | Whatever tells the story — trends, geographic, demographic |

Pick 3-5 components. More than that gets cluttered. Less than 3 looks thin.

### Step 2: Check for Theme Colors

Read `team/theme.json` if it exists. Use those colors for the dashboard's accent palette. If theme.json isn't ready yet, use these defaults:

```css
--accent: #0071e3;      /* Apple blue */
--accent-light: rgba(0,113,227,0.08);
--success: #30d158;     /* green */
--warning: #ff9f0a;     /* orange */
--danger: #ff3b30;      /* red */
```

### Step 3: Generate the Dashboard

Produce a **single HTML file** with everything inline. Follow this architecture exactly:

**Head:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>[Product Name] — Dashboard</title>
<script>
  /* Inline Chart.js source — paste the full contents of
     scripts/chart.min.js here so the dashboard ships as a single
     self-contained file. Judges open the HTML; it works offline. */
</script>
<style>
  /* All CSS inline — see design system below */
</style>
</head>
```

**Design system (CSS custom properties):**
```css
:root {
  --bg: #f5f5f7;
  --card: #ffffff;
  --text: #1d1d1f;
  --text-secondary: #86868b;
  --accent: #0071e3;          /* or from theme.json */
  --accent-light: rgba(0,113,227,0.08);
  --border: rgba(0,0,0,0.04);
  --shadow: 0 2px 12px rgba(0,0,0,0.06);
  --shadow-hover: 0 4px 24px rgba(0,0,0,0.10);
  --radius: 16px;
}

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display',
               'Helvetica Neue', Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  line-height: 1.5;
}
```

**Layout components:**

1. **Header** — Product name (48px, gradient text) + tagline. Centered.

2. **Summary cards grid** — 3-4 cards in a responsive grid:
```css
.summary-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
  margin-bottom: 40px;
}
```
Each card: white background, 16px border-radius, subtle shadow, hover lift. Label (13px uppercase), value (32px bold), detail line (13px secondary).

3. **Chart sections** — Each chart in a white card with a heading. Fixed-height wrapper:
```css
.chart-wrapper {
  position: relative;
  height: 350px;
}
```
Chart.js config: `responsive: true, maintainAspectRatio: false`.

4. **Controls** (if interactive) — Pill-style toggles in a control bar:
```css
.pill-group {
  display: flex;
  gap: 4px;
  background: var(--bg);
  border-radius: 10px;
  padding: 3px;
}
.pill.active {
  background: var(--card);
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}
```

5. **Data table** (if applicable) — Clean, sortable, click-to-sort headers.

6. **Footer** — Source citations, competition name, date.

**JavaScript architecture:**
```javascript
// Data as inline arrays — NO external fetch
const data = {
  // Populate from synthesis.md
};

// State object for interactive controls
const state = {
  chartType: 'line',
  // ... other toggles
};

// Single render function — destroy and recreate charts on state change
function renderAll() {
  renderSummaryCards();
  renderMainChart();
  renderSecondaryChart();
  // ...
}

// Chart destruction pattern
function renderMainChart() {
  if (window.mainChart) window.mainChart.destroy();
  const ctx = document.getElementById('mainChart').getContext('2d');
  window.mainChart = new Chart(ctx, { /* config */ });
}

// Init
document.addEventListener('DOMContentLoaded', renderAll);
```

### Step 4: Chart Type Selection

Pick chart types that match the data:

| Data Shape | Best Chart | Chart.js Type |
|---|---|---|
| Trend over time (revenue, users) | Line chart | `type: 'line'` |
| Category comparison (budget split) | Doughnut or horizontal bar | `type: 'doughnut'` or `type: 'bar'` with `indexAxis: 'y'` |
| Before/after or target vs. actual | Grouped bar | `type: 'bar'` with multiple datasets |
| Geographic or multi-dimension | Radar | `type: 'radar'` |
| Correlation | Scatter with trend line | `type: 'scatter'` |
| Financial projection (quarterly) | Line with filled area | `type: 'line'` with `fill: true` |

**Chart.js tips:**
- Destroy charts before recreating: `if (chart) chart.destroy()`
- Currency formatting in tooltips: `callbacks: { label: (ctx) => '$' + ctx.parsed.y.toLocaleString() }`
- Dual Y-axis: `yAxisID: 'y2'` with `position: 'right'`, `grid: { drawOnChartArea: false }`
- Stacked bars: `scales: { x: { stacked: true }, y: { stacked: true } }`

### Step 5: Save and Verify

Save to `out/dashboard.html`. Then verify:
```bash
open out/dashboard.html  # macOS — opens in default browser
```

### Quality Checklist

- [ ] Single file — Chart.js source inlined, zero external dependencies
- [ ] `scripts/chart.min.js` contents pasted verbatim into the inline `<script>` block
- [ ] Opens in browser with no errors (check console)
- [ ] All numbers match synthesis.md exactly
- [ ] Product name and tagline are correct
- [ ] Charts render and are readable
- [ ] Summary cards show the right hero numbers with sources
- [ ] Responsive — doesn't break on a narrow window
- [ ] Colors match theme.json (or tasteful defaults)
- [ ] Source citations present in footer
- [ ] No placeholder text remaining

### Chart.js Source

Chart.js 4.4.7 is pre-downloaded to `scripts/chart.min.js` (committed to the
repo). Inline its full contents into the dashboard's `<script>` block so the
generated HTML ships as one self-contained file — no CDN, no relative paths,
works when judges double-click it anywhere.

If for some reason `scripts/chart.min.js` is missing or the inline approach
fails, **fallback:** skip charts entirely and produce a styled data report
(summary cards + data table + formatted sections). Still a credible
leave-behind, just not interactive.

### Reference

This dashboard pattern is proven — Scott's utility bill analyzer used the same architecture (single HTML file, Apple aesthetic, inline data, state-driven rendering). Chart.js is now inlined instead of CDN-loaded so the file ships standalone. That file lives at:
`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/scott/Archive/Education/Newman/March 5 2026 Meetup Talk "Be your own data engineer"/2 - bill_analysis/index_all.html`
