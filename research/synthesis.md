# BeaconICT — Synthesis

**Product:** BeaconICT
**Tagline:** *Light the way forward.*
**Track:** Oracle (dashboard + operating model + business case)
**Date:** 2026-04-18

---

## 1. Elevator (60 seconds)

> *Neighbors in transition are looking for the next step toward stable housing. Housing Partners provide the homes. Navigation Partners help light the way.*

Wichita is already good at housing neighbors — **45-day average time-to-housing vs. 176 nationally**. The city is 4× faster than the country. The failure isn't pace. It's **handoffs**: 211 refers a neighbor to Open Door, Open Door refers them to Second Light, Second Light refers them to CrossRoads, CrossRoads is youth-only, the adult walks away. Nobody tracks the loop. Nobody knows it happened. 583 Kansas foster youth age out each year and 42% are without stable housing by 21, largely because the identity-and-benefits handoff at the foster cliff has no closed loop.

**BeaconICT** — the platform the Architect team is building — closes that loop. Phone-first public intake at `/start` feeds a rules-based fit engine that matches neighbors to Housing Partners through their Navigation Partners; every handoff is logged `pending → accepted → completed → declined (reason) → rerouted`; incident mode re-ranks in real time when the system strains. The Oracle track's job is to prove this layer is worth funding and to keep the access layer equitable: a **5-kiosk network** for neighbors who don't have phones, so the coordination platform reaches everyone — not just the ones with a charged device. Same $500K the city is already budgeting. New math on what it buys.

---

## 2. The System Today

| Headline number | Source |
|---|---|
| 736 neighbors in transition (2025 PIT) | community-snapshot |
| **45 days** average time-to-housing in Wichita | system-description (Architect) |
| 176 days national average time-to-housing | system-description |
| 17 of 87 beds actually reachable after filters | shelter-inventory + operatorNotes |
| 69% newly in transition · 2,252 first-time annually | community-snapshot |
| 38% housed within a year · 80% retained at 2 years | community-snapshot |
| 42% of foster youth without stable housing by 21 | transition-programs |
| "Every third 211 caller loops" | operatorNotes |
| System status at launch | **strained** (api_system-status) |

**Three diagnoses:**
1. **Handoff failure is the bottleneck.** Wichita moves fast when handoffs work. They just don't always work. No one tracks declines, no one logs reroutes, nobody closes the loop.
2. **Documents gate services; services gate documents.** City ID requires residency proof + weekday City Hall visit. Shelters require ID. Classic chicken-and-egg — a blocker the fit engine can surface, but only if the neighbor can reach the system in the first place.
3. **The foster cliff is predictable, and the system waits for it.** 583 youth/year is a fixed cohort. Intervention is schedulable. It isn't scheduled.

---

## 3. The Intervention — Four Moves

### Move 1 — BeaconICT Coordination Platform (the Architect's build)
Phone-first public intake at `/start`. Six questions, no account, case code + PIN for recovery. The **fit engine** ranks Wichita's providers against the caller's actual profile (eligibility, hours, barriers, current capacity, system stress) and returns a plain-language recommendation — not "here are your options," but "CrossRoads is your best option tonight *because*..." **Closed-loop handoffs** (`pending → accepted → completed / declined / rerouted`) make every decline audit-able. **Incident mode** re-ranks when the system moves from `normal` → `strained` → `critical`. Full English + Spanish. This is the routing layer the coalition has lacked for years.

### Move 2 — Kiosk Access Layer (the equity backstop)
5 kiosks at City Hall, Second Light, Advanced Learning Library, QuikTrip Downtown (24/7 Safe Place), CrossRoads (24/7 youth). QuikTrip + CrossRoads provide 24/7 coverage; City Hall, Second Light, and ALL stack extended daytime + evening hours. Biometric + paper-pass flow bridges the gap to permanent City ID. 2 sites inside the formal Navigation Partner network, 3 outside it — deliberately reaches neighbors *before* they're deep in the navigation maze.

**The kiosks don't duplicate the phone path — they extend it.** A neighbor without a phone, without data, or with a dead battery completes the same `/start` intake at a kiosk, receives the same case code + PIN, gets the same fit-engine recommendation, and every downstream handoff lands in the same closed-loop queue. Without this layer, BeaconICT's equity is gated by device ownership. See `feature_authentication.md`.

