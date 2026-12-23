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

