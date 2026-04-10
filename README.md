# Oracle Track Framework — AI Prompt Championship, Wichita 2026-04-18

Challenge-agnostic framework for the Oracle (business/synthesis) track. Generates investor-grade PowerPoint deliverables from a structured content file and a theme file, so the competition-day challenge can drop at 09:30 and we can ship by 14:30 — with Full Stack team colors applied late without rework.

**We don't know the deliverables in advance.** The website lists example deliverables (one-pager, 5-slide deck, workflow diagram) but November's competition had completely different requirements (15-slide deck, business plan, technical walkthrough). The framework handles any combination.

---

## Competition Day — Step by Step

### Before the Challenge (08:30–09:30)

1. **Set up laptop.** Power, Wi-Fi, water, headphones.
2. **Pull the repo fresh:**
   ```bash
   cd ~/source/ai_competition_oracle_20260418
   git pull
   source venv/bin/activate
   python -c "import pptx; print('Ready')"
   ```
3. **Warm up Claude.** Open Claude Code and paste the full contents of `PLAYBOOK.md` as the first message. Say: *"We're live at Groover Labs. Challenge drops in X minutes. Confirm you have the framework loaded."* Claude confirms access to templates, scripts, reference library, and prompts. This loads the entire execution protocol into context before the clock starts.
4. **Wait.**

### Challenge Drops (09:30) — Your Role

**You make ~4 decisions. Claude does ~2 hours of work. Here's what that looks like:**

#### Minute 0–5: Triage

- **You:** Read the challenge text. Paste it to Claude **verbatim** — don't summarize, don't interpret. Exact words.
- **Claude:** Triages in ~2 minutes — which templates, which P&L skeleton, which frameworks, time plan.
- **You:** Gut check. "Yes" or "no, I think this is more of a [X]." 30 seconds.

#### Minutes 5–15: Framing

- **Claude:** Proposes a product name, tagline, JTBD statement, business model, and "why now."
- **You:** This is your biggest taste call of the day. Does the name land? Does the framing feel right? Does the business model make sense? Push back here — it's cheap to change now, expensive later. 2-3 minutes of your attention.

#### Minutes 15–50: Research

- **You:** Do nothing. Get coffee.
- **Claude:** Web searching, pulling market data, competitor info, building the citation base. Longest stretch.
- **One exception:** If Claude flags something ("can't find TAM data" or "dominant incumbent with no obvious weakness"), give a quick judgment call. Otherwise, stay out of the way.

#### Minutes 50–75: Synthesis

- **Claude:** Produces `research/synthesis.md` — problem, solution, market size, competitive landscape, 3-year P&L, funding ask, workflow steps. One document, everything.
- **You: This is your most important review.** Read it. Check:
  - Do the numbers smell right? (Trust your data instincts.)
  - Is the P&L internally consistent? (Revenue - COGS = Gross Margin?)
  - Does the competitive analysis actually differentiate us?
  - Would you invest based on this pitch? If not, what's missing?
- Give feedback: "P&L looks aggressive in Q2" or "the differentiator is weak, lean harder on X." 5-10 minutes.

#### Minutes 75–95: Deliverable Production

- **You:** Do nothing.
- **Claude:** Generating slide copy, filling templates, rendering Mermaid diagram, running fill scripts.

#### Minutes 95–100: Visual Generation

- **Claude:** Generates 1-2 tailored image prompts based on the product and color palette (see `prompts/05b_visuals.md`).
- **You:** Generate images in Gemini, ChatGPT, or whatever's handy. Save as JPEGs to `out/visuals/`. ~3 minutes.
- **Claude:** Inserts images into the deck via python-pptx.

#### Minutes 100–110: Review & Polish

- **Claude:** Hands you finished PPTX files in `out/`.
- **You:** Open them in PowerPoint. Look for:
  - Placeholder text that didn't get replaced (anything in brackets)
  - Layout weirdness (text overflow, overlapping elements)
  - Anything a judge would notice in 30 seconds of scanning
