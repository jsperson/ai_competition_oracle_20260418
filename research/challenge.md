# Wichita Regional Challenge — "No Wrong Door"

**Source:** https://aipromptchamp.com/regional/wichita-2026/challenge
**Fetched:** 2026-04-18
**Track:** Oracle

---

## Overview

The "No Wrong Door" challenge tasks teams with building a transition system that prevents homelessness and supports foster youth in Wichita. The city offers **$500,000** for a 90-day pilot ($100,000 reserved for marketing and adoption).

## Problem Statement

Wichita has caring organizations and services — coordinated entry, Housing First, rapid rehousing, shelters, supportive housing, and more — but the system is "fragmented, referral-heavy, and hard to navigate at the moment people are least able to navigate it."

**Key Statistics:**
- 736 people homeless (2025 PIT Count)
- 87 unused beds / 17 usable (capacity mismatch)
- 45-day average duration vs. 176-day national average
- Foster youth homelessness escalates: 17% → 29% → 42% by age

## Tracks

### The Architect — Build the Prototype
Working prototype routing people through crisis, stabilization, and housing transition.
- Public intake flow
- Case-manager dashboard
- Bed and pathway fit matcher
- Document-and-benefits checklist
- Youth transition navigator
- Housing readiness tracker

### The Oracle — Build the Dashboard and Intervention Model ⬅ **OUR TRACK**
Dashboard, operating model, and business case for the $500K allocation and 90-day pilot.
- Transition bottleneck dashboard
- Use-of-funds model
- Prioritization model
- Youth handoff failure analysis
- Cost-of-instability analysis
- Pilot KPI framework
- Renewal case

### The Muse — Build the Trust and Adoption System
Use the $100K marketing budget to build messaging and adoption credibility.
- Youth-friendly outreach kit
- Landlord trust campaign
- Bilingual pathway messaging
- Anti-stigma communications
- Brand system
- Channel plan and budget

## Scoring (1–5 each, × 4 judges = /100)

| Dimension | Evaluation |
|-----------|-----------|
| Problem Understanding | Did you grasp the challenge and understand the data? |
| Solution Quality | Is it sound, workable, well-reasoned? |
| Presentation & Polish | Well-built, clearly presented, interactive? |
| Adaptability | How did you respond to the curveball? |
| AI Mastery | Creative AI direction and iteration evidence? |

## Curveball (1:00 PM Update)

Three simultaneous crises:

1. **Severe weather activation:** ~60 displaced residents overload the shelter network and 211 Kansas; intake queue backs up.
2. **Open Door offline:** Highest-volume daytime walk-in hub closes 48–72 hours due to roof damage; Center of Hope absorbs overflow at reduced hours.
3. **CrossRoads at capacity:** 1 of 12 beds available; 4 transition-age youth placements disrupted by weather are expected within 72 hours.

Teams must adapt solutions to reroute around the damaged site, manage emergency volume, and prioritize foster youth without becoming youth-only.

## Required Assets (Must Work With Existing)

Second Light, Open Door, H.O.T., CrossRoads, BRIDGES, DCF IL, City ID, NEXTenant, Housing First, and rapid rehousing pathways.

## Challenge Data API

**Base URL:** `https://aipromptchamp.com`

| Endpoint | Description | Records |
|----------|-------------|---------|
| `/api/challenge/wich/community-snapshot` | Core indicators and 2025 PIT data | 1 snapshot |
| `/api/challenge/wich/shelter-inventory` | Shelter and program fit data | ~10 providers |
| `/api/challenge/wich/intake-network` | Front-door entry pathways | ~8 intake sites |
| `/api/challenge/wich/transition-programs` | Transition-age youth supports | ~8 programs |
| `/api/challenge/wich/stabilization-docs` | Friction-heavy stabilization steps | ~10 documents |
| `/api/challenge/wich/rehousing-options` | Rehousing and landlord placement | ~10 properties |
| `/api/challenge/wich/system-status` | System status and live alerts ⚡ | Live status |

Optional: Append `?zip=true` for compressed responses. CORS enabled.

## Actual Timeline

- 09:00 — Registration & Coffee
- 09:30 — Opening Ceremony
- 10:00 — **Challenge goes live; Block 1 build (2 hours)**
- 12:00–13:00 — Lunch
- 13:00 — **Curveball announced**
- 13:00–14:00 — Block 2: continue and adapt
- 14:00–14:45 — Speaker sessions
- **14:30 — Submissions due**
- 15:00–15:45 — Tradeshow judging
- 15:45–16:30 — Finals and awards

## Submission

- Form fields: Full Name (req), Email (req), Track (req), Team Name (opt), **Submission Link (req — public URL: website, dashboard, Google Doc, Figma, etc.)**, Notes (opt), Event Code (req, announced at event)

## What Winning Looks Like

- Reduce confusion about where to start
- Reduce failed handoffs between systems
- Make bed and program matching more precise
- Integrate documents and benefits into housing workflow
- Help youth move toward stable adulthood
- Leverage Wichita's existing assets
