# KITT: summary report for the stakeholders (first draft)

**Status.** First draft, 2026-12-22, prepared by Ron, the coordinating Claude session, for the owner (matthew-wahl-FLOW) and the stakeholders, as asked by D-525 and amended by D-527, D-564 and D-569. Every open question card is shown as an open question with its options, Ron's advice and any part already answered (D-526, D-533). The owner answers the open cards; those answers go into the final draft (D-550). joe-braun-FLOW's site material for the full-size layout (D-525) has not been received: the full-size parts of this draft rest on the preliminary floor plan (D-519) and the layout study of 2026-12-22. Nothing in KITT is powered; the power ban of D-215, as amended by D-451, stands. Assembled at about 21:35 UTC 2026-12-22 (14:35 Vancouver, UTC-7) from five sections, each checked separately; pull request states re-read on GitHub at 21:29 UTC (14:29 Vancouver, UTC-7).

## How to read this report

The report explains KITT from the purpose down to the open decisions. Section A says what KITT is, follows one beer from the order to the pickup, gives the basis of design, lists every component with its status and describes the full-size layout. Section B describes the software for engineers who read code but have not worked on industry software. Section C covers power, the 2026-12-15 electrical incident with its mitigations, and every fail-safe. Section D covers the communication links and the owner's physical possibility rule (D-527): can the proposed hardware actually be connected as designed. Section E is the register of every open question, with the options, Ron's advice and what each decision holds up; it is the working list for the review. A reader with little time can read the executive summary, A.1 and A.2, C.4 and E.2. Each open item is explained once, in the section that owns the subject; the register in E.1 gives the question, its severity and Ron's advice, and points to that section for the full option table where one exists. Terms are defined once, in the glossary at the end. Figures A1 to E1 were drawn for this report and are in the folder `fig/` beside it; figures cited as `review/...` are on the repository's `coordination` branch and figures cited as `main ...` are on `main`. Every figure is listed at the end.

| Section | What it covers | Read it for |
|---|---|---|
| A | Purpose, the beer chain, the basis of design, the component register, the full-size layout and build order | The whole system in one place; every component not yet defined (A.4.5) |
| B | KITT LINK, Cirkitt and the KITT codebase; how the code is tested and changed; text marked for reuse in the O&M manual (D-564) | Where the safety logic lives in the code, and where it must not |
| C | Power and protection, the 2026-12-15 incident, open power items with options, the fail-safes and safety considerations | Safety: what protects people, what protects equipment, what is not yet built |
| D | Communications as designed, open communication items with options, and the physical connections audit (D-527) | Whether each link and power path can be built as drawn |
| E | The open questions register, the one-line decision summary and the deferred items | What the stakeholders are asked to settle |

**Identifiers and citations.** A fact in this report is followed by its source. The identifiers are:

| Form | Meaning |
|---|---|
| D-nnn | An owner decision, recorded in decisions.md on the coordination branch |
| Q-nnn | A question card on the owner's dashboard |
| PQ-, PAQ-, JQ-, KQ- | A question inside a card: PQ-1nn communications (Phase 5 step 2), PQ-3nn beer chain (step 3), PQ-4nn full-size layout (step 4), PQ-5nn KITT LINK (step 5); PAQ- physical connections audit; JQ- turnout nodes (item J); KQ- lamp driver (item K) |
| P5- | A Phase 5 finding in system-review.md (steps 1 to 5) |
| PA-, P-, L-, U- | Physical connections audit (D-527): PA- a finding, P- an audited part (P-1 to P-64), L- an audited link or power path (L-1 to L-123), U- an unverified item with the check it needs |
| J-, BC-, HW- | Item J (turnout node) finding; step 3 physical check of the beer chain; step 5 physical check |
| I-, H-, F- | Interlock; pinch hazard; fall hazard (C.4) |
| SA- | An item in the component register (A.4.3) |
| M1 to M14 | The incident mitigations (C.1.5) |
| L1 to L22 | The full-size layout rules (A.3.3). Without a hyphen, unlike the audit rows L-1 to L-123 |
| SR:n | system-review.md, line n, on the coordination branch |
| FS | review/full-size-layout-study-2026-12-22.md (the layout study) |
| DBOD, BODC | review/delivery-basis-of-design-2026-12-22.md and its check, review/delivery-bod-check-2026-12-22.md (A.3.1) |
| BDR | docs/beer-delivery-runs.md on `main`, joe-braun-FLOW's beer delivery runs design |
| file:line | A file and line, on `main` unless another place is named |
| #nnn | A pull request or issue in the repository |

**Status words.** UNVERIFIED: not read from a maker's document, the part itself or the cited source, or a measurement is needed. In the component register: DECIDED, PROPOSED, NOT DEFINED (A.4.2). In the physical audit (D.3): possible; possible with a stated change; not possible as designed; UNVERIFIED. Severity of an open item: SAFETY, MAJOR, MINOR (E).

**Times, money and names.** Times are UTC with Vancouver time for reference, for example 00:52 UTC (17:52 Vancouver, UTC-7). Money is in CAD. People are named by GitHub login only. Ron is the coordinating Claude session and Bassam a worker Claude session; neither decides.

**Basis.** Each section states the commits and sources it was written from in its first paragraphs. In short: decisions to D-571; the coordination branch at acac136 to d695e1c (no decisions.md line changed between them); `main` at 01e24ed (PR #92 merged, D-570), with code read at 8f52c19 where a section says so; the dashboard export of 2026-12-22 (189 cards, latest card change 20:35 UTC, 13:35 Vancouver, UTC-7) and the owner's answer rows. An answer given after the export is not reflected here.

## Executive summary

**What KITT is.** KITT is a DCC model railway that delivers a can of Kokanee from a cooled compartment to a person in an open office, run from a Raspberry Pi 5 (A.1.1). It exists as a 4 ft by 8 ft test oval with four turnouts. It is planned as a full-size layout around the kitchen, lounge, pool table room and wellness room of the new office, with the rail at about 2.30 m (D-523): about 255 ft of main and 14 turnouts at full build-out on the working route, and 6 or 8 turnouts in phase 1 (Q-175, Q-190 open; A.5). Four rules shape the design: the command station CSB1 alone controls track power and train motion (D-001); the Pi starts the next step only after a sensor or a person confirms the step before, never on timing alone (D-222); every stop that protects a person works without the Pi (D-509); and a design counts only if every connection it needs is physically possible with the hardware as designed (D-527).

**Where it stands.** On 2026-12-15 a mains-powered vacuum wand touched the rail; the CSB1 was burned and the Pi and the command station were lost (C.1). Nothing has been powered since. Power returns when the USB isolators are bought and fitted with each supply's 0 V floating, the H6 checks are recorded and the owner or the person at the hardware says yes (D-215, D-451). Nothing in the beer chain can run today: no Pi program exists for any station link, no run service exists and no leg route is written (A.1.5). Of 102 components, 39 are DECIDED, 25 PROPOSED and 38 NOT DEFINED (A.4). The physical audit found 22 of 123 links and power paths possible as designed, 71 possible with a stated change, 16 not possible and 14 UNVERIFIED (D.3.3).

**The main safety points.**

1. A mains tool on the rail puts 120 V where a person can touch it. Only a GFCI on that tool's outlet limits the shock; the USB isolators protect the boards, not people. On the test oval, which needs no GFCI before its first power-on, the feeders are unplugged before any cleaning or mains tool (D-436); that protects the equipment, not a person (C.1.6). The full layout needs GFCI; its grouping is open (Q-129).
2. None of the stops that must work without the Pi is built: e-stops, the latching track power stop, the district latch, the Pi-alive expiry, the node keep-alive, the track cut-outs and the passive safe states (C.4.3). As drawn, the track power stop does not stay off when released (PA-1; Q-181).
3. Parts unsafe as drawn: Rev H connector J5 is the same part as motor connector J3 (PA-6; Q-180); the elevator firmware can move the cart after a reset without a Pi command (PA-5); the wall lift can trap a hand (PQ-304); a can may fall at a transfer point (PQ-303); break beams read clear on a broken wire (PA-9); the train holds have no physical path to the CSB1 (P5-301; PQ-305) (A.2.6, C.2.7).
4. On the full layout every live run needs two people and e-stop access (main CLAUDE.md:56-57; D-518), track over occupied floor needs a catch (L22), every turnout and station must be reachable from a stepladder (L11), and a hazardous materials survey is advised before any drilling (Q-173).

**Decisions needed.** Section E lists 43 open items on 26 cards: 26 include a SAFETY part (25 SAFETY, 1 MAJOR and SAFETY), 14 are MAJOR and 3 MINOR (E.2). Thirteen cards are open on the dashboard (Q-190 among them, held open with the owner's lean to 8 turnouts, D-568), 11 were answered "Wait for stakeholder report" and 2 "Not yet" (Q-129, Q-131). Items that gate other work (E.2, Blocks): Q-181 gates the first power-on; Q-180 the Rev H order; Q-170 (enclosure position) the full-size machine links and node supplies; Q-173 any ceiling anchor. Figure E1 shows the dependencies. The owner's answers go into the final draft (D-550).

## Contents

- [How to read this report](#how-to-read-this-report)
- [Executive summary](#executive-summary)
- [A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan](#a-kitt-at-a-glance-purpose-the-beer-chain-basis-of-design-system-overview-and-the-full-size-plan)
  - [A.1 What KITT is and why](#a1-what-kitt-is-and-why)
  - [A.2 The beer chain end to end](#a2-the-beer-chain-end-to-end)
  - [A.3 The basis of design](#a3-the-basis-of-design)
  - [A.4 System overview](#a4-system-overview)
  - [A.5 The full-size layout and the build order](#a5-the-full-size-layout-and-the-build-order)
- [B. The software: KITT LINK, Cirkitt and the KITT codebase (D-564)](#b-the-software-kitt-link-cirkitt-and-the-kitt-codebase-d-564)
  - [B.1 The software in brief](#b1-the-software-in-brief)
  - [B.2 Map of the repository](#b2-map-of-the-repository)
  - [B.3 The runtime picture](#b3-the-runtime-picture)
  - [B.4 KITT LINK](#b4-kitt-link)
  - [B.5 Cirkitt](#b5-cirkitt)
  - [B.6 How the code is tested and changed](#b6-how-the-code-is-tested-and-changed)
  - [B.7 Code excerpts: the safety ideas in the code](#b7-code-excerpts-the-safety-ideas-in-the-code)
  - [B.8 What is not built yet that operation depends on](#b8-what-is-not-built-yet-that-operation-depends-on)
  - [B.9 Open questions in this section](#b9-open-questions-in-this-section)
  - [B.10 Not verified in this section](#b10-not-verified-in-this-section)
- [C. Power, protection, the 2026-12-15 incident, and the fail-safes](#c-power-protection-the-2026-12-15-incident-and-the-fail-safes)
  - [C.1 The 2026-12-15 electrical incident](#c1-the-2026-12-15-electrical-incident)
  - [C.2 Power and protection as designed](#c2-power-and-protection-as-designed)
  - [C.3 Open power items](#c3-open-power-items)
  - [C.4 The fail-safes and safety considerations](#c4-the-fail-safes-and-safety-considerations)
- [D. Communications and physical possibility (D-527)](#d-communications-and-physical-possibility-d-527)
  - [D.1 Communications as designed](#d1-communications-as-designed)
  - [D.2 Open communication items](#d2-open-communication-items)
  - [D.3 Physical possibility (D-527)](#d3-physical-possibility-d-527)
- [E. Open questions register (D-533) and decisions needed](#e-open-questions-register-d-533-and-decisions-needed)
  - [E.1 Register of open questions](#e1-register-of-open-questions)
  - [E.2 Decision summary](#e2-decision-summary)
  - [E.3 Items deferred to after Phase 5 or to other tasks](#e3-items-deferred-to-after-phase-5-or-to-other-tasks)
- [Glossary](#glossary)
- [List of figures](#list-of-figures)

## A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan

Paper only: nothing described here is bought for the full layout, built, wired, flashed or powered (D-215 as amended by D-451, decisions.md:85, :248).

Sources, read on 2026-12-22: the coordination branch at d695e1c (decisions.md, questions.md, system-review.md, review/, handoff/); main at 01e24ed, which includes PR #92 (Cirkitt: DCC packets on the scope), merged 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570, decisions.md:367); the dashboard export of the 189 question cards and the owner's answer rows; GitHub pull request states read at 21:14 UTC (14:14 Vancouver, UTC-7). The software statements were read at 8f52c19 and checked against 01e24ed: the #92 merge adds DCC packet decoding to Cirkitt's scope and changes no check verdict on the real files (system-review.md:3643). Times are UTC with Vancouver for reference. Money is in CAD. Anything not checked against its source is marked UNVERIFIED. SA- numbers are this section's component register (A.4.3).

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: DCC; CSB1; EX-RAIL; RailSync; District; Block; BD20; Turnout; Frog; Turnout node; CAN; Pi; USB isolator; Rev H, J5; BOS-1; KITT LINK; Cirkitt; E-stop; Cut-out; Siding; Leg; Test oval; Full layout.

### A.1 What KITT is and why

#### A.1.1 Purpose

KITT is a DCC model railway that delivers a can of Kokanee from a cooled compartment to a person in an open office, on a Raspberry Pi 5 with real hardware attached (main CLAUDE.md:8-9; main README.md:6). The owner's work list asks the full-size layout to demonstrate the technology and the safety features and to mimic real railway operation under Canadian operating practice (handoff/owner-work-list-2026-12-20.md:46). The layout must allow future growth in delivery trains, track, lifts and BOS order stations (D-501 (2), decisions.md:298), and this report's proposals are to favour that flexibility (D-569, decisions.md:366).

The design rests on one division of authority, stated once here and used throughout:

1. The command station CSB1 is the only authority for track power and train motion (D-001, decisions.md:23; D-228, decisions.md:96).
2. The Pi decides whether the next step may start, and only after a sensor or a person has confirmed the step before. A train is never kept apart from another train or a machine by timing alone (D-222, decisions.md:92).
3. Every stop that protects a person works without the Pi (D-509, decisions.md:306).
4. A design counts only if every power and data connection it needs is physically possible with the hardware as designed, across the whole system (D-527, decisions.md:324).

Figure A1 shows every component and every link type on one sheet; A.4 describes them, and A.4.1 explains how to read the figure.

![Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22)](fig/A1-system-overview.svg)

*Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22). File: fig/A1-system-overview.svg.*

#### A.1.2 Two layouts

| | Test oval | Full-size layout |
|---|---|---|
| Where | A 4 ft by 8 ft plywood table (main kitt/layouts/oval-4x8/README.md:1-5) | The new office suite, around the kitchen, lounge, pool table room and wellness room (review/full-size-layout-study-2026-12-22.md section 1) |
| Track | Oval with a bypass pair on each straight, 22 in radius (oval README.md:30) | Combined route revision 2, the study's working drawing; the route is not confirmed (Q-175, D-531 (3)): about 255 ft of main and about 35 ft of passing sidings at full build-out; phase 1 about 121 ft (study 6.3b, 6.3c; D-528, D-554) |
| Turnouts | 4 (T1 to T4, D-405) | 14 at maximum build-out; 6 or 8 in phase 1 (D-554; Q-190 open, D-568) |
| Blocks | 6 (oval README) | 10 in phase 1, about 20 at full build-out (system-review.md:3123) |
| Command stations | One command station and one booster CSB1: three districts plus a programming track (D-440, decisions.md:237) | Two CSB1 in phase 1, three at full build-out (proposal, P5-406) |
| Rail height | Table top | About 2.30 m above the floor (D-523, decisions.md:320) |
| Supervision of live tests | One person; main CLAUDE.md:56-57 requires no e-stop on the oval. Ron reads D-441 and D-509 as applying on the oval too (P5-502), to confirm with the owner (system-review.md:4062). Today the only stop independent of the Pi is a hand on the track power cut (docs/supervised-drive.md:230; system-review.md:3637) | Two people and e-stop access for every live run (main CLAUDE.md:56-57; docs/SAFETY.md:61-62) |
| State | Exists; no live drive or lap until the B5 and B6 shorts are fixed and the lap gates are met (D-302, D-323, D-481) | Paper only; the floor plan given is preliminary (D-519); site measurements by joe-braun-FLOW not yet received (system-review.md:3027) |

Figure references: the oval's plan is main kitt/layouts/oval-4x8/track-plan.svg; the full layout is review/full-size-layout-study/fig8-combined.svg (full build-out) and review/full-size-layout-study/fig9-phase1.svg (phase 1).

#### A.1.3 The 2026-12-15 electrical incident and the power ban

On 2026-12-15, while the track was vacuumed with a mains-powered vacuum, a metal part of the wand or brush head touched the rail; there was a spark at the feeder connection to the CSB1 and burn damage on the board (D-206, decisions.md:76; D-319). The Pi and the command station were lost (main CLAUDE.md:12). Since then the power ban stands (D-215, decisions.md:85). Power returns when the USB isolators (CSB1 to Pi, Pi to Mega) are procured (D-451, decisions.md:248). Ron's reading of "procured", bought and fitted in line with each supply's 0 V confirmed floating, was confirmed by the owner's Q-141 row at 00:46:42 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7) (D-451 evidence). The H6 checks of anything from the fault still apply before it is powered again, and each power-on needs a yes from the owner or the person at the hardware (D-451 (2), (3); D-215). GFCI protection is required for the full layout, not before the test oval's first power-on (D-451). The isolators protect the Pi and the boards, not people (Ron's note on D-451, citing P5-24). On the test oval, with no GFCI, the feeders are unplugged at the CSB1 before cleaning (D-327 (3)) and before any mains tool such as a soldering iron, rotary tool or heat gun touches the track (D-436, decisions.md:233); Ron's note on D-451 names this as the protection against a repeat of the D-206 fault. The incident, its causes and the proposed mitigations are treated in full in C.1.

#### A.1.4 Who is involved

People are named by GitHub login only (people.md:10-16).

| Login | Role in KITT |
|---|---|
| matthew-wahl-FLOW | Owner and core user. Makes every decision recorded as a D-id |
| riley316 | Core user. BOS-1 order station (PR #189), the Rev H station board and beer elevator (PR #160), the fridge (#172), Glacier Station unloader and wall lift (#173) |
| BD-FLOW | Core user. Post-incident sessions, O&M material, wiring proposals, the frog modification strategy (people.md:13; owner work list, Cirkitt item 2) |
| flowylinds | Core user. Cirkitt contributor (people.md:15) |
| joe-braun-FLOW | Member. KITT LINK task W-kitt-link-bms (people.md:16); the beer delivery runs design, PR #196 (task G-delivery-runs), merged 16:58 UTC 2026-12-21 (09:58 Vancouver, UTC-7) (D-455), now docs/beer-delivery-runs.md (BDR); and the site material for the full layout (D-525) |

Ron is the coordinating Claude session and Bassam a worker Claude session; neither decides. Four core users exist (D-209; people.md:18). While matthew-wahl-FLOW hosts Ron, the owner's yes authorises a refactor or removal (D-488, decisions.md:285); under another host the 3 of 4 vote of D-209 applies.

#### A.1.5 What exists and what is only designed

| Item | State | Evidence |
|---|---|---|
| Test oval table, track and four turnouts | Exists; the M-15 shorts at B5 and B6 are not fixed | D-323, D-405 |
| Loco 6313 (beer train) | Exists; on the track at the fault and untested since | D-206, D-517 |
| NCE BD20 detectors | 3 owned | handoff/owner-work-list-2026-12-20.md:20 |
| BOS-1 order station perfboard | Works on the bench; not tested with the Pi | PR #189 hardware/bos1/README.md:8 (system-review.md:2661) |
| Replacement Pi 5 and two replacement CSB1 | Purchases approved; arrival not recorded in the sources read (UNVERIFIED) | D-401, D-402 |
| Rev H boards | 10 approved; the order is not confirmed by riley316 | D-530; physical audit re-base (system-review.md:1290) |
| USB isolator for BOS-1 | Purchase decided; not recorded as bought | D-520 |
| RFID bench lot | Decided first, $45.40 CAD; purchase not recorded in the sources read (UNVERIFIED) | D-547 |
| Fridge, Glacier Station, wall lift, hatch concepts | riley316's models and issue threads; no hardware recorded as built | #172, #173 (system-review.md:2640) |
| Code on main (01e24ed) | KITT LINK (viewer and front desk), Cirkitt, order queue (simulator path only), dispatcher (dry run only), supervised lap and drive, programming track reader, hut 0 Mega firmware | system-review.md:3636-3645; system-review.md:2640; D-570 |
| Everything else in this section | Designed or proposed on paper | A.4 |

Nothing in the beer chain can run today: no Pi program exists for any station link, no run service exists, and no leg route is written (system-review.md:2640; P5-102).

#### A.1.6 What this report must do

| Decision | What it asks of the report |
|---|---|
| D-525 (decisions.md:322) | A full summary: basis of design; system overview naming every component not yet defined; communication and power items with a few solutions each; the incident and mitigations; meaningful diagrams; every option with how it works, pros, cons and effect on the rest; the full beer chain; every fail-safe and safety consideration |
| D-526, D-533 (decisions.md:323, :330) | Every card answered "Wait for stakeholder report", alone or with other picks, appears as an open question with its options, Ron's advice and any partial answer |
| D-527 (decisions.md:324) | Physical possibility first; the physical connection audit and its diagrams are part of the report |
| D-550 (decisions.md:347) | This first draft shows open cards as open; the final draft takes the owner's answers |
| D-564 (decisions.md:361) | The system overview covers KITT LINK, Cirkitt and the whole codebase for engineers who read code; parts are written for reuse in one O&M manual for the test oval and the full layout (the one-manual reading is to confirm) |
| D-569 (decisions.md:366) | Proposals and recommendations favour flexibility for future expansion of the full layout, after safety and D-527 |

### A.2 The beer chain end to end

#### A.2.1 In one paragraph

A person orders a beer by tapping a card at BOS-1 or in person at KITT LINK (D-501 (1)). The Pi queues the order, picks the beer train (loco 6313 only, D-517) and checks the pre-run gates. Each move of the train is a short EX-RAIL leg on the command station, which alone drives and stops the train; the Pi starts the next leg only after a sensor or a person confirms the step before (docs/beer-delivery-runs.md:21-25, cited as BDR). At the loading siding the Pi arms the elevator, the fridge releases one can onto the cart, the cart lifts it to the car, and the train stays until the cart is back at the bottom (D-265, D-294). A relay cut-out keeps the loading siding dead while the cart is off the bottom (D-506; its relay and drive are not yet designed, SA-47). At the unloading siding Glacier Station lifts the can off the car and rolls it into the wall lift's gondola, which lowers it to about 1.06 m for a person to take. Until the unloader is commissioned a person takes the can and types TAKEN (D-511 (1)). Every delivery run is a supervised live test (D-518). This summary follows system-review.md:2638.

Figure A2 (fig/A2-beer-chain.svg) shows the chain as eleven plain steps. The detailed hand-off sequence (26 events) is review/phase5-steps-3-5/step3-beer-chain-sequence.svg, and the interlocks and safe states per stage are review/phase5-steps-3-5/step3-beer-chain-safety.svg.

![Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22)](fig/A2-beer-chain.svg)

*Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22). File: fig/A2-beer-chain.svg.*

#### A.2.2 Step by step

| # | Step | Station and hardware | Commanded by | Confirmed by | What a person does |
|---|---|---|---|---|---|
| 1 | Order | BOS-1: ESP32-S3-Zero, PN532 13.56 MHz reader, 24-LED ring; or KITT LINK in person | A person | The Pi answers OK, QUEUED or NO within 4 s; no reply and the ring shows red and the tap is forgotten (PR #189 firmware/bos1/BOS1_PROTOCOL.md:42) | Taps a card. There is no remote access to the Pi: no SSH (D-544) and no screen sharing (D-553 (3)) |
| 2 | Queue and gates | Pi: order queue and run service (run service not built) | Pi | Dispatcher live, power known on, blocks empty, turnouts lined, elevator at the bottom with heartbeat, fridge not known empty (BDR:86) | The supervisor answers the run's checklist, ON and GO (D-498) |
| 3 | Leg A to loading | CSB1 command station and booster, loco 6313, stop-spot IR beams | CSB1 (EX-RAIL), started by the Pi | Far stop beam (D-517 DR3 (a)); an outer timeout stops the loco if the beam is missed (BDR:215-216). The beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34; Q-193 PQ-305); until it exists the stop depends on the leg timeout | Watches the train |
| 4 | Arrival check | BD20, RFID reader, stop beam, CSB1 speed report | Pi | Far beam, fresh BD20 reading, RFID tag, speed 0, no unexpected block (BDR:101-116); otherwise HOLD and alert | Looks and decides if the check fails |
| 5 | Arm elevator, release can | Beer elevator (Rev H board 1), fridge (Rev H board 2) | Pi, then the station boards | ACK GO and STATE ARMED, then the beer-on-cart switch | After NOBEER a person decides; no automatic retry (D-517 DR5) |
| 6 | Lift and load | Elevator cart on a GT2 belt; D-506 loading cut-out relay (relay and drive NOT DEFINED, SA-47; the bottom switch cannot drive it, L-67, PA-8) | Elevator firmware; the relay is hardwired | Beer-on-train switch within 10 s, then LOADED and STATE BOTTOM; never restart on LOADED alone (D-265, D-294) | Watches; ES1 is at the loading station |
| 7 | Leg B to unloading | As step 3; wellness room hatches on a routed run | CSB1 (EX-RAIL), started by the Pi | Arrival check as step 4; hatch OPEN proven before entry (#190; not designed, D-502) | ES3 and ES4 at the hatches, ES5 inside the wellness room |
| 8 | Unload | Glacier Station (Rev H), two plates on a rack and pinion | Pi, after it confirms the train stopped (D-425, D-511 (3)) | Plate switches; plates open and clear (S7) before the next leg | Until commissioning, a person takes the can off the car instead (D-511 (1)) |
| 9 | Lower to pickup | Wall lift (Rev H board 4), C-beam and T8 lead screw | Pi, then the lift board | Bottom switch; basket-empty beam; hand-clear sensor S6 still open (I-15) | Lifts the can out at about 1.06 m (#173 body step 6) |
| 10 | Confirm and close | Pi keyboard; BOS-1 ring | A person, then the Pi | Typed TAKEN is logged; the train waits with no timeout until then (BDR:259-261). When BOS-1 is told DONE (after loading or after pickup) is not settled (BODC MAJOR 13) | Types TAKEN at the Pi's own keyboard (D-544, D-497) |
| 11 | Return | As step 3 | CSB1 (EX-RAIL), started by the Pi | Arrival check at the parking siding, whose position is a placeholder (BDR:74) | Watches the train |

Sources: system-review.md:2655-2717 (tables 1 and 2 and the sequence of events); review/delivery-basis-of-design-2026-12-22.md section 3.

#### A.2.3 Who commands what

- The command station runs each leg to its stop. If the Pi stops, the running leg finishes at its stop or its timeout and no new leg starts (BDR:277). The far stop beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34); until it exists the stop depends on the leg timeout.
- The Pi sequences the stations over each machine's own isolated link. Each station board then runs its own step, such as the elevator trip after GO (PR #189 firmware/beer_elevator/PI_PROTOCOL.md:46-54).
- Hardwired devices act without any program: the D-506 loading cut-out, the station e-stops and the master e-stop (D-506, D-509). None is built; the cut-out's relay and drive are not designed (SA-47, L-67).
- People order, answer the run's prompts, decide after a NOBEER, type TAKEN, RESET a machine after looking, and restore track power after a trip (system-review.md:2765-2778; D-441).

#### A.2.4 What a person must confirm

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | Two people for every live run with the train or a lift energised: one at the pickup or station, one with e-stop reach watching KITT LINK; start and end announced | main CLAUDE.md:56-57; docs/SAFETY.md:61-62 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1); no remote access to the Pi (D-544, D-553 (3)) |
| Start a run | Checklist, ON and GO at the run's terminal (Enter defaults allowed, CHECKED typed) | D-498 |
| Unloading | Types TAKEN until the unloader is commissioned | D-511 (1) |
| Make the unloading siding dead before reaching in | Turns the pickup key switch to PICKUP, if PQ-301 (a) is chosen (proposed, UNVERIFIED) | PQ-301; BC-307 |
| Retry after NOBEER | A person decides | D-517 DR5 |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | BDR:249-250; P5-102 |
| Restore track power after a trip | A person; no automatic retry | D-441 |
| Clear a "needs attention" order; release a train mid-order | A person; typed CONFIRM for a release | BDR:281, :285 |
| Restock count | Open | docs/fridge-research.md:142 |

Source: system-review.md:2765-2778.

#### A.2.5 Test oval and full size

On the test oval the manual pickup is at table height. On the full layout the rail is at about 2.30 m (D-523), so before the unloader is commissioned the person reaches up over the siding, with a second person at the e-stop and KITT LINK (system-review.md:2716; P5-315). The #173 wall lift stays on the full layout but is not integrated until fully tested (D-524). There is no track lift on the full layout (D-524).

#### A.2.6 Where the chain is not yet complete or safe

These are the eleven Phase 5 step 3 conclusions (system-review.md:2643-2653). Items 1 to 10 are gaps or exposures; item 11 is the property that holds as designed. Each gap is treated in C.4 (fail-safes) and, where a card asks for a choice, with its options in E.1.4 (station machines and the beer chain) and D.2.8 (station holds).

1. The Pi-independent train holds meant for the CSB1 have no physical path to it: 6 to 8 inputs (stop beams and station holds) against about 5 free header pins, or none with the 8874 shield, at 3.3 V logic, 9 to 11 m away at full size, with no isolation designed (P5-301, BC-301).
2. A can may fall from rail height at the elevator's top transfer, which has no car-present check, and at the unloader's roll-off, which has no hardwired gondola check (P5-302, PA-10).
3. The wall lift can crush a hand at the pickup opening, and its hand-clear sensor fails "clear" on a broken wire (P5-303, PA-9).
4. The elevator firmware on PR #189 moves the cart without a Pi command after a local reset and at every power-up, and can be built with the local STOP ignored (P5-304, PA-5).
5. "Train stopped" at the unloader has no defined source (P5-306; D-511). A cut-out on the plates contact alone leaves the unloading siding live while a hand is in it during the manual pickup, so a pickup key switch in series with the coil is proposed (P5-315, BC-307, UNVERIFIED).
6. A station e-stop stops that station's motor, not the train. The owner chose station-only stops (D-509) and this is not re-asked. The remaining exposure: a person at a station can be reached by a train that the station e-stop does not stop (finger gaps of 2.5 mm to the gondola and 3.3 mm to the tower legs, H-5); the master e-stop, the reach e-stops ES6 and ES7 and the second person cover it (P5-308).
7. At full size every live run needs two people and e-stop access, and the manual pickup at about 2.30 m is no exception (P5-315; BODC MAJOR 6).
8. The wall lift's power-off hold required by D-540 can keep a trapped hand trapped, the case D-482 names (P5-303; Q-193 PQ-304).
9. Whatever confirms the pickup releases the next leg, and at full size the Pi keyboard may be out of sight of the pickup (P5-307; Q-197 PQ-306).
10. Glacier Station needs at least two Rev H boards (PA-28); riley316's latest tower holds one (P5-309).
11. No stage relies on timing to keep a train and a machine apart, as designed: every release is a sensor or a person, and every timeout ends in HOLD (P5-314).

#### A.2.7 Open questions on the beer chain

Short form. The full entries, with how each option works, its pros, cons and effect on the rest of the design, are in the register (E.1); E.2 gives one line per item.

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-193 PQ-301 (SAFETY) | Unloading siding cut-out | (a) relay with plates-open, pickup key switch and ES2 contacts in series; (b) plates contact only; (c) no cut-out | (a) | No |
| Q-193 PQ-303 (SAFETY) | Can-fall protection at the transfer points | (a) catch and a hardwired car or cart check; (b) catch only; (c) Pi checks only | (a) | No |
| Q-193 PQ-304 (SAFETY) | Wall lift pinch at the pickup | (a) D-482 detect and release with a hold that cannot trap a hand; (b) guard and hand-clear sensor only | (a) | No |
| Q-193 PQ-305 (SAFETY) | How station holds and stop beams reach the CSB1 | (a) one isolated input board at the CSB1; (b) relay cut-outs where possible plus (a) for the beams; (c) through the Pi | (b) | No |
| Q-196 PQ-502 (SAFETY) | Who watches the train on a full-size run | (a) operator at KITT LINK and an escort with the train; (b) one person walking with the train; (c) operator with wired cameras plus the second person | (a) | No |
| Q-197 PQ-306 (MAJOR) | Where unloading is confirmed at full size | (a) Pi keyboard within sight of the pickup; (b) BOS-1 card tap; (c) wired CONFIRM button | (c) if an input is free, otherwise wait with Q-170 | No |

All parts named in these options are UNVERIFIED under D-527 until checked (BC-301 to BC-310).

### A.3 The basis of design

A basis of design states what the system must do, the rules it must meet and the figures it is sized on, before parts are chosen. KITT's basis has three parts: the delivery basis of design and its check (A.3.1), the standing owner decisions that bind every design (A.3.2), and the layout rules L1 to L22 for the full-size layout (A.3.3).

#### A.3.1 The delivery basis of design and its check

The delivery basis of design (review/delivery-basis-of-design-2026-12-22.md, cited DBOD) covers one beer order from the card tap to the person lifting the can out, on the test oval first and then the full layout: the delivery path, the route through the building, each station, the interlocks between stations and the train, power, decided and open items, and the test order (DBOD section 2; owner work list item I; D-399). It was written by Bassam for Ron's review and makes no decision. It was written before D-509 to D-554: its track lift section (5.7) is superseded by D-524; its unloader "retracted" text (section 5.5) by D-511; it names no e-stops, which D-509 and D-518 add; and each machine's power-off state is now set by D-540 (table below). Its test order builds up in three stages, each starting only when the one before is recorded as passed: each station alone on its own bench supply (D-264), then the test oval, then the full layout after the floor plan and GFCI (DBOD section 11).

Two independent checks were merged into review/delivery-bod-check-2026-12-22.md (cited BODC): 8 SAFETY, 13 MAJOR and 17 MINOR findings. Most went to the owner as cards Q-151 to Q-158 and were answered. The table gives the SAFETY findings and the MAJOR findings that shaped later decisions.

| BODC finding | Outcome |
|---|---|
| SAFETY 1 to 3: the unloader's safe state conflicts between D-267, D-425 and D-482; "retracted" does not fit the plates; "train stopped" has no source | D-511: plates open and can lowered on link loss, STOP or power loss; "retracted" means open and clear, proven by a sensor that reads not clear on a broken wire; a "not home" hold at the CSB1 or station node. "Train stopped" is still undefined (P5-306; Q-193 PQ-301) |
| SAFETY 4: no e-stop anywhere | D-509: an e-stop at every station and a master e-stop, none through the Pi; D-518 adds one inside the wellness room |
| SAFETY 5: a debug mode may bypass the station interlocks | D-510 (3): a station's debug mode never bypasses the hand and pinch protections |
| SAFETY 6: D-441 not cited | D-441 now applies throughout (A.3.2) |
| SAFETY 8 and MAJOR 3: uncommanded motion at power-up | D-510 (2): no station moves after power-up or RESET until the Pi has confirmed the train state. The PR #189 elevator firmware still breaks it (PA-5, P5-304) |
| MAJOR 6: the full-layout test order lacks the two-person rule and e-stop access | Still open in the test order (system-review.md:2744, I-23) |
| MAJOR 10: DR2 "never unattended" conflicted with the live-test rule | D-518: every delivery run is a supervised live test |
| MAJOR 13: BOS-1 DONE is sent after loading in the firmware but after pickup in the DBOD | Not settled; for riley316 (BODC MAJOR 13) |
| Hatch findings (MAJOR 2, MINOR 1, 2) | D-502: the wall hatches became research task R-wall-hatch; Q-155 and Q-156 wait for it |

#### A.3.2 Standing decisions that shape the design

| Decision | Rule | Effect on the design |
|---|---|---|
| D-001 (decisions.md:23) | The CSB1 is the sole authority for track power and motion; dry run by default; unknown counts as occupied; unknown IR counts as fouled; ambiguous sensor state means STOP and alert; KITT LINK is not a safety device | Every move starts in EX-RAIL; every sensor must fail toward "occupied" or "stop" |
| D-215, D-451 (decisions.md:85, :248) | No power until the USB isolators are procured (bought and fitted in line: Ron's reading, confirmed by the owner's Q-141 row); H6 checks of equipment from the fault; GFCI required for the full layout; each power-on needs a yes | All work in this report is paper or bench (D-264) |
| D-222 (decisions.md:92) | No two trains kept apart by timing alone; per-block detection first | One BD20 per block (D-213); no timed separation anywhere in the chain |
| D-228 (decisions.md:96) | With CAN turnout nodes, turnout commands start in EX-RAIL; no node or Pi service throws a turnout on its own; CAN is for feedback only | Nodes take commands from DCC (D-412) and report on CAN; the Pi listens only (D-400) |
| D-242 (decisions.md:435) | Every board on its own supply; USB for data only | No board takes power from the Pi; the BOS-1 board needs its own supply for the whole board (D-311 note; PA-33) |
| D-267 (decisions.md:122) | Nothing on the Pi's header pins; the Pi links only through its USB ports, each behind an isolator | Rev H J5 goes through a USB-to-serial adapter; the elevator must stop by itself on a missed heartbeat |
| D-327 (decisions.md:374) | USB isolators CSB1 to Pi and Pi to Mega, floating supplies, feeders unplugged before cleaning | The isolation domains of review/physical-audit/isolation-domains.svg |
| D-344 (decisions.md:141) | Elevator, fridge and lift: no power from the Pi, USB only, no wireless | Station links are wired USB; radios off (D-553 (1)) |
| D-387, D-395 (decisions.md:184, :192) | One controller per turnout; points proven by two end-of-travel contacts; a district counts as live only on fresh DCC presence | One node per turnout; the node and monitor-node design (A.4) |
| D-400, D-412 (decisions.md:197, :209) | The CAN gateway only listens; the lined latch expires on its own; each node takes DCC from its own district's bus at the far end | A dead district gives no throw and no proceed aspect; the Pi cannot transmit on CAN |
| D-425, D-511 (decisions.md:222, :308) | Unloader interlocks through the Pi; plates move only after the Pi confirms the train stopped; safe state plates open | Steps 8 and 9 of the chain |
| D-436 (decisions.md:233) | The feeders are unplugged at the CSB1 before any mains tool touches the track | On the test oval, with no GFCI, the protection against a repeat of the D-206 fault (D-451, Ron's note) |
| D-441 (decisions.md:238) | District latches off after a trip; latching TRACK POWER STOP; Pi-alive expiry in EX-RAIL | Power returns only on a person's command |
| D-497, D-544, D-545 (decisions.md:294, :341, :342) | Any remote session is view only; Pi on Wi-Fi as a client, no SSH, firewall; fixed USB device names with identity check; a written link spec for every machine and BOS-1 | With no SSH and no screen sharing (D-553 (3)) there is no remote access to the Pi; every station link needs a spec before use |
| D-501 (decisions.md:298) | Ordering from KITT LINK in person or BOS-1 for now; the full layout must allow more trains, track, lifts and BOS stations | Expansion headroom is a design requirement (D-569) |
| D-506, D-510 (decisions.md:303, :307) | Fail-safe loading cut-out; dedicated loading and unloading sidings; no motion after power-up until the Pi confirms; debug never bypasses pinch protection | Station sidings on the full route; the cut-out relay |
| D-509, D-518 (decisions.md:306, :315) | An e-stop at every station and a master e-stop, none through the Pi; every delivery run a supervised live test; an e-stop inside the wellness room | ES1 to ES5 and the master in phase 1 |
| D-517 (decisions.md:314) | Named loading and unloading spots; stop beam through a siding node with a per-beam test; one can per trip; a person decides after NOBEER; 6313 only | The leg design and the stop-beam path (P5-301) |
| D-523, D-524 (decisions.md:320, :321) | Planned for about 237 ft of main plus about 50 ft of sidings; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)); rail at about 2.30 m; no track lift; the #173 wall lift stays, not integrated until tested | Heights, station designs at 2.30 m (#173 drawn at 2.40 m) |
| D-527 (decisions.md:324) | Physical possibility first, for every board, supply, isolator, hub, adapter and cable | The physical audit (system-review.md:1277) and every UNVERIFIED mark |
| D-534 (decisions.md:331) | A commissioning report for the full layout, written later | Commissioning hold points (for example D-535 (3)) are recorded there |
| D-535 (decisions.md:332) | Glacier Station may run without its magnetic release links for bench testing only; the design documents include the links; they are installed before the full-layout commissioning | A hold point for the unloader before full-layout commissioning |
| D-540 (decisions.md:337) | Every machine has a passive safe state, proven with power removed | A brake, spring, weight or self-locking stage on each machine before any motor run |
| D-546, D-552 (decisions.md:343, :349) | No structural engineer for this scope; hangers, bracing and station frames sized per study section 4.6 with a written calculation reviewed by a second engineer; hazardous materials survey of the coffer finish waits for this report | Nothing fixed to the building until the calculation and the survey answer exist |
| D-553 (decisions.md:350) | Radios off on every layout board (CSB1, Rev H, BOS-1), checked at commissioning; the CSB1 KITT build is flashed later, not before first power-on; no screen-sharing server on the Pi; no service on the Pi accepts network connections ("DONT LET THE PI BECOME A SERVER": Ron's reading, to confirm) | No remote viewing; a future web ordering app must not make the Pi a server |
| D-554 (decisions.md:351) | The wellness route is a reversing section with an auto-reverser; W2 opening accepted; kitchen and wellness room first; 14 turnouts maximum | Phase 1 and the build order (A.5) |
| D-567 (decisions.md:364) | Q-188, all (a): JQ-4 point contacts are microswitches on the tie-bar side; JQ-5 a block counts occupied while a turnout in it is not lined, its frog is dead or its node is silent; JQ-7 meter checks on the laid Electrofrogs with the track unpowered, then modify them; JQ-8 rename the command station's districts (for example CS-MAIN, CS-PROG) and put the turnout blocks on the main district | Settled for the test oval; at full size JQ-8 can be followed for at most one district (A.5.4 point 1) |
| D-569 (decisions.md:366) | Proposals favour flexibility for future expansion, after safety and D-527 | A.5.7 |

#### A.3.3 Layout rules L1 to L22

L1 to L12 were confirmed for now by D-522 (decisions.md:319), with later amendments; L13 to L22 are proposed by the layout study (review/full-size-layout-study-2026-12-22.md:187-217) unless a decision names them.

| Rule | Text (short form) | Status |
|---|---|---|
| L1 | No trains over people's desks, except the oval's straight section | Confirmed (D-522), amended by D-528 and D-531. Track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532). The window-row chair zone and the private offices wait for this report (D-532 (2), Q-169) |
| L2 | Room for more delivery trains, track, lifts and BOS stations | Confirmed (D-522; D-501) |
| L3 | About 100 ft now; planned for Phase I plus Phase II, about 237 ft of main plus about 50 ft of sidings | Confirmed, amended by D-523; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)) |
| L4 | Dedicated loading and unloading sidings; fail-safe cut-out at the elevator | Confirmed (D-506; D-510 in principle) |
| L5 | An e-stop at every station and a master e-stop, none through the Pi; a stop within reach from any point on the route | Confirmed (D-509, D-518) |
| L6 | Two motorised hatches where the track passes the wellness room walls | Confirmed; design open (D-502) |
| L7 | GFCI covers the full layout | Confirmed; flexible only on the number of devices (D-522); arrangement open (Q-129) |
| L8 | About 11 turnouts, 4 interlocked pairs and a wye | Confirmed (D-396); the combined route has 14 at maximum build-out (D-554) |
| L9 | No track or support in a door swing, egress route or exit sign, or reducing headroom on a path of travel | Confirmed |
| L10 | No track or support blocks sprinkler discharge or access to serviced ceiling equipment | Confirmed |
| L11 | Every turnout, station, hatch and fixing reachable from a stepladder on open floor | Confirmed; the north passing siding's turnouts over the desks fail it (P5-408, Q-194 PQ-405) |
| L12 | Rail at about 2.30 m; unloader and wall lift to be checked for it | Confirmed, amended by D-523 |
| L13 | Minimum radius 22 in; Peco SL-E88 #5.5 Electrofrog | Proposed; radius and turnouts decided by D-541 (1), (4) |
| L14 | Sprinkler clearances per the NFPA 13 edition VBBL 2025 references | Proposed; sprinkler designer to confirm edition and values |
| L15 | Nothing hung from ducts, sprinkler pipe, light stems, conduit or tray | Proposed |
| L16 | No fixings into the core wall; suite separation and corridor wall only with the coordinating registered professional's agreement | Proposed; the landlord and code consultant part disregarded by the owner (D-546) |
| L17 | Stations that lift a can sit in a coffer, clear of soffits | Proposed |
| L18 | Track crosses beams and duct bands at right angles; never along a band within the sprinkler obstruction distance | Proposed |
| L19 | No new wall openings except the two hatches | Proposed; amended for W2 by D-554 |
| L20 | Earthquake restraint of every KITT element (S2), and of overhead elements over exits and paths (N1), sized per study 4.6 | Proposed; no structural engineer (D-546); written calculation reviewed by a second engineer (D-552) |
| L21 | Pickup, BOS-1 and the KITT LINK screen reachable without entering the wellness room | Proposed |
| L22 | Continuous containment (raised edge or catch tray) wherever track is over occupied floor, food preparation or circulation; a catch under every can lift path | Required over desks (D-531) and over the kitchen island, lounge and pool table (D-532); proposed elsewhere |

#### A.3.4 Key design figures

| Figure | Value | Basis |
|---|---|---|
| Rail height, full layout | About 2.30 m | D-523 |
| Pickup height | About 1.06 m | #173 body step 6 (DBOD section 1) |
| Minimum radius | 22 in (559 mm) | D-541 (1) |
| Turnouts | Peco SL-E88 and SL-E89 Electrofrog, code 100, soldered joints with joiners | D-541 (4), (5) |
| Main length, full build-out | About 255 ft, plus about 35 ft of passing sidings | Study 6.3b |
| Main length, phase 1 | About 121 ft | Study 6.3c |
| Turnouts, full build-out and phase 1 | 14; 6 or 8 | D-554; Q-190 open (D-568) |
| Cans per trip | One | D-517 DR4 |
| Beer train | Loco 6313 only; 3176 not yet | D-517 DR9 |
| CSB1 output limit | MAX_CURRENT 2250 mA or less per output, so both outputs plus logic stay under the 5 A barrel jack | PA-2 |
| Can mass | About 0.37 to 0.39 kg | docs/fridge-research.md:74 (system-review.md:2790) |

#### A.3.5 Open questions on the basis of design

Short form. The full entries, with how each option works, its pros, cons and effect on the rest of the design, are in the register (E.1); E.2 gives one line per item.

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-169 (SAFETY) | Does L1 cover the chair zone of the window desk row and the private offices; is the wellness room on every lap or on routed runs only | L1: desks and their chairs both count, or desks only. Wellness room on every lap (C1), or on routed runs only when free (C2) | Desks and chairs both count (the study's advice); routed runs only for the wellness room (Ron) | Yes: track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532) |
| Q-175 (SAFETY) | Confirm the combined route as a whole and its turnout count | Confirm the combined route; confirm 12 turnouts (the card's count, amending D-396) | Confirm all, with the L22 catch over desks | Yes: the oval may run over desks on its straight, and the L22 catch is required over desks (D-531). The route as a whole and the count wait (D-531 (3)); D-554 has since set 14 as the maximum on revision 2 |
| Q-173 question 10 (SAFETY) | Is there a hazardous materials survey covering the coffer finish, needed before any anchor into the coffer slab | Survey exists (say where); no survey: arrange one before any anchor | No anchor of any kind until answered; the survey before any drilling | Yes: no structural engineer for this scope (question 11, D-546; sizing per study 4.6 with a written calculation reviewed by a second engineer, D-552); question 13 disregarded; question 15 not rated; the base-building sprinkler layout to be obtained through joe-braun-FLOW's site material (D-546) |
| Q-178 parts 6 and 7 (MAJOR) | Which board reads each BD20; the frog relay rating | 6: the nearest turnout controller, or the hut 0 Mega. 7: a frog relay rated for the district short, or keep the G5V-1 (1 A) | 6: the nearest turnout controller. 7: a frog relay rated for the district short (item J proposes the G2R-1-E, J-38, JQ-6 (a)); the G5V-1 (1 A) welds or burns on a 5 A short | Yes: parts 1 to 5 decided (D-541) |

### A.4 System overview

This chapter names every component of KITT, grouped as the hardware is grouped, with its status and what is still open. Tables A.4.3 and A.4.5 are written so they can be lifted into the train's O&M manual, one manual for the test oval and the full layout with layout-specific sections (D-564 (4), a reading still to confirm). The software is summarised in A.4.4; the codebase is described in full in Section B (D-564 (2)).

#### A.4.1 How the parts fit together

Figure A1 (fig/A1-system-overview.svg, shown in A.1.1) shows every component and every link type on one sheet, schematic and not to scale. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/power-tree.svg (every supply and fuse), review/physical-audit/data-links.svg (every data link with connector and voltage), review/physical-audit/isolation-domains.svg (where the electrical barriers are), review/physical-audit/mega-node-pinmap.svg (the turnout node's pins) and review/physical-audit/csb1-pins.svg (the command station's spare pins).

The system has six layers. Each layer talks to the next only through the links named.

1. **Authority over the track.** The command station CSB1 runs EX-RAIL and sends DCC on its outputs. A booster CSB1 repeats that signal on more districts, fed by RailSync (D-440, D-412). Each output feeds one district bus, which feeds the rails through short feeders (P5-406; D-566).
2. **Feedback from the track.** One BD20 per block reports occupancy (D-213). Each turnout node proves its points with two microswitches (D-395, D-567), checks its foul sensors (D-416), reads up to three RFID readers (D-409) and reports on a CAN chain over Cat5e. The Pi listens to that chain through a listen-only gateway and never transmits on it (D-400). Each node takes its commands from DCC on its own district's bus, so a dead district gives it no command (D-412).
3. **The Pi and its links.** The Raspberry Pi 5 (D-401) reaches the command station, the CAN gateway, the hut 0 Mega on the oval and BOS-1 over USB, each through its own USB isolator (D-267, D-327, D-400 (3), D-503). It reaches each Rev H station board through a USB-to-serial adapter to the board's isolated J5 connector (D-333, D-545). At full size the stations are 7.7 to 10.9 m from the enclosure by route, beyond one 5 m USB segment, so a station hub with an active repeater or a station bus is needed (PA-16; Q-184).
4. **Delivery stations.** BOS-1, the fridge, the beer elevator, Glacier Station, the wall lift and two wellness room hatches, each on its own 24 V supply (5 V for BOS-1) with its own board (D-242, D-344).
5. **Power.** Mains through GFCI protection on the full layout (D-451) feeds the floating CSB1 supplies, the 12 V node supplies, the 24 V station supplies and the Pi's 27 W supply. No board takes power from the Pi (D-242).
6. **Stops.** The master e-stop drops track and station power; each station e-stop removes that station's motor power through a station relay into the Rev H J2 (motor supply) and J6 (STOP input); none runs through the Pi (D-509, PA-30). The D-506 cut-out keeps the loading siding dead while the elevator cart is off the bottom; it is decided, its relay and drive are not designed, and the elevator bottom switch cannot drive it (SA-47, L-67, PA-8). The latching track power stop and the Pi-alive expiry are decided (D-441) and not built.

The physical audit (system-review.md:1277, 64 parts, 123 links, 60 findings of which 13 SAFETY) found the Pi's isolated USB links, the CAN chain, the turnout node's pin count, the Rev H J5 pinout and the BOS-1 perfboard link physically possible as drawn, and found these not possible as drawn: no servo supply and a keep-alive switch that cannot switch the servo (PA-3); eight unloader inputs on a five-input board (PA-28); the elevator bottom switch driving the D-506 relay (L-67); BOS-1 board v1, whose v1.1 design D-311 approved (PA-33); route c with the 8874 shield fitted (PA-25); USB at full-size distances on one segment (PA-16); a Pi on a 3 A supply and a bus-powered hub (PA-15); a USB-C lead from a Rev H controller to the Pi or a hub (PA-7); and the command station's district detectors, which have no 5 V supply (PA-26). It also found these unsafe as drawn, each needing a change before power: a stop that cuts the CSB1 DC input does not latch (PA-1); the booster can draw about 10 A through a 5 A jack (PA-2); cutting Rev H motor power removes holding torque (PA-4); the elevator firmware moves the cart at every power-up (PA-5); a Rev H J5 lead fits the motor connector J3 (PA-6); and break-beams read clear on a broken wire (PA-9) (system-review.md:1304-1310). Those items appear as NOT DEFINED or PROPOSED below, and the unsafe findings are treated in C.2.7 (power) and C.4 (fail-safes).

#### A.4.2 Status used in this register

| Status | Meaning |
|---|---|
| DECIDED | An owner decision (D-id) fixes the part or arrangement. It may still be unbought, unbuilt and unpowered. For software, the code is on main 01e24ed; that does not mean it is complete or safe to arm |
| PROPOSED | A review or design proposes it; an owner card is open or the item has not yet been put to the owner |
| NOT DEFINED | No part, design or method is chosen. Where a decision requires the item but names no part or method, the item is NOT DEFINED and the decision is given as its basis |

Figure A3 (fig/A3-status-map.svg) shows the 102 register items by status: 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED. SA-01 to SA-92 keep their first-draft numbers; SA-93 to SA-102 were added at the check so that every component in Figure A1 has a row, and sit in their groups.

![Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22)](fig/A3-status-map.svg)

*Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22). File: fig/A3-status-map.svg.*

#### A.4.3 Component register

One row per component or design item shown in Figure A1, grouped as in Figure A1. The basis column gives the decision, finding or card the status rests on; the last column gives what is still open.

**Command and track power**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-01 | EX-CSB1 command station | DECIDED | D-384, D-402, D-440; P-10 | Arrival of the replacement boards not recorded in the sources read (UNVERIFIED); KITT build flashed later (D-553 (2)) |
| SA-02 | EX-CSB1 booster 1 | DECIDED | D-440; P-11 | No KITT booster script; trip not latched, reported or restored (P5-110) |
| SA-03 | Booster scheme at full size | PROPOSED | P5-406, P5-407; PQ-402 on Q-195 | CSB1 boosters, 8874 shields or a commercial booster |
| SA-04 | CSB1 DC supplies (floating) | NOT DEFINED | P-13; P5-19; PA-2 | Model, voltage (14 to 16 V advised) and rating not chosen |
| SA-05 | RailSync source output | PROPOSED | D-412; PQ-111 on Q-164; PAQ-2 on Q-183 | Dedicated output or shared with PD-1 |
| SA-06 | Reversing method, wellness route | PROPOSED | D-554; P5-401, P5-402; PQ-401 on Q-194 | MAIN_AUTO output, BOOST_AUTO, or a separate board; bench gate |
| SA-07 | Booster trip latch and restore | NOT DEFINED | D-441; P5-110; PQ-104 on Q-164 | Nothing latches, reports or restores a booster trip |
| SA-08 | District presence detectors (CSB1 side) | NOT DEFINED | D-440; P-14; P5-32 | 6N137 per district required; no 5 V source; not on any BOM |
| SA-09 | PROG changeover switch | NOT DEFINED | P5-413; U-417 | Part, DC rating, break-before-make |
| SA-10 | District buses PD-1 to PD-5 | PROPOSED | Step 4 (system-review.md:3086) | 14 AWG unbranched runs; rail resistance UNVERIFIED |
| SA-11 | Feeders 20 AWG or heavier | DECIDED | D-566 | Real rating from the maker's datasheet (UNVERIFIED) |
| SA-12 | Track: code 100, 22 in radius, SL-E88/89 | DECIDED | D-541 (1), (4), (5); J-39 | Track brand not recorded; expansion gaps (U-424) |
| SA-95 | Track terminal blocks at each CSB1 output | PROPOSED | PA-23; step 4 (TB-1 to TB-3 in phase 1) | CSB1 terminals take 16 to 28 AWG; 14 AWG bus lands on a terminal block |
| SA-96 | Insulated gaps; G1 and G2 positions | PROPOSED | D-214 (double gaps at block boundaries); U-422 | G1 does not fit south of the north duct band on the layout study's Figure 8, review/full-size-layout-study/fig8-combined.svg (UNVERIFIED) |

**Turnout nodes and other node boards**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-13 | Mega 2560 + KS0006, test oval | DECIDED | D-408 (working assumption) | KS0002 regulator and switch-over UNVERIFIED |
| SA-14 | Full-size board: Mega or Nano, per turnout or pair | PROPOSED | D-539; Q-183 (PAQ-4); JQ-17, JQ-18 | Owner choice after this report |
| SA-15 | CAN interface MCP2515, ISO1042, R1SX | DECIDED | D-397, D-408; P-17 to P-19 | RESET RC and isolated-side preload (J-21); isolated supply choice JQ-16 open on Q-189 (Ron: (a), R1SX with preload) |
| SA-16 | CAN gateway SH-C30G, listen-only | DECIDED | D-400; P-6 | USB current and isolation rating not published |
| SA-17 | DCC tap 6N137 from own district | DECIDED | D-412; P-24 | Pull-up value not drawn (P-24) |
| SA-18 | Node 12 V supply | PROPOSED | J-10; Q-187 (JQ-1); PQ-406 on Q-195 | GST60A12 count and where the supplies sit |
| SA-19 | Servo supply and keep-alive switch | NOT DEFINED | PA-3; J-1, J-5; Q-187 (JQ-2) | 2N7000 cannot switch the servo; no servo regulator chosen |
| SA-20 | Brown-out protection | NOT DEFINED | J-2; JQ-3 on Q-187 | Method not chosen |
| SA-21 | Point contacts: microswitches | DECIDED | D-395; D-567 (JQ-4 (a)) | Part number and mounting detail |
| SA-22 | Frog relays G2R-1-E | PROPOSED | D-541 (7); J-38; Q-178 part 7 | Contact rating against a 6 to 10 A short |
| SA-23 | IR foul sensors TSSP4038, TSAL6200 | DECIDED | D-416; P-22, P-23 | Per-beam gating (P5-113) |
| SA-24 | Lamp drivers TBD62083APG | DECIDED | D-408; P-28 (MAX7219 evaluated, item K) | Pin data from search only (UNVERIFIED); KQ-1 open on Q-165 (Ron: (a), keep the TBD62083APG) |
| SA-25 | Real-time clock for street lamps | DECIDED | D-555 | Module, address and setting method UNVERIFIED |
| SA-26 | Huts, one per node | DECIDED | D-250, D-246 | Bought after all phases; fit of the item J node UNVERIFIED (P5-412) |
| SA-27 | Monitor nodes M-PD2, M-PD1 | PROPOSED | P5-403; PQ-403 on Q-194 | Prove the reversing district (and PD-1 with 6 turnouts) live |
| SA-93 | Hut 0 Mega (test oval only) | DECIDED | D-408, D-248 | Stays on USB to the Pi behind its D-327 isolator; supply choice decides the isolator load (PA-43) |
| SA-94 | CAN terminators, 120 ohm, two ends only | DECIDED | D-397 (3) | Gateway terminator switching not described by the maker (PA-44) |

**Detection and RFID**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-28 | NCE BD20, one per block | DECIDED | D-213; P-25 | 10 in phase 1, 20 at full build-out |
| SA-29 | Which board reads each BD20 | PROPOSED | D-541 (6); PQ-115 on Q-163 | Hut 0 Mega or turnout Mega; monitor node at full size |
| SA-30 | PN532 V3 readers, 13.56 MHz | DECIDED | D-409, D-446; D-547 (bench lot first) | Clone boards against the Elechouse V3 (UNVERIFIED) |
| SA-31 | Reader wiring on the oval nodes | PROPOSED | PQ-110 on Q-165; Q-189 (JQ-9, JQ-13) | HSU, pull-ups, reach about 1 m (UNVERIFIED) |
| SA-32 | Full-size readers and reader nodes | NOT DEFINED | PQ-112 on Q-167 (D-547); JQ-10 | Count 5 to 20 in phase 1; board and position |
| SA-33 | Stop-spot beams via a siding node | DECIDED | D-517 DR3 (a); D-416 | Siding node not designed |
| SA-34 | Stop-beam path to a CSB1 input | NOT DEFINED | P5-301; BC-301; PQ-305 on Q-193 | 6 to 8 inputs against about 5 free pins; no isolation |
| SA-35 | Block lights 2 to 4 data at full size | NOT DEFINED | P5-420; PQ-408 on Q-195 | Pi cannot send on the CAN chain (D-400 (2)) |
| SA-36 | Car-present check at the elevator top | NOT DEFINED | P5-302; BC-304; PQ-303 on Q-193 | Input only with the JP3 change or another board |

**Stations and machines**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-37 | BOS-1 perfboard station | DECIDED | D-311; PR #189; P-41 | Not tested with the Pi; no Pi-side owner |
| SA-38 | BOS-1 board v1 (design approved, D-311) | NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED |
| SA-39 | Fridge and can release (Rev H board 2) | DECIDED | D-437; D-377 | Detailed design approved; fridge unit, relay box, refrigerant open (P-44, PA-12, PA-37) |
| SA-40 | Beer elevator (Rev H board 1) | DECIDED | D-333, D-530; P-43 | Firmware stops on link loss not written (P5-13, P5-102) |
| SA-41 | Rev H J5 and J3 share one connector part | PROPOSED | PA-6; PAQ-7 on Q-180 (D-551) | Production state not confirmed by riley316 |
| SA-42 | Glacier Station unloader | DECIDED | D-426, D-480, D-511; P-45 | Passive opening mechanism (D-540) not designed |
| SA-43 | Glacier Station second board | NOT DEFINED | PA-28; BC-310; P5-309 | 8 inputs needed on a 5-input board; tower holds one |
| SA-44 | Wall lift and pickup (Rev H board 4) | DECIDED | D-426, D-427, D-524; P-46 | Not integrated until fully tested |
| SA-45 | Wall lift hold and hand-clear sensor | NOT DEFINED | P5-303; PQ-304 on Q-193; I-15 | Brake or self-locking stage; S6 fails clear |
| SA-46 | Wellness room hatches 1 and 2 | NOT DEFINED | D-502 (R-wall-hatch); P-47 | Command path, power-loss state, board |
| SA-47 | Loading cut-out relay and its drive (D-506) | NOT DEFINED | D-506; P-48, L-67, L-94, PA-8; BC-306 | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) |
| SA-48 | Unloading siding cut-out | PROPOSED | PQ-301 on Q-193; BC-307 | Plates contact, pickup key switch, ES2 contact in series |
| SA-49 | Can retention on the car | NOT DEFINED | P5-302 | Not designed |
| SA-50 | L22 derailment catch | NOT DEFINED | D-531, D-532; study rule L22 | Required over desks, kitchen island, lounge, pool table; design open |
| SA-51 | Beer train loco 6313 | DECIDED | D-517 (DR9: 3176 not yet) | Train length not recorded (P5-404) |
| SA-97 | Cable route into the wellness room | NOT DEFINED | PA-38; PAQ-8 on Q-184 | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) |

**Pi and its links**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-52 | Raspberry Pi 5 16 GB, M.2 HAT+, 27 W | DECIDED | D-401; P-1 to P-3 | Total 5 A sum with the reused SSD UNVERIFIED |
| SA-53 | USB isolators, four | DECIDED | D-327, D-400 (3), D-503, D-520; P-4 | Not procured; records name the wrong chip (PA-14) |
| SA-54 | Self-powered hub H1, 7 ports or more | PROPOSED | PA-15; L-5 | Model not chosen |
| SA-55 | USB-to-serial adapters, FTDI or CP2102N | DECIDED | D-545; P-7 | Model not chosen; J5 and BOS-1 wired differently |
| SA-56 | Full-size machine links (H2 or station bus) | NOT DEFINED | PA-16; PAQ-6 on Q-184 | Stations 7.7 to 10.9 m from E1 |
| SA-57 | BOS-1 by CAN or Cat cable | NOT DEFINED | D-501 (3); PQ-114 (after Phase 5) | Station bus not chosen |
| SA-58 | Network: Wi-Fi client, no SSH, firewall | DECIDED | D-544; D-553 (3), (4) | Firewall rules to be written; no remote viewing (D-553 (3)); no service on the Pi accepts network connections (D-553 (4), Ron's reading, to confirm) |
| SA-59 | Keyboard wired, Bluetooth off | PROPOSED | PQ-118 on Q-162 (D-544) | Owner choice after this report |
| SA-60 | Link spec per machine and BOS-1 | NOT DEFINED | D-545 (2) requires them | None written |
| SA-61 | Camera stream from the train | NOT DEFINED | P5-111 | Implies a radio link; no decision covers it |

**Enclosures**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-62 | Control enclosure contents | PROPOSED | Step 4 proposal (system-review.md:3236); FSL section 10 | Not put to the owner; layout inside the box not drawn |
| SA-63 | Enclosure position E1, E2 or E3 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-64 | KITT LINK screen position T1 to T4 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-65 | Enclosure heat and ventilation | NOT DEFINED | FSL:393-394; FS:663-664 | Not designed |
| SA-66 | Test oval track boxes | DECIDED | D-456 | One box beside each turnout |

**Power supplies**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-67 | Rev H 24 V supplies, one per board | NOT DEFINED | P-37; D-426, D-427 | Rating follows the motor current, not chosen |
| SA-68 | BOS-1 5 V supply | NOT DEFINED | P-41 | Model not recorded |
| SA-69 | GFCI devices and arrangement | PROPOSED | D-451; L7; Q-129 | Count and type open (owner flexible on the count, D-522) |
| SA-70 | Switched power bar | NOT DEFINED | P-52 | Not chosen |
| SA-71 | Receptacles at enclosure and stations | NOT DEFINED | P5-415, P5-419; D-542 | From the panel schedule and the electrician |
| SA-72 | UPS for the Pi (optional) | NOT DEFINED | FSL:353-354 | Not chosen |
| SA-98 | Fridge 120 V relay box | NOT DEFINED | P-44; PA-37; Q-129 | Not chosen; GFCI and outlet open |

**E-stops and stops**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-73 | Station e-stops ES1 to ES5 (ES6, ES7) | DECIDED | D-509, D-518; study 6.6 | Heads and contacts not chosen |
| SA-74 | Master e-stop | DECIDED | D-509 | Drops track and station power |
| SA-75 | Master stop latch method | NOT DEFINED | PA-1; PAQ-1 on Q-181 | Does not latch as drawn |
| SA-76 | E-stop loop and station relays | PROPOSED | PA-30; L-93 | One relay per station, contacts into J2 and J6 |
| SA-77 | Master stop and the 12 V node supplies | PROPOSED | PQ-404 on Q-194 | Nodes stay powered, or drop with the stop |
| SA-78 | Latching track power stop | NOT DEFINED | D-441; PA-1, P5-2 | Decided; design open |
| SA-79 | Pi-alive expiry in EX-RAIL | DECIDED | D-441 | Not built |
| SA-80 | Passive safe state rule | DECIDED | D-540 | Proven with power removed before any motor run |
| SA-81 | Brake, spring or counterweight per machine | NOT DEFINED | D-540; PA-4 | Only riley316's plate study exists |
| SA-82 | Welded-contact detection on relays | NOT DEFINED | BC-306, BC-307; U-308 | Force-guided relay or read-back; UNVERIFIED |

**Software (state on main 01e24ed)**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-83 | KITT LINK viewer and front desk | DECIDED | system-review.md:3646; U-12 | Nine Phase 2 safety fixes not on main (P5-503) |
| SA-84 | Cirkitt design and check tool | DECIDED | D-537; system-review.md:3759 | Reads the pre-fault model; D-527 checks not built (P5-511); Cirkitt SAFETY PRs #242 (S58), #244 (S59), #250 (S61) open |
| SA-85 | EX-RAIL leg routes and booster script | NOT DEFINED | BDR:144-151; P5-110 | Not written |
| SA-86 | Dispatcher (dry run only) | DECIDED | docs/dispatch-design.md:3 | Not armed |
| SA-87 | Run service | PROPOSED | BDR:150 (#196, D-455) | Designed in BDR; not built |
| SA-88 | Pi owners for station and BOS-1 links | NOT DEFINED | P5-102; D-545 | None exist |
| SA-89 | Turnout node firmware | NOT DEFINED | item J; D-395, D-409 | None on main |
| SA-90 | Elevator (Rev G) and BOS-1 firmware (PR #189) | PROPOSED | PR #189 head 681375a | Open PR at 681375a; the elevator firmware is written for Rev G and no Rev H firmware exists; it homes at power-up (PA-5) and can be built with the local STOP ignored (P5-304) |
| SA-91 | Fridge, unloader, wall lift firmware | NOT DEFINED | P5-42 | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe |
| SA-92 | Occupancy engine as its own service | PROPOSED | P5-107, P5-509 | Runs inside the viewer today |
| SA-99 | Web ordering app | NOT DEFINED | D-501 (1) (later) | Not designed; must meet D-553 (4): no service on the Pi accepts network connections |
| SA-100 | Supervised lap and drive (port owners) | DECIDED | D-317, D-323, D-302, D-481 | Code on main; no lap or drive until the B5 and B6 shorts are fixed and the lap gates are met |
| SA-101 | Hut 0 Mega firmware (kitt_mega) | DECIDED | D-248, D-429 | Code on main; flashing needs the owner's yes and a saved backup (D-248) |
| SA-102 | Programming track reader (prog_reader) | DECIDED | D-432, D-472 | Code on main; leaves the port alone while a supervised drive runs (D-472) |

#### A.4.4 Software at a glance

The software runs in three places. The table gives, for each, the code on main and its safety role.

| Where it runs | What | Code on main 01e24ed | Safety role |
|---|---|---|---|
| Command station CSB1 (ESP32) | DCC-EX CommandStation firmware with KITT's EX-RAIL sketch: legs, routes, turnout commands, stop beams, timeouts, latch expiry, Pi-alive expiry | kitt/ex-csb1/myAutomation.ino, myConfig.h; candidate oval sketch kitt/layouts/oval-4x8/myAutomation.ino | The only authority for motion (D-001). Leg routes, the booster script and the D-441 expiry are not written (BDR:144-151; P5-110) |
| Raspberry Pi | KITT LINK (viewer, orders, users, Cirkitt tab), the port owners (supervised lap and drive, dispatcher, programming reader), the order queue, the occupancy engine, Cirkitt | services/pi_services/ (link_*.py, kitt_*.py, supervised_*.py, dispatcher.py, beer_orders.py, cirkitt_*.py); data in services/data/, never in git (D-005) | Decides when the next step may start; never a stop path (D-509; CLAUDE.md:75). There is no remote access to the Pi (D-544, D-553 (3)); a remote session, if one were opened, is view only (D-497; remote_session.py). One owner per serial port (D-002) |
| Boards | Hut 0 Mega (firmware/arduino/kitt_mega); elevator firmware written for Rev G and BOS-1 firmware (PR #189, open at 681375a), with no Rev H firmware; turnout node firmware (none); old drafts on main for the elevator, the fridge, an RFID reader and the dropped track lift (firmware/elevator_controller, fridge_controller, rfid_reader, lift_controller) | As listed | Each board must reach its own safe state when the Pi falls silent (D-545 (2)). No turnout node firmware exists. The old elevator and fridge drafts on main fail unsafe and the fridge draft names Wi-Fi (P5-42); the old track lift controller fails unsafe (D-435) and the track lift is dropped (D-524) |

KITT LINK on main is a read-only window with a front desk: it shows the CSB1 and hut 0 Mega traffic, the track plan, sensors, occupancy and the HALT latch; it places orders, keeps users, totals and backups, starts and stops the supervised lap and opens the Throttle window; it never opens a serial port (system-review.md:3636). It knows two links, the CSB1 and the hut 0 Mega, and cannot yet show the CAN gateway, the Rev H links, BOS-1, any lined latch, any district state or any e-stop (system-review.md:3638; P5-504, P5-506, P5-507). Nine Phase 2 KITT LINK safety fixes are not on main and must land before the Throttle is armed or any live run starts (P5-503; Q-197 PQ-503).

Cirkitt on main reads the pre-fault single-CSB1 test track and cannot check any part of the decided test oval; its D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (system-review.md:3643; P5-511, P5-512). The open Cirkitt PR stack is managed under D-537. PR #92 (DCC packets on the scope) merged as 01e24ed at 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570) and changes no check verdict on the real files (system-review.md:3643). The Cirkitt SAFETY fixes S58, S59 and S61 are open as #242 (head 388ef24), #244 (08a9ec9) and #250 (0425bd6) on GitHub at 21:14 UTC (14:14 Vancouver, UTC-7); together they add five CANNOT CHECK rows that name missing facts (system-review.md:3643). Ron's review records each as ready at that head (handoff/ron.md:105, :107, :135) and each waits for the owner's approval. meta/prs was not readable for this section, so its state is UNVERIFIED here (D-379). Q-192 (SAFETY, open) asks whether #250 refuses or only flags a check setting looser than its recommended range; it is set out in B.5.5.

The repository layout, for orientation: services/ (Pi programs), kitt/ (command station sketch, layouts, locos, routes), firmware/ (board firmware), hardware/ (parts, wiring files, bills of materials, 3D models), docs/ (design and safety documents), tests/, webapp/ and deploy/. Section B explains each part, how they talk and how to run and test them.

#### A.4.5 Every component not yet defined (D-525)

The register items with status NOT DEFINED are listed here in one place, as D-525 asks.

| # | SA | Component | Group | What must be defined | Basis |
|---|---|---|---|---|---|
| 1 | SA-04 | CSB1 DC supplies (floating) | Command and track power | Model, voltage (14 to 16 V advised) and rating not chosen | P-13; P5-19; PA-2 |
| 2 | SA-07 | Booster trip latch and restore | Command and track power | Nothing latches, reports or restores a booster trip | D-441; P5-110; PQ-104 on Q-164 |
| 3 | SA-08 | District presence detectors (CSB1 side) | Command and track power | 6N137 per district required; no 5 V source; not on any BOM | D-440; P-14; P5-32 |
| 4 | SA-09 | PROG changeover switch | Command and track power | Part, DC rating, break-before-make | P5-413; U-417 |
| 5 | SA-19 | Servo supply and keep-alive switch | Turnout nodes and other node boards | 2N7000 cannot switch the servo; no servo regulator chosen | PA-3; J-1, J-5; Q-187 (JQ-2) |
| 6 | SA-20 | Brown-out protection | Turnout nodes and other node boards | Method not chosen | J-2; JQ-3 on Q-187 |
| 7 | SA-32 | Full-size readers and reader nodes | Detection and RFID | Count 5 to 20 in phase 1; board and position | PQ-112 on Q-167 (D-547); JQ-10 |
| 8 | SA-34 | Stop-beam path to a CSB1 input | Detection and RFID | 6 to 8 inputs against about 5 free pins; no isolation | P5-301; BC-301; PQ-305 on Q-193 |
| 9 | SA-35 | Block lights 2 to 4 data at full size | Detection and RFID | Pi cannot send on the CAN chain (D-400 (2)) | P5-420; PQ-408 on Q-195 |
| 10 | SA-36 | Car-present check at the elevator top | Detection and RFID | Input only with the JP3 change or another board | P5-302; BC-304; PQ-303 on Q-193 |
| 11 | SA-38 | BOS-1 board v1 (design approved, D-311) | Stations and machines | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 |
| 12 | SA-43 | Glacier Station second board | Stations and machines | 8 inputs needed on a 5-input board; tower holds one | PA-28; BC-310; P5-309 |
| 13 | SA-45 | Wall lift hold and hand-clear sensor | Stations and machines | Brake or self-locking stage; S6 fails clear | P5-303; PQ-304 on Q-193; I-15 |
| 14 | SA-46 | Wellness room hatches 1 and 2 | Stations and machines | Command path, power-loss state, board | D-502 (R-wall-hatch); P-47 |
| 15 | SA-47 | Loading cut-out relay and its drive (D-506) | Stations and machines | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) | D-506; P-48, L-67, L-94, PA-8; BC-306 |
| 16 | SA-49 | Can retention on the car | Stations and machines | Not designed | P5-302 |
| 17 | SA-50 | L22 derailment catch | Stations and machines | Required over desks, kitchen island, lounge, pool table; design open | D-531, D-532; study rule L22 |
| 18 | SA-56 | Full-size machine links (H2 or station bus) | Pi and its links | Stations 7.7 to 10.9 m from E1 | PA-16; PAQ-6 on Q-184 |
| 19 | SA-57 | BOS-1 by CAN or Cat cable | Pi and its links | Station bus not chosen | D-501 (3); PQ-114 (after Phase 5) |
| 20 | SA-60 | Link spec per machine and BOS-1 | Pi and its links | None written | D-545 (2) requires them |
| 21 | SA-61 | Camera stream from the train | Pi and its links | Implies a radio link; no decision covers it | P5-111 |
| 22 | SA-65 | Enclosure heat and ventilation | Enclosures | Not designed | FSL:393-394; FS:663-664 |
| 23 | SA-67 | Rev H 24 V supplies, one per board | Power supplies | Rating follows the motor current, not chosen | P-37; D-426, D-427 |
| 24 | SA-68 | BOS-1 5 V supply | Power supplies | Model not recorded | P-41 |
| 25 | SA-70 | Switched power bar | Power supplies | Not chosen | P-52 |
| 26 | SA-71 | Receptacles at enclosure and stations | Power supplies | From the panel schedule and the electrician | P5-415, P5-419; D-542 |
| 27 | SA-72 | UPS for the Pi (optional) | Power supplies | Not chosen | FSL:353-354 |
| 28 | SA-75 | Master stop latch method | E-stops and stops | Does not latch as drawn | PA-1; PAQ-1 on Q-181 |
| 29 | SA-78 | Latching track power stop | E-stops and stops | Decided; design open | D-441; PA-1, P5-2 |
| 30 | SA-81 | Brake, spring or counterweight per machine | E-stops and stops | Only riley316's plate study exists | D-540; PA-4 |
| 31 | SA-82 | Welded-contact detection on relays | E-stops and stops | Force-guided relay or read-back; UNVERIFIED | BC-306, BC-307; U-308 |
| 32 | SA-85 | EX-RAIL leg routes and booster script | Software | Not written | BDR:144-151; P5-110 |
| 33 | SA-88 | Pi owners for station and BOS-1 links | Software | None exist | P5-102; D-545 |
| 34 | SA-89 | Turnout node firmware | Software | None on main | item J; D-395, D-409 |
| 35 | SA-91 | Fridge, unloader, wall lift firmware | Software | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe | P5-42 |
| 36 | SA-97 | Cable route into the wellness room | Stations and machines | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) | PA-38; PAQ-8 on Q-184 |
| 37 | SA-98 | Fridge 120 V relay box | Power supplies | Not chosen; GFCI and outlet open | P-44; PA-37; Q-129 |
| 38 | SA-99 | Web ordering app | Software | Not designed; must meet D-553 (4): no service on the Pi accepts network connections | D-501 (1) (later) |

Parts not yet chosen inside items that are DECIDED or PROPOSED (the decision fixes the item; the part is open):

1. USB hub H1 model, 7 ports or more, self-powered (SA-54; PA-15).
2. USB-to-serial adapter model with a serial number (SA-55; D-545).
3. Fridge unit and refrigerant (SA-39; P-44, PA-12, PA-37); the 120 V relay box is SA-98.
4. The siding node that reads the stop beams (SA-33; D-517 DR3 (a)).
5. Point contact microswitch part number and mounting (SA-21; D-567).
6. Real-time clock module per node (SA-25; D-555).
7. E-stop heads and their contacts (SA-73; PA-30, P5-414).
8. Station relays, de-energised for stop (SA-76; PA-30).
9. Node 12 V supplies, count and position (SA-18; Q-187, Q-195 PQ-406).
10. Huts sized for the item J node (SA-26; P5-412), bought after all phases (D-246).
11. The NEMA 17 motors on hand: model, rated current and coil pairing unknown (P-38).
12. The reversing district's equipment, if the bench race fails and a separate auto-reverser board is needed (SA-06; U-404).

#### A.4.6 Open questions on the components

Short form. The full entries, with how each option works, its pros, cons and effect on the rest of the design, are in the register (E.1); E.2 gives one line per item.

| Card | Question | Options (short) | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-162 PQ-118 (SAFETY) | Wired keyboard and mouse at the Pi, Pi Bluetooth off | (a) wired, Bluetooth off; or a wireless set | (a): the keyboard gives the lap's ON and GO; a wireless set works out of sight of the track and can be paired by mistake; a wired set costs about $20 to $30 CAD (D-544 (4)) | Yes: Wi-Fi client only, no SSH (D-544); radios off on every layout board, no screen sharing and no network listener on the Pi (D-553 (1), (3), (4)) |
| Q-163 PQ-103, PQ-115 (SAFETY) | Which way for "lined", and how block occupancy reaches EX-RAIL | PQ-103 (A), (B) route c, (C); PQ-115 (a) and others | PQ-103 (A) now, (B) re-studied later; PQ-115 (a) | No |
| Q-164 (SAFETY) | How districts are fed, proven live, stopped and restored (PQ-104, PQ-111, PQ-116, PQ-117, PQ-123) | Per part | PQ-104 (b) after a bench check; PQ-111: the card advised (a) if the shield passes, and the current advice after the physical audit is PAQ-2 (b) for the test oval (D.2.3); PQ-116 (a), PQ-117 (b), PQ-123 (a) | No |
| Q-165 (SAFETY) | IR emitters, readers and lamps on each turnout Mega (PQ-108, PQ-110, PQ-121, KQ-1) | Per part | PQ-108 (a); PQ-110: the card advised (c) if the loop budget holds, and the current advice after item J and the physical audit is (a), readers on Serial1 to Serial3 (D.2.6); PQ-121 (a), KQ-1 (a) (TBD62083APG, not MAX7219) | No |
| Q-166 PQ-120 (MAJOR) | Signal heads that lead into another district can show proceed when the district ahead is dead | (a) a second DCC-presence input per node; (b) place district gaps so no head leads across a boundary; (c) no change | (b) where the gaps allow, otherwise (a) | Yes: PQ-109 (D-548) and PQ-119 (D-555) decided. The owner asked whether the signal heads are real or physical (D-555). The card's text answers it: the heads are physical model signals beside the track, driven by the turnout node; trains do not obey them, people do (Q-166 card, updated 07:57 UTC (00:57 Vancouver, UTC-7)). The fuller answer in elaborations/Q-166 was not read for this section (UNVERIFIED) |
| Q-167 PQ-112 (MAJOR) | Full-layout readers: reader controllers on CAN, or readers on the nearest turnout node | (a) reader nodes on CAN; (b) nearest turnout node | (a) | Yes: RFID bench lot first (D-547); PQ-114 after Phase 5 |
| Q-180 (SAFETY, urgent) | Rev H J5 and J3 are the same connector part (PA-6) | (a) change J5 if the order can still change; (b) keep the boards and control the leads; (c) as (b) plus the station hub behind one more isolator | (a) if the order can still change, otherwise (c) | No (D-551) |
| Q-181 (SAFETY) | How the track power stop latches; as drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1) | (a) latching relay with a DC contact in each CSB1 J201 lead, manual reset, VBUS-open USB lead, KITT firmware build with no retry after overload; (b) as (a) with stock firmware; (c) cut the rail feeds instead | (a) (PAQ-1, system-review.md:1800) | No |
| Q-183 (MAJOR) | RailSync source, turnout readers, Mega or Nano, per turnout or per pair | PAQ-2, PAQ-3, PAQ-4; JQ-17, JQ-18 | RailSync (b) for the oval; readers (a); controller (a), one Mega per turnout (JQ-17 (a), JQ-18 (a)) | No. D-539 asks this report for the Nano against Mega evaluation (requirements and cost) and for one controller per turnout against one per pair, each with its D-527 check. Item J sets these out as JQ-17 (Mega; Nano R4, about $17 CAD less per node, 21 of 21 pins, libraries UNVERIFIED; classic Nano with reader nodes, about +$379 CAD on the oval) and JQ-18 (one per pair saves about $120 CAD on the oval and $255 to $300 CAD at full size, estimates, but reverses D-387 (SAFETY) and does not fit as drawn) (system-review.md:2534-2550). D-408 stays the working assumption |
| Q-184 (MAJOR) | Full-size machine links and the cable route into the wellness room | Links (a) hub H2 and repeater, (b) enclosure in the pool table room, (c) station bus; wellness (a) through the hatch frames, (b) a sealed sleeve, (c) no device inside | Decide the enclosure first; links (a) for the first runs and (c) long term; wellness (a) | No |
| Q-187 (SAFETY) | Turnout node supply, servo and brown-out (JQ-1 to JQ-3) | Per part | JQ-1 (b) unless the measured worst case is under about 48 W; JQ-2 (a); JQ-3 (a) | No |
| Q-189 (MAJOR) | Readers and the CAN link on the turnout nodes (six parts) | Per part | (a) on all six | No |

Q-170 (screen and enclosure positions), Q-190, Q-194 and Q-195 are in A.5.8. Q-193, Q-196 and Q-197 are in A.2.7. Q-192 (SAFETY, Cirkitt check settings, #250) is in B.5.5. The power and communication options are set out with their pros, cons and effects in C.3 (power) and D.2 (communications). Every open card is in the register, E.1, and in the one-line summary, E.2.

### A.5 The full-size layout and the build order

#### A.5.1 The route

The study's working drawing is the combined route, revision 2 (review/full-size-layout-study-2026-12-22.md section 6.3b; D-528). The owner has not confirmed the route as a whole (D-531 (3); Q-175, A.3.5); D-554 settled the reversing section, the W2 opening, the 14-turnout maximum and the kitchen and wellness room part first. The route joins the inner loop of candidate C2, the wellness room route and the pool table room stations to an oval drawn like the owner's sketch:

- a north straight running east to the east wall, over the south desk row of the workstation pods between grids 2 and 5, which the owner allows on the straight section with the L22 catch (D-531);
- an east leg about 1.4 ft inside the east wall, with the loading and unloading sidings on its room side in the pool table room;
- a south leg west through a new opening in the kitchen wall W2 (accepted, D-554 (2)) to the arrival leg, and an inner west leg on the kitchen side of W2;
- the arrival leg, the sketch's south straight and a U-turn at the west end;
- the wellness room route, which leaves the north straight, passes through hatch 1 and the wellness room and hatch 2, and joins the east leg. Its junction faces westbound, so the route is a reversing section with an auto-reverser (D-554 (1)).

About 255 ft of main, about 35 ft of passing sidings, and 14 turnouts at maximum build-out: six junctions (T-A, T-W, T-L, T-E, T-S, T-J), two for the loading siding, two for the unloading siding and four for two passing sidings (study 6.3b). Figure: review/full-size-layout-study/fig8-combined.svg. The study's other candidates (S, the sketch shifted off the desks; C1; C2; C3) stay in the study as options for this report, compared in study section 6.4a.

The stations stand in the pool table room: loading (fridge and elevator) on the east leg, and unloading (Glacier Station, the #173 wall lift, the pickup and BOS-1) beside it. With the main about 1.4 ft from the east wall, the stations stand on the room side of their sidings or reach across the main; the station designs (#172, #173) set which (study 6.3b; P5-309).

#### A.5.2 What changes from the test oval

| Item | Test oval | Phase 1 (kitchen and wellness room) | Full build-out |
|---|---|---|---|
| Main track | 4 ft by 8 ft oval | About 121 ft | About 255 ft, plus about 35 ft of passing sidings |
| Turnouts | 4 | 6, or 8 with T-W and T-S laid (Q-190, open) | 14 maximum |
| Reversing sections | None | 1 (wellness route) | 1 |
| Power districts | 3 plus PROG | 3 (PD-1, PD-2, PD-3) | 5 |
| CSB1 boards | 2 | 2 | 3 |
| Blocks and BD20 | 6 | 10 | 20 |
| RFID readers | 12 | 5 to 20 | 10 to 40 |
| CAN nodes in all | 4 | 8 to 11 | 17 to 22 |
| CAN chain, installed | 5 to 7 m | About 28 m | About 64 to 71 m |
| 12 V node load, worst case | About 58.7 W | About 99 to 133 W | About 221 to 247 W |
| E-stops | None required by main CLAUDE.md:56-57; Ron reads D-441 and D-509 as applying on the oval (P5-502), to confirm with the owner; today the only stop independent of the Pi is a hand on the track power cut | ES1 to ES5 and the master | ES1 to ES7 or more and the master |
| GFCI | Not required before first power | Required | Required |
| Pi to machines | Within about 2 m | 7.7 to 10.9 m by route | Same |
| Supervision | One person | Two people, e-stop access, announced live tests | Same |

Source: system-review.md:3051-3074 (step 4, "What changes from the test oval"), with its bases.

#### A.5.3 Phase 1 first

The owner set the kitchen and wellness room part as the first build and 14 turnouts as the maximum (D-554 (3), decisions.md:351). Phase 1 is the inner loop (about 76 ft) and the wellness route (about 46 ft), about 121 ft of main, with the loading and unloading sidings, both stations, both hatches and ES1 to ES5 with the master e-stop. No track passes over desks in phase 1 (study 6.3c). Figure: review/full-size-layout-study/fig9-phase1.svg; phase 1 wiring with the reversing section: review/phase5-steps-3-5/step4-phase1-wiring.svg.

Open question, Q-190 (MAJOR): lay 6 turnouts or 8 in phase 1.

- (a) 6 turnouts: T-L, T-E and the four station siding turnouts. T-W and T-S, where the later main joins the inner loop, are added later by cutting into soldered track. With 6, three phase 1 BD20s have no reading node and a monitor node M-PD1 is needed (system-review.md:3152).
- (b) 8 turnouts: T-W and T-S laid now, held fixed in one position with the frog isolated and dead until each has its own node (D-387), so they cannot be thrown and cannot feed a short. Adds two turnouts now; their nodes can wait.
- Ron's advice: (b), because cutting two turnouts into a laid, soldered loop later is more work and more risk than laying them now.
- State: the owner's dashboard row at 20:14:24 UTC (13:14 Vancouver, UTC-7) chose (b); the owner then typed "actually, wait until the stakeholder report" in another session, and confirmed "Wait for the report" at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568, decisions.md:365). The card is open, with (b) as the partial lean. Phase 5 step 4 keeps both cases.

The order of the later stages is not recorded: stage A (north straight west of T-W, T-A, the north passing siding, the U-turn) and stage B (the arrival leg, the W2 opening, T-J, the south straight and the south passing siding). Stage B depends on the W2 opening, settled at the design stage (D-554 (2); system-review.md:3076-3084).

#### A.5.4 Power districts

The test oval's arrangement scales to five power districts, each gapped in both rails, each fed by one unbranched 14 AWG bus with every DCC tap at its far end (D-412; P5-403). This is a first-pass proposal from Phase 5 step 4 (system-review.md:3086-3109). Figure: review/phase5-steps-3-5/step4-districts-and-buses.svg.

| District | CSB1 output | Extent | Phase |
|---|---|---|---|
| PD-1 | Booster 1, output A | Inner loop except the station segment | 1 |
| PD-2 | Command station, output B, in MAIN_AUTO (reverses itself) | Wellness route between gaps G1 and G2, about 34 ft | 1 |
| PD-3 | Booster 1, output B | East leg station segment, both station sidings, the D-506 cut-out | 1 |
| PD-4 | Booster 2, output A | North straight west of T-W, T-A, north passing siding, U-turn | A |
| PD-5 | Booster 2, output B | Arrival leg, south straight, south passing siding, south leg west of T-S | B |
| RailSync | Command station, output A (never auto-reversing) | Feed to every booster inside the enclosure | 1 |

In this plan every turnout block is on a booster output, which departs from D-567 JQ-8 (a) at full size (point 1).

Points from step 4 that bear on the whole plan:

1. Every turnout is on a booster output. Under J-7 no turnout block is powered in a booster district until the booster trip is latched, reported and restored (P5-110), because the DRV8874 retries a frog short every 2 ms. The P5-110 fix is a gate before any turnout block is powered (P5-406). D-567 (JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7)) puts the test oval's turnout blocks on the command station's main district. At full size this can be followed for at most one district (PD-1 or PD-3 on the command station, and only with PAQ-2 (b) at the P5-127 cost); every other turnout stays on a booster output behind the P5-110 gate (system-review.md:3037, :3108). The owner is asked to accept this departure or choose another district plan (A.5.8).
2. A CSB1 output can reverse its own polarity in CommandStation-EX 5.6.6 (MAIN_AUTO), but the whole output inverts, the firmware boots that output as PROG, and the reversal must beat the neighbouring district's 5 ms trip. A bench gate comes before any train enters the wellness route (P5-401, P5-402; Q-194 PQ-401).
3. The reversing section has no turnout node, so nothing proves PD-2 live; a dead PD-2 reads clear with a train standing in a hatch opening. A monitor node at the far end of its unbranched bus is proposed (P5-403; Q-194 PQ-403).
4. The section is about 34 ft (10.4 m) between gaps. No train length is recorded, so whether every train fits is UNVERIFIED (P5-404); the position of gap G1 under the north duct band is UNVERIFIED (U-422).
5. Phase 1 uses all four outputs of two CSB1 boards; full build-out uses all six of three. Growth beyond that (D-501) needs a fourth CSB1 or an 8874 shield (P5-406; Q-195 PQ-402).
6. Cable lengths fit every bus except USB to the stations: CAN about 28 m in phase 1 and 64 to 71 m at full build-out against 168 m or more allowed; district buses 12 to 31 m on 14 AWG; USB to the stations 7.7 to 10.9 m against one 5 m segment (system-review.md:3200-3218; Q-184).

#### A.5.5 Build order

Proposed by Phase 5 step 4 within D-554 (system-review.md:3240-3252):

1. Gates before anything is ordered for the full layout: this report and the owner's answers on it (D-550); joe-braun-FLOW's site material and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish answered before any hanger is drilled (D-546 (1)); the written calculation for hangers, bracing and station frames per study 4.6, reviewed by a second engineer (D-552); the test oval's bench checks and first power-on under D-451 (D-395); Q-190; the P5-110 fix designed; the boot-mode and mode-lock change in the KITT build (P5-401); the RFID bench lot (D-547).
2. Phase 1 structure: hangers and shelves for the inner loop and the wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor, both hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and the station relays (D-509, D-518, PA-30).
4. Phase 1 track: the inner loop with T-W and T-S laid fixed and dead (Q-190 advice); the PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20s; unpowered meter checks per turnout, then the laid Electrofrogs modified (J-3, J-26; D-567 JQ-7 (a)). The turnout blocks are on booster outputs, a departure from D-567 JQ-8 (a) to be accepted by the owner (A.5.4 point 1). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes and M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; temporary boxes as on the oval (D-456) until huts are allowed (D-246).
6. Phase 1 commissioning, with two people and e-stop access (docs/SAFETY.md:61-62): the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back; coin test per block; bus break test per district; shared booster supply test; the reversal bench gate with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after Q-194 PQ-405.
8. Stage B (PD-5, the W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

The first-pass bill of quantities for phase 1 and full build-out is at system-review.md:3254-3297. Nothing is to be bought from it (D-215, D-246).

#### A.5.6 What joe-braun-FLOW's site material must settle

joe-braun-FLOW's site material had not arrived when step 4 was written; items that depend on it are marked PENDING SITE there (system-review.md:3027). The site sheet is review/full-size-layout-study/site-visit-sheet.pdf (items M1 to M15 and P1 to P14), with the list in study section 10.

| Must settle | Site items | What waits on it |
|---|---|---|
| Heights: beam and duct band soffits, coffer ceiling, rail at about 2.30 m, hatch 1 under the grid 8 beam (220 mm needed) | M1 to M7, M14; study item 19 | Rail height; hatch 1 fit (PA-35); hut height; gap G1 under or beside the north duct band; the south straight against the south duct band; the #173 check for 2.30 m |
| Structure: beam positions against walls W1 and W2, coffers lined or open, coffer finish (photograph only), north windows and the grid 8 pier | M1 to M3, M8, P6, P11 | Hanger points, so hut, node and feeder positions; the D-552 calculation inputs |
| Sprinkler heads in every bay and under both duct bands; the base-building sprinkler drawing | M15, P4, P5; D-546 | Track, hanger and hut positions (L14); duct band crossings; cable raceway route |
| Walls: demising wall and corridor wall construction, door DE01 | M9, M10, P7, P8 | Station frames; ES1, ES2, ES4 mounting; enclosure option E2 |
| Floor: walkerduct covers in the station area | P12 | Station frame anchors |
| Routes and lengths: overall dimensions, a video along the planned track, the west wall doors and dampers | M11, M12, P1 to P3, P10, P14 | Every length in the bus table and the bill of quantities |
| Exit signs, emergency lights, pendants, existing conduit | M13, P9, P13 | Raceway route; L9 checks at T-J and the arrival leg |

What the site material cannot settle (system-review.md:3313-3317):

1. The receptacles. The new receptacles are on drawing E3.0 only; the KITT circuit's breaker, whether any receptacle is GFCI, and any receptacle at the enclosure come from the panel schedule and the electrician (P5-419).
2. The cable route into the wellness room, which is a design item (PAQ-8, Q-184).
3. The hazardous materials question on the sprayed coffer finish. The site sheet asks for photographs only and says not to touch, scrape or drill it (items M3 and P11). No hanger is drilled into a coffer or beam before it is answered (Q-173 question 10).

#### A.5.7 Flexibility for future expansion (D-569)

D-569 asks every proposal and recommendation to be checked for how easily the full layout can grow beyond the 14-turnout build-out: spare outputs, inputs, bus length and node headroom, supply margin, enclosure space, routes that extend at the far end. The revision pass over every recommendation is still to be done (handoff/ron.md:107). Facts already on record that bear on it:

| Item | Headroom at full build-out | Source |
|---|---|---|
| CAN chain | About 64 to 71 m installed against 168 to 198 m allowed for 17 to 22 nodes | system-review.md:3206 |
| CSB1 outputs | All six outputs of three boards used. Growth under PQ-402 (a): a fourth CSB1 with its own supply and master relay contact. Under (b): 8874 shields give four districts per board, with one more supply per shield; header access, jack rating and BOOST on tracks C and D are UNVERIFIED. Under (c): one commercial booster with per-district breakers, but the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407) | P5-406; Q-195 PQ-402 (system-review.md:3470-3477) |
| CSB1 header inputs | About 5 free without the 8874 shield, none with it, against 6 to 8 wanted for stop beams and holds | BC-301, P5-301 |
| Rev H boards | 7 needed for the chain (unloader 2, hatches 2) of the 10 approved | BC-310; D-530 |
| Pi USB | 9 to 12 USB devices for four Pi ports; a hub of 7 ports or more is required | PA-15 |
| Node supplies | Two worst-case nodes per GST60A12 on a shared run beyond about 15 m: 4 supplies (5 with hut fans) for 8 to 11 nodes in phase 1, 7 (8 to 9 with fans) for 17 to 22 at full build-out. Growth under PQ-406 (a) adds supplies in the enclosure (space and heat, SA-65); under (b) it needs receptacles near the new node groups (D-542) | system-review.md:3043, :3188; Q-195 PQ-406 |
| North passing siding | Ron's advice PQ-405 (b) deletes the siding (12 turnouts, two fewer nodes), which removes a passing place. The options that keep it: (a) move both turnouts to open floor, at the cost of redrawing the U-turn and the PD-4 block plan, with the U-turn moving over or against pod 1 (geometry UNVERIFIED, U-425); or (c) keep them over the desks and amend L11, at the cost of maintenance at height over furniture with the desks cleared and a platform ladder, logged, and a conflict between node access and the L22 catch. Both keep the two turnouts and two nodes of D-554's 14. No dollar cost is estimated in the sources | D-569; Q-194 PQ-405 (system-review.md:3510-3524) |

#### A.5.8 Open questions on the full-size layout

Short form. The full entries, with how each option works, its pros, cons and effect on the rest of the design, are in the register (E.1); E.2 gives one line per item.

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-190 (MAJOR) | Phase 1: 6 turnouts or 8 | (a) 6; (b) 8 with T-W and T-S fixed and dead | (b) | Owner's row chose (b), then deferred to this report (D-568) |
| Q-194 PQ-401 (SAFETY) | How the wellness route reverses | (a) command station output B in MAIN_AUTO, bench-gated; (b) a booster output in BOOST_AUTO; (c) a separate auto-reverser board | (a), with (c) as the fallback if the bench race fails | No |
| Q-194 PQ-403 (SAFETY) | Proving the wellness district live | (a) monitor node on CAN at the far end of one unbranched bus; (b) a detector at the command station; (c) both | (a) | No |
| Q-194 PQ-404 (SAFETY) | Does the master e-stop also drop the 12 V node supplies | (a) nodes stay powered; (b) nodes off too | (a) | No |
| Q-194 PQ-405 (SAFETY) | The north passing siding's turnouts over the desks (L11) | (a) move them to open floor (geometry UNVERIFIED); (b) delete the siding; (c) keep them and amend L11 | (b), unless a scale drawing shows (a) fits. Under D-569, (a) and (c) keep the passing place; their costs are in A.5.7 | No |
| Q-195 PQ-402 (MAJOR) | Boosters at full size | (a) CSB1 boards, one per two districts; (b) 8874 shields on booster CSB1s; (c) a commercial booster above 5 A | (a) | No |
| Q-195 PQ-406 (MAJOR) | Where the 12 V node supplies sit | (a) central at the enclosure with 14 AWG zone runs; (b) at receptacles near node groups | (a) | No |
| Q-195 PQ-407 (MAJOR) | The test oval's boards when phase 1 is built | (a) keep the oval as the bench and buy new boards; (b) move the oval's boards after its tests pass | (a) for the CSB1 boards | No |
| Q-195 PQ-408 (MAJOR) | Block lights 2 to 4 at full size | (a) DCC accessory commands decoded by each node; (b) light controllers on USB; (c) the Pi transmits on CAN for lights only; (d) lights 1 and 5 only | (a) | No |
| Q-170 (MAJOR) | KITT LINK screen and control enclosure positions | Screen T1 to T4; enclosure E1 to E3 (study 6.7) | TV on the W2 west face (T1) and enclosure in the print area (E1), subject to D-527 | Yes: two more locations each and the effects were asked for (D-543); they are in study 6.7 |
| Q-184 (MAJOR) | Full-size machine links; cable route into the wellness room | See A.4.6 | See A.4.6 | No |
| No card yet (raised by this report) | D-567 JQ-8 (a) puts turnout blocks on the command station's main district; the full-size plan can follow it for at most one district | (a) accept the departure: turnouts on booster outputs behind the P5-110 gate; (b) move PD-1 or PD-3 to the command station with PAQ-2 (b), at the P5-127 cost, the rest on boosters; (c) another district plan | None given yet | No |

Q-169, Q-173 and Q-175 (route scope, building questions, the combined route) are in A.3.5.

## B. The software: KITT LINK, Cirkitt and the KITT codebase (D-564)

**Basis.** `main` at `01e24ed`, the merge of PR #92, merged at 20:46:39 UTC (13:46 Vancouver, UTC-7; D-570), read from a read-only copy of the tree. The previous `main`, `8f52c19` (08:29 UTC, 01:29 Vancouver; D-562), is the commit Phase 5 step 5 ran its checks on; #92 added `cirkitt_dcc.py` and its tests and changed only Cirkitt's scope view, its tab and two documents, so step 5's results on `8f52c19` still describe the checks on `01e24ed` (step 5's #92 row: "Same as main", `system-review.md:3807`). Decisions read to D-571. Coordination branch at `acac136`. GitHub pull request (PR) states read at 21:05 UTC (14:05 Vancouver, UTC-7). Phase 5 step 5, "KITT LINK as the tool" (`system-review.md:3618-4075`), is the main source for KITT LINK and Cirkitt; its findings are P5-501 to P5-514. Nothing was run on a Pi and nothing was powered: the power ban stands (D-215 as amended by D-451). Code was read, not run, except where a run is cited (the Cirkitt runs in B.5 were made by step 5 on Windows with stub modules).

**Who this is for.** Mechanical and electrical engineers who can read code but have not worked on industry software (D-564). Each software term is defined where the text needs it and once in the glossary at the end of this report. File references are given as `path:line` on `main` at `01e24ed` unless another place is named.

**Future expansion (D-569).** The owner asked that every proposal and every piece of Ron's advice in the report be checked for how easily the full-size layout can grow (more track, turnouts, districts, stations and BOS units, D-501 (2)). Each open card in this section has an "Effect on future expansion" line that says whether the advice changes.

**Use in the O&M manual.** D-564 asks for parts of this section to be reusable in the train's operation and maintenance (O&M) manual, one manual for the test oval and the full-size layout (Ron's reading, to confirm with the owner). Each chapter below is marked:
- **O&M: shared** for text that applies to both layouts as written;
- **O&M: shared, update at full size** for text that is true today for the test oval and needs a full-size section later;
- **Report only** for status, open PRs and open questions, which go out of date.

The repository already has a test oval O&M folder, `docs/om/` (products, installation, commissioning, maintenance, full layout, the 2026-12-15 incident; `docs/om/README.md:1-21`). The software chapters here would sit beside those pages. Its full-layout notes describe "a loop of about 100 ft" (`docs/om/README.md:4-5`), which predates D-523 (about 237 ft of main); they need updating when the shared O&M is written.

### B.1 The software in brief

**O&M: shared.**

1. KITT's software is one Git repository, `Kokanee-Integrated-Transport-Team/KITT`. Its branch `main` is the version to be installed on the replacement Pi (approved, D-401, not yet in service); the Pi used before the fault was lost (`CLAUDE.md:110-112`). Most of it is Python that runs on a Raspberry Pi 5; two sketches run on boards: the EX-RAIL sketch on the EX-CSB1 command station and the `kitt_mega` sketch on the hut 0 Arduino Mega (B.2).
2. The EX-CSB1 is the only authority for track power and train motion (D-001; `CLAUDE.md:18-21`). Pi programs decide whether an action is allowed and send commands through one program per serial port. Nothing on the Pi is a stop for people: every stop that protects people must work with the Pi off (D-509; `CLAUDE.md:75`). None of those stops is built yet (B.3.4).
3. KITT LINK is the program the operator looks at. On `main` it is a window that shows what the boards say, places beer orders, keeps users and totals, and starts and stops the supervised lap. It never opens a serial port, and it is labelled "NOT A SAFETY DEVICE" (`services/pi_services/link_monitor.py:70`). Every remote session is view only (D-497) (B.4).
4. Cirkitt is the wiring design and check tool inside KITT LINK and on the command line. Its results are advice only (D-229). Today it reads the pre-fault single-CSB1 test track, so it cannot check the decided test oval (P5-511) or the physical connection checks of D-527 (P5-512) (B.5).
5. Every change to `main` goes through a PR, automatic tests, Ron's review, the owner's approval of the exact commit, and a merge queue that tests the change against the newest `main` (B.6). The latest change, PR #92, merged this way at 20:46:39 UTC (D-565, D-570).
6. Several programs that operation depends on are not built: the nine Phase 2 KITT LINK safety fixes (P5-503), turnout-aware occupancy (D-567 JQ-5 (a)), the operator's written day and the last-known snapshot (P5-505), the views of the new links (P5-506, P5-507), the CAN reader, the machine link owners and the standing CSB1 writer (B.8).

### B.2 Map of the repository

**O&M: shared** (the folder roles); **Report only** (the counts).

Figure B1 shows the repository's top folders.

![Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs](fig/B1-repository-map.svg)

*Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs. File: fig/B1-repository-map.svg.*

A repository is a folder tree under version control: every change is recorded as a commit with an author, a time and a message, and can be traced and reversed. A branch is a named line of commits. `main` is the branch that is to be installed on the replacement Pi. Ron's records live on a separate branch, `coordination`, which shares no history with `main` and is never merged into it (`CLAUDE.md`, "Working alongside other sessions").

| Folder on `main` | What it contains | Where it runs | O&M use |
|---|---|---|---|
| `services/pi_services/` | Every Pi program: KITT LINK (22 `link_*.py` modules, including `link_monitor.py` and `link_monitor_gui.py`; `kitt_admin.py`, `remote_session.py`); the serial port owners and runs (`dccex_serial.py`, `mega_feed.py`, `supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py`, `lap_scheduler.py`, `prog_reader.py`); occupancy and planning, all dry run (`occupancy.py`, `link_occupancy.py`, `right_of_way.py`, `dispatcher.py`, `dispatch_map.py`, `table_routing.py`); the Throttle window, dry run (`throttle_gui.py`, `throttle_modes.py`, `throttle_auth.py`, `admin_token.py`); orders and records (`beer_orders.py`, `kitt_users.py`, `kitt_backup.py`, `kitt_mute.py`, `kitt_inventory.py`); light logic (`block_lights.py`, `beer_signal.py`, `power_lamp.py`, `pi_temp_bar.py`, `epicac.py`); Cirkitt (17 `cirkitt_*.py` modules); scaffolds (`train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py`, `display_dashboard.py`) | Raspberry Pi, Python 3.11, standard library only (`CLAUDE.md`, "Code rules") | Program list and start-up |
| `services/orders/`, `services/utils/`, `services/dispatch/` | An order service scaffold (SQLite); `kitt_time.py` (every recorded time in UTC, D-358); MQTT topic names; an example dispatch map | Pi | Time convention |
| `kitt/` | `ex-csb1/myAutomation.ino` and `myConfig.h`, the EX-RAIL sketch for the command station; `layouts/oval-4x8/` (test oval plan, `map.toml`, `diagram.toml`, `occupancy.toml`, signals, and a candidate sketch that is not flashed, `kitt/layouts/oval-4x8/myAutomation.ino:1-5`); loco roster; routes | The sketch runs on the EX-CSB1; the rest is configuration read on the Pi | Layout data, flashing record |
| `firmware/` | `arduino/kitt_mega/kitt_mega.ino`, the hut 0 Mega sketch (BD20 `OCC` lines, RFID `TAG` lines, track power lamp, Pi temperature bar; `firmware/arduino/kitt_mega/README.md:1-12`); bench sketches; older one-job sketches; `elevator_controller`, `fridge_controller`, `lift_controller`, `rfid_reader`, which are MicroPython placeholders in `.ino` files (`firmware/elevator_controller/elevator_controller.ino:1-5`) | Microcontroller boards | Firmware register |
| `hardware/` | `wiring/kitt-system.toml` (the one system model: devices, power and logic links), `wiring/test-track.toml` (wiring level), `wiring/inventory.toml` (every device and its stage); `parts/` (19 part files with pins, pin types and voltage limits); `bom/parts.csv` | Data, read by KITT LINK's System tab and by Cirkitt | Wiring record, parts list |
| `tests/` | 62 `test_*.py` files with about 1,950 test functions (1,954 `def test_` lines at `01e24ed`; 61 files and 1,941 lines at `8f52c19` before #92); `integration/sim_train_run.py` | Any PC and GitHub CI; never real hardware (`CLAUDE.md`, "Code rules") | How to check an installation |
| `.github/workflows/ci.yml` | One job, `tests`, on every push, PR and merge queue group | GitHub's servers | Not needed |
| `deploy/` | `install.sh`; `link-monitor/run-link-monitor.sh` (starts KITT LINK) and desktop icons; `systemd/user/kitt-mega-feed.service` (starts `mega_feed`); four system units that are placeholders (their `ExecStart` lines are comments, for example `deploy/systemd/system/kitt-orchestrator.service`); `udev/99-kitt-devices.rules`, examples only | Install files for the Pi | Installation chapter |
| `docs/` | Design and operating documents (28 pages at the top level), including `SAFETY.md`, `permission-modes.md`, `link-monitor.md`, `supervised-drive.md`, `cirkitt-designer.md`; `docs/om/` (test oval O&M pages); `docs/cirkitt/` (Cirkitt scope, accepted by D-229) | Read by people | Source text |
| `webapp/backend/data/` | Leaderboard and staff roster JSON; no server code | Read by KITT LINK's Statistics and Users & totals tabs | None |
| Root | `CLAUDE.md` (the rules every session follows), `README.md`, `CONTRIBUTING.md`, `LICENSE`, `requirements.txt` (optional extras only), `.gitignore`; `_codeql_detected_source_root`, a link left by GitHub's code scanning (CodeQL), not used by KITT | | Rules chapter |
| `services/data/` (not in git) | Users, orders, admin audit log, backups, lap logs, KITT LINK's log, `occupancy_report.json`, `occupancy_halt.json`, `roster_overrides.json` | On the Pi only; listed in `.gitignore` (`CLAUDE.md`, "Private data") | Backup and restore |

Easy to misread in the tree:
- `docs/ARCHITECTURE.md` and `firmware/README.md` describe an MQTT message bus and MicroPython station controllers. No MQTT service runs on `main`, and the files they describe are scaffolds: `services/pi_services/train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py` and `display_dashboard.py` (127 to 234 lines each) are placeholder classes that log or print what they would do; none imports a serial or network module, so they send nothing (for example `train_orchestrator.py:1-12`, "Placeholder CLI service"). The system units are placeholders. The decided design links the stations by USB serial through Rev H J5 (D-333, D-545), not MQTT. The Rev H station firmware is not on `main`; the elevator firmware in PR #189 targets Rev G and has open SAFETY findings (P5-13).
- The EX-RAIL sketch on the CSB1 is `kitt/ex-csb1/myAutomation.ino`. The file of the same name under `kitt/layouts/oval-4x8/` is a candidate and is not flashed.
- The replacement CSB1 boards are not yet flashed with the KITT configuration (D-553 (2)).

### B.3 The runtime picture

**O&M: shared, update at full size.**

Figure B2 shows the runtime picture.

![Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi](fig/B2-runtime.svg)

*Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi. File: fig/B2-runtime.svg.*

A more detailed view of KITT LINK's parts is on the coordination branch: `review/phase5-steps-3-5/step5-kitt-link-roles.svg`.

#### B.3.1 What runs where

A *process* is one running program. A *service* is a process the operating system starts and restarts by itself (here through systemd, the Pi's service manager). The table lists every process on `main` that touches the layout or its data.

| Process | Runs on | Started by | Owns | Reads | Writes or sends |
|---|---|---|---|---|---|
| KITT LINK viewer (`link_monitor --gui`) | Pi | The desktop icon (`deploy/link-monitor/run-link-monitor.sh`) | No serial port | Tap datagrams, usbmon copy of the CSB1's USB traffic, wiring and layout files, `services/data` | `occupancy_report.json`, `occupancy_halt.json`, `roster_overrides.json`, orders, its log; start, stop and MUTE requests to the lap |
| Supervised lap or drive (`lap_scheduler supervised`, with `--drive` for the drive) | Pi | A person, from a terminal or KITT LINK's Test & routes tab (developer mode) | The CSB1 port, `/dev/ttyUSB0`, while it runs (B.3.3) | Routes, the sketch, the person's typed answers | Allowlisted DCC-EX commands to the CSB1; tap datagrams; lamp letters |
| `drive_guardian.py` | Pi | The drive | The drive's port lock, passed to it | The drive's state | The stop sequence if the drive dies (`drive_guardian.py:1-10`) |
| `mega_feed` | Pi | systemd user service (`deploy/systemd/user/kitt-mega-feed.service`) | The Mega port, `/dev/ttyACM0` | The Mega's `OCC`, `TAG` and `READY` lines | Tap datagrams; only lamp letters, `?` and temperature bar letters to the Mega (`mega_feed.py:1-15`) |
| `prog_reader.py` | Pi | Its own desktop icon (`deploy/link-monitor/kitt-prog-reader.desktop`) or a person | Borrows the CSB1 port for about 1 s, only when it is free (`CLAUDE.md`, "Serial ports") | The loco address on the programming track | Nothing else |
| Throttle window (`throttle_gui.py`) | Pi | KITT LINK | Nothing | `occupancy_report.json`, the HALT and `roster_overrides.json` (D-325; `throttle_gui.py:494`) | Nothing: DRY RUN, opens no port (`throttle_gui.py:3`) |
| Block light logic (`block_lights.py`) | Pi | A person, from the command line; no service unit on `main` starts it | Nothing | `occupancy_report.json` through `link_occupancy.read_report` (`block_lights.py:24-27`, `:199`) | Prints what the block lights would show and the line it would give the Mega; "Opens no port" (`block_lights.py:298`, `:312-313`) |
| EX-RAIL sketch | EX-CSB1 command station | Power-on | Track power, DCC signal, turnouts | Commands from its port owner | DCC to the rails; status lines to the Pi |
| `kitt_mega` sketch | Hut 0 Arduino Mega 2560 | Power-on | BD20 input, RFID reader, lamps | BD20 output, RFID serial | `OCC`, `TAG`, `READY` lines to the Pi |

Planned processes, not on `main`: a CAN reader on `can0` in listen-only mode (D-400; P5-115); link owners for each Rev H machine and BOS-1, each with a written link spec (D-545; P5-102); a standing CSB1 writer that refreshes the Pi-alive expiry and the lined latches (D-441, D-400; P5-103); the delivery run service (`docs/beer-delivery-runs.md`); an armed dispatcher (safe-start step 6, P5-505).

#### B.3.2 How the programs talk

| Path | What it is | Direction and rules | Where |
|---|---|---|---|
| USB serial port | A byte stream over USB to one board (`/dev/ttyUSB0` for the CSB1, `/dev/ttyACM0` for the Mega; 115200 baud) | One owner at a time. Opening a port can reset the board, so nothing opens one casually (`CLAUDE.md`, "Serial ports") | `dccex_serial.py:218-240`; `mega_feed.py:112` |
| Tap datagram | One small JSON message per serial line, sent by the port owner to the socket `kitt-link.sock` | Port owner to KITT LINK only. The sender never waits and never fails because of it; if nobody listens the message is dropped (`link_tap.py:8-12`) | `link_tap.py` |
| usbmon | The Linux kernel's passive copy of USB traffic | Read only; lets KITT LINK see the CSB1 traffic of any program that has the port, JMRI's DecoderPro included | `link_usbmon.py` |
| Lap control socket | `kitt-lap-control.sock`: MUTE on or off, from KITT LINK to a running lap | Nothing else is read from it; the lap sends the mute function through its own allowlist (D-318; `kitt_mute.py:10-18`) | `kitt_mute.py` |
| Lamp socket | Lamp letters from the lap to `mega_feed` | One client at a time; anything else is dropped (`mega_feed.py:11-15`) | `power_lamp.py:133` |
| Signals | STOP LAP sends SIGINT, the same signal as Ctrl-C, to each running supervised lap; closing KITT LINK sends a lap in its terminal SIGHUP, which runs the stop sequence | Allowed in every mode, remote included (D-495) | `link_debug.py:138-150`; `link_monitor_gui.py:4414`; `supervised_lap.py:616` |
| Shared files | `occupancy_report.json` (rewritten at least every 2 s), `occupancy_halt.json`, `roster_overrides.json`, orders | Written by KITT LINK. `occupancy_report.json` and `occupancy_halt.json` are read by the Throttle window, and the report also by the block light logic (`block_lights.py`); `roster_overrides.json` is read by the Throttle window (D-325, which names it a configuration file of the drive side). No lap or drive module reads these files. A report older than 10 s, from another boot, or without its time stamps makes every block UNKNOWN | `link_occupancy.py:58-66`, `:122-145` |

#### B.3.3 Serial ports: one owner each

**O&M: shared.**

Only one program may have a board's serial port open. The rule exists because two writers on one port can interleave commands, and because opening a port can reset the board (`CLAUDE.md`, "Serial ports: one owner each").

| Board | Port | Normal owner | How the lock works |
|---|---|---|---|
| EX-CSB1 command station | `/dev/ttyUSB0` | The program running: a KITT lap or drive, the dispatcher (dry run on `main`), or JMRI for programming only. `prog_reader` borrows it for about 1 s only when it is free | `flock`, an advisory lock other KITT programs respect. The supervised drive and `prog_reader` also set `TIOCEXCL`, an exclusive mode that makes any other program's open fail (`dccex_serial.py:224-228`; `supervised_drive.py:1440`; `prog_reader.py:254`). The supervised lap and the dispatcher take `flock` only (`lap_scheduler.py:384-386`, `:788-791`; `dccex_serial.py:175`, `:353-354`: exclusive mode is off by default) |
| Hut 0 Arduino Mega | `/dev/ttyACM0` | `mega_feed` | `flock` (`mega_feed.py:112`) |

KITT LINK reads both links only through the owners' taps and usbmon. A new feature that needs a port it does not own must be off by default (`CLAUDE.md`, "Serial ports").

Limits of the port model (open; the first was found in the check of this section and has no finding id yet):
- During a supervised lap, a program that does not use `flock` (a browser's Web Serial, which the comment at `dccex_serial.py:226-227` names; whether JMRI DecoderPro uses `flock` is UNVERIFIED) can still open the CSB1 port, and two writers can then interleave commands. Only the supervised drive and `prog_reader` set the exclusive mode. `CLAUDE.md:86` says owners hold "`flock`, plus `TIOCEXCL` on the CSB1", which overstates the lap and dispatcher; the wording needs correcting, or the lap needs to open the port in exclusive mode (B.8).
- The kernel names `ttyUSB0` and `ttyACM0` can swap on a replug, and both CSB1 boards share one USB id. D-545 requires a fixed name under `/dev/kitt` for every KITT USB device and an identity check before the first write. The udev rules on `main` are examples only (`deploy/udev/99-kitt-devices.rules:8`). Not built.
- Between runs no program has the CSB1 port, so a CSB1 restart, a power change or a short is not seen (`docs/link-monitor.md:1146-1147`). The standing CSB1 writer that D-441 and D-400 need would change this (P5-103).

#### B.3.4 Where the safety logic lives, and where it must not

**O&M: shared.**

The design puts each protection as close to the hazard as possible. The Pi may refuse an action; it never acts as the stop.

| Protection | Must live in | Must not live in | State on `main` | Basis |
|---|---|---|---|---|
| Master e-stop: drops track and station power | Hardwired circuit | The Pi or KITT LINK | Drafted only as one stop in a CSB1 12 V lead, which does not latch as drawn | D-509; PA-1; Q-181 open |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | Hardwired, each removing its station's motor power; contact also read on Rev H J6 | The Pi | Not designed | D-509, D-518; PA-30 |
| Latching track power stop | Hardware, proven on the bench before the first live run | The Pi | Not built | D-441; PA-1 |
| District latch-off after a trip; power back only on a person's command | CSB1 and boosters | The Pi | Not built; booster districts cannot latch or report | D-441; P5-3, P5-110 |
| Pi-alive expiry and lined latch expiry | EX-RAIL on the CSB1 | The Pi alone | Not built; needs one standing CSB1 writer | D-441, D-400; P5-103 |
| Turnout node keep-alive (node goes passive, points on the spring) | Each turnout node | The Pi | Not built; switch part not buildable as drawn | D-397, D-408; J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom | Hardware, fail-safe | The Pi | Not built | D-506; P5-13, PA-8 |
| Machine passive safe states | Each machine, proven with power removed | The Pi | Not built | D-540; PA-4, PA-5 |
| Never enter an occupied or unknown block | Occupancy logic, with unknown counted as occupied | Guesswork: "Occupancy is never guessed" | Built in `occupancy.py` and `link_occupancy.py`, inside the KITT LINK viewer process (P5-509) | D-001, D-310 |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Occupancy logic, fed by node reports | Guesswork | Not built; needs node reports (CAN reader, P5-115) and turnouts in the layout model (P5-507) | D-567 JQ-5 (a) |
| Remote sessions cannot move anything | `kitt_admin.may_output` before every output path | | Built (#236, D-512) | D-497, D-495 |
| Live laps and drives refused until their conditions are met | `lap_scheduler.live_run_refusal`, before any port opens | | Built | D-302, D-323 |
| Test oval today | A hand on the track power cut, under the owner's acceptance of 2026-12-11 | | The only stop independent of the Pi | `CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; P5-4 |

The rules that follow for KITT LINK (Phase 5 step 5, from D-509 and `CLAUDE.md:75`):
1. No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK.
2. Any stop state KITT LINK shows comes from a contact read by a board that already has a Pi link, and is an indication only (PQ-501, open on card Q-197).
3. KITT LINK's software stops (STOP LAP, the Throttle window's STOP and EMERGENCY STOP) are labelled as software stops and never presented as the e-stop (P5-514).
4. The occupancy engine moves out of the viewer into its own service (P5-107, P5-509).

`CLAUDE.md:56-57`, `docs/SAFETY.md:63` and `CONTRIBUTING.md:18` still say the test track needs no e-stop. Ron's reading is that D-441 and D-509 apply on the test oval and supersede that wording; the owner confirms it by approving the wording PR at its head (P5-502; `system-review.md:3831`). The `CONTRIBUTING.md` line ("an emergency stop is not required") was found in this section's work and is not in P5-502's list.

### B.4 KITT LINK

**O&M: shared, update at full size** (B.4.1 to B.4.3); **Report only** (B.4.4).

KITT LINK is the program the operator uses at the Pi's screen and keyboard. Its version scheme is `vERA.MAJOR`; a new era starts whenever KITT LINK or its tools newly send commands, and Ron sets every number (`CLAUDE.md`, "Versions and desktop icons"). It starts from the desktop icon, which runs the `run-main` worktree (a second checkout of `main` kept for KITT LINK), not the Pi's main checkout.

#### B.4.1 Tabs: what each does and what it can cause

Twelve tabs are defined (`services/pi_services/link_admin.py:35-39`). The table is Phase 5 step 5's, shortened.

| Tab or function | What it shows or does | What it can cause | Gate | State on `main` |
|---|---|---|---|---|
| Monitor | Track plan, blocks, turnouts, sensors, the CSB1 and Mega link panes | Nothing | None | Built |
| Sensors, System, Wiring (draft) | Sensor readings; the system drawing from `kitt-system.toml` | Nothing | None | Built. System draws the pre-fault single-CSB1 model, with the e-stop as a placeholder ("what it cuts: ?") (`kitt-system.toml:73-85`) |
| Schedule, Statistics | Timed and automatic jobs; totals and leaderboards | Nothing | None | Built, read only |
| Occupancy engine and HALT latch (inside the viewer) | Block states from tapped `OCC` lines | Writes `occupancy_report.json` and `occupancy_halt.json`, which the Throttle window and the block light logic read | HALT acknowledge: admin, local | Built. A damaged halt file still drops the latch (S39 not on `main`, P5-503) |
| Checked by eye | An admin marks a block with no detector as clear | Makes that block CLEAR by logic | Admin, local | Built; D-321's developer-only, expiring form (S49) not on `main` |
| Orders | Places a beer order | An order in the queue | Local only | Built (orders from KITT LINK in person or BOS-1, D-501) |
| Console | Admin and developer modes; typed commands, including a second ordering path | Gates other tabs | Remote sessions view only (D-497) | Built |
| Test & routes | Starts the supervised lap in a terminal inside the tab; STOP LAP | Starts a lap; STOP LAP sends SIGINT | Start: developer mode, local. Stop: every mode (D-495) | Built. The live lap is refused in code (D-302, D-323) |
| MUTE | Asks a running lap or drive to send the loco's mute function | Sound only (D-318) | Local | Built |
| Throttle window | Opens `throttle_gui` | Nothing: DRY RUN | Local | Built |
| Roster | Loco priorities | Writes `roster_overrides.json` (D-325) | Admin, local | Built |
| Users & totals, backups | Records and restores | Changes records | Admin, local | Built |
| Cirkitt Designer | Wiring design and checks (B.5) | Draft edits exported as a patch | `--cirkitt-preview` flag, any mode | Built. D-217's developer-mode gate not built (P5-510) |
| Alarms | Planned: every link, trip, latch and e-stop source | Nothing | Planned | Design only (`docs/kitt-link-alarms.md`); six owner questions on no card |
| Last-known snapshot (D-258) | Planned | Nothing | Planned | Not built (P5-505) |
| Station debug modes (D-504) | Planned | Relax one station's interlocks | Planned | Not built |
| Throttle panels (D-223, D-295) | Planned: one-word intents (up, down, stop, finish, estop) to the drive | The drive moves a train within its caps | Planned | Design only, PR #130 open; predates D-295, D-358, D-441, D-497, D-504, D-509 and D-545 (P5-514) |

#### B.4.2 Modes

| Mode | How it is entered | What it adds | Ends |
|---|---|---|---|
| Normal | KITT LINK starts | The view tabs, Orders, Console, MUTE, Throttle window | |
| Admin | `admin` on the Console tab, then the Pi password, checked by the Pi's own `sudo` through PAM; KITT stores no password (`CLAUDE.md`, "Private data") | Users & totals, Roster, HALT acknowledge, checked by eye | After 15 min with no activity (`kitt_admin.py:62`) |
| Developer | `dev`, then the Pi password (`docs/permission-modes.md`, owner answer 5) | Test & routes, and the Cirkitt tab once D-217 is built | After 10 min idle or 60 min in all (`kitt_admin.py:63-64`), or with admin mode |
| Debug (`CLAUDE.md:49-50`) | Only from admin mode. On `main` this is "throttle debug" in the dry-run Throttle window, opened from KITT LINK in admin mode with a typed CONFIRM (`throttle_modes.py:14-18`, `:110-112`). Station debug modes (D-504) are planned, not built | May relax software interlocks; never the e-stop, the stop sequence or power-off on a fault, and never entry into a block known to be occupied (`throttle_modes.py:110-111`); always logged (`CLAUDE.md:49-50`; whether every throttle debug action is logged on `main` is UNVERIFIED) | With admin mode (`kitt_admin.py:230`), or after 15 min idle (`throttle_modes.py:49`) |
| Remote (any of the above) | Detected: SSH, mosh, tmux, screen, or a running screen-sharing server (`remote_session.py:1-10`) | Nothing: view only in every mode. Every stop still works | When the session is no longer remote |

No mode widens an approval: the transport allowlists and the approved drive limits change only through their own design and PR (D-255; `CLAUDE.md`, "No mode widens an approval"). Developer switches X13 (drive into an occupied block by hand) and X14 (throw points without the IR foul check by hand) are allowed in narrow form (D-241) but are not built; until they are, the Throttle window refuses both in every mode (`CLAUDE.md`, "Never enter an occupied block").

The remote check fails closed: if the program cannot read its own process entry, the session counts as remote (`remote_session.py:8-10`). With no SSH (D-544 (2)) and no screen-sharing server (D-553 (3)), every KITT LINK screen is wired to the Pi by HDMI and its keyboard by USB (step 5, HW-7).

#### B.4.3 What KITT LINK can and cannot cause

It can:
- place a beer order (Orders tab, Console), locally only;
- start the supervised lap in developer mode, locally only; the live lap is refused in code (`lap_scheduler.py:677-678`);
- stop every running supervised lap (STOP LAP), in every mode, remote included (D-495);
- send MUTE, change loco priorities, acknowledge the HALT, mark a block clear by eye, restore a backup, all locally and with the mode's gate;
- write the occupancy report that the Throttle window uses for block protection.

It cannot:
- open a serial port, send a DCC command, or move a train, a turnout or a servo (`CLAUDE.md:22-24`; `link_monitor.py:70`);
- act on anything from a remote session (D-497);
- show whether any e-stop, the track power stop, a district latch or an expiry has acted (P5-504);
- show the CAN gateway, the Rev H links or BOS-1: it knows two links, `csb1` and `rfid` (`link_monitor.py:63`; P5-506).

Where the operator relies on KITT LINK alone today (none of these is a stop): seeing a link failure (P5-133); seeing occupancy and the HALT; starting and answering the supervised lap; placing orders in person (D-501). If KITT LINK hangs while a lap runs in its terminal, the lap ends by itself on the CSB1 after 45 s only on a CSB1 flashed with the KITT sketch, which is UNVERIFIED on the replacement boards (D-553 (2); step 5 unverified item 11). Whether the lap keeps running its stop logic when KITT LINK stops reading its terminal is also UNVERIFIED; the lap has no watchdog thread (`supervised_lap.py:630`, `:804`; `system-review.md:3690`; step 5 unverified item 12). The hand on the track power cut remains the stop.

KITT LINK adds no board and no USB device. Its own hardware is the Pi, the screen, and the keyboard and mouse; their physical checks are step 5's HW-1 to HW-7. The keyboard must be within one USB 2.0 segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). The screen model, its mains cord and the HDMI cable length to each candidate position are UNVERIFIED (HW-2; positions open on Q-170).

#### B.4.4 What KITT LINK must do before live running

Phase 5 step 5 lists twelve items for the test oval (T1 to T12) and six more for the full layout (F1 to F6). The ones the first live run depends on, by Ron's advice on PQ-503 (a):

| # | KITT LINK must | Why | State |
|---|---|---|---|
| T1 | Show every Pi link by its fixed name: command station CSB1, hut 0 Mega, CAN gateway, each Rev H J5, BOS-1 | D-001, D-440, D-545; P5-506; D-501 (2) and D-569 for added stations and BOS units | Two links |
| T3 | Show the lined latch, the latch expiry and the Pi-alive expiry as the CSB1 reports them | D-249, D-400, D-441; P5-507 | Text meaning only (`link_decode.py:53`) |
| T4 | Show turnout positions only from node point contacts; ASSUMED is unknown | D-249, D-204; S46; point contacts decided as microswitches on the tie-bar side (D-567 JQ-4 (a)) | All ASSUMED_CLOSED (`link_layout.py:438`). Waits on S46 and the node design |
| T5 | Alarms tab with link-silent, trip, latch and e-stop sources | P5-133, D-271 | Design only |
| (P5-503) | The nine Phase 2 safety fixes S39, S46 to S50, S54 to S56 | D-310, D-321, D-326, D-001 | Not on `main` |

The others (snapshot T6, commissioning register T7, station debug modes T8, Cirkitt gate T10, stop indication T11, throttle panels T12) and the full-layout items (a full-layout folder for about 237 ft of main, F1; station machines and the wellness room route, F2; two people, F3) are in `system-review.md:3715-3743`.

### B.5 Cirkitt

**O&M: shared** (B.5.1, B.5.2); **Report only** (B.5.3 to B.5.6).

#### B.5.1 What it is

Cirkitt (Cirkitt Designer) is KITT's wiring design and check tool. It reads two kinds of file: the wiring description (`hardware/wiring/kitt-system.toml` and the wiring files it includes, today only `test-track.toml`) and the parts library (one TOML file per part in `hardware/parts/`). From these it builds nets, runs checks, draws the wiring and produces build lists (`review/cirkitt-status-2026-12-22.md` section 1.1).

Its scope was accepted by the owner (D-229; `docs/cirkitt/CIRKITT_SCOPE.md`). From that scope:
- **Advice only.** No Cirkitt result arms, allows or switches anything, and no check gates train movement (`cirkitt_checks.py:18-19`; scope section 2).
- **A viewer.** Cirkitt sends no command to any board, opens no serial port and starts no program. Edits go to a draft on the Pi and leave as a patch for a person to commit; Cirkitt never writes repository files (scope section 1 and section 2, item 4). A static test enforces the first part (B.7, excerpt 7).

Every result is one of five verdicts: OK, WARN, FAIL, CANNOT CHECK (a fact is missing, and the missing facts are named) or NOT CHECKED (outside the checks, such as mains wiring). A missing value is never filled in with a guess (`cirkitt_checks.py:13-16`).

#### B.5.2 Entry points and how to run it

On the Pi, from the repository folder (CLI forms from each module's `main()` and `docs/cirkitt-designer.md:681`):

```
python3 -m services.pi_services.cirkitt_checks            # link-level checks on kitt-system.toml
python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
python3 -m services.pi_services.cirkitt_erc --nets        # electrical rules check, with every net listed
python3 -m services.pi_services.cirkitt_build --out DIR   # wire list, cut list, labels, BOM, netlist
python3 -m services.pi_services.cirkitt_circuit           # DC current and voltage on every wire (solver)
python3 -m services.pi_services.link_monitor --gui --cirkitt-preview   # KITT LINK with the Cirkitt tab
```

Each tool takes `--system FILE` to check another system file. `cirkitt_checks` exits 0 with no FAIL, 1 with at least one FAIL, and 2 when the file cannot be read (`cirkitt_checks.py:25`). The command-line tools need no gate. The tab appears only with `--cirkitt-preview`, in any mode (`link_admin.py:56-72`); D-217 (the tab only in developer mode) is decided and not built (P5-510, PQ-504).

The modules (`services/pi_services/`): `cirkitt_model.py` (parts, pins, wires, nets), `cirkitt_wire.py` (copper facts: diameter, resistance, ampacity), `cirkitt_checks.py` (link checks), `cirkitt_wirechecks.py` (per-wire checks), `cirkitt_erc.py` (electrical rules), `cirkitt_inventory.py` (inventory cross-checks), `cirkitt_build.py` (build lists), `cirkitt_mna.py` (circuit solver by modified nodal analysis, written from the textbook method), `cirkitt_circuit.py` (the wiring as a circuit for the solver), `cirkitt_anim.py` and `cirkitt_scope.py` (animated current view and simulated oscilloscope, merged in #90 and #91), `cirkitt_dcc.py` (DCC packets as a track waveform for the scope, and a decoder that reads them back, from the NMRA standards S-9.1 and S-9.2; simulation only, merged in #92, `cirkitt_dcc.py:1-13`), `cirkitt_scene.py`, `cirkitt_edit.py`, `cirkitt_toml.py`, `cirkitt_gui.py`, `cirkitt_editor_gui.py` (drawing, draft editor, tab).

#### B.5.3 What it checks today

| Check | What it compares | Default threshold (`cirkitt_checks.py:44-50`; `docs/cirkitt-designer.md` 9.5) |
|---|---|---|
| Wire current | Current against the gauge's 60 degC and 75 degC ratings, derated for bundles | WARN above the 60 degC rating, FAIL above 75 degC |
| Voltage drop | DC: percent of the supply, out and back. DCC: volts at the booster's trip current | DC 3 % / 5 %; DCC 0.5 V / 1.0 V |
| Short at the far end | Predicted short current at the far end of a DCC wire against the trip current | At least 2 x the trip current |
| Fuse | Fuse against the wire it protects and its load | |
| Resistor and LED | LED current against the driving pin's limit; resistor power | Resistor at no more than half its rating; LED Vf assumed 1.8 to 3.2 V only when not recorded |
| Supply load | Each supply's load against its rating; trip current against its supply | WARN above 80 % continuous |
| Electrical rules (ERC) | One name per net, outputs fighting, floating inputs, power input with no supply, open collector without pull-up, no-connect pins; a wire that claims a system link must join its two devices | |
| Inventory | Each item's place and pins exist; `occupancy.toml` commissioned flag against inventory stage | |

The thresholds are module constants on `main`; D-334 makes them adjustable settings with recommended ranges (PR #250, B.5.5).

Result on `main` `8f52c19`, as run by step 5 (`system-review.md:3771-3779`). #92, merged since, changes no check result (`system-review.md:3807`):

| Tool | Result |
|---|---|
| `cirkitt_checks` | FAIL 0, WARN 0, OK 1, CANNOT CHECK 33, NOT CHECKED 3 (the mains links P1 to P3). 37 facts to record. The one OK (track power lamps on Mega D31 to D33 through 220 ohm) depends on an assumed LED forward voltage |
| `cirkitt_erc` | 5 parts, 6 wires (all placeholders), 4 nets; ERROR 0, OK 4, CANNOT CHECK 1, INFO 1 ("24 of 27 links have no wires yet") |
| `cirkitt_build` | Lists written, headed "DRAFT: 6 of 6 wires are placeholders. Do not wire from these lists"; 19 system devices in no wiring file |
| `cirkitt_circuit` | Every wire 0 A: no load recorded |
| Tests | 159 run, OK, 4 skipped (GTK) |

The wiring data describes the pre-fault single-CSB1 test track, every wire is a placeholder, and so Cirkitt can check nothing electrical about the layout as decided (P5-511).

#### B.5.4 The open PR stack

Step 5 ran each stack PR head on the real files as of 20:06 UTC (13:06 Vancouver, UTC-7) (`system-review.md:3803-3818`). #250 was run at `161f79a`; its ready head `0425bd6` and #93's later heads (`04cee58`, and `0a186a8` from round 2) were not re-run there. None of the runs changes a FAIL, WARN or OK verdict; #242, #244 and #250 add five CANNOT CHECK rows (33 to 38) that name missing facts (`system-review.md:3643`, `:3809`). The PRs close false OKs that would appear once gauges, lengths, mains wires, a Pi or supplies are recorded. A *stacked* PR is built on another open PR and merges after it (D-560).

PR #92 (DCC packets on the simulated scope) is no longer open: the owner approved it at `d9681d9` (D-565) and it merged as `01e24ed` at 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570). Eleven Cirkitt PRs remain open.

Since D-561 ended, every PR below needs the owner's approval at its current head before Ron queues it. "Ready" means Ron's review found nothing blocking.

| PR | Head (read 21:05 UTC, 14:05 Vancouver) | What it changes | Review state |
|---|---|---|---|
| #93 | `0a186a8` (base `main`; GitHub read 21:29 UTC, 14:29 Vancouver, UTC-7) | LIVE panel, read only: colours parts and wires by what KITT LINK hears | Round at `81b9e35`: changes needed (L1 a stale reading shows OK; L2 the branch ages by wall clock). Ron XVIII's re-check at `04cee58`, 21:08 UTC (14:08 Vancouver, UTC-7): L2 and L3 fixed, L1 partly fixed, changes needed (N1, SAFETY blocker: the LIVE panel's track wires and `track_main` box can read green with a stale current; N2: the LIVE view freezes on its last frame when the wiring does not load) (review/pr93-245-review-2026-12-22.md). Bassam II reports round 2 at `0a186a8` with CI passing, 21:13 UTC (14:13 Vancouver, UTC-7) (bassam/log.md); waiting for Ron's re-check |
| #242 | `388ef24` | S58: DCC checks over the whole feeder path; trip current against the wire | Ready (Q-191 answered, D-566) |
| #243 | `5253c24` | S60: a wire to a Pi pin other than USB is an ERC error; the editor refuses it (D-267) | Ready |
| #244 | `08a9ec9` | S59: mains wires NOT CHECKED per wire (stacked on #242) | Ready after round 3; merges after #242 |
| #245 | `945fc4f` | Data: stale facts in the wiring and CSB1 files (outside the Cirkitt code) | Ready |
| #246 | `52da1c5` | C46: chained bridges make one net | Ready |
| #247 | `91d4124` | C52: the solver's `transient()` checks its start argument | Ready |
| #248 | `ce5f6d7` | C45: a pull-up must return to a supply (stacked on #243) | Ready |
| #249 | `9b52df0` | C48: inventory cross-checks (stacked on #246) | No review record found (UNVERIFIED) |
| #250 | `0425bd6` | S61: thresholds as settings with recommended ranges and hard limits (stacked on #244) | Ready at `0425bd6` after round 4 (`review/pr244-250-review-2026-12-22.md`, 20:39 UTC); the owner's approval at this head comes with the answer to Q-192 |
| #251 | `4115f84` | A device on a Pi USB path shares the Pi ground unless isolated (stacked on #243) | Ready |

Also open: #94 (Test panel) to be closed and redone after C49, and #96, #98, #120 to be closed and salvaged (D-537 (2), (3)); #97 kept open until after Phase 5 (D-537 (5)).

#### B.5.5 The settings work: #250, D-334 and open card Q-192

D-334 (owner, confirmed on Q-138): Cirkitt's thresholds become adjustable settings, each with a recommended range; a value outside the range is flagged on every report. #250 builds this: the defaults are today's values, settings are read from `hardware/wiring/cirkitt-settings.toml`, and each setting also has hard limits beyond which a value is refused. The round 1 review found that on the loose (less safe) side several hard limits sit far past the range, so a much less safe value is accepted and only flagged (`review/pr244-250-review-2026-12-22.md`, "Loose-side hard limits"):

| Setting | Recommended range | Loose-side hard limit in #250 | Effect of the loosest accepted value |
|---|---|---|---|
| `short_margin` | 2.0 to 4.0 | 1.0 | The WARN band disappears; a 5.6 A predicted short against a 5 A trip reads OK |
| `wire_heat_warn_share`, `wire_heat_fail_share` | 0.5 to 1.0 | 1.0 | Already at the range end; no change under any option (`review/pr244-250-review-2026-12-22.md:60`) |
| `led_vf_min_v` | 1.5 to 2.0 V | 5.0 V | 3.2 V hides a 32 mA pin current against a 20 mA limit |
| `psu_warn_share` | 0.5 to 0.9 | 1.0 | WARN band gone; only the FAIL above 100 % remains |
| `resistor_derate` | 0.25 to 0.5 | 1.0 | Resistor overload is WARN only, even above 100 % |
| DC drop warn / fail | up to 5 / 8 % | 20 % | A 20 % drop accepted |
| DCC drop warn / fail | up to 1.0 / 2.0 V | 5 V | A 5 V drop at trip accepted |

**Open question Q-192 (SAFETY), status open.** Should a value looser than the recommended range be refused, or accepted and flagged? Every option keeps the recommended ranges and defaults in #250's table; the owner's answer also approves those ranges (D-557), unless (d) is picked.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Loose-side hard limits at the range ends | `short_margin` 2.0, `psu_warn_share` 0.9, `resistor_derate` 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, `led_vf_min_v` 2.0. A looser value is refused; a stricter value outside the range is accepted and flagged | A less safe value is never one setting away | Narrows D-334's words: `short_margin`, `resistor_derate` and the two wire heat shares (table above) can only be tightened from today's values | A new #250 round to move the limits; one test moves to a value still accepted |
| (b) A bounded loose band | `short_margin` 1.5, `psu_warn_share` 0.95, `resistor_derate` 0.75, DC drop 10 %, DCC drop 2.5 V, flagged on every report; `led_vf_min_v` capped at 2.0 | Some loosening allowed, never switching a check off | A loose value still weakens a WARN band | A new #250 round |
| (c) As the PR is | Any value inside the hard limits accepted; loose values flagged only (D-334 as written) | No further change | A loose `short_margin` or `psu_warn_share` removes the WARN band; a high `led_vf_min_v` hides a pin overcurrent FAIL | Minor items go to a small follow-up PR |
| (d) Change the ranges themselves | The owner states new ranges (say which in the note) | The owner sets the bands directly | Needs the new ranges stated and a new #250 round; the hard limit question remains for the new ranges | A new #250 round |
| Wait for stakeholder report | Deferred to this report (D-526) | Stakeholder discussion first | #250 stays unmerged and the thresholds stay fixed constants | #250 waits |

Ron's advice: (a). These are safety checks; a stricter value outside the range stays possible and is flagged, so D-334's flexibility remains on the safe side (card Q-192).

Effect on future expansion (D-569): none on how the layout can grow; the settings change how wiring is judged, not what can be added. A longer full-size feeder whose drop exceeds the range reads WARN or FAIL under every option; under (a) the result cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder. The advice does not change.

#### B.5.6 What Cirkitt cannot check yet

| Check needed | Why (ids) | State |
|---|---|---|
| The decided test oval at all | P5-511: no booster or RailSync, no districts A1, A2, B2, no district detectors, no turnout nodes, CAN bus, 12 V node supply or isolators, no Rev H or BOS-1, no station e-stops; link P14 has no net | Needs a test-oval wiring data PR built from D-440 and the item J part sheets (`review/part-sheets-item-j/`) |
| Connector mating: family, pin count, keying | PA-6 (Rev H J5 lead fits J3), PA-29 | Some connector facts recorded; no check reads them |
| Logic levels between driver and receiver | J-14, J-32, PA-17, PA-46 | Not built |
| Isolation domains and barrier ratings | P5-24, PA-14, PA-42 | #251 adds the first rule (Pi USB ground); no ratings |
| USB port count and the shared 1.6 A budget | PA-15, P5-43, P5-152 | Not modelled |
| Bus length per link type (USB segments and hub tiers, CAN length and stubs) | PA-16, PA-39, J-16, P5-139 | Not modelled |
| E-stop contacts, relay ratings and latching | PA-1, PA-30, D-441, D-509 | Not modelled |
| Districts, boosters, trip settings, latches | D-440, D-441 | Not in the wiring data |
| Turnouts, frogs, track geometry | D-541 (allowed, advice only) | Not built |
| Mains wiring | Q-012 | NOT CHECKED by design; #244 makes it so per wire |
| Commissioning steps (Test panel) | X12, D-537 (2) | #94 to be redone after C49 |

P5-512 recommends adding ERC rules in this order, after the hardware-library schema: (1) connector collision, (2) logic level, (3) isolation domain and rating, (4) USB port count and budget, (5) bus length with each isolator counted as a hub tier. Each stays advice only (D-229) and reports CANNOT CHECK when a fact is missing. Until then the physical connection audit (D-527) stays a manual job.

### B.6 How the code is tested and changed

**O&M: shared** (B.6.1, B.6.2); **Report only** (B.6.3).

Figure B3 shows how a change reaches `main`.

![Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue](fig/B3-change-process.svg)

*Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue. File: fig/B3-change-process.svg.*

#### B.6.1 Tests

A *unit test* is a small program that runs one piece of code with known inputs and checks the output. KITT's tests are in `tests/unit/` and run with:

```
python -m unittest discover -s tests -p "test_*.py"
```

Rules from `CLAUDE.md` ("Code rules"): tests are run before every PR; CI runs the same command on Python 3.11; tests never open real hardware and use fakes or demo modes (`--demo`, `--no-*`). Some tests read the source code itself to enforce a safety rule: no viewer or Cirkitt module may import a serial, pty or fcntl module, use a transport or lamp write-path name, open a device, start a program or send a signal. The viewer's rules are in `tests/unit/test_link_monitor.py:446-505` (class `StaticSafetyTests` at `:455`) and `tests/unit/test_link_debug.py:572` (class `LaunchSafetyTests`); Cirkitt's modules are held to the same rules in `tests/unit/test_cirkitt_checks.py:279-332` (B.7, excerpt 7). Sockets are not forbidden: KITT LINK listens for tap datagrams on a local socket by design. Tests of the GTK windows are skipped on CI because GTK is not installed there (`review/cirkitt-status-2026-12-22.md` section 1.3; planned fix C55).

#### B.6.2 From a branch to `main`

1. **Branch.** Work is done on a branch named `member/<github-login>/<topic>`, in the author's own clone or worktree. Nobody pushes to `main` (`CLAUDE.md`, "Branches").
2. **Pull request.** A PR asks for the branch to be merged into `main`. Each push to it makes a new *head* (the newest commit).
3. **CI.** GitHub runs the `tests` job on the head (`.github/workflows/ci.yml`). It is a required check: a failure blocks the merge (D-281).
4. **Review.** Ron reviews the head, usually in adversarial rounds recorded under `review/` on the coordination branch, and gives a verdict: ready, or changes needed with numbered findings. A change to the safety rules or the project fundamentals needs the owner (`CLAUDE.md`, "What needs someone else").
5. **Approval at the head.** A merge needs the owner's approval of the PR at its current head, given from the owner's own login (a PR review, or a PR or issue comment) or a dashboard row in the owner's own `members/<uid>/` area. A relayed message is not an approval. A new push needs a new approval (`CLAUDE.md`, "What counts as an approval").
6. **Merge queue.** Ron adds the approved PR to the merge queue on `main`; only Ron adds PRs and nobody bypasses it. The queue builds the PR merged with the newest `main`, runs `tests` again, and merges it with a merge commit (D-234, D-281). A PR therefore does not need `main` merged into it first.
7. **After the merge.** On the Pi, the `run-main` worktree is moved to the new `main` and KITT LINK is restarted there; Ron sets any version tag (`CLAUDE.md`, "Versions and desktop icons").

Stacked Cirkitt PRs merge strictly in order, each at the owner's approval at its head; a stacked PR whose base changes gets a new head, Ron's re-review and a fresh approval (D-560). Votes of core users are no longer needed for removals or refactors: the owner's yes is enough (D-516). `CLAUDE.md:126` still says "Refactoring or removing code needs a majority vote of core users"; D-516 replaces it, and the wording PR it calls for is pending, so a reader of `CLAUDE.md` will find the two in conflict until it merges.

Hardware actions are outside this process. Flashing a board, opening a port, powering the track, moving a train or changing wiring needs the yes of the owner or the person at the hardware, directly in the session doing it; flashing also needs the owner and a saved backup of the current firmware (`CLAUDE.md`, "What needs someone else"). Merged code changes none of this.

#### B.6.3 Delegation, for the record

D-561 let Ron approve and queue Cirkitt PRs for two Ron sessions under stated conditions; it has ended. D-565 (#92 at `d9681d9`) is the first Cirkitt approval by the owner after it; #92 was queued at 20:44:45 UTC on the owner's go in Ron's session and merged at 20:46:39 UTC as `01e24ed` (D-565, D-570).

### B.7 Code excerpts: the safety ideas in the code

**O&M: shared** (the ideas); the line numbers are for `main` at `01e24ed` (the same as at `8f52c19` for every file quoted).

Each excerpt is copied from `main`. Python reads top to bottom; `#` starts a comment; text in triple quotes at the top of a function is its description.

**Excerpt 1. A stale or doubtful occupancy report makes every block UNKNOWN.** `services/pi_services/link_occupancy.py:137-145`

```python
    report = oc.report_from_dict(raw)
    if report is None:
        return None, f"{REPORT_FILE} is damaged"
    age, why = report_age(raw, now)
    if age is not None and age > REPORT_STALE_S:
        why = f"KITT LINK's occupancy report is {age:.0f} s old"
    if why:
        return blind(report, why), f"{why}: every block counts as UNKNOWN"
    return report, ""
```

What it shows: a reader of the shared file (the Throttle window) checks the report's age against `REPORT_STALE_S` (10 s, `:62`), its boot id and its time stamps. If any check fails, `blind()` returns the report with every block UNKNOWN and every train's location unknown, keeping the HALT (`:148-152`). UNKNOWN counts as occupied (D-001), so a stopped or frozen KITT LINK can only make the Throttle refuse more. Open gap: a missing or damaged file returns no report at all (`:133-139`), and the Throttle then still falls back to last-seen FREE until S47 lands (P5-503, P5-509).

**Excerpt 2. A block with no proof is UNKNOWN, never CLEAR.** `services/pi_services/occupancy.py:1156-1166`

```python
            elif det is not None:
                why = (f"detector {det.sensor}: no reading yet" if reading is None
                       else f"detector {det.sensor}: no reading for {self.now - reading[1]:.0f} s (stale)")
                blocks[block] = BlockReport(block, UNKNOWN, UNKNOWN, why)
            elif block in self.s.baseline and not lost_moving:
                blocks[block] = BlockReport(block, CLEAR, LOGIC, self.s.baseline[block])
            else:
                why = "no detector, and not proven clear"
                if lost_moving:
                    why += f" ({', '.join(tr.key for tr in lost_moving)} may be moving and KITT does not know where)"
                blocks[block] = BlockReport(block, UNKNOWN, UNKNOWN, why)
```

What it shows: a block whose detector has not reported, or has gone stale, is UNKNOWN. A block with no detector is CLEAR only when it was proven clear earlier and no lost train may be moving; otherwise UNKNOWN, with the reason in words. The module's rules start with "Never guess" (`occupancy.py:4-8`).

**Excerpt 3. One owner per serial port.** `services/pi_services/dccex_serial.py:222-228`

```python
        fd = os.open(self._path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            if self._exclusive:
                # flock only stops programs that also flock (KITT's). A browser's Web Serial does not;
                # exclusive mode makes its open fail with EBUSY instead of sharing the byte stream.
                fcntl.ioctl(fd, termios.TIOCEXCL)
```

What it shows: the CSB1 transport takes an exclusive, non-blocking lock as soon as it opens the port; if another KITT program has the lock, the open fails at once. The exclusive mode (`TIOCEXCL`) also refuses programs that do not use the lock, but only when the caller asks for it (`exclusive=True`; the default is off, `dccex_serial.py:175`). The supervised drive and `prog_reader` ask for it; the supervised lap and the dispatcher do not (B.3.3). The transport opens nothing unless it was armed on purpose (`dccex_serial.py:205-208`: "serial transport not armed").

**Excerpt 4. A remote session is view only.** `services/pi_services/kitt_admin.py:265-276`

```python
    def may_output(self, what: str, now: Optional[float] = None) -> str:
        """"" if ``what`` may go ahead, else the refusal text naming D-497. Asks ``remote()`` every time
        (forced), in every mode. Every path that sends to the layout or changes state (train control,
        turnouts, servos, orders, MUTE, HALT acknowledgements, blocks confirmed by eye, requeues, restores,
        and any new path) must call it first. Stops never call it (D-495)."""
        reason = self.check_remote(now, force=True)
        if not reason:
            return ""
        self.audit("output_refused", what=what, reason=reason)    # not strict: nothing changed
        return (f"Refused: {what}. This KITT LINK session is remote ({reason}), so it is view only in every "
                "mode (D-497): no train control, turnout or servo moves, orders, MUTE, HALT acknowledgements, "
                "blocks confirmed by eye, requeues or restores. Every stop still works (D-495).")
```

What it shows: every output path asks this function first; it re-checks whether the session is remote each time, logs each refusal, and returns the refusal text. Stops never call it, so a stop always works.

**Excerpt 5. Live runs are refused in code until their conditions are recorded.** `services/pi_services/lap_scheduler.py:677-678` and `:684-693`

```python
LIVE_LAP_REFUSED = True
LIVE_DRIVE_REFUSED = True

def live_run_refusal(args) -> Optional[str]:
    """Why this live supervised lap or drive is refused, or None. Checked before any port is opened.
    A run with --simulate opens nothing and is not refused here (--simulate without --drive is refused later)."""
    if getattr(args, "simulate", False):
        return None
    if getattr(args, "drive", False):
        if not LIVE_DRIVE_REFUSED:
            return None
        return (f"the live supervised drive is refused under {_SOUTH_STRAIGHT}. --drive --simulate still runs. "
                "Nothing was opened or sent")
```

What it shows: the flags change only by a PR the owner approves at its head, the lap once lined confirmation (D-249) is built and the B5/B6 shorts fix is recorded, the drive once the shorts fix is recorded and the drive checklist names T1 to T4 (S62) (`lap_scheduler.py:672-676`; D-302, D-323). The excerpt shows the drive branch; the lap refusal follows at `:694-697`. The check runs before any port is opened (`:704`).

**Excerpt 6. Cirkitt names what it is missing.** `services/pi_services/cirkitt_checks.py:275-286`

```python
    if missing:
        return Result(subject, "short at the far end", CANNOT, "Needs gauge, length, voltage and trip current.",
                      missing)
    amps = volts / _loop_ohm(link)
    text = (f"a short at the far end would draw about {_amps(amps)} through the wire alone, "
            f"against a {_amps(e.trip_a)} trip (wiring only: rail and joiners not included)")
    if amps >= SHORT_MARGIN * e.trip_a:
        return Result(subject, "short at the far end", OK, text)
    if amps >= e.trip_a:
        return Result(subject, "short at the far end", WARN,
                      text + f": under {SHORT_MARGIN:g} x the trip current. Do the quarter test there.")
    return Result(subject, "short at the far end", FAIL, text + ": a short there may never trip the booster.")
```

What it shows: the "quarter test" prediction. With any of gauge, length, voltage or trip current missing, the result is CANNOT CHECK with the missing facts listed. Otherwise the predicted short current through the wire alone is compared with the trip current: at least 2 x (`SHORT_MARGIN`, `:47`) is OK, between 1 x and 2 x is WARN, below the trip current is FAIL. The real short current is lower (rail, joiners, supply sag), which is why the margin is 2 x (`:261-263`). This is the value Q-192 is about.

**Excerpt 7. A test that reads the code to keep Cirkitt a viewer.** `tests/unit/test_cirkitt_checks.py:307-316`

```python
    def test_every_cirkitt_module_is_checked(self) -> None:
        # A new cirkitt_*.py must be added to MODULES, or it would skip the static and launch checks.
        on_disk = {p.name for p in tlm.PI.glob("cirkitt_*.py")}
        self.assertTrue(on_disk)
        self.assertLessEqual(on_disk, set(self.MODULES))

    def test_no_process_starts(self) -> None:
        starts = {(name, fn, func) for name in self.MODULES for fn, func, _ in self.calls(name)
                  if self.LST.last_name(func) in self.LST.STARTERS or func in self.LST.QUALIFIED}
        self.assertEqual(starts, set())
```

What it shows: the test parses each Cirkitt source file and fails if any of them starts a program; a sibling test fails on signals (`:318-321`), and the static tests (inherited from `tests/unit/test_link_monitor.py:446-505` by the class at `:279`) fail on serial, pty or fcntl imports, on transport and lamp write-path names, and on any open of a device. A new Cirkitt file that is not on the list fails the first test, so it cannot skip the checks; #92 added `cirkitt_dcc.py` to the list (`:284`).

**Excerpt 8. The tap never blocks the program that stops the train.** `services/pi_services/link_tap.py:8-12`

```
Rules this module keeps, because it sits beside the code that stops the train:
- ``emit`` never blocks: the socket is non-blocking and nothing waits for the monitor.
- ``emit`` never raises: every ``Exception`` is swallowed (``KeyboardInterrupt`` is not, so Ctrl-C
  still reaches the stop sequence).
- ``emit`` never changes what the transport does. If nobody listens, the datagram is dropped.
```

What it shows: KITT LINK's view of the links can never slow or stop the port owner; a closed or hung KITT LINK only loses its copy of the traffic.

### B.8 What is not built yet that operation depends on

**Report only** (this list shrinks as work lands).

| Item | What it is for | Finding or decision | Waits on |
|---|---|---|---|
| Nine Phase 2 KITT LINK safety fixes: S39 (damaged halt file drops the latch), S46 (assumed turnouts used as set), S47 (no usable report falls back to last-seen FREE), S48 (assumed placement only in throttle debug), S49 (checked by eye in developer mode only, expiring, no preselection), S50 (lap gate counts a port free when holders could not be read), S54 (`--log` and `--replay` refuse device paths), S55 (reloaded history reaches the plan and loco book), S56 (viewer pins) | Correct block protection and history handling before the Throttle is armed or any live run | P5-503; D-310, D-321, D-326, D-001 | PRs; Ron's advice PQ-503 (a) |
| Written operator's day: start, power-up order, trip recovery, e-stop reset, shutdown | A procedure for every day of running | P5-505; `docs/SAFETY.md:78-81` lists the reset procedure as missing | Q-181, Q-164 for the reset and recovery steps |
| Last-known snapshot written by KITT LINK, and the CHECKED gate | Safe start | D-258, D-306; P5-505, P5-52 | PR |
| Link registry with fixed names, one pane and staleness per link; usbmon bound to a port path | See every Pi link | P5-506; D-545 | Link owners (P5-102, P5-115) |
| Districts, latch state, expiries and node point contacts in the layout model | See what the CSB1 and nodes report | P5-507; D-249, D-400, D-440, D-441 | Node, CAN and district detector designs (item J, PA-26) |
| Commissioning register by device class | Record every device's commissioning | P5-508; D-534 | Power (D-451) for the tests themselves |
| Occupancy engine in its own service | Block protection that does not depend on the viewer | P5-107, P5-509 | S47 first |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Block protection through turnouts | D-567 JQ-5 (a) | Node reports (CAN reader, P5-115); turnouts in the layout model (P5-507) |
| Exclusive open of the CSB1 port by the supervised lap, or `CLAUDE.md:86` corrected to say only the drive and `prog_reader` set `TIOCEXCL` | During a lap, a program that does not use `flock` can open the CSB1 port (B.3.3) | Found in the check of this section; no finding id yet | A PR (code or wording) for the owner's approval |
| Cirkitt tab in developer mode | D-217 | P5-510 | PQ-504 |
| Test-oval wiring data for Cirkitt | Cirkitt can check the decided oval | P5-511 | D-440 data PR; Q-181 for the e-stop |
| D-527 checks in Cirkitt | Connectors, logic levels, isolation, port budgets, bus lengths | P5-512 | Hardware-library schema |
| Pi health on the System tab | The Pi box shows OK whenever KITT LINK runs, with no undervoltage, temperature or disk input | P5-513 | PR |
| Software stops labelled as software stops; throttle panel designs refreshed | Nothing on screen mistaken for the e-stop | P5-514; D-295, D-358, D-441, D-497, D-509, D-545 | Design refresh of #130, #134, #135 |
| CAN reader on `can0`, listen-only, with checks after a replug | Turnout node reports on the Pi | P5-115; D-400 | Design |
| Machine and BOS-1 link owners, each with a written link spec (identity, heartbeat each way, safe state on silence, message classes, allowlist) | Station control from the Pi | P5-102; D-545 (2) | Station designs; Rev H firmware |
| Standing CSB1 writer for the Pi-alive expiry and the lined latches | D-441, D-400 | P5-103 | Design |
| Lined confirmation | Test laps and runs through turnouts | D-249; refused by D-302 | Node and EX-RAIL work |
| Alarms tab with sources for every link and stop | D-001 "ambiguous sensor state: STOP and alert" | P5-133; six owner questions in `docs/kitt-link-alarms.md:123-134`, on no card | Link owners |
| Delivery run service | The beer chain from order to TAKEN | `docs/beer-delivery-runs.md` (design only) | Everything above |
| Rev H station firmware for J5 with a link-loss stop | Station machines | P5-13 (PR #189 is Rev G and wires J5 to the Pi header) | Rewrite for Rev H J5 through a USB-serial adapter |
| Fixed USB device names | D-545 (1) | udev rules are examples only | PR; serial numbers UNVERIFIED on the replacement CSB1 |
| Stops independent of the Pi (B.3.4) | D-441, D-509, D-506, D-540, D-397, D-408 | PA-1, PA-30, P5-2, P5-40 | Designs; Q-181 |

### B.9 Open questions in this section

Shown as open per D-533 and D-550. Each card also offers "Wait for stakeholder report" (D-526) and "Not yet". Q-192 is in B.5.5.

**Card Q-197 (MAJOR), status open: KITT LINK and operation.** It groups PQ-501, PQ-503, PQ-504 and PQ-306. PQ-306 (where unloading is confirmed at full size; Ron advises (c), a wired CONFIRM button, if an input is free, otherwise Wait with Q-170) is set out in Section E, E.1.4 (station machines and the beer chain).

PQ-501: should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

Options, with how each works, pros, cons, effect on the rest of the design and the D-527 status of each: D.2.10. In short: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none.

Ron's advice: (a). Never a stop path through the Pi (D-509).

Effect on future expansion (D-569): each added Rev H station reports its e-stop over its own J5 link spec, at no cost in Mega inputs; the master and track power stop contacts use two fixed hut 0 Mega inputs, whose availability is UNVERIFIED. Stations not on a Rev H (BOS units, hatches, the wellness room) have no reporting path under any option, and more BOS units (D-501 (2)) add to that gap. The advice does not change; the expansion-friendly form is to give every new station type a Rev H or a written link spec with an e-stop message class.

PQ-503: which KITT LINK work must be on `main` before the test oval's first live run?

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Safety fixes plus the views the first run depends on | The nine fixes (P5-503), the link registry (P5-506), latch and expiry display (P5-507), core Alarms with link-silent alarms (P5-133) | The operator sees every link and latch the first run uses | Several PRs first | The first live run waits for them |
| (b) As (a), plus snapshot and commissioning register | Also D-258 and P5-508 | The whole operator day is supported from the first run | More work first | First run later |
| (c) Only the nine fixes | The rest after the first run | Soonest | No view of the CAN gateway, booster state or latches; a lost link shows only as a quiet pane | More reliance on the written procedure |

Ron's advice: (a).

Effect on future expansion (D-569): the advice does not change. The link registry (T1, P5-506) should be built for any number of named links read from data, not a fixed list in the code, so that added Rev H stations and BOS units (D-501 (2)) need a data change, not a code change. The cost difference is not estimated.

PQ-504: may the developer-mode gate for the Cirkitt tab (C49, D-217) be built now from `main`, ahead of PR #127? (A proposal to amend D-560's order.) New fact: #127 targets `feature/bms-model`, not `main`, and retargeted to `main` it conflicts in three files (P5-510).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Amend D-560: C49 now, #127 later | C49 from `main`; #127 gets a new head on top later | D-217 met now; the Test panel rework can start | #127 needs one more conflict fix | Cirkitt tab shown only in developer mode; flag tests change |
| (b) Keep D-560 | Retarget #127 to `main`, fix conflicts, review, approval at its head, then C49 | One order of work | #127 is large (+573 -176) and removes the Wiring tab; D-217 waits | C49 and #94 rework wait |
| (c) Amend D-560: close #127, C49 now | Keep the System and Wiring tabs as they are | Simplest | Drops the owner-approved BMS System view (Q-058, V-001) | Reverses the Q-058 outcome |

Ron's advice: (a).

Effect on future expansion (D-569): none; the choice sets the order of software work and the tab's gate, not what the layout can grow to. The advice does not change.

**Card Q-196 (SAFETY), status open: PQ-502, who watches the train during a supervised delivery run on the full layout, and where do they stand relative to KITT LINK's keyboard?** The route passes through several rooms, so the person typing ON and GO is not expected to see the train (P5-501).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Operator and escort | Operator at KITT LINK types the prompts; an escort walks with the train within reach of the route e-stops | Meets the two-person rule with clear roles; any screen position; the escort's stop is hardwired | Two people for every run; the escort cannot answer prompts | Route e-stop spacing must suit a walking escort (L5) |
| (b) One person who walks with the train | Prompts answered at the start, then the person follows | One person | Against `CLAUDE.md:56`; prompts during the run cannot be answered | Needs the owner to change the live-test rule |
| (c) Operator with wired route cameras, plus the second person | Wired USB cameras on the Pi shown in a KITT LINK tab | Operator sees more of the route | USB 2.0 reaches at most about 30 m from the Pi (PA-16) against a route of about 72 m (237 ft, D-523; system-review.md:3996), or about 78 m of main on combined route revision 2 (about 255 ft, layout study 6.3b), so cameras can cover only part of the route; video uses the shared USB bandwidth; extends the Pi ground domain; a camera is not a stop | Adds USB devices and hub tiers (PA-15, PA-16); camera link unaudited |

Ron's advice: (a).

Effect on future expansion (D-569): USB cameras cannot reach past about 30 m from the Pi, already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each one takes Pi USB capacity that added stations also need (PA-15). Under (a) a longer route asks only for more route e-stops within an escort's reach (L5). (a) remains the expansion-friendly option; the advice does not change.

**Also open and relevant to KITT LINK, covered in other sections of this report:** Q-170 (KITT LINK screen and control enclosure positions; answered "wait for the stakeholder report" with two more locations each to be proposed, D-543); PQ-118 (wired keyboard and mouse, Pi Bluetooth off; deferred to this report by D-544 (4), Ron advises the wired set, about $20 to $30 CAD); Q-181 (how the track power stop latches; needed before the e-stop goes into Cirkitt's data).

### B.10 Not verified in this section

1. Nothing was run on a Pi; KITT LINK's GTK behaviour (tabs, lap terminal, Ctrl-C mapping, SIGHUP on close) was read from code only (step 5 unverified item 10).
2. The Cirkitt results in B.5.3 and B.5.4 are step 5's runs on Windows with stub modules, not Linux CI, made on `main` at `8f52c19` and on the PR heads as of 20:06 UTC. #250's ready head `0425bd6` and #93's later heads `04cee58` and `0a186a8` were not re-run there (step 5 unverified item 14). Ron re-checked #93 at `04cee58` (changes needed, B.5.4); round 2 at `0a186a8` is as reported by Bassam II, not yet re-checked by Ron.
3. The test count (about 1,950 at `01e24ed`) is a count of `def test_` lines in `tests/`, not a test run.
4. The lap's 45 s self-stop on the CSB1 depends on the KITT sketch, which is not yet flashed on the replacement boards (D-553 (2)).
5. Whether the replacement command station CSB1's USB bridge has a serial number, for D-545's fixed names (step 5 unverified item 3).
6. usbmon capture through the Adafruit 2107 isolator (HW-5).
7. #249's review record: none found in `review/`.
8. Whether `LayoutState` ignores reloaded history (S55's plan-side half; step 5 unverified item 1).
9. The O&M reading of D-564 (one manual for both layouts) is Ron's reading, to confirm with the owner.
10. Whether the supervised lap keeps running its stop logic when KITT LINK stops reading its terminal (KITT LINK hung, lap alive); the lap has no watchdog thread (step 5 unverified item 12).
11. Ron's reading that D-441 and D-509 apply on the test oval and supersede the "no e-stop on the test track" wording (P5-502; step 5 unverified item 13). The owner confirms it by approving the wording PR.
12. Whether JMRI DecoderPro uses `flock` when it opens the CSB1 port (B.3.3).
13. Whether every throttle debug action is logged on `main`, as `CLAUDE.md:49-50` requires (B.4.2).
14. Ron's reading of D-569 (every proposal and piece of advice checked for expansion) is to be confirmed with a dashboard row (D-569, proof column).

## C. Power, protection, the 2026-12-15 incident, and the fail-safes

**Status of this section.** Under D-569 (amends D-525; the owner's words in a session, to confirm with a dashboard row) each open power option also states its effect on growth of the full layout beyond the 14-turnout build-out of D-554; safety rules and D-527 come first. Nothing in KITT is powered: the power ban of D-215, as amended by D-451, stands. Everything below is a paper design or a desk audit unless it says otherwise. A statement marked UNVERIFIED was not read from a maker's document or measured.

**How facts are cited.** The identifiers and citation short forms (SR:n, FS and the others) are listed under "How to read this report". Code and documents on main are cited at 8f52c19; the files cited are unchanged at 01e24ed (PR #92 merged, D-570).

**Status words used in the tables.** Done: in place and recorded. Decided, designed: the owner decided it and a design exists on paper. Decided, not designed: decided, with no design yet. Open: no decision.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: DCC; CSB1; District; Trip; EX-RAIL; BD20; Pi; Mega 2560; Rev H, J5; 0 V, earth, floating; GFCI; USB isolator; E-stop; Track power stop; Latch; Keep-alive; Passive safe state; Test oval; Full layout; Phase 1; PD-1 to PD-5; Full-layout turnout names; E1, E2, E3 (enclosure positions); K receptacles, N17; PROG, MAIN, BOOST; MAX_CURRENT; AUTOSTART, POWEROFF; Hiccup, OVP.

### C.1 The 2026-12-15 electrical incident

#### C.1.1 What happened

The owner's account (D-206, recorded 05:42 UTC 2026-12-19 (22:42 Vancouver 2026-12-18, UTC-7), and the facts on card Q-041 recorded in family/H2-find-120v-fault.md:13-29):

1. The track was being vacuumed with the handheld part of a vacuum cleaner: a removable wand with a powered brush head.
2. The vacuum was plugged into a wall outlet, on mains power (D-319 (a)). It was running.
3. A metal piece that brings power to the wand or the brush head touched the rail, probably one rail.
4. There was a spark at the feeder wire connection to the CSB1, and visible burn damage on the CSB1 board.
5. The CSB1's own power supply was not connected: its barrel jack was unplugged.
6. The connections at the time were: rails to the CSB1; CSB1 to the Pi by USB; Pi to a power bar to the wall outlet; Pi to the hut 0 Mega by USB. The HDMI display (AVC VTF-6510) was connected to the Pi.
7. Locomotive 6313 was on the track.
8. No person was touching the layout, the Pi or the vacuum's metal parts. Nothing tripped, as far as is known. Whether the vacuum's outlet was a GFCI outlet is not known (D-319 (b)).
9. The wand and brush head were thrown away (D-208), so they cannot be examined.

The time of day of the fault is not recorded.

#### C.1.2 What was connected and what was damaged

From family/H6-check-connected-equipment.md:9-22 (task H6, open, not assigned). Ron has verified none of these states on hardware.

| Item | State recorded | Check before reuse |
|---|---|---|
| EX-CSB1 (command station) | Burnt; replaced (D-384, D-402: two new CSB1 approved) | None; kept for the record until H2 is closed |
| Raspberry Pi 5 | Red LED only; NVMe drive to recover (H1) | Replaced (D-401: Pi 5 16 GB and M.2 HAT+) |
| Arduino Mega 2560 (hut 0) | Pin test passed on 2026-12-16 (67 of 68 pins) | Re-flash (H4) |
| NCE BD20 | Bench test passed on 2026-12-16 | DCC test after power returns |
| Locomotive 6313 | On the track during the fault; untested | Inspect, then test the decoder on a programming track |
| Track and feeders | Spark at the feeder connection to the CSB1 | Inspect for burn or melt damage; continuity and isolation between the rails |
| USB cables (CSB1 to Pi, Pi to Mega) | In the fault path | Inspect; replace if in doubt |
| Pi power supply (CanaKit, model not recorded) and power bar | On the Pi side of the path | Inspect; record make and model. Ron advises replacing the supply regardless (P5-12; Q-131, PQ-4, open, C.3.10): a functional check cannot show a degraded internal insulation barrier |
| CSB1's own supply (psu_csb1) | Unplugged, probably not in the path | Inspect; confirm rating against the new CSB1 |
| Genesys USB hub; Logitech receiver | On the Pi side if plugged in (to confirm) | Confirm; test on another computer |
| HDMI display and HDMI cable | Connected; the likely return path to earth | Record whether the power cord is 3-prong; inspect; test on another computer |

P5-53 adds four items that H6 does not list: the Pi's Active Cooler, its SSD and its Turbine case (reused under D-401 only after each passes H6), and the hut 0 Mega's sensor shield. P5-53 also records that H6 cannot pass in full while nothing is powered: the BD20 DCC test and 6313's decoder test need power. The owner was told this on Q-126 before choosing D-451. This report proposes that the BD20 and 6313 stay off the layout at the first power-on and are tested in a later step; no decision records that yet.

#### C.1.3 The cause as recorded, and what is UNVERIFIED

![Figure C1. The 2026-12-15 fault path as recorded, and where mitigations M1 to M7 break it (M8 to M14 in C.1.5)](fig/C1-incident-path.svg)

Figure C1: fig/C1-incident-path.svg.

The protection study for Q-011 (SR:15-69, 2026-12-19) reads the fault as two separate failures:

1. **A mains source reached the rail.** 120 V from the vacuum's wand or brush-head power contact touched the rail (D-206, D-319 (a)).
2. **The low-voltage system gave that source a path back to earth.** Damage needs a return path. With the CSB1's barrel jack unplugged, its only connections were the rails and the USB cable to the Pi. Ron's reading (H2, not verified) of the path: rail, CSB1 track output, CSB1 circuitry, USB 0 V, Pi, HDMI cable shield, the display's earthed cord (if 3-prong), building earth, back to the source (SR:24-28). The CSB1 burned where the current entered; the Pi was in the path.

The study's consequence for people (SR:31-33): a rail at 120 V is a shock hazard to anyone who touches it and something earthed, whatever the layout's wiring. Only a device on the source's own outlet limits that.

What is recorded as fact, and what is UNVERIFIED:

| Point | State | Source |
|---|---|---|
| Source of the 120 V: the vacuum's wand or brush-head power contact | Owner's account; recorded | D-206, D-319 (a) |
| One rail or both | "Probably one rail" | Q-041 (H2:24) |
| GFCI on the vacuum's outlet at the time | UNVERIFIED (owner "not sure"); task H-GFCI-check | D-319 (b) |
| Whether a GFCI has been fitted since | UNVERIFIED | D-319 (b); SR:443 |
| Return path through the HDMI display to earth | Ron's reading, UNVERIFIED. It depends on the display's power cord being 3-prong; if it is not, the reading "is wrong and needs another look" | SR:59; H6:22 |
| Whether a GFCI on the vacuum's outlet would have tripped | Probably, if the current returned through earth (Ron's reading). If that outlet was already GFCI and did not trip, the return path was not earth and the reading is wrong | SR:39 (option 1) |
| Pi supply model and earthing | Not recorded; the new official 27 W supply has a two-pin plug | Q-041; PA-56 |
| Whether the CSB1 itself would survive with isolators and a floating supply | Not established | SR:41 (option 3) |
| H2 (find the 120 V fault) | Open: cause reported, fix items 1 and 2 done, items 3 and 4 open | family/H2-find-120v-fault.md:3 |

#### C.1.4 What was decided after the incident

| When | Decision | What it says |
|---|---|---|
| 2026-12-19 | D-208 | The vacuum was thrown away. Unplug everything when vacuuming. |
| 05:42 UTC 2026-12-19 (22:42 Vancouver 2026-12-18, UTC-7) | D-206 | The owner's account of the cause (C.1.1). The power ban stays. |
| 06:48 UTC 2026-12-19 (23:48 Vancouver 2026-12-18, UTC-7) | D-215 | Power returns only when (1) the H6 checks have passed and are recorded and (2) Q-011 (GFCI and USB isolation) is decided. Each power-on needs the yes of the owner or the person at the hardware. |
| 00:43 UTC 2026-12-20 (17:43 Vancouver 2026-12-19, UTC-7) | D-264 | A new board may be powered on its own bench supply, unconnected to the layout, the CSB1 or the Pi. |
| 00:47 UTC 2026-12-20 (17:47 Vancouver 2026-12-19, UTC-7) | D-267 | Nothing is wired to the Pi's GPIO header. The Pi connects to other boards only through its USB ports, each behind a USB isolator. |
| 06:41 UTC 2026-12-20 (23:41 Vancouver 2026-12-19, UTC-7) | D-319 | The vacuum was on mains. Whether a GFCI is fitted is unknown. |
| 07:09 UTC 2026-12-20 (00:09 Vancouver, UTC-7) | D-327 | Q-011 option A: GFCI on the outlet mains tools use near the layout; USB isolators CSB1 to Pi and Pi to Mega, with the CSB1 and Mega supplies floating; a plug-in feeder connector at the CSB1, unplugged before cleaning. |
| 07:26 UTC 2026-12-20 (00:26 Vancouver, UTC-7) | D-331 | GFCI also on the whole layout's mains supply (Q-012). |
| 02:51 UTC 2026-12-21 (19:51 Vancouver 2026-12-20, UTC-7) | D-401, D-402 | Replacement Pi 5 and two replacement CSB1 approved for purchase. |
| 07:02 UTC 2026-12-21 (00:02 Vancouver, UTC-7) | D-436 | The feeder-unplug rule covers every mains tool that touches the track (soldering iron, rotary tool, heat gun). |
| 07:14 UTC 2026-12-21 (00:14 Vancouver, UTC-7) | D-441 | After a trip the district latches off; a latching TRACK POWER STOP proven on the bench before the first live run; a CSB1-side Pi-alive expiry. |
| 16:51 UTC 2026-12-21 (09:51 Vancouver, UTC-7) | D-451 | Amends D-215: power returns when the USB isolators are procured; GFCI is required for the full layout, not before the test oval's first power-on. Ron's reading, confirmed by the owner's row on Q-141 (00:46 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7)): procured means bought and fitted in line, each supply's 0 V confirmed floating; H6 still applies to anything from the fault that is powered again; every power-on needs a yes; the feeders are unplugged before any mains tool touches the track. |

Ron's advice on Q-126 was a stricter condition (protection fitted and tested, GFCI included, H2 settled); the owner chose D-451. Ron's note recorded in D-451: the isolators protect the Pi and the boards, not people (P5-24); on the test oval without a GFCI, D-436 (feeders unplugged for any mains tool) is the protection against a repeat of the D-206 fault, that is, against the damage to the equipment. It does not protect a person (C.1.6).

#### C.1.5 Mitigations and their status

| Id | Mitigation | Acts on | Traced to | Status on 2026-12-22 |
|---|---|---|---|---|
| M1 | Vacuum removed; unplug to vacuum | The source | D-208 | Done |
| M2 | GFCI on the outlet that mains tools use near the layout | The source's outlet; the only item that protects people | D-327 item 1; D-451 | Decided, not designed. Not required before the test oval's first power-on; required for the full layout (D-451; D-522 L7). No device chosen (PA-41) |
| M3 | Feeders unplugged at the CSB1 before cleaning and before any mains tool touches the track | The path into the CSB1 | D-208, D-327 item 3, D-436 | Rule done: written on main in docs/SAFETY.md:66-71 (P5-41). Plug-in connector not fitted; each CSB1 output needs a pigtail to a terminal block (PA-23) |
| M4 | USB isolator between the CSB1 and the Pi | The path into the Pi | D-327 item 2, D-267; condition of D-451 | Decided, designed. No purchase yes is recorded and the part is on no order list (P5-20); this is the D-451 condition for power to return. The board's chips are ADuM4160 and ADuM5000, not the ADuM3160 named in SR:41; no barrier rating read (PA-14) |
| M5 | CSB1 and Mega supplies floating (0 V not tied to earth) | The path to earth | D-327 | Decided, not designed. CSB1 supplies not chosen (P5-19); only the GST40A12 node supply is confirmed floating from its datasheet (P5-22) |
| M6 | USB isolator between the Pi and the hut 0 Mega; isolators on the CAN gateway and BOS-1 links | Other paths into the Pi | D-327 item 2, D-400, D-503, D-520 | Decided, designed. Hut 0 isolator: no purchase yes, on no order list (P5-20); it is part of the D-451 condition. Gateway isolator: on the D-403 order list (P5-20). BOS-1 isolator: purchase approved (D-520, 03:07 UTC 2026-12-22 (20:07 Vancouver 2026-12-21, UTC-7)). Delivery of any of them is not recorded |
| M7 | Pi links by USB only, nothing on the header | Paths that bypass M4 and M6 | D-267, D-333 | Decided. PR #189's elevator firmware still wires J5 to the Pi header (P5-13); PA-29 shows that lead would damage a Rev H isolator |
| M8 | Every board on its own certified supply, USB for data only | Back-feed and shared 0 V | D-242, D-333 | Decided. Hut 0 supply not chosen (P5-23); the turnout nodes share one 12 V supply under D-403 and D-408, open on Q-132 and Q-187 (C.3.2) |
| M9 | H6 checks of everything from the fault before it is powered again | Damaged equipment | D-215 condition 1; D-451 reading (2) | Open; not assigned. The BD20 DCC test and 6313's decoder test need power, so H6 cannot pass in full before power returns (P5-53) |
| M10 | Replacement Pi and CSB1; Pi supply replaced | Damaged equipment | D-401, D-402; P5-12, Q-131 (PQ-4) | Purchases approved. Delivery not recorded (UNVERIFIED). Replacing the old Pi supply regardless of H6 is open: Q-131 (PQ-4) answered "Not yet" (C.3.10) |
| M11 | Fuse or current limit in each track feeder | Feeder wiring | SR:42 (option 4a); PA-2; D-566 | MAX_CURRENT to be set explicitly in both CSB1 builds (P5-19, PA-2); feeder size decided (D-566). No feeder fuse decided |
| M12 | A written first power-on procedure | Order and checks at power-up | P5-1; D-451 | Open: not written (C.2.8) |
| M13 | A yes for every power-on | People | D-215, D-451 | Decided |
| M14 | Certified products only, one supply per job, a fuse per branch, no home-built mains wiring | Product quality | Q-012; Q-130 (PQ-5) | Open. Q-012 was answered "Not yet" on 2026-12-20; the re-ask is Q-130, deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7) until Ron's proposal after Phase 5, which is this report (C.3.9) |

Not adopted: a TVS diode across the CSB1 track output (SR:43, option 4b). Against sustained 120 V it conducts every half cycle and fails; it is not proposed without a design and a bench test.

#### C.1.6 If the same fault happened after power returns under D-451

This is Ron's reading of the design, not a test.

- **The Pi and the display.** With M4 in line and the CSB1 supply floating (M5), the path through the Pi and the display is broken. The current would be limited to leakage (SR:41). Whether the new CSB1 survives is not established.
- **People.** No device protects a person from a mains tool on the test oval until the GFCI of D-327 item 1 is fitted, and D-451 does not require it before the first power-on (D-436: GFCI requirement added later). M3 keeps the CSB1 and everything behind it out of the fault path (SR:44, option 4c); it does not limit a shock. A mains tool that touches a rail, with the feeders connected or not, puts 120 V on that rail, and a person touching that rail and something earthed is exposed (SR:31-33). D-451's note says the same: the isolators protect the Pi and the boards, not people. The remaining protection for people is procedural: battery tools where they exist (Ron's advice on Q-136, PQ-14) and D-208 (unplug to vacuum).
- **Other mains tools.** D-436 extends M3 to soldering irons, rotary tools and heat guns. Ron's advice on Q-136 also preferred battery tools where they exist (PQ-14, SR:407-412); the owner added "GFCI requirement later".
- **On the full layout.** GFCI is required (D-451). Its grouping and leakage budget are open (C.3.5).

### C.2 Power and protection as designed

Sources: system-review.md Phase 5 step 1 (SR:129-470) and the physical connections audit (SR:1277-1883, D-527). Existing figures: review/physical-audit/power-tree.svg (wall to every board, with connector and voltage on each line) and review/physical-audit/isolation-domains.svg (every ground domain, every barrier and every conductive join).

![Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop](fig/C2-power-domains.svg)

Figure C2: fig/C2-power-domains.svg.

#### C.2.1 How power is arranged

Mains enters through a switched power bar. GFCI protection is decided for the outlet that mains tools use (D-327 item 1) and for the layout bar (D-331); D-451 requires it on the full layout. Every board has its own certified plug-in supply, and USB is used for data only (D-242, D-333). The CSB1 and Mega supplies float (D-327). The Pi reaches the command station CSB1, the hut 0 Mega and the CAN gateway only through USB isolators, and reaches the turnout nodes through an isolated CAN network (ISO1042 transceiver at each node, SH-C30G gateway; D-327, D-400, D-408). The CSB1 is the sole authority for track power (D-001), with a BD20 on the red feeder of each block (D-213). A district counts as live only on fresh DCC proof from a tap at the far end of its bus, upstream of the BD20s (D-395, D-412). Each Rev H machine runs from its own 24 V supply and links to the Pi only through J5 (D-333) (SR:137).

In the paper design every decided path from a rail to the Pi crosses at least one barrier. None of these barriers protects people (SR:137; P5-24).

#### C.2.2 Supplies

Condensed from SR:150-171 and the power sums of the physical audit (SR:1598-1622).

| Supply | Feeds | Output and connector | 0 V to earth | Status |
|---|---|---|---|---|
| Raspberry Pi 27 W supply | Pi 5, its USB devices | 5.1 V 5 A, USB-C; two-pin plug | Not earthed; the Pi is earthed only through a 3-prong display cord, if any (PA-56) | Approved with D-401 unless the old unit passes H6; Ron advises replacing it regardless (Q-131, PQ-4, open "Not yet", C.3.10) |
| Command station CSB1 supply | CSB1 logic, main district output, programming track | DC into the J201 barrel jack (rated 5 A, 24 V); 14 to 16 V advised (P5-19) | Floating required (D-327) | Not chosen |
| Booster CSB1 supply | Booster logic, districts A1 and A2 | As above | Floating required | Not chosen. Two outputs at the default 5 A trip can draw about 10 A through the 5 A jack (PA-2); MAX_CURRENT 2250 mA or less per output fixes it |
| MEAN WELL GST40A12-P1J | Turnout nodes T1 to T4 | 12 V 3.34 A 40 W, 2.1 x 5.5 mm plug | Floating per datasheet ("-V not connected to AC FG") | On the order list. Undersized: about 58.7 W worst case for four nodes (J-10); open on Q-187 |
| psu_mega | Hut 0 Mega, BD20 light 1 | 7 to 12 V into the barrel jack | Floating required | Not chosen (P5-23). The isolator's 100 mA cannot run the Mega |
| psu_acc | EPICAC lamps | 5 V | Floating required; its 0 V joins the Mega's (inventory.toml:298) | Not chosen |
| Hub supply | USB hub H1 (J5 adapters, BOS-1) | Not chosen; must be a self-powered hub of 7 or more ports (PA-15) | Unknown | Not chosen |
| Rev H 24 V (one per machine) | Elevator, fridge, unloader, wall lift | 24 V; board fuse F1 3 A slow-blow | Floating not stated | Not chosen; motor currents not recorded (P5-44) |
| Fridge compressor relay box | Donor compressor, 120 V | Unnamed plug-in relay box | Earthed cord not stated | Open; D-377 statement of mains and refrigerant handling not met (P5-11) |

#### C.2.3 Isolation between the CSB1, the Pi and the Megas

The decided ground domains and barriers (P5-24, SR:234-247, corrected by PA-14 and PA-42):

The letter in brackets is the domain label used in Figure C2 and in review/physical-audit/isolation-domains.svg. Domain labels are not turnout names: the test oval's turnouts T1 to T4 are a different thing from domains [T1] and [T2].

| Domain | Figure C2 label | Contents |
|---|---|---|
| 1. Track | [T1] CS track and [T2] booster track | Rails, buses, frog feeds, the DCC tap inputs, CSB1 0 V. The command station track and the booster track are separate supplies, but loco wheels join them at every district gap (PA-42). |
| 2. Turnout nodes | [N] | The 12 V node supply secondary, the four turnout Megas, servos, lamps, reader and contact leads. |
| 3. CAN island | [C] | ISO1042 bus side at each node, the Cat5e chain, the SH-C30G gateway's CAN side. |
| 4. Hut 0 | [H] | Hut 0 Mega, psu_mega, BD20 light 1, EPICAC, psu_acc. |
| 5. Pi | [P] | Pi, display, hub, the upstream side of every isolator. |

| Between | Barrier | Rating recorded |
|---|---|---|
| Track and turnout nodes | 6N137 optocoupler on the DCC tap; frog relay coil to contact; BD20 transformer (that the BD20 adds no connection is to confirm, SR:62) | 6N137 5,300 V rms (Vishay) or 5000 VAC rms (onsemi); relay and BD20 not recorded or not published |
| Turnout nodes and CAN island | ISO1042, in parallel with the R1SX-0505 isolated supply | ISO1042 1060 Vrms; R1SX 1 kVDC (PA-42) |
| CAN island and Pi | SH-C30G, then Adafruit 2107 isolator | SH-C30G not rated (PA-44); 2107 not read (PA-14) |
| Track and Pi; hut 0 and Pi | Adafruit 2107 isolator | Not read. The records named the ADuM3160 at 2,500 V rms; the board uses ADuM4160 and ADuM5000 (PA-14) |
| Command station and booster | TLP2361 optocoupler on the booster's RailSync input (J110) | Not in the barrier table. The RailSync input resistor R115 is overdriven at 12 to 16 V (PA-24): an external series resistor of about 1.8 k, 0.25 W is required at J110 |

Physical joins that must not be made (P5-24, PA-7, PA-57, P5-9):

- No conductor joins the track domain to any other domain (P5-24 action).
- Domains 2 and 4 join if one BD20 output is wired to both a turnout Mega and hut 0. Which board reads each BD20 waits for this report (D-541, Q-178 part 6).
- A USB lead from the Pi or a PC into a turnout Mega on the layout joins the whole node 0 V group to that host. D-439: installed turnout Megas are flashed on the bench only, with the 12 V, DCC tap, frog feed and CAN unplugged; PA-57 adds unplugging the node 5 V link.
- A USB-C lead from a Rev H board's ESP32-S3-Zero to the Pi or a hub bypasses its ISO7742 isolator and back-feeds about 4.6 V into the host (PA-7).

What isolation does and does not do: it stops a track-side fault or a ground difference from reaching the Pi and breaks ground loops. It is equipment isolation, not a certified barrier for people, and it works only if nothing else ties the track side to the Pi or to earth (SR:41).

#### C.2.4 GFCI

- **Decided.** A GFCI on the outlet that mains cleaning tools use (D-327 item 1) and on the layout's switched power bar (D-331). D-451: GFCI is required for the full layout, not before the test oval's first power-on. D-522 L7 (03:24 UTC 2026-12-22 (20:24 Vancouver 2026-12-21, UTC-7)): GFCI covers the full layout; only the number of GFCI devices is open.
- **Fitted today.** UNVERIFIED (D-319 (b), task H-GFCI-check). The cleaning procedure on main states that no GFCI is fitted or confirmed (docs/SAFETY.md:70-71).
- **Leakage.** Each plug-in supply leaks a little current to earth, and a GFCI sees the sum. The GST40A lists up to 0.75 mA at 240 V; its 120 V figure is not stated (about half by scaling, UNVERIFIED). Ten to fourteen mains items may share the layout GFCI (P5-21). At full build-out, seven to nine GST supplies alone reach about 2.6 to 3.4 mA against a trip of about 4 to 6 mA (P5-415; both figures UNVERIFIED). Every supply added for growth beyond the build-out adds to that sum (D-569). No 120 V leakage register exists.
- **Effect of a trip.** A trip drops everything on that GFCI at once, including the Pi; a reset re-powers everything together. A GFCI reset counts as a power-on that needs the D-215 yes, and nothing may move on power-up (P5-21).
- **Full layout.** The supplies sit on circuit N17 with four K receptacles at 2400 mm above the floor (FS:145; breaker size not read). A plug-in GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41). D-542: no receptacle changes in the fit-out for now, so the floor-level GFCI receptacle for the fridge and a receptacle at the enclosure are not in scope (P5-415). The grouping is open (C.3.5).

#### C.2.5 Current limits, fusing and wire

| Item | Value | Status and source |
|---|---|---|
| CSB1 software trip | MAX_CURRENT, default about 5 A per output; KITT's setting is commented out | Set it explicitly in both builds: 2250 mA or less per output on any board with two outputs in use (PA-2; SR:3103) |
| CSB1 hardware trip | DRV8874 6 A minimum, 10 A typical, within about 3 us; retries every 2 ms in hardware | Fixed by the chip (J-7) |
| CSB1 J201 barrel jack | 5 A, 24 V | Limits each board's two outputs plus logic (PA-2) |
| Feeder wire | 20 AWG accepted where Cirkitt's check shows WARN; 24 AWG not used; 18 AWG was Ron's advice | Decided (D-566); the cable's real rating to be confirmed from the maker's datasheet before installation; the CEC governs in BC (UNVERIFIED). The Cirkitt check that reads WARN is in open PR #242, not on main (C.3.8) |
| District bus | 14 AWG twisted, one unbranched run per district, taps at the far end | Proposed (SR:3086-3109); far-end coin test is a commissioning gate: short current at least twice the trip setting (P5-19) |
| CSB1 track terminals | Accept 16 to 28 AWG | A pigtail to a terminal block per output (PA-23) |
| Turnout node fuse | 2 A fast-blow at each node | Proposed (JQ-1 (a), P5-409); not selective against a shared hiccup-mode supply (J-13) |
| Frog relay contacts | A short reaches 6 A minimum, 10 A typical before the hardware trip | State 10 A DC or more (P5-46); the frog relay rating waits for this report (D-541 (7), JQ-6, C.4.8) |
| Rev H board fuse | F1, Littelfuse 0452003, 3 A slow-blow | On the board (PR #160); about 2.3 A left for the motor (SR:1612) |

#### C.2.6 The track power stop, the master e-stop and the station e-stops

**What is decided.**

1. D-441 (07:14 UTC 2026-12-21 (00:14 Vancouver, UTC-7)): a latching TRACK POWER STOP is fitted and proven on the bench before the first live run, wired so that release cannot restore stored loco speeds. After a trip the district latches off, EX-RAIL sets its locos to speed 0, and power returns only on a person's command (no automatic retry). A CSB1-side Pi-alive expiry in EX-RAIL stops every loco when the Pi stops refreshing it.
2. D-509 (02:03 UTC 2026-12-22 (19:03 Vancouver 2026-12-21, UTC-7)): an e-stop at every station (elevator, unloader, lift, fridge, hatches, BOS) and a master e-stop for layout power. No e-stop runs through the Pi. Each station's e-stop removes that station's motor power directly; the master drops track and station power.
3. D-518 (03:04 UTC 2026-12-22 (20:04 Vancouver 2026-12-21, UTC-7)): an e-stop button inside the wellness room, as one of the station e-stops; every delivery run is a supervised live test.
4. Positions on the full layout, paper only, at about 1.2 m above the floor (FS:699-706): station e-stops ES1 loading station; ES2 unloading, wall lift and BOS-1; ES3 hatch 1; ES4 hatch 2; ES5 inside the wellness room. Layout candidate C3 adds reach stops ES6 at the oval's west end and ES7 near X 40, so that a button is within reach from any point (L5; FS:703-704). Phase 1 has ES1 to ES5 and the master only (SR:3070). The master e-stop is at the control enclosure.
5. The test oval today: one person and no e-stop are allowed (CLAUDE.md:56-57). The only stop that does not depend on the Pi is a hand on the track power cut (CLAUDE.md:66-70; docs/supervised-drive.md). Its physical form before the fault is not recorded (SR:467).

**What the physical audit found (PA-1, SAFETY).** As drawn, a stop that cuts a CSB1's DC input does not latch, and track power can return when it is released. Four paths restore power (SR:1628):

- The command station's ESP32 and USB chip keep running from the Pi's USB through the isolator (a diode joins USB power and barrel power on the board). After a DC cut the board either stays up with stored loco speeds or browns out and resets on the isolator's 100 mA.
- The DRV8874 disables below about 4.2 to 4.5 V on its motor supply and resumes by itself when it returns. On over-current it retries every 2 ms.
- DCC-EX 5.6.6 re-energises the track 40 ms after an overload, before an EX-RAIL handler can run.
- The booster re-powers its outputs when RailSync returns.

The only drafted stop is one mushroom button in one CSB1 DC lead (hardware/3d/control-enclosure/POWER.md:58-61 on the unmerged branch feature/control-enclosure at e4b7fd5; P5-2). Main's wiring record has the e-stop only as a placeholder, "what it cuts: ?" (hardware/wiring/kitt-system.toml:74-85). How the stop should latch is open on Q-181 (C.3.1).

**Station e-stop wiring (PA-30, MAJOR).** Each Rev H board needs two isolated contacts: a normally closed contact in J2 (motor power, 24 V, with inrush into the discharged 470 uF capacitor C1) and an isolated contact in J6 (the STOP input). Each J6 is fed from its own board's 3.3 V, so J6 inputs cannot share one loop. J6 runs at about 0.66 mA at 3.3 V, below the reliable level of many silver contacts, so its contacts must be gold-clad or rated for low-level switching. The firmware cannot see J2 open. ES2 alone needs four contacts. The proposed design is one relay per station, de-energised = stop, with isolated contacts into each J2 and J6. PR #160's README (line 20, "J2 is not the stop circuit") contradicts D-509 and needs updating.

**Consequences that the e-stop design must cover.**

- Opening J2 removes holding torque. The wall lift's lead screw is not self-locking and the fridge barrel back-drives (P5-38, PA-4). D-540 requires each machine to hold, or open in the case of the unloader plates, with power removed (C.4).
- The elevator firmware in PR #189 homes the cart at every power-up, so releasing the master e-stop starts motion with no reset by a person (PA-5).
- A station e-stop stops its own machine, not the train (P5-308). Trains are stopped by the master, by the reach e-stops ES6 and ES7 on the full build-out (candidate C3), and by the second person required on every full-layout live run. Phase 1 has ES1 to ES5 and the master only; e-stop reach along the kitchen legs is not shown and no reach distance is defined (P5-414, MAJOR: add an e-stop ES-K at the kitchen or lockers if the reach rule needs it; size the master relay for three DC contacts, one per CSB1 at full build-out).
- A welded master relay contact leaves power on: the master relay needs monitoring (SR:2760).
- The e-stop loop on the full layout is about 112 m of conductor, about 5.9 ohm on 22 AWG (SR:1622). Whether the master also drops the 12 V node supplies is open (C.3.6).

#### C.2.7 What the physical audit found not possible or unsafe as drawn (power)

From the audit summary (SR:1304-1312) and the power sums (SR:1598-1622):

| Finding | What is wrong | Change needed |
|---|---|---|
| PA-1 (SAFETY) | Stop on the CSB1 DC input does not latch | C.3.1 |
| PA-2 (SAFETY) | Booster can draw about 10 A through a 5 A jack | MAX_CURRENT 2250 mA or less per output |
| PA-3, J-1 (SAFETY) | Turnout node keep-alive part (2N7000, 200 mA) cannot switch the servo (about 1 A stall) or the lamp rail; the servo has no supply part | A G2R-2 DC5 relay contact after a dedicated 5 V accessory regulator per node, coil switched by the keep-alive timer |
| PA-4 (SAFETY) | Cutting Rev H motor power removes holding torque and does not open the unloader plates | D-540 mechanisms |
| PA-22, J-10 (MAJOR) | 12 V node supply undersized; its over-voltage protection latches until re-plugged | C.3.2 |
| PA-24 (MAJOR) | Booster RailSync input resistor overdriven at 12 to 16 V | External series resistor at J110, about 1.8 k, 0.25 W (about 4.8 mA at 15 V, computed) |
| PA-26 (MAJOR) | The command-station district detectors (test oval, D-440) have no 5 V supply and no designed read path | Separate floating 5 V supply, 3.3 V pull-ups and an edge-counting input on a free GPIO (D-440; the same constraint applies to PQ-403 (b) at full size) |
| PA-31 (MAJOR) | Rev H has no bulk capacitor ahead of J2; a live-plugged supply, or J2 run out to a distant e-stop, can ring toward the 38 V limit of its regulator (not measured) | Switch the 24 V supply on its mains side; scope VIN at hot-plug; bulk capacitance or a TVS at VIN in a later revision if needed. This bears on how a station e-stop opens J2 |
| PA-40, PA-41 (MAJOR) | No full-size 12 V distribution or GFCI design | C.3.3, C.3.5 |
| PA-15 (MAJOR) | Nine to twelve USB devices on four Pi ports; the 5 A supply is required | Self-powered hub of 7 or more ports |

#### C.2.8 Before the first power-on

The ordered list in SR:420-439 was written before D-451. It is repeated here with the changes that D-438, D-440, D-441, D-451 and D-553 make, and with the booster steps of the physical audit added. Nothing on this list is done unless it says so.

Each step is tagged. **Decided** means an owner decision requires it (the D-id is given). **Ron's proposal** means it comes from Ron's ordered list or a finding and no decision requires it. Under D-451 the owner declined Ron's condition 3 (protection fitted and tested, GFCI included, H2 settled), so the steps tagged as Ron's proposal are not conditions for power to return unless the owner adopts them.

| Step | What | Tag |
|---|---|---|
| 0 | The open cards behind PQ-1 to PQ-8 are answered or recorded as deferred (SR:422). Today: PQ-1 and PQ-2 answered on Q-126 (D-451); PQ-6 on Q-128 (D-440); PQ-7 and PQ-8 on Q-127 (D-441); PQ-3 open on Q-129 ("Not yet", C.3.5); PQ-5 deferred to this report on Q-130 (C.3.9); PQ-4, which SR:422 does not list, open on Q-131 ("Not yet", C.3.10) | Ron's proposal (SR step 1) |
| 1 | USB isolators bought and fitted in line on CSB1 to Pi and hut 0 Mega to Pi (and gateway to Pi when the gateway is connected); each supply's 0 V confirmed floating; nothing on the Pi header (D-267). Note: the CSB1 and hut 0 isolators have no purchase yes and are on no order list (P5-20); the gateway isolator is on the D-403 order list; one BOS-1 isolator is approved for purchase (D-520). Delivery of any of them is not recorded | Decided (D-451 reading (1), confirmed on Q-141; D-267) |
| 2a | H6 checks passed and recorded for anything from the fault that is powered again, with the four items P5-53 adds. The BD20 DCC test and 6313's decoder test need power and cannot pass before power returns (P5-53) | Decided (D-451 reading (2)) |
| 2b | The display cord type recorded and the H2 return path settled (SR:423; H6:4). The B5/B6 shorts investigated unpowered and the cause recorded (P5-33) | Ron's proposal (part of condition 3, which D-451 did not adopt) |
| 3 | The supply register complete, each supply with its mark, class, floating output, leakage and price in CAD, and the owner's purchase yes (P5-20). Q-012 was answered "Not yet"; its re-ask Q-130 is deferred to this report (C.3.9) | Ron's proposal |
| 4 | GFCI: not required for the test oval's first power-on; required on the full layout (step 17). Ron's advice was to fit and test it first | Decided (D-451) |
| 5 | The feeder connector at each CSB1 output fitted (a pigtail to a terminal block per output, PA-23). The cleaning and power-off procedure is on main (docs/SAFETY.md:66-71): done | Decided (D-327 item 3, D-436) |
| 6 | The test oval stop defined and wired so that release cannot restore stored speeds, proven on the bench before the first live run (P5-2); method open on Q-181 (C.3.1). D-441 places the proof before the first live run, not before the first power-on | Decided (D-441) |
| 7 | The written first power-on procedure approved through an owner-approved PR (P5-1) | Ron's proposal |
| 8 | The owner or the person at the hardware gives a yes in the session | Decided (D-215; D-451 reading (3)) |
| 9 | Each supply, unplugged from its load, reads DC 0 V open to the bar's earth pin (the method of P5-22) | Decided that 0 V is confirmed floating (D-451 reading (1)); the method is Ron's proposal |
| 10 | Power the Pi alone on its own supply | Ron's proposal |
| 11 | Power the command station CSB1 on its own floating supply, feeders unplugged, USB through the isolator. Run the reset bench check (main docs/lap-test.md:252-256), read the firmware version (H3), confirm power is off at start, record what happens when DC is cut with USB connected, and set MAX_CURRENT so that the main district, the programming track and the logic stay under the 5 A jack (PA-2). Under D-553 (2) the KITT CSB1 build is flashed later, so the CSB1's own Wi-Fi access point may come up at this power-on: do it with no rail connected or with the access point confirmed off by a scan | Ron's proposal (SR step 12; P5-2; PA-2); the Wi-Fi condition is Ron's note recorded in D-553 |
| 11a | Booster CSB1 (districts A1 and A2, D-440): booster configuration written (BOOSTER_INPUT 32, Wi-Fi off, MAX_CURRENT 2250 mA or less per output, PA-2); external series resistor fitted at J110 (about 1.8 k, 0.25 W, PA-24); no turnout block on A1 or A2 until the booster trip latch of P5-110 is fixed (J-7; PQ-104 on Q-164, C.3.7). D-567 (JQ-8 (a)) puts the test oval's turnout blocks on the command station's main district | Ron's proposal (PA-2, PA-24, J-7); turnout blocks on the main district decided (D-567) |
| 12 | Plug in the feeders with T3 and T4 in the non-shorting position or the B5/B6 feeders off, no loco on the rails, and only roster locos nearby. Run the coin test at the far end of every block: it must trip, with short current at least twice the setting (P5-19) | Ron's proposal (SR step 14), applying D-307 (only roster locos) and D-323 (B5/B6 shorts) |
| 13 | Connect the hut 0 Mega through its isolator, on psu_mega | Ron's proposal |
| 14 | Power the 12 V node supply. The nodes come up red with track power off, and show aspects only with track power on | Ron's proposal |
| 15 | Locos last, programming track first: read CV29 on every roster decoder and clear bit 2 (analog mode off) | Decided (D-438: done at the first decoder programming session) |
| 15a | Read 645's CV122 from the decoder and turn off "remember current speed" (P5-3) | Ron's proposal |
| 16 | Before the first live lap or drive: the district latch and ONOVERLOAD handling, the D-306 CHECKED gate and S24, and the D-400 latch expiry. Live lap testing with locomotives also waits for the train interlock | Decided (D-441, D-306, D-400, D-481) |
| 17 | On the full layout, in addition: GFCI fitted, TEST and RESET recorded, and the D-331 nuisance-trip test run with every planned load on | Decided (D-331, D-451, D-522 L7) |

### C.3 Open power items

Each item below gives the question, why it matters, the options with how each works, its pros and cons and its effect on the rest of the design, Ron's advice, and its D-527 status (whether the hardware as designed can physically do it). Options are quoted from the system-review.md entries named; the cards are the owner's dashboard cards. Under D-569 each option is also checked for growth beyond the 14-turnout build-out of D-554 (spare CSB1 outputs, supply margin, enclosure space, node count headroom); safety and D-527 come first. Each item ends with an "Expansion (D-569)" paragraph that says whether growth changes Ron's advice.

#### C.3.1 How the track power stop latches (SAFETY; Q-181, PAQ-1)

**Card status.** Q-181: the owner answered "Wait for stakeholder report" (06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7), D-533 list). Open.

**Why.** D-441 requires a stop that latches and cannot restore stored speeds on release. As drawn it does not (PA-1, C.2.6). This also decides how the master e-stop (D-509) acts on track power, because both open the same CSB1 leads.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Relay stop, VBUS-open USB lead, KITT firmware build | The master e-stop and the TRACK POWER STOP de-energise a latching relay or contactor with a DC-rated contact in each CSB1 J201 lead, reset by a separate manual button. The command station's USB lead has its 5 V wire (VBUS) open, so every cut reboots the CSB1 into AUTOSTART POWEROFF (main kitt/ex-csb1/myAutomation.ino:206-208). The booster stays off because the command station sends no DCC. A KITT build of CommandStation-EX does not retry after an overload | Deterministic; meets D-441's release condition and its no-auto-retry rule | A custom firmware build to keep up with DCC-EX releases; the command station drops off the Pi's USB at every stop; relay and contact ratings to choose | KITT services treat every stop as a link loss (D-001); bench test of P5-2 after the D-451 conditions. At full size the command station reboots at every stop, so the wellness reversing district PD-2 boots as PROG and must have its mode set and locked at every boot (SR:3324; PQ-401 on Q-194). The KITT build removes the overload retry but not the auto-reverse inversion of MAIN_AUTO (SR:3332) |
| (b) Relay stop and VBUS-open lead, stock firmware | As (a), without the firmware change | No custom firmware | An overload still re-energises the track 40 ms later, and the DRV8874 retries every 2 ms: D-441's no-auto-retry rule is not met | D-441 would need amending for overloads |
| (c) Cut the rail feeds instead of the DC input | Relay contacts in the track outputs | The CSB1 stays on USB | DCC returns with stored speeds on release, against D-441 | The P5-3 risk remains |
| (d) Wait for stakeholder report | Chosen on Q-181 | | | |

**Ron's advice.** (a) (SR:1809).

**D-527 status.** (a) and (b): possible with stated changes (relay and contact ratings, VBUS-open lead, and for (a) a firmware build), proven only by the bench test with USB connected (PA-1 action). (c): possible, but fails D-441.

**This report's reading (not a recorded note).** Stock CommandStation-EX 5.6.6 starts every output off (main kitt/ex-csb1/myAutomation.ino:201-203); the replacement boards' firmware version is unknown until it is read (H3), so power-off at boot is UNVERIFIED for them. Option (a) also needs its no-retry build flashed. Under D-553 (2) the KITT build is flashed after the first power-on, so the bench proof that D-441 requires before the first live run comes after that flash.

**Expansion (D-569).** The master relay needs one DC contact per CSB1 J201 lead: two in phase 1, three at full build-out (P5-414), and a fourth if growth adds a fourth CSB1 (SR:3102). Choosing a relay or contactor with a spare DC pole keeps that growth open; the part is not chosen or priced. Option (c) would need a contact in every track output, two per CSB1. Growth does not change Ron's advice.

#### C.3.2 The 12 V supply rule for the turnout nodes (SAFETY; Q-187 JQ-1, with Q-132)

**Card status.** Q-187: open. Q-132 (do D-403 and D-408 amend D-242 for the turnout nodes, and does hut 0 run on its own supply): the owner deferred it at 07:09 UTC 2026-12-21 (00:09 Vancouver, UTC-7), "wait until Ron is done ... Ron needs to propose a practical system after phase 5". JQ-1 and PQ-406 (C.3.3) are that proposal for the supplies.

**Why.** D-242 says every Arduino gets its own supply. D-403 approved "the 12 V accessory supply" in the singular, which makes the four turnout Megas one 0 V group: a barrier failure or a lead touching a rail would put track potential on the wiring of all four nodes, and nothing trips (P5-26). The four-node worst case is about 58.7 W (every servo stalled, every lamp lit, every reader field on) and the typical load about 20 W; the ordered GST40A12 is 40 W and would sit in its overload hiccup band, so all four nodes would cycle together (J-10). That is the safe direction, but it would happen in service.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) One GST60A12-P1J for T1 to T4 | One certified floating 60 W supply, a 2 A fast-blow fuse per node, after a bench measurement confirms the four-node worst case under about 48 W | One mains plug; matches PQ-10 (a) | 98 % of rating on the paper worst case, no margin; derating at 120 V not read | D-403 and D-408 recorded as amending D-242 for these nodes; one 0 V group |
| (b) Two GST40A12-P1J, two nodes each | Each supply feeds two nodes through fused radial pairs | About 73 % each on the paper worst case; one supply fault stops two nodes | Two mains plugs and twice the earth leakage; two 0 V groups, so a frog feed or BD20 lead between boxes on different supplies joins them | Pair the nodes so cross-box frog feeds stay within one supply (T1 with T4, T2 with T3) |
| (c) One certified supply per node (D-242 as recorded) | Four supplies | Full fault separation | Four plugs, four 0 V groups, more leakage on the GFCI | Every cross-box feed joins 0 V groups |
| (d) Wait for stakeholder report | | | | |

**Ron's advice.** (b), unless the bench-measured worst case is under about 48 W, then (a). All options fail in the safe direction (SR:2402). For hut 0, Ron's reading on Q-132: the EPICAC lights from psu_mega (barrel 7 to 12 V), the LEDs from a separate 5 V supply, USB for data only.

**D-527 status.** The GST40A12 as ordered is not possible (40 W against 58.7 W). (a) and (b) are possible with a stated change (J-10). (c) is not assessed separately in item J.

**Related, same card.** JQ-2 (servo powered only during a move, Peco spring holds the blades: Ron advises (a)) and JQ-3 (brown-out reset at 4.3 V by fuse: Ron advises (a)) are part of Q-187.

**Expansion (D-569).** JQ-1 decides the test oval's T1 to T4; D-569 concerns the full layout, where the node supplies are set by PQ-406 (C.3.3). On the test oval, (a) at about 98 % of rating on the paper worst case leaves no margin for an added node or added node load; (b) at about 73 % per supply leaves about a quarter of each supply's rating; (c) adds one supply per added node. Growth favours (b) or (c) over (a), which matches Ron's advice; it does not change it. Prices of the GST60A12 and a second GST40A12 were not read on a seller page (SR:2593, :2615).

#### C.3.3 Where the full-size 12 V node supplies sit (MAJOR; Q-195 PQ-406)

**Card status.** Q-195: open.

**Why.** The location decides the receptacles, the GFCI points and the run lengths. The nodes are constant-power loads: on a shared 14 AWG zone run of 15 to 25 m, two worst-case nodes is the limit; 18 AWG over 20 m to three worst-case nodes has no operating point (P5-409). Phase 1 needs four GST60A12 (five with hut fans and 8 turnouts, SR:3282); full build-out seven (eight or nine with fans).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Central at the enclosure | 4 (phase 1) to 7 (full) GST60A12 on the enclosure GFCI; 14 AWG zone runs with two worst-case nodes each; a 2 A fuse at each node | One GFCI point; works with D-542 (no new receptacles); supplies reachable for the over-voltage re-plug | 10 to 25 m runs; heat in the enclosure; leakage summed on one device (P5-415) | A raceway along the track for the 12 V pairs |
| (b) At K receptacles near node groups | Supplies at the receptacles at 2400 mm (FS:889) | Short runs | GFCI tests from a ladder (PA-41); no receptacle near T-W, T-L or T-A without new ones (D-542); several GFCI points | Depends on receptacle changes |
| (c) Wait for stakeholder report | | | | |

**Ron's advice.** (a) for phase 1; revisit (b) for districts PD-4 and PD-5 once receptacles can change (SR:3537).

**D-527 status.** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542).

**Linked.** If JQ-1 (c) (one supply per node) is chosen on Q-187, the supplies sit at the huts and need receptacles along the shelf. The node count in phase 1 depends on Q-190, which is deferred to this report (D-568, 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7)). The owner's earlier row (20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7)), superseded by D-568, leaned to (b): 8 turnouts with T-W and T-S laid fixed and dead until their nodes are fitted. Both cases (6 or 8 turnouts) are kept; the item stays open.

**Expansion (D-569).** Under (a) every GST60A12 added for growth goes in the enclosure, which at full build-out already holds three CSB1 and their supplies, the GFCI devices and possibly a UPS, with heat, ventilation and front access open (SR:3236); each added zone run also takes at most two worst-case nodes (P5-409). Under (b) supplies stand near the node groups, so far-end growth (PD-4, PD-5 and beyond) can be supplied locally, but only after receptacle changes, which D-542 keeps out of the fit-out for now. Growth does not change Ron's advice ((a) for phase 1, (b) revisited for PD-4 and PD-5); this report adds the condition that the enclosure design leaves space and a heat allowance for more supplies than the seven of the build-out. That cost is not estimated: the GST60A12 price was not read (SR:2593) and the enclosure is not designed.

#### C.3.4 The booster scheme at full size (MAJOR; Q-195 PQ-402)

**Card status.** Q-195: open.

**Why.** One CSB1 has two outputs. The full layout's first-pass plan has five districts (PD-1 to PD-5) plus a RailSync feed and a programming track (SR:3086-3098). The owner asked on 2026-12-21 whether the full layout needs a second or third CSB1 as a booster. A booster adds no new turnout control path, because each turnout node takes its DCC from its own district's bus (D-412). The constraint is that a booster trip is not yet latched, reported or restored (P5-110), and under J-7 no turnout block may be powered on a booster district until that is fixed.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) CSB1 boosters, one per two districts | Phase 1 one booster, full build-out two; each takes RailSync from the command station through a series resistor and runs a KITT booster script; MAX_CURRENT 2250 mA or less per output | Same board as the oval, so a booster can be re-flashed as the command station; 4-turn BD20 sensitivity kept; one supply each | About 4.5 A per board, two districts sharing one jack and supply (U-420); booster restore not designed (P5-110, Q-164); every turnout ends up on a booster output; RailSync checks (PA-24, PA-27) | Three CSB1 at full build-out; one master relay contact per board |
| (b) 8874 shields on booster CSB1 boards | Each booster gains tracks C and D on an EX-MotorShield8874 | Four districts per board | The shield covers the CSB1's RailSync, J111 and barrel jack positions (J110, J111 and J201), so stacking headers and clearance checks are needed (P-12); the shield's current-sense factor disagrees between sources (PA-58); the shield's jack limits C plus D the same way; BOOST on tracks C and D UNVERIFIED; one more supply per shield | Fewer boards, more supplies |
| (c) A commercial booster above 5 A with an electronic breaker per district | One booster, per-district breakers | One booster | The BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407); its RailSync input and breaker latching against D-441 UNVERIFIED; no part chosen | Detection rules change |
| (d) Wait for stakeholder report | | | | |

**Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered (SR:3475).

**D-527 status.** (a) possible with a stated change (PA-2, PA-24, P5-110, U-420); (b) UNVERIFIED (access to J110, J111 and J201, clearance, jack rating, BOOST on C and D); (c) not possible with 4-turn BD20 sensitivity.

**Interaction with a recorded decision.** D-567 (JQ-8 (a)) puts the turnout blocks on the command station's main district. At full size with one command station it cannot be followed: CS A is the RailSync feed and CS B is PD-2, which has no turnout. If PAQ-2 (b) is chosen (Q-183, deferred to this report), one district (PD-1 or PD-3) could move to CS A, at the cost that a short there drops every booster district after 100 ms (SR:3104, :3108; P5-127).

**Expansion (D-569).** The first-pass plan uses all four outputs of two boards in phase 1 and all six of three boards at full build-out; D-501 growth needs a fourth CSB1 or an 8874 shield (SR:3102), and SR:3356 recommends adding a booster for D-501 growth. Under (a) each added booster gives two districts for one CSB1 (about $190 CAD each: $380.85 CAD for two from the DCC-EX store, before tax, duty and shipping, D-384), one floating supply (not chosen) and one more master relay contact (C.3.1). Under (b) each shield adds two districts to an existing board (about $57.70 CAD per shield, Q-164 card) plus one supply, but its fit is UNVERIFIED. Under (c) one booster serves all districts, but it fails the 4-turn BD20 rule. Growth does not change Ron's advice: (a) is the growth path whose D-527 status is possible with stated changes; (b) is cheaper per district only if the UNVERIFIED points in its D-527 status pass a bench check. Each added booster district inherits P5-110 until the booster latch is fixed.

#### C.3.5 GFCI grouping (SAFETY, MAJOR; Q-129)

**Card status.** Q-129 (PQ-3): the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** Q-129 decides the grouping and the number of GFCI devices only: D-522 L7 already requires GFCI on the full layout. A Class A GFCI trips at about 4 to 6 mA (UNVERIFIED, P5-415). Candidate loads are two or three CSB1 supplies, the 12 V node supplies, psu_mega, psu_acc, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). A trip drops everything on that GFCI at once, the Pi included. The relay box is unnamed and the refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Everything on one GFCI bar, compressor included | One GFCI device for every load | One GFCI point | A compressor trip drops the layout and the Pi (SR:343); all leakage summed on one device (P5-21) | One reset re-powers everything at once (P5-21) |
| (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies | Two GFCI points (main docs/full-size-layout.md:282-283) | A compressor trip does not drop the layout and the Pi (SR:343) | D-542 keeps the floor-level fridge GFCI receptacle out of the fit-out for now | The fridge stands near its own protected outlet |
| (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one | Register first, then split | Leakage kept under the trip level on each device (P5-21) | Each GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41) | A 120 V leakage register is required before the count is fixed (P5-415) |
| (d) The compressor on an ordinary outlet | No GFCI for the compressor | None recorded | Leaves a modified mains appliance unprotected (SR:343) | Conflicts with D-522 L7 and D-451, which require GFCI on the full layout |

**Ron's advice.** (b), with (c) if the register calls for it (SR:343). PA-41 adds: a GFCI per receptacle group, the fridge on its own floor-level GFCI circuit, and N17 split as the electrician advises.

**D-527 status.** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).

**Expansion (D-569).** Every supply added for growth adds leakage to the GFCI it is on; at full build-out the GST supplies alone may reach about 2.6 to 3.4 mA (P5-415, UNVERIFIED). Under (a) one device reaches its limit first and every added load makes nuisance trips more likely. (c) scales: the register shows when a further split is needed, and D-522 L7 leaves the number of devices open. Growth does not change Ron's advice ((b), with (c) if the register calls for it); it means the register is kept up to date as loads are added. A plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (SR:39; P5-20).

#### C.3.6 Whether the master e-stop also drops the 12 V node supplies (SAFETY; Q-194 PQ-404)

**Card status.** Q-194: open.

**Why.** D-509 drops track and station power. It does not say whether the turnout and monitor nodes, and so their servos, lose power (item J gap G13, SR:2611).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Nodes stay powered | The master opens the CSB1 leads and the station relays only | Nodes keep reporting on CAN; dead districts already force signals red and drop lined confirmation (D-412); servos move only on commanded moves with JQ-2 (a) | A node fault can still move a servo during an e-stop | None on node design |
| (b) Nodes off too | Master contacts also open the 12 V supplies (mains or DC side) | Every motor in KITT stops | Every e-stop makes all nodes silent (all blocks unknown) and invokes the node passive state (J-5); restart inrush (J-36); more contacts on the master (4 to 9 supplies) | Longer restart procedure |
| (c) Wait for stakeholder report | | | | |

**Ron's advice.** (a), with servo power only during moves (JQ-2 (a)) (SR:3506).

**D-527 status.** Both possible; (b) needs master contacts rated for the supplies.

**Expansion (D-569).** Under (b) the master needs one more contact for every node supply added for growth (4 to 9 supplies before growth); under (a) growth adds nothing to the master. Growth does not change Ron's advice; it adds to the case for (a).

#### C.3.7 Restoring a booster district after a trip (SAFETY; Q-164 PQ-104)

**Card status.** Q-164: open. Included because it decides how D-441's district latch works on the booster districts.

**Why.** D-441 says power returns only on a person's command. The booster sees only RailSync, so it cannot tell a person's restore from a reconnect, and the documented booster script re-powers on RailSync by itself (P5-110).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Restore from the command station | A person switches track power off and on at the output that feeds RailSync, with every loco e-stopped first | No extra hardware at the booster | Also drops and restores the command station's main district (and the programming track if the whole board is cycled); a supply cycle may reset the CSB1 (with USB through the isolator: UNVERIFIED); meets D-441 only with that output's auto-retry disabled (PQ-111) and the RailSync pair fixed in place | Ties every booster restore to the command station |
| (b) Restore at the booster | A person presses the booster's own reset button (SW101) or a wired reset, with every loco e-stopped first; the booster script must not power on from RailSync alone | The restore is tied to a person at the booster; the main district and programming track are not touched | Whether EX-RAIL on the booster can hold its outputs off until a local input is UNVERIFIED | A reset button within reach of each booster |

Restoring automatically when RailSync returns would conflict with D-441 and is not offered (PQ-104, SR:901-906).

**Ron's advice.** (b), once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a) (SR:906).

**D-527 status.** Not stated in PQ-104. The reset button SW101 is on the board (main hardware/parts/ex-csb1.toml:25); whether the booster script can hold its outputs off is UNVERIFIED until the bench check.

**Expansion (D-569).** Under (b) each added booster brings its own reset button, which must be within reach; under (a) every booster restore also drops and restores the command station output that feeds RailSync, whatever the number of boosters. Growth does not change Ron's advice.

**Other parts of the same card.** Q-164 also asks PQ-111, where RailSync comes from (MAJOR, P5-127): (a) an 8874 shield on the command station with track C as the feed (about $57.70 CAD, or none if owned); (b) B2's output, recorded as a departure, with auto-retry off; (c) Q-128 option B, replacing D-440. Step 2 advised (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c); the physical audit, which found the pin conflict, now advises PAQ-2 (b) for the test oval (Q-183; D.2.3, E.1.1). It also asks PQ-117, what happens on a dead district (P5-109): (a) stop trains in and towards it only; (b) e-stop every loco and power off that output; (c) power off every output. Ron advises (b) until EX-RAIL knows which loco is in which district. PQ-116 is set out in D.2.12 and PQ-123 in D.2.11; both are in the register, E.1.1.

#### C.3.8 Feeder wire size (decided: D-566, Q-191)

Decided 20:13 UTC 2026-12-22 (13:13 Vancouver, UTC-7): **20 AWG accepted where Cirkitt's check shows WARN** (rating UNVERIFIED), against Ron's advice of 18 AWG. 24 AWG stays a FAIL and is not used; 22 AWG (OK at its 5.00 A limit, no margin) was not picked. Conditions recorded with the decision: Cirkitt's check still reads WARN for 20 AWG; the real rating of the cable actually bought (insulation temperature, stranding, bundling with the return) is confirmed from the maker's datasheet before installation (D-527); the CEC governs in BC, which is not confirmed here (UNVERIFIED). The check's trip ceilings follow NEC 240.4(D), a US reference (Q-191 card).

**State of the check.** The check is not on main. It is in PR #242 (open at 388ef24; the owner's approval row is still needed, D-566). PR #244 (per-wire checks, stacked on #242, open at 08a9ec9) marks mains wires NOT CHECKED, so the check says nothing about 120 V wiring. PR #250 (check thresholds as adjustable settings, stacked on #244) is open at 0425bd6; its review state is in Section B (B.5). Card Q-192 (SAFETY, open) decides whether a value looser than the recommended range is refused or accepted and flagged: under its option (c), short_margin can go down to 1.0, which removes the WARN band that D-566 accepts, and a 5.6 A predicted short against a 5 A trip would read OK (Q-192 card). Ron advises Q-192 (a), refusing looser values. Q-192 is set out in B.5.5 and listed in C.4.8.

#### C.3.9 Certified products only (SAFETY, MAJOR; Q-130, PQ-5)

**Card status.** Q-130 is the re-ask of the rest of Q-012, which was answered "Not yet" on 2026-12-20. The owner deferred Q-130 at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7): "all of it, no home-built mains wiring included, waits for Ron after Phase 5". This report is that point. Open.

**Why.** D-242 and D-327 already assume certified plug-in supplies with floating outputs, but no decision states the rule, and the supply register that would apply it does not exist (P5-20). Only the GST40A12 has its floating output confirmed from a datasheet (P5-22). The fridge barrel's donor compressor (D-377) is home-modified mains equipment.

The question: once the supply register is ready, adopt certified plug-in products only (cUL, CSA or cETL), one supply per job, a fuse per low-voltage branch and no home-built mains wiring?

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Yes, with the D-377 donor compressor as the one named exception, subject to the #172 statement | The rule applies to every supply and mains item; the compressor is allowed only as D-377 records, with the mains and refrigerant handling stated in #172 before any build | Writes down what D-242 and D-327 already assume; the exception is named, not open-ended | The compressor stays a modified mains appliance; its relay box is unnamed and its refrigerant unknown (P5-11) | The register (P5-20) lists mark, class, floating output, leakage and CAD price for each item; D-403's shared 12 V supply with a fuse per node fits "one supply per job" only if turnout control counts as one job (SR:353) |
| (b) Yes, and revisit D-377 | As (a), with the donor compressor reconsidered | No modified mains appliance in KITT | Reopens a recorded decision; the fridge design (#172) changes | Fridge cooling is redesigned |
| (c) Not yet | No rule | None recorded | The register and the first power-on list (C.2.8 step 3) have no rule to check against | None |

**Ron's advice.** (a), decided before the first power-on (SR:353).

**D-527 status.** Not stated in PQ-5. The register does not exist and G-certified-psu has no output on record (P5-20).

**Expansion (D-569).** The rule applies to every supply added for growth in the same way; it sets no ceiling. Growth does not change Ron's advice.

#### C.3.10 The old Pi supply (SAFETY; Q-131, PQ-4)

**Card status.** Q-131: the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** D-401 adds the official 27 W supply unless the old CanaKit supply (model not recorded) passes H6. The old supply was in the fault path. A supply can power up correctly with a degraded internal insulation barrier, and no H6 step tests that (P5-12).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Buy the official 27 W supply and retire the old one | New supply, about $18.68 CAD (Q-131 card) | Removes a supply from the fault path whose isolation cannot be tested | Small cost; the 27 W product page names no certification mark and its conformity documents were not read (P5-22) | The Pi is earthed only through a 3-prong display cord, if any, because the 27 W supply has a two-pin plug (PA-56) |
| (b) Reuse the old supply if it passes H6 | H6 functional check, then reuse | No purchase | H6 cannot test internal isolation (P5-12) | Model and earthing still to be recorded |

**Ron's advice.** (a), because H6 cannot test the old supply's internal isolation (SR:348; Q-131 card).

**D-527 status.** Both possible.

**Expansion (D-569).** No effect on growth.

#### C.3.11 Summary of the power items

| Item | Card | Status | Ron's advice |
|---|---|---|---|
| Track power stop latch | Q-181 (PAQ-1) | Open, waits for this report | (a) |
| Node 12 V supply rule | Q-187 (JQ-1), Q-132 | Open; Q-132 deferred to Ron's proposal | (b), or (a) if measured under about 48 W |
| Full-size node supply location | Q-195 (PQ-406) | Open | (a) for phase 1; enclosure space and heat allowance for growth (D-569) |
| Booster scheme | Q-195 (PQ-402) | Open | (a), P5-110 fix as a gate; growth by a fourth CSB1 |
| GFCI grouping | Q-129 (PQ-3) | Open ("Not yet"); GFCI on the full layout already required (D-522 L7) | (b), (c) if the register calls for it |
| Master e-stop and node supplies | Q-194 (PQ-404) | Open | (a) with JQ-2 (a) |
| Booster district restore | Q-164 (PQ-104) | Open | (b) after a bench check, otherwise (a) |
| Certified products only | Q-130 (PQ-5) | Deferred to this report (Q-130); Q-012 "Not yet" | (a), before the first power-on |
| Old Pi supply | Q-131 (PQ-4) | Open, "Not yet" (Q-131) | (a), replace it |
| Feeder wire size | Q-191 | Decided (D-566): 20 AWG where WARN; check in open PR #242 | Was 18 AWG |

### C.4 The fail-safes and safety considerations

#### C.4.1 Safety principles

These rules apply to every part of KITT. Each is a recorded decision or a rule in main's CLAUDE.md.

1. **Unknown counts as occupied** (D-001; CLAUDE.md:40-41). Nothing automatic enters an occupied or unknown block, in any mode. An ambiguous sensor state means STOP and alert. Unknown turnout clearance counts as fouled (CLAUDE.md:42-43). D-567 (JQ-5 (a), 20:17 UTC 2026-12-22 (13:17 Vancouver, UTC-7)): a block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent.
2. **No separation by timing** (D-222). Two trains are never kept apart by timing alone; two-train runs wait for per-block detection. In the beer chain design every release between a train and a machine is a sensor or a person (Ron's step 3 design, review/phase5-steps-3-5/step3-beer-chain-safety.svg; D-425, D-510 (2)); this extension is a design rule, not a separate decision.
3. **Every stop works without the Pi** (D-509). No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK. KITT LINK is not a safety device (CLAUDE.md:75). The CSB1 is the sole authority for track power and motion (D-001).
4. **Passive safe states** (D-540). Every machine has a passive safe state proven with power removed: a spring or weight opens the unloader plates; a brake, self-locking stage or counterweight holds the elevator, the wall lift and the fridge barrel; each is shown under rated load with 24 V removed before any motor run.
5. **People on live runs** (CLAUDE.md:56-57; docs/SAFETY.md:61-62; D-518). The full layout needs two people and e-stop access for every live test, with start and end announced. On the test oval one person is allowed and no e-stop is required; Ron reads D-441 and D-509 as applying on the test oval too (P5-502), to confirm with the owner (A.1.2). Every delivery run is a supervised live test; the person answers the checklist, ON and GO prompts (D-498).
6. **Power ban** (D-215, D-451). Nothing is powered until the conditions are met, and each power-on needs a yes from the owner or the person at the hardware.
7. **USB only to the Pi** (D-267). Nothing on the Pi's header pins; every Pi link behind an isolator.
8. **No live laps with locomotives** until the train interlock is developed (D-481).
9. **Debug mode never bypasses** the e-stop, the stop sequence or power-off on a fault (CLAUDE.md:49-50; D-510 (3)).

#### C.4.2 The layers

![Figure C3. KITT fail-safe layers](fig/C3-failsafe-layers.svg)

Figure C3: fig/C3-failsafe-layers.svg. The stage-by-stage view of the same protections along the beer chain is in review/phase5-steps-3-5/step3-beer-chain-safety.svg.

The layers, from the most direct to the one that depends most on software:

1. **Hardwired e-stops.** A person opens a circuit by hand. Master: track and station power. Station: that station's motor power (D-509, D-518).
2. **Track power stop.** Latches track power off; release cannot restore stored speeds (D-441).
3. **District latch after a trip.** A tripped district stays off until a person restores it (D-441).
4. **CSB1 Pi-alive expiry and lined-latch expiry.** EX-RAIL on the CSB1 stops every loco when the Pi stops refreshing it; a route set by the Pi expires on its own (D-441, D-400). The Pi-alive expiry stops a hand-driven train when the Pi stops; the lined-latch expiry does not (I-19, I-7).
5. **Turnout node keep-alive.** A hung node goes passive: servo, lamps and frog feed off, points on the spring, signals dark or red (D-397, D-329, D-412).
6. **Track cut-outs.** A siding section dead unless its machine is in the safe position (D-506; PQ-301 proposed).
7. **Passive safe states.** Machines hold or open with no power (D-540).
8. **Pi checks.** Occupancy from fresh detectors, a block occupied while a turnout in it is not lined, its frog is dead or its node is silent (D-567), arrival checks, leg and hand-off gates (D-001, D-213, D-222, D-425).
9. **People.** Supervision, confirmations, e-stop reach (D-518, D-498).

A train driven by hand from the CSB1 console bypasses the Pi and every Pi gate (D-425, P5-39). It is stopped only by the e-stops and the track power stop (layers 1 and 2), a district trip (layer 3), the Pi-alive expiry when the Pi stops (part of layer 4) and the track cut-outs (layer 6). A further protection outside the layers is D-438: analog (DC) mode off on every decoder, so a steady DC level on a district cannot drive a loco past every software stop (P5-5).

#### C.4.3 Stops that must work without the Pi or KITT LINK

From system-review.md step 5 (SR:3673-3685).

| Stop or protection | Decision | State | Covered in |
|---|---|---|---|
| Master e-stop: drops track and station power | D-509, D-522 L5 | Drafted only as one stop in a CSB1 DC lead (POWER.md on feature/control-enclosure); main records it as a placeholder (hardware/wiring/kitt-system.toml:74-85); does not latch as drawn; phase 1 reach along the kitchen legs not shown (P5-414) | PA-1; Q-181; P5-414 |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | D-509, D-518 | Not designed: one relay per station, contacts into each Rev H J2 and J6 | P5-40, PA-30 |
| Latching track power stop, proven on the bench before the first live run | D-441 | Not built | PA-1, P5-2 |
| District latch-off after a trip; power back only on a person's command | D-441 | Not built; booster districts cannot latch or report | P5-3, P5-110; Q-164 |
| CSB1-side Pi-alive expiry; lined latches expire in EX-RAIL | D-441, D-400 | Not built; needs one standing CSB1 writer | P5-103; Q-163 |
| Turnout node keep-alive: node passive, points on the spring | D-397, D-408 | Not built; the switch part is not buildable as drawn | J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom, fail-safe | D-506, D-510 (1) | Not built | P5-13, PA-8 |
| Machine passive safe states, proven with power removed | D-540 | Not built | PA-4, PA-5 |
| Test oval today: a hand on the track power cut | Owner acceptance of 2026-12-11, not a D-id (CLAUDE.md:66-70) | The only Pi-independent stop on the test oval, for the supervised drive | docs/supervised-drive.md; P5-2, P5-4 |

Rules for KITT LINK that follow from D-509 and CLAUDE.md:75 (SR:3694-3698, rules 1 to 3): no stop is wired to the Pi or decided by KITT LINK; any e-stop state KITT LINK shows is an indication only, read from a contact on a board already on a Pi link (open on Q-197 PQ-501); KITT LINK's software stops are labelled as software stops and never presented as the e-stop.

#### C.4.4 Every interlock and fail-safe

From system-review.md step 3 (SR:2718-2745). "Pi offline" says whether it still acts when the Pi has stopped. "Hand-driven train" says whether it stops a train driven by hand from the CSB1 console.

| Id | Interlock or fail-safe | Where it acts | Pi offline | Hand-driven train | Status |
|---|---|---|---|---|---|
| I-1 | Train held at the loading spot until STATE BOTTOM follows LOADED (D-265, D-294) | Pi leg gate | No new leg starts | No | Decided; run service not built |
| I-2 | Loading siding cut-out: open unless the cart is at the bottom, open on a broken wire or failed relay (D-506) | Relay in the siding feed | Yes | Yes | Decided; relay, coil supply and second pole not designed; a welded contact is not detected (BC-306) |
| I-3 | Cart at bottom holds a train off the Pi (D-510 (1), in principle) | The D-506 cut-out, or a CSB1 input every leg checks | Yes | Cut-out: yes; CSB1 input: routes only | Method to evaluate; a CSB1 input has no pin (P5-301) |
| I-4 | Far stop beam through a siding node with a per-beam test, failing to stop (D-517) | EX-RAIL | Yes | No | Decided; node and CSB1 input not designed |
| I-5 | Timeout on the near and far beams | EX-RAIL | Yes | No | Proposed; sketch not written |
| I-6 | Arrival check: far beam, fresh BD20, RFID tag, speed 0, no unexpected block | Pi | No new step | No | Proposed; readers and BD20 paths open |
| I-7 | Lined confirmation with latch expiry, IR foul check, reservation (D-249, D-400, D-001) | EX-RAIL with a Pi-set latch | Latch expires | No | Decided; not built |
| I-8 | Every block known EMPTY by a fresh BD20; no timing separation (D-001, D-213, D-222) | Pi dispatcher and EX-RAIL reservation | Reservation only | No | Decided; a cut section reads clear (P5-305) |
| I-9 | Fridge releases only after STATE ARMED | Pi | Nothing released | n/a | Sketch only; the protocol's example releases before ARMED |
| I-10 | Fridge door interlock, thermistor range fault, compressor minimum off time (D-437) | Fridge board | Yes | n/a | Decided; not designed |
| I-11 | Unloader moves only after the Pi confirms the train stopped; plates open and clear otherwise, proven by a fail-safe sensor (D-425, D-511 (3)) | Pi and unloader board | Plates stay open | No | Decided; "train stopped" undefined (P5-306) |
| I-12 | Not-home hold at the CSB1 or the station node, checked by every leg (D-511 (4)) | EX-RAIL | Yes, if a CSB1 input | Routes only | Decided; no CSB1 pin |
| I-13 | Next leg held until S7 reads clear (D-425) | Pi | No new leg | No | Decided |
| I-14 | Gondola at top and empty before the roll-off (PA-10) | Pi | Unloader does not start | n/a | Through the Pi only |
| I-15 | Hand clear before the lift moves | Lift board | Lift stops | n/a | Open, asked of riley316 |
| I-16 | Hatch OPEN proven and fresh before entry; never closes on a train | Open (Q-155) | Open | Open | Deferred to task R-wall-hatch (D-502) |
| I-17 | Station e-stop: removes that station's motor power (D-509) | Relay per station into J2 and J6 (PA-30) | Yes | Not the train (P5-308) | Decided; not designed |
| I-18 | Master e-stop: drops track and station power (D-509) | Master relay | Yes | Yes | Decided; does not latch as drawn (PA-1, Q-181) |
| I-19 | Pi-alive expiry stops every loco (D-441) | EX-RAIL | Yes | Yes | Decided; not built |
| I-20 | No station moves after power-up or RESET until the Pi has confirmed the train state (D-510 (2)) | Station firmware | Nothing moves | n/a | Decided; the elevator firmware breaks it (PA-5, P5-304) |
| I-21 | A station debug mode never bypasses the hand and pinch protections (D-510 (3), D-504) | KITT LINK and firmware | n/a | n/a | Decided; not built |
| I-22 | Passive safe state, proven with power removed (D-540) | Each machine | Yes | n/a | Decided; no mechanism designed except riley316's plate study |
| I-23 | Every delivery run supervised; ON and GO answered by a person; on the full layout two people and e-stop access (D-518, D-498; CLAUDE.md:56-57) | People | n/a | n/a | Decided; the full-size test order does not yet state the two-person rule (review/delivery-bod-check-2026-12-22.md MAJOR 6) |
| I-24 | Unloading siding cut-out: feed closed only with the plates open and clear, a pickup key switch at RUN and the ES2 relay energised (PQ-301 (a)) | Relay in the unloading siding feed | Yes | Yes | Proposed; UNVERIFIED (BC-307, BC-309); open on Q-193 |
| I-25 (report) | A block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent (D-567, JQ-5 (a)) | Pi occupancy and EX-RAIL reservation | Reservation only | No | Decided 2026-12-22; not built |
| I-26 (report) | Analog (DC) mode off on every loco decoder (CV29 bit 2 off), re-checked after any decoder reset (D-438) | Each decoder | Yes | n/a: it stops motion from a steady DC level, not a DCC command (P5-5) | Decided; done at the first decoder programming session (C.2.8 step 15) |

I-25 and I-26 are added by this report; they are not in the step 3 table (SR:2718-2745), which was written before D-567 and does not list D-438. For I-25 the "Pi offline" and "Hand-driven train" cells follow I-8, the occupancy rule it extends; that is this report's reading. No entry in this table is recorded as built or tested.

#### C.4.5 Pinch and fall hazards

From system-review.md step 3 (SR:2780-2795). Every figure is an estimate from a model or a design note, not a measurement.

| Id | Hazard | Figures (estimate, source) | Covered by | Open |
|---|---|---|---|---|
| H-1 | Unloader plates close on a hand | Up to about 48 N for up to about 2.5 s; about 3.3 N left on power cut, freed by hand at about 3.7 N (riley316's model, #173) | D-482, D-511, D-535, D-540 | Release links left off for bench testing only (D-535) |
| H-2 | Wall lift basket crushes a hand at the pickup opening | Lead screw force up to about 460 N before losses at 0.59 N.m (P5-303) | Nothing decided for the lift; the D-540 hold can keep a trapped hand trapped | PQ-304 on Q-193 |
| H-3 | Elevator cart, belt and ramp | 150 mm/s mid-shaft (PR #189 main.py:98) | D-510 (2) | Guarding UNVERIFIED; homing at power-up (PA-5) |
| H-4 | Fridge barrel | Inside the box; motor and switches on the warm side (#172) | D-437 door interlock | Door interlock not designed |
| H-5 | Fingers between the train and station parts | 2.5 mm to the gondola and 3.3 mm to the tower legs at 193 mm track offset (#173) | None | P5-315, PQ-301 |
| H-6 | Hatch slab on a hand or a train | Slab of 356 g; about 2.4 N on a train (#173 comments, riley316) | None | R-wall-hatch (D-502) |
| F-1 | Can falls at the elevator top transfer with no car present | Rail at about 2.30 m (D-523); can about 0.37 to 0.39 kg | Pi arrival check only | PQ-303 on Q-193 |
| F-2 | Can released at the fridge outlet with the cart off the bottom | Outlet height not recorded | Pi sequence only (I-9) | P5-311 |
| F-3 | Can thrown from the car at a stop, or on a curve over people | Deceleration momentum set to 0 (myAutomation.ino:97-99) | L22 containment, required over desks, kitchen island, lounge and pool table (D-531, D-532) | Can retention on the car not designed (P5-302) |
| F-4 | Can rolls off the unloader with no gondola under it | Not quantified | Pi only | PA-10 |
| F-5 | Gondola rises with a can or a hand in it when the empty beam fails clear | Not quantified | None | PA-9: break-beam sensors read clear on a broken wire |
| F-6 | Person on a step reaching to the car at about 2.30 m at the first full-size runs | D-511 (1), D-519, D-524 | ES2 in reach (FS:701); two people | A dead siding during the pickup needs the key switch of PQ-301 (a) |

#### C.4.6 Single points of failure

From system-review.md step 3 (SR:2747-2763). "Fails toward" says whether the failure leaves the system safe.

| Point | What depends on it | Effect when it fails | Fails toward |
|---|---|---|---|
| Raspberry Pi 5 | Every hand-off between stations and every leg start | Nothing new starts. Machines in motion finish their step, because no firmware stops on Pi silence today | Safe once the D-545 link specs are in firmware; unsafe today |
| Powered USB hub H1 | Every J5 adapter and the BOS-1 isolator | Every machine link lost at once | As above |
| Command station CSB1 | All track power and motion | Track power off; EX-RAIL tasks lost; safe start needed | Safe, if the stop latches (PA-1) |
| Run service and dispatcher | Sequencing | No new leg | Safe |
| Far stop beam at each spot | The stop | A missed stop ends on the timeout; a receiver stuck at "beam seen" is caught by the per-beam test | Safe as designed |
| Elevator bottom switch | The elevator's IN1 input and the D-506 relay (two contacts on one actuator) | A stuck actuator reads "at bottom" on both: the cut-out closes with the cart up | Unsafe: common cause (PA-8) |
| BD20 path (hut 0 Mega or turnout Mega) | Arrival check, block EMPTY | Blocks UNKNOWN, trains held | Safe |
| CAN gateway | RFID and turnout states | UNKNOWN, trains held | Safe |
| Each station board and its 24 V supply | That station | Station stops; passive state required | Safe only with the D-540 mechanisms |
| Master e-stop relay | Track and station power | A welded contact leaves power on | Unsafe without a monitored relay |
| D-506 loading cut-out relay | The dead loading siding while the cart is off the bottom | A welded contact leaves the siding live with the cart up, undetected | Unsafe: needs a force-guided relay with a monitored auxiliary contact, or a contact read-back before each GO (UNVERIFIED, BC-306) |
| Proposed unloading cut-out relay (PQ-301) | The dead unloading siding | As above | Unsafe unless monitored (UNVERIFIED, BC-307) |
| Supervising people (two at full size) | Every live run | Run cannot continue | Safe |

Power items that add single points of failure: one 12 V supply for all four turnout nodes (all four drop together, C.3.2); one GFCI for the whole layout (a trip drops the Pi with everything else, C.3.5); one booster supply shared by two districts (whether it holds one district up during a short on the other is UNVERIFIED, SR:3109).

#### C.4.7 What a person must confirm

From SR:2765-2778.

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | Two people: one at the pickup or station, one with e-stop reach watching KITT LINK; start and end announced | CLAUDE.md:56-57; docs/SAFETY.md:61-62 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1) |
| Start a run | Checklist, ON and GO answered by a person; CHECKED typed | D-498; CLAUDE.md:56-58 |
| Unloading | Types TAKEN until the unloader is commissioned | D-511 (1) |
| Make the unloading siding dead before reaching in | Pickup key switch at PICKUP, if PQ-301 (a) is chosen | PQ-301 (proposed, UNVERIFIED) |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | P5-102 |
| Restore track power after a trip | A person; no automatic retry | D-441 |
| Each power-on, including a GFCI reset | The owner or the person at the hardware | D-215, D-451; P5-21 |

#### C.4.8 Open safety cards in other sections that bear on the fail-safes

| Card | Question | Where it is set out |
|---|---|---|
| Q-193 | Unloading siding cut-out (PQ-301), can-fall protection (PQ-303), wall lift pinch (PQ-304), how station holds reach the CSB1 (PQ-305) | Beer chain section; SR:2915-2987 |
| Q-194 | Wellness reversing section (PQ-401), proof that PD-2 is live (PQ-403), master e-stop and node supplies (PQ-404, C.3.6), turnouts over desks (PQ-405) | Full-size layout section; SR:3443-3540 |
| Q-197 | KITT LINK e-stop indication (PQ-501) and the KITT LINK work before the first live run (PQ-503) | KITT LINK section; SR:3941-4047 |
| Q-180 | Rev H J5 and J3 share one connector part: a J5 serial lead fits the motor connector and would put up to 24 V motor output on the Pi side (PA-6); waits for this report (D-551) | Physical audit section; SR:1862-1872 |
| Q-187 | Servo holding and brown-out (JQ-2, JQ-3) | C.3.2 |
| Q-190 | Phase 1 with 6 or 8 turnouts. Deferred to this report (D-568, 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7)); the owner's earlier row, superseded by D-568, leaned to (b), 8 turnouts. Both cases are kept | Section A (A.5); C.3.3 |
| Q-196 | SAFETY. PQ-502: who watches the train on the full layout. (a) operator at KITT LINK and an escort who walks with the train within reach of the route e-stops; (b) one person who walks with the train (against the two-person rule); (c) operator with wired USB route cameras plus the second person. Ron advises (a). Bears on C.4.1 principle 5, C.4.7 and layer 9 | Section B (B.9); SR:3941-4047 |
| Q-192 | SAFETY. Cirkitt check settings: whether a value looser than the recommended range is refused. Under option (c) short_margin can drop to 1.0 and remove the WARN band that D-566 relies on. Ron advises (a) | Section B (B.5.5); C.3.8 |
| Q-164 | SAFETY. Besides PQ-104 (C.3.7): PQ-111, where RailSync comes from (MAJOR, P5-127), and PQ-117, what happens on a dead district (P5-109) | C.3.7; Section D (D.2.3) |
| Q-183 | MAJOR. PAQ-2: RailSync source and the command station's spare pins; (a) 8874 shield as a dedicated RailSync output, (b) RailSync from B2's terminal. Ron advises (b) for the test oval. Answered "wait for the stakeholder report" at 06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7). PAQ-2 (b) is also what would let one full-size district move to the command station (C.3.4) | Section D (D.2.3) |
| No card (JQ-6) | SAFETY. Frog relay rating, deferred to this report by D-541 (7). (a) accept the G2R-1-E for both frog relays with the switching rule (only the enable contact makes and breaks frog current; the route relay changes over only with the enable open) and the firmware delays; 16 A continuous against 6 to 10 A pulses; NC rating not listed by UL and CSA; contact wetting below 100 mA, so a periodic frog continuity check. (b) a heavier relay: no advantage found; larger coil and part. Ron advises (a) | SR:2438-2444; C.2.5 |

## D. Communications and physical possibility (D-527)

This is a paper review: nothing has been bought, built, wired, flashed or powered for it (D-215 as amended by D-451).

This section answers the following.

1. How does each part of KITT talk to each other part, and why is it arranged that way? (D.1)
2. Which communication choices are still open, and what are the options? (D.2)
3. Can the proposed hardware actually be connected as designed, considered as one whole system? (D.3, the owner's standing rule D-527)

Sources: the coordination branch system-review.md, Phase 5 step 2 "Communications" (system-review.md:471-1112), "Physical connections audit" (system-review.md:1277-1882), item J (system-review.md:1884 onward) and steps 3 to 5; the dashboard question cards; main at 01e24ed for the current code. Identifiers are listed under "How to read this report". Anything not verified is marked UNVERIFIED.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: CSB1; DCC; EX-RAIL; RailSync; District; Pi; USB isolator; CAN; Turnout node; Gateway; Listen-only; Latch, "lined"; Route c; BD20; Rev H, J5; BOS-1; Station bus; Port owner; Hut 0; EPICAC; Glacier Station; 8874 shield; PN532; SPI, I2C, UART; VBUS; Open collector; Physical possibility.

### D.1 Communications as designed

#### D.1.1 The rules that shape every link

The link design follows from these owner decisions.

1. **One authority for motion.** The command station CSB1 is the only device that moves trains or throws turnouts (D-001, D-228). No node and no Pi service commands a turnout on its own (D-228). A person may throw a turnout by hand from the Throttle at the Pi's own screen; that command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
2. **Commands out one way, feedback back another.** Commands leave the CSB1 as DCC on the rails (speeds, throws, signal aspects; D-228, D-320, D-412). The only proof that a command was acted on is the node's point contacts, reported on CAN (system-review.md:485).
3. **The Pi connects only through its USB ports** (D-267). Nothing is wired to the Pi's header pins. Ron's reading of D-267 is that no Pi-to-board link can be wireless; D-553 (1) turns the radios off on every layout board, with 13.56 MHz RFID sensing allowed.
4. **Every Pi link to a layout board crosses an isolation barrier.** USB isolators for the command station and the hut 0 Mega (D-327), for the CAN gateway (D-400 (3)) and for BOS-1 (D-503, D-520); the Rev H boards use their own ISO7742DWR on J5 (D-333).
5. **The CAN gateway only listens** and sends no heartbeat; the nodes do not depend on hearing it (D-400 (2)).
6. **No safety stop travels over a Pi link.** Every e-stop is hardwired and none runs through the Pi (D-509). Where the Pi takes part, its silence is what stops things: each machine stops by itself when the Pi falls silent (D-267, D-545 (2); D-540 for the passive hold when power is removed), and the CSB1 stops every loco and withdraws "lined" when the Pi stops refreshing it (D-441, D-400 (1)).
7. **Unknown counts as unsafe** (D-001). A link that is silent, stale or swapped counts as unknown; unknown blocks count as occupied.
8. **One owner per port, fixed names, identity first.** Every KITT USB device gets a fixed name and its identity is checked before the first write; J5 and BOS-1 adapters have a serial number (FTDI or CP2102N class); every machine and BOS-1 link has a written link spec before use (D-002, D-545).
9. **The Pi is not a server.** It joins the office network by Wi-Fi as a client only, with no SSH and a firewall that blocks every incoming connection (D-544); no screen-sharing server (D-553 (3)).

#### D.1.2 Diagram

Figure D1 (fig/D1-links-test-oval.svg) shows the links on the test oval with their medium, connector, logic level and isolation; the district presence detectors appear only as a note in the command station box, and D.1.3 gives their row. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/data-links.svg (every data link with its connector) and review/physical-audit/isolation-domains.svg (every ground domain and the barrier between it and the Pi).

![Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation](fig/D1-links-test-oval.svg)

*Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation. File: fig/D1-links-test-oval.svg.*

#### D.1.3 Every link on the test oval

Who talks to whom, what each link is for, and what happens when it fails. "Today" means main at 01e24ed and the parts in hand; nothing below is powered. The station bus, a full-size option, is listed after the table.

| Link | Ends: who talks to whom | What travels, and in which direction | Medium, connector, logic level | Isolation | If it fails | Today |
|---|---|---|---|---|---|---|
| Command station serial (L-2) | Pi and command station CSB1 | Pi to CSB1: allowlisted DCC-EX text commands (speed, power, status), and later the `</ LATCH id>` and Pi-alive refresh (D-249, D-441). CSB1 to Pi: replies, power state, turnout echoes | USB-A to USB-C at the CSB1 (CH340C), 115200 baud, CSB1 logic 3.3 V; lead with VBUS open required (L-2, PA-1) | Adafruit 2107 #1 (D-327); its chip ratings not read (PA-14, U-1) | End of file gives LinkDown; nothing reopens; a loco keeps its speed (accepted gap). The Pi-alive expiry that would stop it is not built (P5-103, P5-136) | Port by kernel name /dev/ttyUSB0, held by "whichever program has it open" (main CLAUDE.md:81); isolator not fitted |
| Booster serial (L-14, L-37) | None in operation | Flashing only | USB-C, from a PC through its own isolator | n/a | Opening its port resets the booster (P5-135) | No Pi link: not possible (no port left, and an unisolated lead joins the A1/A2 track to the Pi) |
| RailSync (L-25) | Command station output to booster J110 | The DCC waveform the booster amplifies; one-way | Twisted pair under 0.5 m; from B2's terminal as drawn (PQ-111 open) | TLP2361 optocoupler at the booster input, 3750 Vrms | Booster turns its outputs off after 100 ms unless a handler says otherwise; the DCC-EX documented script re-powers on RailSync return (P5-110); a B2 short also drops A1 and A2 (P5-127) | Booster script not written; input resistor overdriven at 12 to 16 V (PA-24) |
| DCC on the rails | CSB1 outputs to every loco decoder | Speeds, functions, e-stop packets; one-way | Rails | Floats with each CSB1 supply (D-327) | A district with power and no DCC reaches no decoder with any stop (P5-109) | Not audited physically (L-100, UNVERIFIED) |
| DCC tap to each node (L-49) | District bus far end to each turnout node's 6N137, into Mega D3 | Accessory packets (throws) and signal aspects; one-way | 22 AWG twisted pair | 6N137 optocoupler, 5000 to 5300 Vrms | A dead district gives signals red and nothing lined (D-412); an edge count can read PWM or noise as live (P5-108; PQ-116 open, D.2.12) | Tap parts on no order list (PA-21) |
| Turnout CAN chain (L-41 to L-44, L-114) | Four turnout nodes to the gateway | Point position, IR foul state, district live, node health, RFID tags, and BD20 state if PQ-115 (a) is chosen; nodes to Pi only | Cat5e, RJ45 to NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND), 125 kbit/s proposed, 120 ohm at each end, about 5 to 7 m | ISO1042 at each node: 5000 Vrms for 1 minute, 1060 Vrms working (P-18, system-review.md:1349; step 2's map, system-review.md:522, quotes the working figure), with its R1SX supply in parallel (1 kVDC 1 s, PA-20); isolated island (D-397) | No message set, freshness rule or node id rule exists (P5-105, P5-106); on CAN loss the Pi unlatches at expiry (P5-117) | No node firmware; no CAN code on the Pi (main 01e24ed: no can0, AF_CAN, SocketCAN or gs_usb in services, deploy, kitt or firmware) |
| Gateway to Pi (L-3) | SH-C30G to the Pi, as network interface can0 | Every CAN frame, received only | USB-A to USB-B (1 m lead supplied) | 2107 #2 plus the gateway's own barrier, whose rating is not published (PA-44) | can0 disappears on USB loss; listen-only is not restored after a replug unless configured (P5-115) | Not bought; nothing sets listen-only |
| Hut 0 Mega (L-4) | Pi and hut 0 Mega 2560 | Mega to Pi: occupancy and tag lines every 1 s; Pi to Mega: lamp letters and '?' | USB-A to USB-B (16U2), 115200 | 2107 #3 (D-327) | Occupancy stale at 5 s and counted occupied; DTR reset after 3 s of silence (system-review.md:524) | Owned by mega_feed at /dev/ttyACM0 (main CLAUDE.md:82); isolator not fitted |
| BD20 outputs (L-50) | Each BD20 to the Mega that reads it | Block occupied or clear | Wire; open collector read with a pull-up | BD20 transformer, not rated | An open lead reads CLEAR; the D-378 loop-back test is not designed (L-51 UNVERIFIED) | Landing open: hut 0 (merged O&M) or the turnout Mega (D-456); PQ-115 and D-541 (6) wait for this report |
| Rev H J5, four machines on at least five boards (L-10; the unloader needs a second board, L-68, BC-310) | Pi and the elevator, fridge, Glacier Station unloader (two or more boards) and wall lift boards | Pi to board: GO, STOP, RESET, STATUS, PING. Board to Pi: heartbeat every 1 s, state, and the unloader's train release and interlock data (D-425, D-481) | USB from hub H1 (7 to 10 devices with every Rev H board, U-318) to one USB-to-serial adapter per board, then an XH-4 lead to J5 (VISO, GND_ISO, TXO, RXI), 3.3 V TTL, 115200 | ISO7742DWR on each board, 5000 Vrms (D-333) | No Pi heartbeat in the protocol yet; RESET makes the cart home (P5-102). Each board must reach its own safe state on Pi silence (D-267, D-545 (2)) | No Pi service exists. J5 and the motor connector J3 are the same part (PA-6, Q-180 open); the only written J5 table is Rev G and would damage a Rev H isolator (PA-29) |
| BOS-1 (L-11) | Pi and the order station | Station to Pi: card taps (requests). Pi to station: OK, NO, DONE, CANCEL, TEST. Heartbeat both ways every 1 s | 2107 #4, then a 3.3 V USB-to-serial adapter, 3-wire TTL, 9600 8N1, adapter VCC not connected | 2107 #4 (D-503, D-520) | Station goes offline after 3.5 s; a late answer can put station and Pi out of step (P5-138); display and request only, no actuator | 2107 #4 not fitted; until it is, the perfboard link departs from D-267 (step 1 P5-45). Perfboard works on the bench; board v1 cannot be fitted or run behind the isolator (L-12, L-81, PA-33) |
| Keyboard and mouse (L-13) | Operator to Pi | Typed answers to the run's ON and GO prompts | USB HID on hub H1 | Pi domain | n/a | Wired keyboard advised; PQ-118 waits for this report (D-544 (4)) |
| Display (L-18) | Pi to the KITT LINK screen | Picture only | Micro-HDMI to HDMI | A 3-prong display cord earths the Pi through the HDMI shield (PA-56) | n/a | Screen position waits for this report (D-543) |
| Pi network (L-17) | Pi to the office network | Outgoing only: git fetch, NTP, Claude sessions | Wi-Fi client (D-544), Ethernet allowed | n/a | No layout input may arrive over a network (P5-132) | Interface decided: Wi-Fi client (D-544); coverage at the enclosure UNVERIFIED (L-17) |
| District presence detectors (L-33 to L-35) | One 6N137 detector per district (B2, A1, A2; D-440) to the command station CSB1 | District live or dead, for EX-RAIL; one-way | 6N137 output to a direct header pin (IO4, IO13, IO18 or IO26, without the 8874 shield, L-34) or to a 3.3 V I2C expander on Qwiic (with the shield, L-35) | 6N137 optocoupler | A polled expander cannot count edges and can keep a stale "live" (P5-108); see D.2.12 | Not designed and not on the BOM (P5-32); detector supply not possible as drawn (L-33: no 5 V at the CSB1); read path possible with a stated change (L-34, L-35); system-review.md:519 |
| Hut 0 I2C (L-97) | Hut 0 Mega to the PCA9685 temperature bar (0x43) and the planned EPICAC boards | Bar and lamp data, Mega to boards | I2C | None (one board group) | 3 ms timeout, outputs dark (OE), retry each second; no safety output after D-421 (P5-146) | UNVERIFIED: no area checked pins, pull-ups, supply or OE (L-97; system-review.md:527) |
| Grove 125 kHz reader (L-98) | Grove 125 kHz RFID reader to hut 0 Serial2 | Tag reads, reader to Mega | UART on hut 0 Serial2; VCC 4.75 to 5.25 V | None (hut 0 group) | Not analysed; listed by PA-48 as a link no audit area checked | UNVERIFIED: current and connector pitch not published (L-98; system-review.md:524) |
| Turnout Mega SPI (L-41, L-45) | Each turnout Mega to its MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24), as drawn | CAN frames to and from the controller; tag reads from the readers | SPI on D50 to D52; 6-core shielded reader leads to the block ends | None between the readers and the MCP2515 | A reader or lead fault silences the node on CAN (P5-118) | As drawn not possible (level margin and clamp current, J-14); readers on HSU proposed (D.2.6); system-review.md:528 |

**Full-size option, not a test oval link.** Station bus (L-82, L-113): the Pi and the order stations and machines at full size; requests and commands, with the Pi transmitting; RS-485 or a second CAN segment on Cat5e; an isolated adapter at the Pi (not chosen, L-110). Option only (D.2.7 (c)).

Links that are not designed at all: the wellness room hatch command path (Q-155, deferred by the owner to research task R-wall-hatch, D-502); a camera "from the beer train" named in a systemd unit, which implies a radio on a moving train (main deploy/systemd/system/kitt-camera.service:2; L-99 UNVERIFIED; against D-553). The track lift is no longer in the design (Q-168, D-524, 03:25 UTC 2026-12-22, 20:25 Vancouver 2026-12-21, UTC-7).

#### D.1.4 Who talks to whom

- **Commands.** A person at KITT LINK or an EX-RAIL sequence asks the command station CSB1. The CSB1 sends DCC on its outputs. The booster repeats it from RailSync. Decoders and turnout nodes act on it. The Pi only sends allowlisted strings over its USB link; the allowlist is widened only through a PR the owner approves (D-255). A person may throw a turnout by hand from the Throttle at the Pi's own screen; the command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
- **Turnout feedback.** Each node reports its sensed position on CAN. The gateway passes every frame to the Pi without sending anything back. The Pi sets the CSB1 latch for a turnout only from a fresh report of that position (D-249, P5-104). EX-RAIL moves a train through the turnout only while that latch is set.
- **Occupancy.** BD20s report to whichever Mega reads them. Today that is hut 0 over USB, and no designed path takes occupancy to EX-RAIL (P5-107; D.2.1). Under D-567 (JQ-5 (a)) a turnout block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent; the rule goes into the Pi's occupancy.py and the EX-RAIL path (system-review.md:2054).
- **Machines and BOS-1.** The Pi and each board talk on their own isolated serial link, with a heartbeat each way and a written link spec (D-545). Each board decides its own safe state on silence.
- **What the Pi never does:** transmit on the turnout CAN chain (D-400 (2)), command a turnout on its own (D-228; a hand throw by a person from the Throttle is allowed, D-548), act as a stop (D-509), take a layout input over a network (P5-132), or accept incoming connections (D-544, D-553).

#### D.1.5 The listen-only gateway (D-400)

**How it works.** The SH-C30G receives every frame on the CAN chain and transmits nothing: no data, no acknowledgement, no error frame. The nodes broadcast their state on a fixed period whether or not anyone listens.

**Why.** D-228 makes the CSB1 the only authority; a gateway that cannot transmit cannot command a node. D-400 (2) removed the gateway heartbeat, so no node function depends on hearing the Pi.

**What it means for the rest of the design:**

1. The Pi cannot send anything to the nodes. Street lamps are switched by a clock on each node (D-555), not by the Pi. Block lights 2 to 4 at full size have no data path (D.2.9). D-545's "heartbeat each way" cannot be met literally on CAN (D.2.5).
2. Pi silence is covered at the CSB1, not at the nodes: the lined latch expires on its own (D-400 (1)) and the Pi-alive expiry stops every loco (D-441). Neither is built; DCC-EX latches have no expiry of their own (review/route-c-check-2026-12-22.md section 5).
3. A listen-only device does not acknowledge frames. With only one node powered, its frames get no acknowledgement and it retransmits without end; bring-up and commissioning need at least two active nodes (PA-52, P5-105).
4. Listen-only is a setting on the Pi, not a property of the adapter (P5-115). A replug can bring can0 back in normal mode. The design therefore needs a deploy file that brings can0 up only in listen-only mode at 125 kbit/s, a start-up check that refuses to run otherwise, no transmit socket in any Pi service, and node firmware whose receive filters reject every frame (P5-115, P5-116). Nothing on main does any of this yet.

#### D.1.6 No safety stop travels over a Pi link

| Stop or safe state | How it acts | Role of the Pi | Source | Status |
|---|---|---|---|---|
| Master e-stop | Drops track power (both CSB1 DC inputs) and station power, hardwired | None | D-509 | Not designed. A DC cut alone does not latch: the CSB1 runs on from USB, its driver resumes and the booster re-powers on RailSync (PA-1; Q-181 open, PAQ-1). Whether it also drops the 12 V node supplies is open (Q-194 PQ-404): with the nodes powered, CAN reports continue after a stop; with the nodes off, every block reads unknown after every stop (system-review.md:3495-3504) |
| Station e-stops ES1 to ES7 | An NC contact in each Rev H J2 (motor power) and an isolated contact in J6 (the firmware stop input) | None; showing their state on KITT LINK is open (D.2.10) | D-509, D-518, PA-30 | Not designed; needs one relay per station (PA-30) |
| Latching TRACK POWER STOP | Hardwired; release must not restore stored speeds | None | D-441 | Not designed (PA-1) |
| Machine safe state on Pi silence | Each board stops and latches by itself; passive safe state proven with power removed; unloader plates open, can lowered | Pi silence triggers it; no Pi command needed | D-267, D-511 (2), D-540, D-545 | Protocol has no Pi heartbeat yet (P5-102) |
| Pi-alive expiry on the CSB1 | EX-RAIL stops every loco when the Pi stops refreshing it | The refresh keeps trains running; its absence stops them | D-441 | Not built; needs one standing CSB1 writer (P5-103) |
| Lined latch expiry | EX-RAIL drops "lined" unless refreshed | As above | D-400 (1) | Not built |
| Node fail-safe | Dead district gives red and no "lined"; the keep-alive drops servo, lamps and frog on a hang | None | D-397, D-412 | The ordered 2N7000 cannot switch the servo or lamp rail (PA-3) |
| Station holds at the CSB1 | Stop beams and the unloader's not-home hold checked by EX-RAIL | Meant to work with the Pi offline | D-511 (4), D-517 | No physical path to the CSB1 yet (P5-301; D.2.8) |

Rule: the Pi may refuse a start, and may add a stop request (a stop moves nothing, D-495), but no stop depends on the Pi or on a Pi link working.

#### D.1.7 Loss of DCC against loss of CAN

From P5-117 (system-review.md:702-708):

| Case | What happens | What stops a train |
|---|---|---|
| DCC lost at a node, CAN working | No throws, stale aspects, signals red, "lined" lost; the node reports its district dead on CAN (D-412) | Nothing new moves through that turnout; locos already in a powered district with no DCC are reached only by removing power (P5-109) |
| CAN lost at a node, DCC working | The node keeps acting on DCC; its reports stop; the Pi unlatches at expiry and EX-RAIL withdraws the proceed | Needs a running Pi or the D-400 CSB1 expiry (not built) |
| Both lost, or CAN lost with the Pi down | No reports, no Pi | Only the D-441 Pi-alive expiry stops a moving train; the D-400 expiry withdraws "lined". Neither is built |

If the BD20s land on the nodes (D.2.1 option (a)), a CAN loss is also an occupancy loss, and every affected block counts occupied. Under D-567 (JQ-5 (a)) a turnout block counts occupied whenever its node is silent, whichever board reads its BD20, so a CAN loss at a node makes that node's turnout blocks occupied under every D.2.1 option.

#### D.1.8 What exists on main today (01e24ed)

Checked at 01e24ed (PR #92 merged 20:46:39 UTC, 13:46 Vancouver, UTC-7, D-570). #92 changes only Cirkitt files (docs/cirkitt-designer.md, docs/link-monitor.md, services/pi_services/cirkitt_dcc.py, cirkitt_gui.py, cirkitt_scope.py and two tests); the lines cited below read the same as at 8f52c19.

- The port table lists two links: the CSB1 at /dev/ttyUSB0 and the hut 0 Mega at /dev/ttyACM0 (main CLAUDE.md:81-82).
- The udev rules file has only commented examples, so no fixed device names exist (main deploy/udev/99-kitt-devices.rules:8-17).
- No Pi code reads CAN (no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware).
- The Throttle refuses `</ LATCH>` and `</ UNLATCH>` (main services/pi_services/throttle_modes.py:278-279).
- The command station config sets ENABLE_WIFI false and leaves MAX_CURRENT commented out (main kitt/ex-csb1/myConfig.h:21, :28). It takes effect only once flashed, which D-553 (2) puts after the first power-on.
- Step 2 found that nothing on main could drive a train (live laps and drives refused in code, the Throttle window a dry run) at main 3aeddf1, apart from prog_reader's `<R>` read, which pulses the motor of a loco on the programming track (system-review.md:485). Not re-checked at 01e24ed: UNVERIFIED for the current head.

### D.2 Open communication items

Each item gives the question, why it matters, the options (how each works, pros, cons, effect on the rest of the design), Ron's advice, the D-527 physical status and the card status. Where Ron's advice changed between reviews, both are given and the later one is marked current.

Each item also has an **Expansion (D-569)** line. D-569 amends D-525: every proposal and every piece of Ron's advice is checked against how easily the full-size layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)): spare inputs and outputs, bus length and node count headroom, and routes that can be extended at the far end. Where growth changes the advice, the line says so. Safety rules and D-527 still come first (D-569).

| Item | Card and part | Severity | Card status | Ron's advice (current) | D-527 status of the advised option |
|---|---|---|---|---|---|
| D.2.1 How block occupancy reaches EX-RAIL | Q-163 PQ-115; D-541 (6) | SAFETY | Open | (a) BD20s on the turnout Megas, expiring "block clear" latch | Possible with a stated change |
| D.2.2 Where "lined" comes from (route c) | Q-163 PQ-103 | SAFETY | Open (desk check returned 03:44 UTC, 20:44 Vancouver 2026-12-21, UTC-7) | A now, supervised runs; keep B physically possible | A possible; B possible only without the 8874 |
| D.2.3 RailSync source and CSB1 spare pins | Q-164 PQ-111; Q-183 PAQ-2 | MAJOR | Q-164 open; Q-183 waits for this report (D-539) | PAQ-2 (b): RailSync from B2's terminal on the test oval | Possible with a stated change |
| D.2.4 CAN cable pinout | Q-189 JQ-14 | MAJOR | Open | (a) NMRA S-9.7.1.1 with pass-through | Possible with a stated change |
| D.2.5 CAN link spec | Q-189 JQ-15 (and JQ-16) | MAJOR | Open | (a) written spec, heartbeat node to Pi only | Possible with a stated change |
| D.2.6 Where turnout readers connect | Q-165 PQ-110; Q-183 PAQ-3; Q-167 PQ-112 | MAJOR | Q-165 open; Q-183 and PQ-112 wait for this report | Oval: readers on Serial1 to Serial3 (HSU). Full size: reader nodes on CAN | Possible with a stated change |
| D.2.7 Full-size machine links and USB reach | Q-184 PAQ-6; PQ-114 (Q-044) | MAJOR | Q-184 waits for this report; PQ-114 deferred to after Phase 5 | Decide the enclosure position first; then station hub first, station bus long term | Possible with a stated change |
| D.2.8 How station holds reach the CSB1 | Q-193 PQ-305 | SAFETY | Open | (b) relay cut-outs where possible, plus (a) an isolated input board | (a) UNVERIFIED parts; as drawn not possible (BC-301) |
| D.2.9 Block light data at full size | Q-195 PQ-408 | MAJOR | Open | (a) DCC accessory commands decoded by each node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| D.2.10 E-stop indication on KITT LINK | Q-197 PQ-501 | MAJOR | Open | (a) station states over J5, status contacts on the master and track power stops | Parts UNVERIFIED (HW-6) |
| D.2.12 What "district live" means | Q-164 PQ-116 | SAFETY | Open | (a) live only on valid decoded DCC packets | Nodes: possible with a stated change; CSB1 side UNVERIFIED |

#### D.2.1 How block occupancy reaches EX-RAIL (Q-163 PQ-115, SAFETY)

**Question.** How does block occupancy reach EX-RAIL, and where do the test oval BD20 outputs land?

**Why it matters.** Route sequences on the CSB1 check that the blocks ahead are clear, and main CLAUDE.md:19 requires EX-RAIL to stay safe with the Pi offline. No designed path takes occupancy to EX-RAIL; today it reaches only the Pi, through hut 0, and only as a best-effort tap to KITT LINK (P5-107, system-review.md:632-646). The landing point differs between records: the merged O&M wires the BD20s to hut 0; D-456 puts each BD20 in the turnout box nearest its feeder. The owner also deferred "which board reads each BD20" to this report (D-541 (6)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) BD20s on the turnout Megas, expiring latch | Each BD20 lands on the Mega in its own box (D32, D33) on a short lead and is reported on CAN in the turnout's state frame. The Pi sets a positive, expiring "block clear" latch per block on the CSB1 under the P5-104 rules | Pi offline: every block counts occupied and nothing runs (fails safe, D-001); no new CSB1 inputs; short BD20 leads | Occupancy then depends on the Pi and the CAN chain; EX-RAIL has no occupancy with the Pi offline, only "occupied". Against the J-5 action that no occupancy input depend on a turnout node's power (system-review.md:2060); under D-567 (JQ-5 (a)) a node power loss reads its blocks occupied, so the failure is toward stopping | Needs the CSB1 broker (P5-103) and latch writer rules (P5-104); a CAN loss is an occupancy loss (P5-117); occupancy depends on node power (D-541 (6), J-5). At full size, blocks with no turnout need a block or monitor node on CAN (P5-130; step 4 monitor nodes M-PD1 and M-PD2, system-review.md:3182-3183) | Possible with a stated change: external 10 kohm and 0.47 uF per BD20 (L-50); loop-back UNVERIFIED (L-51) |
| (b) Also wired to CSB1 inputs | As (a), and each BD20 output EX-RAIL needs is also wired to a CSB1 input through an optocoupler powered from the CSB1 side | EX-RAIL keeps occupancy with the Pi offline | Needs CSB1 inputs: about 5 free header pins without the 8874 shield, none with it (P5-301, PA-25); 3.3 V pins, not 5 V tolerant; leads across the table | Competes for the same pins as route c, district detectors and station holds (D.2.2, D.2.3, D.2.8); an isolated input board (PQ-305 (a)) could take them | Not possible as drawn; possible only with an isolated input board or expander (P5-301, BC-301) |
| (c) BD20s on hut 0, no EX-RAIL path | As the merged O&M (#147) | Already documented | EX-RAIL has no occupancy with the Pi offline; long BD20 leads from the turnout boxes to hut 0 beside the feeders; an open lead reads CLEAR | mega_feed needs a defined consumer interface, separate from the tap (P5-107) | Possible with a stated change (L-4, L-50); hut 0 budget not summed (PA-43) |

**Ron's advice.** (a) for the test track (system-review.md:990). It fails to "occupied" with the Pi offline and needs no new CSB1 inputs; (c) leaves EX-RAIL blind.

**D-567 and the J-5 action.** Item J asks that D-541 (6) be settled so that no occupancy input depends on a turnout node's power (J-5, system-review.md:2060), and option (a) puts every BD20 on a turnout node. D-567 (JQ-5 (a), answered 20:17 UTC, 13:17 Vancouver, UTC-7) makes a turnout block count occupied while any turnout in it is not lined, its frog is dead or its node is silent, until the turnout is proven again and the BD20 reads clear (system-review.md:2054). A turnout block therefore counts occupied whenever its node is silent, whichever board reads its BD20. Ron's reading: with D-567, a node power loss under option (a) gives "occupied", which is the direction D-001 requires; the J-5 action is met in its effect, and the owner settles D-541 (6) with this card.

**Expansion (D-569).** Option (a) grows by node. At full size each block's BD20 is read by the nearest node and reported on CAN (system-review.md:636); blocks with no turnout node are read by monitor or reader nodes on the same chain (M-PD1, M-PD2). Detection grows from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042), and each added node uses 6 m of the CAN length allowance (P5-410). Option (b) does not grow: each BD20 that EX-RAIL reads takes a CSB1 input from the same pool of about ten header pins (UNVERIFIED, U-301) as route c, the detectors and the station holds, unless an isolated input board with an expander is added (U-302 UNVERIFIED). Option (c) has no full-size form: mega_feed's occupancy lines need a CAN replacement at full size (system-review.md:636). Expansion does not change the advice; it adds weight to (a).

**Status.** Q-163 open (PQ-115). D-541 (6) waits for this report (D-533).

#### D.2.2 Where "lined" comes from: route c (Q-163 PQ-103, SAFETY)

**Question.** D-249's first build has the Pi set "lined" on the CSB1 from the node's CAN report; route c was to be the later upgrade so this works with the Pi offline. Which way for "lined"?

**What the route c desk check found** (review/route-c-check-2026-12-22.md, from the DCC-EX 5.6.6 source and the EX-CSB1 board files):

1. Route c is not a product. DCC-EX has the command station side only (a text protocol, `<L>`, on a command stream) and documents no adapter board, firmware or price. Route c therefore means a KITT-built listener on the CAN chain that writes "lined" events to the CSB1.
2. The CSB1's only spare serial port is Serial2 on IO16 and IO17, which reach the Uno-style header at D11 (J107 pin 7) and A5 (J112 pin 6). They are 3.3 V and not 5 V tolerant. With the EX-MotorShield8874 fitted, those pins drive track D, so the adapter cannot connect.
3. A DCC-EX latch never expires on its own, so a dead adapter fails unsafe exactly like a dead Pi. The D-400 latch expiry is needed whichever way "lined" comes.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| A. No route c | The Pi's CSB1 port owner sets `</ LATCH>` from node reports (D-249 first build), with the D-400 expiry | No new hardware; already decided | Pi software is the only source of "lined" (P5-104); trains wait whenever the Pi is down | Runs through turnouts stay supervised (PQ-103 (a), step 2) | Possible (uses L-2) |
| B. KITT-built adapter on Serial2 | A Nano or Mega with an isolated CAN transceiver, listen-only, writes `<L index>` to IO16 and IO17 at 115200 through a level shifter | EX-RAIL hears "lined" with the Pi offline; nodes unchanged | New board and firmware; expiry still needed; adapter power from the CSB1 header UNVERIFIED | Excludes the 8874 shield, so RailSync cannot come from track C (D.2.3) | Possible with a stated change without the shield (L-29); not possible with it (L-30) |
| C. KITT-built adapter over the CSB1's Wi-Fi | Same adapter with an ESP32 on the CSB1's Wi-Fi command port | No CSB1 pins used | Wi-Fi in a safety path; Wi-Fi `<L>` use is an inference from code | Against D-553 (radios off on every layout board) | Not possible (L-31) |
| D. Nodes speak LCC or CBUS to a third-party adapter | The Megas send OpenLCB or CBUS events; an adapter passes them on | Standard buses | No DCC-EX-documented adapter found; large firmware change | Replaces KITT's own CAN message set (P5-105) | UNVERIFIED: no adapter identified |

**Ron's advice.** Drawn from the recorded advice: A for the first build with runs through turnouts supervised until a Pi-independent source exists (PQ-103 (a), system-review.md:899), and keep B physically possible by taking RailSync from B2's terminal (PAQ-2 (b), D.2.3). C is not advised (L-31). The card itself, re-issued after the desk check, states no advice between A and D.

**Expansion (D-569).** A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249). B adds one listen-only device to the CAN chain (L-32), uses the CSB1's only spare UART (Serial2) and two of its header pins, and rules out the 8874 shield on the command station (D.2.3). Expansion does not change the advice.

**Status.** Q-163 open: "PQ-103 back with the route c desk check (03:44 UTC)", 03:44 UTC 2026-12-22 (20:44 Vancouver 2026-12-21, UTC-7).

#### D.2.3 RailSync source and the command station's spare pins (Q-164 PQ-111, Q-183 PAQ-2, MAJOR)

**Question.** Where does the booster's RailSync come from, given that the command station's spare pins are also wanted for route c, the district detectors and the station holds?

**Why it matters.** D-412 requires a dedicated command station output for RailSync. D-440 uses both command station outputs, for district B2 and the programming track. The physical audit found that the 8874 shield (which would add outputs C and D), route c and direct district detector inputs cannot all be fitted (PA-25).

| Need on the command station | With the 8874 shield | Without the shield |
|---|---|---|
| Dedicated RailSync output (D-412) | Yes: track C (L-28) | No: RailSync shares B2's terminal (L-25) |
| Route c on Serial2 (IO16, IO17) | Not possible (L-30) | Possible (L-29) |
| District detectors on direct inputs | Not possible; only an I2C expander, which cannot count edges as a raw poll (L-35, P5-108); with a floating 5 V detector supply added (L-33 not possible as drawn; PA-26) | Possible on IO4, IO13, IO18 or IO26, not the strap pins IO12 and IO5 (L-34), with a floating 5 V detector supply added (L-33 not possible as drawn; PA-26) |
| Station holds and stop beams | No pins left | About 5 pins after route c and three detectors (P5-301) |
| Extra supply | Yes: the shield needs its own floating supply at 26 V or less (L-27) | No |

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| PQ-111 (a) = PAQ-2 (a): 8874 shield | Shield stacked on the command station; track C feeds the booster's J110 (about $57.70 CAD, or $0.00 CAD if owned; ownership not recorded) | Meets D-412; a B2 short no longer drops A1 and A2 | Third supply; every free header pin used; covers the CSB1's J110, J111 and barrel jack positions | Route c has no physical path; detectors need an expander with an edge-counting read; station holds have no CSB1 pins | Possible with a stated change (L-26 to L-28) |
| PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal | B2's pigtail lands on a terminal block that feeds the bus, the RailSync pair and the B2 tap; B2's auto-retry disabled | No extra hardware; about ten free header pins remain (UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) | D-412's dedicated output not met (recorded as a departure); a B2 fault stops all three districts after 100 ms | Keeps route c, detectors and some station holds possible | Possible with a stated change: series resistor at J110, about 1.8 kohm 0.25 W at 15 V (PA-24, computed); terminal block (L-23) |
| PQ-111 (c): Q-128 option B | Command station output A as the dedicated feed, B as PROG; two running districts A1 and A2 on the booster | Meets D-412 without a shield | Removes district B2; replaces the owner's own D-440 arrangement | District plan changes | Not audited separately |

**Ron's advice.** Step 2 advised PQ-111 (a) if the shield passed its power bench check and the detectors got a read path other than a raw I2C poll, otherwise (c) (system-review.md:959). The physical audit, which found the pin conflict, advises PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40; system-review.md:1819). The audit advice is the current one. At full size, step 4 proposes the command station's output A as a RailSync feed only, with no track, and output B for the reversing section (review/phase5-steps-3-5/step4-districts-and-buses.svg; P5-401, Q-194 PQ-401 open).

**Expansion (D-569).** The 8874 shield uses every CSB1 header pin (PA-25; system-review.md:1566), so nothing is left on the command station for later inputs except I2C. PAQ-2 (b) leaves about 5 pins after route c and three detectors (P5-301; count UNVERIFIED, U-301). At full size step 4 makes command station output A a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (Q-194 PQ-402 (a): one CSB1 booster per two districts). D-440's rule of one presence detector per district, applied to added districts, needs one more CSB1-side input for each. Expansion supports PAQ-2 (b) on the test oval; at full size the booster scheme (PQ-402) and the detector inputs decide the command station pin plan.

**Status.** Q-164 open. Q-183 waits for this report (D-539).

#### D.2.4 CAN cable pinout (Q-189 JQ-14, MAJOR)

**Question.** Which pinout do the CAN leads use?

**Why it matters.** The pinout is written three ways (J-20, PA-52, P5-129). The turnout wiring diagram follows NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND). Main's O&M page puts CAN on the blue pair (pins 4 and 5) and ground on the brown pair (7 and 8). Nodes wired to different rules do not communicate, and main's rule puts CAN on the pins D-412 keeps open.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) S-9.7.1.1 | Pins 1 and 2 CAN_H and CAN_L, 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed between jacks and connected to nothing at the node; main's colour rule corrected by PR | Matches the standard and D-412 | A jack or breakout that fits perfboard needed (the Wurth part has a 1.27 mm footprint) | One PR to main docs/om/full-layout.md; every lead labelled "CAN, NOT ETHERNET"; 60 ohm check at commissioning | Possible with a stated change (L-44, J-20) |
| (b) Main's colour rule | Blue pair CAN, brown pair ground, screw terminals | Already on main | Conflicts with D-412 and S-9.7.1.1 section 6 | D-412 would need amending | Possible only with an amendment to D-412 |

**Ron's advice.** (a). Any RS-485 station bus must use a pin-numbered pinout on a connector that cannot mate with the CAN chain (PA-46).

**Expansion (D-569).** The pinout does not limit growth: one pin rule for every lead, with pins 4, 5, 7 and 8 passed between jacks (D-412 keeps them open). The chain is extended only at its far end, with the far terminator moved to the new last node at each stage (P5-410; system-review.md:3207). At full build-out about 64 to 71 m is installed against 168 to 198 m allowed for 17 to 22 nodes (P5-410). Expansion does not change the advice.

**Status.** Q-189 open.

#### D.2.5 The CAN turnout link spec (Q-189 JQ-15, MAJOR)

**Question.** D-545 requires every machine and BOS-1 link to have a written link spec with an identity check and a heartbeat each way. How is that applied to the CAN turnout link, where the Pi may not transmit?

**Why it matters.** No CAN message set, frame format, freshness rule or node id rule exists (P5-105, P5-106, J-6). Two nodes on one id, or a box fitted at the wrong turnout, let one turnout's "lined" stand for another's. A repeated frame can look fresh.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Written spec, heartbeat node to Pi only | Node id written to EEPROM at commissioning and checked against straps on free pins A8 to A11 at every boot (mismatch: FAULT, no keep-alive); every frame states the id, the D-444 tag, the firmware build and the DCC address obeyed; sequence and boot counters and a maximum age; Pi to node direction covered by DCC presence (D-412) and the CSB1 expiries (D-400 (1), D-441); listen-only enforced and checked on the Pi; fixed name for the gateway | Meets D-545's intent with no Pi transmit path onto CAN | Reads D-545's "each way" as met by other paths | Firmware and Pi service work; spec goes to main as a docs PR before any node firmware (P5-105); relies on the meaning of "district live" (D.2.12) | Possible with a stated change (J-6); gateway USB serial number UNVERIFIED (item J); otherwise key its fixed name on a labelled port (D-545 (1)) |
| (b) Gateway heartbeat | A fixed, rate-limited heartbeat frame from the gateway | Literal "each way" | Reverses D-400 (2); the gateway is no longer listen-only | A Pi transmit path onto the safety bus | Possible physically; conflicts with D-400 |

Minimum content of the spec (P5-105, P5-123, P5-140): 125 kbit/s and 11-bit identifiers; identifier = message class, then node id; full-state frames only; a fixed report period plus an immediate frame on change; RFID tags repeated as "last tag, age"; a diagnostic frame; any gateway overflow or error frame drops every latch; a per-node transmit rate limit; timings set from the stopping distance, with freshness on the Pi's monotonic clock.

Related, same card: **JQ-16, the isolated CAN supply.** The R1SX-0505 is unregulated and specified only from 10 % load, so at the ISO1042's idle load it can exceed the transceiver's 5.5 V recommended maximum (PA-20, J-21). Options: (a) keep the R1SX with a 250 ohm 0.25 W preload or a small regulator; (b) the R1SX-0505/H (3 kVDC); (c) a transceiver with integrated isolated power (for example TI ISOW1044; price, stock and footprint UNVERIFIED). Ron's advice: (a) for the oval with VCC2 measured before the ISO1042 is fitted; price (c) for full size.

**Ron's advice.** JQ-15 (a). The Pi-to-node direction rests on DCC presence (D-412), so the meaning of "district live" (Q-164 PQ-116, D.2.12) is part of this spec's safety case.

**Expansion (D-569).** The node id check uses four straps on A8 to A11 (J-6). If they are binary-coded (J-6 does not state the encoding), four straps give 16 combinations, fewer than the 17 to 22 nodes at full build-out (P5-410; computed). The spec should reserve enough strap pins for the full count plus growth; the item J pin map uses 49 of the 68 Mega pins (system-review.md:1565). Expansion does not change the choice of (a); it adds a requirement to the spec.

**Status.** Q-189 open.

#### D.2.6 Where the turnout readers connect (Q-165 PQ-110, Q-183 PAQ-3, Q-167 PQ-112, MAJOR)

**Question.** Where do the PN532 RFID readers connect on each turnout Mega on the oval, and how are readers in blocks with no turnout reached at full size?

**Why it matters.** As drawn, about three readers per Mega share the SPI bus with the MCP2515 CAN controller, so a reader or lead fault silences the node on CAN (P5-118, PA-17), against D-409 condition 3 ("never changes turnout, frog, lamp or lined state"). Item J found the shared bus not possible as drawn because of the logic level margin and a continuous clamp current (J-14). At full size, many readers are metres from any turnout Mega (PA-39).

| Option (oval) | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) HSU on Serial1 to Serial3 | Each of three readers on its own Mega UART (the board's level-shifted 5 V TTL serial mode), 4-core leads, one 4.7 kohm pull-up per reader TX line, MCP2515 alone on SPI, non-blocking driver | CAN no longer depends on reader leads; no level margin issue; V3 boards ship set to HSU | Every spare UART used, so no RS-485 on a turnout Mega (L-111); an HSU driver to write; at most three readers per Mega | D22 to D24 freed; P5-118 and P5-120 closed by design | Possible with a stated change (L-46, J-15); KS0006 header for D14 to D19 UNVERIFIED (U-21) |
| (b) USART in master SPI mode | A separate SPI bus on a USART | Keeps hardware SPI timing | Needs the USART's XCK clock pin, which the Mega 2560 reference board does not bring out (Ron's reading, UNVERIFIED for the KS0002) | May not be possible | UNVERIFIED |
| (c) Software SPI on spare pins | Bit-banged SPI for the readers | No new parts | Costs loop time; must follow the P5-119 state-machine rules | Loop budget bench check | Not audited physically |
| (d) A reader controller per box on CAN | A separate node with the turnout node's isolated CAN interface | Readers fully off the turnout node | Four more nodes, each with isolated CAN and a supply; about $94.66 CAD more per node (JQ-9 (c)) | Matches the full-size plan | Possible (same parts as the turnout node) |
| (e) Shared SPI with a buffer per reader | A tri-state buffer on each reader's MISO enabled by its chip select, level shifting, CS pull-ups, 1 MHz or less | Existing SPI library | More parts; readers still share the CAN controller's clock and data lines | P5-118 reduced, not removed | Possible with a stated change (L-45, J-14) |

| Option (full size, PQ-112 and JQ-10) | How it works | Effect | D-527 |
|---|---|---|---|
| (a) Reader nodes on CAN | One node per reader group with the turnout node's design (Mega, isolated CAN, HSU readers) | More CAN nodes and 12 V load (PA-40); one board type | Possible with a stated change (J-16); HSU reach about 1 m decides which readers need a node (P5-411) |
| (b) Readers on the nearest turnout node over long SPI | SPI line drivers | Long SPI leads beside the feeders | Not possible (L-122) |
| JQ-10 (b): reader nodes on a Nano R4 | As (a) on a cheaper board, about $33 CAD less per node, after the J-32 prototype (system-review.md:2476) | Second firmware and spare pool; unproven libraries; depends on the JQ-17 (b) bench results (the Mega or Nano evaluation for D-539 is in the system overview) | UNVERIFIED (J-32 prototype) |
| (c) Readers only at turnouts | No reader nodes | Blocks without turnouts get no identity or direction | Possible; tracking gaps |

**Ron's advice.** Oval: (a), readers on Serial1 to Serial3 (PAQ-3 (a), JQ-9 (a)). Step 2 had advised (c) if a bench check showed the loop budget held, otherwise (a) (system-review.md:951); the physical audit and item J, which read the reader board's interfaces, advise (a), and that is current. Full size: reader nodes on CAN (PQ-112 (a), JQ-10 (a)). A classic Nano cannot take the readers within D-409 (PA-45); the Mega or Nano question (D-539) is covered in the system overview.

**Expansion (D-569).** Oval option (a) caps each Mega at three readers (every spare UART used), so more readers mean more nodes. At full size the reader count ranges from 10 to 40 depending on JQ-10 and the D-409 pattern (system-review.md:3042). Reader nodes on CAN (PQ-112 (a)) grow by adding nodes at the chain's far end, each taking 6 m of the length allowance (P5-410). HSU reach of about 1 m (U-409) decides which readers need a node. Expansion supports reader nodes on CAN; it does not change the advice.

**Status.** Q-165 open. Q-183 waits for this report (D-539). PQ-112 waits for this report (D-547).

#### D.2.7 Full-size machine links and the USB reach (Q-184 PAQ-6, with PQ-114, MAJOR)

**Question.** How do the full-size machines (elevator, fridge, Glacier Station, wall lift, hatches) and order stations link to the Pi?

**Why it matters.** From a control enclosure in the print area (position E1), the stations are 7.7 to 10.9 m away by route: loading 9.4 m, unloading 10.9 m, hatch 1 8.6 m, hatch 2 7.7 m (PA-16). One passive full-speed USB segment reaches about 5 m (U-18, the USB 2.0 specification not read), and each isolator counts as a hub tier toward the five-tier limit. A TTL serial lead of 8 to 11 m is outside any standard (L-20). The owner also requires room for more trains, lifts and order stations (D-501 (2)) and asks whether BOS-1 can link by CAN or a Cat cable (D-501 (3)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Enclosure in the print area, station hub H2 | J5 adapters and the BOS-1 isolator sit at the stations on a self-powered hub H2, fed from H1 through an active USB repeater; short J5 leads | Keeps the D-333 and D-503 links as decided | H2 brings the Pi's ground domain into the stations beside 24 V and DCC wiring; one hub loss stops every machine (P5-152); a spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7); hatches are not within 5 m of H2 | A station receptacle for H2; the hatches need their own plan | Possible with a stated change (L-20) |
| (b) Enclosure at E2 (pool table room, against the corridor wall east of the lockers) | Pi, CSB1 boards and boosters near the stations | Stations and BOS-1 within about 2 to 6 m: one USB segment and short J5 leads (PAQ-6 (b)); an operator at the stations also has the master e-stop | Hatch 1 about 12 m, beyond one 5 m segment; district runs to the oval's west end about 7 to 8 m longer than from E1, so the L-119 margin shrinks; no floor-level receptacle; screen and keyboard move with it (T3) | District and booster plan redone (PA-40): heavier bus or a second booster position; Q-170 positions | Possible with a stated change (layout study, enclosure table E2; D-543) |
| (c) Station bus on Cat5e | One isolated adapter at the Pi; a transceiver at each station (RS-485 polled by the Pi, or a second CAN segment with an active gateway) | Made for distance (RS-485 1200 m at 100 kbit/s); one barrier point; room for more stations (D-501 (2)) | New hardware and firmware at every station; Rev H has no transceiver header; BOS-1 needs a 3.3 V transceiver (L-82) | Answers PQ-114; pinout must not mate with the CAN chain (PA-46); never on the turnout CAN segment | Possible with a stated change (L-82, L-113); the Pi adapter UNVERIFIED (L-110) |
| (d) Enclosure at E3 (arrival area, against the boardroom's east face) | Pi, CSB1 boards and boosters near the oval's west half | Shortest district runs to the oval's west half; close to T4; general receptacle on that face | Stations about 13 to 16 m by route, so a station bus or H2 with repeaters (PA-16); under the arrival loop (catch, D-532); in a seating area beside the suite entry (L9) | Machine links become the longest of the three positions | Possible with a stated change (layout study, enclosure table E3; D-543) |

PQ-114 (the deferred Q-044, which bus the huts, machines and stations use) gives the long-term frame (P5-134, system-review.md:780-816): (a) CAN for every sensing and turnout node with the Pi listen-only, and the machines and order stations on their own isolated links (USB within reach; beyond it a separate RS-485 station bus or point-to-point RS-485), never the turnout CAN segment; (b) one RS-485 polled bus for huts, machines and stations beside the CAN bus; (c) everything on CAN with a transmitting gateway, which needs a change to D-400. Machines and BOS stations need answers from the Pi, so on the turnout CAN bus they would need a transmitting gateway, which D-400 (2) excludes.

Positions E1, E2 and E3 come from the layout study's control enclosure table (review/full-size-layout-study-2026-12-22.md, rows E1 to E3), prepared for D-543.

**Ron's advice.** Decide the enclosure position first (Q-170; E1, E2 and E3, D-543). With the print area: (a) for the first full-size runs and (c) as the long-term path under PQ-114 (system-review.md:1860). PQ-114: (a), confirmed after the test-track CAN bench checks and once the station and service block locations are known (system-review.md:982).

**Expansion (D-569).** Option (c), the station bus, has room for more stations and BOS units (D-501 (2)) on one cable with one barrier point at the Pi. Option (a) is limited by hub ports (H1 already takes 7 to 10 devices, U-318), by the five-tier limit with each isolator counting as a tier (U-18 UNVERIFIED), and by each added station needing a hub port within reach; each added BOS unit on USB needs its own isolator (D-503). E2 shortens the machine links but lengthens the district runs, and E3 does the reverse. Expansion strengthens (c) as the long-term path; it does not change the advice for the first full-size runs.

**Status.** Q-184 waits for this report (D-533, 06:35 UTC 2026-12-22, 23:35 Vancouver 2026-12-21, UTC-7). PQ-114 stays deferred to after Phase 5 (D-547). Q-170 (screen and enclosure positions) waits for this report.

#### D.2.8 How station holds reach the CSB1 (Q-193 PQ-305, SAFETY)

**Question.** How do the stop beams and the station holds (the unloader's not-home hold, and cart at bottom if a CSB1 input is the chosen method) reach EX-RAIL on the CSB1?

**Why it matters.** These holds are meant to work with the Pi offline (D-511 (4), D-517 DR3 (a), D-510 (1)), but they have no physical path to the CSB1 (P5-301, BC-301). The oval needs 4 stop-beam inputs, up to 2 more if the parking siding gets beams (UNVERIFIED), and up to 2 station holds: 6 to 8 inputs against about 5 free pins without the 8874 shield and none with it. The pins are 3.3 V; at full size the runs are 9 to 11 m; no isolation is designed. A "station node" hold does not reach EX-RAIL without the Pi, because the gateway only listens and route c is not fitted.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) One isolated input board at the CSB1 | An optocoupler per input; field loops powered from the station side, wired so an open loop reads "stop" or "not home"; into direct pins or a 3.3 V I2C expander EX-RAIL reads | Pi-independent as decided; one barrier point; could also take BD20 outputs if PQ-115 picks the CSB1 | A new board and cable runs; expander support on the KITT build UNVERIFIED (U-302) | CSB1 pin plan; the 8874 choice (D.2.3) sets direct pins or expander | Parts not chosen; UNVERIFIED |
| (b) Relay cut-outs where possible | The D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs | Fewer inputs (4 on the oval, up to 6); also stops a hand-driven train | Replacing the not-home hold with a cut-out amends D-511 (4) unless accepted as the station-node hold; the beams still need (a) | As (a), smaller | Relay parts UNVERIFIED (L-94, BC-306) |
| (c) Through the Pi until a CSB1 bridge exists | Holds read by station boards and enforced by the Pi | No new hardware | Not Pi-independent; against D-511 (4), D-517 DR3 (a) and the purpose of D-510 (1) | Those decisions amended | Possible (existing links) |

**Ron's advice.** (b) with (a) for the remaining inputs, because cut-outs need no pin and also stop a hand-driven train, and the 4 to 6 beam inputs still need isolation over 9 to 11 m (system-review.md:2960-2975).

**Expansion (D-569).** Each added station adds stop beams and holds. Relay cut-outs (b) need no CSB1 pin and are added per station; the inputs that remain go through (a), where an I2C expander on the input board adds inputs without more header pins (expander support on the KITT build UNVERIFIED, U-302). Direct header pins (about 5 left without the 8874 shield, U-301) do not cover growth. Expansion supports the advice and favours the expander form of (a).

**Status.** Q-193 open. No automated leg runs before these inputs exist (D-517, D-510).

#### D.2.9 Block occupancy light data at full size (Q-195 PQ-408, MAJOR)

**Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data?

**Why it matters.** The owner approved five lights per block (2026-12-12). On the oval, lights 2 to 4 are driven from Pi data through hut 0's USB link. At full size the nodes are on CAN and the gateway only listens, so these three lights have no data path. Lights 1 (BD20) and 5 (node lost) work locally (P5-420).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) DCC accessory commands | EX-RAIL sends per-block accessory states from the Pi's occupancy data, and a "Pi lost" state when the Pi-alive expiry fires; each reading node decodes them from its own district tap and drives a PCA9685 | No new link; D-400 (2) unchanged | More DCC traffic for 20 blocks; a dead district leaves its lights showing unknown (the correct reading); for street lamps the owner chose node clocks over DCC commands (D-555) | An accessory address plan for the blocks; a PCA9685 per node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| (b) Light controllers on USB, as hut 0 | Megas with PCA9685 boards on hub H2, with leads to each fixture | The approved hut 0 design | I2C bus length across the layout UNVERIFIED; more USB devices beyond one segment (D.2.7) | More USB devices and a light bus | UNVERIFIED |
| (c) The Pi transmits on CAN for lights only | A transmit socket for one frame type | Direct | Amends D-400 (2) and the J-6 no-transmit rule on the safety bus | A Pi-sourced frame type on CAN | Possible physically; conflicts with D-400 |
| (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK | Fixtures with two LEDs fitted, or five with three unused | No new path | Changes the owner's 2026-12-12 approval for the full layout | Fixture changes | Possible |

**Ron's advice.** (a), because it needs no new link and keeps D-400 (2) (system-review.md:3556-3571).

**Expansion (D-569).** Option (a) grows with the accessory address plan; DCC traffic rises with each block, and the traffic for more than 20 blocks is not computed (UNVERIFIED). Option (b) adds USB devices and light buses beyond one segment (D.2.7). Option (c) adds a Pi transmit path on the safety bus. Expansion does not change the advice; the address plan should reserve addresses for added blocks.

**Status.** Q-195 open.

#### D.2.10 E-stop indication on KITT LINK (Q-197 PQ-501, MAJOR)

**Question.** Should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

**Why it matters.** D-509 keeps every e-stop off the Pi. As a result nothing on the screen says which stop is pressed, and after a stop the CSB1 can keep showing its last power state while the rails are dead (P5-504, PA-1). Each Rev H station board already reads its own e-stop contact on J6, so the station states exist on boards with a Pi link; the master stop and the track power stop are read by no board.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Station states plus master and track power stop | Each Rev H reports its J6 state as a message class over J5 (in its D-545 link spec), with no new contact or input. The master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, as one NC contact into one hut 0 Mega input: pressed or a broken wire reads PRESSED; a stale hut 0 reads UNKNOWN. The Pi only refuses a start while any stop reads pressed or unknown | The operator sees which stop is pressed before resetting; the station part needs no hardware | Two contact blocks and two hut 0 inputs; low-level contacts needed; hut 0 must stay powered when the master is pressed (UNVERIFIED); BOS-1, the hatches and the wellness room stop have no reporting path until their boards are designed | Two hut 0 inputs; one message class per Rev H spec; new Alarms sources (P5-133); no change to any stop circuit | Contact blocks, contact current and free hut 0 inputs UNVERIFIED (HW-6) |
| (b) Station states only | As (a) for the stations | No new contact or input | The two stops that drop track power are not visible at the screen | hut 0 unchanged | Possible (existing J6 and J5) |
| (c) Master and track power stop only | As (a) for those two | Two inputs on one board; no Rev H firmware work | A pressed station e-stop is not visible at the screen | Rev H link specs unchanged | As (a), HW-6 UNVERIFIED |
| (d) No status to the Pi | Each e-stop has its own lamp or flag; the operator walks the layout before a reset | Nothing on screen can be mistaken for the stop | No help after a stop; relies on the written procedure (P5-505) | None | Possible |

**Ron's advice.** (a), on the test oval for the stops that exist there and on the full layout, where walking to every button over about 237 ft is slow. Never a stop path through the Pi (D-509) (system-review.md:3977).

**Expansion (D-569).** Under (a) each added Rev H station reports over its own J5 with no new hardware, and the master and track power stops stay two inputs. A station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed. Expansion does not change the advice.

**Status.** Q-197 open.

#### D.2.11 Related open items covered elsewhere in this report

| Item | Card | Why it bears on communications | Status |
|---|---|---|---|
| Rev H J5 and the motor connector J3 are the same JST XH-4 part; a J5 lead in J3 puts motor output onto the Pi side (PA-6, PAQ-7) | Q-180 | Every Rev H link; the 10-board order (D-530) | Waits for this report (D-551) |
| Wired keyboard and Pi Bluetooth off for the run's ON and GO answers | PQ-118 | A wireless keyboard is a radio path to the motion prompts | Waits for this report (D-544 (4)) |
| How the track power stop latches (PA-1, PAQ-1) | Q-181 | The CSB1 stays up on USB after a DC cut unless the lead has VBUS open | Waits for this report |
| District restore after a booster trip, what "district live" means, the reaction to a dead district (PQ-104, PQ-116, PQ-117) | Q-164 | DCC is the command path to the nodes; these decide how its loss is read | Open; PQ-116 is set out in D.2.12. PQ-123 (district names) is settled in substance by D-567 (JQ-8 (a)): rename the command station districts and put the turnout blocks on the main district; the Q-164 card itself is still open |
| Signal heads that lead into another district (PQ-120) | Q-166 | A node lowers its heads only for its own district | Open |
| Mega or Nano; one controller per turnout or per pair (PAQ-4, JQ-17, JQ-18) | Q-183 | Pins, UARTs and the reader options above depend on the board | Waits for this report (D-539) |
| Phase 1 turnouts, 6 or 8 | Q-190 | Sets the phase 1 CAN node count (8 to 11) | Waits for this report (D-568, 20:42 UTC, 13:42 Vancouver, UTC-7). Partial lean: (b) 8 turnouts, with T-W and T-S fixed and dead until their nodes are fitted, on the owner's row at 20:14:24 UTC (13:14 Vancouver, UTC-7), superseded by D-568. Step 4 keeps both cases (6 or 8; M-PD1 needed with 6) |
| Wellness room hatch command path | Q-155 | Through the Pi, from the CSB1 like a turnout, or both; Rev H cannot take a CAN command (PA-34) | Deferred to research task R-wall-hatch (D-502) |
| Reversing section output and proof that it is live (PQ-401, PQ-403); whether the master e-stop also drops the 12 V node supplies (PQ-404) | Q-194 | A monitor node on CAN is one option for PD-2; nodes powered or off after a master stop decides whether CAN reports continue | Open |

#### D.2.12 What "district live" means (Q-164 PQ-116, SAFETY)

**Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (system-review.md:992-997)

**Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from a CSB1 output in DC mode (PWM), from CSB1 auto-retry pulses into a short and from a noisy tap, so an edge count can read a dead district live, and a stale "live" lets a dead district's blocks read clear on their BD20s (P5-108). The CAN link spec advised in D.2.5 (JQ-15 (a)) covers the Pi-to-node direction with DCC presence (D-412), so this definition is part of that spec's safety case. The CSB1-side district detectors (D-440) use the same definition.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Live only on valid decoded packets | Node firmware counts good packets (preamble and checksum good) from NmraDcc's packet callback at a minimum rate within a set window. On the CSB1 side, a conditioning stage gives a steady level only for decoded DCC (for example a small decoder with its own watchdog) (P5-108 action) | Rejects PWM, retry pulses and noise; meets D-395's "fresh DCC-presence proof" | Amends D-412's edge rule; firmware at every node; a conditioning stage per CSB1-side detector, part not chosen | Node firmware and the CSB1-side detector design (D.1.3 detector row); JQ-15 (a) relies on it | Nodes: possible with a stated change (the tap already reaches D3, an interrupt pin, L-49; system-review.md:1565); firmware only. CSB1 side: UNVERIFIED (no conditioning part chosen; a polled expander cannot do it, P5-108, L-35) |
| (b) Edges with a monostable | A retriggerable monostable after the 6N137 gives a steady level while edges arrive | Meets D-412 rule 2 as written; few parts | Still accepts DC-mode PWM and retry pulses (P5-108) | No change to D-412 | UNVERIFIED (no part chosen) |

**Ron's advice.** (a): only packet decoding rejects PWM and retry pulses (system-review.md:997).

**Expansion (D-569).** Option (a) runs in each node's firmware, so it adds nothing per added node. Each added district needs one more CSB1-side detector and conditioning stage under D-440's one-detector-per-district rule, and one more CSB1 input (D.3.6). Expansion does not change the advice.

**Status.** Q-164 open.

### D.3 Physical possibility (D-527)

#### D.3.1 Why it matters

The owner made this a standing rule at 03:42 UTC 2026-12-22 (20:42 Vancouver 2026-12-21, UTC-7). Owner's words (D-527):

> "It is absolutely critical: As part of your full system evaluation and prior to your report, You need to take a very very close look at the power and data connections available on all the hardware and evaluate how everything is physically connected. You need to verify that the proposed system is actually possible as the hardware proposed is designed. Look at everything. confirm the power and data connection type. A suggested solution is no good if it is not physically possible when considering the entire system as a whole. This is the most important thing. It doesn't matter how safe and functional the code is (we want it to be safe and functional) if the hardware does not actually work. Future Ron's must understand this. This must be included in your report."

What the rule requires (Ron's reading, D-527): before this report, a physical connection audit of every board, module, supply, isolator, hub, adapter and cable, giving each part's actual power input and every data port from its datasheet or the part itself; every proposed link and power path checked end to end as built, across the whole system at once; and no option, card or design put to the owner as workable unless its physical connections are verified or marked UNVERIFIED with the check it needs.

#### D.3.2 Method

The audit (system-review.md:1277-1882, from review/physical-audit-2026-12-22.md) was a desk audit on 2026-12-22. Nothing was bought, built, wired or powered.

1. **Sources.** Main at cea6630 (part files, wiring inventory, system model, BOM, docs, firmware); the coordination branch; open PRs by diff only (#160 at a6d956c, #189 at 681375a, #193, #122 at 1c1482b); and maker data named per row: the EX-CSB1 and EX-MotorShield8874 KiCad files, CommandStation-EX 5.6.6 source, and datasheets for the ESP32, ESP32-S3, ADuM3160 family, Raspberry Pi 5, SH-C30G, TLP2361, DRV8874, ISO1042, ISO7742, R1SX, MCP2515, ATmega2560, KS0002, KS0006, TSSP4038, 2N7000, G2R, OKI-78SR, GST40A, LMR51430, TMC2209, ESP32-S3-Zero, PN532, Wurth RJ45, S-9.7.1.1, MAX485, JST XH, Adafruit 2167 and TBD62083APG (system-review.md:1300).
2. **Eight area reviews**, each followed by an adversarial check that re-read the sources: Pi and USB; the two EX-CSB1 boards; the turnout Mega node; Rev H and BOS-1; power and protection; delivery machines; open options; cabling and distances. Where the check corrected or refuted a claim, the corrected value is used and the row is marked "corrected".
3. **Three whole-system sums**: pins and ports per board; USB ports, hubs and isolation domains; power budgets. Then a completeness critic.
4. **The test**: a link or power path counts only if the hardware as designed can make it, considered with the whole system. Each row gets one verdict:
   - **possible**: works as designed;
   - **possible with a stated change**: works once the change named in the row is made;
   - **not possible**: cannot be made as designed;
   - **UNVERIFIED**: maker data not read, or a measurement needed. Most measurements need power, which waits for the D-451 conditions and a yes for each power-on.
5. **Later steps applied the same test** to what they added: step 3 (BC-301 to BC-310), step 4 (the full-size bus table), step 5 (HW-1 to HW-7) and item J (a "Physical check" line on each J- finding).

#### D.3.3 Summary counts

| Measure | Count | Source |
|---|---|---|
| Parts audited (P-1 to P-64) | 64 | system-review.md:1314-1420 |
| Links and power paths (L-1 to L-123) | 123 | system-review.md:1422-1557 |
| Possible | 22 (18 %) | Links table |
| Possible with a stated change | 71 (58 %) | Links table |
| Not possible as designed | 16 (13 %) | Links table |
| UNVERIFIED | 14 (11 %) | Links table |
| Findings (PA-1 to PA-60) | 60: 13 SAFETY, 35 MAJOR, 12 MINOR | system-review.md:1624-1746 |
| Unverified items with the check each needs (U-1 to U-41) | 41 | system-review.md:1748-1794 |
| Owner questions (PAQ-1 to PAQ-8) | 8; all are on cards, and PAQ-1 to PAQ-4, PAQ-6 to PAQ-8 wait for this report | system-review.md:1796-1882 |
| Links on the step 2 map not audited by any area | 4: DCC to decoders, hut 0 I2C, Grove 125 kHz reader, camera stream | PA-48 |

Figure D3 (fig/D3-d527-verdicts.svg) shows the verdicts by group and lists every audit row (L-1 to L-123) that is not possible or UNVERIFIED; the rows later steps added are in D.3.4. Figure D2 (fig/D2-links-full-size.svg) shows the full-size buses and runs against their limits; the floor plan of those runs is review/phase5-steps-3-5/step4-districts-and-buses.svg. The power tree, the turnout node pin map and the CSB1 pin map are in review/physical-audit/power-tree.svg, review/physical-audit/mega-node-pinmap.svg and review/physical-audit/csb1-pins.svg.

![Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554)](fig/D2-links-full-size.svg)

*Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554). File: fig/D2-links-full-size.svg.*

![Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group](fig/D3-d527-verdicts.svg)

*Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group. File: fig/D3-d527-verdicts.svg.*

**What is possible as drawn** (system-review.md:1304). The Pi reaches the command station, the CAN gateway, the hut 0 Mega and BOS-1 only through USB, each through its own isolator, and every device behind an isolator is a full-speed device the isolator can pass. The turnout CAN chain on Cat5e works on the test oval (about 5 to 7 m) and on the combined full-size route (about 60 to 65 m installed for about 20 nodes, inside the 180 m the NMRA note allows). Step 4 refines this to about 64 to 71 m installed at full build-out against 168 to 198 m allowed for 17 to 22 nodes (P5-410, Figure D2). The turnout Mega has enough pins for every function, including the proposals, with no pin assigned twice (49 of 68). The Rev H J5 link through its on-board isolator matches the maker's pinout. The BOS-1 perfboard serial link behind its isolator works.

**What is not possible as drawn** (system-review.md:1306). The turnout servo has no supply part, and the ordered keep-alive switch (2N7000) cannot switch the servo or the lamp rail. The Glacier Station unloader needs 8 inputs on a board that has 5, and its I2C sensor cannot connect at all. The elevator's bottom limit cannot also drive the D-506 cut-out relay. BOS-1 board v1 cannot be fitted and cannot run behind its isolator. At full size, readers in blocks with no turnout are metres from any turnout Mega. Route c on the command station's spare UART is impossible once the 8874 is fitted. A Pi on a 3 A supply, a bus-powered hub, and any USB lead from a Rev H controller's own USB-C port to the Pi or a hub are not possible. The command station district detectors have no 5 V supply.

**What is unsafe as drawn and needs a change before power** (system-review.md:1308): the 13 SAFETY findings below.

| Finding | What | Card or action |
|---|---|---|
| PA-1 | A stop that cuts a CSB1's DC input does not latch; track power can return on release | Q-181 (PAQ-1), waits for this report |
| PA-2 | The booster can draw about 10 A through a barrel jack rated 5 A | Booster config with MAX_CURRENT 2250 mA or less |
| PA-3 | The keep-alive cannot cut the servo or lamp rail; the servo has no supply | Servo buck and a rated switch per node |
| PA-4 | Cutting motor power at a Rev H removes holding torque and does not reach the D-511 safe state | Q-182 answered (a): passive safe states (D-540) |
| PA-5 | The elevator moves by itself at every power-up | No motion after power-up until an explicit RESET |
| PA-6 | A Rev H J5 serial lead fits the motor connector J3 | Q-180 (PAQ-7), waits for this report |
| PA-7 | A USB-C lead from a Rev H controller to the Pi or a hub bypasses the ISO7742 | Labelled ports; no spare hub port within reach of a Rev H |
| PA-8 | The elevator bottom limit cannot also drive the D-506 cut-out relay | A second pole or switch wired to the relay |
| PA-9 | Break-beam sensors read "clear" on a broken wire or a dead receiver | Emitter-off test or an active-level sensor |
| PA-10 | The unloader-to-gondola handoff has no hardwired permissive | Second top-switch contact or a mechanical stop |
| PA-11 | Radios on safety controllers are off only by firmware | D-553 (1): radios off, checked at commissioning |
| PA-12 | The whole-fridge plan cuts air ports in a cabinet whose tubing and refrigerant are unknown | riley316 states model and refrigerant on #172 |
| PA-13 | A MAX7219 or MAX7221 is not dark when its controller fails (only if a matrix driver is picked) | Ron's advice: keep the TBD62083APG |

#### D.3.4 Every link and power path, with its verdict

The table below lists all 123 audit rows by group, with the verdict after the adversarial checks and the change the audit names. For rows that are not possible or UNVERIFIED, the audit's reason is added. Each group header gives the source lines, where the full row (medium, reason and sources) can be checked.

**Pi and USB** (L-1 to L-20, 20 rows; system-review.md:1429-1448)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-1 | Pi supply: 27 W supply to Pi USB-C | possible with a stated change | Treat the 27 W unit as required; the old unit only if the replacement Pi reads max_current 5000 with it after H6; Pi within 1.2 m of an outlet |
| L-2 | Pi port A to command station: Pi USB-A to 2107 #1 to CSB1 J114 USB-C (CH340C) | possible with a stated change | USB-A to USB-C lead with VBUS open (CH340C appears to be on +3V3, so it enumerates with DC on); SW1 at full speed; CSB1 never flashed or run on the isolator alone; Wi-Fi off; bench current check |
| L-3 | Pi port B to CAN gateway: Pi USB-A to 2107 #2 to SH-C30G USB-B | possible with a stated change | Measure draw in listen-only and normal mode; SW1 full speed; isolated +5V terminal unconnected; can0 listen-only |
| L-4 | Pi port C to hut 0 Mega: Pi USB-A to 2107 #3 to Mega USB-B (16U2) | possible with a stated change | psu_mega on the barrel at 7.5 to 9 V, never the 5V pin; SW1 full speed |
| L-5 | Pi port D to hub H1: Pi USB-A to self-powered hub | possible with a stated change | Self-powered hub with 7 or more ports (9 with hatch boards) that does not back-feed VBUS |
| L-6 | Bus-powered hub on port D: Pi to bus-powered hub | **not possible** | Self-powered hub (L-5). Reason: Isolator #4 alone can draw up to about 290 mA and the keyboard receiver 98 mA, inside the shared 1.6 A (RPI) |
| L-7 | Pi USB and FAN budget, 5 A supply: Pi 1.6 A limit to isolators #1 to #3, hub upstream, cooler | possible with a stated change | 5 A supply; bench measurement |
| L-8 | Same budget with a 3 A supply (600 mA): Pi to the same loads | **not possible** | 5 A supply. Reason: One unplanned load (CSB1 VBUS not cut, or psu_mega off) takes it to about 0.77 A; worst case 1.03 A (RPI) |
| L-9 | Pi 5 A input total: 27 W supply to board, USB, M.2 HAT+ and SSD | UNVERIFIED | Read the SSD rating; measure. Reason: 3 A is the HAT's capacity, not the SSD's draw; 0.8 A is typical, not maximum (RPI M.2 HAT+ page; DEC D-401) |
| L-10 | Hub to Rev H J5 (elevator, fridge, unloader pusher, wall lift; hatches if Rev H): Hub port to adapter to J5 XH-4 (VISO, GND_ISO, TXO, RXI) | possible with a stated change | Rev H J5 table in the protocol; leads that cannot fit J3; adapter VCC equal to its logic level; adapters with serial numbers |
| L-11 | Hub to BOS-1 perfboard: Hub port to 2107 #4 to 3.3 V adapter to GP7, GP8, GND | possible with a stated change | SW1 full speed; label the lead (opposite VCC rule to J5); measure adapter draw |
| L-12 | BOS-1 board v1 native USB behind 2107 #4: Isolator USB-A to Zero USB-C (VBUS = VZ) | **not possible** | Perfboard serial link; or v1 with a charger in the Zero's USB-C and data through J5 behind the isolator (pcb_v1 README:25); v1.2 with its own supply (D-311). Reason: v1 draws about 0.5 A through the Zero (JP1 USB) or the Zero alone from VBUS (EXT); isolated side gives 100 mA; an own supply on the 5V pin would back-feed VISO (PR189 pcb_v1/README.md:21-30; WZ) |
| L-13 | Keyboard and mouse: Hub port to HID devices | possible | none |
| L-14 | Booster CSB1 USB to Pi: Pi to booster J114 | **not possible** | Flash from a PC through its own isolator only (SR:393, :515). Reason: No Pi port is left, and a lead without an isolator would join the A1/A2 track domain to the Pi (KC J114 shell = GND = J201 negative) |
| L-15 | Rev H Zero USB-C to Pi or hub: Zero USB-C to host | **not possible** | Bench only, 24 V off or through an isolator. Reason: Zero 5V pin is VBUS with no diode, fed by the board's 24 V buck; USB ground is the 24 V return: bypasses ISO7742 (WZ; PR160 README:37-41; D-333) |
| L-16 | Turnout Mega USB-B to Pi: Mega USB-B to host | **not possible** | Bench PC only; also unplug the node 5 V link (OKI note 7). Reason: With 5 V on the 5V pin and no VIN, T1 joins host VBUS to the node rail (arduino-mega-2560.toml:27; D-439) |
| L-17 | Pi network: Pi Ethernet RJ45 or Wi-Fi to office network | UNVERIFIED | Owner answers PQ-113 (PQ-113 since answered by D-544: Wi-Fi client, Ethernet allowed); confirm a drop or coverage. Reason: Interface choice open (PQ-113); no data drop recorded at the enclosure (SR:539, :968) |
| L-18 | Pi to display: Pi micro-HDMI to display or W2 TV | possible with a stated change | Micro-HDMI cable; record cord type (H6) and TV position (Q-170) |
| L-19 | Pi 40-pin header: Pi J8 to nothing | possible | Record that D-267 does not cover a Raspberry Pi accessory, or read the HAT+ brief |
| L-20 | Full-size Pi to stations and hatches: Pi in the print area to loading (9.4 m), unloading (10.9 m), hatch 1 (8.6 m), hatch 2 (7.7 m) by track route | possible with a stated change | Adapters at the boards, station hub H2 fed through an active repeater; or move the enclosure; or a station bus (D-501, D-503): owner question PAQ-6 |

**Command station and booster** (L-21 to L-37, 17 rows; system-review.md:1450-1466)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-21 | Command station supply via master e-stop: Floating supply to relay contact to J201 | possible with a stated change | MAX_CURRENT set; supply 24 V or less; latching relay with manual reset; VBUS-open lead (L-2); firmware change (PA-1) |
| L-22 | Booster supply, A1 and A2: Floating supply to relay contact to booster J201 | possible with a stated change | Booster config.h with MAX_CURRENT 2250 mA or less, BOOSTER_INPUT 32, Wi-Fi off |
| L-23 | CSB1 outputs to district buses: J101, J103 (16 to 28 AWG) to 14 AWG bus | possible with a stated change | 16 or 18 AWG pigtail to a terminal block in the enclosure |
| L-24 | PROG output: Command station J103 (or J101) to programming track | possible | none |
| L-25 | RailSync from B2 to booster: Command station B2 terminal to booster J110 (R115 1 k, TLP2361, D106) | possible with a stated change | External series resistor at J110, about 1.8 k 0.25 W at 15 V (about 4.8 mA, computed); record which wire goes to pin 1 and 2; D-412 phase check; PQ-111 |
| L-26 | 8874 stacked on command station (logic): CSB1 J107, J108, J112, J113 to 8874 | possible | Check plug clearance over J110, J111, J201 with stacking headers |
| L-27 | 8874 motor supply: Third supply to 8874 J201 | possible with a stated change | Floating supply, 26 V or less (J110 limit), dropped by the master; confirm board revision |
| L-28 | 8874 track C to booster J110: Shield J101 to booster J110 | possible with a stated change | As L-25 for the resistor; track C fixed as MAIN |
| L-29 | Route c on Serial2, no shield: Adapter UART to CSB1 IO16 (J107 pin 7) and IO17 (J112 pin 6) plus GND | possible with a stated change | Translation both ways for a 5 V adapter; CSB1 build with the Serial2 command port; retained connector |
| L-30 | Route c on Serial2 with the 8874: Adapter to CSB1 with shield | **not possible** | Owner picks: PAQ-2. Reason: IO16 is track D power pin, IO17 its fault pin; shield alternates land on D5 (no ESP32 net) or D1 (the Pi link) (CS MotorDrivers.h:114-118; MS JP103, JP106) |
| L-31 | Route c over Wi-Fi: ESP32 adapter to CSB1 | **not possible** | Not advised. Reason: KITT CSB1 config turns Wi-Fi off; wireless on a safety path (main myConfig.h:20-21; D-344) |
| L-32 | Route c adapter to the CAN chain: Adapter to Cat5e chain | possible | none |
| L-33 | CSB1-side detector supply: Nothing to 6N137 VCC | **not possible** | Floating 5 V supply for the detectors, BOM lines (P5-32). Reason: CSB1 offers only 3.3 V on its connectors; its +5V pin is live only on barrel power (KC; optocoupler-6n137.toml:21) |
| L-34 | Detector read path, no shield: 6N137 outputs to IO4, IO13, IO18, IO26 (or IO36/39 with external pull-ups) | possible with a stated change | 3.3 V pull-ups; avoid IO12 and IO5; edge counting (P5-108) |
| L-35 | Detector read path with the 8874: 6N137 outputs to an I2C expander on Qwiic | possible with a stated change | Expander at the CSB1 with an edge-counting read path |
| L-36 | Command station J113 pins 7 and 8: ESP32 GPIO3/GPIO1 (CH340C) to nothing | possible | Keep empty |
| L-37 | Booster USB for flashing: PC to booster J114 | possible with a stated change | Write the booster config.h; unplugged in operation |

**Turnout node** (L-38 to L-59, 22 rows; system-review.md:1468-1489)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-38 | 12 V supply to four nodes: GST40A12 to fused strip to node bucks | possible with a stated change | 60 W or larger supply, or one 40 W per two nodes; C13 cord; 2 A fast-blow per OKI input |
| L-39 | Logic 5 V into the Mega: OKI buck to Mega 5 V rail | possible with a stated change (corrected) | Land 5 V on a Mega 5V pin and draw it; check the stacked shield leaves the power header reachable |
| L-40 | 12 V into KS0002 jack or VIN: 12 V to jack or VIN | UNVERIFIED | Keep the 5V-pin feed unless the regulator is shown to cope. Reason: Keyestudio warns of overheating above 12 V; regulator not identified (KS2) |
| L-41 | Mega to MCP2515: D2, D50 to D53 to INT, SO, SI, SCK, CS | possible with a stated change | RESET RC; D53 OUTPUT first; CS pull-up |
| L-42 | MCP2515 to ISO1042: TXCAN, RXCAN to TXD, RXD | possible | none |
| L-43 | R1SX to ISO1042 VCC2: R1SX-0505 output to VCC2 | possible with a stated change | About 20 mA preload, clamp, LDO, or a regulated isolated supply; bench check |
| L-44 | Node to CAN chain: ISO1042 CANH, CANL, GND2 to two RJ45 | possible with a stated change | RJ45 breakout or screw terminals; pass 4, 5, 7, 8 through; one pinout |
| L-45 | Readers on the shared SPI bus (as drawn): D50 to D52 and CS D22 to D24 to 3 PN532 | possible with a stated change | Prefer L-46; otherwise a tri-state buffer per reader, CS pull-ups, 1 MHz or less |
| L-46 | Readers on HSU (PQ-110 (a)): Serial1 (D18/D19), Serial2 (D16/D17), Serial3 (D14/D15) to 3 PN532 | possible with a stated change | Confirm KS0006 header for D14 to D19; set each board from its HSU default; non-blocking driver |
| L-47 | IR emitters: D10 38 kHz drive plus D25 to D27 enables to 3 TSAL6200 | possible with a stated change | Per-beam gate part |
| L-48 | IR receivers: TSSP4038 to D34 to D36 | possible with a stated change (corrected) | VS from logic 5 V; wire map on the drawing; never a 6 V servo rail on those pins |
| L-49 | DCC tap: District bus far end to 6N137 to D3 | possible with a stated change | 1 to 4.7 k pull-up; resistor or fuse at the tap end; order list lines |
| L-50 | BD20 outputs to the Mega: BD20 LOGIC, GND to D32, D33 | possible with a stated change | Settle PQ-115; external 10 k and 0.47 uF |
| L-51 | D-378 loop-back: D4, D5 via 330 ohm through each BD20 hole to 0 V | UNVERIFIED | Bench test. Reason: Pin current fine (about 15 mA); BD20 response to a DC pulse unknown (P5-29) |
| L-52 | Servo signal: D9 to servo | possible | none |
| L-53 | Servo power path: 12 V to servo regulator to keep-alive switch to servo V+ | **not possible** | Servo buck per node; logic-level P-MOSFET or load switch rated well above stall, off by default. Reason: No servo regulator on any list; 2N7000 (200 mA, N-channel) cannot high-side switch about 1 A (N7K; SR:193, :249) |
| L-54 | Keep-alive to lamp rail and frog-enable coil: Keep-alive switches to 0.16 A lamp rail (high side) and 106 mA coil (low side) | possible with a stated change | High-side switch for the lamp rail; timer supply stated; readback on D28 |
| L-55 | Frog relays: Reverse contact node and D8 to two G2R-1-E; contacts to the frog | possible with a stated change | Separate D31 sense from the gate; both rail feeds drawn; BOM to G2R-1-E |
| L-56 | Point contacts: Reeds to D30, D31 | possible with a stated change | Add parts; isolate D31. Superseded by D-567 (JQ-4 (a)): microswitches on the tie-bar side of the linkage, not reeds |
| L-57 | Lamps: D37 to D49, A0 to A2 to 2 TBD62083APG to 16 LEDs on the lamp rail | possible with a stated change | Read the Toshiba datasheet before layout |
| L-58 | Reader 5 V: Per-node buck (TW) or one central 2 A regulator (RFID, OL) to readers | possible with a stated change | One reader buck per node, 0.6 A or more |
| L-59 | Turnout Mega pin budget: All node functions to 68 usable pins | possible | none |

**Rev H, BOS-1 and stations** (L-60 to L-89, 30 rows; system-review.md:1491-1520)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-60 | Rev H supply: 24 V supply to J1 | possible with a stated change | Choose a floating supply per motor; switch it on the mains side or scope VIN at hot-plug |
| L-61 | Rev H stepper: GP4, GP5, GP6, GP43 to TMC2209 to J3 to NEMA 17 | possible with a stated change (corrected) | Set Vref at 1.2 A or less per module; check coil pairs; read TMC2209 PDN_UART behaviour |
| L-62 | Station e-stop to J2: NC contact to J2 VIN-VM | possible with a stated change | Two-contact heads (J2 and J6 together); DC and inrush ratings; proven passive hold (PA-4) |
| L-63 | Station e-stop to J6: Second NC contact to J6 (3V3 via 330 ohm) | possible with a stated change | Gold-clad or low-level contact per board |
| L-64 | Master e-stop to Rev H: Master to each board's J2 | possible with a stated change | Relay per station, de-energised = stop; firmware waits for a RESET after power-up |
| L-65 | Rev H inputs: IN1 to IN6 to limits, sensors, reset | possible with a stated change | Bridge JP2 to the sensor voltage; NC limits; no 5 V push-pull sensors |
| L-66 | Rev H LEDs: J8 (GP7), J9 (GP3) to WS2812 strips and the FLOW panel | possible with a stated change | One LED cap over every output, or a separate 5 V LED supply with common ground |
| L-67 | Elevator bottom limit reused for D-506: IN1 contact to loading cut-out relay | **not possible** | Second pole or second switch wired fail-safe to the relay. Reason: NC to ground reads 'at bottom' on a broken wire; D-506 needs open on a broken wire; no spare input (PR189 main.py:38, :57) |
| L-68 | Unloader sensors on one Rev H: 6 lever switches and 2 beam pairs to IN1 to IN6 | **not possible** | Input-by-input allocation across the unloader and wall-lift boards, series chains where safe, or another board. Reason: 8 inputs against 5 (6 with JP3 re-bridged) (#173 comment 7931187866; PR160 board.py:143-145) |
| L-69 | Unloader I2C sensor: I2C sensor to Rev H | **not possible** | Digital sensor instead. Reason: No I2C header, no free GPIO, inputs RC filtered (PR160 board.py:196-198) |
| L-70 | Break-beams to Rev H: Adafruit 2167 to IN4 (VSENS) or any input with 5 V from J7/J8/J9 pin 1 | possible with a stated change | No bare break-beam for a clear signal without a firmware emitter-off test; documented power harness |
| L-71 | Gondola-at-top permissive to the unloader: Wall-lift top switch to unloader board | possible with a stated change | Second contact of the top switch into a freed unloader input, or a mechanical stop |
| L-72 | Unloader 'not home' contact (D-511 (4)): Second plates-open contact to a CSB1 or node input | UNVERIFIED | Design it with the input allocation. Reason: Needs an independent contact and a free input; neither exists (DEC D-511) |
| L-73 | Fridge inputs: HOME, LOAD, door, can waiting, NTC to a Rev H | possible with a stated change | Drop the optional inputs or re-bridge JP3 (fan always on) |
| L-74 | Fridge relay box trigger: J8 or J9 pin 2 (74AHCT125 via 330 ohm) to relay box | possible with a stated change | Box off when its trigger is unpowered, rated for the compressor, triggered by 5 V via 330 ohm |
| L-75 | Fridge thermistor: 10 k NTC to IN4 (GP10) or IN6 (GP8) | possible | none |
| L-76 | Fridge fan: J7 to 5 V fan | possible | none |
| L-77 | Hatch stepper: Hatch NEMA 17 to its own Rev H J3 | possible with a stated change | One board per hatch; 10 boards (D-530) cover six machines |
| L-78 | Hatch OPEN and CLOSED proof to the train: Hatch switches to Pi or CSB1 | UNVERIFIED | Reason: Command path open (Q-155, D-502) |
| L-79 | BOS-1 perfboard supply: Outlet 5 V to the 5 V rail | possible | Record the supply model and mark |
| L-80 | BOS-1 to its PN532: GP1, GP2, GP4, GP5, 5 V, GND to the SPI header | possible | none |
| L-81 | BOS-1 board v1 controller sockets: Zero to J1, J2 | **not possible** | Swap J1 and J2 nets or positions before ordering. Reason: Rows mirrored: the Zero's VBUS lands on the GP43 net (PR189 pcb_v1/bos1_station_v1.kicad_pcb; WZ) |
| L-82 | BOS-1 on an RS-485 station bus: GP7, GP8, one spare GPIO to a transceiver | possible with a stated change | 3.3 V transceiver or RO level shift; pin-numbered pinout that cannot mate with the CAN chain |
| L-83 | BOS-1 e-stop: ES2 to BOS-1 | possible | State it in the e-stop design |
| L-84 | Pi and controller on top of the fridge (riley316): Pi on the fridge at the loading station | possible with a stated change | Owner decides the enclosure position (PAQ-6) |
| L-85 | Fridge mains: Fridge plug to a floor-level GFCI receptacle on its own circuit | UNVERIFIED | Reason: Receptacle not installed; Q-129, Q-172 open |
| L-86 | Glacier Station headroom (118 mm): Rail at about 2300 mm to soffits | possible | Site measurement |
| L-87 | Hatch 1 headroom (220 mm needed): Rail to the grid 8 beam | UNVERIFIED | Measure the haunch. Reason: Study gives about 216 mm here and about 316 mm generally, with no reason for the gap (FS:412-414, :609-611) |
| L-88 | Wall lift travel at 2.30 m: C-beam 1500 mm | possible | none |
| L-89 | Unloader and C-beam fixing: Unloader and lift to the demising wall | possible with a stated change | Floor-standing frame holding the 193 to 205 mm track offset |

**Mains, supplies and e-stops** (L-90 to L-100, 11 rows; system-review.md:1522-1532)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-90 | Wall outlet to bar (test track): Outlet to switched bar | possible | Choose the bar |
| L-91 | N17 to GFCI to supplies (full layout): Four K receptacles to GFCI to supplies in several rooms | possible with a stated change | GFCI per receptacle group, 120 V leakage register, fridge on its own GFCI, N17 split per the electrician |
| L-92 | Master e-stop to both CSB1 DC inputs: Master to relay contacts in both J201 leads | possible with a stated change | Relay or contactor, DC rated, latching with manual reset; VBUS-open lead (PA-1) |
| L-93 | E-stop loop on D-528: Master through ES1 to ES7 | possible with a stated change | Penetration accepted under L19 (PAQ-8); ES2 re-placed for D-528 |
| L-94 | D-506 cut-out relay contacts: Relay contacts in the loading siding feeder | UNVERIFIED | Choose the relay. Reason: Coil domain, DC contact rating against 6 to 10 A, and coil-to-contact insulation not set (DEC D-506) |
| L-95 | Hut 0 supply: psu_mega to Mega X1 barrel | possible with a stated change | Floating 7.5 to 9 V supply into the barrel |
| L-96 | EPICAC supply: psu_acc to EPICAC LEDs | possible | Choose it |
| L-97 | Hut 0 I2C bus: Hut 0 Mega to PCA9685 bar 0x43 and EPICAC boards | UNVERIFIED | Check before power. Reason: No area checked pins, pull-ups, supply or OE (critic) |
| L-98 | Grove 125 kHz reader: Hut 0 Serial2 to the Grove reader | UNVERIFIED | Add to the hut 0 5 V budget; measure. Reason: VCC 4.75 to 5.25 V, current not published, connector pitch not published (grove-rfid-125khz.toml:23, :39, :64-68) |
| L-99 | Camera stream: Camera on the beer train to the Pi | UNVERIFIED | Identify the camera and its link. Reason: Implies a radio on a moving train against D-344; no part examined (main deploy/systemd/system/kitt-camera.service:2) |
| L-100 | DCC to decoders: CSB1 outputs through the rails to loco decoders | UNVERIFIED | Read decoder data; check lit-car gap bridging. Reason: No decoder datasheet read; decoder current against the proposed MAX_CURRENT not checked; speed memory (CV122) bears on PA-1 (P5-3, P5-143) |

**Open options** (L-101 to L-113, 13 rows; system-review.md:1534-1546)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-101 | Nano to MCP2515: D10 to D13, D3 to MCP2515 | possible with a stated change | CS pull-up |
| L-102 | Nano to MCP23017 and PCA9685: A4/A5 to 0x20 and 0x40 | possible with a stated change | Timeouts, bus clear, RESET on A3 |
| L-103 | Keep-alive to PCA9685 OE: D7 and keep-alive to OE | possible with a stated change | Pull-up 4.3 k or less per board at the board end |
| L-104 | PCA9685 to lamps: LED0 to LED15 source-wired | possible with a stated change | Series resistor per colour |
| L-105 | Nano node supply: 12 V to OKI to node 5 V | possible | none |
| L-106 | Three PN532 on a Nano node: Nano to 3 readers | possible with a stated change (corrected) | Not advised: keep the Mega (PAQ-4) |
| L-107 | MAX7219 on a Nano: D11, D13, D7 to DIN, CLK, LOAD | possible with a stated change | V+ through a rated keep-alive switch with bleed; LOAD pull-up; common-cathode heads |
| L-108 | MAX7219 on the Mega shared SPI: D50 to D52 to MAX7219 | possible with a stated change (corrected) | Not advised; MAX7221 on its own pins if wanted |
| L-109 | MAX7221 on the Mega, own pins: Three dedicated pins to MAX7221 | possible with a stated change | KQ-1 (b) conditions and a rated V+ switch |
| L-110 | Pi to isolated USB-RS-485 adapter: Pi USB to adapter | UNVERIFIED | Choose and read its datasheet. Reason: No model chosen (PR #122:249-251) |
| L-111 | MAX485 on a Mega: Serial1 and D22 to MAX485 | possible with a stated change | Pick one use for the spare UARTs |
| L-112 | MAX485 on the Nano node: Nano to MAX485 | **not possible** | Reason: Only UART is the USB one; no pin free (NN:32, :46) |
| L-113 | RS-485 station bus cable: Master to stations | possible with a stated change | Pin-numbered pinout on a connector that cannot mate with the CAN chain; bias at one point |

**Cabling and distances** (L-114 to L-123, 10 rows; system-review.md:1548-1557)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-114 | Test oval CAN chain: Gateway breakout to T1, T2, T3, T4 | possible | One terminator at each end; 60 ohm check |
| L-115 | Test oval feeders through BD20: Bus to box to rail | possible with a stated change | State the length; keep under 1 m or use 20 AWG; quarter test |
| L-116 | Test oval local leads: Node to lamps, servo, reeds, IR, frog | possible | none |
| L-117 | Full-size CAN chain: Gateway to about 20 nodes on the D-528 route | possible | Record MCP2515 bit timing (S971 5.1); bench test at the installed length |
| L-118 | Full-size 12 V to nodes: Supplies to 12 or more nodes | possible with a stated change | Zone supplies with fused branches |
| L-119 | Full-size district buses: Boosters at the enclosure to the oval far end (about 41 m) | possible with a stated change (corrected) | District and booster plan; quarter-test prediction with rail resistance at the chosen voltage and MAX_CURRENT |
| L-120 | Full-size DCC taps: Bus far end to node 6N137 | possible with a stated change | Resistor or fuse at the tap end |
| L-121 | Full-size block feeders and BD20s: Block sub-bus through one BD20 to 3 to 7 feeders | possible with a stated change | Design the sub-bus; measure the hole |
| L-122 | Full-size readers in blocks with no turnout: Turnout Mega SPI to readers metres away (P2 to J2 about 7.6 m) | **not possible** | Reader or block nodes on CAN (P5-130). Reason: SPI over metres is not the short lead D-409 condition 5 requires (FS:749-771) |
| L-123 | Full-size RailSync and detectors: Inside the enclosure | possible with a stated change | As those rows |

**Communication links checked after the audit.** Later steps added these rows under the same test; the audit rows above are not changed by them unless stated.

| Id | Link | Verdict | Source |
|---|---|---|---|
| J-14 | Readers on the MCP2515's SPI bus as drawn | Not possible as drawn (level margin and continuous clamp current); possible with HSU or a buffer per reader. Tightens L-45 | Item J |
| J-15 | Readers on HSU, Serial1 to Serial3 | Possible with a stated change (one pull-up per reader TX, at most three per Mega); shield header, clone board, receive tolerance and KS0002 clock UNVERIFIED | Item J |
| J-16 | Full-size readers in blocks with no turnout | Possible only by reader nodes on CAN; not possible on turnout Mega SPI | Item J |
| J-6 | CAN link spec and node identity | Possible with a stated change (EEPROM id plus straps on A8 to A11) | Item J |
| J-20 | CAN cable pinout | Possible with a stated change (S-9.7.1.1 with pass-through; perfboard-fit jack) | Item J |
| J-21 | R1SX output at the ISO1042 idle load | Possible with a stated change; voltage at 2 % load UNVERIFIED | Item J |
| BC-301 | Stop beams to CSB1 inputs | Not possible as drawn (pins, level, isolation) | Step 3 |
| BC-302 | Cart at bottom to a CSB1 input | Possible only if a pin is left after BC-301 | Step 3 |
| BC-303 | Unloader not-home to a CSB1 input | UNVERIFIED, as L-72 | Step 3 |
| BC-308 | Unloading confirmation at the pickup | Keyboard and BOS-1 wiring possible; a wired button needs a free input | Step 3 |
| P5-410 | Full-size CAN chain, one segment, extended only at its far end | Possible (about 28 m phase 1, 64 to 71 m full build-out, against 168 m or more) | Step 4 |
| Step 4 bus table | USB to stations and hatches | Not possible as one segment (Q-184) | Step 4 |
| Step 4 bus table | Station bus, if chosen | Possible with a stated change (pinout that cannot mate with CAN) | Step 4 |
| P5-420 | Block light data, lights 2 to 4, at full size | Not possible as designed (PQ-408) | Step 4 |
| HW-3 | Keyboard reach | Within 5 m of the Pi or a hub, or behind an active repeater; wired or wireless open (PQ-118) | Step 5 |
| HW-6 | Status contacts for the master and track power stops | Parts UNVERIFIED | Step 5 |
| HW-7 | A second or remote KITT LINK screen | Only by HDMI and USB: no SSH, no screen sharing, the Pi is not a server (D-544, D-553) | Step 5 |

#### D.3.5 What must be checked on parts before any purchase

D-527 (2): no option goes to the owner as workable unless its connections are verified or marked UNVERIFIED with the check it needs. The list below groups the unverified items of the audit and of the later steps (U-, L-, HW- and item J) and the part choices their findings require. Groups 1 to 4 are the audit's, by when the check can be done; group 5 holds the communication checks added by steps 3 to 5 and item J, with the time of each check in its own column. Items needing power wait for the D-451 conditions and a yes for each power-on.

**1. Before buying: read the maker data or choose the part.**

| Check | Why | Id |
|---|---|---|
| Read the ADuM4160 and ADuM5000 datasheets: isolation ratings, ADuM5000 input current at load, tolerance of back-drive | The isolator board is not the ADuM3160 the records name; no barrier rating is read for any 2107 | U-1, PA-14, PA-42 |
| Read the USB 2.0 passive segment and five-tier limits | Every full-size USB plan rests on about 5 m per segment | U-18, PA-16 |
| Choose the USB-to-serial adapters and read their chip and serial-number support | Fixed names need a serial number (D-545); J5 needs VCC connected, BOS-1 forbids it | U-19, P-7 |
| Choose a self-powered hub of 7 or more ports that does not back-feed VBUS | The owned hub has 4 ports; a bus-powered hub is not possible | U-17, PA-15, L-6 |
| Read the TMC2209 datasheet (register reset on VM loss, PDN_UART held high) | Bears on the machine safe state when the e-stop cuts motor power | U-10, PA-4, PA-50 |
| Read the TBD62083APG datasheet (pinout, input pull-down) | Lamps dark on a hung loop depend on the pull-downs | U-23, PQ-121 |
| Abracon crystal pull with 22 pF; whether the MCP2515 library blocks on a dead bus | CAN timing and node loop time | U-25 |
| Wurth RJ45 shield and pass-through rating; ISO1042 slew rate against the NMRA recommendation | CAN cable plant | U-26, U-27 |
| G2R-1-E inductive DC rating; 2N7000 drop at 106 mA | Frog relays and the keep-alive switch | U-31, PA-54 |
| Every plug-in supply: model, mark, class, floating output, leakage at 120 V | Floating supplies (D-327); GFCI leakage register (PA-41) | U-35, U-16 |
| E-stop contact blocks: low-level rating, DC rating, inrush | J6 runs at about 0.66 mA at 3.3 V (PA-30) | U-36 |
| Fridge model, refrigerant and cabinet tubing; relay box rating | PA-12, PA-37 | U-32 |
| Arduino Nano schematic (USB 5 V isolation) and ESP32-S3-Zero spare GPIO for an RS-485 enable | Open options (Nano node, station bus) | U-37, U-38 |
| Claims resting on repo derivations only (Mega switch-over, LD1117S50, BD20 terminal data, 6N137 limits, PN532 address and current, Cat5e current) | Replace derivations with maker data | U-41 |
| Rev H Gerbers against the PCB file; F1 land pattern | Before the boards are made | U-11 |
| The 20 AWG feeder cable's real rating from its datasheet | D-566 accepted 20 AWG with the rating UNVERIFIED | D-566 |
| Follow-up audit of the four unaudited links: DCC to decoders, hut 0 I2C, Grove 125 kHz reader, camera stream | Not checked by any area | U-39, PA-48 |

**2. On receipt, before fitting: inspect the part.**

| Check | Id |
|---|---|
| Adafruit 2107 SMT revision: chips, SW1, upstream connector | U-2 |
| SH-C30G: silkscreen pin order, terminator switch, listen-only support (`ip -details link show can0`); USB current needs a meter | U-4, PA-44 |
| CSB1: CH340C supply pin, board revision (RevB files read), J204 fitted or not, jack sleeve fit, R115 package | U-5, U-7, U-9 |
| CSB1 firmware version and Wi-Fi state (H3); radios confirmed off at commissioning (D-553) | U-8, PA-11 |
| KS0002 regulator, switch-over and USB chip; KS0006 headers for D14 to D19 and D50 to D53 | U-20, U-21 |
| PN532 clone boards against the Elechouse V3 (series resistors, shifter, switch); MISO level; polling current | U-22 |

**3. On the bench, after the D-451 conditions are met.**

| Check | Id |
|---|---|
| Whether a device unplugged behind an isolator shows as a disconnect | U-3, PA-49 |
| CSB1 behaviour on isolator power after a DC cut, with Wi-Fi on and off | U-6, PA-1 |
| Rev H VIN overshoot at hot-plug; Rev H 5 V draw | U-12, PA-31 |
| Power-off hold of the elevator, wall lift and fridge barrel with a full can; unloader residual force | U-13, U-14 |
| R1SX output at 2 to 4 mA load | U-24, PA-20 |
| BD20 sense hole, response to the loop-back pulse, hold time | U-28 |
| Servo stall current; reader current | U-29 |
| Pi: socket to controller mapping, behaviour above 1.6 A, cooler and SSD draw | U-15, PA-53 |

**4. On site or by an owner choice.**

| Check | Id |
|---|---|
| Track voltage, which sets the 6N137 and RailSync currents | U-30 |
| Rail height, hatch 1 haunch depth, coffer heights | U-33 |
| N17 breaker size; which receptacles are GFCI today | U-34 |
| HDMI route length to the chosen screen position | U-40 |

**5. Added by steps 3 to 5 and item J.**

| Check | Why | When | Id |
|---|---|---|---|
| Choose the D-506 cut-out relay: coil supply, DC contact rating at 6 to 10 A, coil-to-contact insulation, second and third poles on the bottom switch, welded-contact detection (force-guided relay with a monitored auxiliary contact, or read-back before GO) | Loading siding cut-out and the D.2.8 (b) cut-outs | Before buying | L-94, U-308, BC-306 |
| Choose the Pi's isolated USB-to-RS-485 adapter and read its datasheet | Station bus option (D.2.7 (c)) | Before buying | L-110 |
| Count the free CSB1 header pins without the 8874 shield against csb1-pins.svg and the EX-CSB1 pad nets (PAQ-2 gives about ten, PA-26 lists four usable for detectors) | D.2.1 (b), D.2.2 B, D.2.3, D.2.8 and D.2.12 draw on them | Desk, before buying | U-301 |
| EX-RAIL reading an I2C expander on the KITT CommandStation-EX 5.6.6 build, including the read rate for the stop beams | D.2.8 (a); D.2.3 with the shield | Bench | U-302 |
| BOS-1 Wi-Fi inactive in the flashed MicroPython build | Radios off on every layout board (D-553 (1)) | Commissioning (radio scan) | U-309 |
| ES2 relay with up to seven isolated contacts, or a second relay on the ES2 loop; J6 contacts at about 0.66 mA | Station e-stops (PA-30, BC-309) | Before buying | U-317 |
| Hub H1 port count with 7 Rev H boards (7 to 10 devices) and its supply | Rev H board count (BC-310) | Before buying | U-318 |
| TTL HSU reach at 115200 baud; station reader distance to the station turnout nodes | Readers on HSU (D.2.6); which readers need a reader node | Bench (scope at the longest lead) and a scale drawing | U-409 |
| Real-time clock module per node: module, address, current, setting method | Street lamps by node clock (D-555) | Before buying | U-418 |
| PCA9685 address and free pins on the D-408 node; light 5 wiring; LED current | Block lights (D.2.9 (a)) | Desk (item J pin map), before buying | U-423 |
| BD20 LOGIC input over about 6 m of lead with the 10 kohm pull-up and 0.47 uF, only if Q-190 is answered 6 | M-PD1 reads three BD20s (Q-190, D-568) | Bench | U-426 |
| Status contact blocks for the master and track power stops; contact current; low-level contacts; two free hut 0 inputs; hut 0 stays powered when the master is pressed | E-stop indication (D.2.10 (a) or (c)) | Before buying | HW-6 |
| SH-C30G USB serial number, terminator switching, terminal order and USB current | Fixed name for the gateway (D-545 (1); D.2.5) | On receipt; meter before connecting | Item J |
| MCP2515 bit timing and sample point at 125 kbit/s with the 8 MHz crystal against S-9.7.1.1 section 5.1 | CAN link spec (D.2.5); L-117 | Desk: compute and record | Item J, L-117 |
| Shield identity: photograph both sides of the owned "Mega Sensor Shield v1.3"; confirm the D14 to D19, D50 to D53 and ICSP headers, the V-pin source, jumper and terminal ratings | HSU readers (D.2.6) and the MCP2515 SPI pins | Now (part owned) | Item J (G1), U-21 |
| Integrated isolated CAN transceiver (for example TI ISOW1044): price, stock and footprint | JQ-16 (c), D.2.5 | Before buying | Item J |

#### D.3.6 What this means for the decisions still open

1. No communication option in D.2 is offered as workable unless its D-527 column says possible or names the change or the check. Where an option is physically excluded by another choice (route c and the 8874 shield, D.2.2 and D.2.3; CSB1 inputs for occupancy and station holds, D.2.1 and D.2.8), the conflict is stated in both places.
2. The command station's free header pins (about ten, UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) limit the communications design. Route c (2 pins), three district detectors (3), stop beams and station holds (6 to 8) and any BD20 inputs (D.2.1 (b)) compete for them; about 5 are left after route c and three detectors (P5-301), and the 8874 shield takes all of them. The answers to Q-163, Q-164, Q-183 and Q-193 should be read together.
3. Every barrier between a layout domain and the Pi, except the four ISO7742 chips, is a part whose rating is not read or not published (PA-42). The track reaches the Pi through 2107 #1 alone, because wheels join the two track domains. Reading those ratings is a check before purchase (U-1, PA-42).
4. **Expansion (D-569).** The CSB1 header pins do not grow with the layout. Inputs that grow with blocks and stations are taken more easily by CAN nodes (D.2.1 (a)), relay cut-outs (D.2.8 (b)) or an expander on an isolated input board (D.2.8 (a), U-302 UNVERIFIED) than by direct header pins. The CAN chain has length headroom at full build-out (about 64 to 71 m installed against 168 to 198 m allowed, P5-410) if it is extended only at its far end. The counts to size for growth are the node id straps (D.2.5) and the hub H1 ports (U-318). The station bus (D.2.7 (c)) is the option with room for more stations and BOS units.

## E. Open questions register (D-533) and decisions needed

This section lists everything the stakeholders are asked to settle. It is the working list for the review meeting and for the owner's answers that go into the final draft of this report (D-550).

**What is on the list.** Two kinds of item, as D-533 requires, and one more so that this section and Section C treat the same cards the same way:

1. Every question card on the owner's dashboard whose status is still open.
2. Every card part the owner answered with "Wait for stakeholder report", alone or with other picks. D-526 defines that answer: the item needs discussion first, it is not a decision, and Ron's work continues without it. D-533 adds that any part already answered is shown with the open part.
3. The two cards answered "Not yet" on 2026-12-21 whose question still stands: Q-129 (GFCI grouping) and Q-131 (Pi supply). "Not yet" records no decision. Section C presents Q-129 as an open power item (C.3.5), so both are shown here as open.

**Source and date.** The dashboard export of 2026-12-22 (latest card change 20:35 UTC, 13:35 Vancouver, UTC-7), the owner's answer rows, `decisions.md` up to D-569, `questions.md` and `system-review.md` on the coordination branch. An answer given after the export is not reflected here; the final draft takes it in.

**Standing conditions.** Nothing on the layout is powered (D-215, amended by D-451): no option below may be tried on hardware until the power ban is lifted and the owner or the person at the hardware gives a yes in that session. Physical possibility comes first (D-527): an option marked UNVERIFIED has a physical connection that is not yet confirmed from a datasheet or the part itself. Every proposal is also checked for room to grow on the full-size layout beyond the 14-turnout build-out (D-569); where that changes the picture, the entry has an "Expansion (D-569)" line.

**How to read an entry.**

- **Id.** The dashboard card (Q-nnn) and the part within it. Part ids come from `system-review.md`: PQ-1nn (communications, Phase 5 step 2), PQ-3nn (beer chain, step 3), PQ-4nn (full-size layout, step 4), PQ-5nn (KITT LINK, step 5), PAQ-n (physical connections audit), JQ-n (turnout nodes, item J), KQ-1 (lamp driver, item K). Where two cards ask the same thing, the entry says so ("A = B") and one answer settles both.
- **Severity.** SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence. Figure E1 also shows items settled or answered in substance, for context, with a dashed grey outline and no fill; they are not a severity.
- **Options.** Each option with how it works, its pros and cons, and its effect on the rest of the design. Where Section B, C or D already gives the full option table for the same question, the entry names the options and points to that table instead of repeating it; the advice, the blocks and the answered parts stay here. Option text follows the card; where the card is short, the detail comes from the finding named (P5-, PA-, J-, L-, P- ids) in `system-review.md`, cited by line.
- **Ron's advice.** Ron's recommendation and the reason given on the card. It is advice, not a decision.
- **Already answered.** Parts of the same card the owner has decided, with the decision id.
- **Explained in.** The report section that gives the background, named by subject. The subjects map to the sections of this report as follows (confirmed at assembly):

| Subject | Section |
|---|---|
| Basis of design | A.3 |
| System overview and software | A.4 and B |
| The beer chain | A.2 |
| The full-size layout | A.5 |
| Turnout nodes | A.4.3 (component register) and the introduction to E.1.3 |
| KITT LINK as the tool | B.4 and B.9 |
| Cirkitt checks | B.5 (B.5.5 for Q-192) |
| Power and protection | C.2 and C.3 |
| The 2026-12-15 incident and mitigations | C.1 |
| Fail-safes and safety | C.4 |
| Communications | D.1 and D.2 |
| Physical connections audit | D.3 |

**Figure paths.** Existing figures cited as `review/...` are on the repository's coordination branch, under that path.

**Terms.** Abbreviations and terms (CSB1, DCC, EX-RAIL, RailSync, district, PROG, MAIN_AUTO, the 8874 shield, PD-1 to PD-5, BD20, turnout node, frog, keep-alive, Rev H, BOS-1, KITT LINK, Cirkitt, CAN, HSU, GFCI, H6, the layout rules L1 to L22 and the others) are defined once, in the glossary at the end of this report. A.3.3 lists all the layout rules.

Figure E1 (fig/E1-decisions-map.svg) groups the open items by subsystem, colours them by severity, and draws an arrow where one decision should come before another. It shows the main dependencies only; each entry's Effect column gives the rest.

![Figure E1. Open decisions grouped by subsystem](fig/E1-decisions-map.svg)

*Figure E1. Open decisions for the stakeholders, grouped by subsystem, with 24 numbered dependency arrows (main dependencies only). Settled items are shown with a dashed outline for context. Schematic, not to scale.*

### E.1 Register of open questions

The register is grouped by subsystem in the same order as Figure E1. Within each group, the safety items come first.

#### E.1.1 Track power, stops and districts

##### Q-181 (PAQ-1). How the track power stop latches off

- **Question.** As drawn, cutting a CSB1's DC input does not keep track power off when the stop is released; how should the stop latch? (PA-1)
- **Severity.** SAFETY.
- **Why it matters.** Four routes bring track power back with nobody pressing anything: the command station's ESP32 keeps running from the Pi's USB through the isolator; the DRV8874 motor driver resumes by itself and retries every 2 ms on over-current; DCC-EX 5.6.6 re-energises the track 40 ms after an overload, before any EX-RAIL handler runs; and the booster re-powers when RailSync returns. Plugging the barrel jack back in, or releasing a stop that cuts only that lead, can restart trains at their last speeds. D-441 says power returns only on a person's command, with every train stopped first. Source: Q-181 card; system-review.md:1800.
- **Options.** Set out in full in C.3.1, with how each works, its pros and cons and its effect on the rest of the design: (a) Relay stop, VBUS-open USB lead, KITT firmware build; (b) Relay stop and VBUS-open lead, stock firmware; (c) Cut the rail feeds instead of the DC input.
- **Ron's advice.** (a). It is the only option that meets D-441 as written.
- **A check the owner can make** (from the card, on the replacement boards, after the D-451 conditions): set a locomotive moving, pull the barrel jack, plug it back in with USB still connected, and watch whether it starts again by itself. If it does, PA-1 is confirmed on the real hardware.
- **Already answered.** None. Deferred to this report at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7) (D-533).
- **Blocks.** Track power stop, master e-stop design (D-509), booster script, first power-on.
- **Explained in.** Power and protection; Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/power-tree.svg`.

##### Q-164 (PQ-104). How a tripped booster district is restored

- **Question.** After a booster district (A1 or A2) trips, how is it restored so that power returns only on a person's command (D-441)? (P5-110)
- **Severity.** SAFETY.
- **Why it matters.** A booster trip is not reported to the command station or the Pi. The booster sees only RailSync, so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED. An automatic restore when RailSync returns would conflict with D-441 and is not offered. Source: system-review.md:901.
- **Options.** Set out in full in C.3.7, with how each works, its pros and cons and its effect on the rest of the design: (a) Restore from the command station; (b) Restore at the booster.
- **Ron's advice.** (b) once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a).
- **Already answered.** None (card open).
- **Blocks.** Booster script; district detectors; test oval wiring drawing. Every turnout block on a booster district waits for this fix (J-7), see PQ-402.
- **Explained in.** Power and protection; Communications.

##### Q-164 (PQ-111) = Q-183 (PAQ-2). Where RailSync comes from, and the command station's spare pins

- **Question.** Where does the booster's RailSync signal come from, given that the 8874 shield, route c and direct district detector inputs cannot all be fitted to the command station? (P5-127, PA-25)
- **Severity.** MAJOR.
- **Why it matters.** D-412 requires a dedicated command station output for RailSync; D-440 uses both outputs for district B2 and the programming track. From B2's output, a short in B2 or on the RailSync pair drops all three districts. With an 8874 shield fitted, the CSB1 has no free GPIO, so route c (Q-163) and the CSB1-side district detectors lose their pins. Source: system-review.md:953 and :1811.
- **Options.** Set out in full in D.2.3 (with the pin budget of each option), with how each works, its pros and cons and its effect on the rest of the design: PQ-111 (a) = PAQ-2 (a): 8874 shield on the command station, track C as the RailSync feed (about $57.70 CAD, or none if already owned); PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal; PQ-111 (c): Q-128 option B.
- **Ron's advice.** On Q-183 (after the physical audit): PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40). On Q-164 (before the audit): (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c). The Q-183 card states that its answer settles Q-164 PQ-111 too.
- **Already answered.** None. Q-183 was deferred to this report at 06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7) (D-539).
- **Blocks.** Command station hardware; route c (Q-163); district detectors; station hold inputs (PQ-305).
- **Explained in.** Physical connections audit; Communications. Figure: `review/physical-audit/csb1-pins.svg`.

##### Q-164 (PQ-116). What "district live" means

- **Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (P5-108)
- **Severity.** SAFETY.
- **Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from DC-mode PWM, CSB1 retry pulses and a noisy tap, so an edge count can read a dead district as live. Source: system-review.md:992.
- **Options.** Set out in full in D.2.12, with how each works, its pros and cons and its effect on the rest of the design: (a) Live only on valid decoded packets; (b) Edges with a monostable.
- **Ron's advice.** (a). Only packet decoding rejects PWM and retry pulses.
- **Already answered.** None.
- **Explained in.** Communications; Turnout nodes.

##### Q-164 (PQ-117). What the command station does when a district goes dead

- **Question.** What does the CSB1 do on a district-dead event? (P5-108 to P5-110)
- **Severity.** SAFETY.
- **Why it matters.** The interlock note's handler stops trains in and towards that district, but EX-RAIL has no map of which locomotive is in which district, and a district with power and no DCC stops its locomotives only when power is removed (P5-109). Source: system-review.md:999.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Stop trains in and towards that district only | As the interlock note has it. | Least disruption. | EX-RAIL cannot tell which locomotive is where, so the stop may miss a train. | Needs a loco-to-district map first. |
| (b) E-stop every locomotive and power off the dead district's output | EX-RAIL sends a broadcast e-stop and turns off that output. | Stops every locomotive DCC can reach and removes power from those it cannot. | Every train stops for one district's fault. | Restart is a person's command (D-441). |
| (c) Power off every output | All districts lose power. | Removes power from every locomotive. | Stops every train on every district for one district's fault. | Not stated in the record. |

- **Physical status (D-527), added at assembly.** All three options are EX-RAIL behaviour on the command station and need no new connection (this report's reading).
- **Ron's advice.** (b) until EX-RAIL can tell which locomotive is in which district; then review (a).
- **Already answered.** None.
- **Explained in.** Communications; Fail-safes and safety.

##### Q-164 (PQ-123). District names

- **Question.** May the districts be renamed so they cannot be read as block names B1 and B2? (P5-144)
- **Severity.** MINOR.
- **Why it matters.** D-440 calls the programming track B1 and the command station's district B2; blocks B1 and B2 are the oval's west and east curves. A misread name could put a node's DCC tap on the programming output. Source: system-review.md:1043.
- **Options.** (a) Rename the districts in the documents, the wiring drawing and the D-440 record. (b) Keep the names.
- **Ron's advice.** (a).
- **Already answered.** In substance by D-567 (Q-188 JQ-8 (a), 20:17 UTC, 13:17 Vancouver, UTC-7): the command station's districts are renamed (for example CS-MAIN, CS-PROG) and the turnout blocks go on the main district. Ron's reading, to confirm: PQ-123 (a) is settled by D-567 and this card part can close. D-567's rule on turnout blocks applies to the test oval; at full size it holds for at most one district (see PQ-402).
- **Explained in.** Turnout nodes.

##### Q-194 (PQ-401). How the wellness reversing section reverses polarity

- **Question.** Which device reverses the wellness district's (PD-2) polarity: a command station output in MAIN_AUTO, a booster output in BOOST_AUTO, or a separate auto-reverser board? (D-554; P5-401, P5-402)
- **Severity.** SAFETY.
- **Why it matters.** D-554 made the wellness route a reversing section with an auto-reverser. A DCC-EX output can reverse itself, but the whole output inverts and the inversion must beat the neighbouring district's 5 ms trip; the firmware boots that output as PROG, so the mode must be set and locked at every boot. Source: system-review.md:3447.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Command station output B in MAIN_AUTO, PD-2 only | The KITT build sets B to MAIN_AUTO and A to MAIN at every boot and reads them back before PD-2 is powered; A stays the RailSync feed. | No extra part; trips seen by the command station and EX-RAIL; D-441 latch in the same firmware. | Uses the output PROG would use; race against PD-1 not measured (P5-402); boot setting and a mode lock in the Throttle and services required (U-419); PD-1 is a booster district, so the P5-110 fix gates its turnout blocks. | PROG by changeover; one bench gate; a KITT firmware build change. |
| (b) Booster output in BOOST_AUTO | Booster output set to BOOST_AUTO. | Keeps command station output B free. | Booster trips cannot be latched, reported or restored (P5-110); BOOST_AUTO listed for ESP32 only and depends on a RailSync-routed inversion (UNVERIFIED). | PD-2 trips invisible to EX-RAIL. |
| (c) Separate auto-reverser board | A commercial reverser between a booster output and the PD-2 bus. | Independent of firmware. | No part chosen; it must act inside the CSB1's 5 ms window; its trip is not seen unless wired. | One more part and a status input. |

- **Ron's advice.** (a), gated by the P5-402 bench test and the boot-mode check (U-419); (c) as the fallback if the gate fails.
- **Physical status (D-527).** (a) possible with a stated change, timing UNVERIFIED; (b) UNVERIFIED; (c) UNVERIFIED, no part chosen.
- **Expansion (D-569).** Under (a) both command station outputs are in use (A feeds RailSync, B feeds PD-2; system-review.md:3454), so a second reversing section added later needs a booster output (b) or a separate reverser board (c). (c) adds one board per reversing section but has no part chosen. Ron's reading; headroom not yet sized (UNVERIFIED). The D-569 revision pass over Ron's advice is not yet done (handoff/ron.md:107), so the card's advice (a) stands as given.
- **Already answered.** None. D-554 (1) chose the reversing section itself.
- **Explained in.** The full-size layout. Figure: `review/phase5-steps-3-5/step4-districts-and-buses.svg`.

##### Q-194 (PQ-403). How the wellness district proves it is live

- **Question.** What proves PD-2 is live, given that it has no turnout node? (P5-403)
- **Severity.** SAFETY.
- **Why it matters.** Without proof, a dead PD-2 lets its BD20s read clear with a train standing in a hatch opening. Source: system-review.md:3479.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Monitor node M-PD2 on CAN | A node of the turnout node design with a 6N137 tap at the single far end of one unbranched PD-2 bus, reporting on CAN. | Same design and spares; meets D-412's far-end rule; a break anywhere upstream removes the proof. | One more node, supply and housing; the bus doubles back (about 24 m in all). | One more CAN node and about 5.2 W. |
| (b) Detector at the command station | A 6N137 in the enclosure with its own floating 5 V and an edge-counting CSB1 input (PA-26). | No field node. | No 5 V source on the CSB1 (L-33); not at the far end, so a break beyond the tap is not seen; conflicts with the 8874 if fitted (PA-25). | CSB1 header use. |
| (c) Both | (a) plus (b). | Two independent proofs. | The limits of (b) apply. | One more supply and a CSB1 pin. |

- **Ron's advice.** (a).
- **Physical status (D-527).** (a) possible with a stated change; (b) possible only with a separate 5 V supply and a free GPIO (PA-26); (c) as (a) and (b) (system-review.md:3493).
- **Expansion (D-569).** The rule behind (a) applies to every district: each district needs one unbranched bus with its taps at the far end (system-review.md:3040, item 6). Under (a), every district added later that has no turnout node needs its own monitor node, which adds one CAN node (6 m off the CAN length allowance, see JQ-10) and about 5.2 W. (b) uses CSB1 header pins, of which none are free with the 8874 shield (PA-25).
- **Already answered.** None.
- **Explained in.** The full-size layout.

##### Q-194 (PQ-404). Whether the master e-stop also turns off the 12 V node supplies

- **Question.** When the master e-stop is pressed, do the turnout and monitor node supplies go off as well as track and station power? (item J G13; D-509)
- **Severity.** SAFETY.
- **Why it matters.** D-509 drops track and station power but does not say whether nodes, and so servos, lose power. Source: system-review.md:3495.
- **Options.** Set out in full in C.3.6, with how each works, its pros and cons and its effect on the rest of the design: (a) Nodes stay powered; (b) Nodes off too.
- **Ron's advice.** (a), with servo power only during moves (JQ-2 (a)).
- **Physical status (D-527).** Both possible; (b) needs master contacts rated for the supplies (system-review.md:3508).
- **Already answered.** None.
- **Explained in.** Fail-safes and safety; Turnout nodes.

##### Q-129. Which loads go on the layout GFCI bar, and where the fridge compressor relay box plugs in (not yet answered)

- **Question.** Which loads go on the layout GFCI bar, and where does the fridge compressor relay box plug in? (P5-11, P5-21; Phase 5 power and protection PQ-3)
- **Severity.** SAFETY, MAJOR.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. GFCI is required for the full layout (D-451). Section C.3.5 sets the item out in full.
- **Why it matters.** A Class A GFCI trips at 4 to 6 mA, and a trip drops everything on that device at once, the Pi included. The candidate loads are the CSB1 supplies, the 12 V node supplies, the Mega and accessory supplies, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). The relay box is unnamed and its refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11). Source: Q-129 card; Section C.3.5.
- **Options.** Set out in full in C.3.5, with how each works, its pros and cons and its effect on the rest of the design: (a) Everything on one GFCI bar, compressor included; (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies; (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one; (d) The compressor on an ordinary outlet.
- **Ron's advice.** (b), with (c) if the leakage register calls for it.
- **Physical status (D-527).** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).
- **Expansion (D-569).** Each supply added at full size adds leakage to its GFCI; the leakage register sets when a further GFCI bar is needed. Not yet sized (UNVERIFIED). PQ-406 (a) puts the node supplies on the enclosure GFCI.
- **Blocks.** GFCI bar layout and leakage register; the outlet statement in #172.
- **Explained in.** Power and protection.

##### Q-131. The Pi supply: replace or reuse (not yet answered)

- **Question.** Replace the old Pi supply with the official 27 W supply (about $18.68 CAD) regardless of H6, or reuse it if it passes H6 (D-401)? (P5-12; Phase 5 power and protection PQ-4)
- **Severity.** SAFETY.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. Ron's explanation is written on the card.
- **Options (card).** (a) Replace the old supply with the official 27 W supply. (b) Reuse the old supply if it passes H6. Each is set out with how it works, its pros and cons and its effect on the rest of the design in C.3.10.
- **Physical status (D-527), added at assembly.** The official 27 W supply has a two-pin plug (PA-56; C.1.3). No other physical check is stated for this entry.
- **Ron's advice.** Replace: H6 cannot test the supply's internal isolation.
- **Blocks.** The Pi supply line of the D-401 order.
- **Explained in.** Power and protection; The 2026-12-15 incident and mitigations.

##### Q-195 (PQ-402). The booster scheme at full size

- **Question.** Where does the full layout's extra track current come from: more CSB1 boards as boosters, 8874 shields on CSB1 boards, or a commercial booster above 5 A? (P5-406, P5-407)
- **Severity.** MAJOR.
- **Why it matters.** A CSB1 can run as a booster with stock firmware; the 8874 is not a booster. Every turnout ends up on a booster output, so the booster trip fix (P5-110, PQ-104) gates every turnout block. Source: system-review.md:3463.
- **Options.** Set out in full in C.3.4, with how each works, its pros and cons and its effect on the rest of the design: (a) CSB1 boosters, one per two districts; (b) 8874 shields on booster CSB1 boards; (c) A commercial booster above 5 A with an electronic breaker per district.
- **Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered.
- **Physical status (D-527).** (a) possible with a stated change; (b) UNVERIFIED; (c) not possible with 4-turn BD20 sensitivity.
- **Expansion (D-569).** Under (a) each further pair of districts adds one CSB1, its supply and one master relay contact; under (b) each board serves four districts with more supplies. Headroom figures are not yet computed (UNVERIFIED).
- **Already answered.** None.
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-406). Where the full-size 12 V node supplies sit

- **Question.** Are the node supplies grouped in the control enclosure with zone runs, or placed at receptacles near the node groups? (P5-409)
- **Severity.** MAJOR.
- **Why it matters.** The position decides receptacles, GFCI points and run lengths. D-542 keeps receptacle changes out of the fit-out for now. Source: system-review.md:3526.
- **Options.** Set out in full in C.3.3, with how each works, its pros and cons and its effect on the rest of the design: (a) Central at the enclosure; (b) At K receptacles near node groups.
- **Ron's advice.** (a) for phase 1; revisit (b) for PD-4 and PD-5 once receptacles can change.
- **Physical status (D-527).** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542) (system-review.md:3539).
- **Expansion (D-569).** (a) needs enclosure space and GFCI capacity for each added supply; (b) needs a receptacle near each new node group. Neither is sized yet (UNVERIFIED).
- **Already answered.** None. The grouping rule itself is JQ-1 (Q-187) and Q-132 (deferred, E.3).
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-407). The test oval's boards when phase 1 is built

- **Question.** When phase 1 is built, does the test oval stay as the bench with new boards bought for phase 1, or do the oval's boards move?
- **Severity.** MINOR.
- **Source.** system-review.md:3541.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Keep the oval as the bench; buy new for phase 1 | Order 2 CSB1 and 6 or 8 turnout nodes new. | Firmware changes and bench gates tried on the oval first; spares on hand. | Cost: CSB1 about $164.00 to $173.11 CAD each; nodes about $237.64 CAD each (D-408 figure). | Bill of quantities as listed. |
| (b) Move the oval's boards after its tests pass | Both CSB1 and the 4 node Megas move. | Lower cost; proven boards. | No bench while phase 1 runs; 4 nodes cover 4 of 6 or 8 turnouts. | Bill of quantities less 2 CSB1 and 4 nodes. |

- **Ron's advice.** (a) for the CSB1 boards, so a bench stays available; reuse the oval's nodes as phase 1 spares later.
- **Physical status (D-527).** Both possible; the oval's boards are the same parts (system-review.md:3554).
- **Already answered.** None.
- **Explained in.** The full-size layout.

#### E.1.2 Interlocking, occupancy and signals

##### Q-163 (PQ-103). How "lined" reaches the command station (route c)

- **Question.** Route c has been desk-checked; which way does the "lined" permission for a turnout reach the CSB1? (P5-104)
- **Severity.** SAFETY.
- **Why it matters.** EX-RAIL on the CSB1 may run a train over a turnout only while a "lined" latch says the points are proven. In the first build the Pi sets it (D-249) and the latch must expire on its own (D-400). Route c, a direct path from the turnout bus to the CSB1, was checked against the DCC-EX 5.6.6 source and the EX-CSB1 board files (RevB): it is not a product that can be bought, so it means a KITT-built listener board. The only spare serial port is GPIO 16/17 at the header pins D11 and A5, at 3.3 V logic, not 5 V tolerant; with the 8874 shield fitted those pins drive track D, so the adapter cannot connect (confirmed). A latch never expires on its own in DCC-EX, so a dead adapter fails unsafe exactly like a dead Pi. Source: Q-163 card; `review/route-c-check-2026-12-22.md`; system-review.md:894.
- **Options.** Set out in full in D.2.2, with how each works, its pros and cons and its effect on the rest of the design: A. No route c; B. KITT-built adapter on Serial2; C. KITT-built adapter over the CSB1's Wi-Fi; D. Nodes speak LCC or CBUS to a third-party adapter. For (B), the CSB1 revision and its +3V3 current are also UNVERIFIED.
- **Ron's advice.** (A) now, with (B) studied again once the CSB1 schematic shows whether GPIO 16/17 reach a header on the revision in hand and the RailSync choice (PQ-111, Q-183) is made. (B) is not yet shown to be physically possible (D-527) and collides with the shield; (C) puts a radio on a safety signal; every option still needs the latch expiry.
- **Linked: Q-183 PAQ-2.** The Q-183 card states that its answers also settle the PQ-103 part. If PAQ-2 (a) (the 8874 shield) is chosen, option (B) has no physical path on this board; PAQ-2 (b) keeps GPIO 16/17 (IO16, IO17) free for (B) (system-review.md:1815 to :1816).
- **Already answered.** None.
- **Blocks.** Automated runs through turnouts.
- **Explained in.** Communications; Physical connections audit.

##### Q-163 (PQ-115). How block occupancy reaches EX-RAIL

- **Question.** How does block occupancy reach EX-RAIL, and where do the test oval's BD20 outputs land? (P5-107)
- **Severity.** SAFETY.
- **Why it matters.** No designed path takes occupancy to EX-RAIL; today it reaches EX-RAIL only through the Pi. With the shield fitted the CSB1 has no free GPIO. Source: system-review.md:984.
- **Options.** Set out in full in D.2.1, with how each works, its pros and cons and its effect on the rest of the design: (a) BD20s on the turnout Megas, expiring latch; (b) Also wired to CSB1 inputs; (c) BD20s on hut 0, no EX-RAIL path.
- **Ron's advice.** (a). It fails to "occupied" with the Pi offline and needs no CSB1 inputs.
- **Already answered.** None.
- **Blocks.** Test oval BD20 wiring.
- **Explained in.** Communications; Turnout nodes.

##### Q-178 part 6. Which board reads each BD20

- **Question.** Does the hut 0 Mega read the BD20 detectors, or the nearest turnout controller?
- **Severity.** MAJOR.
- **Why it matters.** It sets where each BD20 is wired and is the hardware half of PQ-115. Item J proposes BD20 logic inputs on the turnout Mega at D32 and D33 and a loop-back test output at D4 and D5, pending this answer (system-review.md:1935, :1951; gap G4 at system-review.md:2602).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| The nearest turnout controller | Each BD20 is read by the turnout Mega in its box and reported on CAN. | Matches D-456 (a box at each turnout) and D-412; short leads; enables PQ-115 (a). | Uses two Mega inputs per box; BD20 loop-back must toggle (a current transformer passes no DC; amplitude UNVERIFIED, G4). | PQ-115 (a) or (b). |
| The hut 0 Mega | All BD20s wired back to hut 0, as the merged O&M shows. | One reading board. | Long leads from each box; no EX-RAIL path (PQ-115 (c)). | PQ-115 (c). |

- **Ron's advice.** The nearest turnout controller, matching D-456 and D-412.
- **Already answered.** Parts 1 to 5 of Q-178 (D-541): 22 in radius; Cirkitt may own track geometry (advice only); the geometry file beside each layout's map; Peco SL-E88 and SL-E89 as a pair; solder every joint with rail joiners, with thermal expansion to evaluate (owner's note: indoors, worst case about 15 degrees C either way). Part 6 deferred to this report at 06:43 UTC 2026-12-22 (23:43 Vancouver 2026-12-21, UTC-7).
- **Explained in.** Turnout nodes; Communications.

##### Q-166 (PQ-120). Signal heads at district edges

- **Question.** Must a signal head that leads into another district show red unless its node has proof that district is live? (P5-126)
- **Severity.** MAJOR.
- **Why it matters.** The heads are physical model signals beside the track, driven by the turnout node. Trains do not obey them; people read them. A node lowers its heads only when its own district is dead, so a head guarding the entrance to a dead district can show proceed. This answers the owner's question "real or physical" on the card. Source: Q-166 card; system-review.md:1021.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Second DCC-presence input | Each such node also taps the district ahead. | Head shows the true state of the way ahead. | One more opto input and lead per such node. | Changes the approved node design (D-395, D-412). |
| (b) Place district gaps so no head crosses a boundary | Gap positions chosen so every head guards track in its own district. | No new parts. | Constrains gap positions; may not be possible everywhere. | District plan (PQ-402). |
| (c) No change | EX-RAIL and the interlocking stop the trains. | Nothing to do. | A lamp can tell a person the way is clear when it is not; depends on CSB1-side detectors not yet designed. | None. |

- **Ron's advice.** (b) where the gaps allow it, otherwise (a).
- **Already answered.** PQ-109 (a): a hand throw from the Throttle at the Pi's own screen stays allowed, with the node's checks (D-548). PQ-119 (c): a clock on each node switches its street lamps, with no command (D-555; clock module per node UNVERIFIED).
- **Blocks.** Signal head placement.
- **Explained in.** Communications; Turnout nodes.

##### Q-195 (PQ-408). How block lights 2 to 4 get their data on the full layout

- **Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data, given that the Pi cannot send on CAN? (P5-420)
- **Severity.** MAJOR.
- **Why it matters.** The owner approved five lights per block on 2026-12-12. On the oval, lights 2 to 4 are driven from Pi data over hut 0's USB link. At full size the nodes are on a CAN chain where the gateway only listens (D-400 (2)). Source: system-review.md:3556.
- **Options.** Set out in full in D.2.9, with how each works, its pros and cons and its effect on the rest of the design: (a) DCC accessory commands; (b) Light controllers on USB, as hut 0; (c) The Pi transmits on CAN for lights only; (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK.
- **Ron's advice.** (a), because it needs no new link and keeps D-400 (2).
- **Physical status (D-527).** (a) possible with a stated change (EX-RAIL and node firmware; PCA9685 and pins on the node UNVERIFIED, U-423); (b) UNVERIFIED (I2C reach, USB reach); (c) possible physically, against D-400 (2); (d) possible (system-review.md:3571).
- **Expansion (D-569).** Under (a) each block added later adds accessory commands to the DCC signal of its district. The DCC bandwidth left after 20 blocks is not computed (UNVERIFIED). Under (b) each new block group far from the station hub needs its own light controller and more USB reach (Q-184).
- **Already answered.** None.
- **Explained in.** The full-size layout; Communications.

#### E.1.3 Turnout nodes

The turnout node is the controller box at each turnout: it drives the servo that moves the points, reads the point contacts, IR beams and RFID readers, drives the signal lamps, switches the frog polarity, and reports on CAN. Item J (system-review.md:1884) is the full design check. Figure: `review/physical-audit/mega-node-pinmap.svg`.

##### Q-187 (JQ-1, JQ-2, JQ-3). Node power: the supply, the servo and brown-out

- **Question.** How is 12 V supplied to the four test oval nodes, how is the servo powered and held, and how is each Mega protected against brown-out? (J-2, J-5, J-10)
- **Severity.** SAFETY.
- **Source.** system-review.md:2393, :2404, :2413.

JQ-1, the 12 V supply. Four nodes worst case about 58.7 W (every servo stalled, every lamp lit, every reader field on); typical about 20 W. The ordered GST40A12 is 40 W and would sit in its overload hiccup band.

- **Options.** Set out in full in C.3.2 for JQ-1, with how each works, its pros and cons and its effect on the rest of the design: (a) One GST60A12-P1J for T1 to T4; (b) Two GST40A12-P1J, two nodes each; (c) One certified supply per node (D-242 as recorded).

JQ-2, servo and Peco spring. With node power off, only the Peco over-centre spring holds the blades.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Spring kept, servo powered only during moves | Servo V+ switched by a pin in series with the keep-alive, on only for a commanded move plus settle time. | Blades stay at an end with no power; no standing stall; no live servo between moves. | One more pin and a series switch; contacts must sense the tie-bar side. | Accessory buck sized on brief stalls. |
| (b) Spring kept, servo powered as drawn | Servo live whenever the keep-alive runs. | No extra switch. | Standing stall if end points are tight; servo live between moves. | Buck sized for continuous stall. |
| (c) Spring removed | The servo holds the blades. | No spring force. | Needs servo power at all times, conflicting with the keep-alive cut; blades can drift with power off. | D-540-style passive state not met. |

JQ-3, brown-out. The Mega's stock brown-out reset is 2.7 V; it is specified only from 4.5 V, so it can run out of specification while the servo rail is live.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Brown-out 4.3 V by fuse | Extended fuse written at the bench through the ICSP header, plus an undervoltage cut-off on each keep-alive timer. | Reset before correct operation is lost; no purchase. | A bench procedure per board and after any bootloader reflash. | Bench procedure in the O&M. |
| (b) Supervisor chip | A 4.3 to 4.6 V supervisor on each Mega reset and on the timer. | No fuse change. | An extra part per node. | None on firmware. |
| (c) Both | (a) and (b). | Two layers. | Both costs. | As (a) and (b). |

- **Physical status (D-527), added at assembly.** JQ-1: see C.3.2. JQ-2 (a) switches the servo supply: the 2N7000 drawn cannot switch the servo and no servo regulator is chosen (PA-3; J-1, J-5; SA-19 in A.4.5); the 2N7000 drop and the servo stall current are on the parts check list in D.3.5 (U-31, U-29). JQ-3 (b) and (c) name no supervisor part. JQ-2 and JQ-3 are UNVERIFIED until those parts are chosen and checked.
- **Ron's advice.** JQ-1 (b) unless the bench-measured worst case is under about 48 W, then (a); all supply options fail safe and (b) keeps margin. JQ-2 (a): no live servo between moves and no standing stall. JQ-3 (a): the fuse closes the brown-out window with no new part.
- **Already answered.** None (card open).
- **Blocks.** Node supply order; node drawing. JQ-1 feeds Q-132 (deferred, E.3) and PQ-406.
- **Explained in.** Turnout nodes; Power and protection.

##### Q-165 (PQ-108, PQ-121, KQ-1). IR emitters, lamp rail and lamp driver

- **Question.** How are the IR emitters driven, does the keep-alive-switched lamp rail meet D-397, and which lamp driver do the nodes use? (P5-113, P5-122, K-1 to K-8)
- **Severity.** PQ-108 SAFETY; PQ-121 MAJOR; KQ-1 SAFETY.
- **Source.** system-review.md:929, :1029, :1215.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| PQ-108 (a) Per-beam IR drive | Three enables gate the D10 modulation output, one emitter per slot. | A blocked receiver cannot read a neighbouring emitter as clear; crosstalk detectable (D-001). | Three pins (the Mega has about 19 spare). | Pin map D25 to D28. |
| PQ-108 (b) One shared drive | As drawn. | No extra pins. | A blocked receiver can read a neighbour's emitter as CLEAR (PR #193). | None. |
| PQ-121 (a) Keep-alive-switched lamp rail meets D-397 | TBD62083 inputs pulled down; lamp rail cut by the keep-alive; confirmed against the datasheet first. | No part change. | Rests on the pull-down datasheet check. | D-397 addition 2 met on the Mega. |
| PQ-121 (b) High-side drivers | Source drivers so a short to 0 V reads dark. | Covers that fault. | A part change for a display-only fault (D-320). | Node board change. |
| KQ-1 (a) Keep TBD62083APG (Mega) and PCA9685 (Nano), no MAX7219 | Current designs. | Goes dark on a controller fault without firmware; one channel per lamp; lamps off the reader bus. | None found. | D-408, D-395, D-397 unchanged. |
| KQ-1 (b) MAX7221 with nine conditions | Matrix driver with the item K conditions. | Fewer driver chips. | Dark state rests on the keep-alive V+ cut; one chip serves all four heads (K-4). | Conditions added to bench checks. |
| KQ-1 (c) MAX7219 on the shared SPI bus | As item K describes. | Fewer chips. | No reset pin, keeps the last aspect lit through a controller reset (K-1); one bad write lights every lamp (K-2); about $148 CAD for the test oval. | Lamps on the reader and CAN bus. |

- **Physical status (D-527), added at assembly.** PQ-121 (a) rests on the TBD62083APG datasheet (pinout, input pull-down), which is on the D.3.5 list (U-23). For KQ-1, the audit found that a MAX7219 or MAX7221 is not dark when its controller fails (PA-13, D.3). No physical verdict is stated for the PQ-108 drive parts: UNVERIFIED.
- **Ron's advice.** PQ-108 (a), PQ-121 (a), KQ-1 (a).
- **Already answered.** None (card open).
- **Blocks.** Turnout node design and firmware (D-408); test oval order list.
- **Explained in.** Turnout nodes.

##### Q-165 (PQ-110) = Q-183 (PAQ-3) = JQ-9. Where the test oval's 12 readers connect

- **Question.** Where do the RFID readers connect on each turnout Mega? (P5-118, P5-119, PA-17, J-14, J-15)
- **Severity.** MAJOR.
- **Why it matters.** As drawn, the readers share the MCP2515 CAN controller's SPI bus, so a reader or lead fault silences the node on CAN. Source: system-review.md:943, :1821, :2464.
- **Options.** Set out in full in D.2.6 (oval table), with how each works, its pros and cons and its effect on the rest of the design: (a) HSU on Serial1 to Serial3 (= PAQ-3 (a), JQ-9 (a)); (b) USART in master SPI mode; (c) software SPI on spare pins; (d) a reader controller per box on CAN (= JQ-9 (c)); (e) shared SPI with a buffer per reader (= PAQ-3 (b), JQ-9 (b)).
- **Ron's advice.** HSU on Serial1 to Serial3 (JQ-9 (a), PAQ-3 (a)). The earlier card (Q-165) advised software SPI if the loop budget held; the item J and physical audit work since found HSU the better choice.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN (system-review.md:1821, :1825). If (a) is chosen on Q-183, that one answer settles PQ-110, JQ-9, PQ-112 and JQ-10 (see Q-167 below).
- **Already answered.** None. Q-183 deferred to this report (D-539).
- **Explained in.** Turnout nodes; Physical connections audit.

##### Q-183 (PAQ-4) = JQ-17, and JQ-18. Turnout controller board, per turnout or per pair (D-539)

- **Question.** Is the turnout controller a Mega 2560 (D-408) or a Nano-family board, and is there one controller per turnout or one per pair of turnouts?
- **Severity.** JQ-17 MAJOR; JQ-18 SAFETY (a pair controller reverses D-387).
- **Why it matters.** The owner asked (D-539) for an evaluation of whether a Nano meets the requirements, the cost difference, and a full reconsideration of one controller per turnout against one per pair. Item J did that work (system-review.md:2353). In short: the classic Nano cannot take the readers within D-409 (PA-45, J-28); the Nano Every takes one reader on its serial port; the Nano R4 has on-chip CAN but uses 21 of 21 pins and its stock servo library starts at mid-travel (J-32). Per node, board-dependent parts only, before tax and shipping: Mega design $62.21 CAD; clone Nano $43.94; Nano Every $50.80; Nano R4 $45.18; genuine Nano $69.48. Once readers need their own nodes (any Nano-family board on the oval except the R4 with buffers), four reader nodes are added: oval totals against the Mega are about +$378.71 CAD (genuine Nano), +$210.59 (Every) and +$160.01 (R4). A Mega per pair does not fit as drawn (J-33); a Nano per pair is not possible (J-34); the net saving of a pair controller is about $120 CAD on the oval and $255 to $300 CAD at full size (estimates).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-17 (a) = PAQ-4 (a): one Mega 2560 with sensor shield per turnout | Readers on HSU. | Pins for every function (49 to 53 of 68 used); 8 kB SRAM; lamps dark by hardware; cheapest on the oval once readers are counted. | Larger board and box. | D-408 final. |
| JQ-17 (b): Nano R4 per turnout after a bench prototype | On-chip CAN. | About $17 CAD less per node. | MISO buffers; 21 of 21 pins; servo start defect; libraries UNVERIFIED; D-395 re-approval. | New platform. |
| JQ-17 (c) = PAQ-4 (b): classic Nano with reader nodes on CAN | D-395 board, readers on separate nodes. | Smaller board. | Reverses D-409 and D-410 for the oval; about +$379 CAD on the oval; beam enables on an MCP23017. | Four more CAN nodes on the oval. |
| JQ-18 (a): one controller per turnout | As drawn (D-387). | Keeps D-329 layer 5 independence; fits as drawn. | Cost only. | None. |
| JQ-18 (b): one Mega per pair | Lamp shift registers, a 2 A or larger buck, both turnouts in one district, readers capped at three. | About $120 CAD (oval) and $255 to $300 CAD (full size) saved. | Reverses D-387 (SAFETY) and D-329 layer 5; does not fit as drawn; a dead pair node takes out both turnouts of an interlocked pair. | Box positions redrawn against D-456. |

- **Ron's advice.** JQ-17 (a) and JQ-18 (a). The Nano R4 is a candidate for later only after a bench prototype (J-32).
- **Expansion (D-569).** The Mega leaves 15 to 19 pins spare per node (49 to 53 of 68 used); the Nano R4 leaves none. A per-turnout controller adds turnouts one box at a time.
- **Already answered.** None. Owner's note on Q-183 (D-539): evaluate the Nano and the cost difference, and reconsider per turnout against per pair; D-408 stays the working assumption.
- **Explained in.** Turnout nodes.

##### Q-178 part 7 = JQ-6. Frog relay rating

- **Question.** Is the frog relay rated for a district short?
- **Severity.** MINOR (J-38); the Q-178 card is MAJOR.
- **What changed since the card.** The card compared a G5V-1 (1 A) with a 5 A district short. Item J found the order list has the Omron G2R-1-E (16 A continuous, 30 VDC resistive); BOM line 8 still lists a G2R-2 at 5 A (PA-54). The DRV8874 cuts a short at 6 A minimum, 10 A typical, and retries every 2 ms (J-38, system-review.md:2256). The card's own options were "a frog relay rated for the district short" or "keep the G5V-1", and the card advised a heavier relay, because a 1 A contact on a 5 A short welds or burns. With the G2R-1-E (16 A) on the order list, item J changes the advice to JQ-6 (a): the G2R-1-E is the rated relay, used under the switching rule (system-review.md:2438 to :2444).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-6 (a): G2R-1-E with a switching rule | Only the enable relay's NO contact makes and breaks frog current; the route relay changes over only with the enable open (drop, wait 25 ms or more, move); BOM line 8 corrected. | 16 A continuous against 6 to 10 A pulses; already on the order list. | NC rating not listed by UL and CSA; contact wetting below 100 mA. | Periodic frog continuity check in maintenance. |
| JQ-6 (b): a heavier relay | Larger relay. | None found. | Larger coil and part. | Budget change. |

- **Physical status (D-527), added at assembly.** The G2R-1-E inductive DC rating is on the D.3.5 list (U-31, PA-54): UNVERIFIED until read from the maker's data.
- **Ron's advice.** (a).
- **Already answered.** Q-178 parts 1 to 5 (D-541), see part 6 above.
- **Explained in.** Turnout nodes.

##### Q-167 (PQ-112) = JQ-10 = Q-183 (PAQ-3 (a), full-size part). RFID readers on the full layout

- **Question.** On the full layout, where do readers in blocks with no turnout connect? (P5-130, PA-39, J-16)
- **Severity.** MAJOR.
- **Why it matters.** Many full-layout blocks have no turnout, and D-409 requires a short lead from each reader to its controller. Source: system-review.md:961, :2473.
- **Options.** Set out in full in D.2.6 (full-size table), with how each works, its pros and cons and its effect on the rest of the design: (a) reader nodes on CAN (= JQ-10 (a)); (b) readers on the nearest turnout node over long SPI; JQ-10 (b): reader nodes on a Nano R4; (c) readers only at turnouts.
- **Ron's advice.** PQ-112 (a) = JQ-10 (a), confirmed after the test oval CAN bench checks and once the full-layout station positions are known.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN. If (a) is chosen on Q-183, that one answer settles PQ-110, JQ-9, PQ-112 and JQ-10.
- **Expansion (D-569).** The full-size CAN chain on route revision 2 is about 64 to 71 m installed for 17 to 22 nodes, against 168 to 198 m allowed (300 m less 6 m per node, S-9.7.1.1; system-review.md:3206, :3044). Each added node costs 6 m of allowance plus its own run. The installed length, the bit timing and any node count beyond 22 are to be confirmed by the bench test at the installed length (L-117). Readers range from 10 to 40 at full build-out depending on this answer (system-review.md:3042).
- **Already answered.** PQ-122 (a): the RFID bench lot first ($45.40 CAD), the full order ($306.50 CAD) after its checks pass (D-547). PQ-114 stays deferred to after Phase 5 (Q-044; E.3). PQ-112 deferred to this report at 07:19 UTC 2026-12-22 (00:19 Vancouver, UTC-7).
- **Explained in.** Turnout nodes; Communications.

##### Q-189 (JQ-11 to JQ-16). Readers and the CAN link on the turnout nodes

- **Question.** Six choices on the RFID bench lot, reader direction and fields, and the CAN cable, link spec and isolated supply.
- **Severity.** MAJOR.
- **Source.** system-review.md:2482 to :2533.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-11 (a) Widen the bench lot | $45.40 CAD lot plus one anti-metal tag pack; tests at real car height with and without car weight, and on a die-cast locomotive. | Results decide whether 13 readers and 50 stickers are the right parts. | Short delay. | Runs on a bench supply (D-264). |
| JQ-11 (b) Bench lot as listed | The $45.40 CAD bench lot as listed (D-547), without the anti-metal tag pack or the car-height and die-cast cases. | No added parts. | The cases (a) adds are not tested before the full order (Ron's reading). | Full order after the listed checks (D-547). |
| JQ-12 (a) Direction from straight-block pairs only | Curve readers give identity only. | No hardware change. | Direction only after a straight. | Tag rules document. |
| JQ-12 (b) Longer pair window on curves | Code and configuration change. | Direction on curves. | More chance of pairing reads from different passes. | occupancy.toml change. |
| JQ-13 (a) Fields alternate (D-409 (1)) until the bench lot | Fields switched in turn within each box. | No field interference; lower current. | About 1.3 read attempts per reader at 60 mph scale. | Maximum scale speed over readers set low. |
| JQ-13 (b) Fields on together where proven | For readers staggered 150 mm or more that the bench shows do not interfere. | About 3 attempts at 60 mph scale. | Needs bench proof per spacing. | D-409 (1) amended. |
| JQ-16 (a) R1SX with preload | Keep the ordered isolated DC-DC with a 250 ohm preload; record the 1 kVDC barrier. | Parts already ordered. | About 20 mA wasted per node. | Logic budget includes it. |
| JQ-16 (b) R1SX 3 kV version | Higher barrier part. | 3 kVDC barrier. | Different part. | Order change. |
| JQ-16 (c) Integrated isolated transceiver | For example TI ISOW1044 (price, stock, footprint UNVERIFIED). | One part fewer. | SMD on an adapter; not checked. | BOM change. |

JQ-14 (CAN cable pinout: (a) NMRA S-9.7.1.1; (b) main's colour rule) and JQ-15 (CAN link spec: (a) written spec, heartbeat node to Pi only; (b) gateway heartbeat) are set out in full in D.2.4 and D.2.5.

- **Ron's advice.** (a) on all six. For JQ-16, price (c) for full size.
- **Note on JQ-11 (b).** system-review.md:2487 words (b) as "full order now", which D-547 has since overtaken (the bench lot comes first in any case). The card words (b) as "bench lot as listed", which is the wording used above.
- **Expansion (D-569).** JQ-15 (a) gives every node an id held in EEPROM and checked against straps at boot, sent in every frame (system-review.md:2519). The number of ids the strap scheme allows, and so its node ceiling against 17 to 22 nodes at full build-out and later growth, is not stated in the record (UNVERIFIED). JQ-14 and the CAN length: see Q-167 (64 to 71 m installed against 168 to 198 m allowed).
- **Already answered.** None (card open). JQ-4, JQ-5, JQ-7 and JQ-8 were answered (a) by D-567.
- **Blocks.** Node drawing; RFID order; CAN cable.
- **Explained in.** Turnout nodes; Communications.

#### E.1.4 Station machines and the beer chain

The beer chain is the sequence from the fridge to the person: loading (fridge and elevator), the train run, unloading (the unloader), the wall lift, the pickup and the BOS-1 order station. Figures: `review/phase5-steps-3-5/step3-beer-chain-sequence.svg` and `review/phase5-steps-3-5/step3-beer-chain-safety.svg`.

##### Q-180 (PAQ-7). Rev H connectors J5 and J3 are the same part

- **Question.** On Rev H, J5 (the serial link to the Pi) and J3 (the motor connector) are the same JST B4B-XH-A 4-pin part, so a J5 lead fits J3; change J5 before the boards are made? (PA-6)
- **Severity.** SAFETY, urgent.
- **Why it matters.** A lead plugged into J3 puts motor phase output (up to 24 V) onto the Pi and hub side, with no barrier. The owner approved 10 boards at 04:39 UTC 2026-12-22 (21:39 Vancouver 2026-12-21, UTC-7) (D-530). Source: Q-180 card; system-review.md:1862.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Change J5 on this order | riley316 asks PCBWay; J5 becomes a connector a 4-pin XH lead cannot enter. | Removes the hazard at the board. | Footprint change, re-quote, short delay; possible only if production has not started. | J5 leads made to the new part. |
| (b) Keep the boards, control the leads | Colours and labels on both leads, a cover over J3 once the motor lead is fitted, a check of each lead before power. | No delay. | Relies on people every time a lead is moved. | Commissioning step added. |
| (c) As (b), plus a second USB isolator | The station hub goes behind one more USB isolator, so a wrong lead cannot reach the Pi. | A mis-plugged lead no longer reaches the Pi. | A hub behind an isolator at full speed is untested (UNVERIFIED); one more hub tier and part. | USB tier count rises by one (Q-184). |

- **Ron's advice.** (a) if the order can still be changed; otherwise (c).
- **Already answered.** Deferred to this report at 07:38 UTC 2026-12-22 (00:38 Vancouver, UTC-7) (D-551). The note to riley316 asking whether PCBWay has started is not posted, and the order proceeds as it stands. Ron's note on D-551: if production starts before this report is settled, (a) is no longer open and the choice is between (b) and (c). Whether production has started is not known (UNVERIFIED).
- **Blocks.** Rev H order (D-530); J5 leads.
- **Explained in.** Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/isolation-domains.svg`.

##### Q-193 (PQ-301). Unloading siding track cut-out

- **Question.** Does the unloading siding get a relay track cut-out, and which contacts must be closed for its feed to be live? (P5-306, P5-315)
- **Severity.** SAFETY.
- **Why it matters.** "Train stopped" at the unloader has no defined source (D-511). A coil fed only through the plates-open-and-clear contact keeps the siding live whenever the plates are open, which includes the manual pickup of the first full-size runs. Source: system-review.md:2919.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Cut-out with three contacts in series | A relay in the siding feed, its coil fed through the plates-open-and-clear contact, a pickup key switch (RUN or PICKUP) and an ES2 relay contact; opens on a broken wire or lost coil. | No train in the siding can move by any means while the plates grip; the siding is dead while a person reaches in; an ES2 press also makes the siding dead; needs no CSB1 pin. | A relay, gap set, key switch and one more ES2 contact; BD20 blind while dead; a welded contact fails unsafe unless the relay is force-guided and read back (BC-306); the person must turn the key. | Dispatcher rule P5-305; plates sensor must give an active healthy signal (PA-9); key procedure in the D-534 report. All parts UNVERIFIED. |
| (b) Cut-out on the plates contact only | As (a) without the key switch and ES2 contact. | Fewer parts; dead while the plates grip. | Live during every manual pickup; an ES2 press does not stop a train in the siding. | P5-315 stays open. |
| (c) No cut-out | The not-home hold at the CSB1 once an input exists (D-511 (4)). | No track change. | Hand-throttle driving not covered; depends on PQ-305; live during the pickup. | "Train stopped" stays undefined. |

- **Ron's advice.** (a): the only option that covers every way of driving a train and makes the siding dead while a hand is in it.
- **Already answered.** None (card open).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-303). Can-fall protection at the transfer points

- **Question.** Must every can transfer point have a catch below it and a hardwired check that the receiving car or cart is in place? (P5-302)
- **Severity.** SAFETY.
- **Why it matters.** The rail is at about 2.30 m. Only the Pi checks that the car is under the elevator ramp and the gondola under the unloader. A can of about 0.37 to 0.39 kg falling from about 2.30 m lands in a room in use. Source: system-review.md:2933.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Catch and hardwired permissive | The L22 catch under every transfer point, plus a mechanical stop at the ramp end and roll-off that only the car or gondola in place opens, or contacts the station boards read. | A Pi fault or wrong port cannot drop a can on a person. | Mechanical design on #173; inputs are short. | #173 ramp and roll-off designs; L22 confirmed for stations. |
| (b) Catch only | L22 at the stations; permissives through the Pi. | No mechanism change. | A dropped can still leaves the station; only the catch stops it. | L22 confirmed for stations. |
| (c) Pi checks only | Arrival check and Pi permissives. | Nothing new. | Depends on software and the right port (P5-101). | None. |

- **Physical status (D-527), added at assembly.** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7).
- **Ron's advice.** (a).
- **Already answered.** None.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-304). Pinch protection at the pickup (wall lift)

- **Question.** Does D-482's rule (detect a hand and release, not only stop) also apply to the wall lift at the pickup opening? (P5-303)
- **Severity.** SAFETY.
- **Why it matters.** The lead screw can push about 460 N before losses; the hand-clear sensor fails "clear" on a broken wire (PA-9); a power-off hold required by D-540 can keep a trapped hand trapped. Source: system-review.md:2947.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Detect and release, with a no-trap hold | Measured force at the chosen motor current; a guard that leaves the basket path reachable only at the bottom and stopped; a hand-clear sensor with an active healthy signal; a D-540 hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). | Same rule at both places a hand meets a machine; D-482 and D-540 both met. | Lift design work; one input for hand clear. | #173 lift and towers; D-540's hold narrows to non-trapping methods. |
| (b) Guard and hand-clear sensor only | As (a) without the force evaluation and with any hold method. | Less work. | Force unknown; a brake or self-locking stage can hold a trapped hand. | D-540 unchanged. |

- **Physical status (D-527), added at assembly.** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7). The power-off hold of the wall lift with a full can is on the D.3.5 list (U-13, U-14).
- **Ron's advice.** (a): a held lift that traps a hand is the case D-482 names.
- **Already answered.** None.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-305). How station holds and stop beams reach the command station

- **Question.** How do the stop beams and station holds reach EX-RAIL on the CSB1? (P5-301)
- **Severity.** SAFETY.
- **Why it matters.** 6 to 8 inputs are needed against about 5 free CSB1 pins without the 8874 shield and none with it; 3.3 V logic; 9 to 11 m runs at full size; no isolation designed. Source: system-review.md:2960.
- **Options.** Set out in full in D.2.8, with how each works, its pros and cons and its effect on the rest of the design: (a) One isolated input board at the CSB1; (b) Relay cut-outs where possible; (c) Through the Pi until a CSB1 bridge exists.
- **Ron's advice.** (b) with (a) for the remaining inputs.
- **Expansion (D-569).** The test oval alone needs 6 to 8 inputs against about 5 free CSB1 pins without the 8874 shield, and none with it (system-review.md:2964). Each station added later adds its holds and stop beams. (b) takes the holds off the CSB1 inputs, so it leaves the most room; (a) adds inputs one board at a time, through direct pins or an expander (PAQ-2). The input count at full size and beyond is not yet sized (UNVERIFIED). The expansion view supports Ron's advice ((b) with (a)) rather than changing it (Ron's reading).
- **Already answered.** None.
- **Blocks (Q-193 as a whole).** Station designs (#172, #173); CSB1 input plan; first full-size runs.
- **Explained in.** The beer chain; Physical connections audit.

##### Q-197 (PQ-306). Where unloading is confirmed at full size

- **Question.** At full size, how does the person who took the can confirm it, so that the next leg may start? (P5-307)
- **Severity.** MAJOR.
- **Why it matters.** TAKEN is typed at the Pi's own keyboard (D-511 (1)). It releases the next leg, so whatever confirms it is a train-release trigger and needs its own message class in a D-545 link spec. Source: system-review.md:2974.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Pi keyboard within sight of the pickup | Follows Q-170 and PQ-118. | No new hardware or trigger. | Ties the enclosure or keyboard position to the pickup. | Decided with Q-170 and PQ-118. |
| (b) BOS-1 card tap | The Pi accepts a tap at the pickup as TAKEN, logged with the card. | Existing hardware; identifies who took it. | Makes the order station a train-release trigger; any card, including a copied UID (P5-138), could start a train while a hand is at the car. | Amends D-511 (1) for full size; BOS-1 link spec changes. |
| (c) Wired CONFIRM button at the pickup | One input on a pickup-corner board, sent as its own message class. | A dedicated gesture that cannot be confused with an order. | Competes for the wall-lift board's one spare input (P5-303); still a train-release trigger. | Input allocation; link spec. |

- **Physical status (D-527), added at assembly.** (c) needs a free input on a pickup-corner board; the wall-lift board has one spare input, which it competes for (P5-303). UNVERIFIED until the input allocation is made.
- **Ron's advice.** (c) if the input allocation leaves an input free, otherwise wait with Q-170. The typed TAKEN stays the fallback, and the test oval stays typed.
- **Already answered.** None.
- **Explained in.** The beer chain; KITT LINK as the tool.

##### Q-184 (PAQ-6, PAQ-8). Full-size machine links and cables into the wellness room

- **Question.** How do the full-size machines link to the Pi, and how do cables reach the wellness room? (PA-16, PA-38)
- **Severity.** MAJOR.
- **Why it matters.** From a print-area enclosure the stations are 7.7 to 10.9 m away by route, beyond one passive USB segment (about 5 m). The wellness room's e-stop (D-518) and hatch devices need cables in, and no new openings are planned except the two hatches. Source: system-review.md:1851, :1873.

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Wellness (a): through the hatch frames | A gland or channel in each hatch's fixed frame. | No new opening. | Frame design must take it. | R-wall-hatch includes the route. |
| Wellness (b): a separate sealed sleeve | A new penetration. | Clean routing. | A new opening; L19 amended; seal review. | L19 changes. |
| Wellness (c): no device inside the room | The room's e-stop moves outside. | Fewer cables. | Changes D-518's e-stop position. | D-518 amended. |

The machine link options (PAQ-6) are set out in full in D.2.7: (a) enclosure in the print area with station hub H2 and a USB repeater; (b) enclosure at E2, in the pool table room; (c) station bus on Cat5e; (d) enclosure at E3, in the arrival area. The table above gives the wellness room cable options (PAQ-8).

- **Ron's advice.** Decide the enclosure position first (Q-170). With the print area: links (a) for the first full-size runs and (c) as the long-term path; wellness (a).
- **Expansion (D-569).** USB through hubs and repeaters reaches at most about 30 m from the Pi (PA-16), so each added station far from the enclosure needs another tier; a station bus on Cat5e (c) is made for distance and further stations (D-501).
- **Already answered.** None. Deferred to this report at 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7).
- **Explained in.** Physical connections audit; The full-size layout. Figure: `review/physical-audit/data-links.svg`.

#### E.1.5 Full-size layout and the building

Figures: `review/full-size-layout-study/fig8-combined.svg` (combined route, revision 2) and `review/full-size-layout-study/fig9-phase1.svg` (phase 1).

##### Q-175. The combined route and its turnout count

- **Question.** Is the combined route the design route for the full-size layout, and with how many turnouts? (D-528, D-531)
- **Severity.** SAFETY.
- **What has changed since the card.** The card asked about the route as drawn at 03:50 UTC (about 242 ft, 12 turnouts). Route revision 2 followed the owner's markup: about 255 ft of main, six junctions, two passing sidings, 14 turnouts at maximum build-out, the wellness route as a reversing section, and a third wall opening at W2 (D-554; study 6.3b). D-554 (3) records the owner's note that the drawing shows maximum expansion and the kitchen and wellness room part is built first. Ron's reading, to confirm: whether D-554 also confirms revision 2 as the design route is not stated, so the route as a whole is shown as open here. PQ-405 (b), if chosen, brings the count to 12.
- **The two open parts.** The card's options were "Confirm the combined route (about 242 ft)" and "Confirm 12 turnouts (amends D-396)"; D-531 (3) deferred both to this report. Applied to revision 2 they read:
  1. Confirm combined route revision 2 as the design route (yes, or choose another route from the table below).
  2. Confirm the turnout count at maximum build-out: 14 as drawn (D-554), or 12 if PQ-405 (b) is chosen.

The table gives the routes the layout study compared, as background to part 1.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| Combined route, revision 2 (layout study Figure 8) | North straight east to the east wall, east leg with the station sidings, south leg through W2, arrival leg, inner west leg, wellness route, south straight and U-turn; one direction of running. | Follows the owner's markup; about 255 ft; second train on the oval; hatches closed except on routed runs; stations outside the wellness room. | Over the south desk row (allowed, D-531); 14 turnouts; a W2 opening through the upper cabinets. | Six junctions and two passing sidings for the nodes and dispatcher; districts and boosters sized for about 255 ft. |
| S, the owner's sketch shifted off the desks (layout study Figure 7) | Phase I loop round lounge, wellness room, pool table and kitchen; Phase II through the open aisle. | About 237 ft; every lap shows the hatches. | Two W2 crossings; loading inside the wellness room; turnouts past 11. | Hatches cycle every lap (R-wall-hatch). |
| C1, east loop (layout study Figure 3) | One loop, both stations in the pool table room. | Shortest (about 100 ft); no wall openings beyond the hatches. | Hatches cycle every lap. | Smallest first build. |
| C2, inner loop with a wellness route (layout study Figure 4) | Inner loop; separate interlocked route through the wellness room when routed. | Hatches closed except on routed runs. | Two more junctions, about 14 ft more than C1. | Two more interlocked junctions. |
| C3, C1 plus an open-band oval (layout study Figure 5) | C1 plus a closed oval in the open aisle. | Second train independent of the beer train. | About 165 ft. | One more district. |

Source: study section 6.4a.

- **Ron's advice.** On the card (before revision 2): confirm the combined route and 12 turnouts, with the L22 catch over desks. Applied to revision 2 (Ron's reading, to confirm): confirm revision 2; turnout count 12 if PQ-405 (b) is chosen, otherwise 14.
- **Expansion (D-569).** Revision 2 is the maximum build-out drawn so far (14 turnouts); D-569 asks that growth beyond it stay possible. PQ-405 (b) removes one passing place; that trade-off is set out under PQ-405.
- **Already answered.** D-531 (04:45 UTC 2026-12-22, 21:45 Vancouver 2026-12-21, UTC-7): the oval may run over desks on its straight section (L1 amended), and the L22 derailment catch is required wherever track is over desks. The route as a whole and the turnout count were deferred to this report.
- **Blocks.** Route design; L1; turnout count; Q-190; PQ-401; PQ-405.
- **Explained in.** The full-size layout.

##### Q-169. L1 scope (chair zone, private offices) and the wellness room

- **Question.** Does "no trains over desks" (L1) cover the chair zone of the window desk row and the private offices, and do trains pass through the wellness room on every lap or on routed runs only?
- **Severity.** SAFETY.
- **Source.** Q-169 card; study sections 3, 6 and 9 (question 1 and 6).

| Part and option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| L1 (a): desks and their chairs both count | No track over the window-row chair zone. | Keeps track off seated people. | Narrows where track may run near the window desk row. | Study's rule check applies the wider zone. |
| L1 (b): desks only | Track allowed over the chair zone. | More route freedom. | Track over seated people. | L22 catch would apply there. |
| Wellness C1: every lap | Trains run through the room on every lap; both hatches cycle every lap. | Room always part of the show. | Hatches open with the room in use. | R-wall-hatch cycles. |
| Wellness C2: routed runs only | A separate, interlocked route used only when the room is free; both hatches closed otherwise. | Fits D-518's e-stop inside the room and the closed-room hazard of Q-152. | Two more junctions. | Revision 2 already draws the wellness route as a separate route. |

- **Private offices.** The card asks whether L1 covers them but gives no separate options; the answer is open.
- **Ron's advice.** The study advises desks and chairs both count. Ron's view on the wellness room: C2. The effect of the chair zone on revision 2's north straight is not checked in this draft (UNVERIFIED).
- **Already answered.** D-532 (04:46 UTC 2026-12-22, 21:46 Vancouver 2026-12-21, UTC-7): track is acceptable over the kitchen island, lounge seating and pool table with seismic restraint (N1) and the L22 catch. The chair zone, private offices and wellness room were deferred to this report (Ron's reading).
- **Blocks.** Choice of route; hatch use; L1 checks.
- **Explained in.** The full-size layout; Fail-safes and safety.

##### Q-190. Phase 1: lay 6 turnouts or 8 (held open)

- **Question.** In phase 1 (kitchen and wellness room, D-554), are T-W and T-S, where the later main joins the inner loop, laid now as turnouts held fixed, or added later?
- **Severity.** MAJOR.
- **Why it matters.** Phase 1 is about 121 ft of main (inner loop about 76 ft, wellness route about 46 ft), with the loading and unloading sidings, the stations, both hatches and e-stops ES1 to ES5, and no track over desks. Source: Q-190 card; study 6.3c.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) 6 turnouts now | T-L, T-E and the two station sidings; T-W and T-S added later. | Two fewer turnouts now. | Later main means cutting into soldered track; three phase 1 BD20s have no reading node and need a monitor node M-PD1 (system-review.md:3042). | One more monitor node. |
| (b) 8 turnouts, T-W and T-S fixed and dead until their nodes are fitted | Both laid now, each held in one position with its frog isolated and dead until its own node exists (D-387). | The loop is not lifted later; behaves as plain track until fitted. | Two turnouts bought now. | Nodes can wait. |

- **Physical status (D-527), added at assembly.** The phase 1 CAN chain is within its length limit for 8 to 11 nodes (about 28 m against 234 to 252 m, P5-410; Figure D2), so both 6 and 8 turnouts are possible on the bus.
- **Ron's advice.** (b).
- **Expansion (D-569).** (b) leaves the two junctions to later phases already in the track.
- **Partial answer, shown as open.** The owner's dashboard row at 20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7) chose (b) 8 turnouts. The owner then said to wait until the stakeholder report, confirmed at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568). The item is open, with a lean to (b). Phase 5 step 4 keeps both cases.
- **Blocks.** Phase 1 track order and node count.
- **Explained in.** The full-size layout.

##### Q-194 (PQ-405). The north passing siding's turnouts over the desks

- **Question.** May the north passing siding's two turnouts stay over the south desk row, or should the siding be dropped or moved with the U-turn? (L11; P5-408)
- **Severity.** SAFETY.
- **Why it matters.** L11 (D-522) needs every turnout and fixing reachable from a stepladder on open floor; D-531 allowed only track over desks. Source: system-review.md:3510.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Move both turnouts to open floor | East turnout between pods 3 and 4; the west turnout leaves no room for an SL-E88 clear of pod 2, so the U-turn moves west, over or against pod 1. | L11 met for turnouts; passing place kept. | Geometry does not fit as drawn (UNVERIFIED, U-425); east turnout close to T-A. | U-turn and PD-4 block plan redrawn. |
| (b) Delete the north passing siding | 12 turnouts at full build-out. | No turnout over desks; two fewer nodes. | One passing place on the oval. | D-554's 14 becomes 12. |
| (c) Keep them and amend L11 | Maintenance only with desks cleared and a platform ladder, logged. | As drawn. | Work at height over furniture; L22 catch and node access conflict. | L11 amended. |

- **Ron's advice.** (b), unless a scale drawing shows (a) fits.
- **Physical status (D-527).** (a) UNVERIFIED geometry (not a site measurement); (b) possible; (c) possible with an L11 amendment (system-review.md:3524).
- **Expansion (D-569).** (b) removes one passing place, which limits running more than one train. (a) and (c) both keep it: (a) only if a scale drawing shows it fits (UNVERIFIED, U-425), at the cost of a redrawn U-turn and PD-4 block plan; (c) as drawn, at the cost of an L11 amendment and maintenance over cleared desks. D-569 names this case. Ron's advice stays (b) unless a scale drawing shows (a) fits; the D-569 revision pass over every recommendation is not yet done (handoff/ron.md:107), and the final draft states whether it changes this advice.
- **Already answered.** None.
- **Explained in.** The full-size layout.

##### Q-170. KITT LINK screen and control enclosure positions

- **Question.** Where do the KITT LINK screen (a TV) and the control enclosure go on the full layout?
- **Severity.** MAJOR.
- **Why it matters.** The enclosure holds the Pi, the CSB1 command station and boosters, the USB isolators and hub H1, the CAN gateway, the supplies, the master e-stop relay and the layout GFCI bar. Its position sets the district runs, the CAN chain start and the station link method; the screen position sets only the video and input runs. D-542 keeps wall backing and receptacles out of the fit-out for now. Source: study section 6.7.

Screen candidates (T3 and T4 are the two added at the owner's request, D-543):

| Option | Where | Physically possible (D-527) | Pros | Cons and effects |
|---|---|---|---|---|
| T1 (studied) | W2 west face, arrival side | With a stated change: surface frame or floor stand (D-542); HDMI about 3 to 5 m from a print-area enclosure | Faces the arrival and the suite entry; next to E1 | Beside or in place of the client signage; a wall mount later means opening the boards |
| T2 (studied) | Wellness room W1 west face, lounge side | With a stated change: no backing; HDMI about 12 to 14 m, needs an active cable or extender | Seen from the lounge and north workstations | Long video run; powered extender boxes; not visible from the arrival |
| T3 (new) | Floor stand in the pool table room facing the pickup | With a stated change: restrained stand; HDMI about 9 to 12 m from E1 (active), about 2 m from E2; no floor receptacle shown | Beside the pickup and BOS-1 | A stand in a room with a pool table; mains extension until a receptacle is added |
| T4 (new) | Floor stand in the arrival lounge facing the suite entry | Possible: HDMI about 4 to 6 m from E1 (passive); a general receptacle shown nearby (circuit to confirm) | First thing a visitor sees; short run | Under the arrival loop (catch required, D-532); a stand in a seating area |

Enclosure candidates (E2 and E3 are the two added, D-543):

| Option | Where | Physically possible (D-527) | Pros | Cons and effects |
|---|---|---|---|---|
| E1 (studied) | Print area, clear of the route | With a stated change: stations 7.7 to 10.9 m, so a station hub through a repeater or a station bus (Q-184); district bus about 41 m to the far end passes with about 0.52 ohm left (L-119) | Near the electrical middle of the route; short track feeds both ways; near T1 and T4 | Station links need H2 or a bus; hatches not within 5 m of H2 |
| E2 (new) | Pool table room, corridor wall east of the lockers | With a stated change: stations and BOS-1 within about 2 to 6 m (one USB segment); hatch 1 about 12 m; district runs about 7 to 8 m longer, so the L-119 margin shrinks | Short machine links; operator at the stations also has the master e-stop | Long track feeds to the oval; screen and keyboard move with it (T3) |
| E3 (new) | Arrival area, against the boardroom's east face | With a stated change: stations about 13 to 16 m by route (station bus or H2 with repeaters) | Close to the oval and T4 | Longest machine links; under the arrival loop; seating area; suite entry corridor (L9) |

What to consider for any other location (study 6.7): USB segment and hub tier limits for machine links (L-20, PA-16); the CAN chain starts at the enclosure (the study's figure of about 60 to 65 m installed against about 180 m allowed, L-117, is for the earlier route; on revision 2 from E1 it is about 64 to 71 m installed against 168 to 198 m allowed, system-review.md:3206); district bus trip margin and RailSync kept under 0.5 m (L-119, L-25); HDMI length and the TV's earthed cord (P-9, L-18); network drop (PQ-113); GFCI and receptacles (D-451, D-542); e-stop reach (D-509, D-518, L5); visibility, front access, ventilation, no door swing or egress path (L9, L11); restraint of floor-standing boxes (S2); and the effect on district boundaries, CAN chain start and station link method.

- **Ron's advice.** On the card: the TV on the W2 west face (T1) and the enclosure in the print area (E1), subject to the physical audit. The study's additions (T3, T4, E2, E3) have no separate advice.
- **Expansion (D-569).** The enclosure needs spare space for added boosters, supplies and isolators; E1's central position keeps track feeds short both ways. Space allowances are not yet sized (UNVERIFIED).
- **Already answered.** Deferred at 06:49 UTC 2026-12-22 (23:49 Vancouver 2026-12-21, UTC-7) (D-543), with the request for two more locations each and the considerations above.
- **Blocks.** Detailed design of the route and stations; Q-184; PQ-306; PQ-406; PQ-502.
- **Explained in.** The full-size layout; KITT LINK as the tool.

##### Q-173 question 10. Hazardous materials survey of the coffer finish

- **Question.** Is there a hazardous materials survey for the suite covering the coffer ceiling finish?
- **Severity.** SAFETY.
- **Why it matters.** Spray texture was seen on other floors; no survey was found in the folders read. A survey is needed before any anchor into the coffer slab. The site sheet says photograph only, do not touch the sprayed finish.
- **Options (card).** (a) A survey exists: say where. (b) No survey: arrange one before any anchor.
- **Ron's advice.** No anchor of any kind until the building questions are answered, and the survey before any drilling.
- **Already answered (D-546, 07:16 UTC 2026-12-22, 00:16 Vancouver, UTC-7).** Question 11: no structural engineer for this scope (against Ron's advice); the study's section 4.6 sets out how hangers, bracing and station frame anchors are sized and checked without one (rules L14, L16, L20). Question 12: ask for the base-building sprinkler layout; joe-braun-FLOW marks the existing heads on the plan and photographs them. Question 13: disregarded. Question 15: the wellness wall W1 is not rated.
- **Blocks.** Any anchor into the ceiling or walls; the hanger design.
- **Explained in.** The full-size layout; Fail-safes and safety.

#### E.1.6 KITT LINK, the Pi and operation

Figures: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` and `review/phase5-steps-3-5/step5-operator-day.svg`.

##### Q-162 (PQ-118). Wired keyboard, Bluetooth off

- **Question.** Are the lap's ON and GO answers typed only on a wired keyboard, with the Pi's Bluetooth off? (P5-111, P5-131)
- **Severity.** SAFETY.
- **Why it matters.** The keyboard gives the lap's ON and GO. A wireless one works out of sight of the track, can be paired by mistake or receive injected keystrokes (CVE-2023-45866, patched in current BlueZ), and can drop or repeat keys. Likelihood low; the consequence is a train moving. The lost Pi used a wireless keyboard and mouse. Source: D-544 (4); system-review.md:1007.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Wired keyboard and mouse, Bluetooth off | A wired set on the Pi's hub; Bluetooth disabled and checked at commissioning. | No radio path to the motion prompts; about $20 to $30 CAD. | A cable to the screen position. | Keyboard sits within cable reach of the Pi (Q-170). |
| (b) Wireless keyboard allowed | As used on the lost Pi. | No cable. | A radio path to the prompts. | The Pi's Bluetooth stays on (D-553 covers the layout boards, not the Pi). |

- **Physical status (D-527), added at assembly.** (a) adds a wired keyboard and mouse to the Pi's USB hub, whose port and supply budget is an audit finding (PA-15, D.3). Not checked for the keyboard and mouse: UNVERIFIED.
- **Ron's advice.** (a).
- **Already answered.** The rest of Q-162: PQ-105 (a) radios off on every layout board, PQ-106 (b) flash the CSB1 KITT configuration later, PQ-107 (a) no screen-sharing server, and "don't let the Pi become a server" (D-553); PQ-113: the Pi joins the office network by Wi-Fi as a client only, no SSH, all incoming blocked (D-544). PQ-118 deferred at 07:13 UTC 2026-12-22 (00:13 Vancouver, UTC-7) (D-544 (4)).
- **Explained in.** KITT LINK as the tool; Communications.

##### Q-196 (PQ-502). Who watches the train on the full layout

- **Question.** On the full layout, who watches the train during a supervised delivery run, and where do they stand relative to KITT LINK's keyboard? (P5-501)
- **Severity.** SAFETY.
- **Why it matters.** Every run is a supervised live test (D-518). The route passes through several rooms, so the person typing ON and GO is not expected to see the train. The repository's CLAUDE.md requires two people and e-stop access on the full layout but names no roles. Source: system-review.md:3979.
- **Options.** Set out in full in B.9, with how each works, its pros and cons and its effect on the rest of the design: (a) operator and escort; (b) one person who walks with the train; (c) operator with wired route cameras, plus the second person.
- **Ron's advice.** (a).
- **Already answered.** None.
- **Blocks.** Full-layout run procedure; D-534 commissioning report.
- **Explained in.** KITT LINK as the tool; Fail-safes and safety.

##### Q-197 (PQ-501, PQ-503, PQ-504). E-stop indication, work before the first live run, Cirkitt tab gate

- **Question.** Should KITT LINK show e-stop states (indication only); which KITT LINK work must be on main before the test oval's first live run; and may the Cirkitt tab's developer-mode gate be built ahead of PR #127?
- **Severity.** MAJOR.
- **Source.** system-review.md:3951, :4002, :4025.
- **Options.** PQ-501 (e-stop indication): set out in full in D.2.10: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none. PQ-503 (KITT LINK work before the first live run) and PQ-504 (Cirkitt tab gate, C49, against PR #127): set out in full in B.9: PQ-503 (a) the nine safety fixes plus the views the first run depends on, (b) as (a) plus snapshot and commissioning register, (c) only the nine fixes; PQ-504 (a) amend D-560, C49 now and #127 later, (b) keep D-560, (c) amend D-560, close #127 and build C49 now.
- **Ron's advice.** PQ-501 (a), PQ-503 (a), PQ-504 (a). (PQ-306 on the same card is in E.1.4.)
- **Already answered.** None.
- **Blocks.** KITT LINK work order; station link specs; C49.
- **Explained in.** KITT LINK as the tool; System overview and software.

#### E.1.7 Cirkitt checks

##### Q-192. Loose-side hard limits for the Cirkitt check settings (#250, S61)

- **Question.** Should a check setting looser than its recommended range be refused, or accepted and flagged?
- **Severity.** SAFETY.
- **Why it matters.** D-334 made the check thresholds settings with recommended ranges and hard limits. On the loose side several hard limits sit far past the range: short_margin can go to 1.0 (range 2.0 to 4.0), which removes the WARN band so a 5.6 A predicted short against a 5 A trip reads OK; led_vf_min_v can go to 5.0 V (range 1.5 to 2.0), and 3.2 V hides a 32 mA pin current against a 20 mA limit. Source: Q-192 card; `review/pr244-250-review-2026-12-22.md`.
- **Options.** Set out in full in B.5.5 (with the table of settings and their ranges), with how each works, its pros and cons and its effect on the rest of the design: (a) loose-side hard limits at the range ends; (b) a bounded loose band; (c) as the PR is; (d) change the ranges themselves.
- **Ron's advice.** (a).
- **Status.** #250 was found ready at 0425bd6 in round 4 (20:39 UTC 2026-12-22, 13:39 Vancouver, UTC-7); it needs the owner's approval at that head, which also approves the recommended ranges (D-557), together with this answer. It merges after #244. The Q-192 card's note that #250 is not ready predates round 4 (card updated 19:33 UTC, 12:33 Vancouver; round 4 verdict 20:39 UTC, 13:39 Vancouver, UTC-7). #250 is stacked on #244 (ready at 08a9ec9), which is stacked on #242 (review/pr244-250-review-2026-12-22.md:9, :37, :117, :138).
- **Already answered.** None.
- **Explained in.** System overview and software (Cirkitt).

### E.2 Decision summary

One line per open item. "Blocks" is the card's own blocks field where the line covers a whole card; for a card part it is what that part holds up (Ron's reading). Severity: S = SAFETY, M = MAJOR, m = MINOR.

| Id | Topic | Sev. | Ron's advice | Blocks |
|---|---|---|---|---|
| Q-181 PAQ-1 | Track power stop latch | S | (a) latching relay, VBUS-open lead, no-retry firmware | Track power stop, master e-stop, booster script, first power-on |
| Q-164 PQ-104 | Booster restore after a trip | S | (b) at the booster, after a bench check; else (a) | Booster script; every turnout block on a booster district |
| Q-164 PQ-111 = Q-183 PAQ-2 | RailSync source, CSB1 pins | M | PAQ-2 (b) for the test oval; revisit at full size | Command station hardware; route c; detectors; PQ-305 |
| Q-164 PQ-116 | Meaning of "district live" | S | (a) valid decoded packets | Node and detector firmware |
| Q-164 PQ-117 | Action on a dead district | S | (b) e-stop all, that output off | Interlock handler |
| Q-164 PQ-123 | District names | m | (a); settled in substance by D-567, to confirm | None |
| Q-194 PQ-401 | Wellness reversing section | S | (a) CS output B in MAIN_AUTO, bench-gated; (c) fallback | Full-layout district plan; reversing section |
| Q-194 PQ-403 | Proof PD-2 is live | S | (a) monitor node M-PD2 | Full-layout district plan |
| Q-194 PQ-404 | Master e-stop and node 12 V | S | (a) nodes stay powered, with JQ-2 (a) | E-stop design |
| Q-195 PQ-402 | Full-size boosters | M | (a) CSB1 boosters, P5-110 fix first | Full-layout boosters |
| Q-195 PQ-406 | 12 V node supply position | M | (a) central at the enclosure for phase 1 | Node supplies; receptacles |
| Q-195 PQ-407 | Test oval boards at phase 1 | m | (a) keep the oval as the bench | Test oval hardware |
| Q-129 (not yet) | GFCI grouping; fridge relay box | S | (b), with (c) if the leakage register calls for it | GFCI bar layout and leakage register; the outlet statement in #172 |
| Q-131 (not yet) | Pi supply: replace or reuse | S | Replace | Pi supply line of the D-401 order |
| Q-163 PQ-103 | How "lined" reaches the CSB1 | S | (A) no route c now; study (B) later | Automated runs through turnouts |
| Q-163 PQ-115 | Occupancy to EX-RAIL | S | (a) BD20s on turnout Megas, expiring latch | Test oval BD20 wiring |
| Q-178 part 6 | Which board reads each BD20 | M | Nearest turnout controller | Track features; BD20 wiring |
| Q-166 PQ-120 | Signal heads at district edges | M | (b) gaps placed; else (a) | Signal head placement |
| Q-195 PQ-408 | Block lights 2 to 4 at full size | M | (a) DCC accessory commands | Block lights |
| Q-187 JQ-1 to JQ-3 | Node supply, servo, brown-out | S | JQ-1 (b) (or (a) under 48 W), JQ-2 (a), JQ-3 (a) | Node supply order; node drawing |
| Q-165 PQ-108, PQ-121, KQ-1 | IR drive, lamp rail, lamp driver | S | (a), (a), (a) | Node design and firmware; order list |
| Q-165 PQ-110 = Q-183 PAQ-3 = JQ-9 | Where oval readers connect | M | HSU on Serial1 to Serial3 | Node firmware; RFID order |
| Q-183 PAQ-4 = JQ-17; JQ-18 | Controller board; per turnout or pair | M, S | Mega per turnout (JQ-17 (a), JQ-18 (a)) | D-408 final; node count |
| Q-178 part 7 = JQ-6 | Frog relay rating | m | (a) G2R-1-E with switching rule (the card advised a heavier relay before J-38) | BOM line 8; frog wiring |
| Q-167 PQ-112 = JQ-10 (= Q-183 PAQ-3 (a), full-size part) | Full-size readers | M | (a) reader nodes on CAN | Full-layout reader placement |
| Q-189 JQ-11 to JQ-16 | Bench lot, reader fields, CAN link | M | (a) on all six | Node drawing; RFID order; CAN cable |
| Q-180 PAQ-7 | Rev H J5 and J3 same part | S | (a) if the order can change; else (c) | Rev H order; J5 leads |
| Q-193 PQ-301 | Unloading siding cut-out | S | (a) three contacts in series | Station designs #172, #173 |
| Q-193 PQ-303 | Can-fall protection | S | (a) catch and hardwired check | Station designs; L22 at stations |
| Q-193 PQ-304 | Wall lift pinch | S | (a) detect and release, no-trap hold | #173 lift design |
| Q-193 PQ-305 | Station holds to the CSB1 | S | (b) cut-outs plus (a) for beams | CSB1 input plan; first full-size runs |
| Q-197 PQ-306 | Unloading confirm at full size | M | (c) wired CONFIRM button if an input is free | Station link specs |
| Q-184 PAQ-6, PAQ-8 | Machine links; wellness cables | M | Enclosure first; links (a) then (c); wellness (a) | Machine links; enclosure; wellness cabling |
| Q-175 | Combined route and turnout count | S | Confirm revision 2; 12 turnouts if PQ-405 (b), otherwise 14 (Ron's reading of the card advice) | Route design; L1; turnout count |
| Q-169 | L1 chair zone and offices; wellness lap | S | Chairs count (study); C2 routed runs | Route; hatch use; L1 checks |
| Q-190 | Phase 1: 6 or 8 turnouts (held open, lean (b)) | M | (b) 8, two fixed and dead | Phase 1 track order and node count |
| Q-194 PQ-405 | Siding turnouts over desks | S | (b) delete the siding, unless (a) fits | Full-layout plan; L11 |
| Q-170 | Screen and enclosure positions | M | T1 and E1, subject to D-527 | Route and station design; Q-184; PQ-406 |
| Q-173 q10 | Hazardous materials survey | S | Survey before any drilling | Any anchor; hanger design |
| Q-162 PQ-118 | Wired keyboard, Bluetooth off | S | (a) | Pi setup; lap prompts |
| Q-196 PQ-502 | Operator and train escort | S | (a) | Run procedure; D-534 report |
| Q-197 PQ-501, PQ-503, PQ-504 | E-stop display; work before first run; C49 order | M | (a), (a), (a) | KITT LINK work order; C49 |
| Q-192 | Cirkitt loose-side hard limits | S | (a) | #250 merge |

Counts: 43 lines covering 26 cards (including Q-129 and Q-131, answered "not yet"); 26 lines include a SAFETY part.

### E.3 Items deferred to after Phase 5 or to other tasks

These are recorded and not forgotten. They are not asked in this report because the owner placed them later, or because they wait on another task.

1. **Huts and the shopping list (D-246).** The huts are acquired only after all of Ron's phases are complete; Ron then produces an updated shopping list with a confidence level for each item.
2. **Hut, machine and station links (Q-044, PQ-114; D-547).** CAN or RS-485 for the huts, and the links for machines and BOS stations. Deferred to after Phase 5; Ron re-asks with the node power and communication proposal. Q-184 option (c) and PQ-112 in this report feed it.
3. **Node supply rule (Q-132).** Whether D-403 and D-408 (one shared 12 V accessory supply for the turnout nodes) amend D-242 (every Arduino on its own supply), and whether hut 0 has its own supply. Deferred by the owner to after Phase 5, with a review of the track layout wiring diagrams; JQ-1 and PQ-406 in this report feed it.
4. **Certified plug-in products only (Q-130).** Deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7); it waits for Ron after Phase 5 with the supply register. GFCI is required for the full layout (D-451). Q-129 (GFCI grouping) and Q-131 (Pi supply), answered "not yet", are shown as open in E.1.1.
5. **Wall hatches (D-502, R-wall-hatch; Q-155, Q-156).** How the wellness room hatches are commanded, how they act on an obstruction and on power loss, proof of open and closed, and a test oval stand-in. A Claude research task; Q-155 and Q-156 are re-asked with its result. PAQ-8 (cables through the hatch frames) depends on it.
6. **Commissioning report for the full layout (D-534).** Installation and testing of everything on the full layout; written later, full layout only. PQ-301's key procedure and PQ-502's roles go into it.
7. **O&M manual (D-564).** Parts of Section B are written to be lifted into the train's O&M manual. Ron's reading, to confirm: one manual covering the test layout and the full-size layout.
8. **Glacier Station release links (D-535).** The unloader may run without its magnetic release links for testing; the design documents include them and they are installed before full-layout commissioning.
9. **Wall backing and receptacles (D-542).** Not in the fit-out for now; if the walls close first, hatches and any wall-mounted screen need surface frames or opened boards, and receptacles need surface conduit.
10. **Thermal expansion of soldered track (D-541 (5)).** The owner asked for an evaluation of whether the block gaps take the movement (about 1.5 mm across a 6 m block at 15 degrees C, handbook value). Not done in item J; handed to the Cirkitt track work (gap G14).
11. **KITT LINK Wiring tab (Q-058, PR #127).** D-516 (02:57 UTC 2026-12-22, 19:57 Vancouver 2026-12-21, UTC-7) ended core-user votes; #127 is authorised by the owner's yes (V-001) and waits on Ron's review and the owner's approval at its head (D-516). The dashboard card still shows "needs-vote" and the vote issue #151 is still open; both are out of date. The order of #127 and C49 is PQ-504 (E.1.6).
12. **Power ban (Q-010, D-215, D-451).** Power returns only when the USB isolators are bought and fitted in line, each supply's 0 V is confirmed floating and the H6 checks are recorded (D-451, Ron's reading to confirm). Every option above that needs power waits for this.
13. **PR #97.** Kept open until after Phase 5 (D-537 (5)).
14. **Cirkitt track and wiring features.** Planned in Phases 3 and 4 and built after Phase 5 (D-341); the Q-178 parts 1 to 5 answers (D-541) feed them.
15. **Whether a GFCI has been fitted since the fault.** Hands-on task H-GFCI-check (Q-046 (b), D-319 (b)).
16. **JQ-7 meter checks and the Electrofrog modification on the laid turnouts.** Decided by D-567 (JQ-7 (a)); the hands-on work needs its own task and stays under the power ban (D-567, D-215).

## Glossary

Each term is defined once, here. The sections define a term in passing only where the text needs it. "First used" names the section where the term matters first. Identifier prefixes (D-, Q-, PA- and the others) and the status words are listed under "How to read this report".

| Term | Meaning in this report | First used |
|---|---|---|
| 0 V, earth, floating | 0 V is the negative side of a low-voltage supply. Earth is the building's protective earth (the round pin of a plug). A floating supply has its 0 V not connected to earth (D-327) | C.1 |
| 8874 shield (EX-MotorShield8874) | An add-on board for a CSB1 that gives two more track outputs, C and D. It uses every free header pin of the CSB1 and needs its own supply (PA-25). It is not a booster | C.3, D.2 |
| Advisory lock | A lock that only programs which check for it respect; `flock` is one. A program that does not check can still open the file or port | B.3 |
| Allowlist | The fixed list of commands a program may send; anything else is refused | B.4 |
| AUTOSTART, POWEROFF | AUTOSTART is the EX-RAIL block that runs at every CSB1 start; KITT's contains only POWEROFF, which keeps track power off (main kitt/ex-csb1/myAutomation.ino:199-208) | C.3 |
| BD20 | NCE BD20 current-sensing block detector. A coil around a feeder senses the current drawn by a locomotive, a lit car or a resistor wheelset in the block, and the BD20 gives an open-collector output: block occupied (D-213: one per block, on the red feeder). That it adds no electrical connection to the rail is still to confirm, and its insulation rating is not published (P5-24) | A.2 |
| Block | A length of track with its own occupancy detector. "Unknown" counts as occupied (D-001) | A.1 |
| BOM (bill of materials) | The list of parts to buy, with quantities; Cirkitt's build lists include one | B.5 |
| BOS-1 | The beer order station: an ESP32-S3 board with a 13.56 MHz card reader (PN532) and an LED ring, where a person requests a delivery (PR #189) | A.2 |
| Branch | A named line of commits in the repository. `main` is the version to be installed on the Pi; `coordination` has Ron's records and is never merged into `main` | B.2 |
| CAN | Controller Area Network, a two-wire differential data bus with error checking built into the hardware, made for electrically noisy places. KITT's turnout nodes report to the Pi on one CAN chain over Cat5e cable (D-207, D-228, D-397) | A.4 |
| CI (continuous integration) | GitHub running the tests automatically on every push, PR and merge queue group | B.6 |
| Cirkitt | The wiring and track design and check tool, part of the KITT code; it runs inside KITT LINK and on the command line. Its results are advice only (D-229) | A.4, B.5 |
| Command line (CLI) | Running a program by typing its name and options in a terminal, for example `python3 -m services.pi_services.cirkitt_checks` | B.5 |
| Commit | One recorded change to the repository, with an id such as `01e24ed` | B.2 |
| CSB1 (EX-CSB1), command station, booster | The DCC-EX command station board: an ESP32 processor, two track outputs on DRV8874 driver chips and a USB-C link to the Pi. The command station CSB1 makes the DCC signal, runs EX-RAIL and is the only authority for track power and train motion (D-001, D-228). A booster is a second CSB1 that copies the command station's signal, received on its RailSync input through an optocoupler, onto its own two outputs (D-440). Track voltage equals the CSB1 supply voltage; 14 to 16 V is advised (P5-19) | A.1 |
| Cut-out | A relay in a track feed that makes a section of track dead unless a stated condition holds, for example the elevator cart at the bottom (D-506) | A.2 |
| Datagram | One self-contained message sent over a socket, with no reply expected | B.3 |
| DCC | Digital Command Control. The rails supply a square-wave voltage that powers the locomotives and also encodes the commands; each locomotive's decoder, and each accessory decoder, obeys only commands addressed to it. DCC is one-way: nothing on the rails answers, so a command sent is not a command confirmed | A.1 |
| District | A length of track fed by one CSB1 output, gapped in both rails at its ends, with its own current trip. On the test oval: B2 (command station), A1 and A2 (booster) and a separate programming track, PROG (D-440). D-567 (JQ-8 (a)) renames the command station districts (for example CS-MAIN, CS-PROG) and puts the turnout blocks on the main district; the sections keep the D-440 names until the new names are fixed. Where two districts share one booster supply, whether the other stays up after a short is UNVERIFIED (U-420) | A.1 |
| Dry run | A mode in which a program works out what it would send and sends nothing | B.1 |
| E-stop | Emergency stop: a hardwired push button that opens a power circuit directly, with no software in the path. No KITT e-stop runs through the Pi (D-509). The master e-stop drops track and station power; a station e-stop drops that station's motor power (D-509, D-518) | A.1 |
| E1, E2, E3 (enclosure positions) | Candidate positions of the full layout's control enclosure (Pi, CSB1 boards, isolators, CAN gateway); E1 is in the print area (layout study FS:640; D-543). Not to be confused with Figure E1 | A.5, C.3 |
| EPICAC | KITT's lamp display panel, driven by the hut 0 Mega (for example its blue "beer being ordered" row, D-254) | D.1 |
| ERC (electrical rules check) | Cirkitt's check of the wiring's connections: one name per net, no two outputs driving one net, no floating inputs, and similar rules | B.5 |
| ES1 to ES7 | The e-stop buttons named in the beer chain design: ES1 at the loading station, ES3 and ES4 at the hatches, ES5 inside the wellness room, ES6 and ES7 reach e-stops (A.2.2, A.2.6) | A.2 |
| EX-RAIL | The automation language built into the DCC-EX firmware, running on the CSB1. KITT's train moves are short EX-RAIL routines (legs), and the safety scripts that must work without the Pi (stop on overload, latch expiry) are written in it. KITT's sketch is `kitt/ex-csb1/myAutomation.ino` | A.1 |
| `flock` | A Linux advisory file lock; KITT's port owners take an exclusive one on their serial port | B.3 |
| Frog | The crossing piece of a turnout where two rails meet. On Peco Electrofrog turnouts it is metal and must be switched to the correct polarity | A.1 |
| Full layout (full-size layout) | The layout planned for the new office suite, around the kitchen, lounge, pool table room and wellness room, with the rail at about 2.30 m (D-522, D-523). Paper only | A.1 |
| Full-layout turnout names | T-W, T-S, T-L, T-E, T-A and similar are turnouts of the full layout (layout study section 6; SR:3088-3096). They are not the test oval's T1 to T4 | A.5 |
| Gateway | The DSD TECH SH-C30G USB-to-CAN adapter that lets the Pi hear the CAN bus, listen-only (D-400). On the Pi it appears as a network interface named can0 | D.1 |
| GFCI | Ground fault circuit interrupter. It opens a 120 V circuit when the current out and back differ, that is, when current leaks to earth. A Class A device trips at about 4 to 6 mA (SR:33; the standard was not read, UNVERIFIED, P5-415). Required for the full layout (D-451) | A.1, C.1 |
| Glacier Station | The unloading station and its unloader, which lifts the can off the car and rolls it into the wall lift's gondola (issue #173) | A.2 |
| GTK | The window toolkit KITT LINK and the Throttle window are drawn with | B.4 |
| H6 | The checks of the equipment connected during the 2026-12-15 fault, required before that equipment is powered again (D-215, D-451) | A.1 |
| Head | The newest commit on a PR's branch; an approval applies to that commit only | B.6 |
| Hiccup, OVP | A 12 V supply's overload and over-voltage behaviour: between 105 and 150 % of rated power it switches off and retries repeatedly (hiccup); its over-voltage protection (OVP) shuts it down until it is re-powered (J-10) | C.3 |
| HSU | The PN532 reader's serial (UART) mode | D.2 |
| Hut 0 | The Arduino Mega 2560 on USB to the Pi, through its own isolator, that reports test oval sensors (BD20 lines) and RFID tags to the Pi program `mega_feed` and drives EPICAC. It is not one of the turnout nodes (D-408; main CLAUDE.md:82) | A.4 |
| JSON | A plain-text format for structured data (names and values in braces); used for the tap datagrams and the shared files in `services/data` | B.3 |
| K receptacles, N17 | The four office receptacles marked K at 2400 mm above the floor, on the electrical drawings' circuit N17 "KITT train rec." (layout study FS:23, :145) | C.3 |
| Keep-alive | A hardware timer on each turnout node that needs a regular pulse from the node firmware. When the pulses stop, it switches off the servo, the lamps and the frog feed, so a hung node goes passive (D-397, J-1) | C.4 |
| KITT LINK | The program on the Pi that the operator looks at: it shows the layout's state, places orders, keeps users and totals, and starts and stops supervised tests. It never opens a serial port itself and is labelled "NOT A SAFETY DEVICE" (main CLAUDE.md:22-26, :75) | A.1, B.4 |
| L1 to L22 (layout rules) | The full-size layout rules of D-522: L1 to L12 confirmed, L13 to L22 proposals. For example L1 no trains over desks (as amended by D-531), L11 every turnout, station, hatch and fixing reachable from a stepladder on open floor, L22 a continuous catch wherever track is over occupied floor. A.3.3 lists all of them. Written without a hyphen; L-1 to L-123 with a hyphen are audit link rows | A.3 |
| Latch | A state that stays set until a person, or a stated condition, resets it. A district latch keeps a tripped district off until a person restores it (D-441) | C.2 |
| Latch, "lined" | A flag on the CSB1 that EX-RAIL reads before moving a train through a turnout. Under D-249 the Pi sets it from the node's sensed point position; no latch means the train waits. A DCC-EX latch never expires on its own, so KITT adds an expiry (D-400) | D.1 |
| Leg | One short move of the train from one stopping place to the next, run as an EX-RAIL routine on the command station | A.2 |
| Listen-only | A CAN mode in which a device receives every frame but never transmits anything, not even an acknowledgement | D.1 |
| MAIN_AUTO, BOOST_AUTO | DCC-EX output modes that invert an output's polarity by themselves on a short, for reversing sections | C.3 |
| MAX_CURRENT | The CSB1 firmware's software trip setting per output (default about 5 A; PA-2) | C.2 |
| Mega 2560 | Arduino Mega 2560 microcontroller board. The hut 0 Mega reads the BD20s and drives EPICAC; each test oval turnout has its own Mega turnout node (D-408, the working assumption until the evaluation this report presents on Q-183 PAQ-4) | A.1 |
| Merge commit | The commit that joins a PR's branch into `main`; `01e24ed` is the merge commit of #92 | B.6 |
| Merge queue | GitHub's queue that tests each approved PR against the newest `main` and merges it in order | B.6 |
| Module | One Python file, for example `occupancy.py` | B.2 |
| MQTT | A network message bus described in older documents (`docs/ARCHITECTURE.md`); not used on `main` | B.2 |
| Net and netlist | A net is a set of pins joined by wires, which are at one voltage; a netlist is the list of every net | B.5 |
| O&M manual | The operation and maintenance manual for the train. Ron's reading of D-564, to confirm: one manual for the test oval and the full layout, with layout-specific sections | B |
| Open collector | An output that can only pull its line to 0 V; a pull-up resistor at the reading board gives the high level, so a broken lead reads high | D.1 |
| PAM | The Pi's login check; admin and developer modes use it through `sudo`, so KITT stores no password | B.4 |
| Passive safe state | The position a machine reaches, and stays in, with all power removed, proven under rated load before any motor run (D-540) | A.2, C.4 |
| PD-1 to PD-5 | The five power districts of the full layout's first-pass plan (names proposed in system-review.md step 4, not in any decision): PD-1 inner loop, PD-2 wellness reversing section, PD-3 station district, PD-4 north straight and U-turn, PD-5 arrival leg and south straight. PD-2 is on the command station, PD-1 and PD-3 on booster 1, PD-4 and PD-5 on booster 2 (SR:3086-3098) | A.5 |
| Phase 1 | The first full-layout build: kitchen and wellness room (D-554) | A.5 |
| Physical possibility | The owner's test (D-527): a link or power path counts only if the hardware as designed can make it, with both ends mating, levels matching, pins free, port counts and current budgets holding and cable lengths suiting the bus, across the whole system at once | A.1, D.3 |
| Pi (Raspberry Pi 5) | The Linux computer that runs KITT's software: KITT LINK, the order queue, the dispatcher and the run service. It decides when the next delivery step may start. It has no authority to move trains and is not a safety device (D-001; main CLAUDE.md:75) | A.1 |
| PN532 | The 13.56 MHz RFID reader board that reads locomotive tags at block ends (D-409) and the cards at BOS-1 | A.2 |
| Port owner | The one Pi program allowed to have a given board's serial port open (D-002) | B.3 |
| Process | One running program | B.3 |
| PROG, MAIN, BOOST | CSB1 output modes: PROG is the programming track output, where decoders are read and written; MAIN is a normal track output; BOOST is a booster output | C.3 |
| Pull request (PR) | A request to merge a branch into `main`, with its review and checks | B.6 |
| RailSync | The wire pair that takes the command station's DCC signal to a booster's input, so the booster's districts get the same commands | A.1 |
| Repository | The version-controlled folder tree that contains all of KITT's code, data and documents: `Kokanee-Integrated-Transport-Team/KITT` | B.2 |
| Rev H, J5 | riley316's station machine control board, revision H (PR #160), one per machine: elevator, fridge, Glacier Station unloader (at least two boards, PA-28, L-68) and wall lift; possibly the hatches (PA-34; Q-155). It has a 24 V input, a J2 motor power switch input, the J6 STOP input, and J5, its serial link to the Pi behind an on-board ISO7742DWR digital isolator (D-333), reached through a USB-to-serial adapter | A.1 |
| Route c | A Pi-independent path that would let EX-RAIL hear "lined" from the CAN bus directly (D-249). The desk check found it is not a product; it would be a KITT-built listener board (D.2.2) | D.2 |
| Service | A process started and restarted by the Pi's service manager (systemd) | B.3 |
| Severity: SAFETY, MAJOR, MINOR | SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence | E |
| Siding | A side track off the main line, for example the loading and unloading sidings | A.2 |
| Signal (operating system) | An operating-system message to a process. SIGINT is what Ctrl-C sends; SIGHUP is sent when a terminal closes. Both run the supervised lap's stop sequence | B.4 |
| Signal head | A model signal beside the track, driven by the turnout node. Trains do not obey it; people do (Q-166 card) | A.4 |
| Sketch | A program for a microcontroller board (Arduino or CSB1) | B.1 |
| Socket | An operating-system channel between programs on the Pi; KITT uses local Unix sockets, never network ones (D-553 (4)) | B.3 |
| SPI, I2C, UART | Short-distance serial links between chips or boards on the same table. SPI and I2C are shared buses with one controller; a UART is a two-wire serial port between two devices | D.1 |
| SSH, mosh, tmux, screen | Tools for working on a computer from another computer (SSH, mosh) or for keeping a terminal session open (tmux, screen). KITT LINK treats any of them as remote and view only (D-497); the Pi runs no SSH server (D-544 (2)); a screen-sharing server also counts as remote (D-496) and is not installed (D-553 (3)) | B.4 |
| Stacked PR | A PR built on another open PR; it merges after it (D-560) | B.5 |
| Station bus | A proposed cable bus (RS-485 or a second CAN segment) for the machines and order stations at full size, on which the Pi transmits (D-501 (3), D-503, PQ-114). Not designed | D.1 |
| Stub module | A stand-in for a module that is not available on the computer running a test (here GTK on Windows), so the rest of the code can run | B.5 |
| systemd | The Pi's service manager: it starts services at boot and restarts them | B.2 |
| Tap | KITT's one-way copy of every serial line, sent by the port owner to KITT LINK | B.3 |
| Test oval | The 4 ft by 8 ft table layout that exists now, with four turnouts T1 to T4; not run since 2026-12-15 (D-215). Older records and documents call it the test track | A.1 |
| `TIOCEXCL` | A Linux setting that makes any further open of a serial port fail while it is set; on `main` only the supervised drive and `prog_reader` set it | B.3 |
| TOML | The plain-text settings format used for KITT's data files | B.2 |
| Track power stop | A latching switch that cuts the CSB1 power and stays off until a person resets it; release cannot restore stored speeds (D-441) | C.2 |
| Trip | The CSB1 switching an output off when its current passes a limit: a software limit (MAX_CURRENT, default about 5 A) and a hardware limit in the DRV8874 (6 A minimum, 10 A typical) (SR:154; PA-1) | C.2 |
| Turnout | A track switch | A.1 |
| Turnout node | The controller beside each turnout: on the test oval one Arduino Mega 2560 per turnout (D-387, D-408 working assumption) with an MCP2515 CAN controller and an ISO1042 isolated CAN transceiver. It throws its turnout on DCC commands, reads its position contacts and foul sensors, switches its frog and lamps, and reports on CAN | A.1 |
| udev | The Linux part that names devices under `/dev` when they are plugged in; D-545's fixed names under `/dev/kitt` need udev rules | B.3 |
| Unit test | A small program that runs one piece of code with known inputs and checks the result | B.6 |
| usbmon | The Linux kernel's passive copy of USB traffic, read by KITT LINK | B.4 |
| USB isolator | Adafruit 2107 board between a Pi USB port and a device. It passes full-speed USB data across an insulation barrier, so a fault on the layout side cannot reach the Pi (D-327). It protects equipment, not people (SR:41; PA-14) | A.1 |
| VBUS | The 5 V supply wire in a USB cable. A lead with VBUS open passes data but not this supply | C.3, D.2 |
| "Wait for stakeholder report" | The card answer defined by D-526: the item needs discussion first, it is not a decision, and Ron's work continues without it. Every such item is in this report as an open question (D-533) | A.1 |
| Worktree | An extra checkout of the repository in its own folder; the KITT LINK icon runs the `run-main` worktree | B.2 |

## List of figures

Figures drawn for this report (folder `fig/` beside this report). Each parses as XML; each has a title, labelled parts and a legend or key; the spatial ones include a "schematic, not to scale" note.

| Figure | File | Shown in |
|---|---|---|
| Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22) | fig/A1-system-overview.svg | A.1.1 |
| Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22) | fig/A2-beer-chain.svg | A.2.1 |
| Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22) | fig/A3-status-map.svg | A.4.2 |
| Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs | fig/B1-repository-map.svg | B.2 |
| Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi | fig/B2-runtime.svg | B.3 |
| Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue | fig/B3-change-process.svg | B.6 |
| Figure C1. The 2026-12-15 fault path as recorded, and where mitigations M1 to M7 break it (M8 to M14 in C.1.5) | fig/C1-incident-path.svg | C.1.3 |
| Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop | fig/C2-power-domains.svg | C.2 |
| Figure C3. KITT fail-safe layers: what acts, whether it works with the Pi offline, and its status | fig/C3-failsafe-layers.svg | C.4.2 |
| Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation | fig/D1-links-test-oval.svg | D.1.2 |
| Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554) | fig/D2-links-full-size.svg | D.3.3 |
| Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group | fig/D3-d527-verdicts.svg | D.3.3 |
| Figure E1. Open decisions for the stakeholders, grouped by subsystem (D-525, D-533) | fig/E1-decisions-map.svg | Section E, opening |

Existing figures cited and not redrawn (on the repository's `coordination` branch unless marked main):

| File | Cited in |
|---|---|
| main kitt/layouts/oval-4x8/track-plan.svg | A.1.2 |
| review/full-size-layout-study/fig8-combined.svg | A.1.2, A.4.3, A.5.1, E.1.5 |
| review/full-size-layout-study/fig9-phase1.svg | A.1.2, A.5.3, E.1.5 |
| review/phase5-steps-3-5/step3-beer-chain-sequence.svg | A.2.1, E.1.4 |
| review/phase5-steps-3-5/step3-beer-chain-safety.svg | A.2.1, C.4.1, C.4.2, E.1.4 |
| review/physical-audit/isolation-domains.svg | A.3.2, A.4.1, C.2, C.2.3, D.1.2, E.1.4 |
| review/physical-audit/power-tree.svg | A.4.1, C.2, D.3.3, E.1.1 |
| review/physical-audit/data-links.svg | A.4.1, D.1.2, E.1.4 |
| review/physical-audit/mega-node-pinmap.svg | A.4.1, D.3.3, E.1.3 |
| review/physical-audit/csb1-pins.svg | A.4.1, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step4-phase1-wiring.svg | A.5.3 |
| review/phase5-steps-3-5/step4-districts-and-buses.svg | A.5.4, D.2.3, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step5-kitt-link-roles.svg | B.3, E.1.6 |
| review/phase5-steps-3-5/step5-operator-day.svg | E.1.6 |
