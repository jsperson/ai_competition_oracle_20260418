# System Description — Delta & Oracle Position

**Source doc:** `research/system-description.md` (received 2026-04-18 ~11:43)
**Author of source:** Architect team (BeaconICT product)
**Purpose of this file:** Reconcile what the Architect actually built with what the Oracle narrative assumed, and lock our revised position.

---

## What the Architect Actually Built

BeaconICT is a **case-routing coordination platform** — not a kiosk network.

- Public phone-first intake at `/start` (6 questions, no account, case code + PIN for recovery)
- **Fit engine** — rules-based scoring of eligibility, hours, barriers, capacity, system stress
- **Blocker tasks** auto-generated per case (e.g., "Apply for City ID", "Complete KanCare")
- **Closed-loop handoffs** — `pending → accepted → completed / declined (reason) → rerouted`. Declines never disappear; every handoff is logged and audited
- **Incident mode** — consumes `system-status` API; at `strained`/`critical` the fit engine re-ranks and the dashboard flags `currentMode=incident`
- Tech: Next.js 16 / React 19 / Postgres (Neon) / Drizzle / Better Auth / Vercel AI SDK + OpenAI / EN+ES

**The Architect's core claim:** Handoff failure is the bottleneck. Closing the loop on handoffs is the highest-leverage intervention.

---

## What Our Oracle Docs Assumed (Pre-Reframe)

- BeaconICT = a 5-kiosk network + coordinated operating model
- Kiosks were *the* access layer; the dashboard + protocol rode on top
- Budget centered on kiosk hardware + kiosk software + HMIS integration
- "Every door is connected" via biometric kiosk enrollment

That framing is now wrong as a description of the whole system. It's still right as a description of **part** of the pilot.

---

## Revised Oracle Position (Scott's Call, 2026-04-18 ~11:46)

**Kiosks stay.** They become the **phone-less access layer** — the equity backstop for people who can't use `/start` on a smartphone because they don't have one, don't have data, or don't have a charged device. The same intake, fit engine, handoff, and incident flows all apply; kiosks are just another front door to the same BeaconICT case record.

### What this preserves
- Our resilience / distributed-design narrative — now framed as *device-resilience* on top of *facility-resilience*
- The 5-site roster (City Hall · Second Light · ALL · QuikTrip 24/7 · CrossRoads 24/7) — still load-bearing; kiosks provide 24/7 authenticated intake without a phone
- Biometric + paper-pass flow — still neutralizes the City ID chicken-and-egg
- Foster-cliff scheduled protocol — unchanged; works through whatever front door the youth uses

### What this changes
- Kiosk is no longer *the* product. It's a **pilot access channel** alongside phone intake, 211 warm-handoff, and case-manager entry
- Handoff-failure cost becomes **the** cost-of-instability engine, not just one input
- The 45→<30-day time-to-housing improvement is the headline KPI (Architect's stated target)
- Dev cost framing: our "$100K–$180K" dev line is no longer "build BeaconICT"; it's **kiosk software + HMIS integration + kiosk↔platform adapter**. Platform dev sits with the Architect team.

---

## Docs That Change

| Doc | Change | Status |
|---|---|---|
| `research/synthesis.md` | Rewrite §1, §3 (Four Moves), §6 (Renewal) to position BeaconICT as coordination platform + kiosks as equity layer. KPI table: add 45→<30 day target. | **TODO** |
| `research/feature_authentication.md` | Reframe as "Kiosk Access Layer" — phone-less equity backstop, not the whole system. | **TODO** |
| `research/problem_frame.md` | Sharpen JTBD around handoff failure, not just gates. | **TODO** |
| `research/deck_skeleton.md` | Slide 4 "Four Moves" and Slide 5 "Kiosk Network" reframed. | **TODO** |
| `research/workflow.mmd` | Add phone-intake entry path alongside kiosk path. | **TODO** |
| `research/timeline.mmd` | No change — phases still hold. | OK |
| `web/index.html` | **Not yet** — per Scott, get docs right first, then dashboard in a separate pass. | **HOLD** |

---

## New Data Points to Surface

From `system-description.md`:

- **45-day Wichita average time-to-housing** vs. 176-day national — Wichita is already 4× faster than the country. Our pitch stops being "Wichita is broken" and becomes "Wichita is already good; this closes the last handoff gap."
- **Target: reduce 45 → <30 days** — a schedulable, measurable KPI.
- **2,252 first-time homeless annually** — the funnel size the pilot has to protect.
- **38% housed within the year · 80% retained at 2 years** — existing performance baseline.
- **$400K operating allocation** (Architect's framing: $500K − $100K mandated marketing). Our Oracle budget should recast lines against this $400K envelope and show what each dollar buys in handoff-failure reduction.
- **13:00 curveball preview:** severe weather + 211 overload + Open Door offline + CrossRoads near capacity. Our curveball response section is still relevant but needs to reference the `currentMode=incident` flow the Architect's platform surfaces.

---

## What the Oracle Team Uniquely Owns Now

- **Cost-of-failed-handoff** quantification (Architect explicitly hands this off to us in §"Key Data Points")
- **Use-of-funds** against the $400K operating envelope
- **Renewal case** — does handoff-failure-avoided $ exceed BeaconICT operating $?
- **Prioritization model** — how the fit engine ranks when beds < people waiting (the equity layer of the fit engine's capacity signal)
- **Kiosk access layer** sizing and placement (5 sites, budget, coverage math)
- **Live dashboard** — the artifact judges see; it reads the same APIs the platform does
- **90-day KPI framework** with the 45→<30 target as the north star

The Architect built the routing. We prove it should be funded and renewed.