- Tell Claude what's wrong. Claude fixes it.

#### Minutes 110–115: Claude in PowerPoint Polish

- **Claude:** Generates a tailored polish prompt for the deck (see `prompts/08_polish.md`).
- **You:** Paste the prompt into Claude in PowerPoint in PowerPoint. Review suggestions, accept what looks good.
- This handles the fine visual details: alignment, spacing, shadows, gradients, consistent styling.
- **If Claude in PowerPoint isn't available:** Use the manual polish checklist in `prompts/08_polish.md`.

#### Minutes 115–120: Theme Swap

- **You:** Check with Kelly/DJ — do they have brand colors yet?
  - **If yes:** Tell Claude the hex values. Claude updates `team/theme.json` and runs `swap_theme.py`. 10 seconds. Done.
  - **If no:** Submit with professional defaults. Swap later if colors arrive during lunch.

#### Submit

Save everything from `out/` and submit per competition instructions.

### Summary: Who Does What

| Your job | Claude's job |
|---|---|
| Paste challenge text | Triage + framework selection |
| Approve product name & framing | Research + data gathering |
| Review synthesis (numbers, strategy) | Synthesis + P&L generation |
| Eyeball final PPTX files | Template fill + theme swap |
| Coordinate colors with Kelly/DJ | Render all deliverables |
| Submit | Everything else |

---

## Architecture

**Content / style decoupling:**

```
research/synthesis.md  →  Content (written day-of by Claude)
team/theme.json        →  Style (colors, product name, tagline)
templates/*.pptx       →  Layouts (marker colors, named placeholders)
scripts/               →  Automation (fill + swap + render)
```

