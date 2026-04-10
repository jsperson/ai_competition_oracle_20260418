# PawPath — Synthesis Document

## Meta
- Product: PawPath
- Tagline: "Trusted pet care, one tap away"
- Business type: Marketplace (two-sided)
- Date: 2026-04-18

## Problem Statement
86.9 million US households own pets, yet finding trustworthy care remains fragmented and anxiety-inducing. Pet owners currently juggle word-of-mouth referrals, lightly-vetted gig platforms (Rover, Wag), and rigid boarding kennels — with no integrated way to book daily walks, overnight sitting, grooming, and veterinary guidance in one place. The result: 42% of pet owners report delaying travel or declining social obligations because they can't find reliable care [Source: APPA Consumer Survey, 2024].

## Solution
PawPath is an AI-powered marketplace connecting pet owners with background-checked, certified local providers across walking, sitting, grooming, and veterinary telehealth. Our matching engine profiles each pet's temperament, health needs, and care preferences, then pairs them with providers who specialize in those areas — turning "I hope this works out" into "I know my pet is in the right hands."

## Why Now
Post-COVID pet adoption surged by 23M animals (2020-2022), creating unprecedented demand for flexible care. Simultaneously, hybrid work schedules have made care needs irregular and hard to predict — the old "9-to-5 dog walker" model doesn't fit. AI matching and telehealth infrastructure have matured enough to deliver the trust layer that existing platforms lack.

## Market Size
- TAM: $30.3B — US pet care services market [Source: APPA/IBISWorld, 2025]
- SAM: $8.2B — Pet sitting, walking, grooming in metro areas with 100K+ population [Source: IBISWorld segment analysis, 2025]
- SOM: $12M by Year 3 — Kansas + adjacent metros, 0.15% of SAM [Source: bottom-up from user/booking growth model]
- Growth: 6.2% CAGR, pet services; 19.4% CAGR, vet telehealth [Sources: IBISWorld, Mordor Intelligence, 2025]

## Target Customer
- Primary: Urban/suburban pet owners, 25-45, dual-income households, dog or cat owners, spend $1,500+/year on pet care [Source: APPA, 2024]
- Secondary: Pet care providers (walkers, sitters, groomers) seeking steady booking flow without marketing overhead
- Persona: "Sarah, 34, product manager, adopted a high-energy rescue dog during COVID, works hybrid 3 days in-office, needs flexible daily walks and occasional weekend sitting she can trust"

## Competitive Landscape
| Competitor | What They Do | Weakness | Our Advantage |
|---|---|---|---|
| Rover | Dog sitting/walking marketplace | Light vetting (self-reported reviews only), no vet integration | Background checks + certification + integrated vet telehealth |
| Wag | On-demand dog walking | Walking-only focus, trust incidents in news, no grooming/vet | Full-spectrum services in one app |
| Care.com | Broad care marketplace | Pets are afterthought, thin expertise | Purpose-built for pets with AI matching |
| Local kennels/groomers | In-person facility-based care | Rigid scheduling, stressful for pets, expensive | Flexible in-home care, lower cost, less stress |
| Status quo (word of mouth) | Ask friends/neighbors/Facebook | Unreliable, no accountability, no backup option | Vetted network with QA, ratings, and escalation |

## Differentiators
1. **Trust standard** — Every provider passes background check, pet first aid certification, and in-person skills assessment before listing (not just self-reported reviews)
2. **Vet telehealth integration** — Provider flags health concern → instant licensed vet consult → escalation to emergency clinic if needed; no other booking platform has this
3. **AI matching engine** — Pet temperament profile (energy level, anxiety triggers, medical needs) matched algorithmically to provider specialties and availability
4. **Full-spectrum platform** — Walking, sitting, grooming, and vet telehealth in one app eliminates the 3-4 app juggle

## Revenue Model
- Primary: **15% take rate** on all bookings (provider pays)
- Secondary: **PawPath Certified** provider badge — $29/month subscription for priority placement, booking analytics, and marketing tools
- Tertiary: **Vet telehealth fee** — $35/consult, revenue-shared 70/30 with licensed vets
- Pricing to owners: Transparent provider-set rates; avg booking $35 walk, $65/night sitting, $55 grooming

