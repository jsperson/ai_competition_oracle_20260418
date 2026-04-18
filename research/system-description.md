# BeaconICT — System Description

---

## What BeaconICT Is

BeaconICT is a **No Wrong Door coordination platform** for Wichita's homelessness and foster-youth services network.

It is not a resource directory. It is not a referral list. It is a **case-routing control plane** that turns fragmented multi-agency services into a single, auditable, closed-loop workflow.

---

## The Problem It Solves

Wichita has 736 homeless residents (2025 PIT count) and a network of caring organizations — Second Light, Open Door, CrossRoads, BRIDGES, DCF IL, H.O.T., and others. The system is not empty. It is **fragmented**.

The result:
- A person calls 211 and gets a list of shelters
- They walk to Open Door; Open Door refers them to Second Light
- Second Light has a waitlist and refers them to CrossRoads
- CrossRoads is youth-only; the adult walks away
- No one tracked this. No one knows the loop happened.

Wichita's 45-day average time-to-housing (vs. 176-day national average) shows the city can move fast — **when handoffs work**. BeaconICT is built to make handoffs work every time.

Foster youth are the hardest case: homelessness risk jumps from 17% at age 17 to 42% at age 21. They exit care without IDs, without benefits enrolled, without housing secured. Every failed handoff in that window costs the system more than a successful one would have.

---

## How It Works

### 1. Public Intake (No Account Required)

Anyone — a youth aging out of foster care, a family in crisis, a veteran — opens BeaconICT on their phone at `/start`. They answer six questions:

- Who needs help? (age band, household type)
- What's the most urgent need? (shelter / documents / benefits / housing / transition)
- What barriers exist? (no ID, no transport, no benefits, behavioral health, justice history, foster transition)
- Is there a safe way to follow up?

No email. No password. The system creates a secure case identity and issues a **case code + PIN** for recovery.

### 2. Fit Engine

The intake profile is run through BeaconICT's **fit engine** — a rules-based scoring system that ranks Wichita's available providers based on:

- **Eligibility** — Does this provider serve this person's age, household type, and population?
- **Referral rules** — Is a referral required, or is this a direct-access provider?
- **Hours** — Is this provider open right now?
- **Barriers** — Does the person lack something this provider requires (ID, sobriety, referral letter)?
- **Current capacity** — Is the provider at or near capacity?
- **System stress** — Is the network in normal or incident mode?

The engine outputs a **ranked recommendation list with plain-language explanations** — not "here are your options," but "CrossRoads is your best option tonight because they are 24/7, low-barrier, and accept youth without ID. Open Door is not recommended because they have no overnight capacity."

Rules decide. AI interprets and explains.

### 3. Case Record + Blocker Tasks

The fit engine also generates **blocker tasks** — concrete next steps the person needs to take to unlock future options. For example:

- If the person has no ID → Task: "Apply for Wichita City ID at City Hall" (with address, hours, fee info)
- If benefits gap → Task: "Complete KanCare enrollment" (with the 211 benefits line)

These appear in the person's case and in the staff view.

### 4. Closed-Loop Handoffs

Staff on the BeaconICT dashboard receive new cases in a **triage queue**. Each case shows:
- The person's situation and barriers
- The top recommended provider
- The current handoff status

When a staff member sends a handoff, it creates a trackable record:

```
pending → accepted → completed
              ↓
           declined (requires reason)
              ↓
           rerouted
```

A declined handoff never disappears. It is logged, the reason is captured, and the case is re-routed to the next best option. This is the accountability layer Wichita's current system lacks entirely.

### 5. Incident Mode (Curveball Response)

BeaconICT monitors the live `system-status` API. When the system shifts from `normal` to `strained` or `critical`:

- The fit engine re-ranks recommendations (slower intake queues deprioritized, overflow routes surfaced)
- New cases are flagged with `currentMode = "incident"`
- The `/command` ops view shows which sites are offline or overloaded
- Staff see a visible incident banner across the dashboard

