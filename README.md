# Oracle Track Framework — AI Prompt Championship, Wichita 2026-04-18

Challenge-agnostic framework for the Oracle (business/synthesis) track. Generates investor-grade PowerPoint deliverables from a structured content file and a theme file, so the competition-day challenge can drop at 09:30 and we can ship by 14:30 — with Full Stack team colors applied late without rework.

## Deliverables (per competition rules)

1. One-page executive summary (landscape PPTX)
2. Five-slide investor pitch deck (problem/solution, market, competitive differentiation, 3-year P&L, funding ask)
3. Operational workflow diagram with escalation paths

## Architecture

**Content / style decoupling:**

- `research/synthesis.md` — all slide copy, P&L numbers, workflow steps (written day-of)
- `team/theme.json` — product name, tagline, colors, fonts (can change at 14:00 and re-render in 10s)
- Templates live in `templates/` with marker hex colors baked in; `scripts/swap_theme.py` does XML find/replace to apply the theme
- `scripts/fill_deck.py` and `scripts/fill_onepager.py` use `python-pptx` for content fill only
- `scripts/render_diagram.py` calls Mermaid CLI (via `npx`) to produce the workflow PNG

Why two-stage (content fill + theme swap)? `python-pptx` cannot change theme color RGB at the slide master level (scanny/python-pptx #917). Marker-color find/replace on the unzipped .pptx is the deterministic path.

## Day-of Playbook

*(To be filled out through Phases 2-8. See the plan in `../scott/Projects/AI-Prompt-Championship/planning/`.)*

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Mermaid smoke test (no install):

```bash
echo 'graph LR; A-->B' > /tmp/test.mmd
npx -p @mermaid-js/mermaid-cli mmdc -i /tmp/test.mmd -o /tmp/test.png
```

## Team

- **Oracle:** Scott Person
- **Architect:** Kelly, DJ
- **Muse:** TBD
- **Other:** Thatcher (role TBD)

## Status

Phase 1 — Repo bootstrap (2026-04-08).
