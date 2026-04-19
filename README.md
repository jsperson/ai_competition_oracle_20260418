# BeaconICT — AI Prompt Championship, Wichita Regional (Oracle Track)

> **Result: 2nd place.** Wichita Regional AI Prompt Championship, held at Groover Labs on **2026-04-18**. Team competed across three tracks (Architect / Muse / Oracle); this repo is the Oracle track framework and artifacts.

**🔗 Live Oracle dashboard (final deliverable): [web-ten-lovat-37.vercel.app](https://web-ten-lovat-37.vercel.app)** — reads the challenge APIs in real time; toggle bottom-right swaps 09:00 baseline ↔ 13:00 incident.

The Oracle track built the **dashboard, operating model, and business case** for a $500K / 90-day civic pilot addressing Wichita's homelessness transition system. The product — built jointly across all three tracks — was **BeaconICT**, a coordination platform that closes the loop on handoffs between Navigation Partners and Housing Partners in Wichita's existing 170-org coalition.

---

## The Challenge

**"No Wrong Door"** — design a transition system that prevents homelessness and supports foster youth, working with Wichita's existing assets (Second Light, Open Door, CrossRoads, BRIDGES, DCF IL, H.O.T., and others).

**Key constraints:**
- $500K total pilot budget ($100K mandated for adoption/marketing)
- 90-day pilot window
- Live challenge APIs with a 13:00 curveball (severe weather + Open Door offline + 211 overload + CrossRoads near capacity)
- Three evaluation blocks across ~6 hours

**Our diagnosis:** Wichita is already **4× faster** than the country at housing people (45-day average time-to-housing vs. 176 national). The system isn't slow — it's **leaky**. 17 of 87 shelter beds are actually reachable after eligibility/hours/capacity filters. "Every third 211 caller loops." Handoff failure is the bottleneck, not capacity.

Full problem brief: [`research/challenge.md`](research/challenge.md)

---

## The Solution — BeaconICT

**Tagline:** *Light the way forward.*

A coordination layer on top of Wichita's existing network:

1. **Closed-loop handoffs** — every referral moves through `pending → accepted → completed` *or* `declined-with-reason → rerouted`. Declines never disappear; they become data.
2. **Rules-based fit engine** — eligibility, hours, barriers, capacity, system-stress. AI *explains* the match; it doesn't *make* the match.
3. **Kiosk access layer (equity backstop)** — five sites (City Hall, Second Light, Advanced Learning Library, QuikTrip Downtown 24/7, CrossRoads 24/7), two deliberately outside the formal homeless-services system. Same case record as phone-first intake; no device required.
4. **Scheduled foster-youth protocol** — pre-enroll at DCF Independent Living at age 16; milestones at 17/18/19/20/21; 583 KS youth/year is a schedulable cohort.
5. **Incident mode** — platform consumes `system-status` API and automatically re-ranks recommendations when the network moves from `normal` → `strained` → `critical`. The 13:00 curveball validated a code path that was already live at 09:30.

**Headline KPI:** reduce median time-to-housing from 45 days to under 30.
**Renewal math:** divert 10% of Wichita's $5.15M/year emergency-services floor → pilot pays for year two.

Full synthesis: [`research/synthesis.md`](research/synthesis.md) · System description: [`research/system-description.md`](research/system-description.md)

---

## Track Split

The BeaconICT product was built across three coordinated tracks:

| Track | Owned |
|---|---|
| **Architect** | The BeaconICT platform itself — public intake at `/start`, fit engine, closed-loop handoff state machine, incident-mode logic, HMIS-aligned data model |
| **Muse** | Trust and adoption system — landlord campaign, staff onboarding, bilingual messaging, brand system |
| **Oracle** *(this repo)* | Dashboard, 90-day KPI framework, $500K use-of-funds, cost-of-failed-handoff model, renewal case, kiosk access-layer sizing |

---

## Repository Structure

```
.
├── PLAYBOOK.md              Day-of execution playbook (historical record of the run protocol)
├── README.md                This file
├── requirements.txt         Python deps (pptx, openpyxl, etc.)
│
├── prompts/                 Prompt library — 20+ numbered prompts that drove the pipeline
│   ├── 00_triage.md         Challenge classification + template selection
│   ├── 00b_branding.md      Palette/logo generation
│   ├── 01_framing.md        Product name, JTBD, business model
│   ├── 01b–c_ingest.md      Dataset + live API ingestion
│   ├── 02_research.md       Market research with citations
│   ├── 03_synthesis.md      The source-of-truth synthesis doc
│   ├── 04*_pnl / budget / roi   Financial framing (3 variants)
│   ├── 05_slides + 05b_visuals + 05c_video + 05d_dashboard + 05e_pptx_handoff
│   ├── 06_onepager.md
│   ├── 07_workflow + 07b_timeline
│   ├── 08_polish.md
│   ├── 09_curveball.md      Mid-competition adaptation protocol
│   └── 10_meta_deliverables.md
│
├── templates/               PPTX templates with marker colors (for theme-swap)
│   ├── deck_5slide / 10slide / flex.pptx
│   ├── onepager.pptx
│   ├── diagram_frame.pptx
│   ├── professional/        Pre-downloaded professional templates
│   └── TEMPLATE_STRATEGY.md
│
├── reference/               Reusable business frameworks (local, offline-safe)
│   ├── frameworks/          TAM/SAM/SOM, SWOT, Porter's Five Forces, JTBD
│   ├── pnl_skeletons/       SaaS, marketplace, hardware, services
│   ├── funding_ask_patterns.md
│   ├── exemplar_decks.md    10 public pitch decks with study notes
│   └── slide_design_guide.md
│
├── scripts/                 Python automation
│   ├── swap_theme.py        Replace marker colors with brand colors in any PPTX
│   ├── build_templates.py   Regenerate templates from scratch
│   ├── fill_deck.py / fill_presentation.py   Content → PPTX
│   ├── render_diagram.py    Mermaid → SVG/PNG
│   └── slide_copy_to_skeleton.py
│
├── research/                All competition-day research and deliverable source docs
│   ├── challenge.md         The problem brief (as fetched from aipromptchamp.com)
│   ├── system-description.md       Architect team's final BeaconICT spec
│   ├── system-description-delta.md Oracle reconciliation with Architect's build
│   ├── problem_frame.md     JTBD, framing, scope discipline
│   ├── synthesis.md         The source of truth — strategy + budget + KPIs + renewal
│   ├── feature_authentication.md   Kiosk access layer design
│   ├── lexicon.md           Canonical language: "neighbors in transition" / Housing Partners / Navigation Partners
│   ├── deck_skeleton.md     10-slide deck plan
│   ├── data_summary.md      Pulled challenge-API data
│   ├── api_*.json           Cached snapshots of all 17 live endpoints
│   ├── homeless-computer-access.md  External research: how cities provide system access to unhoused people
│   ├── external_research.md
│   ├── timeline.mmd / workflow.mmd  Mermaid source for pilot timeline + workflow diagrams
│   └── content_*.yaml       Slide/one-pager content data
│
├── out/                     Day-of deliverables (public-facing artifacts)
│   ├── talking-points.md/.docx           Full tradeshow talking-points prep doc
│   ├── talking-points-onepager.md/.docx  Tight 1-page version for live use
│   ├── differentiators.md                Competitive positioning vs. likely competitor pitches
│   ├── wichita-palette-air-capital.html  Palette preview
│   └── final/               Submission-ready artifacts
│
├── web/                     Deployed live dashboard (reads challenge APIs in real time)
│   ├── index.html
│   └── assets/
│
├── assets/
│   └── logo/                Logo concepts (beacon mark, doorway beam, radial compass, monogram)
│
├── team/
│   └── theme.json           Brand colors shared across tracks (Air Capital palette)
│
├── dry_runs/                Pre-competition rehearsal artifacts
│   ├── 2026-04-15-dry-run-1.md
│   └── kc-challenge-2026.md
│
└── docs/
    ├── brainstorms/
    └── plans/
```

---

## Highlights — What Worked

- **Track discipline.** Oracle explicitly credited the Architect team's platform and avoided overclaiming. Judges notice which teams actually read each other's work.
- **The "leaky not slow" reframe.** Opening with *"Wichita is 4× faster than the country at housing people — the system isn't slow, it's leaky"* became the memorable phrase judges repeated.
- **Live API dashboard.** The Oracle dashboard read the same APIs the BeaconICT platform consumed, so judges watched `system-status` flip in real time after the 13:00 curveball.
- **Mid-competition pivot at 11:43.** When the Architect's system description arrived, the Oracle synthesis had to be rewritten in an hour — BeaconICT repositioned from "kiosk network" to "coordination platform + kiosks as equity layer." See [`research/system-description-delta.md`](research/system-description-delta.md). This iteration was the strongest evidence of AI Mastery we could offer.
- **Lexicon discipline.** Switching to "neighbors in transition" / "Housing Partners" / "Navigation Partners" mid-morning forced a cascade of edits across every deliverable but paid off in consistency and tone.
- **No-bullet slides.** Statement slides, metric callouts, and icon grids replaced bullet lists entirely — a mandate set after the 04-10 dry run identified bullets as the weakest visual pattern.

## Highlights — What Would Change Next Time

- **Earlier track sync.** The 11:43 reframe ate an hour we couldn't spare. A mid-Block-1 check-in with the Architect track would have caught the mismatch earlier.
- **Tighter deck automation.** Fill-scripts and theme-swap worked, but PPTX rendering still needed manual polish. Budget more time or invest the pipeline further.
- **Dedicated tradeshow rehearsal.** Talking-points came together late. Rehearse the 60-second pitch with a timer *before* tradeshow, not during.

---

## Tech Stack

- **Python 3.12** + `python-pptx`, `openpyxl` for deck/doc automation
- **Pandoc** for Markdown → DOCX
- **Mermaid CLI** for workflow and timeline diagrams
- **Claude Code** as the execution harness; [Anthropic Claude](https://claude.com/claude-code) via MCP tools
- **Vercel** hosting for the live dashboard and ([separately](https://beaconict-pitch.vercel.app)) the phone-readable pitch page
- **Chart.js** (inlined; no CDN dependency) for dashboard charts

---

## Team

Competition ran with Scott Person + Computer (Claude Code / Claude Opus) as the Oracle track operator, coordinating with the Architect and Muse tracks on-site at Groover Labs, Wichita, KS.

---

## Related

- **[BeaconICT platform](https://github.com/jsperson/beaconict)** (Architect track) — *link if/when the Architect team publishes*
- **[Pitch page](https://beaconict-pitch.vercel.app)** — mobile-friendly tradeshow talking-points
- **Challenge source:** [aipromptchamp.com/regional/wichita-2026](https://aipromptchamp.com/regional/wichita-2026/challenge)

---

*Archived post-competition. Repo frozen as the 2nd-place submission record.*