## 3-Year Financial Projection

### Year 1 (Quarterly)
| | Q1 | Q2 | Q3 | Q4 | Y1 Total |
|---|---|---|---|---|---|
| GMV | $45K | $120K | $280K | $520K | $965K |
| Revenue (15% take + subs) | $8K | $22K | $52K | $98K | $180K |
| COGS | $3K | $7K | $14K | $24K | $48K |
| Gross Margin | 63% | 68% | 73% | 76% | 73% |
| OpEx | $85K | $90K | $95K | $100K | $370K |
| EBITDA | ($80K) | ($75K) | ($57K) | ($26K) | ($238K) |

### Years 2-3 (Annual)
| | Year 2 | Year 3 |
|---|---|---|
| GMV | $4.2M | $14M |
| Revenue | $780K | $2.5M |
| COGS | $175K | $475K |
| Gross Margin | 78% | 81% |
| OpEx | $620K | $1.4M |
| EBITDA | ($15K) | $625K |

### Key Assumptions
- 15% average take rate on GMV, growing slightly as subscriptions scale
- 20% MoM booking growth Q1-Q4 Y1, decelerating to 12% MoM in Y2
- Gross margin improves as payment processing becomes smaller share of revenue (subscriptions + telehealth have no payment-processing-on-GMV cost)
- Provider CAC: $45 (local partnerships, social); Owner CAC: $22 (referrals, paid social)
- 40% repeat booking rate within 90 days
- Wichita launch Q1, Kansas City + OKC expansion Y2, 3 additional metros Y3

## Funding Ask
- Amount: **$750K** (Seed)
- Runway: **18 months** (through Q2 Y2)
- Use of funds:
  - 50% Engineering & Product ($375K) — platform build, AI matching, vet telehealth integration
  - 25% Sales & Marketing ($187K) — provider onboarding, owner acquisition, local partnerships
  - 15% Operations ($112K) — background check program, provider certification, support
  - 10% G&A & Reserve ($76K)
- Milestones this buys:
  1. 500 vetted providers and 5,000 active pet owners on platform
  2. $4M+ annualized GMV run rate
  3. Expansion to 3 metro markets beyond Wichita
  4. Positioned for Series A at $8-10M based on GMV trajectory

## Operational Workflow
- Trigger: Pet owner opens app, selects service type (walk/sit/groom/vet)
- Steps:
  1. Owner submits booking request with pet profile, dates, preferences
  2. AI engine matches to top 3 available providers based on pet temperament, provider specialty, proximity, ratings
  3. Owner selects provider; provider confirms booking
  4. Provider performs service; real-time GPS tracking (walks), photo/video updates
  5. Post-service: provider submits care report (notes, photos, any concerns flagged)
  6. If health concern flagged → vet telehealth consult triggered → vet assesses → escalation to emergency clinic if needed
  7. Owner rates and reviews; provider rated on PawPath quality rubric
  8. Payment processed (provider paid minus 15% platform fee)
- Decision points: Provider match selection, health concern escalation, quality score thresholds
- Escalation: Concern flagged → vet consult → emergency referral; Quality score below 4.0 → provider review → retraining or removal
- End state: Service complete, both parties rated, payment settled, care report archived

## Key Metrics (for slides)
- 86.9M US pet-owning households [Source: APPA, 2024]
- $30.3B US pet care services market [Source: IBISWorld, 2025]
- 42% of pet owners delay travel due to unreliable care [Source: APPA Consumer Survey, 2024]
- 23M pets adopted during COVID surge [Source: ASPCA, 2023]
- $1,533 average annual spend per dog [Source: APPA, 2024]

## Sources
1. APPA National Pet Owners Survey, 2024 — pet ownership stats, spending data
2. IBISWorld — US Pet Care Services Market Report, 2025 — TAM, segment sizing
3. Grand View Research — Pet Grooming Market, 2025 — grooming segment
4. Mordor Intelligence — Veterinary Telehealth Market, 2025 — vet telehealth CAGR
5. ASPCA — Pet Adoption Statistics, 2023 — COVID adoption surge
6. APPA Consumer Spending Survey, 2024 — travel delay stat, annual spending