Why two-stage (content fill + theme swap)? `python-pptx` cannot change theme color RGB at the slide master level (scanny/python-pptx #917). Marker-color find/replace on the unzipped .pptx is the deterministic path.

### Templates

| Template | Use When |
|---|---|
| `deck_5slide.pptx` | Challenge specifies 5 slides or "short pitch" |
| `deck_10slide.pptx` | No slide limit, or 8+ slides (Sequoia structure) |
| `deck_flex.pptx` | Unknown slide count — duplicate the content slide as needed |
| `onepager.pptx` | Executive summary, one-pager, leave-behind |
| `diagram_frame.pptx` | Any diagram — drop in a rendered PNG |

All templates use marker colors (`#FF00FF` primary, `#00FFFF` secondary, `#FFFF00` accent). These get swapped with real brand colors via `swap_theme.py`.

**Professional templates** (pre-downloaded before competition) are stored in `templates/professional/`. These have real visual design and use standard PowerPoint slide layouts. See `templates/TEMPLATE_STRATEGY.md` for the full strategy.

### Scripts

| Script | What It Does |
|---|---|
| `render.py` | Master orchestrator — runs fill + diagram + theme swap in one command |
| `fill_presentation.py` | **Primary:** Fills any professional template using standard slide layouts |
| `fill_deck.py` | Legacy: fills marker-color templates from YAML content |
| `analyze_template.py` | Inspects any .pptx — reports layouts, placeholders, usability |
| `render_diagram.py` | Mermaid .mmd → PNG → diagram_frame.pptx |
| `swap_theme.py` | XML find/replace of marker colors with theme.json colors |
| `build_templates.py` | Regenerates programmatic templates (marker-color fallback) |

### Reference Library

| File | Contents |
|---|---|
| `reference/slide_design_guide.md` | **Slide design best practices — NO BULLET LISTS, visual patterns, typography, color, layout** |
| `reference/pnl_skeletons/saas.md` | SaaS P&L shape, metrics, benchmarks |
| `reference/pnl_skeletons/marketplace.md` | Marketplace/platform P&L |
| `reference/pnl_skeletons/hardware.md` | Physical product P&L |
| `reference/pnl_skeletons/services.md` | Professional services P&L |
| `reference/frameworks/tam_sam_som.md` | Market sizing framework |
| `reference/frameworks/swot.md` | SWOT analysis |
| `reference/frameworks/porter_five_forces.md` | Industry analysis |
| `reference/frameworks/jtbd.md` | Jobs to Be Done — customer framing |
| `reference/funding_ask_patterns.md` | Funding ask structure and anti-patterns |
| `reference/exemplar_decks.md` | 10 public pitch decks with study notes |

### Prompt Pipeline

Prompts are Claude's playbook — each one handles a pipeline stage:

```
00_triage.md      →  Classify challenge, pick templates & frameworks
01_framing.md     →  JTBD problem frame, product name, positioning
01b_ingest.md     →  Dataset ingestion (if judges provide data files)
02_research.md    →  Web research, market data, citations
03_synthesis.md   →  Single-source-of-truth content document
04_pnl.md         →  Financial projection validation
05_slides.md      →  Slide copy generation (NO BULLETS — visual patterns only)
05b_visuals.md    →  Image prompts for Scott to generate externally (1-2 visuals)
06_onepager.md    →  Executive summary copy
07_workflow.md    →  Mermaid diagram generation
08_polish.md      →  PowerPoint polish prompt for Claude in PowerPoint
```

---

## Setup

```bash
cd ~/source/ai_competition_oracle_20260418
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Verify everything works:

```bash
# python-pptx
python -c "import pptx; print('python-pptx', pptx.__version__)"

# Mermaid
npx -p @mermaid-js/mermaid-cli mmdc --version

# Full pipeline smoke test
python scripts/render.py --content research/content.example.yaml --diagram research/workflow.example.mmd
ls out/
```

---

## Warming Up Claude

**Best option: Claude Code (CLI).** Claude can read files directly from the repo, run scripts, and write output. Full autonomy. Paste `PLAYBOOK.md` to load context.

**Fallback: Claude Max (web).** Claude can't access files — you paste reference docs when asked, run scripts manually. Slower but works. Consider pasting `PLAYBOOK.md` + the relevant P&L skeleton + key frameworks all in one message to pre-load context.

**Worst case: No internet.** Reference library is local. Run the pipeline manually from cached data. Only web research is blocked.

---

## Team

- **Oracle:** Scott Person + Computer (Claude)
- **Architect:** Kelly, DJ
- **Muse:** TBD
- **Other:** Thatcher (role TBD)

### Full Stack Bonus

All three tracks submit a unified presentation showing integration. `team/theme.json` is the coordination contract — Kelly/DJ update it with brand colors and product name when they're ready. Scott re-renders Oracle deliverables with matching branding in 10 seconds.

---

## Emergency Procedures

| Problem | Fix |
|---|---|
| Mermaid won't render | Use mermaid.ink web API (see `prompts/07_workflow.md`) or screenshot from https://mermaid.live |
| python-pptx breaks | Fill slides manually in PowerPoint using copy from `prompts/05_slides.md` |
| Theme swap corrupts file | Start from fresh template copy in `templates/`, fill content first, swap theme last |
| Internet goes down | Reference library is local. Use dataset if available, estimate where needed |
| Time crunch | Priority: (1) slide deck, (2) one-pager, (3) diagram. One polished deck beats three half-finished deliverables |

---

## Pre-Flight Checklist (Morning of 04-18)

- [ ] Laptop charged + backup charger
- [ ] Repo cloned and up to date (`git pull`)
- [ ] venv active, `python -c "import pptx"` works
- [ ] Claude Code logged in and working
- [ ] `PLAYBOOK.md` ready to paste
- [ ] PowerPoint installed and working
- [ ] Mermaid works: `npx -p @mermaid-js/mermaid-cli mmdc --version`
- [ ] `team/theme.json` has placeholder values
- [ ] Headphones, water, notebook for scratch notes
- [ ] Phone silenced