This is live during the hackathon. At 1:00 PM today, the challenge API will update to reflect a severe weather event, 211 overload, Open Door offline, and CrossRoads near capacity. BeaconICT's incident mode response is designed to be demonstrable in real time.

---

## Who Uses It

| User | What they do in BeaconICT |
|---|---|
| **Person in crisis** | Submits intake on their phone, receives immediate recommendation, recovers case via code + PIN |
| **Foster youth (16–24)** | Uses the youth-specific intake lane; gets TRAILS/DCF ILP/BRIDGES recommendations with transition readiness tasks |
| **Case manager / outreach worker** | Works the triage queue, accepts/declines handoffs, marks blocker tasks complete, sees case history |
| **Ops / program director** | Uses `/command` to see live system pressure, bed inventory, active alerts, and incident-mode cases |

---

## What Makes It Different From a Resource Directory

| Feature | Resource Directory | BeaconICT |
|---|---|---|
| Eligibility matching | You figure it out | Scored against your actual profile |
| Handoff tracking | Phone call, lost | Closed-loop record with status |
| Barrier management | Not addressed | Auto-generated tasks |
| Incident response | Static | Live re-routing |
| Case continuity | Starts over each call | Code + PIN recovery across devices |
| Staff accountability | None | Every handoff logged |

---

## Tech Architecture (High Level)

- **Frontend:** Next.js 16 (React 19), TypeScript, Tailwind CSS, Shadcn UI
- **Backend:** Next.js server actions and API routes
- **Database:** PostgreSQL (Neon) via Drizzle ORM
- **Auth:** Better Auth (email, passkeys, 2FA) + shadow users for public intake
- **AI:** Vercel AI SDK + OpenAI — used for narrative structuring, case summaries, and handoff note drafting
- **Internationalization:** Full English + Spanish support (UI, intake, recommendations)
- **File storage:** UploadThing (for document uploads)

---

## Key Data Points the Oracle Team Should Reference

These come directly from the challenge API and are live in the system today:

- **736** people homeless (2025 PIT count)
- **87** total emergency beds; only **17** currently reachable/usable for unsheltered population
- **45 days** average time to housing (vs. 176-day national average — Wichita is already better than most)
- Foster homelessness risk: **17%** at age 17 → **29%** at 19 → **42%** at 21
- **2,252** first-time homeless annually
- **38%** housed within the year
- **80%** permanent housing retention at 2 years
- System status at time of writing: **`strained`**

BeaconICT's core claim: **if handoff failure is the bottleneck, closing the loop on handoffs is the highest-leverage intervention.** The Oracle team's cost model should quantify the cost of a failed handoff (staff time, re-intake, lost momentum, longer homelessness duration) versus the cost of the BeaconICT coordination layer.

---

## What BeaconICT Does NOT Do

- It does not replace existing organizations (Second Light, Open Door, CrossRoads, etc.)
- It does not make eligibility decisions — it informs and routes
- It does not contact providers directly — staff initiate handoffs
- It is not a housing database — it consumes existing provider data
- It does not have a landlord-facing portal (out of scope for this pilot)

BeaconICT is the **coordination layer on top of the existing network** — not a replacement for it.

---

## Pilot Scope

The 90-day Wichita pilot targets:
- Public intake activation across H.O.T. outreach routes and 211 call-center referrals
- Staff onboarding for Second Light coordinated entry and CrossRoads case managers
- Integration with the existing shelter-inventory and system-status data feeds
- Youth transition lane focus: 16–24 population, foster-care exits, BRIDGES and DCF IL pathways

Budget impact: BeaconICT's $400K operating allocation (from the $500K pilot budget, after the $100K marketing reserve) should be assessed by the Oracle team against the cost of:
- Current failed handoff rate
- Staff time on manual coordination
- Average days-to-housing improvement (target: reduce from 45 to under 30)