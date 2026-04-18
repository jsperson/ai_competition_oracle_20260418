# Computer & Digital Access for People Experiencing Homelessness in U.S. Cities

**Purpose:** Preliminary research for a Wichita-focused civic tech pitch (deadline 2026-04-18). Focus is on what actually gets used by unhoused people day-to-day, not press-release aspirations.

**TL;DR:** The dominant real-world access points are (1) the public library PC, (2) a personal prepaid smartphone (often churning across numbers), and (3) a case manager's laptop inside a shelter or day center. Self-service "homeless portals" are rare; the working pattern is nearly always *human-mediated* technology. Real-time shelter-bed apps (San Diego's Shelter Ready, Portland's Shelter Availability Tool, Pinellas WellSky) are a 2024–2025 breakthrough but are designed for outreach workers, not unhoused end users. SMS outperforms apps for direct-to-client contact. The ACP sunset in June 2024 left a gap that Lifeline only partially fills.

---

## 1. Physical Access Models

### Public libraries (the default, by a wide margin)
Libraries are where most unsheltered people actually touch a computer. Patterns across systems:

- **Card + guest-pass model.** Most systems, including **Wichita Public Library**, require a library card (card number + password) to log on to PCs; guest passes exist but policies vary. Wichita's published policy mentions card-based login and doesn't publicly document a no-address workaround ([Wichita Public Library — Computers & Internet](https://www.wichitalibrary.org/Services/Pages/computers-internet.aspx)). A call to (316) 261-8500 would confirm current practice.
- **No-address library cards.** **Berkeley Public Library's** Easy Access Card (2018) accepts any photo ID and waives proof of address; cardholders are capped at 3 items but get full computer access — a widely cited model ([Berkeleyside, 2018](https://www.berkeleyside.org/2018/12/03/no-permanent-address-no-problem-berkeley-library-makes-it-easier-for-those-without-homes-to-get-library-cards)). ALA's "Libraries Respond" page catalogs similar policies nationwide ([ALA](https://www.ala.org/advocacy/diversity/librariesrespond/services-poor-homeless)).
- **Library social workers.** **San Francisco Public Library** hired Leah Esguerra in 2009 as the nation's first full-time library social worker. Reported cumulative outcomes: ~150 patrons placed in permanent housing and ~800 connected to other services, with the model replicated in Denver, Boston, Cambridge (MA — 2021, the first in Massachusetts), and ~36+ systems nationwide ([KQED](https://www.kqed.org/news/10341088/nations-first-library-social-worker-helps-give-hope-to-the-homeless); [Shareable](https://www.shareable.net/nations-first-library-social-worker-connects-homeless-with-meals-healthcare-and-housing/); [GBH, 2024](https://www.wgbh.org/news/local/2024-05-22/massachusetts-libraries-are-boosting-their-mission-with-new-hires-social-workers)).
- **Boston Public Library.** BPL has an Outreach Manager (Mike Bunch, social worker seconded from Pine Street Inn) and runs weekly drop-in office hours with Pine Street Inn, Victory Programs Mobile Prevention Team, and Legal Services Center. During COVID they reallocated library iPads to shelter guests and lent Wi-Fi hotspots to treatment programs via a partnership with the Boston Public Health Commission and Department of Innovation & Technology ([BPL news](https://www.bpl.org/news/mayor-walsh-boston-public-library-announce-new-outreach-manager-additional-resources-for-patrons-in-need/); [Library Journal](https://www.libraryjournal.com/story/boston-public-library-finds-ways-to-safely-serve-homeless-recovering-patrons-thru-pandemic)).
- **Known pain points** (from ALA and practitioner reports): time-limit cutoffs mid-application, printing costs, phone-charging restrictions, lack of private space for sensitive calls (benefits, legal, mental health), and staff-attitude variance ([Public Libraries Online](https://publiclibrariesonline.org/2013/04/library-service-to-the-homeless/)).

### Shelter- and day-center-based access
- **Coordinated Entry (CES) access points.** LA County's CES is accessed via "Access Centers" — drop-in/call-in locations where staff conduct the CES Survey; it is explicitly *not* a self-service kiosk model ([LAHSA CES](https://www.lahsa.org/ces/home/accessingces/)).
- **San Francisco ONE System.** Built by Bitfocus, ingests data from ~15 agencies. Clients interact via staff at partner agencies, not a public portal ([SF.gov ONE System](https://www.sf.gov/information--one-system); [ONE System home](https://onesf.bitfocus.com/)).
- **Wichita – Second Light (formerly MAC).** The City bought the former Park Elementary in 2024, committed $11M (ARPA + operating). Rebranded "Second Light" May 2025, fully operational early 2026 as a one-stop wrap-around resource hub with shelter beds ([Wichita.gov MAC/Second Light](https://www.wichita.gov/1609/Second-Light-Formerly-MAC); [Second Light](https://secondlightwichita.org/)). This is the most relevant local physical-access beachhead for any Wichita civic-tech pitch.

### Standalone public kiosks
Rare. QR-code resource *cards* (below) are the common substitute. No credible case of a widely-used outdoor terminal in a U.S. city was found in this pass — flagging low confidence here, but the absence itself is telling.

### Mobile / outreach units
Outreach workers now increasingly carry tablets running HMIS software (Clarity/Bitfocus, WellSky). **San Diego's Shelter Ready app** (June 2025 countywide) lets workers find and reserve beds in minutes; North County Lighthouse alone had placed 300+ people via the app by mid-2025 ([KPBS](https://www.kpbs.org/news/quality-of-life/2025/06/09/shelter-bed-app-launched-across-san-diego-county); [Times of San Diego](https://timesofsandiego.com/politics/2025/06/09/shelter-ready-app-expands-countywide-to-help-unhoused-find-beds/)). **Portland's Joint Office** launched a real-time Shelter Availability Tool in August 2024 ([Multnomah County](https://multco.us/news/news-release-joint-office-homeless-services-launches-pilot-phase-real-time-shelter)). **Pinellas County, FL** runs WellSky-powered mobile access with live HMIS sync ([Bay News 9](https://baynews9.com/fl/tampa/news/2025/10/16/homeless-shelter-app-pinellas-county)). These are worker-facing, not client-facing — a crucial distinction.

---

## 2. Device Access Models

### Lifeline and the ACP aftermath
- **ACP ended June 1, 2024** after Congress declined to reauthorize it; it had provided up to $30/month broadband ($75 on Tribal lands) plus a one-time $100 device subsidy ([FCC](https://www.fcc.gov/acp); [The Markup](https://themarkup.org/still-loading/2024/05/04/the-affordable-connectivity-program-was-a-connectivity-lifeline-for-millions-congress-is-letting-it-die)).
- **Lifeline persists** at $9.25/month ($34.25 on Tribal lands). Survivors of financial hardship can get up to 6 months of emergency support. Shelters and outreach workers often help with Lifeline enrollment paperwork.
- In practice: most unhoused people now assemble ad-hoc coverage by cycling through prepaid SIMs, MetroPCS/Cricket plans, and Lifeline-subsidized phones. **Phone-number churn is the single biggest operational headache for case managers** — one peer-reviewed study of 421 homeless adults found 56% had used 2+ phones in the past 3 months and 55% had 2+ different numbers ([No Digital Divide? — Journal of Social Distress and Homelessness, 2017 / PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6516785/)).

### Nonprofit device distributors
- **PCs for People** (low-cost refurbished computers and low-cost internet to low-income households nationwide — still operating 2025).
- **human-I-T** (refurbished laptops, smartphones, low-cost broadband).
- **Simon Community Scotland** ran the most-cited distribution evaluation: 1,000 smartphones/tablets distributed; 95% reported feeling less lonely, 94% said they knew how to get help with money/debt/benefits, 90% kept the device rather than selling it ([The Big Issue](https://www.bigissue.com/news/housing/homeless-people-smartphones-tablets-simon-community-scotland/)). Useful as the cleanest outcome data we have.

### Base rates (important for sizing a Wichita pitch)
- **~94–97%** of surveyed homeless adults had used a cell phone in the past 3 months.
- **~58–59%** owned smartphones (versus 90% general population same-age cohort in that study).
- **~76%** sent text messages; **~35%** downloaded apps ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6516785/); corroborated by [RAND 2020](https://www.rand.org/pubs/commentary/2020/09/access-to-mobile-technology-could-help-to-alleviate.html)).

Flag: these numbers are from 2017–2020 and pre-ACP-sunset; smartphone rates may have dipped post-June-2024.

---

## 3. Software / Service Layer

### Coordinated Entry + HMIS
The plumbing nearly every U.S. city runs on: **Bitfocus Clarity** (SF, Seattle/King County, Austin) and **WellSky** (Pinellas, many others). Both are staff-facing HMIS/CES platforms. **VI-SPDAT was officially phased out by its creators in December 2020** — if your pitch mentions VI-SPDAT as the assessment, you'll sound out of date. Communities have moved to locally adapted tools ([National Alliance to End Homelessness brief](https://endhomelessness.org/wp-content/uploads/2022/08/NextGenTools_VISPDATBrief_08-30-22.pdf)).

### 211
- Available in 99% of the U.S. Fielded **~19 million requests in 2025**. Offered in 180+ languages.
- **Text to 898211** with a ZIP is live in many regions, though typically M–F business hours.
- Platform backend in many states is **Visionlink CommunityOS** ([211.org](https://www.211.org/); [United Way Worldwide](https://www.unitedway.org/our-impact/community-resiliency/211-connecting-people-to-local-resources)).
- **Wichita/Sedgwick County** is served by United Way of the Plains 211 — confirmed as the regional I&R backbone.

### findhelp (formerly Aunt Bertha)
- Nation's largest social-care network. **10M+ user searches crossed in 2022**; continues to grow. ZIP-coded directory of programs, referral tracking, closed-loop follow-up. Used by health systems and CoCs — Austin's ECHO CoC integrated findhelp for intake in 2020 ([findhelp/ECHO partnership](https://company.findhelp.com/blog/2020/06/25/echo/); [findhelp 10M milestone](https://company.findhelp.com/blog/2022/04/01/findhelp-surpasses-10-million-users/)).

### SMS-first tools
- **mRelief** — text-based SNAP screener + application assistance. Maryland SUN Bucks → SNAP cross-enrollment SMS campaign: 170,707 delivered texts, **55% completion rate, 40%+ of completers "likely eligible," ~2,700 new SNAP households enrolled, ~$5.5M in federal benefits unlocked** ([Route Fifty, 2026](https://www.route-fifty.com/digital-government/2026/04/report-text-campaigns-can-help-states-increase-public-benefit-participation/412914/); [MD DHS Impact Report](https://dhs.maryland.gov/documents/Public%20Assistance/SUN%20Bucks/Impact-Report-MD-SUN-Bucks.pdf)). This is the most defensible "SMS beats apps" data point available.
- **Benefits Data Trust** — outbound calling + text, targeted benefits enrollment.
- **Streetlives NYC / YourPeer** — co-designed with unhoused young adults; 2,500+ services, 1,300+ providers indexed ([Streetlives](https://www.streetlives.nyc/); [Fast Forward](https://www.ffwd.org/tech-nonprofits/s/streetlives/)).

### Consumer-facing shelter finders
- **Shelter App** (volunteer-run national nonprofit) — web + mobile, covers SF, LA, Seattle/King, Portland/Multnomah, San Diego, etc. ([shelterapp.org](https://www.shelterapp.org/)).
- **Homeless Shelter Directory** — basic national directory, high organic search traffic but no real-time availability.
- **Google Maps** — in practice, one of the most-used shelter-finding tools simply because the interface is familiar and offline tiles work.

### AI / novel
- **L.A. County Homelessness Prevention Unit** uses AI risk scoring to identify people at risk of losing housing and offers proactive support. Unsheltered homelessness in LA County was down 9.5% in 2025 though AI's specific share of causation is contested ([NACo](https://www.naco.org/news/la-county-fends-homelessness-assist-ai); [PBS NewsHour Classroom](https://www.pbs.org/newshour/classroom/daily-news-lessons/2025/10/using-ai-to-prevent-homelessness)).
- **Change Please "Housing Helper"** (UK) — AI chatbot grounded in Shelter, Citizens Advice, and gov guidance; can draft letters to landlords/councils in 100+ languages; results expected spring 2027 ([Homelessness Impact](https://www.homelessnessimpact.org/projects/ai-chatbot-to-offer-housing-advice)).
- **Chalmers** — AI chatbot indexed in MIT Solve; claims significant staff time savings by replacing legacy directory lookup ([MIT Solve](https://solve.mit.edu/challenges/community-driven-innovation/solutions/7921)).
- The UK Centre for Homelessness Impact has cautioned that **evidence of AI impact is still thin** and urges milestone-based procurement ([Homelessness Impact](https://www.homelessnessimpact.org/news/before-we-bet-big-on-ai-we-need-evidence-it-drives-impact)).

---

## 4. Named City Examples (Quick Reference)

| City | Program | Year | What it is | Evidence |
|---|---|---|---|---|
| San Francisco | SFPL Social Worker + HOT team | 2009 | Library-based full clinical assessments, warm handoff to homeless outreach | ~150 housed, ~800 other services ([KQED](https://www.kqed.org/news/10341088/nations-first-library-social-worker-helps-give-hope-to-the-homeless)) |
| San Francisco | ONE System (Bitfocus) | 2017+ | Unified HMIS/CES across 15 agencies | [SF.gov](https://www.sf.gov/information--one-system) |
| Los Angeles County | LAHSA CES + HPU AI | 2013+/2023+ | Access Center network + AI-based prevention outreach | Unsheltered down 9.5% in 2025 ([NACo](https://www.naco.org/news/la-county-fends-homelessness-assist-ai)) |
| Seattle / King County | KCRHA + King County HMIS Data Hub | 2022+ | Regional authority, Bitfocus HMIS, data-lake-backed analytics | [KCRHA](https://kcrha.org/); [HUD Exchange](https://www.hudexchange.info/programs/hmis/adu-groups-case-studies/developing-the-king-county-homelessness-data-hub/) |
| Boston | BPL outreach + hotspot/iPad loan | 2020+ | Library-led tech distribution in partnership with BPHC & DoIT | [BPL news](https://www.bpl.org/news/mayor-walsh-boston-public-library-announce-new-outreach-manager-additional-resources-for-patrons-in-need/) |
| Cambridge, MA | First MA library social worker | 2021 | Replicates SF model | [GBH](https://www.wgbh.org/news/local/2024-05-22/massachusetts-libraries-are-boosting-their-mission-with-new-hires-social-workers) |
| Portland, OR | Shelter Availability Tool | Aug 2024 | Real-time bed count, pilot → scale | [Multnomah County](https://multco.us/news/news-release-joint-office-homeless-services-launches-pilot-phase-real-time-shelter) |
| San Diego County | Shelter Ready app | June 2025 | Outreach-worker bed reservation, ~seconds vs hours | 300+ placed via North County Lighthouse ([KPBS](https://www.kpbs.org/news/quality-of-life/2025/06/09/shelter-bed-app-launched-across-san-diego-county/)) |
| Pinellas County, FL | HLA WellSky app | 2025 | Outreach access to live HMIS bed inventory | [Bay News 9](https://baynews9.com/fl/tampa/news/2025/10/16/homeless-shelter-app-pinellas-county) |
| Denver | OneHome CES | 2017+ | 7-county regional coordinated entry | [MDHI](https://www.mdhi.org/coordinated-entry) |
| Chicago | All Chicago CES | 2016+ | Standardized housing assessment across CoC | [All Chicago](https://allchicago.org/coordinated-entry-system/) |
| Austin | ECHO HMIS (Clarity) + findhelp intake | 2020 | Integrated CoC intake with findhelp closed-loop referrals | [findhelp/ECHO](https://company.findhelp.com/blog/2020/06/25/echo/) |
| Nashville | Office of Homeless Services CE + HMIS | 2016+ | 30+ agencies on shared intake | [Nashville.gov](https://www.nashville.gov/departments/office-homeless-services/get-connected/coordinated-entry) |
| NYC | Streetlives / YourPeer | 2014+ | Co-designed directory and youth-focused portal | [Streetlives](https://www.streetlives.nyc/) |
| Austin (civic tech) | Humanize Austin QR cards | 2019+ | QR codes on individual story cards linking to resources | [KVUE](https://www.kvue.com/article/news/local/homeless/humanize-austin-nonprofit-qr-code-cards-homeless/269-a4146b6d-0375-4a97-af95-89142d330401) |
| Wichita | Second Light (formerly MAC) | Opens 2026 | Wrap-around one-stop hub at former Park Elementary, $11M city funds | [Wichita.gov](https://www.wichita.gov/1609/Second-Light-Formerly-MAC) |
| Wichita | United Way of the Plains 211 | ongoing | Regional I&R backbone |  |
| Wichita | HumanKind Ministries | — | 60-bed "The Inn", street outreach, affordable housing | [humankindwichita.org](https://www.humankindwichita.org/) |

---

## 5. What Works vs. What Fails

**Works:**
- **Human-mediated tech.** Every program with durable outcomes pairs a machine with a person (SF library social worker, Pine Street/BPL outreach, Change Please's chatbot + human review). Pure self-service portals have weak usage.
- **SMS on prepaid phones.** mRelief Maryland's 55% screener-completion rate on cold-outreach SMS is the strongest quantitative evidence we have. Text survives phone-number churn better than logged-in apps.
- **No-address library cards.** Berkeley's Easy Access model removes the single most common exclusion trigger with minimal library risk.
- **Worker-facing real-time bed systems.** San Diego Shelter Ready cut bed-finding from hours to minutes; Portland, Pinellas show the same pattern.
- **Warm-handoff physical hubs.** Second Light and LA CES Access Centers succeed because they co-locate the tech with people who can operate it.

**Fails / underdelivers:**
- **Unsupported public kiosks.** Little evidence of durable use; they require signage, staff, and charging infrastructure that rarely get funded.
- **App-first strategies aimed at clients.** 35% app-download rates among surveyed unhoused adults plus phone/number churn means any app with a login will shed users fast.
- **Strict library ID + time-limit policies** that cut people off mid-benefits-application.
- **VI-SPDAT**. Deprecated since Dec 2020; don't anchor a pitch to it.
- **ACP-dependent** outreach plans — ACP is gone since June 2024.

**Research signals:**
- Simon Community Scotland evaluation (1,000 devices) — best outcome data on distribution.
- USC Price School mobile-phone survey work — real-time data collection is feasible with unhoused adults via SMS ([USC Price](https://priceschool.usc.edu/news/answering-the-call-homelessness-researchers-get-real-time-data-from-mobile-phone-surveys/)).
- Homelessness Impact (UK) — caution on AI evidence base.

---

## 6. Emerging / Novel Approaches Worth Naming in a Pitch

- **QR-code "resource cards"** (Humanize Austin, San Diego Rescue Mission's Resource Card) — low-cost, printable, distributable at libraries/shelters/police/EMS. Works offline at moment of handoff; the QR just needs a landing page ([San Diego Rescue Mission](https://www.sdrescue.org/resource-card/)).
- **AI chatbots scoped to verified sources** (Housing Helper, Chalmers) — credible if time-bounded to *information navigation*, not eligibility determination.
- **Real-time bed availability, worker-first** (Shelter Ready, Multnomah, Pinellas) — proven pattern; consumer-facing version is the obvious next step.
- **Print-on-demand resource sheets** at library printers (a Wichita library printer could produce a dated sheet from 211/findhelp feeds). Low-tech but fits how the space actually gets used.
- **Voice-first / phone-tree upgrades** to 211 — Wichita's existing infrastructure. Most unhoused people *will* make a voice call; fewer will install an app.

---

## Top 5 Insights for a Wichita Pitch

1. **Anchor in Second Light + United Way 211, not a net-new portal.** Second Light opens in early 2026 as Wichita's physical one-stop. The civic-tech win is a thin, staff-facing real-time bed/intake layer (think a Wichita-scaled Shelter Ready) that plugs into the existing United Way of the Plains 211/CommunityOS backbone and whatever HMIS the local CoC uses. Don't build a consumer app in a vacuum.

2. **Go SMS-first for direct-to-client.** mRelief's 55% completion / 40% eligibility-hit rate is the defensible number. Text to a short code, bilingual English/Spanish, handoff to a human at United Way 211 or Second Light. Works on prepaid phones, survives phone-number churn, doesn't assume app-store access. Avoid anything with a login.

3. **Pair the tech with a library social worker or navigator.** Every outcome-proven model (SF, Cambridge, Boston, Denver) has a human in the loop. Wichita Public Library is the single biggest existing touchpoint for unhoused people in the city; a 0.5–1.0 FTE outreach/navigator embedded there, plus a Berkeley-style no-address library card, is a cheaper win than any new hardware.

4. **Winters are the binding constraint — design for code-blue.** Wichita's sub-freezing winters make real-time shelter capacity life-safety, not nice-to-have. A live bed count (staff-facing first, QR + voice line second) tied to Second Light, HumanKind's Inn, and overflow congregation points is the most defensible single-feature MVP.

5. **Use QR + print-on-demand as the "cold-start" interface.** A dated resource sheet printable at the library and carried by outreach teams, police, EMS, and hospital social workers, with a QR that opens a mobile page (and a voice-accessible short-code fallback) meets people where smartphone ownership is ~58% and library visits are a weekly routine. It costs near-zero and it's the thing that actually gets used.

---

## Confidence Flags

- **High confidence:** ACP end date, Lifeline mechanics, SF library social-worker outcomes, mRelief Maryland numbers, San Diego Shelter Ready scope, VI-SPDAT deprecation, Second Light timeline.
- **Medium confidence:** Specific Wichita library guest-pass policy (web sources ambiguous — a phone call to the library would confirm in 10 minutes); exact composition of Wichita's local HMIS (likely Clarity or WellSky but not verified here).
- **Lower confidence / needs more digging:** LA County AI attribution on the 9.5% decline; current smartphone-ownership rates post-ACP-sunset (the 58% figure predates June 2024); existence of any Wichita-specific digital-access pilot beyond what Second Light will house.
