# BeaconICT — Synthesis

**Product:** BeaconICT
**Tagline:** *Light the way forward.*
**Track:** Oracle (dashboard + operating model + business case)
**Date:** 2026-04-18

---

## 1. Elevator (60 seconds)

Wichita doesn't have a capacity problem — it has a **gate problem**. 87 shelter beds exist; 17 are reachable after sobriety, population, and referral filters. Every closed door costs the county ~$7,000/person/year in emergency services. 583 Kansas foster youth age out each year; 42% are homeless by 21. The system is absorbing more people than it can route, and nothing schedules for the predictable failures.

**BeaconICT** turns the existing 170-org coalition into a connected system: a kiosk network that enrolls anyone in minutes, a live dashboard that exposes bottlenecks weekly (not annually), and a scheduled foster-youth protocol that meets the 16-year-old *before* the cliff. Same $500K the city is already budgeting — but directed where emergency costs are compounding, and measured against outcomes the coalition can defend at renewal.

---

## 2. The System Today

| Headline number | Source |
|---|---|
| 736 people homeless (2025 PIT) | community-snapshot |
| 17 of 87 beds actually reachable | shelter-inventory + operatorNotes |
| 69% newly homeless | community-snapshot |
| 42% of foster youth homeless by 21 | transition-programs |
| ~$5M/yr current emergency-service floor (Douglas County rate × 736) | external research |
| "Every third 211 caller loops" | operatorNotes |

**Three diagnoses:**
1. **Documents gate services; services gate documents.** City ID requires residency proof + weekday City Hall visit. Shelters require ID. Classic chicken-and-egg.
2. **No warm handoff.** Every front door has its own screening rules; no partner can see where else a person has been routed.
3. **The foster cliff is predictable, and the system waits for it.** 583 youth/year is a fixed cohort. Intervention is schedulable. It isn't scheduled.

---

## 3. The Intervention — Four Moves

### Move 1 — Kiosk Network (authentication unblocker)
5 kiosks at City Hall, Second Light, Advanced Learning Library, QuikTrip Downtown (24/7 Safe Place), CrossRoads (24/7 youth). QuikTrip + CrossRoads provide 24/7 coverage; City Hall, Second Light, and ALL stack extended daytime + evening hours. Biometric + paper-pass flow bridges the gap to permanent City ID. 2 sites inside the formal homeless-services system, 3 outside it — deliberately reaches people *before* they're deep in the navigation maze. See `feature_authentication.md`.

### Move 2 — Live Coalition Dashboard
Pulls the 7 live API endpoints. Surfaces: reachable-beds delta, 211 loop rate, kiosk enrollments, foster-cohort milestone status, emergency-cost accrual. Weekly review, not annual. City budget office sees where to rebalance in-quarter.

### Move 3 — Scheduled Foster-Youth Protocol
Pre-enroll at DCF Independent Living intake (age 16). Milestones at 17, 18, 19, 20, 21. Kiosk enrollment at exit from care = identity cliff neutralized. 23% reduction in youth homelessness is the national benchmark for extended foster care — this is a measurable, schedulable outcome.

### Move 4 — Coordinated Operating Model
The 170-org coalition already exists. Governance stays with United Way of the Plains. We add: a shared intake record (via kiosk biometric), a referral queue every partner can see, and a weekly coalition review tied to the dashboard.

---

## 4. $500K Pilot Budget

| Line | Amount | Status |
|---|---|---|
| Kiosk hardware (5 × $6,500) | $32,500 | **Locked** |
| Kiosk software + HMIS integration | $100K–$180K | **TBD** pending system description |
| Biometric matching backend (90d) | $10,000 | Locked |
| Partner-site training + ops | $10,000 | Locked |
| Case-management diversion flex fund | $50,000 | Locked |
| Evaluation + KPI infrastructure | $35,000 | Locked |
| DCF foster integration | $15,000 | Locked |
| Phase 2 scaling prep | $15,000 | Locked |
| Contingency | $20,000 | Locked |
| Marketing / adoption (mandated) | $100,000 | Locked |
| **Subtotal locked** | **$287,500** | |
| **Dev envelope remaining** | **~$212,500** | absorbs dev TBD |