### Move 3 — Scheduled Foster-Youth Protocol
Pre-enroll at DCF Independent Living intake (age 16). Milestones at 17, 18, 19, 20, 21. Kiosk enrollment or platform onboarding at exit from care = identity cliff neutralized. Blocker tasks auto-generate (ID, KanCare, benefits, BRIDGES referral) and ride the same closed-loop handoff queue. 23% reduction in youth housing instability is the national benchmark for extended foster care — this is a measurable, schedulable outcome.

### Move 4 — Coordinated Operating Model
The 170-org coalition already exists. Governance stays with United Way of the Plains. The platform adds: a shared intake record (code + PIN or biometric), a triage queue every partner can see, auditable decline reasons, and a weekly coalition review tied to the live dashboard.

---

## 4. $500K Pilot Budget

**Scope:** $100K marketing & adoption is mandated; $400K is the operating envelope Oracle allocates.

| Line | Amount | Status |
|---|---|---|
| Marketing & adoption (mandated) | $100,000 | **Locked** (Muse track) |
| Kiosk software + HMIS integration + platform adapter | $150,000 | Dev midpoint ($100K–$180K range) |
| Case-management diversion flex fund | $50,000 | Locked |
| Evaluation + KPI infrastructure | $35,000 | Locked |
| Kiosk hardware (5 × $6,500) | $32,500 | Locked |
| Contingency | $20,000 | Locked |
| Phase 2 scaling prep | $15,000 | Locked |
| DCF foster integration | $15,000 | Locked |
| Biometric matching backend (90d) | $10,000 | Locked |
| Partner-site training + ops | $10,000 | Locked |
| Reserve buffer (absorbs dev range) | $62,500 | Flex |
| **Total** | **$500,000** | |

Dev cost will land inside the envelope. If the $150K midpoint holds, $62,500 reserve rolls into contingency + Phase 2 scaling prep. The coordination platform itself is the Architect team's build; Oracle's dev line funds **kiosk software, HMIS integration, and the kiosk↔platform adapter**.

---

## 5. Pilot KPI Framework (90-day outcomes)

| KPI | Baseline | Target (90d) | Why it matters |
|---|---|---|---|
| **Median time-to-housing** | **45 days** | **< 30 days** | Headline metric. Architect's stated target. Direct handoff-closing proxy. |
| Handoff completion rate | Unknown (untracked) | > 80% accepted→completed | New visibility; the data the system has never had |
| Reachable beds / total beds | 17 / 87 (20%) | 35 / 87 (40%) | Gate-removal + better matching |
| 211 loop rate | ~33% | < 15% | Warm-handoff queue replaces phone-tree dead-ends |
| Kiosk enrollments (phone-less) | 0 | 300+ | Equity layer reaches real volume |
| Platform intakes (phone-first) | 0 | 1,500+ | Architect's primary channel |
| Foster youth pre-enrolled at 16–17 | 0 | 50+ | Schedulable cohort, measurable cliff |
| Emergency spend avoided (imputed) | — | > $500K annualized run-rate | Renewal case fuel |

---

## 6. Renewal Case — Cost-of-Instability Math

- Current emergency-service floor: **~$5.15M/yr** (736 × $7K, Douglas County conservative rate)
- **Cost of a failed handoff:** staff time (re-intake ~45 min), lost momentum (avg. +3 days in crisis), higher probability of cycling back. Conservatively $350–$600 per failed handoff × thousands per year = six-to-seven-figure drag.
- A $500K pilot diverting **10%** of the $5.15M emergency floor = break-even year 1.
- Housing First local 2-year retention: **80%** (above national benchmark) — every day shaved off time-to-housing compounds retention economics.
- Every foster youth diverted from the cliff: $40K–$150K/yr avoided over next decade.
- **Renewal ask:** If year 1 hits KPIs, pilot has already paid for year 2.

**Scoring scenarios:**
- Conservative (10% diversion, 50 youth pre-enrolled, 45→38 day median): ROI 1.0× year 1, 2.1× cumulative year 2
- Base (15% diversion, 75 youth, 45→30 day median): ROI 1.5× year 1, 3.4× year 2
- Stretch (20% diversion, 100 youth, 45→25 day median): ROI 2.0× year 1, 4.8× year 2

