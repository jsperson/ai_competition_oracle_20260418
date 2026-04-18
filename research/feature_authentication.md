# Feature Note — Customer Authentication / Identity Verification

**Captured:** 2026-04-18
**Source:** Scott (team lead), during execution

---

## Locked Pilot Roster (5 sites)

| # | Site | In formal system? | Hours | Strategic role |
|---|---|---|---|---|
| 1 | **City Hall** | No (gov't seat) | M–F 8–5 | ID workflow anchor — closes the loop between temp pass and permanent Wichita City ID |
| 2 | **Second Light** | Yes — Coordinated Entry hub | M–F 9–5 | HMIS integration, biggest data-leverage site |
| 3 | **Advanced Learning Library** | No (civic / education) | M–Th 9–9, F–Sa 9–6, Su 1–5 | Literacy bridge, WiFi + bathrooms + seating, de-stigmatized civic space |
| 4 | **QuikTrip Downtown** | No (retail / Safe Place) | **24/7** | De-stigmatization + after-hours coverage; no other site provides this |
| 5 | **CrossRoads** | Yes — youth shelter + intake + transition | 24/7 | Transition-age youth / foster-cliff coverage |

**Combined coverage:** QuikTrip Downtown + CrossRoads provide 24/7 access; City Hall, Second Light, and the Advanced Learning Library stack extended daytime + evening coverage. No single point of failure. 2 sites sit inside the formal homeless-services system (Second Light, CrossRoads), 3 sit outside it (City Hall, QuikTrip, ALL) — deliberate, to reach people *before* they're deep in the navigation maze.

**Deliberately not chosen** (and why):
- Open Door — highest-volume walk-in but **offline during the curveball scenario**; building a kiosk story around a site we know can go offline would contradict the resilience narrative.
- Other sites (Union Rescue Mission, Center of Hope, Family Promise, etc.) — served by biometric portability: a person enrolled at any of the 5 kiosks can authenticate at any partner service location.

---

## Summary

Ease of customer authentication is one of our **flagship features**. Every person entering the BeaconICT system gets a durable, dignified, city-recognized identity — enrolled in minutes at any of dozens of existing community locations, with two redundant verification methods (physical card + biometric) for every downstream service interaction.

## Enrollment Flow

1. **Person approaches a kiosk** located at one of three site types:
   - **City Hall** (anchor location)
   - **Safe Place locations** — e.g., QuikTrip and other Safe Place–certified businesses
   - **Civic / education sites** — Advanced Learning Library, other public civic venues
   - **Homeless service centers** — Second Light, Open Door, CrossRoads, etc.
2. **Person completes the City of Wichita ID form** via the kiosk UI, providing required information (this is the standard City ID application — the kiosk is just the intake channel)
3. **Kiosk captures biometric** — fingerprint (primary; hygienic + low-cost + high-reliability)
4. **Kiosk prints a temporary paper pass** on the spot — thermal receipt-style, tied to the individual's biometric record and a pending ID number. **The pass grants same-day access to shelter, intake, and services** while the official City of Wichita ID processes through normal city channels.
5. **From that moment forward**, the person can authenticate with **either**:
   - **Biometric match** (primary — fingerprint scan at any downstream kiosk / service point)
   - **Paper pass or, once issued, the permanent Wichita City ID card** (secondary — barcode / number on the pass)

**Key design choice:** the kiosk does **not** produce the plastic Wichita City ID. The city retains ownership of that program. The kiosk bridges the gap — a person gets *immediate* access to services via the biometric record + temporary pass, then the durable City ID arrives through the normal municipal workflow. No legal / credential jurisdiction fight, no chain-of-custody for plastic card stock at partner sites.

## Why This Is A System-Unblocker

The challenge data (`api_stabilization-docs.json`, doc-001) identifies Wichita City ID as a hard gate:
- *In-person visit to City Hall required, weekdays 8–5 only*
- *Applicant must prove Wichita residency, which unsheltered residents rarely can document*
- *Photo captured on site, no remote option*

This design neutralizes all three blockers:

| Current gate | How we remove it |
|---|---|
| City Hall only, weekdays 8–5 | Kiosks at ~50+ locations including 24/7 QuikTrip Safe Places |
| Residency proof required | Kiosk attestation + biometric capture replace residency documents |
| No remote / same-day option | Instant print-on-site, no mail wait, no return visits |

## Why Multiple Redundant Methods Matter

- **Lost card:** biometric still works — no need to re-enroll
- **Damaged kiosk / offline location:** any other kiosk authenticates the same biometric
- **Curveball resilience:** when Open Door goes offline, every other kiosk site still recognizes the person
- **Dignity:** the person is never "ID-less" even without their card — meaningful for people who lose documents frequently

## Integration Points (Existing Wichita Systems)

- **City of Wichita ID program** — card is an existing, city-recognized credential (not a shelter-only marker)
- **Safe Place network** — already an established community-trust network; kiosks extend what Safe Place signage already promises
- **Homeless service centers** — Second Light, Lord's Diner, Open Door become identity on-ramps, not just service endpoints
- **Second Light HMIS** (when live) — the biometric-to-record link plugs straight into coordinated entry
- **Coordinated Entry VI-SPDAT** — authenticated person flows directly into assessment without re-identifying
- **DCF Independent Living records** — foster youth can be pre-enrolled at exit from care to prevent the post-21 identity cliff

## Why It Scores

| Scoring dimension | How this helps |
|---|---|
| **Problem Understanding** | Directly targets the document-gate chicken-and-egg the challenge data surfaces |
| **Solution Quality** | Kiosk + biometric is proven tech; redundancy means the system degrades gracefully under load |
| **Presentation & Polish** | Simple 5-step flow diagrams well; photogenic kiosks map beautifully |
| **Adaptability** | Distributed kiosks = no single point of failure. Open Door offline? 49 other kiosks work. |
| **AI Mastery** | AI match on biometrics, AI-assisted form filling for low-literacy users, AI translation at kiosk |
| **Leverages Wichita's existing assets** | Safe Place, City ID, coalition sites — all already there |

## Implications for Fund Allocation ($500K Pilot)

Kiosk deployment is a capital line item in the use-of-funds model:

**Per-unit hardware (paper-pass model — NOT plastic ID printer):**

| Component | Range |
|---|---|
| Ruggedized kiosk enclosure + touchscreen + SFF PC | $4,000–$6,000 |
| Thermal receipt / pass printer | $200–$500 |
| Fingerprint biometric scanner | $200–$400 |
| Paper roll + starter consumables | ~$50 |
| Install / site prep | $500–$1,000 |
| **Per-unit subtotal** | **$4,950–$7,950 · planning figure: $6,500** |

**Pilot fleet (~20 units):** $130K hardware at $6.5K/unit.

**Shared / one-time:**

| Line | Range |
|---|---|
| Kiosk software / form engine development | $40K–$80K one-time |
| Biometric matching backend (90-day pilot) | $5K–$15K |
| HMIS / coordinated-entry API integration | $20K–$40K |
| Partner-site staff training | $10K–$25K |
| Evaluation + KPI reporting infrastructure | $10K–$20K |
| Contingency | ~$20K |

(Specific $ amounts locked in `prompts/04b_budget.md` during synthesis.)