Dev cost will land inside the envelope. If it lands at $150K (midpoint), $62,500 rolls into contingency + Phase 2 scaling prep.

---

## 5. Pilot KPI Framework (90-day outcomes)

| KPI | Baseline | Target (90d) |
|---|---|---|
| Reachable beds / total beds | 17 / 87 (20%) | 35 / 87 (40%) via gate-removal + better matching |
| 211 loop rate | ~33% | <15% via warm-handoff queue |
| Kiosk enrollments | 0 | 300+ |
| Median time from intake → bed match | unknown (est. days) | <2 hours |
| Foster youth pre-enrolled at 16–17 | 0 | 50+ |
| Emergency spend avoided (imputed) | — | >$500K annualized run-rate by day 90 |

---

## 6. Renewal Case — Cost-of-Instability Math

- Current emergency-service floor: **~$5.15M/yr** (736 × $7K, Douglas County conservative rate)
- A $500K pilot diverting 10% of that cost = **break-even year 1**
- Housing First local 2-year retention: 80% (above national benchmark)
- Every foster youth diverted from the cliff: $40K–$150K/yr avoided over next decade
- **Renewal ask:** If year 1 hits KPIs, pilot has already paid for year 2

**Scoring scenarios:**
- Conservative (10% diversion, 50 youth pre-enrolled): ROI 1.0× in year 1, 2.1× cumulative year 2
- Base (15% diversion, 75 youth): ROI 1.5× year 1, 3.4× year 2
- Stretch (20% diversion, 100 youth): ROI 2.0× year 1, 4.8× year 2

---

## 7. Curveball Readiness

When Open Door goes offline:
- Kiosks at 4 other sites still authenticate anyone previously enrolled
- QuikTrip Downtown kiosk provides 24/7 coverage — no degradation in after-hours access
- Dashboard surfaces the outage in the "System Status" pane; coalition reallocates in <60 min
- Biometric portability = no one becomes ID-less because a building closed

The design is distributed on purpose. Single points of failure are the problem, not the solution.

---

## 8. Risks & Mitigations

| Risk | Mitigation |
|---|---|
| City won't cede ID-card issuance | We don't ask them to — paper pass bridges the gap, permanent City ID stays municipal |
| Biometric privacy concerns | Opt-in, minimum viable template, kept in HMIS-aligned secure store, destroyed on request |
| Partner-site staff burden | Kiosks are self-serve; training is a half-day; dashboard reduces inbound calls |
| HMIS not live yet | Kiosk-to-HMIS adapter stubs in place; go-live plugs straight in without rework |
| QuikTrip pulls Safe Place status | 4 other sites retain 24/7 via CrossRoads; marketing adoption budget covers replacement siting |

---

## 9. Why This Wins the Scoring Dimensions

| Dimension | How we score |
|---|---|
| Problem Understanding | Names the gate problem, not the capacity problem. Cites the specific data points the challenge surfaces. |
| Solution Quality | Kiosk + biometric is proven tech. Four coordinated moves, not one silver bullet. Redundant by design. |
| Presentation & Polish | Air Capital palette. 5-step enrollment flow. Live dashboard on the actual API feeds. Print-ready deck + one-pager. |
| Adaptability | Distributed kiosks; dashboard-driven weekly rebalancing; curveball response built into the architecture, not bolted on |
| AI Mastery | AI biometric match, AI-assisted form filling for low-literacy users, AI translation at kiosk, AI-surfaced bottlenecks in dashboard |
| Leverages Wichita assets | Safe Place network, City ID program, 170-org coalition, Second Light HMIS — all existing, all integrated |

---

## 10. The Mission in One Sentence

**Turn every existing door in Wichita into a connected one — so asking for help is where the system starts working, not where it fails.**
