# AI Prompt Championship — KC Regional Challenge 2026

**Source:** https://www.aipromptchamp.com/regional/kansascity-2026/challenge
**Date:** March 28, 2026
**Location:** KC Digital Drive, 710 Central St, Kansas City, MO 64105
**Usage:** Dry Run #1 scenario (2026-04-14)

---

## Challenge Overview

Kansas City has a food access problem. Two grocery stores closed last year in neighborhoods that were already struggling.

**Key Facts:**
- 1 in 7 Kansas Citians are food insecure — a 10-year high
- City food bank lost 3 million pounds from federal funding cuts
- Contract award: $500,000
- Operating budget: $150,000
- Timeline: 60 days to prove viability

---

## Track Requirements

### The Architect — Build the Product
Create a working tool addressing food access: dashboard, logistics app, alert system, or pantry finder. Judges evaluate: Does it work? Real problem-solving? Would people use it? AI implementation quality?

### The Oracle — Build the Business
Develop financial models and business strategy. Must show:
- $500K budget allocation
- 60-day execution plan
- City contract renewal strategy (demonstrate ROI)

Judged on: mathematical validity, data-driven approach, demonstrable ROI, AI-assisted analysis.

### The Muse — Build the Brand & Get Users
Design go-to-market strategy targeting families and partners. Requires audience research, realistic channel selection, and produced marketing materials.

---

## Scoring System

All tracks scored on five dimensions (each 1-5):

| Dimension | What Judges Ask |
|-----------|----------------|
| 1. Problem Understanding | Did they actually understand the problem? Do they know who the users/customers are and what they need? |
| 2. Solution Quality | Is the solution good? Is the business plan sound? Is the product useful? |
| 3. Presentation & Polish | Is it well-built and clearly presented? Can you interact with the dashboard? |
| 4. Adaptability | How well did they respond to the curveball? (scored after Block 2) |
| 5. AI Mastery | How effectively did they use AI? Did they direct it or just accept first outputs? |

**Rating Scale:** 1 = Didn't address, 2 = Significant gaps, 3 = Adequate, 4 = Strong work, 5 = Exceptional

**Total:** 25 points per judge x 4 judges = 100-point final score

---

## Challenge Data

### Store Closures (2024-2025)

| Store | ZIP | People Affected |
|-------|-----|----------------|
| Save-A-Lot | 64127 | 12,400 |
| Price Chopper | 64130 | 18,700 |
| Aldi | 64124 | 9,200 |
| Dollar General Market | 64128 | 6,100 |

### Highest-Need ZIPs

| ZIP | Poverty | Hispanic % | No Vehicle | Food Insecure |
|-----|---------|------------|------------|---------------|
| 66101 | 44.6% | 62.8% | 48% | 24.1% |
| 64127 | 41.3% | — | 45% | 21.4% |
| 66105 | 39.8% | 71.4% | 51% | 22.6% |

### API Endpoints

**Base URL:** `https://aipromptchamp.com/api`

| Endpoint | Data | Filters |
|----------|------|---------|
| `/api/challenge/311-calls` | Housing/utility distress by ZIP | `?zip=` |
| `/api/challenge/pantries` | Locations, hours, language, ID requirements, cold storage | `?zip=`, `?language=` |
| `/api/challenge/food-atlas` | USDA food desert by census tract | `?zip=` |
| `/api/challenge/store-closures` | Grocery closures 2024-2025 | — |
| `/api/challenge/transit` | Bus stops near food resources | `?near=lat,lng&radius=` |
| `/api/challenge/demographics` | Census: poverty, Hispanic %, vehicle access | `?zip=` |
| `/api/challenge/supply-alerts` | Federal supply status | — |
| `/api/challenge/harvest` | After the Harvest priority ZIPs | — |

**Technical:** JSON format, CORS enabled

### Pantry Network
12 operational locations with varying hours, multilingual support, and specialized services (mobile distribution, cold storage, refugee services).

---

## Curveball (announced at 1:00 PM)

Two mid-challenge changes:

1. **Community Vote Requirement:** Two of three priority zones now need resident approval. 14-day vote window. One zone is 80% Spanish-speaking.
2. **Perishable Supply Challenge:** 1,000 pounds fresh produce donated. Spoils in 48 hours. Must determine distribution and logistics.

---

## Timeline

| Time | Block |
|------|-------|
| 09:00 | Registration & Coffee |
| 09:30 | Opening Ceremony |
| 10:00 | Challenge unlocks |
| 10:00-12:00 | Build Block 1 |
| 12:00-1:00 | Lunch |
| 1:00 | Curveball announcement |
| 1:00-2:30 | Build Block 2 + adaptation |
| 2:30 | Submission deadline |
| 3:00-3:45 | Tradeshow judging |
| 3:45-4:30 | Finals & awards |

---

## Submission

Public-facing link (website, dashboard, Google Doc, Figma, etc.) due by 2:30 PM CT.

---

## Printable Resources

- Data Brief: https://aipromptchamp.com/challenge/print/data-brief.html
- Judge Scorecard: https://aipromptchamp.com/challenge/print/scorecard.html