---

## 7. Curveball Readiness

**The 13:00 scenario (as announced):** severe weather event · ~60 displaced residents entering the shelter network · 211 overloaded · Open Door offline for emergency roof repair · Center of Hope absorbing overflow at reduced hours · CrossRoads near capacity · foster placements disrupted, pushing more youth into the system. BeaconICT's platform raises `currentMode = "incident"`; the fit engine re-ranks; the Oracle dashboard reads the same `system-status` feed and surfaces the switch. The live dashboard has a judge-demo toggle at `?incident=1` that flips the whole view to critical.

**We pre-baked 4 of the 5 elements** into the design docs before the scenario was public (severe weather, 211 overload, Open Door offline, CrossRoads near capacity). The 5th — foster placement disruption — is the live validation of Move 3: the scheduled foster protocol exists *because* system-strain days push foster kids first, and Wichita doesn't have a closed loop to catch them today.

When the API flips to critical:
- **Open Door offline:** fit engine deprioritizes Open Door; overflow routes (Union Rescue, Family Promise, weather-shelter overflow) surface automatically
- **Center of Hope reduced hours:** hours are a scored input on every recommendation; the engine ranks it lower during the closed window, higher when re-opened — neighbors don't walk to a locked door
- **211 overloaded:** phone-first `/start` absorbs the spill; every minute of 211 wait is a minute BeaconICT can instead be matching a case
- **CrossRoads near capacity + foster disruption:** prioritization model scores cliff-proximate youth highest; pre-enrolled 16–17 cohort already in the queue; flex fund unlocks motel bridge vouchers for overflow — Move 3 proving itself in real time
- **~60 weather-displaced:** surge hits the shared triage queue, not a single staff inbox; exposure-weighted scoring floats unsheltered cases up; coalition review fires in <60 min
- **Kiosk path:** 4 of 5 kiosks remain operational; QuikTrip Downtown + CrossRoads retain 24/7 coverage; biometric portability means no one becomes ID-less because a building closed

The design is distributed on purpose — device-resilience on top of facility-resilience. Single points of failure are the problem, not the solution.

---

## 8. Risks & Mitigations

| Risk | Mitigation |
|---|---|
| City won't cede ID-card issuance | We don't ask them to — paper pass bridges the gap, permanent City ID stays municipal |
| Biometric privacy concerns | Opt-in, minimum viable template, kept in HMIS-aligned secure store, destroyed on request |
| Phone-first excludes the phone-less | Kiosk access layer covers this exact gap — why it stayed in scope |
| Partner-site staff burden | Kiosks are self-serve; training is a half-day; dashboard reduces inbound calls |
| HMIS not live yet | Kiosk-to-HMIS adapter stubs in place; go-live plugs straight in without rework |
| Handoff data too sparse early | Platform captures every handoff from day 1; 30-day baseline is the floor, 90-day target is the goal |
| QuikTrip pulls Safe Place status | 4 other sites retain coverage (CrossRoads is also 24/7); marketing adoption budget covers replacement siting |

---

## 9. Why This Wins the Scoring Dimensions

| Dimension | How we score |
|---|---|
| Problem Understanding | Names the **handoff failure** diagnosis, not just capacity. Quotes Wichita's 45-day pace as proof the fix is specific, not systemic. Cites the specific data points the challenge surfaces. |
| Solution Quality | Coordination platform + equity access layer. Four coordinated moves, not one silver bullet. Redundant by design — phone or kiosk, either works. |
| Presentation & Polish | Air Capital palette. Live dashboard reading the same APIs the platform reads. Print-ready deck + one-pager. |
| Adaptability | Distributed access (phone + 5 kiosks); platform has native incident mode; curveball response built into the architecture, not bolted on. |
| AI Mastery | Rules-based fit engine + AI-generated plain-language recommendations, AI-assisted form filling for low-literacy users, AI translation (EN/ES native), AI-surfaced bottlenecks on the dashboard. |
| Leverages Wichita assets | Safe Place network, City ID program, 170-org coalition, Second Light HMIS, existing 45-day pace — all existing, all amplified. |

---

## 10. The Mission in One Sentence

**Close the loop on every handoff in Wichita — so asking for help is where the system starts working, not where it fails.**
