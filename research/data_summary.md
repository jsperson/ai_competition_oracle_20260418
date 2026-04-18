# API Data Summary — "No Wrong Door"

**Source:** `https://aipromptchamp.com/api/challenge/wich/*`
**Last updated:** 2026-04-18T09:00:00-05:00
**Status:** strained (bed availability <20%)

---

## Headline Numbers (community-snapshot)

| Metric | Value | Note |
|---|---|---|
| Total homeless (2025 PIT) | **736** | 541 sheltered · 195 unsheltered |
| YoY change | **+6.1%** | worsening |
| First-time homeless, annual | **2,252** | **69% of people served are newly homeless** |
| People served annually | 3,257 | — |
| Housed within year | **38%** | |
| Permanent retention at 2yr | **80%** | when they reach it |
| Avg days to housing | **45** (Wichita) vs **176** (national) | Wichita is 3.9× faster |
| Per-capita homeless rate | 14 local vs 23 national | |
| **Emergency beds** | **87 total / 17 accessible** | **80% capacity gap** |
| VASH placements annual | 52 | |
| **Foster youth homeless** | **17% age 17 → 29% age 19 → 42% age 21** | 2.5× increase over 4 years |
| Full-time employment | 0.3% at 17 → 44% at 21 | |
| KS youth aging out annually | **583** | |
| Coalition member orgs | 170 | |

## Key Insight Vectors

1. **The bed mismatch (17/87 = 80% gap)** is the single most indictable number. Beds exist but are gated behind referral rules, sobriety, or population restrictions.
2. **69% newly homeless.** This is a *prevention* problem, not a chronic-population problem. Front-door triage matters more than shelter expansion.
3. **Foster cliff.** 42% of foster youth homeless by age 21. The 583 aging out each year are a predictable pipeline — intervention can be scheduled, not reactive.
4. **Wichita already wins on speed.** 45-day avg beats national 4×. Keep what works; fix the gates.

---

## Shelter Inventory (10 providers)

Fields per record: `id, providerName, serviceAudience, servedAges, householdPolicy, requiresReferral, lowBarrierAccess, bedsOnline, bedsInUse, utilizationPct, address, lat, lng, operatorNotes`

**Dashboard use:** bed utilization grid, low-barrier filter, map.

Pain quotes from operatorNotes (examples):
- Union Rescue Mission: breathalyzer + chapel attendance filter out ~⅓ of would-be intakes with active use
- "Beds show available but are not accessible for the unsheltered population who fail to..."

## Intake Network (8 sites)

Fields: `id, siteName, siteType, operatingAgency, openHours, contactPhone, address, lat, lng, intakeMode, liveTransferSupported, supportedLanguages, youthAccess, operatorNotes`

**Dashboard use:** front-door map, hours coverage visualization, warm-handoff gap.

Pain quotes:
- 211 Kansas: "Roughly every third caller ends up in a loop because downstream beds or case managers are unavailable and there is no way to hold a live warm-handoff."

## Transition Programs (8 programs)

Fields: `id, programName, operatingAgency, programType, eligibilityCriteria, servedAges, stayCapMonths, activeEnrollment, slotsAvailable, transitionDropoutRate, intakeLagWeeks, programNotes`

**Dashboard use:** dropout/wait-time bar chart, age-eligibility gap analysis.

Pain quotes:
- DCF IL: "Benefits stop the day the youth turns 21... close to 4 in 10 participants lose contact with the program within the first 90 days post-exit."

## Stabilization Docs (10)

Fields: `id, docName, docCategory, gatesUnlocked, processingDays, knownBlockers, supportResources, feeUsd, docNotes`

**Dashboard use:** document-dependency chain visualization, processing-day waterfall.

Pain quotes:
- Wichita City ID: requires proof of residency that unsheltered residents rarely can document; in-person at City Hall 8–5 only.

## Rehousing Options (10)

Fields: `id, propertyName, ownerOrManager, unitCount, acceptsVouchers, voucherProgramsAccepted, screeningBarriers, medianRent1bd, depositRequired, distanceToTransitMi, lat, lng, neighborhoodRating, propertyNotes`

**Dashboard use:** voucher acceptance map, screening-barrier heatmap, transit proximity.

Pain quotes:
- HumanKind Villas: waitlist 8–12 weeks; coordinated-entry referral required; VI-SPDAT threshold applied.

## System Status (live)

Current: **strained**. Two active alerts:
- status-001 (warning): Effective bed availability <20% (17/87 reachable)
- status-002 (info): Second Light automated bed-matching still coming online (phone handoffs only)

**Dashboard use:** live banner at top showing current status + alert feed.

---

## API Pipeline Plan

- Pre-pull all 7 endpoints at page-load via `fetch()` on the hosted dashboard (with our cached JSON as fallback).
- Compute bed-accessibility gap, dropout rates, and intake bottleneck client-side.
- Status banner reads from `/system-status` every 60s (shows adaptability to curveball when beds/status change at 13:00).
