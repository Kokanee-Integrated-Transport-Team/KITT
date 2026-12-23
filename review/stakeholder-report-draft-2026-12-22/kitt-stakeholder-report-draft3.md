# KITT: summary report for the stakeholders (draft 3)

**Status.** Draft 3.1, stamped 03:10 UTC 2026-12-23 (20:10 Vancouver 2026-12-22, UTC-7) (draft 3 was stamped 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7)), prepared by Ron, the coordinating Claude session, for the owner (matthew-wahl-FLOW) and the stakeholders, as asked by D-525 and amended by D-527, D-564 and D-569. States are as at that time: decisions to D-624, and `main` at 2c4fc6d after the #247 merge at 01:14 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610) as the basis of every code statement; the seven merges after it (D-618 to D-624, the last as 86dc1b7 at 02:44 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7)) are listed, not re-read (B.5.4). The owner's answers are worked into the sections (D-550); every card part answered "Wait for stakeholder report" stays an open question with its options, Ron's advice and any part already answered (D-526, D-533). joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting (D-600); the points that depend on them are marked "Waits on joe-braun-FLOW's site measurements (D-600)" and are taken in when the measurements arrive. Draft 2, stamped 22:09 UTC 2026-12-22 (15:09 Vancouver, UTC-7) at D-575, was kept with the owner and not shared with the stakeholders (D-586). Nothing in KITT is powered; the power ban of D-215, as amended by D-451, stands. D-616 allows one bench-only exception: the Glacier Station unloader may run its motor on the bench with nothing connected to the Pi (C.4.1).

**What changed in draft 3.** Gap numbers G1 to G13 are those of the draft 2 completeness check (review/stakeholder-report-draft-2026-12-22/completeness-2.md).

1. **Owner decisions D-574 to D-612 worked in (G11).** Each row is in the text where it bears, and draft 2's "Moved after the stamp" list is removed.
   - Answers that close or narrow cards: Q-197 (D-574), Q-192 (D-578), Q-187 JQ-2 (D-579), Q-196 (D-580), Q-166 PQ-120 (D-581), Q-195 PQ-407 (D-582), Q-193 PQ-303 and PQ-304 (D-583), Q-189 JQ-11 to JQ-13 (D-584), Q-165 PQ-108, PQ-110 and PQ-121 (D-585), Q-163 (D-587) and Q-164 PQ-104, PQ-116, PQ-117 and PQ-123 (D-589). The 17 answered lines are listed after the E.2 table; each E.1 entry keeps its options for the record.
   - "Wait for stakeholder report" answers stay open questions with their partial answers (D-533): Q-194, all parts (D-577); Q-195 PQ-402, PQ-406 and PQ-408 (D-582); Q-193 PQ-301 and PQ-305 (D-583); Q-189 JQ-14 to JQ-16 (D-584); Q-165 KQ-1 (D-585); Q-164 PQ-111 (D-589).
   - Still open after these: SAFETY card Q-187 for JQ-1 (12 V supply) and JQ-3 (brown-out); the D-580 scope, whether one person also covers supervised delivery runs that are not tests (E.1.6); every Wait item.
   - Pull requests: #245 and #93 (D-575), #243 and #242 (D-591), #248 (D-595), #251 and #244 (D-597), #250 (D-603), #252 (D-604), #246 (D-607) and #247 (D-610) have merged, so `main` is at 2c4fc6d; #249 (C48) is being rebuilt as a new PR from `main` (D-607). D.1.8 lists the files each merge changes.
   - Process: Bassam II keeps the dashboard (D-598) and queues a PR once Ron's review and the approval exist at its head (D-599, which drops the separate queue go of D-590); Ron approves PRs that are not SAFETY or MAJOR and touch no `CLAUDE.md`, power, hardware actions or GitHub settings, and the owner approves the rest (D-605); the owner sees the full text of every post under the owner's login before it is posted (D-608). A.1.4 and B.6.2 give the detail.
   - Also worked in: D-586 (draft 2 kept with the owner); D-596 (purchases tracked in finances.md, cited only for its approved and conditional items); D-600 (item 3); D-611 (the CROR signals task, E.3 item 17); D-612 (the Cirkitt work to advance, B.5.4 and E.3 item 14).
2. **Node id straps settled at six (G13).** D.2.5 computes the value from the CAN length-limited node count (about 30 to 32 nodes at the build-out's spacing, about 38 at most): six straps read as a binary node id, 64 ids, which covers the 17 to 22 nodes of the build-out plus growth (D-569). A.4.6, A.5.7, B.8, D.3.6, E.1.3, the glossary and Appendices 1 and 2 use the same six and point to D.2.5; draft 2's five-strap figure in E.1.3 is removed. The six Mega pins per node stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn.
3. **Site measurements (G1, D-536, D-600).** Every point that depends on joe-braun-FLOW's site measurements (site material, headroom, hatch and station positions, the rail height check, cable runs at full size) is marked "Waits on joe-braun-FLOW's site measurements (D-600)", in the text and in a **Site** line of each E.1 entry it affects, and is no longer shown as a gap in the report. A.5.6 lists what the measurements must settle and what they cannot.
4. **Owner to confirm (G4, G7).** One O&M manual for both layouts (D-564 (4)) and Ron's readings of D-564 and D-569 have no confirming row. They are listed once, in the "Owner to confirm" paragraph at the start of Section E; other places point there.
5. **Length (G5, G10).** An "Expansion (D-569)" line where growth changes nothing now reads "No effect; the advice stands."; advice that an E.1 entry states is not repeated in the short-form tables (A.2.7, A.3.5, A.4.6, A.5.8), C.3.11, C.4.8 or the D.2 summary table, which point to that entry; answered parts leave the short-form tables. Each part's check, with its fixes, confirmed that no requirement, option, piece of advice, open question, UNVERIFIED mark, citation or safety point was dropped. The cuts in Sections A to E (about 5,000 words, from the part logs) are smaller than the text the 39 decision rows added, so the main body is longer than draft 2's. Counted with `wc -w` on the part files:

| Part | Draft 2 | Draft 3 |
|---|---|---|
| Front matter (to the end of the Contents) | 3,955 | 3,384 |
| Executive summary (included above) | 892 | 651 |
| Section A | 19,561 | 20,587 |
| Section B | 13,522 | 15,398 |
| Section C | 21,666 | 21,760 |
| Section D | 19,832 | 21,176 |
| Section E | 22,545 | 24,702 |
| Glossary | 3,517 | 3,960 |
| **Main body** | **104,598** | **110,967** |
| List of figures | 2,012 | 3,109 |
| Appendices 1 to 4 | 17,290 | 19,617 |

6. **Executive summary (G12).** Rewritten to one printed page.
7. **Figures.** The 13 drawn figures are not redrawn; the List of figures states, for each, the labels that D-576 to D-612 have overtaken (A3 and E1 are out of date; A1, A2, B2, B3, C2, C3 and D1 in part). Of the 14 cited figures, 6 are now CURRENT and 8 OUT OF DATE (draft 2: 8 and 6), with step3-beer-chain-safety.svg (D-583) and csb1-pins.svg (D-587) moved.
8. **`main` at 2c4fc6d.** Each section names the commit it cites `main` at and the statements it re-read at 2c4fc6d; moved line citations are updated (B.10 item 17, Appendix 3 excerpts 6 and 7). Headings changed: B.5.4, B.5.5, B.9, C.3.7, D.1.8 and D.2.11.
9. **Checks.** Each revised part was checked against its sources; the changes and corrections are logged in review/stakeholder-report-draft-2026-12-22/rev3/out/ (A-log.md to E-log.md and Z-log.md, Verification sections).

**What changed in draft 3.1.** Draft 3 is brought to D-624 with the smallest edits that fit. No section is restructured, no text is cut and no figure is changed; the edits are logged in review/stakeholder-report-draft-2026-12-22/rev3/update-3.1-log.md.

1. **CROR edition and the CROR PRs (D-614).** The CROR signals work cites the CROR, version of January 28, 2025. #263, #264 and #265 are open and in review; Ron XXI's findings on Q1 (the lamp count) and Q9 (D-581) and the SAFETY and MAJOR owner questions of #263 section 5.5 are in E.3 item 17 (also A.4.4, B.8, D.1.1, E.1.3, E.2 and the glossary).
2. **Scheduled randomised runs (D-615).** A future task, not started: E.3 item 19.
3. **Unloader bench test (D-616, Q-198).** Allowed on the bench with nothing connected to the Pi: C.4.1 principle 6, C.4.5 H-1, C.4.8, E.2 and E.3 items 8 and 12; Ron's reading of the condition is item 3 under "Owner to confirm" (Section E). The reply to riley316 on #173 was posted on the owner's ok at 02:35 UTC 2026-12-23 (19:35 Vancouver 2026-12-22, UTC-7).
4. **Pull requests (D-613, D-617 to D-624).** #257 (SAFETY), #266, #260, #255, #262, #258 (SAFETY, R-12) and #259 merged; B.5.4 and D.1.8 list them with their merge commits, not re-read, and `main` at 2c4fc6d stays the basis of the code statements. #96 and #98 are closed (D-617); #118 is approved by Ron and not queued (D-613). Updated: A.4.4, B.3.3, B.5.4, B.5.6, B.6.2, B.8, C.3.8, D.1.8 and E.3 item 14.
5. **Decisions after D-624 (D-625 to D-627).** D-625 (Q-199 (b)) was withdrawn by the owner a minute after it was given. D-626 (SAFETY, MAJOR; Q-199): automated trains and a person driving by hand must follow the signals, and speed is capped as needed while a train is driven by hand; the CROR design change it needs (EX-RAIL moves wait for a proceed aspect; how a Stop and the speed cap apply on the CSB1 console and hand throttles) is not designed yet, and #265 is now SAFETY. D-627 (MAJOR; Q-202): the report reaches the stakeholders as a core review pack, with this report as the reference. The three readings that were under "Owner to confirm" in Section E are confirmed (D-629, Q-203); D-628 (Q-201) sets one person for every supervised run, tests and deliveries.
6. **Not changed.** The executive summary, the figures, the List of figures and the appendices are as in draft 3; the word counts in item 5 of "What changed in draft 3" are draft 3's.

## How to read this report

The report explains KITT from the purpose down to the open decisions. Section A says what KITT is, follows one beer from the order to the pickup, gives the basis of design, summarises every component with its status and describes the full-size layout. Section B describes the software for engineers who read code but have not worked on industry software. Section C covers power, the 2026-12-15 electrical incident with its mitigations, and every fail-safe. Section D covers the communication links and the owner's physical possibility rule (D-527): can the proposed hardware actually be connected as designed. Section E is the register of every open question, with the options, Ron's advice and what each decision blocks; it is the working list for the review. A reader with little time can read the executive summary, A.1 and A.2, A.5.7, C.4 and E.2.

The main body (front matter, Sections A to E and the glossary) is written for the stakeholders. The four appendices after the list of figures are reference tables: they hold every row that the body summarises, and the body points to them where they are needed (for example "A.4.3, Appendix 1"). Each open item is explained once, in the section that owns the subject; the register in E.1 gives the question, its severity and Ron's advice, and points to that section for the full option table where one exists. A card part answered since draft 2 is marked "(answered, D-nnn)" in its E.1 heading and keeps its options for the record. The readings the owner is asked to confirm are listed once, under "Owner to confirm" at the start of Section E. Terms are defined once, in the glossary.

Figures A1 to E1 were drawn for this report and are in the folder `fig/` beside it. Figures cited by a repository path (`review/...` on the repository's `coordination` branch, `main ...` on `main`) are copied unchanged into `fig/cited/` beside the report, under their file names (the `main` track plan as `fig/cited/main-track-plan.svg`). The List of figures gives, for each cited copy, its verdict against the decisions to D-612 (CURRENT or OUT OF DATE) and where it is cited, and for each drawn figure the labels that later decisions have overtaken. Where a citation in the text and the List of figures differ, the List of figures holds.

| Section | What it covers | Read it for |
|---|---|---|
| A | Purpose, the beer chain, the basis of design, the component summary, the full-size layout, its build order and its headroom for growth (A.5.7) | The whole system in one place; every component not yet defined (A.4.5); what the site measurements must settle (A.5.6); expansion headroom (A.5.7) |
| B | KITT LINK, Cirkitt and the KITT codebase; how the code is tested and changed; text marked for reuse in the O&M manual (D-564) | Where the safety logic lives in the code, and where it must not |
| C | Power and protection, the 2026-12-15 incident, open power items with options, the fail-safes and safety considerations | Safety: what protects people, what protects equipment, what is not yet built |
| D | Communications as designed, open communication items with options, and the physical connections audit (D-527) | Whether each link and power path can be built as drawn |
| E | The open questions register, the readings for the owner to confirm, the decision summary with the parts answered since draft 2, and the deferred items | What the stakeholders are asked to settle |
| Appendix 1 | Component register, SA-01 to SA-102 (from A.4.3) | The status, basis and open points of each component |
| Appendix 2 | Every link and power path with its verdict, L-1 to L-123 and the 17 rows later steps added (from D.3.4) | Whether a given link can be built, and the change it needs |
| Appendix 3 | Code excerpts: the safety ideas in the code (from B.7) | How the code keeps the safety rules |
| Appendix 4 | Every audited part, P-1 to P-64, with its power input and data ports (D-527 (3)) | The physical facts behind each verdict |

**Identifiers and citations.** A fact in this report is followed by its source. The identifiers are:

| Form | Meaning |
|---|---|
| D-nnn | An owner decision, recorded in decisions.md on the coordination branch |
| Q-nnn | A question card on the owner's dashboard |
| PQ-, PAQ-, JQ-, KQ- | A question inside a card: PQ-1nn communications (Phase 5 step 2), PQ-3nn beer chain (step 3), PQ-4nn full-size layout (step 4), PQ-5nn KITT LINK (step 5); PAQ- physical connections audit; JQ- turnout nodes (item J); KQ- lamp driver (item K) |
| P5- | A Phase 5 finding in system-review.md (steps 1 to 5) |
| PA-, P-, L-, U- | Physical connections audit (D-527): PA- a finding, P- an audited part (P-1 to P-64, Appendix 4), L- an audited link or power path (L-1 to L-123, Appendix 2), U- an unverified item with the check it needs |
| J-, BC-, HW- | Item J (turnout node) finding; step 3 physical check of the beer chain; step 5 physical check |
| I-, H-, F- | Interlock; pinch hazard; fall hazard (C.4) |
| SA- | An item in the component register (A.4.3, Appendix 1) |
| M1 to M14 | The incident mitigations (C.1.5) |
| L1 to L22 | The full-size layout rules (A.3.3). Without a hyphen, unlike the audit rows L-1 to L-123 |
| finances.md F-n, C-n | An approved purchase (F-) or a cost approved on a condition (C-) in finances.md on the coordination branch (D-596) |
| SR:n | system-review.md, line n, on the coordination branch |
| FS | review/full-size-layout-study-2026-12-22.md (the layout study) |
| DBOD, BODC | review/delivery-basis-of-design-2026-12-22.md and its check, review/delivery-bod-check-2026-12-22.md (A.3.1) |
| BDR | docs/beer-delivery-runs.md on `main`, joe-braun-FLOW's beer delivery runs design |
| file:line | A file and line, on `main` unless another place is named |
| #nnn | A pull request or issue in the repository |

**Status words.** UNVERIFIED: not read from a maker's document, the part itself or the cited source, or a measurement is needed. "Waits on joe-braun-FLOW's site measurements (D-600)": the point is settled when those measurements arrive. In the component register: DECIDED, PROPOSED, NOT DEFINED (A.4.2). In the physical audit (D.3): possible; possible with a stated change; not possible as designed; UNVERIFIED. Severity of an open item: SAFETY, MAJOR, MINOR (E). For a cited figure: CURRENT, OUT OF DATE (List of figures).

**Times, money and names.** Times are UTC with Vancouver time for reference, for example 00:52 UTC (17:52 Vancouver, UTC-7), with both dates where they differ. Money is in CAD. People are named by GitHub login only. Ron is the coordinating Claude session and Bassam II a worker Claude session; neither makes the owner's decisions (A.1.4).

**Basis.** Decisions to D-629, 03:10 UTC 2026-12-23 (20:10 Vancouver 2026-12-22, UTC-7) (draft 3: decisions to D-612, 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7)). Each section states the commits and sources it was written from in its first paragraphs. In short: decision rows D-574 to D-612 read from decisions.md on the coordination branch at cd1548e, which holds them, and rows D-613 to D-624 at 7759a92; `main` at 2c4fc6d (D-610), with each section naming the commit it cites `main` at (01e24ed or 2c4fc6d) and the statements it re-read at 2c4fc6d, and A.4.4 marking the Cirkitt statements UNVERIFIED at 2c4fc6d; purchase states from finances.md (D-596); card states from decisions.md and questions.md, because the dashboard export of 2026-12-22 (189 cards, latest card change 20:35 UTC (13:35 Vancouver, UTC-7)) was not re-read; pull request states from the merge rows D-575 to D-610 and D-618 to D-624 and the merge commits on `main`, because meta/prs was not read (D-379). handoff/ron.md line numbers are cited as at the commit each section names.

## Executive summary

**What KITT is.** KITT is a DCC model railway that delivers a can of Kokanee from a cooled compartment to a person in an open office, run from a Raspberry Pi 5 (A.1.1). It exists as a 4 ft by 8 ft test oval; a full-size layout with about 255 ft of main and 14 turnouts is planned for the new office (A.5). Four rules govern it: the CSB1 command station alone controls track power and train motion (D-001); the Pi acts only after a sensor or a person confirms the step before (D-222); every stop that protects a person works without the Pi (D-509); every connection must be physically possible (D-527).

**Where it stands.** On 2026-12-15 a mains-powered vacuum wand touched the rail; the CSB1 command station and the Pi were lost (C.1). Nothing has been powered since: power returns only after the USB isolators are fitted with each supply's 0 V floating, the H6 checks recorded and a yes from the owner or the person at the hardware (D-215, D-451). Phase 5's paper evaluation is done to step 5; nothing in the beer chain can run yet (A.1.5). Of 102 components, 38 are NOT DEFINED (A.4.5), and 16 of 123 links and power paths are not possible as designed (D.3.3). Eleven Cirkitt and data PRs have merged (D-575 to D-610), including the SAFETY checks S58 to S61; none changes the kitt code, firmware or `CLAUDE.md` (D.1.8).

**Main safety points.**

1. A mains tool on the rail puts 120 V within reach; only a GFCI on its outlet protects a person, so the oval's feeders are unplugged first (D-436) and the full layout needs GFCI (Q-129; C.1.6).
2. No stop that must work without the Pi is built, and as drawn the track power stop does not stay off when released (C.4.3; PA-1, Q-181).
3. Unsafe as drawn: a Rev H J5 serial lead fits motor connector J3 (PA-6; Q-180); the elevator moves at power-up (PA-5); break beams read clear on a broken wire (PA-9); train holds have no physical path to the CSB1 (PQ-305). Catches at the transfer points with hardwired in-place checks and a wall lift hold that cannot trap a hand are decided, parts UNVERIFIED (D-583; C.4.5).
4. D-580 makes one person enough for any testing, against Ron's advice; that person must stay within reach of a hardwired e-stop (D-509), and whether the rule covers supervised delivery runs is open (E.1.6). On `main`, CLAUDE.md:56-57 says two people until a wording PR merges.

**Decisions needed.** Section E lists 29 open lines on 22 cards, 18 with a SAFETY part (E.2). One card is open (Q-187 JQ-1, JQ-3), 18 were answered "Wait for stakeholder report" and stay open (D-533), and 2 "Not yet" (Q-129, Q-131). Q-181 gates the first power-on, Q-180 the Rev H order, Q-170 the full-size machine links and node supplies, and Q-173, the hazardous materials survey, any ceiling anchor. Since draft 2 the owner has answered 17 card parts (D-574 to D-589; E.2).

**Site measurements.** joe-braun-FLOW's measurements arrive 2026-12-23 (Vancouver) at the earliest, before the stakeholder meeting (D-600). Waiting on them: the rail height of about 2.30 m and headroom (D-523, D-536), hatch and station positions, full-size cable runs and the PQ-405 scale drawing (A.5.6).

**Room to grow (D-569).** Every CSB1 output is used at the build-out, so growth needs a fourth CSB1 (about $164 to $190 CAD before tax, duty and shipping) or an 8874 shield (fit UNVERIFIED), a spare master relay pole and enclosure space (PQ-402; A.5.7); moving the oval's boards to phase 1 leaves fewer spares (D-582). The CAN chain grows only at its far end, to about 30 to 32 nodes; six id straps give 64 ids, the six Mega pins per node UNVERIFIED (D.2.5). D-569 changes Ron's advice once, on the north passing siding (Q-194 PQ-405): the scale drawing first, then (a), which keeps the passing place, if it fits (E.1.5).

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
  - [B.9 Questions in this section](#b9-questions-in-this-section)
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
- [Appendix 1. Component register (from A.4.3)](#appendix-1-component-register-from-a43)
- [Appendix 2. Every link and power path, with its verdict (from D.3.4)](#appendix-2-every-link-and-power-path-with-its-verdict-from-d34)
- [Appendix 3. Code excerpts: the safety ideas in the code (from B.7)](#appendix-3-code-excerpts-the-safety-ideas-in-the-code-from-b7)
- [Appendix 4. Physical audit: every part, its power input and data ports (D-527)](#appendix-4-physical-audit-every-part-its-power-input-and-data-ports-d-527)
## A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan

Paper only: nothing described here is bought for the full layout, built, wired, flashed or powered (D-215 as amended by D-451, decisions.md:85, :248).

Sources, read on 2026-12-22: the coordination branch at d695e1c (decisions.md, questions.md, system-review.md, review/, handoff/); main at 01e24ed, which includes PR #92 (Cirkitt: DCC packets on the scope), merged 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570, decisions.md:367); the dashboard export of the 189 question cards and the owner's answer rows; GitHub pull request states read at 21:14 UTC (14:14 Vancouver, UTC-7). The software statements were read at 8f52c19 and checked against 01e24ed: the #92 merge adds DCC packet decoding to Cirkitt's scope and changes no check verdict on the real files (system-review.md:3643). Times are UTC with Vancouver for reference. Money is in CAD. Anything not checked against its source is marked UNVERIFIED. SA- numbers are this section's component register (A.4.3; the full register is Appendix 1).

Draft 2 took in D-565 to D-573 and D-575 (decisions.md:362-372), and gave every option table, proposal and piece of Ron's advice an "Expansion (D-569)" line or column; A.5.7 summarises the headroom of the whole full-size design. The short-form question tables (A.2.7, A.3.5, A.4.6, A.5.8) point to the single entry that holds Ron's advice.

Draft 3 (this revision, read 01:36 UTC 2026-12-23 (18:36 Vancouver 2026-12-22, UTC-7)): owner decisions D-574 to D-612 (decisions.md:371-409, coordination branch at cd1548e) and the open-card list at handoff/ron.md:125 are worked into the text where they apply; main was read at 2c4fc6d for the merges since 01e24ed (git diff 01e24ed 2c4fc6d); purchase states are from finances.md (D-596). Draft 3.1 adds D-613 to D-624 (decisions.md:410-421, coordination branch at 7759a92); the merges after 2c4fc6d are listed from their decision rows, not re-read. Points that depend on joe-braun-FLOW's site measurements are marked "Waits on joe-braun-FLOW's site measurements (D-600)". Answered card parts leave the short-form tables and are listed under them with their decision ids.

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
| Turnouts | 4 (T1 to T4, D-405) | 14 at maximum build-out; 6 or 8 in phase 1 (D-554; Q-190 answered "Wait for stakeholder report", D-568, so open here under D-533) |
| Blocks | 6 (oval README) | 10 in phase 1, about 20 at full build-out (system-review.md:3123) |
| Command stations | One command station and one booster CSB1: three districts plus a programming track (D-440, decisions.md:237) | Two CSB1 in phase 1, the oval's two moved after its tests pass (D-582, Q-195 PQ-407 (b)); three at full build-out (proposal, P5-406) |
| Rail height | Table top | About 2.30 m above the floor (D-523, decisions.md:320). Waits on joe-braun-FLOW's site measurements (D-600); no height is fixed before them (D-536) |
| Supervision of live tests | One person; main CLAUDE.md:56-57 requires no e-stop on the oval. Ron reads D-441 and D-509 as applying on the oval too (P5-502), to confirm with the owner (system-review.md:4062). Today the only stop independent of the Pi is a hand on the track power cut (docs/supervised-drive.md:230; system-review.md:3637) | One person for any testing (D-580), within reach of a hardwired e-stop; main CLAUDE.md:56-57 still says two people until its wording PR (A.2.4) |
| State | Exists; no live drive or lap until the B5 and B6 shorts are fixed and the lap gates are met (D-302, D-323, D-481) | Paper only; the floor plan given is preliminary (D-519). Waits on joe-braun-FLOW's site measurements (D-600), which arrive 2026-12-23 (Vancouver) at the earliest, before the stakeholder meeting |

Figure references: the oval's plan is main kitt/layouts/oval-4x8/track-plan.svg; the full layout is review/full-size-layout-study/fig8-combined.svg (full build-out) and review/full-size-layout-study/fig9-phase1.svg (phase 1; draws case (a), 6 turnouts, of the open Q-190 only; see List of figures).

#### A.1.3 The 2026-12-15 electrical incident and the power ban

On 2026-12-15, while the track was vacuumed with a mains-powered vacuum, a metal part of the wand or brush head touched the rail; there was a spark at the feeder connection to the CSB1 and burn damage on the board (D-206, decisions.md:76; D-319). The Pi and the command station were lost (main CLAUDE.md:12). Since then the power ban stands (D-215, decisions.md:85). Power returns when the USB isolators (CSB1 to Pi, Pi to Mega) are procured (D-451, decisions.md:248). Ron's reading of "procured", bought and fitted in line with each supply's 0 V confirmed floating, was confirmed by the owner's Q-141 row at 00:46:42 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7) (D-451 evidence). Those protection parts are a cost approved on a condition: buying them needs the owner's yes, and no order is recorded (finances.md C-4, :39). The H6 checks of anything from the fault still apply before it is powered again, and each power-on needs a yes from the owner or the person at the hardware (D-451 (2), (3); D-215). GFCI protection is required for the full layout, not before the test oval's first power-on (D-451). The isolators protect the Pi and the boards, not people (Ron's note on D-451, citing P5-24). On the test oval, with no GFCI, the feeders are unplugged at the CSB1 before cleaning (D-327 (3)) and before any mains tool such as a soldering iron, rotary tool or heat gun touches the track (D-436, decisions.md:233); Ron's note on D-451 names this as the protection against a repeat of the D-206 fault. The incident, its causes and the proposed mitigations are treated in full in C.1.

#### A.1.4 Who is involved

People are named by GitHub login only (people.md:10-16).

| Login | Role in KITT |
|---|---|
| matthew-wahl-FLOW | Owner and core user. Makes every decision recorded as a D-id |
| riley316 | Core user. BOS-1 order station (PR #189), the Rev H station board and beer elevator (PR #160), the fridge (#172), Glacier Station unloader and wall lift (#173) |
| BD-FLOW | Core user. Post-incident sessions, O&M material, wiring proposals, the frog modification strategy (people.md:13; owner work list, Cirkitt item 2) |
| flowylinds | Core user. Cirkitt contributor (people.md:15) |
| joe-braun-FLOW | Member. KITT LINK task W-kitt-link-bms (people.md:16); the beer delivery runs design, PR #196 (task G-delivery-runs), merged 16:58 UTC 2026-12-21 (09:58 Vancouver, UTC-7) (D-455), now docs/beer-delivery-runs.md (BDR); and the site measurements for the full layout (D-525, D-600) |

Ron is the coordinating Claude session and Bassam II a worker Claude session; neither makes the owner's decisions. Bassam II keeps the dashboard (D-598) and queues a PR once Ron's review is ready and the approval exists at that head (D-599, which drops the owner's separate queue go of D-590). Ron keeps the decision record and approves PRs for the owner except SAFETY or MAJOR PRs and any touching `CLAUDE.md`, power, hardware actions or GitHub settings, which need the owner's own approval (D-605). Nothing is posted under the owner's login before the owner has seen the full text and said yes (D-608). Four core users exist (D-209; people.md:18). While matthew-wahl-FLOW hosts Ron, the owner's yes authorises a refactor or removal (D-488, decisions.md:285); under another host the 3 of 4 vote of D-209 applies.

#### A.1.5 What exists and what is only designed

| Item | State | Evidence |
|---|---|---|
| Test oval table, track and four turnouts | Exists; the M-15 shorts at B5 and B6 are not fixed | D-323, D-405 |
| Loco 6313 (beer train) | Exists; on the track at the fault and untested since | D-206, D-517 |
| NCE BD20 detectors | 3 owned | handoff/owner-work-list-2026-12-20.md:20 |
| BOS-1 order station perfboard | Works on the bench; not tested with the Pi | PR #189 hardware/bos1/README.md:8 (system-review.md:2661) |
| Replacement Pi 5 and two replacement CSB1 | Purchases approved; no order recorded | D-401, D-402; finances.md F-1, F-2, :39 |
| Rev H boards | 10 approved; no order recorded, and the order is not confirmed by riley316 | D-530; finances.md F-9; physical audit re-base (system-review.md:1290) |
| USB isolator for BOS-1 | Purchase decided; not ordered | D-520; finances.md F-10 |
| RFID bench lot | Decided first, $45.40 CAD; no order recorded. Widened by one pack of anti-metal tags and real-height tests, price to be shown to the owner before any order (D-584, JQ-11 (a)) | D-547; finances.md F-4, F-5 |
| Fridge, Glacier Station, wall lift, hatch concepts | riley316's models and issue threads; no hardware recorded as built | #172, #173 (system-review.md:2640) |
| Code on main (01e24ed; main now at 2c4fc6d, A.4.4) | KITT LINK (viewer and front desk), Cirkitt, order queue (simulator path only), dispatcher (dry run only), supervised lap and drive, programming track reader, hut 0 Mega firmware | system-review.md:3636-3645; system-review.md:2640; D-570 |
| Everything else in this section | Designed or proposed on paper | A.4 |

Nothing in the beer chain can run today: no Pi program exists for any station link, no run service exists, and no leg route is written (system-review.md:2640; P5-102). Approved purchases, conditional costs and actual spending are tracked in finances.md, kept by Ron (D-596).

#### A.1.6 What this report must do

| Decision | What it asks of the report |
|---|---|
| D-525 (decisions.md:322) | A full summary: basis of design; system overview naming every component not yet defined; communication and power items with a few solutions each; the incident and mitigations; meaningful diagrams; every option with how it works, pros, cons and effect on the rest; the full beer chain; every fail-safe and safety consideration |
| D-526, D-533 (decisions.md:323, :330) | Every card answered "Wait for stakeholder report", alone or with other picks, appears as an open question with its options, Ron's advice and any partial answer |
| D-527 (decisions.md:324) | Physical possibility first; the physical connection audit and its diagrams are part of the report |
| D-550 (decisions.md:347) | The final draft takes the owner's answers; open cards stay open |
| D-564 (decisions.md:361) | The system overview covers KITT LINK, Cirkitt and the whole codebase for engineers who read code; parts are written for reuse in one O&M manual for the test oval and the full layout (Ron's reading; E, "Owner to confirm") |
| D-569 (decisions.md:366) | Proposals and recommendations favour flexibility for future expansion of the full layout, after safety and D-527 |
| D-586 (decisions.md:383) | Draft 2 is kept with the owner and not shared with the stakeholders |
| D-600 (decisions.md:397) | joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and the report then. Points that depend on them are marked as waiting on them, not as gaps |

### A.2 The beer chain end to end

#### A.2.1 In one paragraph

A person orders a beer by tapping a card at BOS-1 or in person at KITT LINK (D-501 (1)). The Pi queues the order, picks the beer train (loco 6313 only, D-517) and checks the pre-run gates. Each move of the train is a short EX-RAIL leg on the command station, which alone drives and stops the train; the Pi starts the next leg only after a sensor or a person confirms the step before (docs/beer-delivery-runs.md:21-25, cited as BDR). At the loading siding the Pi arms the elevator, the fridge releases one can onto the cart, the cart lifts it to the car, and the train stays until the cart is back at the bottom (D-265, D-294). A relay cut-out keeps the loading siding dead while the cart is off the bottom (D-506; its relay and drive are not yet designed, SA-47). A catch sits under every transfer point, with a hardwired check that the car or cart is in place (D-583, Q-193 PQ-303 (a)). At the unloading siding Glacier Station lifts the can off the car and rolls it into the wall lift's gondola, which lowers it to about 1.06 m for a person to take. Until the unloader is commissioned a person takes the can and types TAKEN (D-511 (1)); at full size TAKEN is typed on the Pi keyboard placed within sight of the pickup (D-574, Q-197 PQ-306 (a)). Every delivery run is a supervised live test (D-518). This summary follows system-review.md:2638.

Figure A2 (fig/A2-beer-chain.svg) shows the chain as eleven plain steps. The detailed hand-off sequence (26 events) is review/phase5-steps-3-5/step3-beer-chain-sequence.svg (OUT OF DATE in part, see List of figures), and the interlocks and safe states per stage are review/phase5-steps-3-5/step3-beer-chain-safety.svg (OUT OF DATE in part, see List of figures).

![Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22)](fig/A2-beer-chain.svg)

*Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22). File: fig/A2-beer-chain.svg.*

#### A.2.2 Step by step

| # | Step | Station and hardware | Commanded by | Confirmed by | What a person does |
|---|---|---|---|---|---|
| 1 | Order | BOS-1: ESP32-S3-Zero, PN532 13.56 MHz reader, 24-LED ring; or KITT LINK in person | A person | The Pi answers OK, QUEUED or NO within 4 s; no reply and the ring shows red and the tap is forgotten (PR #189 firmware/bos1/BOS1_PROTOCOL.md:42) | Taps a card. There is no remote access to the Pi: no SSH (D-544) and no screen sharing (D-553 (3)) |
| 2 | Queue and gates | Pi: order queue and run service (run service not built) | Pi | Dispatcher live, power known on, blocks empty, turnouts lined, elevator at the bottom with heartbeat, fridge not known empty (BDR:86) | The supervisor answers the run's checklist, ON and GO (D-498) |
| 3 | Leg A to loading | CSB1 command station and booster, loco 6313, stop-spot IR beams | CSB1 (EX-RAIL), started by the Pi | Far stop beam (D-517 DR3 (a)); an outer timeout stops the loco if the beam is missed (BDR:215-216). The beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34; Q-193 PQ-305, answered "Wait for stakeholder report", D-583); until it exists the stop depends on the leg timeout | Watches the train |
| 4 | Arrival check | BD20, RFID reader, stop beam, CSB1 speed report | Pi | Far beam, fresh BD20 reading, RFID tag, speed 0, no unexpected block (BDR:101-116); otherwise HOLD and alert | Looks and decides if the check fails |
| 5 | Arm elevator, release can | Beer elevator (Rev H board 1), fridge (Rev H board 2) | Pi, then the station boards | ACK GO and STATE ARMED, then the beer-on-cart switch | After NOBEER a person decides; no automatic retry (D-517 DR5) |
| 6 | Lift and load | Elevator cart on a GT2 belt; D-506 loading cut-out relay (relay and drive NOT DEFINED, SA-47; the bottom switch cannot drive it, L-67, PA-8); a catch under the top transfer and a hardwired car-in-place check (D-583 PQ-303 (a); not designed, SA-36) | Elevator firmware; the relay is hardwired | Beer-on-train switch within 10 s, then LOADED and STATE BOTTOM; never restart on LOADED alone (D-265, D-294) | Watches; ES1 is at the loading station |
| 7 | Leg B to unloading | As step 3; wellness room hatches on a routed run | CSB1 (EX-RAIL), started by the Pi | Arrival check as step 4; hatch OPEN proven before entry (#190; not designed, D-502). Hatch positions wait on joe-braun-FLOW's site measurements (D-600) | ES3 and ES4 at the hatches, ES5 inside the wellness room |
| 8 | Unload | Glacier Station (Rev H), two plates on a rack and pinion; a catch under the roll-off and a hardwired gondola check (D-583 PQ-303 (a); not designed) | Pi, after it confirms the train stopped (D-425, D-511 (3)) | Plate switches; plates open and clear (S7) before the next leg | Until commissioning, a person takes the can off the car instead (D-511 (1)) |
| 9 | Lower to pickup | Wall lift (Rev H board 4), C-beam and T8 lead screw; D-482 detect and release with a hold that cannot trap a hand (D-583 PQ-304 (a); not designed, SA-45) | Pi, then the lift board | Bottom switch; basket-empty beam; hand-clear sensor S6 still open (I-15) | Lifts the can out at about 1.06 m (#173 body step 6) |
| 10 | Confirm and close | Pi keyboard; BOS-1 ring | A person, then the Pi | Typed TAKEN is logged; the train waits with no timeout until then (BDR:259-261). When BOS-1 is told DONE (after loading or after pickup) is not settled (BODC MAJOR 13) | Types TAKEN at the Pi's own keyboard (D-544, D-497), at full size placed within sight of the pickup (D-574 PQ-306 (a)); its USB run is UNVERIFIED (D-527: within USB limits or a powered extension, never wireless). Waits on joe-braun-FLOW's site measurements (D-600) |
| 11 | Return | As step 3 | CSB1 (EX-RAIL), started by the Pi | Arrival check at the parking siding, whose position is a placeholder (BDR:74) | Watches the train |

Sources: system-review.md:2655-2717 (tables 1 and 2 and the sequence of events); review/delivery-basis-of-design-2026-12-22.md section 3; D-574 and D-583 (decisions.md:371, :380). Every part named for PQ-303 and PQ-304 (the catch, the in-place sensors and their hardwired path, the lift's release path) is UNVERIFIED under D-527 until checked from datasheets or the parts (BC-301 to BC-310; Ron's note on D-583).

#### A.2.3 Who commands what

- The command station runs each leg to its stop. If the Pi stops, the running leg finishes at its stop or its timeout and no new leg starts (BDR:277). Until the stop beam's input exists the stop depends on the leg timeout (A.2.2 step 3).
- The Pi sequences the stations over each machine's own isolated link. Each station board then runs its own step, such as the elevator trip after GO (PR #189 firmware/beer_elevator/PI_PROTOCOL.md:46-54).
- Hardwired devices act without any program: the D-506 loading cut-out, the transfer-point in-place checks (D-583), the station e-stops and the master e-stop (D-506, D-509). None is built; the cut-out's relay and drive are not designed (SA-47, L-67). KITT LINK shows the e-stop states for indication only, never as a stop path (D-574 PQ-501 (a); A.4.1).
- People order, answer the run's prompts, decide after a NOBEER, type TAKEN, RESET a machine after looking, and restore track power after a trip (system-review.md:2765-2778; D-441). After a booster trip a person restores the district at the booster's own reset button (D-589 PQ-104 (b)).

#### A.2.4 What a person must confirm

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | One person for any testing (owner's answer on Q-196, against Ron's advice (a) operator and escort; D-580). That person must be within reach of a hardwired e-stop for the whole run (station e-stops and the master, none through the Pi, D-509); on the full layout the person starts the run from KITT LINK and then walks with the train; a camera is not a stop. Open: whether the one-person rule also covers supervised delivery runs that are not tests (D-518 makes every delivery run a supervised live test). Ron's reading of D-580 (to confirm with the owner), Ron's notes and the scope options: E.1.6, entry Q-196. Start and end announced | D-580; main CLAUDE.md:56-57 and docs/SAFETY.md:61-62 still say two people (unchanged on main at 2c4fc6d) until a wording PR is approved by the owner at its head; it can join the P5-502 wording PR (D-580) |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1); no remote access to the Pi (D-544, D-553 (3)) |
| Start a run | Checklist, ON and GO at the run's terminal (Enter defaults allowed, CHECKED typed) | D-498 |
| Unloading | Types TAKEN until the unloader is commissioned; at full size on the Pi keyboard within sight of the pickup, which releases the next leg | D-511 (1); D-574 PQ-306 (a) |
| Make the unloading siding dead before reaching in | Turns the pickup key switch to PICKUP, if PQ-301 (a) is chosen (proposed, UNVERIFIED; PQ-301 answered "Wait for stakeholder report", D-583) | PQ-301; BC-307 |
| Retry after NOBEER | A person decides | D-517 DR5 |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | BDR:249-250; P5-102 |
| Restore track power after a trip | A person; no automatic retry. After a booster trip, at the booster's own reset button, with the booster script holding its outputs off until then; a bench check must show the booster holds them off, otherwise PQ-104 (a) | D-441; D-589 PQ-104 (b) |
| Clear a "needs attention" order; release a train mid-order | A person; typed CONFIRM for a release | BDR:281, :285 |
| Restock count | Open | docs/fridge-research.md:142 |

Source: system-review.md:2765-2778.

#### A.2.5 Test oval and full size

On the test oval the manual pickup is at table height. On the full layout the rail is at about 2.30 m (D-523), so before the unloader is commissioned the person reaches up over the siding (system-review.md:2716; P5-315). Those sources assume a second person at the e-stop and KITT LINK; under D-580 one person does the run, within reach of a hardwired e-stop (A.2.4). The #173 wall lift stays on the full layout but is not integrated until fully tested (D-524). There is no track lift on the full layout (D-524).

#### A.2.6 Where the chain is not yet complete or safe

These are the eleven Phase 5 step 3 conclusions (system-review.md:2643-2653), with the answers since. Items 1 to 10 are gaps or exposures; item 11 is the property that holds as designed. Each gap is treated in C.4 (fail-safes) and, where a card asks for a choice, with its options in E.1.4 (station machines and the beer chain) and D.2.8 (station holds).

1. The Pi-independent train holds meant for the CSB1 have no physical path to it: 6 to 8 inputs (stop beams and station holds) against about 5 free header pins, or none with the 8874 shield, at 3.3 V logic, 9 to 11 m away at full size, with no isolation designed (P5-301, BC-301). The count of about 5 assumed route c's two pins; D-587 chose no route c (PQ-103 (A)) and puts no BD20 on CSB1 inputs (PQ-115 (a)), so the free count is to recompute (about 7, computed: about ten less the three district detector pins; the count of about ten is UNVERIFIED, U-301). PQ-305 is answered "Wait for stakeholder report" (D-583).
2. A can may fall from rail height at the elevator's top transfer, which has no car-present check, and at the unloader's roll-off, which has no hardwired gondola check (P5-302, PA-10). PQ-303 (a) is chosen (D-583; A.2.2 steps 6 and 8): not designed, parts UNVERIFIED.
3. The wall lift can crush a hand at the pickup opening, and its hand-clear sensor fails "clear" on a broken wire (P5-303, PA-9).
4. The elevator firmware on PR #189 moves the cart without a Pi command after a local reset and at every power-up, and can be built with the local STOP ignored (P5-304, PA-5).
5. "Train stopped" at the unloader has no defined source (P5-306; D-511). A cut-out on the plates contact alone leaves the unloading siding live while a hand is in it during the manual pickup, so a pickup key switch in series with the coil is proposed (P5-315, BC-307, UNVERIFIED). PQ-301 is answered "Wait for stakeholder report" (D-583).
6. A station e-stop stops that station's motor, not the train. The owner chose station-only stops (D-509) and this is not re-asked. The remaining exposure: a person at a station can be reached by a train that the station e-stop does not stop (finger gaps of 2.5 mm to the gondola and 3.3 mm to the tower legs, H-5). P5-308 covers it with the master e-stop, the reach e-stops ES6 and ES7 and a second person; under D-580, one person within reach of a hardwired e-stop (A.2.4).
7. At full size every live run needs e-stop access, the manual pickup at about 2.30 m included (P5-315; BODC MAJOR 6); staffing as A.2.4 (D-580).
8. The wall lift's power-off hold required by D-540 can keep a trapped hand trapped, the case D-482 names (P5-303). PQ-304 (a) is chosen: D-482's detect-and-release rule with a hold that cannot trap a hand (a no-trap guard, a liftable counterweight or a release path) (D-583); not designed, parts UNVERIFIED.
9. Whatever confirms the pickup releases the next leg (P5-307). PQ-306 (a) is chosen, against Ron's advice (c) a wired CONFIRM button: the Pi keyboard, placed with a clear view of the pickup (D-574); its cable run is in A.2.2 step 10.
10. Glacier Station needs at least two Rev H boards (PA-28); riley316's latest tower holds one (P5-309).
11. No stage relies on timing to keep a train and a machine apart, as designed: every release is a sensor or a person, and every timeout ends in HOLD (P5-314).

#### A.2.7 Open questions on the beer chain

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. A.5.7 summarises growth for the whole full-size design.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-193 PQ-301 (SAFETY) | Unloading siding cut-out | (a) relay with plates-open, pickup key switch and ES2 contacts in series; (b) plates contact only; (c) no cut-out | E.1.4, entry Q-193 (PQ-301) | Answered "Wait for stakeholder report" (D-583); PQ-303 (a) and PQ-304 (a) chosen on the same card | No effect; the advice stands (E.1.4) |
| Q-193 PQ-305 (SAFETY) | How station holds and stop beams reach the CSB1 | (a) one isolated input board at the CSB1; (b) relay cut-outs where possible plus (a) for the beams; (c) through the Pi | D.2.8 (entry in E.1.4 points there) | Answered "Wait for stakeholder report" (D-583) | Supports the advice (D.2.8; expander support UNVERIFIED, U-302) |
| Q-196 PQ-502 (SAFETY), scope of the answer | Does D-580's one person for any testing also cover supervised delivery runs that are not tests | Not set out on a card; Ron's reading, to confirm with the owner (D-580) | A.2.4 (Ron's notes on D-580); E.1.6, entry Q-196 | Yes: one person for any testing (D-580), against Ron's advice (a) | No effect assessed: L5 already requires a stop within reach from any point on the route, added track included |

All parts named in these options are UNVERIFIED under D-527 until checked (BC-301 to BC-310).

Answered since draft 2 (no longer open): Q-193 PQ-303 (a) and PQ-304 (a), as Ron advised (D-583, decisions.md:380); Q-197 PQ-306 (a), against Ron's advice (c) (D-574, decisions.md:371); Q-196 PQ-502, one person for any testing, against Ron's advice (a) (D-580, decisions.md:377). Their effect is worked into A.2.1 to A.2.6.

### A.3 The basis of design

A basis of design states what the system must do, the rules it must meet and the figures it is sized on, before parts are chosen. KITT's basis has three parts: the delivery basis of design and its check (A.3.1), the standing owner decisions that bind every design (A.3.2), and the layout rules L1 to L22 for the full-size layout (A.3.3).

#### A.3.1 The delivery basis of design and its check

The delivery basis of design (review/delivery-basis-of-design-2026-12-22.md, cited DBOD) covers one beer order from the card tap to the person lifting the can out, on the test oval first and then the full layout: the delivery path, the route through the building, each station, the interlocks between stations and the train, power, decided and open items, and the test order (DBOD section 2; owner work list item I; D-399). It was written by Bassam for Ron's review and makes no decision. It was written before D-509 to D-554: its track lift section (5.7) is superseded by D-524; its unloader "retracted" text (section 5.5) by D-511; it names no e-stops, which D-509 and D-518 add; and each machine's power-off state is now set by D-540 (table below). Its test order builds up in three stages, each starting only when the one before is recorded as passed: each station alone on its own bench supply (D-264), then the test oval, then the full layout after the floor plan and GFCI (DBOD section 11).

Two independent checks were merged into review/delivery-bod-check-2026-12-22.md (cited BODC): 8 SAFETY, 13 MAJOR and 17 MINOR findings. Most went to the owner as cards Q-151 to Q-158 and were answered. The table gives the SAFETY findings and the MAJOR findings that shaped later decisions.

| BODC finding | Outcome |
|---|---|
| SAFETY 1 to 3: the unloader's safe state conflicts between D-267, D-425 and D-482; "retracted" does not fit the plates; "train stopped" has no source | D-511: plates open and can lowered on link loss, STOP or power loss; "retracted" means open and clear, proven by a sensor that reads not clear on a broken wire; a "not home" hold at the CSB1 or station node. "Train stopped" is still undefined (P5-306; Q-193 PQ-301, answered "Wait for stakeholder report", D-583) |
| SAFETY 4: no e-stop anywhere | D-509: an e-stop at every station and a master e-stop, none through the Pi; D-518 adds one inside the wellness room |
| SAFETY 5: a debug mode may bypass the station interlocks | D-510 (3): a station's debug mode never bypasses the hand and pinch protections |
| SAFETY 6: D-441 not cited | D-441 now applies throughout (A.3.2) |
| SAFETY 8 and MAJOR 3: uncommanded motion at power-up | D-510 (2): no station moves after power-up or RESET until the Pi has confirmed the train state. The PR #189 elevator firmware still breaks it (PA-5, P5-304) |
| MAJOR 6: the full-layout test order lacks the two-person rule and e-stop access | Still open in the test order (system-review.md:2744, I-23). The staffing rule is now one person for any testing, within reach of a hardwired e-stop (D-580; A.2.4) |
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
| D-523, D-524 (decisions.md:320, :321) | Planned for about 237 ft of main plus about 50 ft of sidings; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)); rail at about 2.30 m; no track lift; the #173 wall lift stays, not integrated until tested | Heights, station designs at 2.30 m (#173 drawn at 2.40 m). Headroom is evaluated after joe-braun-FLOW's site measurements; no height is fixed before them (D-536, D-600) |
| D-527 (decisions.md:324) | Physical possibility first, for every board, supply, isolator, hub, adapter and cable | The physical audit (system-review.md:1277) and every UNVERIFIED mark |
| D-534 (decisions.md:331) | A commissioning report for the full layout, written later | Commissioning hold points (for example D-535 (3)) are recorded there |
| D-535 (decisions.md:332) | Glacier Station may run without its magnetic release links for bench testing only; the design documents include the links; they are installed before the full-layout commissioning | A hold point for the unloader before full-layout commissioning |
| D-540 (decisions.md:337) | Every machine has a passive safe state, proven with power removed | A brake, spring, weight or self-locking stage on each machine before any motor run |
| D-546, D-552 (decisions.md:343, :349) | No structural engineer for this scope; hangers, bracing and station frames sized per study section 4.6 with a written calculation reviewed by a second engineer; hazardous materials survey of the coffer finish waits for this report | Nothing fixed to the building until the calculation and the survey answer exist |
| D-553 (decisions.md:350) | Radios off on every layout board (CSB1, Rev H, BOS-1), checked at commissioning; the CSB1 KITT build is flashed later, not before first power-on; no screen-sharing server on the Pi; no service on the Pi accepts network connections ("DONT LET THE PI BECOME A SERVER": Ron's reading, to confirm) | No remote viewing; a future web ordering app must not make the Pi a server |
| D-554 (decisions.md:351) | The wellness route is a reversing section with an auto-reverser; W2 opening accepted; kitchen and wellness room first; 14 turnouts maximum | Phase 1 and the build order (A.5) |
| D-567, D-589 (decisions.md:364, :386) | Q-188, all (a): JQ-4 point contacts are microswitches on the tie-bar side; JQ-5 a block counts occupied while a turnout in it is not lined, its frog is dead or its node is silent; JQ-7 meter checks on the laid Electrofrogs with the track unpowered, then modify them; JQ-8 rename the command station's districts (for example CS-MAIN, CS-PROG) and put the turnout blocks on the main district, confirmed by Q-164 PQ-123 (a) (D-589) | Settled for the test oval; at full size JQ-8 can be followed for at most one district (A.5.4 point 1) |
| D-569 (decisions.md:366) | Proposals favour flexibility for future expansion, after safety and D-527 | A.5.7 |
| D-577 (decisions.md:374) | Q-194 answered "Wait for stakeholder report" on every part; no full-size wiring, reversing hardware or turnout placement is fixed until the report's answers | A.5.1, A.5.4, A.5.5, A.5.8 |
| D-580 (decisions.md:377) | One person for any testing (owner's words: 'revise rule to only one person required for any testing'); main CLAUDE.md changes by a wording PR approved by the owner | A.2.4; scope for supervised delivery runs to confirm |
| D-582 (decisions.md:379) | Q-195 PQ-407 (b): the test oval's boards move to phase 1 after the oval's tests pass; no new CSB1 boards are bought for phase 1 by this answer | Bench tests done before the move, or a bench board then (A.5.5 step 1) |
| D-574, D-579, D-583, D-587, D-589 (decisions.md:371, :376, :380, :384, :386) | Card answers since draft 2 on KITT LINK and unloading (Q-197), the node servo (Q-187 JQ-2), the transfer points and the wall lift (Q-193), "lined" and occupancy (Q-163), and the districts (Q-164) | Worked into A.2.2 to A.2.6, A.4.1, A.4.4 and A.4.5 |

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
| L9 | No track or support in a door swing, egress route or exit sign, or reducing headroom on a path of travel | Confirmed. Headroom waits on joe-braun-FLOW's site measurements (D-600; D-536) |
| L10 | No track or support blocks sprinkler discharge or access to serviced ceiling equipment | Confirmed |
| L11 | Every turnout, station, hatch and fixing reachable from a stepladder on open floor | Confirmed; the north passing siding's turnouts over the desks fail it (P5-408, Q-194 PQ-405) |
| L12 | Rail at about 2.30 m; unloader and wall lift to be checked for it | Confirmed, amended by D-523. The rail height check waits on joe-braun-FLOW's site measurements (D-600) |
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

**Expansion (D-569).** L2 (D-501, D-522) is the rule that requires growth. None of the proposed rules L13 to L22 sets a numeric ceiling on track, turnouts, districts or stations; they set where and how added track may go. The rules that bear most on growth, in this report's reading: L11 (confirmed) keeps turnouts and fixings off the desks, which is why the north passing siding is in question (PQ-405, A.5.7); L19 allows no new wall opening beyond the two hatches and W2 (D-554 (2)), so a route into another room needs an amendment; L17 puts can-lifting stations in a coffer; L22 adds a catch for every length of track added over occupied floor (D-531, D-532). The proposed rules are kept as written; safety rules come before D-569.

#### A.3.4 Key design figures

| Figure | Value | Basis |
|---|---|---|
| Rail height, full layout | About 2.30 m; waits on joe-braun-FLOW's site measurements (D-600) | D-523; D-536 |
| Pickup height | About 1.06 m | #173 body step 6 (DBOD section 1) |
| Minimum radius | 22 in (559 mm) | D-541 (1) |
| Turnouts | Peco SL-E88 and SL-E89 Electrofrog, code 100, soldered joints with joiners | D-541 (4), (5) |
| Main length, full build-out | About 255 ft, plus about 35 ft of passing sidings | Study 6.3b |
| Main length, phase 1 | About 121 ft | Study 6.3c |
| Turnouts, full build-out and phase 1 | 14; 6 or 8 | D-554; Q-190 answered "Wait for stakeholder report" (D-568), open here under D-533 |
| Cans per trip | One | D-517 DR4 |
| Beer train | Loco 6313 only; 3176 not yet | D-517 DR9 |
| CSB1 output limit | MAX_CURRENT 2250 mA or less per output, so both outputs plus logic stay under the 5 A barrel jack | PA-2 |
| Can mass | About 0.37 to 0.39 kg | docs/fridge-research.md:74 (system-review.md:2790) |

#### A.3.5 Open questions on the basis of design

Short form, read as A.2.7. All four cards were answered "Wait for stakeholder report" (D-533 list); no answer since draft 2 changes them.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-169 (SAFETY) | Does L1 cover the chair zone of the window desk row and the private offices; is the wellness room on every lap or on routed runs only | L1: desks and their chairs both count, or desks only. Wellness room on every lap (C1), or on routed runs only when free (C2) | E.1.5, entry Q-169 | Yes: track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532) | Advice unchanged: L1 is a safety rule and comes before D-569; the chair zone's effect on revision 2's north straight is UNVERIFIED; C2 does not limit growth, in this report's reading (E.1.5) |
| Q-175 (SAFETY) | Confirm the combined route as a whole and its turnout count | Confirm the combined route; confirm 12 turnouts (the card's count, amending D-396). Applied to revision 2: confirm revision 2; 14 turnouts as drawn (D-554), or 12 if PQ-405 (b) is chosen (E.1.5) | E.1.5, entry Q-175 (the card's advice and its reading on revision 2) | Yes: the oval may run over desks on its straight, and the L22 catch is required over desks (D-531). The route as a whole and the count wait (D-531 (3)); D-554 has since set 14 as the maximum on revision 2 | Revision 2 is the maximum drawn (D-554 (3)); growth is added at the far ends of the CAN chain and the districts (P5-410). The 12 of PQ-405 (b) removes a passing place (A.5.7, item 1) |
| Q-173 question 10 (SAFETY) | Is there a hazardous materials survey covering the coffer finish, needed before any anchor into the coffer slab | Survey exists (say where); no survey: arrange one before any anchor | E.1.5, entry Q-173 question 10 | Yes: no structural engineer for this scope (question 11, D-546; sizing per study 4.6 with a written calculation reviewed by a second engineer, D-552); question 13 disregarded; question 15 not rated; the base-building sprinkler layout to be obtained through joe-braun-FLOW's site material (D-546) | No effect; the advice stands (E.1.5). It is a safety gate: every anchor, later track included, waits for the answer (D-546 (1)) |
| Q-178 part 6 (MAJOR) and part 7 = JQ-6 (MINOR, J-38; the card is MAJOR) | Which board reads each BD20; the frog relay rating | 6: the nearest turnout controller, or the hut 0 Mega. 7: a frog relay rated for the district short, or keep the G5V-1 (1 A); item J's options are JQ-6 (a) the G2R-1-E with a switching rule, or (b) a heavier relay | Part 6: E.1.2, entry Q-178 part 6. Part 7: E.1.3, entry Q-178 part 7 = JQ-6 | Yes: parts 1 to 5 decided (D-541). Part 6 is consistent with Q-163 PQ-115 (a), BD20s on the turnout Megas (D-587), and settled by it in substance (this report's reading); part 6 stays open until answered (E.1.2) | Part 6: supports the advice (D.2.1, option (c)). Part 7: no effect; the advice stands (E.1.3) |

### A.4 System overview

This chapter names every component of KITT, grouped as the hardware is grouped, with its status and what is still open. Tables A.4.3 (Appendix 1) and A.4.5 are written so they can be lifted into the train's O&M manual, one manual for the test oval and the full layout with layout-specific sections (D-564 (4); Ron's reading, E, "Owner to confirm"). The software is summarised in A.4.4; the codebase is described in full in Section B (D-564 (2)).

#### A.4.1 How the parts fit together

Figure A1 (fig/A1-system-overview.svg, shown in A.1.1) shows every component and every link type on one sheet, schematic and not to scale. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures) (every supply and fuse), review/physical-audit/data-links.svg (OUT OF DATE in part, see List of figures) (every data link with connector and voltage), review/physical-audit/isolation-domains.svg (where the electrical barriers are), review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) (the turnout node's pins) and review/physical-audit/csb1-pins.svg (OUT OF DATE in part, see List of figures) (the command station's spare pins).

The system has six layers. Each layer talks to the next only through the links named.

1. **Authority over the track.** The command station CSB1 runs EX-RAIL and sends DCC on its outputs. A booster CSB1 repeats that signal on more districts, fed by RailSync (D-440, D-412). Each output feeds one district bus, which feeds the rails through short feeders (P5-406; D-566). The Pi sets "lined" with the D-400 expiry; there is no route c, so runs through turnouts stay supervised until a Pi-independent source exists (D-587 PQ-103 (A)).
2. **Feedback from the track.** One BD20 per block reports occupancy (D-213), read by the turnout Megas and reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs (D-587 PQ-115 (a)). Each turnout node proves its points with two microswitches (D-395, D-567), checks its foul sensors (D-416), reads up to three RFID readers on its Serial1 to Serial3 (D-409; D-585 PQ-110 (a)) and reports on a CAN chain over Cat5e. The Pi listens to that chain through a listen-only gateway and never transmits on it (D-400). Each node takes its commands from DCC on its own district's bus, so a dead district gives it no command (D-412); a district counts live only on valid decoded DCC packets (D-589 PQ-116 (a)), and on a dead district every loco is e-stopped and that output powered off until EX-RAIL knows which loco is in which district (D-589 PQ-117 (b)). The node keeps the Peco over-centre spring and powers its servo only during a move (D-579 JQ-2 (a)).
3. **The Pi and its links.** The Raspberry Pi 5 (D-401) reaches the command station, the CAN gateway, the hut 0 Mega on the oval and BOS-1 over USB, each through its own USB isolator (D-267, D-327, D-400 (3), D-503). It reaches each Rev H station board through a USB-to-serial adapter to the board's isolated J5 connector (D-333, D-545). At full size the stations are 7.7 to 10.9 m from the enclosure by route, beyond one 5 m USB segment, so a station hub with an active repeater or a station bus is needed (PA-16; Q-184). Those distances wait on joe-braun-FLOW's site measurements (D-600).
4. **Delivery stations.** BOS-1, the fridge, the beer elevator, Glacier Station, the wall lift and two wellness room hatches, each on its own 24 V supply (5 V for BOS-1) with its own board (D-242, D-344).
5. **Power.** Mains through GFCI protection on the full layout (D-451) feeds the floating CSB1 supplies, the 12 V node supplies, the 24 V station supplies and the Pi's 27 W supply. No board takes power from the Pi (D-242).
6. **Stops.** The master e-stop drops track and station power; each station e-stop removes that station's motor power through a station relay into the Rev H J2 (motor supply) and J6 (STOP input); none runs through the Pi (D-509, PA-30). KITT LINK shows the e-stop states for indication only: station states from each Rev H's existing J6 input over J5, and a status contact on the master stop and on the track power stop (D-574 PQ-501 (a); status contact parts UNVERIFIED, HW-6). The D-506 cut-out keeps the loading siding dead while the elevator cart is off the bottom; it is decided, its relay and drive are not designed, and the elevator bottom switch cannot drive it (SA-47, L-67, PA-8). The latching track power stop and the Pi-alive expiry are decided (D-441) and not built.

The physical audit (system-review.md:1277, 64 parts, 123 links, 60 findings of which 13 SAFETY) found the Pi's isolated USB links, the CAN chain, the turnout node's pin count, the Rev H J5 pinout and the BOS-1 perfboard link physically possible as drawn, and found these not possible as drawn: no servo supply and a keep-alive switch that cannot switch the servo (PA-3; D-579 now needs the servo supply switched per move); eight unloader inputs on a five-input board (PA-28); the elevator bottom switch driving the D-506 relay (L-67); BOS-1 board v1, whose v1.1 design D-311 approved (PA-33); route c with the 8874 shield fitted (PA-25; route c is not used, D-587); USB at full-size distances on one segment (PA-16); a Pi on a 3 A supply and a bus-powered hub (PA-15); a USB-C lead from a Rev H controller to the Pi or a hub (PA-7); and the command station's district detectors, which have no 5 V supply (PA-26). It also found these unsafe as drawn, each needing a change before power: a stop that cuts the CSB1 DC input does not latch (PA-1); the booster can draw about 10 A through a 5 A jack (PA-2); cutting Rev H motor power removes holding torque (PA-4); the elevator firmware moves the cart at every power-up (PA-5); a Rev H J5 lead fits the motor connector J3 (PA-6); and break-beams read clear on a broken wire (PA-9) (system-review.md:1304-1310). Those items appear as NOT DEFINED or PROPOSED below, and the unsafe findings are treated in C.2.7 (power) and C.4 (fail-safes).

#### A.4.2 Status used in this register

| Status | Meaning |
|---|---|
| DECIDED | An owner decision (D-id) fixes the part or arrangement. It may still be unbought, unbuilt and unpowered. For software, the code is on main 01e24ed; that does not mean it is complete or safe to arm |
| PROPOSED | A review or design proposes it; an owner card is open or the item has not yet been put to the owner |
| NOT DEFINED | No part, design or method is chosen. Where a decision requires the item but names no part or method, the item is NOT DEFINED and the decision is given as its basis |

The 102 register items by status, from the rows of Appendix 1: 41 DECIDED, 23 PROPOSED, 38 NOT DEFINED. Figure A3 (fig/A3-status-map.svg) is drawn at draft 2's counts (39, 25, 38; OUT OF DATE in part, see List of figures); since then SA-29 (D-587) and SA-31 (D-585, D-584) are DECIDED, because the answer fixes the arrangement. SA-01 to SA-92 keep their first-draft numbers; SA-93 to SA-102 were added at the check so that every component in Figure A1 has a row, and sit in their groups. Where an owner answer since draft 2 chooses a method for a NOT DEFINED item (SA-07, SA-19, SA-36, SA-45), A.4.5 names the decision and the item stays NOT DEFINED until its part or design is chosen.

![Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22)](fig/A3-status-map.svg)

*Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22). File: fig/A3-status-map.svg.*

#### A.4.3 Component register

The full register is Appendix 1: 102 rows (SA-01 to SA-102), one per component or design item shown in Figure A1, grouped as in Figure A1, each with its status, the decision, finding or card the status rests on, and what is still open. Register entries whose growth limit is stated in a source have an "Expansion" note there; A.5.7 summarises those limits for the whole full-size design. The counts below are taken from the rows of Appendix 1.

| Group in Appendix 1 | DECIDED | PROPOSED | NOT DEFINED | Rows |
|---|---|---|---|---|
| Command and track power | 4 | 6 | 4 | 14 |
| Turnout nodes and other node boards | 11 | 4 | 2 | 17 |
| Detection and RFID | 5 | 0 | 4 | 9 |
| Stations and machines | 6 | 2 | 8 | 16 |
| Pi and its links | 4 | 2 | 4 | 10 |
| Enclosures | 1 | 3 | 1 | 5 |
| Power supplies | 0 | 1 | 6 | 7 |
| E-stops and stops | 4 | 2 | 4 | 10 |
| Software (state on main 01e24ed) | 6 | 3 | 5 | 14 |
| Total | 41 | 23 | 38 | 102 |

What the reader needs from the register (computed from the rows):

1. The NOT DEFINED items are concentrated in the power supplies (6 of 7 rows) and the stations and machines (8 of 16 rows). All 38 are listed in the body, with what must be defined, in A.4.5.
2. The open questions on the components are in A.4.6 (short form) and in the register E.1.
3. A DECIDED status means an owner decision fixes the part or arrangement; it may still be unbought, unbuilt and unpowered (A.4.2).

#### A.4.4 Software at a glance

The software runs in three places. The table gives, for each, the code on main and its safety role. The table was read at 01e24ed; main is now at 2c4fc6d after the Cirkitt and data merges listed below. Between the two, the KITT LINK files change only for Cirkitt: link_admin.py and link_monitor_gui.py show the Cirkitt tab in developer mode and refuse its file output in a remote session (#252), link_monitor.py changes the help text of `--cirkitt-preview`, and link_system.py adds two Cirkitt data fields (#242) (git diff 01e24ed 2c4fc6d), so the KITT LINK statements stand; whether the Cirkitt statements still hold at 2c4fc6d is UNVERIFIED (settled by reading Cirkitt on main against system-review.md:3643).

| Where it runs | What | Code on main 01e24ed | Safety role |
|---|---|---|---|
| Command station CSB1 (ESP32) | DCC-EX CommandStation firmware with KITT's EX-RAIL sketch: legs, routes, turnout commands, stop beams, timeouts, latch expiry, Pi-alive expiry | kitt/ex-csb1/myAutomation.ino, myConfig.h; candidate oval sketch kitt/layouts/oval-4x8/myAutomation.ino | The only authority for motion (D-001). Leg routes, the booster script and the D-441 expiry are not written (BDR:144-151; P5-110) |
| Raspberry Pi | KITT LINK (viewer, orders, users, Cirkitt tab, in developer mode only since #252, D-604), the port owners (supervised lap and drive, dispatcher, programming reader), the order queue, the occupancy engine, Cirkitt | services/pi_services/ (link_*.py, kitt_*.py, supervised_*.py, dispatcher.py, beer_orders.py, cirkitt_*.py); data in services/data/, never in git (D-005) | Decides when the next step may start; never a stop path (D-509; CLAUDE.md:75). There is no remote access to the Pi (D-544, D-553 (3)); a remote session, if one were opened, is view only (D-497; remote_session.py). One owner per serial port (D-002) |
| Boards | Hut 0 Mega (firmware/arduino/kitt_mega); elevator firmware written for Rev G and BOS-1 firmware (PR #189, open at 681375a), with no Rev H firmware; turnout node firmware (none); old drafts on main for the elevator, the fridge, an RFID reader and the dropped track lift (firmware/elevator_controller, fridge_controller, rfid_reader, lift_controller) | As listed | Each board must reach its own safe state when the Pi falls silent (D-545 (2)). No turnout node firmware exists. The old elevator and fridge drafts on main fail unsafe and the fridge draft names Wi-Fi (P5-42); the old track lift controller fails unsafe (D-435) and the track lift is dropped (D-524) |

KITT LINK on main is a read-only window with a front desk: it shows the CSB1 and hut 0 Mega traffic, the track plan, sensors, occupancy and the HALT latch; it places orders, keeps users, totals and backups, starts and stops the supervised lap and opens the Throttle window; it never opens a serial port (system-review.md:3636). It knows two links, the CSB1 and the hut 0 Mega, and cannot yet show the CAN gateway, the Rev H links, BOS-1, any lined latch, any district state or any e-stop (system-review.md:3638; P5-504, P5-506, P5-507). The owner decided the work before the test oval's first live run (D-574 PQ-503 (a)): the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56), none of them on main, plus the link registry, the latch display and the core Alarms tab; and KITT LINK shows e-stop states for indication only (PQ-501 (a); A.4.1 layer 6). The Throttle is not armed and no live run starts before that work lands (P5-503).

Cirkitt on main, as read at 01e24ed, reads the pre-fault single-CSB1 test track and cannot check any part of the decided test oval; its D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (system-review.md:3643; P5-511, P5-512). The open Cirkitt PR stack is managed under D-537. Since draft 2 the Cirkitt PRs of the D-537 approval order have merged (D-603), and #252, #246 and #247 after them, each at the head the owner approved, or for #246 Ron approved under D-605 (D-606): #243 S60 and #242 S58 (D-591); #248 C45 (D-595); #251, a Pi USB path shares the Pi ground, and #244 S59 (D-597); #250 S61, check thresholds as settings with the loose-side hard limits of Q-192 (a) and the ranges of D-557 (D-578; B.5.5) (D-603); #252 C49, the Cirkitt tab only in developer mode (D-574 PQ-504 (a)), with remote sessions refused Save, Export patch and Build Export (D-604); #246 C46 (D-607); #247 C52 (D-610). #92, #93 and #245 merged earlier (D-570, D-575); #93 (Cirkitt Designer LIVE panel, read only) merged from head 0a186a8 as c5683a6 after its round 2 fixed N1 (a stale current shown green) and N2 (a frozen view), with N2's GUI side UNVERIFIED at runtime (review/pr93-245-review-2026-12-22.md:59-60). Each merge was checked on GitHub, as its decision row records. S58, S59 and S61 add five CANNOT CHECK rows that name missing facts (system-review.md:3643). #249 (C48) conflicts with main and is being rebuilt as a new PR from main (D-607). The owner asked for as much Cirkitt work as possible (D-612): follow-up PRs for mains identification and an ERC voltage-domain check (from the #244 record), the C48 rebuild, the #94 Test panel rework, the #96, #98 and #120 salvage into two PRs, and the encoding fix for two link_admin tests that fail on Windows (D-604), each through review and approval under D-605 (the owner's for SAFETY and MAJOR) and Bassam II's queue (D-599); #127 (KITT LINK System tab) and #97 stay as D-537 set them. Merged after 2c4fc6d (listed, not re-read; B.5.4): #257, the SAFETY regulator heat and back-feed check (D-618); #266, docs (D-619); #260, the wiring data salvaged from #96 and #98 (D-620); #255, the C48 rebuild (D-621); #262, three small fixes (D-622); #258, SAFETY, R-12, the Mega's port from one by-id setting, the name UNVERIFIED until read on the new Pi (D-623); #259, the encoding fix (D-624). #96 and #98 are closed (D-617).

Signals: the CROR signals task (T-cror-signals, D-245) runs in a dedicated session from the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset (D-611): the CROR 400-series summary, one light configuration per signal location, the aspect logic (stale or unknown is Stop; D-228; route locking), aspects sent as DCC signal packets from the CSB1 to the turnout controller (D-320), then code and tests in small PRs. The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). Its PRs are open and in review: #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout). Ron XXI's review found the first Q1 premise wrong: the CROR has one-lamp short-mast forms of 431, 435 and 438, so the lamp count question is D-245's 27 lamps per turnout against D-396's 12, with each one-head signal needing an A plate. Q9 (SAFETY): D-581 (b) cannot be met with a signal on every turnout leg; the options are a second DCC-presence input per controller (UNVERIFIED) or EX-RAIL proving the far district from D-440's CSB1-side district detectors. The owner questions Q1 to Q12 are in #263 section 5.5 (E.3 item 17). It touches no power or hardware (D-215). The lamp driver (KQ-1) waits for this report (D-585), so the signal pins and drivers stay open; installation follows the layouts (D-611).

The repository layout, for orientation: services/ (Pi programs), kitt/ (command station sketch, layouts, locos, routes), firmware/ (board firmware), hardware/ (parts, wiring files, bills of materials, 3D models), docs/ (design and safety documents), tests/, webapp/ and deploy/. Section B explains each part, how they talk and how to run and test them.

#### A.4.5 Every component not yet defined (D-525)

The register items with status NOT DEFINED are listed here in one place, as D-525 asks. Where an owner answer since draft 2 chooses the method, the Basis column names it; the part or design is still to be chosen.

| # | SA | Component | Group | What must be defined | Basis |
|---|---|---|---|---|---|
| 1 | SA-04 | CSB1 DC supplies (floating) | Command and track power | Model, voltage (14 to 16 V advised) and rating not chosen | P-13; P5-19; PA-2 |
| 2 | SA-07 | Booster trip latch and restore | Command and track power | Nothing latches or reports a booster trip yet. Restore is chosen: the booster's own reset button, the script holding outputs off until then (bench check, else (a); A.2.4) | D-441; P5-110; Q-164 PQ-104 (b) (D-589) |
| 3 | SA-08 | District presence detectors (CSB1 side) | Command and track power | 6N137 per district required; no 5 V source; not on any BOM. A district counts live only on valid decoded DCC packets (PQ-116 (a)) | D-440; P-14; P5-32; D-589 |
| 4 | SA-09 | PROG changeover switch | Command and track power | Part, DC rating, break-before-make | P5-413; U-417 |
| 5 | SA-19 | Servo supply and keep-alive switch | Turnout nodes and other node boards | 2N7000 cannot switch the servo; no servo regulator chosen. JQ-2 (a): the Peco spring holds the blades and the servo supply is switched per move; the switching part and its pin are UNVERIFIED (D-527 check before the build) | PA-3; J-1, J-5; Q-187 JQ-2 (a) (D-579) |
| 6 | SA-20 | Brown-out protection | Turnout nodes and other node boards | Method not chosen | J-2; JQ-3 on Q-187 (card open) |
| 7 | SA-32 | Full-size readers and reader nodes | Detection and RFID | Count 5 to 20 in phase 1; board and position | PQ-112 on Q-167 (D-547); JQ-10 |
| 8 | SA-34 | Stop-beam path to a CSB1 input | Detection and RFID | 6 to 8 inputs against about 5 free pins (to recompute after D-587, A.2.6 item 1); no isolation | P5-301; BC-301; PQ-305 on Q-193 (Wait, D-583) |
| 9 | SA-35 | Block lights 2 to 4 data at full size | Detection and RFID | Pi cannot send on the CAN chain (D-400 (2)) | P5-420; PQ-408 on Q-195 (Wait, D-582) |
| 10 | SA-36 | Car-present check at the elevator top | Detection and RFID | Input only with the JP3 change or another board. PQ-303 (a): a hardwired in-place check and a catch; parts UNVERIFIED | P5-302; BC-304; Q-193 PQ-303 (a) (D-583) |
| 11 | SA-38 | BOS-1 board v1 (design approved, D-311) | Stations and machines | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 |
| 12 | SA-43 | Glacier Station second board | Stations and machines | 8 inputs needed on a 5-input board; tower holds one | PA-28; BC-310; P5-309 |
| 13 | SA-45 | Wall lift hold and hand-clear sensor | Stations and machines | Brake or self-locking stage; S6 fails clear. PQ-304 (a): D-482 detect and release, with a hold that cannot trap a hand; parts UNVERIFIED | P5-303; Q-193 PQ-304 (a) (D-583); I-15 |
| 14 | SA-46 | Wellness room hatches 1 and 2 | Stations and machines | Command path, power-loss state, board. Positions wait on joe-braun-FLOW's site measurements (D-600) | D-502 (R-wall-hatch); P-47 |
| 15 | SA-47 | Loading cut-out relay and its drive (D-506) | Stations and machines | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) | D-506; P-48, L-67, L-94, PA-8; BC-306 |
| 16 | SA-49 | Can retention on the car | Stations and machines | Not designed | P5-302 |
| 17 | SA-50 | L22 derailment catch | Stations and machines | Required over desks, kitchen island, lounge, pool table; design open | D-531, D-532; study rule L22 |
| 18 | SA-56 | Full-size machine links (H2 or station bus) | Pi and its links | Stations 7.7 to 10.9 m from E1; waits on joe-braun-FLOW's site measurements (D-600) | PA-16; PAQ-6 on Q-184 |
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
9. Node 12 V supplies, count and position (SA-18; Q-187 JQ-1, Q-195 PQ-406).
10. Huts sized for the item J node (SA-26; P5-412), bought after all phases (D-246).
11. The NEMA 17 motors on hand: model, rated current and coil pairing unknown (P-38).
12. The reversing district's equipment, if the bench race fails and a separate auto-reverser board is needed (SA-06; U-404).
13. Status contacts on the master stop and the track power stop for KITT LINK's e-stop indication (D-574 PQ-501 (a); HW-6, UNVERIFIED).
14. The Pi keyboard's USB run to the pickup at full size, within USB limits or with a powered extension, never wireless (D-574 PQ-306 (a); UNVERIFIED; waits on joe-braun-FLOW's site measurements, D-600).

**Expansion (D-569).** Where the size of a part not yet chosen sets the growth headroom (hub H1 ports, the number and position of node supplies, the master relay's DC contacts, the enclosure's space and heat allowance), the limit is in the register note of that item (A.4.3, Appendix 1) and in A.5.7. Choosing these parts with spare capacity is the expansion-friendly form; none of them is priced in the sources read.

#### A.4.6 Open questions on the components

Short form, read as A.2.7. The first draft's note on PQ-111 and PQ-110 (the card's first advice against the current advice) is kept in the entries named. Only the parts still open are listed; the parts answered since draft 2 follow the table.

| Card | Question | Options (short) | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-162 PQ-118 (SAFETY) | Wired keyboard and mouse at the Pi, Pi Bluetooth off | (a) wired, Bluetooth off (about $20 to $30 CAD); or (b) a wireless set | E.1.6, entry Q-162 (PQ-118) | Yes: Wi-Fi client only, no SSH (D-544); radios off on every layout board, no screen sharing and no network listener on the Pi (D-553 (1), (3), (4)). At full size the keyboard also confirms unloading (D-574 PQ-306 (a); A.2.2 step 10) | No effect; the advice stands (E.1.6) |
| Q-164 PQ-111 (MAJOR) | Where RailSync comes from | As Q-183 PAQ-2 | D.2.3 (entry in E.1.1 points there) | Yes: answered "Wait for stakeholder report" (D-589); PQ-104 (b), PQ-116 (a), PQ-117 (b) and PQ-123 (a) chosen on the same card | Supports PAQ-2 (b) on the oval; at full size grow by an added CSB1 booster per two districts, not PAQ-2 (b) (D.2.3) |
| Q-165 KQ-1 (SAFETY card) | Lamp driver on each turnout Mega (item K) | Keep the TBD62083APG, or a MAX7219 or MAX7221 | E.1.3, entry Q-165 (PQ-108, PQ-121, KQ-1) | Yes: answered "Wait for stakeholder report" (D-585); PQ-108 (a), PQ-110 (a) and PQ-121 (a) chosen. The CROR signals task leaves pins and drivers open until KQ-1 (D-611) | No effect; the advice stands (E.1.3) |
| Q-167 PQ-112 (MAJOR) | Full-layout readers: reader controllers on CAN, or readers on the nearest turnout node | (a) reader nodes on CAN; (b) nearest turnout node | D.2.6 (entry in E.1.3 points there) | Yes: RFID bench lot first (D-547), widened by D-584 (JQ-11 (a)); PQ-114 after Phase 5 | Supports the advice (D.2.6) |
| Q-180 (SAFETY, urgent) | Rev H J5 and J3 are the same connector part (PA-6) | (a) change J5 if the order can still change; (b) keep the boards and control the leads; (c) as (b) plus the station hub behind one more isolator | E.1.4, entry Q-180 (PAQ-7) | No (D-551). No Rev H order is recorded (finances.md F-9) | Advice unchanged (E.1.4); (c) adds a hub tier against the five-tier limit (U-18, UNVERIFIED) |
| Q-181 (SAFETY) | How the track power stop latches; as drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1) | (a) latching relay with a DC contact in each CSB1 J201 lead, manual reset, VBUS-open USB lead, KITT firmware build with no retry after overload; (b) as (a) with stock firmware; (c) cut the rail feeds instead | C.3.1 (PAQ-1, system-review.md:1800; entry in E.1.1 points there) | No | Advice unchanged; a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| Q-183 (MAJOR; JQ-18 SAFETY) | RailSync source, turnout readers, Mega or Nano, per turnout or per pair | PAQ-2, PAQ-3, PAQ-4; JQ-17, JQ-18 | PAQ-2: D.2.3; PAQ-3: D.2.6; PAQ-4 = JQ-17 and JQ-18: E.1.3, entry Q-183 (PAQ-4) = JQ-17, and JQ-18 | Yes: PAQ-3 (oval readers) is settled in substance by Q-165 PQ-110 (a) (D-585; this report's reading, not confirmed by the owner, D.2.6); the full-size readers are Q-167 PQ-112. D-539 asks for the Nano against Mega evaluation and one controller per turnout against one per pair, each with its D-527 check; item J's JQ-17 and JQ-18, with costs and the Nano R4's UNVERIFIED libraries, are in E.1.3 (system-review.md:2534-2550). D-408 stays the working assumption | Advice unchanged: the Mega leaves 15 to 19 pins spare per node and the Nano R4 none (E.1.3) |
| Q-184 (MAJOR) | Full-size machine links and the cable route into the wellness room | Links (a) hub H2 and repeater, (b) enclosure in the pool table room (E2), (c) station bus, (d) enclosure in the arrival area (E3); wellness (a) through the hatch frames, (b) a sealed sleeve, (c) no device inside | Links (PAQ-6): D.2.7; wellness (PAQ-8): E.1.4, entry Q-184 (PAQ-6, PAQ-8) | No. Link lengths wait on joe-braun-FLOW's site measurements (D-600) | Advice unchanged; D-569 adds a provision: keep the raceway route along the track for the station bus (study section 8 item 7, study:761; A.5.7, item 4) |
| Q-187 JQ-1, JQ-3 (SAFETY, card open) | Turnout node supply and brown-out | Per part | JQ-1: C.3.2; JQ-3: E.1.3, entry Q-187 (JQ-1, JQ-2, JQ-3) | Yes: JQ-2 (a), as Ron advised (D-579); JQ-1 and JQ-3 not picked, so the card stays open for them (handoff/ron.md:125) | Advice unchanged: on the oval growth favours JQ-1 (b) or (c) over (a) (C.3.2); JQ-3 is per node |
| Q-189 JQ-14, JQ-15, JQ-16 (MAJOR) | CAN cable pinout, CAN link spec, isolated CAN supply | Per part | JQ-14: D.2.4; JQ-15: D.2.5; JQ-16: E.1.3, entry Q-189 (JQ-11 to JQ-16) | Yes: answered "Wait for stakeholder report" (D-584); JQ-11 (a) and JQ-13 (a) as Ron advised, JQ-12 (b) against Ron's advice (a) | JQ-15: the node id field uses six straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), sized in D.2.5 from the CAN length-limited node count, for 17 to 22 nodes plus growth; the six Mega pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn. The chain is extended only at its far end (D.2.4; P5-410) |

Answered since draft 2 (no longer open): Q-163 PQ-103 (A) and PQ-115 (a), as Ron advised; Q-163 fully answered (D-587, decisions.md:384). Q-164 PQ-104 (b), PQ-116 (a), PQ-117 (b), PQ-123 (a), as Ron advised (D-589, decisions.md:386); PQ-123 (a) confirms D-567 JQ-8 (a). Q-165 PQ-108 (a), PQ-110 (a), PQ-121 (a), as Ron advised (D-585, decisions.md:382); PQ-110 (a) limits a node to three readers and no other serial device, its Serial1 to Serial3 pins are UNVERIFIED free until mega-node-pinmap is redrawn, and the TBD62083 pull-down check stays open until its datasheet is read. Q-166 PQ-120 (b), as Ron advised, so Q-166 is fully answered (PQ-109 D-548, PQ-119 D-555, PQ-120 D-581); the signal heads are physical model signals beside the track, driven by the turnout node, which people obey and trains do not (Q-166 card, updated 07:57 UTC (00:57 Vancouver, UTC-7)), in answer to the owner's question (D-555); the fuller answer in elaborations/Q-166 was not read for this section (UNVERIFIED); fallback (a) comes back as a new card where a gap cannot be placed so; each new full-size district boundary is placed against its heads the same way (D-581, decisions.md:378). Q-187 JQ-2 (a) (D-579). Q-189 JQ-11 (a), JQ-12 (b) against Ron's advice (a), and JQ-13 (a) (D-584, decisions.md:381; Ron's notes on JQ-12 (b) in E.1.3).

Q-170 (screen and enclosure positions), Q-190, Q-194 and Q-195 are in A.5.8. Q-193 and Q-196 are in A.2.7. Q-192 (SAFETY, Cirkitt check settings) was answered (a) (D-578) and #250 has merged (D-603); it is set out in B.5.5. The power and communication options are set out with their pros, cons and effects in C.3 (power) and D.2 (communications). The only card still open on the dashboard is SAFETY Q-187, for JQ-1 and JQ-3 (handoff/ron.md:125). Every card and part answered "Wait for stakeholder report" is shown as an open question with its partial answers in the short-form tables of this section, in the register E.1 and in the one-line summary E.2 (D-526, D-533); the scope of D-580 (Q-196) is also open (A.2.4).

### A.5 The full-size layout and the build order

#### A.5.1 The route

The study's working drawing is the combined route, revision 2 (review/full-size-layout-study-2026-12-22.md section 6.3b; D-528). The owner has not confirmed the route as a whole (D-531 (3); Q-175, A.3.5); D-554 settled the reversing section, the W2 opening, the 14-turnout maximum and the kitchen and wellness room part first. No full-size wiring, reversing hardware or turnout placement is fixed until this report's answers (D-577). The route joins the inner loop of candidate C2, the wellness room route and the pool table room stations to an oval drawn like the owner's sketch:

- a north straight running east to the east wall, over the south desk row of the workstation pods between grids 2 and 5, which the owner allows on the straight section with the L22 catch (D-531);
- an east leg about 1.4 ft inside the east wall, with the loading and unloading sidings on its room side in the pool table room;
- a south leg west through a new opening in the kitchen wall W2 (accepted, D-554 (2)) to the arrival leg, and an inner west leg on the kitchen side of W2;
- the arrival leg, the sketch's south straight and a U-turn at the west end;
- the wellness room route, which leaves the north straight, passes through hatch 1 and the wellness room and hatch 2, and joins the east leg. Its junction faces westbound, so the route is a reversing section with an auto-reverser (D-554 (1)).

About 255 ft of main, about 35 ft of passing sidings, and 14 turnouts at maximum build-out: six junctions (T-A, T-W, T-L, T-E, T-S, T-J), two for the loading siding, two for the unloading siding and four for two passing sidings (study 6.3b). Figure: review/full-size-layout-study/fig8-combined.svg. The study's other candidates (S, the sketch shifted off the desks; C1; C2; C3) stay in the study as options for this report, compared in study section 6.4a. The lengths are from the preliminary floor plan (D-519) and wait on joe-braun-FLOW's site measurements (D-600).

The stations stand in the pool table room: loading (fridge and elevator) on the east leg, and unloading (Glacier Station, the #173 wall lift, the pickup and BOS-1) beside it. With the main about 1.4 ft from the east wall, the stations stand on the room side of their sidings or reach across the main; the station designs (#172, #173) set which (study 6.3b; P5-309). Station and hatch positions wait on joe-braun-FLOW's site measurements (D-600).

#### A.5.2 What changes from the test oval

| Item | Test oval | Phase 1 (kitchen and wellness room) | Full build-out |
|---|---|---|---|
| Main track | 4 ft by 8 ft oval | About 121 ft | About 255 ft, plus about 35 ft of passing sidings |
| Turnouts | 4 | 6, or 8 with T-W and T-S laid (Q-190, open) | 14 maximum |
| Reversing sections | None | 1 (wellness route) | 1 |
| Power districts | 3 plus PROG | 3 (PD-1, PD-2, PD-3) | 5 |
| CSB1 boards | 2 | 2, the oval's two, moved after the oval's tests pass (D-582 PQ-407 (b)) | 3 |
| Blocks and BD20 | 6 | 10 | 20 |
| RFID readers | 12 | 5 to 20 | 10 to 40 |
| CAN nodes in all | 4 | 8 to 11; the oval's 4 node Megas move under PQ-407 (b) (D-582) | 17 to 22 |
| CAN chain, installed | 5 to 7 m | About 28 m | About 64 to 71 m |
| 12 V node load, worst case | About 58.7 W | About 99 to 133 W | About 221 to 247 W |
| E-stops | None required (A.1.2) | ES1 to ES5 and the master | ES1 to ES7 or more and the master |
| GFCI | Not required before first power | Required | Required |
| Pi to machines | Within about 2 m | 7.7 to 10.9 m by route | Same |
| Supervision | One person | One person for any testing (D-580), within reach of a hardwired e-stop, announced live tests (A.2.4) | Same |

Source: system-review.md:3051-3074 (step 4, "What changes from the test oval"), with its bases, and the decisions named. The full-size lengths and distances wait on joe-braun-FLOW's site measurements (D-600).

#### A.5.3 Phase 1 first

The owner set the kitchen and wellness room part as the first build and 14 turnouts as the maximum (D-554 (3), decisions.md:351). Phase 1 is the inner loop (about 76 ft) and the wellness route (about 46 ft), about 121 ft of main, with the loading and unloading sidings, both stations, both hatches and ES1 to ES5 with the master e-stop. No track passes over desks in phase 1 (study 6.3c). Figure: review/full-size-layout-study/fig9-phase1.svg (draws case (a), 6 turnouts, of the open Q-190 only; see List of figures); phase 1 wiring with the reversing section: review/phase5-steps-3-5/step4-phase1-wiring.svg.

Open question, Q-190 (MAJOR): lay 6 turnouts or 8 in phase 1.

- (a) 6 turnouts: T-L, T-E and the four station siding turnouts. T-W and T-S, where the later main joins the inner loop, are added later by cutting into soldered track. With 6, three phase 1 BD20s have no reading node and a monitor node M-PD1 is needed (system-review.md:3152).
- (b) 8 turnouts: T-W and T-S laid now, held fixed in one position with the frog isolated and dead until each has its own node (D-387), so they cannot be thrown and cannot feed a short. Adds two turnouts now; their nodes can wait.
- Ron's advice: (b), because cutting two turnouts into a laid, soldered loop later is more work and more risk than laying them now. The full entry is E.1.5, entry Q-190.
- **Expansion (D-569).** Supports the advice: under (b) T-W and T-S are already in the track, so growth starts from the ends without lifting the soldered loop; under (a) M-PD1 costs about $94.66 CAD (system-review.md:3268) and T-W and T-S are cut in when stage A or B starts (E.1.5; questions.md:20).
- State: answered "Wait for stakeholder report", confirmed at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568, decisions.md:365), so an open question here under D-533. The owner's earlier row for (b) at 20:14:24 UTC (13:14 Vancouver, UTC-7) is superseded and shown only as a partial lean to (b). Phase 5 step 4 keeps both cases.

The order of the later stages is not recorded: stage A (north straight west of T-W, T-A, the north passing siding, the U-turn) and stage B (the arrival leg, the W2 opening, T-J, the south straight and the south passing siding). Stage B depends on the W2 opening, settled at the design stage (D-554 (2); system-review.md:3076-3084).

#### A.5.4 Power districts

The test oval's arrangement scales to five power districts, each gapped in both rails, each fed by one unbranched 14 AWG bus with every DCC tap at its far end (D-412; P5-403). This is a first-pass proposal from Phase 5 step 4 (system-review.md:3086-3109); no full-size wiring is fixed until this report's answers (D-577). Figure: review/phase5-steps-3-5/step4-districts-and-buses.svg.

| District | CSB1 output | Extent | Phase |
|---|---|---|---|
| PD-1 | Booster 1, output A | Inner loop except the station segment | 1 |
| PD-2 | Command station, output B, in MAIN_AUTO (reverses itself) | Wellness route between gaps G1 and G2, about 34 ft | 1 |
| PD-3 | Booster 1, output B | East leg station segment, both station sidings, the D-506 cut-out | 1 |
| PD-4 | Booster 2, output A | North straight west of T-W, T-A, north passing siding, U-turn | A |
| PD-5 | Booster 2, output B | Arrival leg, south straight, south passing siding, south leg west of T-S | B |
| RailSync | Command station, output A (never auto-reversing) | Feed to every booster inside the enclosure | 1 |

Points from step 4 that bear on the whole plan:

1. Every turnout is on a booster output. Under J-7 no turnout block is powered in a booster district until the booster trip is latched, reported and restored (P5-110), because the DRV8874 retries a frog short every 2 ms. The P5-110 fix is a gate before any turnout block is powered (P5-406). D-567 (JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7)), confirmed by Q-164 PQ-123 (a) (D-589), puts the test oval's turnout blocks on the command station's main district. At full size this can be followed for at most one district (PD-1 or PD-3 on the command station, and only with PAQ-2 (b) at the P5-127 cost); every other turnout stays on a booster output behind the P5-110 gate (system-review.md:3037, :3108). The owner is asked to accept this departure or choose another district plan (A.5.8).
2. A CSB1 output can reverse its own polarity in CommandStation-EX 5.6.6 (MAIN_AUTO), but the whole output inverts, the firmware boots that output as PROG, and the reversal must beat the neighbouring district's 5 ms trip. A bench gate comes before any train enters the wellness route (P5-401, P5-402; Q-194 PQ-401, answered "Wait for stakeholder report", D-577).
3. The reversing section has no turnout node, so nothing proves PD-2 live; a dead PD-2 reads clear with a train standing in a hatch opening. A monitor node at the far end of its unbranched bus is proposed (P5-403; Q-194 PQ-403, Wait, D-577).
4. The section is about 34 ft (10.4 m) between gaps. No train length is recorded, so whether every train fits is UNVERIFIED (P5-404); the position of gap G1 under the north duct band is UNVERIFIED (U-422) and waits on joe-braun-FLOW's site measurements (D-600).
5. Phase 1 uses all four outputs of two CSB1 boards; full build-out uses all six of three. Growth beyond that (D-501) needs a fourth CSB1 or an 8874 shield (P5-406; Q-195 PQ-402, Wait, D-582).
6. Cable lengths fit every bus except USB to the stations: CAN about 28 m in phase 1 and 64 to 71 m at full build-out against 168 m or more allowed; district buses 12 to 31 m on 14 AWG; USB to the stations 7.7 to 10.9 m against one 5 m segment (system-review.md:3200-3218; Q-184). The cable runs at full size wait on joe-braun-FLOW's site measurements (D-600).

**Expansion (D-569).** Growth does not change the plan. Spare outputs, added district buses and monitor nodes, the 41 m coin-test margin, track current (UNVERIFIED) and the 5 A rule for the BD20 are set out once, in A.5.7.

#### A.5.5 Build order

Proposed by Phase 5 step 4 within D-554 (system-review.md:3240-3252), with the owner's answers since:

1. Gates before anything is ordered for the full layout: this report and the owner's answers on it (D-550; no full-size wiring, reversing hardware or turnout placement fixed before them, D-577); joe-braun-FLOW's site measurements (D-600) and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish answered before any hanger is drilled (D-546 (1)); the written calculation for hangers, bracing and station frames per study 4.6, reviewed by a second engineer (D-552); the test oval's bench checks and first power-on under D-451 (D-395); Q-190; the P5-110 fix designed; the boot-mode and mode-lock change in the KITT build (P5-401); the RFID bench lot (D-547, widened by D-584). Because the oval's boards move to phase 1 after its tests pass (D-582 PQ-407 (b)), the firmware gates and later bench tests (for example the D-216 watchdog test and the P5-110 booster trip fix) are done on the oval before the move, or need a bench board then (Ron's note on D-582).
2. Phase 1 structure: hangers and shelves for the inner loop and the wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor, both hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 moved from the test oval (D-582) with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and the station relays (D-509, D-518, PA-30), and the status contacts for KITT LINK's e-stop indication (D-574 PQ-501 (a)).
4. Phase 1 track: the inner loop with T-W and T-S laid fixed and dead (Ron's advice on Q-190, which is open under D-568; with 6 turnouts they are cut in at stage A or B, and M-PD1 is added in step 5); the PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20s; unpowered meter checks per turnout, then the laid Electrofrogs modified (J-3, J-26; D-567 JQ-7 (a)). The turnout blocks are on booster outputs, a departure from D-567 JQ-8 (a) to be accepted by the owner (A.5.4 point 1). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes (the oval's 4 node Megas among them, D-582) and M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; temporary boxes as on the oval (D-456) until huts are allowed (D-246).
6. Phase 1 commissioning, with one person for any testing within reach of a hardwired e-stop (D-580; A.2.4) and e-stop access: the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back after a VBUS-open reboot (U-419); coin test per block; bus break test per district; shared booster supply test; the reversal bench gate with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after Q-194 PQ-405; booster 2 added here if stage A comes first (system-review.md:3250).
8. Stage B (PD-5, the W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

The first-pass bill of quantities for phase 1 and full build-out is at system-review.md:3254-3297. Nothing is to be bought from it (D-215, D-246). Under PQ-407 (b) it is less 2 CSB1 and 4 nodes (E.1.1). Approved purchases are recorded in finances.md when the owner approves them (D-596).

**Expansion (D-569).** The order is unchanged by D-569. Growth beyond D-554 follows step 9 as further stages (the sources give none after stage B, system-review.md:3242-3252); the enclosure in step 3 is sized for it (A.5.7), the CAN chain is extended only at its far end with the terminator moved to the new last node (P5-410), and huts follow the final layout (D-246).

#### A.5.6 What joe-braun-FLOW's site material must settle

joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and this report then (D-600, decisions.md:397). Every item in the table below waits on joe-braun-FLOW's site measurements (D-600), and headroom is evaluated after them, with no height fixed before then (D-536). Step 4 marks the items that depend on them PENDING SITE (system-review.md:3027). The site sheet is review/full-size-layout-study/site-visit-sheet.pdf (items M1 to M15 and P1 to P14), with the list in study section 10.

| Must settle | Site items | What waits on it |
|---|---|---|
| Heights: beam and duct band soffits, coffer ceiling, rail at about 2.30 m, hatch 1 under the grid 8 beam (220 mm needed) | M1 to M7, M14; study item 19 | Rail height; hatch 1 fit (PA-35); hut height; gap G1 under or beside the north duct band; the south straight against the south duct band; the #173 check for 2.30 m; headroom (D-536) |
| Structure: beam positions against walls W1 and W2, coffers lined or open, coffer finish (photograph only), north windows and the grid 8 pier | M1 to M3, M8, P6, P11 | Hanger points, so hut, node and feeder positions; the D-552 calculation inputs |
| Sprinkler heads in every bay and under both duct bands; the base-building sprinkler drawing | M15, P4, P5; D-546 | Track, hanger and hut positions (L14); duct band crossings; cable raceway route |
| Walls: demising wall and corridor wall construction, door DE01 | M9, M10, P7, P8 | Station frames; ES1, ES2, ES4 mounting; enclosure option E2 |
| Floor: walkerduct covers in the station area | P12 | Station frame anchors |
| Routes and lengths: overall dimensions, a video along the planned track, the west wall doors and dampers | M11, M12, P1 to P3, P10, P14 | Every length in the bus table and the bill of quantities; station and hatch positions; the Pi keyboard's USB run to the pickup (D-574 PQ-306 (a)); the PQ-405 scale drawing (U-425) |
| Exit signs, emergency lights, pendants, existing conduit | M13, P9, P13 | Raceway route; L9 checks at T-J and the arrival leg |

What the site material cannot settle (system-review.md:3313-3317):

1. The receptacles. The new receptacles are on drawing E3.0 only; the KITT circuit's breaker, whether any receptacle is GFCI, and any receptacle at the enclosure come from the panel schedule and the electrician (P5-419).
2. The cable route into the wellness room, which is a design item (PAQ-8, Q-184).
3. The hazardous materials question on the sprayed coffer finish. The site sheet asks for photographs only and says not to touch, scrape or drill it (items M3 and P11). No hanger is drilled into a coffer or beam before it is answered (Q-173 question 10).

#### A.5.7 Flexibility for future expansion (D-569)

D-569 (owner, about 20:43 UTC (13:43 Vancouver, UTC-7), decisions.md:366) asks that the report's proposals and recommendations emphasise flexibility for future expansion of the full-size layout. Ron's reading (E, "Owner to confirm"): every proposal and recommendation, and Ron's advice on each open card, is checked for how easily the full layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)): spare outputs and inputs, bus length and node count headroom, supply margin, enclosure space, routes that extend at the far end, and options that do not lock in a ceiling. Safety rules and D-527 come first: an option that relaxes a safety rule, or whose connections are not shown physically possible, is not advised for the sake of growth.

Each item in this section has an "Expansion (D-569)" line or column, as do B.9, C.3, D.2 and E.1. This chapter is the one summary of the headroom of the whole full-size design and the one list of where D-569 changes the advice. Lengths and positions in the table are from the preliminary floor plan and wait on joe-braun-FLOW's site measurements (D-600).

**Headroom of the full-size design at the 14-turnout build-out**

| Item | At full build-out (D-554) | Headroom beyond D-554 | What keeps growth open, and its cost | Source |
|---|---|---|---|---|
| CSB1 outputs and boosters | All six outputs of three CSB1 used: RailSync and PD-2 on the command station, PD-1, PD-3, PD-4 and PD-5 on two boosters; phase 1 uses all four outputs of two boards, the oval's two moved after its tests (D-582) | None spare. D-501 growth needs a fourth CSB1 or an 8874 shield (PQ-402, Wait, D-582). Effect of PQ-407 (b): item 2 below | Under PQ-402 (a): a fourth CSB1 with its own floating supply (not chosen) and master relay contact, about $164 to $190 CAD per board before tax, duty and shipping (system-review.md:3541-3554; D-384: $380.85 CAD for two). Under (b): 8874 shields, four districts per board, about $57.70 CAD each (Q-164 card); header access, jack rating and BOOST on tracks C and D UNVERIFIED. Under (c): the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407). Details in C.3.4. Every added booster district inherits P5-110 until it is fixed | system-review.md:3102, :3463-3477; P5-406; C.3.4 |
| Command station outputs | A is the RailSync feed (never auto-reversing); B feeds PD-2 in MAIN_AUTO; the programming track needs a changeover | None spare | A second reversing section needs a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED); the PROG changeover switch is not chosen (P5-413) | P5-401; P5-413 |
| Track current | MAX_CURRENT 2250 mA or less per output, both outputs plus logic under the 5 A jack | D-501 growth on the 255 ft route is not estimated; measured draw per loco is still required (UNVERIFIED) | Size districts from measured draw; keep every output at 5 A or less so the BD20 keeps 4 turns (P5-407) | PA-2; system-review.md:3103 |
| CSB1 header inputs | About 5 free without the 8874 shield, none with it, against 6 to 8 wanted on the oval for stop beams and holds; 3.3 V logic, no isolation designed. The count of about 5 assumed route c's two pins; D-587 uses no route c and no CSB1 inputs for BD20s, so about 7 (computed: about ten less the three district detector pins; the count of about ten is UNVERIFIED, U-301) | None for growth. Each added district needs one more CSB1-side detector input under D-440 (D.2.12) | Relay cut-outs (PQ-305 (b), Wait, D-583) need no pin; an I2C expander on an isolated input board adds inputs without header pins (U-302, UNVERIFIED) (D.2.8); not priced | BC-301, P5-301; D.2.8; D.3.6; D-587 |
| District buses | Five unbranched 14 AWG runs of 12 to 31 m from E1, taps at the far end | Wide coin-test margin: a 41 m single run (0.68 ohm) still passes at 4.5 A; rail resistance UNVERIFIED | Each added district is one more unbranched run from a terminal block, with its taps at its own far end (D-412, P5-403); a district with no turnout node needs a monitor node (PQ-403) | system-review.md:3104, :3208; P5-406 |
| CAN chain | About 64 to 71 m installed for 17 to 22 nodes (about 28 m for 8 to 11 nodes in phase 1) | 168 to 198 m allowed at full build-out (300 m less 6 m per node); each added node uses 6 m of allowance plus its run | Extend only at the far end; the E1 breakout and terminator stay fixed and the far terminator moves to the new last node at each stage (P5-410); bit timing and any count beyond 22 to be confirmed on the bench at the installed length (L-117) | system-review.md:3206; P5-410; E.1.3 |
| Node ids on CAN | Six straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), the value computed in D.2.5 from the CAN length-limited node count (about 30 to 32 nodes at the build-out's spacing, about 38 at most; computed in D.2.5); J-6 as drawn has four on A8 to A11 | Six straps cover 17 to 22 nodes now plus growth to the length limit (D-569) | Under JQ-15 (Wait, D-584) the link spec reserves six strap pins per node and an id range for monitor and reader nodes (D.2.5). The six Mega pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn; the item J pin map uses 49 of the 68 Mega pins. Cost: two more pins per node than J-6 and the strap parts, not priced | D.2.5; J-6; E.1.3 |
| Turnout, monitor and reader nodes | 14 turnout nodes, 3 to 8 monitor and reader nodes | The Mega leaves 15 to 19 pins spare per node; the Nano R4 none; one controller per turnout adds turnouts one box at a time. The oval's 4 nodes move to phase 1 (D-582; item 2) | Each added turnout node about $237.64 CAD before item J's additions; each monitor or reader node about $94.66 CAD (Mega design) | system-review.md:3267-3268; E.1.3 |
| 12 V node supplies | 7 GST60A12 (8 to 9 with hut fans) for 17 to 22 nodes, about 221 to 247 W worst case; phase 1: 4 supplies (5 with hut fans) for 8 to 11 nodes | Two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m, so each added pair of nodes needs a supply and a zone run | Under PQ-406 (a) (Wait, D-582) each added supply goes in the enclosure (space and heat, SA-65); under (b) it needs a receptacle near the new node group, which D-542 keeps out of the fit-out for now. GST60A12 price not read (system-review.md:2593) | system-review.md:3043, :3186, :3188; P5-409; C.3.3 |
| GFCI leakage | The GST supplies alone may leak about 2.6 to 3.4 mA (UNVERIFIED) | Against a Class A trip of about 4 to 6 mA (UNVERIFIED); each added supply adds leakage | A 120 V leakage register and a further GFCI device when it calls for one (Q-129 (c)); a plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (system-review.md:226) | P5-415; C.3.5 |
| Control enclosure | Pi and its supply, isolators, hub H1, gateway, three CSB1 with supplies, master relay, TB-1 to TB-5, RailSync pairs, PROG changeover, the node supplies under PQ-406 (a), GFCI devices, a UPS if chosen | Not designed: space, heat, ventilation and front access are open (SA-62, SA-65); position open (Q-170, Wait) | Space and a heat allowance for more boosters, supplies and isolators than the build-out's; not sized or priced (UNVERIFIED) | system-review.md:3236; C.3.3; E.1.5 (Q-170) |
| Rev H station boards | 7 of the 10 approved used by the chain (elevator, fridge, unloader 2, wall lift, hatches 2) | 3 boards left (computed), if the order of 10 is placed as approved; no order is recorded (finances.md F-9) and the order is not confirmed by riley316 | Each added board needs a hub port, a J5 adapter, its own 24 V supply and e-stop contacts on its station relay | BC-310; D-530 |
| Pi USB and hub H1 | 9 to 12 USB devices on four Pi ports; H1 takes 7 to 10 devices with 7 Rev H boards | Set by the H1 port count, model not chosen | A self-powered hub of 7 ports or more is required (PA-15); one with spare ports keeps growth open; not priced | PA-15; U-318 |
| Machine links and BOS units | Stations 7.7 to 10.9 m from E1, beyond one 5 m USB segment | USB through H2 and repeaters is bounded by hub ports and tiers (five-tier limit, U-18, UNVERIFIED); each BOS unit on USB needs its own isolator (about $51 CAD, D-503) | The station bus (PAQ-6 (c)) takes more stations and BOS units on one cable with one barrier at the Pi (D.2.7); the study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761); not priced | D.2.7; PA-16; D-501 (2), (3) |
| Detection and readers | 20 BD20, read by the turnout Megas (D-587); 10 to 40 readers | BD20 at 4 turns only on 5 A or smaller outputs; three readers per Mega on Serial1 to Serial3, no other serial device (D-585) | Reader nodes on CAN at the chain's far end (PQ-112 (a), Wait); districts kept on 5 A outputs | P5-407; D.2.6; system-review.md:3042 |
| Block lights | 20 fixtures, 100 LEDs | Under PQ-408 (a) (Wait, D-582) DCC traffic beyond 20 blocks is not computed (UNVERIFIED) | The accessory address plan reserves addresses for added blocks; no cost | D.2.9; system-review.md:3273 |
| E-stops and the master relay | ES1 to ES7 or more and the master; loop about 56 m of cable; master opens one DC contact per CSB1 (three); a status contact on the master and the track power stop for KITT LINK's indication (D-574) | Route e-stops within reach of any point (L5); one contact per added CSB1 | A master relay or contactor with a spare DC pole (C.3.1), not chosen or priced; under PQ-404 (a) node supplies add nothing to the master (C.3.6). Each added Rev H station reports its e-stop over its own J5 link with no new hardware (D-574 PQ-501 (a); E.1.6) | L-93; P5-414; C.3.1; C.3.6 |
| Route, far-end extension and stages | Revision 2: about 255 ft of main, about 35 ft of passing sidings, 14 turnouts, the maximum drawn (D-554 (3)); stage order A and B not recorded | L2 requires room for more trains, track, lifts and BOS stations (D-501 (2), D-522) | Extend at the far ends: the CAN chain from its last node (T-S in phase 1; T-A if stage B is built first, T-J if stage A is built first, system-review.md:3207), district buses as new runs; booster 2 added at stage A if it comes first (system-review.md:3250); a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); the north passing siding under PQ-405, below. No turnout placement is fixed until this report's answers (D-577) | D-554; study 6.3b; P5-410 |
| Huts | One per turnout controller, bought after all phases | Count follows the final layout; the PR #122 hut is not sized for the D-408 node (fit UNVERIFIED) | Size the hut from the node drawing (P5-412); buy after all phases (D-246) | D-246, D-250; P5-412 |
| KITT LINK | Knows two links today (the CSB1 and the hut 0 Mega) | A fixed list in code would need a code change per added station | A link registry read from data, decided before the test oval's first live run (D-574 PQ-503 (a)), so added Rev H stations and BOS units need a data change (B.9); cost not estimated | system-review.md:3638; B.9 |

**Where D-569 changes the advice**

1. **Q-194 PQ-405, the north passing siding's turnouts over the desks (SAFETY; answered "Wait for stakeholder report", D-577, which keeps this note in the report).** D-569 names this case. The advice changes in order: the U-425 scale drawing first (geometry UNVERIFIED); (a), both turnouts on open floor with the moved U-turn clear of pod 1 (D-531 (1)), which keeps the passing place; (b), delete the siding, only if (a) does not fit; (c) not advised, because it relaxes L11, a safety rule. Under D-527, (a) is not put as workable until the drawing shows it fits; its inputs wait on joe-braun-FLOW's site measurements (D-600). Cost of keeping the siding against (b): two Peco turnouts (price not in the record) and two nodes, about $475.28 CAD (computed, system-review.md:3267); under (a) also the redrawn U-turn and PD-4 block plan (not costed) (system-review.md:3510-3524). Full entry: E.1.5, entry Q-194 (PQ-405).
2. **Q-195 PQ-402, the booster scheme (MAJOR; answered "Wait for stakeholder report", D-582).** The recommended option is unchanged: (a) CSB1 boosters, with the P5-110 fix as a gate, the growth path that is possible with stated changes under D-527; (b) is cheaper per district only if its UNVERIFIED points pass a bench check, and (c) fails the 4-turn BD20 rule (C.3.4). D-569 adds a provision: the master relay with a spare DC pole and an enclosure with space and a supply position for a fourth CSB1 within 0.5 m RailSync reach of CS A, with sixth and seventh terminal block positions (C.3.4). Cost: a fourth CSB1 about $164 to $190 CAD before tax, duty and shipping (PQ-407; D-384); the relay, the supply and the enclosure space are not chosen or priced (C.3.1, C.3.4). Beside it, the expansion effect of PQ-407 (b), chosen against Ron's advice (a) (D-582): the oval's two CSB1 and four node Megas become phase 1's, so fewer spare boards are kept for growth, and no bench remains for firmware changes and bench gates once they move unless a bench board is kept; no new CSB1 boards are bought for phase 1 by that answer (Ron's notes on D-582; E.1.1).
3. **Q-195 PQ-406, where the node supplies sit (MAJOR; answered "Wait for stakeholder report", D-582).** The recommended option is unchanged: (a) for phase 1, (b) revisited for PD-4 and PD-5 once receptacles can change (C.3.3). D-569 adds a provision: enclosure space, a heat allowance and GFCI leakage margin (Q-129) for more node supplies than the 7 to 9 of the build-out (C.3.3), and, when receptacle changes are next possible (Q-172; D-542 keeps them out of the fit-out for now), the layout study's Phase II receptacles (FS:746, :756-757, including the K receptacle near the west end of the open band), which keeps (b) open for the far end. Cost not estimated: the GST60A12 price was not read (system-review.md:2593) and the enclosure is not designed.
4. **Q-184 PAQ-6, full-size machine links (MAJOR; "Wait for stakeholder report").** The recommended option is unchanged: decide the enclosure first, links (a) for the first runs and (c) as the long-term path (D.2.7, E.1.4). D-569 adds a provision: keep the raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761), so that (c) can take added stations and BOS units. Cost not estimated.
5. **Q-189 JQ-15, the CAN turnout link spec (MAJOR; answered "Wait for stakeholder report", D-584).** The choice (a) is unchanged; D-569 adds a requirement: six node id straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), the value computed in D.2.5 from the CAN length-limited node count, covering 17 to 22 nodes now plus growth, with an id range for monitor and reader nodes (D.2.5). Cost: two Mega pins per node more than J-6's four and the strap parts, not priced; the six pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn.
6. **Q-195 PQ-408, block light data (MAJOR; answered "Wait for stakeholder report", D-582).** The choice (a) is unchanged; D-569 adds a requirement: the accessory address plan reserves addresses for added blocks (D.2.9). No cost.
7. **The JQ-8 departure at full size (no card yet, A.5.8).** No advice was given and none is given here. D-569 result: growth favours (a) or (c) over (b). Under (b) command station output A feeds both RailSync and PD-1 (or PD-3), so a short in that district drops every booster district after 100 ms (P5-127; system-review.md:3106); in this report's reading, the number of districts so dropped rises with each booster added.

Every other proposal and piece of advice in this section was checked and is unchanged by D-569; the reason is in its own line.

#### A.5.8 Open questions on the full-size layout

Short form, read as A.2.7.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-190 (MAJOR) | Phase 1: 6 turnouts or 8 | (a) 6; (b) 8 with T-W and T-S fixed and dead | E.1.5, entry Q-190 (narrative in A.5.3) | Answered "Wait for stakeholder report" (D-568), so an open question here (D-533). The owner's earlier row for (b) at 20:14 UTC (13:14 Vancouver, UTC-7) is superseded and shown only as a partial lean to (b) | Supports the advice (A.5.3) |
| Q-194 PQ-401 (SAFETY) | How the wellness route reverses | (a) command station output B in MAIN_AUTO, bench-gated; (b) a booster output in BOOST_AUTO; (c) a separate auto-reverser board | E.1.1, entry Q-194 (PQ-401) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged; a second reversing section would need a booster output or a separate board (E.1.1, UNVERIFIED). Safety keeps (a) first: under (b) PD-2 trips are invisible to EX-RAIL and booster trips are not yet latched (P5-110) |
| Q-194 PQ-403 (SAFETY) | Proving the wellness district live | (a) monitor node on CAN at the far end of one unbranched bus; (b) a detector at the command station; (c) both | E.1.1, entry Q-194 (PQ-403) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged; each added district without a turnout node needs its own monitor node, about 5.2 W and about $94.66 CAD (E.1.1; system-review.md:3268); (b) uses CSB1 header pins, none free with the 8874 shield (PA-25) |
| Q-194 PQ-404 (SAFETY) | Does the master e-stop also drop the 12 V node supplies | (a) nodes stay powered; (b) nodes off too | C.3.6 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged (C.3.6) |
| Q-194 PQ-405 (SAFETY) | The north passing siding's turnouts over the desks (L11) | (a) move them to open floor (geometry UNVERIFIED); (b) delete the siding; (c) keep them and amend L11 | E.1.5, entry Q-194 (PQ-405) | Answered "Wait for stakeholder report" (D-577); the report keeps the D-569 note (D-577) | D-569 changes the order of the advice (A.5.7, item 1) |
| Q-195 PQ-402 (MAJOR) | Boosters at full size | (a) CSB1 boards, one per two districts; (b) 8874 shields on booster CSB1s; (c) a commercial booster above 5 A | C.3.4 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-582); PQ-407 (b) chosen on the same card | Option unchanged; provision for a fourth CSB1, and the effect of PQ-407 (b) (A.5.7, item 2) |
| Q-195 PQ-406 (MAJOR) | Where the 12 V node supplies sit | (a) central at the enclosure with 14 AWG zone runs; (b) at receptacles near node groups | C.3.3 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-582) | Option unchanged; provision for more supplies (A.5.7, item 3) |
| Q-195 PQ-408 (MAJOR) | Block lights 2 to 4 at full size | (a) DCC accessory commands decoded by each node; (b) light controllers on USB; (c) the Pi transmits on CAN for lights only; (d) lights 1 and 5 only | D.2.9 (entry in E.1.2 points there) | Answered "Wait for stakeholder report" (D-582) | Option unchanged; reserved addresses (A.5.7, item 6) |
| Q-170 (MAJOR) | KITT LINK screen and control enclosure positions | Screen T1 to T4; enclosure E1 to E3 (study 6.7) | E.1.5, entry Q-170 | Yes: two more locations each and the effects were asked for (D-543); they are in study 6.7. Positions wait on joe-braun-FLOW's site measurements (D-600) | Advice unchanged: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7). Enclosure space for growth is not sized (UNVERIFIED, E.1.5) |
| Q-184 (MAJOR) | Full-size machine links; cable route into the wellness room | See A.4.6 | D.2.7 (links) and E.1.4, entry Q-184 (wellness); short form in A.4.6 | No | A.5.7, item 4 |
| No card yet (raised by this report) | D-567 JQ-8 (a), confirmed by PQ-123 (a) (D-589), puts turnout blocks on the command station's main district; the full-size plan can follow it for at most one district | (a) accept the departure: turnouts on booster outputs behind the P5-110 gate; (b) move PD-1 or PD-3 to the command station with PAQ-2 (b), at the P5-127 cost, the rest on boosters; (c) another district plan | None given yet; this table is the only place the item is set out | No | Growth favours (a) or (c) over (b): under (b) a short in the district on output A drops every booster district (P5-127), more of them as boosters are added (A.5.7, item 7) |

Answered since draft 2: Q-195 PQ-407 (b), move the test oval's boards to phase 1 after the oval's tests pass, against Ron's advice (a) (D-582, decisions.md:379); its effect is in A.5.5 step 1 and A.5.7, item 2. Q-169, Q-173 and Q-175 (route scope, building questions, the combined route) are in A.3.5.
## B. The software: KITT LINK, Cirkitt and the KITT codebase (D-564)

**Basis.** `main` at `2c4fc6d`, the merge of PR #247 at 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7; D-610). The code was read for draft 2 at `01e24ed`, the merge of PR #92 at 20:46:39 UTC 2026-12-22 (13:46 Vancouver, UTC-7; D-570), from a read-only copy of the tree. For draft 3 the eleven merges since then (#245 and #93, D-575; #243 and #242, D-591; #248, D-595; #251 and #244, D-597; #250, D-603; #252, D-604; #246, D-607; #247, D-610) were read as the diff `01e24ed..2c4fc6d` with `git show` and `git diff`, read only. They change the Cirkitt modules, their tests and documents, `link_admin.py`, `link_monitor_gui.py`, `link_system.py`, `table_routing.py`, the help text of one `link_monitor.py` flag, `docs/link-monitor.md`, the wiring README, and the wiring, inventory and CSB1 part data files (#245); no other file this section cites. File references are `path:line` at `01e24ed` unless marked "at `2c4fc6d`"; B.10 item 17 lists the cited lines that have moved. Phase 5 step 5 ran its checks on the earlier `main`, `8f52c19` (08:29 UTC (01:29 Vancouver, UTC-7); D-562); #92 added `cirkitt_dcc.py` and its tests and changed only Cirkitt's scope view, its tab and two documents, so step 5's results still describe the checks on `01e24ed` (`system-review.md:3807`). PR states are from the decision rows (each checked on GitHub by Ron at the time) and the review records under `review/` on the coordination branch. Decisions read to D-612 (coordination branch at `5611ae6`), and D-613 to D-624 for draft 3.1 (at `7759a92`). The seven merges after `2c4fc6d` (#257, D-618; #266, D-619; #260, D-620; #255, D-621; #262, D-622; #258, D-623; #259, D-624; `main` at `86dc1b7` after the last, 02:44:47 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7)) are listed in B.5.4 from their decision rows and were not re-read; `main` at `2c4fc6d` stays the basis of every code statement in this section. Phase 5 step 5, "KITT LINK as the tool" (`system-review.md:3618-4075`), is the main source for KITT LINK and Cirkitt; its findings are P5-501 to P5-514. Nothing was run on a Pi and nothing was powered: the power ban stands (D-215 as amended by D-451). Code was read, not run, except where a run is cited.

**Who this is for.** Mechanical and electrical engineers who can read code but have not worked on industry software (D-564). Each software term is defined where the text needs it and once in the glossary at the end of this report.

**Future expansion (D-569).** The owner asked that every proposal and every piece of Ron's advice be checked for how easily the full-size layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)); safety rules and D-527 come first (D-569). Each option table and piece of advice in this section has an "Expansion (D-569)" line; where growth changes nothing, the line is a short phrase. For the software, growth means the number of blocks, turnouts, districts, nodes and Pi links the code assumes, the id ranges it accepts, and whether the layout is described by data or by code; the limits found on `main` are in one table at the end of B.8. This reading of D-569 is Ron's (see "Owner to confirm" in Section E).

**Use in the O&M manual.** D-564 asks for parts of this section to be reusable in the train's operation and maintenance (O&M) manual, one manual for the test oval and the full-size layout (Ron's reading; see "Owner to confirm" in Section E). Each chapter below is marked:
- **O&M: shared** for text that applies to both layouts as written;
- **O&M: shared, update at full size** for text that is true today for the test oval and needs a full-size section later;
- **Report only** for status, PRs and open questions, which go out of date.

The repository already has a test oval O&M folder, `docs/om/` (products, installation, commissioning, maintenance, full layout, the 2026-12-15 incident; `docs/om/README.md:1-21`). The software chapters here would sit beside those pages. Its full-layout notes describe "a loop of about 100 ft" (`docs/om/README.md:4-5`), which predates D-523 (about 237 ft of main); they need updating when the shared O&M is written.

### B.1 The software in brief

**O&M: shared.**

1. KITT's software is one Git repository, `Kokanee-Integrated-Transport-Team/KITT`. Its branch `main` is the version to be installed on the replacement Pi (approved, D-401, not yet in service); the Pi used before the fault was lost (`CLAUDE.md:110-112`). Most of it is Python that runs on a Raspberry Pi 5; two sketches run on boards: the EX-RAIL sketch on the EX-CSB1 command station and the `kitt_mega` sketch on the hut 0 Arduino Mega (B.2).
2. The EX-CSB1 is the only authority for track power and train motion (D-001; `CLAUDE.md:18-21`). Pi programs decide whether an action is allowed and send commands through one program per serial port. Nothing on the Pi is a stop for people: every stop that protects people must work with the Pi off (D-509; `CLAUDE.md:75`). None of those stops is built yet (B.3.4).
3. KITT LINK is the program the operator looks at. On `main` it is a window that shows what the boards say, places beer orders, keeps users and totals, and starts and stops the supervised lap. It never opens a serial port, and it is labelled "NOT A SAFETY DEVICE" (`services/pi_services/link_monitor.py:70`). Every remote session is view only (D-497) (B.4).
4. Cirkitt is the wiring design and check tool inside KITT LINK (developer mode only, D-217, since #252 merged, D-604) and on the command line. Its results are advice only (D-229). Its wiring data still describe the pre-fault single-CSB1 test track, so it cannot check the decided test oval (P5-511) or the physical connection checks of D-527 (P5-512) (B.5).
5. Every change to `main` goes through a PR, automatic tests, Ron's review, an approval of the exact commit (the owner's, or Ron's for a PR that is not SAFETY or MAJOR and touches no `CLAUDE.md`, power, hardware actions or GitHub settings, D-605), and a merge queue that tests the change against the newest `main` (B.6). The latest change, PR #247, merged this way at 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610).
6. Several programs that operation depends on are not built: the nine Phase 2 KITT LINK safety fixes (P5-503), the link registry (P5-506), the latch display (P5-507) and the core Alarms tab (P5-133), which must be on `main` before the test oval's first live run (D-574 PQ-503 (a)); the e-stop indication (D-574 PQ-501 (a)); turnout-aware occupancy (D-567 JQ-5 (a)); the operator's written day and the last-known snapshot (P5-505); the CAN reader, the machine link owners and the standing CSB1 writer (B.8).

### B.2 Map of the repository

**O&M: shared** (the folder roles); **Report only** (the counts).

Figure B1 shows the repository's top folders.

![Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs](fig/B1-repository-map.svg)

*Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs. File: fig/B1-repository-map.svg.* The top folders are the same at `2c4fc6d`.

A repository is a folder tree under version control: every change is recorded as a commit with an author, a time and a message, and can be traced and reversed. A branch is a named line of commits. `main` is the branch that is to be installed on the replacement Pi. Ron's records live on a separate branch, `coordination`, which shares no history with `main` and is never merged into it (`CLAUDE.md`, "Working alongside other sessions").

| Folder on `main` | What it contains | Where it runs | O&M use |
|---|---|---|---|
| `services/pi_services/` | Every Pi program: KITT LINK (22 `link_*.py` modules, including `link_monitor.py` and `link_monitor_gui.py`; `kitt_admin.py`, `remote_session.py`); the serial port owners and runs (`dccex_serial.py`, `mega_feed.py`, `supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py`, `lap_scheduler.py`, `prog_reader.py`); occupancy and planning, all dry run (`occupancy.py`, `link_occupancy.py`, `right_of_way.py`, `dispatcher.py`, `dispatch_map.py`, `table_routing.py`); the Throttle window, dry run (`throttle_gui.py`, `throttle_modes.py`, `throttle_auth.py`, `admin_token.py`); orders and records (`beer_orders.py`, `kitt_users.py`, `kitt_backup.py`, `kitt_mute.py`, `kitt_inventory.py`); light logic (`block_lights.py`, `beer_signal.py`, `power_lamp.py`, `pi_temp_bar.py`, `epicac.py`); Cirkitt (18 `cirkitt_*.py` modules at `2c4fc6d`; 17 at `01e24ed`, before #93 added `cirkitt_live.py`); scaffolds (`train_orchestrator.py`, `sensor_gateway.py`, `loadcell_monitor.py`, `display_dashboard.py`) | Raspberry Pi, Python 3.11, standard library only (`CLAUDE.md`, "Code rules") | Program list and start-up |
| `services/orders/`, `services/utils/`, `services/dispatch/` | An order service scaffold (SQLite); `kitt_time.py` (every recorded time in UTC, D-358); MQTT topic names; an example dispatch map | Pi | Time convention |
| `kitt/` | `ex-csb1/myAutomation.ino` and `myConfig.h`, the EX-RAIL sketch for the command station; `layouts/oval-4x8/` (test oval plan, `map.toml`, `diagram.toml`, `occupancy.toml`, signals, and a candidate sketch that is not flashed, `kitt/layouts/oval-4x8/myAutomation.ino:1-5`); loco roster; routes | The sketch runs on the EX-CSB1; the rest is configuration read on the Pi | Layout data, flashing record |
| `firmware/` | `arduino/kitt_mega/kitt_mega.ino`, the hut 0 Mega sketch (BD20 `OCC` lines, RFID `TAG` lines, track power lamp, Pi temperature bar; `firmware/arduino/kitt_mega/README.md:1-12`); bench sketches; older one-job sketches; `elevator_controller`, `fridge_controller`, `lift_controller`, `rfid_reader`, which are MicroPython placeholders in `.ino` files (`firmware/elevator_controller/elevator_controller.ino:1-5`) | Microcontroller boards | Firmware register |
| `hardware/` | `wiring/kitt-system.toml` (the one system model: devices, power and logic links), `wiring/test-track.toml` (wiring level), `wiring/inventory.toml` (every device and its stage); `parts/` (19 part files with pins, pin types and voltage limits); `bom/parts.csv` | Data, read by KITT LINK's System tab and by Cirkitt | Wiring record, parts list |
| `tests/` | 63 `test_*.py` files with 2,192 `def test_` lines at `2c4fc6d` (62 files and 1,954 lines at `01e24ed`; 61 and 1,941 at `8f52c19`); `integration/sim_train_run.py` | Any PC and GitHub CI; never real hardware (`CLAUDE.md`, "Code rules") | How to check an installation |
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

A more detailed view of KITT LINK's parts is on the coordination branch: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` (OUT OF DATE in part, see List of figures).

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
- The kernel names `ttyUSB0` and `ttyACM0` can swap on a replug, and both CSB1 boards share one USB id. D-545 requires a fixed name under `/dev/kitt` for every KITT USB device and an identity check before the first write. The udev rules on `main` are examples only (`deploy/udev/99-kitt-devices.rules:8`). Not built. After `2c4fc6d`, #258 (R-12, D-623) takes the Mega's port from one `/dev/serial/by-id` setting with no `ttyACM0` fallback; the by-id name is UNVERIFIED until read on the new Pi (B.5.4).
- Between runs no program has the CSB1 port, so a CSB1 restart, a power change or a short is not seen (`docs/link-monitor.md:1146-1147`). The standing CSB1 writer that D-441 and D-400 need would change this (P5-103).

**Expansion (D-569):** no effect; the advice stands (one owner per port and fixed names apply per device and set no count). Each added Rev H station or BOS-1 on USB needs its own adapter with a serial number (D-545 (1)), its own owner program (P5-102) and a hub port. PA-15 counts 9 to 12 USB devices for the Pi's four ports, which needs a self-powered hub of 7 or more ports (`system-review.md:1656`); the USB reach at full size is in B.5.6. The owner's open question whether BOS-1 can link by CAN or a Cat cable instead of USB (D-501 (3)) bears on this headroom and is not answered.

#### B.3.4 Where the safety logic lives, and where it must not

**O&M: shared.**

The design puts each protection as close to the hazard as possible. The Pi may refuse an action; it never acts as the stop.

| Protection | Must live in | Must not live in | State on `main` | Basis |
|---|---|---|---|---|
| Master e-stop: drops track and station power | Hardwired circuit | The Pi or KITT LINK | Drafted only as one stop in a CSB1 12 V lead, which does not latch as drawn | D-509; PA-1; Q-181 open |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | Hardwired, each removing its station's motor power; contact also read on Rev H J6 | The Pi | Not designed | D-509, D-518; PA-30 |
| Latching track power stop | Hardware, proven on the bench before the first live run | The Pi | Not built | D-441; PA-1 |
| District latch-off after a trip; power back only on a person's command, given at the booster's own reset button with the booster script holding its outputs off until then (a bench check must show the booster does so, otherwise PQ-104 (a)); a dead district e-stops every loco and powers off that output, until EX-RAIL knows which loco is in which district | CSB1 and boosters | The Pi | Not built; booster districts cannot latch or report | D-441; D-589 (PQ-104 (b), PQ-117 (b)); P5-3, P5-110 |
| Pi-alive expiry and lined latch expiry (the Pi sets "lined" with the D-400 expiry, D-587 PQ-103 (A)); an expiring "block clear" latch per block, set by the Pi from BD20 reports on CAN, so that with the Pi offline every block counts occupied (D-587 PQ-115 (a)) | EX-RAIL on the CSB1 | The Pi alone | Not built; needs one standing CSB1 writer | D-441, D-400, D-587; P5-103 |
| Turnout node keep-alive (node goes passive, points on the spring); the Peco over-centre spring is kept and the servo is powered only during a move | Each turnout node | The Pi | Not built; switch part not buildable as drawn; the servo supply switching part and its pin are UNVERIFIED (D-579) | D-397, D-408, D-579; J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom | Hardware, fail-safe | The Pi | Not built | D-506; P5-13, PA-8 |
| Machine passive safe states | Each machine, proven with power removed | The Pi | Not built | D-540; PA-4, PA-5 |
| Never enter an occupied or unknown block | Occupancy logic, with unknown counted as occupied | Guesswork: "Occupancy is never guessed" | Built in `occupancy.py` and `link_occupancy.py`, inside the KITT LINK viewer process (P5-509) | D-001, D-310 |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Occupancy logic, fed by node reports | Guesswork | Not built; needs node reports (CAN reader, P5-115) and turnouts in the layout model (P5-507) | D-567 JQ-5 (a) |
| Remote sessions cannot move anything | `kitt_admin.may_output` before every output path | | Built (#236, D-512); the Cirkitt tab's Save and Export ask it too (#252, D-604) | D-497, D-495 |
| Live laps and drives refused until their conditions are met | `lap_scheduler.live_run_refusal`, before any port opens | | Built | D-302, D-323 |
| Test oval today | A hand on the track power cut, under the owner's acceptance of 2026-12-11 | | The only stop independent of the Pi | `CLAUDE.md:66-70`; `docs/supervised-drive.md:232`; P5-4 |

The rules that follow for KITT LINK (Phase 5 step 5, from D-509 and `CLAUDE.md:75`):
1. No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK.
2. Any stop state KITT LINK shows comes from a contact read by a board that already has a Pi link, and is an indication only (PQ-501 (a), D-574).
3. KITT LINK's software stops (STOP LAP, the Throttle window's STOP and EMERGENCY STOP) are labelled as software stops and never presented as the e-stop (P5-514).
4. The occupancy engine moves out of the viewer into its own service (P5-107, P5-509).

**Expansion (D-569):** no effect; the four rules stand (each applies per stop or per station and sets no count). Each added station brings its own hardwired e-stop removing its motor power (D-509, D-518) and, on a Rev H, a contact read on J6 that rule 2 can show. The occupancy engine reads its detectors and readers from `occupancy.toml` in the layout folder, checked against that folder's blocks and turnouts (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`; default folder `kitt/layouts/oval-4x8`, `occupancy.py:1527-1528`), so more blocks are a data change once it moves to its own service.

`CLAUDE.md:56-57`, `docs/SAFETY.md:63` and `CONTRIBUTING.md:18` still say the test track needs no e-stop. Ron's reading is that D-441 and D-509 apply on the test oval and supersede that wording; the owner confirms it by approving the wording PR at its head (P5-502; `system-review.md:3831`). The `CONTRIBUTING.md` line ("an emergency stop is not required") was found in this section's work and is not in P5-502's list. For the full layout `CLAUDE.md:56` still asks for "two people and e-stop access" (F3); D-580 changes the rule to one person for any testing, by a wording PR that can join P5-502's (B.9, Q-196).

**Expansion (D-569):** no effect; the reading stands (the wording decides whether a stop independent of the Pi is required, not what can be added).

### B.4 KITT LINK

**O&M: shared, update at full size** (B.4.1 to B.4.3); **Report only** (B.4.4).

KITT LINK is the program the operator uses at the Pi's screen and keyboard. Its version scheme is `vERA.MAJOR`; a new era starts whenever KITT LINK or its tools newly send commands, and Ron sets every number (`CLAUDE.md`, "Versions and desktop icons"). It starts from the desktop icon, which runs the `run-main` worktree (a second checkout of `main` kept for KITT LINK), not the Pi's main checkout.

#### B.4.1 Tabs: what each does and what it can cause

Twelve tabs are defined (`services/pi_services/link_admin.py:35-39`, the same at `2c4fc6d`). The table is Phase 5 step 5's, shortened and brought to `2c4fc6d`.

| Tab or function | What it shows or does | What it can cause | Gate | State on `main` |
|---|---|---|---|---|
| Monitor | Track plan, blocks, turnouts, sensors, the CSB1 and Mega link panes | Nothing | None | Built |
| Sensors, System, Wiring (draft) | Sensor readings; the system drawing from `kitt-system.toml` | Nothing | None | Built. System draws the pre-fault single-CSB1 model, with the e-stop as a placeholder ("what it cuts: ?") (`kitt-system.toml:73-85`, unchanged at `2c4fc6d`) |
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
| Cirkitt Designer | Wiring design and checks (B.5) | Draft edits saved on the Pi and exported as a patch; build lists exported | Developer mode (D-217); Save draft, Export patch and Build Export refused outside developer mode and in a remote session (D-497) | Built: #252 (C49), merged as `c9b945f` (D-604). The page is built the first time developer mode is on (`link_admin.py:45`, `:56-83` at `2c4fc6d`); `--cirkitt-preview` is accepted and ignored |
| Alarms | Planned: every link, trip, latch and e-stop source | Nothing | Planned | Design only (`docs/kitt-link-alarms.md`); six owner questions on no card. The core tab is required before the first live run (D-574 PQ-503 (a)); e-stop states are to be shown as an indication only (D-574 PQ-501 (a), P5-504) |
| Last-known snapshot (D-258) | Planned | Nothing | Planned | Not built (P5-505) |
| Station debug modes (D-504) | Planned | Relax one station's interlocks | Planned | Not built |
| Throttle panels (D-223, D-295) | Planned: one-word intents (up, down, stop, finish, estop) to the drive | The drive moves a train within its caps | Planned | Design only, PR #130 open; predates D-295, D-358, D-441, D-497, D-504, D-509 and D-545 (P5-514) |

#### B.4.2 Modes

| Mode | How it is entered | What it adds | Ends |
|---|---|---|---|
| Normal | KITT LINK starts | The view tabs, Orders, Console, MUTE, Throttle window | |
| Admin | `admin` on the Console tab, then the Pi password, checked by the Pi's own `sudo` through PAM; KITT stores no password (`CLAUDE.md`, "Private data") | Users & totals, Roster, HALT acknowledge, checked by eye | After 15 min with no activity (`kitt_admin.py:62`) |
| Developer | `dev`, then the Pi password (`docs/permission-modes.md`, owner answer 5) | Test & routes and the Cirkitt Designer tab (D-217; #252, D-604) | After 10 min idle or 60 min in all (`kitt_admin.py:63-64`), or with admin mode; the Cirkitt tab is hidden again when developer mode ends |
| Debug (`CLAUDE.md:49-50`) | Only from admin mode. On `main` this is "throttle debug" in the dry-run Throttle window, opened from KITT LINK in admin mode with a typed CONFIRM (`throttle_modes.py:14-18`, `:110-112`). Station debug modes (D-504) are planned, not built | May relax software interlocks; never the e-stop, the stop sequence or power-off on a fault, and never entry into a block known to be occupied (`throttle_modes.py:110-111`); always logged (`CLAUDE.md:49-50`; whether every throttle debug action is logged on `main` is UNVERIFIED) | With admin mode (`kitt_admin.py:230`), or after 15 min idle (`throttle_modes.py:49`) |
| Remote (any of the above) | Detected: SSH, mosh, tmux, screen, or a running screen-sharing server (`remote_session.py:1-10`) | Nothing: view only in every mode, the Cirkitt tab's Save and Export included. Every stop still works | When the session is no longer remote |

No mode widens an approval: the transport allowlists and the approved drive limits change only through their own design and PR (D-255; `CLAUDE.md`, "No mode widens an approval"). Developer switches X13 (drive into an occupied block by hand) and X14 (throw points without the IR foul check by hand) are allowed in narrow form (D-241) but are not built; until they are, the Throttle window refuses both in every mode (`CLAUDE.md`, "Never enter an occupied block").

The remote check fails closed: if the program cannot read its own process entry, the session counts as remote (`remote_session.py:8-10`). With no SSH (D-544 (2)) and no screen-sharing server (D-553 (3)), every KITT LINK screen is wired to the Pi by HDMI and its keyboard by USB (step 5, HW-7).

#### B.4.3 What KITT LINK can and cannot cause

It can:
- place a beer order (Orders tab, Console), locally only;
- start the supervised lap in developer mode, locally only; the live lap is refused in code (`lap_scheduler.py:677-678`);
- stop every running supervised lap (STOP LAP), in every mode, remote included (D-495);
- send MUTE, change loco priorities, acknowledge the HALT, mark a block clear by eye, restore a backup, all locally and with the mode's gate;
- save Cirkitt drafts and export patches and build lists, in developer mode and locally only (D-217, D-497);
- write the occupancy report that the Throttle window uses for block protection.

It cannot:
- open a serial port, send a DCC command, or move a train, a turnout or a servo (`CLAUDE.md:22-24`; `link_monitor.py:70`);
- act on anything from a remote session (D-497);
- show whether any e-stop, the track power stop, a district latch or an expiry has acted (P5-504); PQ-501 (a) decides that it will show the e-stop states as an indication only (D-574), and the latch display is required before the first live run (D-574 PQ-503 (a));
- show the CAN gateway, the Rev H links or BOS-1: it knows two links, `csb1` and `rfid` (`link_monitor.py:63`; P5-506); the link registry is required before the first live run (D-574 PQ-503 (a)).

Where the operator relies on KITT LINK alone today (none of these is a stop): seeing a link failure (P5-133); seeing occupancy and the HALT; starting and answering the supervised lap; placing orders in person (D-501). If KITT LINK hangs while a lap runs in its terminal, the lap ends by itself on the CSB1 after 45 s only on a CSB1 flashed with the KITT sketch, which is UNVERIFIED on the replacement boards (D-553 (2); step 5 unverified item 11). Whether the lap keeps running its stop logic when KITT LINK stops reading its terminal is also UNVERIFIED; the lap has no watchdog thread (`supervised_lap.py:630`, `:804`; `system-review.md:3690`; step 5 unverified item 12). The hand on the track power cut remains the stop.

KITT LINK adds no board and no USB device. Its own hardware is the Pi, the screen, and the keyboard and mouse; their physical checks are step 5's HW-1 to HW-7. The keyboard must be within one USB 2.0 segment (5 m) of the Pi or a hub, or behind an active repeater (HW-3). At full size the keyboard is also where unloading is confirmed (TAKEN), so it is placed within sight of the pickup and is a train-release trigger (D-574 PQ-306 (a); B.9). The screen model, its mains cord, the HDMI cable length to each candidate position and the keyboard's cable run are UNVERIFIED (HW-2; positions open on Q-170); they wait on joe-braun-FLOW's site measurements (D-600).

#### B.4.4 What KITT LINK must do before live running

Phase 5 step 5 lists twelve items for the test oval (T1 to T12) and six more for the full layout (F1 to F6). The owner decided on PQ-503 (a) which must be on `main` before the test oval's first live run: the nine Phase 2 safety fixes, the link registry, the latch display and the core Alarms tab (D-574):

| # | KITT LINK must | Why | State |
|---|---|---|---|
| T1 | Show every Pi link by its fixed name: command station CSB1, hut 0 Mega, CAN gateway, each Rev H J5, BOS-1 | D-001, D-440, D-545; P5-506; D-501 (2) and D-569 for added stations and BOS units | Two links |
| T3 | Show the lined latch, the latch expiry and the Pi-alive expiry as the CSB1 reports them | D-249, D-400, D-441, D-587; P5-507 | Text meaning only (`link_decode.py:53`) |
| T4 | Show turnout positions only from node point contacts; ASSUMED is unknown | D-249, D-204; S46; point contacts decided as microswitches on the tie-bar side (D-567 JQ-4 (a)) | All ASSUMED_CLOSED (`link_layout.py:438`). Waits on S46 and the node design |
| T5 | Alarms tab with link-silent, trip, latch and e-stop sources | P5-133, D-271 | Design only |
| (P5-503) | The nine Phase 2 safety fixes S39, S46 to S50, S54 to S56 | D-310, D-321, D-326, D-001 | Not on `main` |

The others (snapshot T6, commissioning register T7, station debug modes T8, Cirkitt gate T10, now built by #252, D-604, stop indication T11, decided as indication only by D-574 PQ-501 (a), throttle panels T12) and the full-layout items (a full-layout folder for about 237 ft of main, F1; station machines and the wellness room route, F2; two people, F3, which D-580 changes to one person for any testing, B.9) are in `system-review.md:3715-3743`.

**Expansion (D-569).** T1 sets a ceiling: the two links fixed in the code make each added Rev H station or BOS unit a code change until the registry reads data (B.9, PQ-503). The layout is read from a folder (`link_layout.py:50`; `--layout DIR`, `link_monitor.py:1109`), so F1's full-layout folder and later growth past D-554 are data changes for the viewer; the exceptions are in the table at the end of B.8.

### B.5 Cirkitt

**O&M: shared** (B.5.1, B.5.2); **Report only** (B.5.3 to B.5.6).

#### B.5.1 What it is

Cirkitt (Cirkitt Designer) is KITT's wiring design and check tool. It reads two kinds of file: the wiring description (`hardware/wiring/kitt-system.toml` and the wiring files it includes, today only `test-track.toml`) and the parts library (one TOML file per part in `hardware/parts/`); since #250 it also reads an optional settings file (B.5.5). From these it builds nets, runs checks, draws the wiring and produces build lists (`review/cirkitt-status-2026-12-22.md` section 1.1).

Its scope was accepted by the owner (D-229; `docs/cirkitt/CIRKITT_SCOPE.md`). From that scope:
- **Advice only.** No Cirkitt result arms, allows or switches anything, and no check gates train movement (`cirkitt_checks.py:18-19`; scope section 2).
- **A viewer.** Cirkitt sends no command to any board, opens no serial port and starts no program. Edits go to a draft on the Pi and leave as a patch for a person to commit; Cirkitt never writes repository files (scope section 1 and section 2, item 4). A static test enforces the first part (B.7 and Appendix 3, excerpt 7).

Every result is one of five verdicts: OK, WARN, FAIL, CANNOT CHECK (a fact is missing, and the missing facts are named) or NOT CHECKED (outside the checks, such as mains wiring). A missing value is never filled in with a guess (`cirkitt_checks.py:13-16`).

#### B.5.2 Entry points and how to run it

On the Pi, from the repository folder (CLI forms from each module's `main()` and `docs/cirkitt-designer.md:681`):

```
python3 -m services.pi_services.cirkitt_checks            # link-level checks on kitt-system.toml
python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
python3 -m services.pi_services.cirkitt_checks --settings FILE   # with a [settings] table (B.5.5)
python3 -m services.pi_services.cirkitt_erc --nets        # electrical rules check, with every net listed
python3 -m services.pi_services.cirkitt_build --out DIR   # wire list, cut list, labels, BOM, netlist
python3 -m services.pi_services.cirkitt_circuit           # DC current and voltage on every wire (solver)
python3 -m services.pi_services.link_monitor --gui        # KITT LINK; the Cirkitt tab appears in developer mode
```

Each tool takes `--system FILE` to check another system file. `cirkitt_checks` exits 0 with no FAIL, 1 with at least one FAIL, and 2 when the file cannot be read (`cirkitt_checks.py:25`). The command-line tools need no gate. The tab appears only in developer mode (D-217): #252 (C49) built the gate, as the owner chose on PQ-504 (a) (D-574), and merged as `c9b945f` at 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604). `--cirkitt-preview` stays as an accepted flag that does nothing, so old command lines still work (`link_monitor.py:1118-1119` at `2c4fc6d`). Save draft, Export patch and Build Export are refused outside developer mode and in a remote session (D-497), and Export patch and Build Export check again after their file dialog closes (`link_admin.py:77-83` at `2c4fc6d`; `review/pr250-252-review-2026-12-23.md:66`). In a remote session Build Export is not greyed out; it refuses on click (`:74`).

The modules (`services/pi_services/`): `cirkitt_model.py` (parts, pins, wires, nets), `cirkitt_wire.py` (copper facts: diameter, resistance, ampacity), `cirkitt_checks.py` (link checks and the settings), `cirkitt_wirechecks.py` (per-wire checks), `cirkitt_erc.py` (electrical rules), `cirkitt_inventory.py` (inventory cross-checks), `cirkitt_build.py` (build lists), `cirkitt_mna.py` (circuit solver by modified nodal analysis, written from the textbook method), `cirkitt_circuit.py` (the wiring as a circuit for the solver), `cirkitt_anim.py` and `cirkitt_scope.py` (animated current view and simulated oscilloscope, merged in #90 and #91), `cirkitt_dcc.py` (DCC packets as a track waveform for the scope, and a decoder that reads them back, from the NMRA standards S-9.1 and S-9.2; simulation only, merged in #92, `cirkitt_dcc.py:1-13`), `cirkitt_live.py` (the LIVE panel, read only: colours parts and wires by what KITT LINK hears, merged in #93), `cirkitt_scene.py`, `cirkitt_edit.py`, `cirkitt_toml.py`, `cirkitt_gui.py`, `cirkitt_editor_gui.py` (drawing, draft editor, tab).

#### B.5.3 What it checks today

| Check | What it compares | Default threshold (`cirkitt_checks.py:44-50`; `docs/cirkitt-designer.md` 9.5; the same defaults at `2c4fc6d`, `cirkitt_checks.py:125-148`) |
|---|---|---|
| Wire current | Current against the gauge's 60 degC and 75 degC ratings, derated for bundles; per wire, mains wires are NOT CHECKED (#244, S59) | WARN above the 60 degC rating, FAIL above 75 degC |
| Voltage drop | DC: percent of the supply, out and back. DCC: volts at the booster's trip current | DC 3 % / 5 %; DCC 0.5 V / 1.0 V |
| Short at the far end | Predicted short current at the far end of a DCC wire against the trip current, over the whole feeder path from the booster output; the DCC wire's gauge against the trip current (#242, S58) | At least 2 x the trip current |
| Fuse | Fuse against the wire it protects and its load | |
| Resistor and LED | LED current against the driving pin's limit; resistor power | Resistor at no more than half its rating; LED Vf assumed 1.8 to 3.2 V only when not recorded |
| Supply load | Each supply's load against its rating; trip current against its supply | WARN above 80 % continuous |
| Electrical rules (ERC) | One name per net, outputs fighting, floating inputs, power input with no supply, open collector without pull-up, no-connect pins; a wire that claims a system link must join its two devices. Added since draft 2: a wire to a Pi pin other than USB is an error and the editor refuses it (#243, S60, D-267); a pull-up must return to a supply (#248, C45); a device on a Pi USB path shares the Pi ground unless isolated (#251, D-267); chained bridges make one net and one reachable path, so the D-267 checks find more, never fewer (#246, C46, D-606) | |
| Inventory | Each item's place and pins exist; `occupancy.toml` commissioned flag against inventory stage | |
| Solver | DC currents and voltages; `transient()` checks its start argument (#247, C52) | |

Since #250 (S61) merged as `d1eee08` (D-603), the thresholds are adjustable settings with recommended ranges and hard limits (B.5.5).

Result on `main` `8f52c19`, as run by step 5 (`system-review.md:3771-3779`). #92 changes no check result (`system-review.md:3807`):

| Tool | Result |
|---|---|
| `cirkitt_checks` | FAIL 0, WARN 0, OK 1, CANNOT CHECK 33, NOT CHECKED 3 (the mains links P1 to P3). 37 facts to record. The one OK (track power lamps on Mega D31 to D33 through 220 ohm) depends on an assumed LED forward voltage |
| `cirkitt_erc` | 5 parts, 6 wires (all placeholders), 4 nets; ERROR 0, OK 4, CANNOT CHECK 1, INFO 1 ("24 of 27 links have no wires yet") |
| `cirkitt_build` | Lists written, headed "DRAFT: 6 of 6 wires are placeholders. Do not wire from these lists"; 19 system devices in no wiring file |
| `cirkitt_circuit` | Every wire 0 A: no load recorded |
| Tests | 159 run, OK, 4 skipped (GTK) |

Step 5's runs of the stack PR heads changed no FAIL, WARN or OK verdict; #242, #244 and #250 added five CANNOT CHECK rows (33 to 38) that name missing facts (`system-review.md:3643`, `:3809`). The tools were not re-run on `main` at `2c4fc6d` for this draft (B.10). The wiring data still describe the pre-fault single-CSB1 test track (#245 added notes only), every wire is a placeholder, and so Cirkitt can check nothing electrical about the layout as decided (P5-511).

#### B.5.4 The Cirkitt PR stack: merged, and the work that follows

Every PR of the Cirkitt stack that D-537 and D-560 ordered has merged, except C48 (#249), which is being rebuilt from `main` (D-607) and in draft 3.1 has merged as #255 (D-621); the other D-537 items follow the table. The PRs close false OKs that would appear once gauges, lengths, mains wires, a Pi or supplies are recorded. A *stacked* PR is built on another open PR and merges after it (D-560); as each base merged, Bassam II retargeted the next PR to `main` with its head unchanged, so Ron's review at that head stood (D-591). Step 5 ran the stack heads of 20:06 UTC (13:06 Vancouver, UTC-7) on the real files (`system-review.md:3803-3818`); later heads were checked in Ron's review rounds, which ran the Cirkitt tests at those heads, not the step 5 checks on the real files (for example #250 at `0425bd6`: 253 run, OK, 3 skipped, `review/pr244-250-review-2026-12-22.md:134`; #93 at `0a186a8`: 202 OK, 5 skipped, `review/pr93-245-review-2026-12-22.md:57`).

| PR | What it changes | Approved at head | Merged |
|---|---|---|---|
| #245 | Data: stale facts in the wiring and CSB1 files (outside the Cirkitt code) | Owner at `945fc4f` (D-572) | `2fb7d2f`, 22:09:18 UTC 2026-12-22 (15:09 Vancouver, UTC-7) (D-575) |
| #93 | LIVE panel, read only: colours parts and wires by what KITT LINK hears. Earlier rounds found a stale reading shown as OK (L1) and, as a SAFETY blocker, track wires that could read green with a stale current (N1); at `0a186a8` a stale or pre-power-on current reads STALE, and N2 (the view froze when the wiring did not load) is fixed in code, GUI side UNVERIFIED at runtime (`review/pr93-245-review-2026-12-22.md:55-74`) | Owner at `0a186a8` (D-573) | `c5683a6`, 22:09:18 UTC 2026-12-22 (15:09 Vancouver, UTC-7) (D-575) |
| #243 | S60: a wire to a Pi pin other than USB is an ERC error; the editor refuses it (D-267) | Owner at `5253c24` (D-576) | `15ae192`, 23:33:02 UTC 2026-12-22 (16:33 Vancouver, UTC-7) (D-591) |
| #242 | S58: DCC checks over the whole feeder path; trip current against the wire. Q-191 (D-566): 20 AWG accepted where the check shows WARN, against Ron's advice (a) 18 AWG; the check still reads WARN; the 20 AWG rating is UNVERIFIED and must be confirmed from the maker's datasheet for the cable bought before it is installed (D-527) | Owner at `388ef24` (D-588) | `d8878c8`, 23:33:58 UTC 2026-12-22 (16:33 Vancouver, UTC-7) (D-591) |
| #248 | C45: a pull-up must return to a supply | Owner at `ce5f6d7` (D-592) | `67f646f`, 23:41:41 UTC 2026-12-22 (16:41 Vancouver, UTC-7) (D-595) |
| #251 | A device on a Pi USB path shares the Pi ground unless isolated (D-267); shares `cirkitt_erc.py` with #248, which merged first | Owner at `4115f84` (D-593) | `e0513c0`, 23:43:46 UTC 2026-12-22 (16:43 Vancouver, UTC-7) (D-597) |
| #244 | S59: mains wires NOT CHECKED per wire. Ready after round 3 (tests only; `review/pr244-250-review-2026-12-22.md:107-117`) | Owner at `08a9ec9` (D-594) | `7ee8490`, 23:43:46 UTC 2026-12-22 (16:43 Vancouver, UTC-7) (D-597) |
| #250 | S61: thresholds as settings with recommended ranges and hard limits (D-334), with D-578's loose-side hard limits (B.5.5). Ready at `0425bd6` in round 4, then a round for D-578 and the minors F1 to F6 and NF1 to NF3; a merge of `main` into the PR at `733112d`, against start-here rule 2, was left in place and the whole diff reviewed; ready at `11539b3` in round 6 (`review/pr250-252-review-2026-12-23.md:7`, `:51-60`) | Owner at `11539b3` (D-601) | `d1eee08`, 00:52:19 UTC 2026-12-23 (17:52 Vancouver 2026-12-22, UTC-7) (D-603) |
| #252 | C49: the Cirkitt tab only in developer mode (D-217, D-574 PQ-504 (a)); remote sessions refused Save, Export patch and Build Export (D-497). Round 1 found the remote write path (C49-1, blocking) and no running test of the gate (C49-2); both fixed at `14f26bd` (`review/pr250-252-review-2026-12-23.md:38-44`, `:62-77`) | Owner at `14f26bd` (D-602) | `c9b945f`, 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604) |
| #246 | C46: chained bridges make one net and one reachable path. Its head moved from `52da1c5` to `2cc21b8` by one commit that resolved a test-file conflict with `main` (`handoff/ron.md:6`) | Ron at `2cc21b8` under D-605 (D-606), its first use | `c9923e6`, 00:59:56 UTC 2026-12-23 (17:59 Vancouver 2026-12-22, UTC-7) (D-607) |
| #247 | C52: the solver's `transient()` checks its start argument; re-checked against `main`, 58 tests OK, 1 skipped | Owner at `91d4124` (D-609) | `2c4fc6d`, 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610) |
| #249 | C48: inventory cross-checks (was stacked on #246; head `9b52df0` at draft 2) | None; no review record was found for it (UNVERIFIED) | Not merged. After #246 merged it conflicted with `main`'s S61 and C49 code in `cirkitt_gui.py`, so Ron chose to rebuild it as a new PR from `main` (D-607; as D-537 and D-559 did). Rebuilt as #255, merged (D-621, below) |
| #257 | SAFETY: Cirkitt checks of a board's 5 V regulator heat and USB back-feed (the regulator check salvaged from #120). The approval also covers three settings, all UNVERIFIED: `rail_v_tolerance_pct` 5 % (range 2 to 10 %), `regulator_warn_share` 0.5 (0.25 to 0.75), `regulator_example_v` 9 V (7 to 12 V) | Owner at `23880a7` (D-618) | `d8a6d86`, 02:41:25 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) (D-618) |
| #266 | Docs: the Cirkitt designer and status file brought up to date (backlog 2) | Owner at `3759d4c` (D-619) | `e226f8e`, 02:41:25 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) (D-619) |
| #260 | Cirkitt wiring data salvaged from #96 and #98 | Owner at `104761c` (D-620) | `64e52b0`, 02:42:20 UTC 2026-12-23 (19:42 Vancouver 2026-12-22, UTC-7) (D-620) |
| #255 | C48: Cirkitt inventory cross-checks, rebuilt from `main`, replaces #249 | Owner at `d2164e3` (D-621) | `7aec720`, 02:43:01 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-621) |
| #262 | Cirkitt: three small code fixes (backlog 3) | Owner at `40ab53b` (D-622) | `878ed8f`, 02:43:01 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-622) |
| #258 | SAFETY, R-12: the Mega's port from one `/dev/serial/by-id` setting. The Mega's by-id name stays UNVERIFIED until read on the new Pi; a clone with a CH340 makes the service refuse to start (fails safe) | Owner at `19d3cf2` (D-623) | `bd22de0`, 02:43:59 UTC 2026-12-23 (19:43 Vancouver 2026-12-22, UTC-7) (D-623) |
| #259 | Tests: read the GUI source as UTF-8 in `test_link_admin` (the Windows encoding fix) | Owner at `be43759` (D-624) | `86dc1b7`, 02:44:47 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7) (D-624) |

The seven rows from #257 were added in draft 3.1 from decisions D-618 to D-624: each was queued by Bassam II under D-599 and its merge checked on GitHub by Ron XXI; none was re-read for this section. #118 (block occupancy light fixture, OpenSCAD; docs and a picture) was approved by Ron at `8451b4e` under D-605 and not queued, because Claude Code's auto mode blocked the queue message as a merge on Ron's own approval; it waits for the owner's approval row at that head or the owner's word on how D-605 queue calls are sent (D-613).

Also from D-537: #94 (Test panel) is to be closed and redone from `main` after C49 (D-537 (2)); C49 has merged, so the rework can start. #96, #98 and #120 are to be closed and salvaged into two PRs from `main`, wiring data and the regulator check after S61 (D-537 (3)); S61 has merged. #97 stays open until after Phase 5 (D-537 (5)). #127 (KITT LINK System tab) follows C49 (D-574 PQ-504 (a)). Since then #96 and #98 have been closed with the closing notes the owner had seen, their source branches kept (02:34 UTC 2026-12-23 (19:34 Vancouver 2026-12-22, UTC-7), D-617); their wiring data merged in #260 (D-620). The regulator check, salvaged from #120, merged in #257 (D-618). #120's closure is not part of D-617.

**Work that follows (D-612).** The owner asked at 01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7) for as much work as possible to advance on Cirkitt (D-612). Ron's reading: the follow-up PRs that waited for the owner's go open now, and the open Cirkitt work runs in parallel:
1. mains identification and an ERC voltage-domain check, from the #244 record (F1, N2, N5, N6, F6, F7, N3, N4, M2);
2. the C48 rebuild, replacing #249;
3. the #94 Test panel rework from `main`;
4. the #96, #98 and #120 salvage into two PRs (wiring data; the regulator check);
5. the Windows encoding fix for two `link_admin` tests (B.6.1).

Bassam II runs workers for them from 01:40 UTC 2026-12-23 (18:40 Vancouver 2026-12-22, UTC-7) (`handoff/ron.md:6`); no PR numbers are recorded yet (decisions to D-612). Each PR goes through Ron's review, an approval at its head (D-605) and Bassam II's queue (D-599). By D-624 items 2, 4 and 5 have merged: the C48 rebuild as #255 (D-621), the salvage as #260 and #257 (D-620, D-618) and the encoding fix as #259 (D-624); #262 (backlog 3) and #266 (docs) merged with them (D-622, D-619). No merge is recorded for items 1 and 3. The main-side KITT LINK follow-up from #93 (System page `track:main` text with a stale current; `link_system.py:350` and `:397` read a negative age as OK, `:356` and `:403` at `2c4fc6d`; with #93's minors F1 to F8) is still to be written (`handoff/ron.md:128`, item 9 (b)).

**Expansion (D-569):** no effect for the merges; they change how wiring is checked and shown, not what the layout can hold. One limit is recorded: #93's LIVE compare is keyed by track letter only (M3, left open by D-440; `review/pr93-245-review-2026-12-22.md:45`, `:61`), and it reads track A for `track:main` (`:59`), so each district (three plus PROG on the test oval across two CSB1 boards, D-440, and more at full size) needs its own key in that compare once districts are in the wiring data (P5-511); how M3 is closed is not designed. The merged code was not read for other count limits (UNVERIFIED).

#### B.5.5 The settings work: #250, D-334 and Q-192 (answered, D-578)

D-334 (owner, confirmed on Q-138): Cirkitt's thresholds become adjustable settings, each with a recommended range; a value outside the range is flagged on every report. #250 (S61) builds this and merged as `d1eee08` (D-603). The defaults are today's values. Settings are read from `hardware/wiring/cirkitt-settings.toml` when that file exists, or from a file named with `--settings`; otherwise the defaults apply. No settings file is on `main` (`cirkitt_checks.py:159`, `:234-243` at `2c4fc6d`). A value outside its hard limits, an unknown name or a fixed code limit (such as the NEC 240.4(D) ceilings) is refused; nothing is clamped (`cirkitt_checks.py:93-104` at `2c4fc6d`).

The round 1 review of #250 found that on the loose (less safe) side several hard limits sat far past the range, so a much less safe value would be accepted and only flagged (`review/pr244-250-review-2026-12-22.md`, "Loose-side hard limits"). Q-192 put this to the owner. The last column is the code on `main` at `2c4fc6d` (`cirkitt_checks.py:125-148`):

| Setting | Recommended range | Loose-side hard limit in #250 before Q-192 | Effect of the loosest value then accepted | Loose-side hard limit on `main` (D-578) |
|---|---|---|---|---|
| `short_margin` | 2.0 to 4.0 | 1.0 | The WARN band disappears; a 5.6 A predicted short against a 5 A trip reads OK | 2.0 |
| `wire_heat_warn_share`, `wire_heat_fail_share` | 0.5 to 1.0 | 1.0 | Already at the range end; no change under any option (`review/pr244-250-review-2026-12-22.md:60`) | 1.0 |
| `led_vf_min_v` | 1.5 to 2.0 V | 5.0 V | 3.2 V hides a 32 mA pin current against a 20 mA limit | 2.0 V |
| `psu_warn_share` | 0.5 to 0.9 | 1.0 | WARN band gone; only the FAIL above 100 % remains | 0.9 |
| `resistor_derate` | 0.25 to 0.5 | 1.0 | Resistor overload is WARN only, even above 100 % | 0.5 |
| DC drop warn / fail | up to 5 / 8 % | 20 % | A 20 % drop accepted | 5.0 / 8.0 % |
| DCC drop warn / fail | up to 1.0 / 2.0 V | 5 V | A 5 V drop at trip accepted | 1.0 / 2.0 V |

**Q-192 (SAFETY), answered (a) at 22:25 UTC 2026-12-22 (15:25 Vancouver, UTC-7), as Ron advised (D-578).** A value looser than the recommended range is refused; a stricter value outside the range is still accepted and flagged on every report. This amends D-334's words: a loose out-of-range value is refused, not flagged. `short_margin`, `resistor_derate` and both wire heat shares can only be tightened from today's values. The answer also approves the recommended ranges and defaults in #250's PR body table (D-557). #250 then had its D-578 round and merged (B.5.4). The options as put on the card:

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Loose-side hard limits at the range ends (chosen, D-578) | `short_margin` 2.0, `psu_warn_share` 0.9, `resistor_derate` 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, `led_vf_min_v` 2.0. A looser value is refused; a stricter value outside the range is accepted and flagged | A less safe value is never one setting away | Narrows D-334's words: `short_margin`, `resistor_derate` and the two wire heat shares (table above) can only be tightened from today's values | A new #250 round to move the limits; one test moves to a value still accepted |
| (b) A bounded loose band | `short_margin` 1.5, `psu_warn_share` 0.95, `resistor_derate` 0.75, DC drop 10 %, DCC drop 2.5 V, flagged on every report; `led_vf_min_v` capped at 2.0 | Some loosening allowed, never switching a check off | A loose value still weakens a WARN band | A new #250 round |
| (c) As the PR is | Any value inside the hard limits accepted; loose values flagged only (D-334 as written) | No further change | A loose `short_margin` or `psu_warn_share` removes the WARN band; a high `led_vf_min_v` hides a pin overcurrent FAIL | Minor items go to a small follow-up PR |
| (d) Change the ranges themselves | The owner states new ranges (say which in the note) | The owner sets the bands directly | Needs the new ranges stated and a new #250 round; the hard limit question remains for the new ranges | A new #250 round |
| Wait for stakeholder report | Deferred to this report (D-526) | Stakeholder discussion first | #250 stays unmerged and the thresholds stay fixed constants | #250 waits |

Ron's advice was (a): these are safety checks; a stricter value outside the range stays possible and is flagged, so D-334's flexibility remains on the safe side (card Q-192).

**Expansion (D-569):** no effect; the advice stands (the settings judge wiring, they set no count). One settings file serves the whole system; a longer full-size feeder whose drop exceeds the range reads WARN or FAIL, and under (a) cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder.

#### B.5.6 What Cirkitt cannot check yet

| Check needed | Why (ids) | State |
|---|---|---|
| The decided test oval at all | P5-511: no booster or RailSync, no districts A1, A2, B2, no district detectors, no turnout nodes, CAN bus, 12 V node supply or isolators, no Rev H or BOS-1, no station e-stops; link P14 has no net | Needs a test-oval wiring data PR built from D-440 and the item J part sheets (`review/part-sheets-item-j/`); the #96, #98, #120 salvage includes a wiring data PR (D-537 (3), D-612); it merged as #260 (`64e52b0`, D-620), not re-read here, so what it adds of the decided oval is UNVERIFIED |
| Connector mating: family, pin count, keying | PA-6 (Rev H J5 lead fits J3), PA-29 | Some connector facts recorded; no check reads them |
| Logic levels between driver and receiver | J-14, J-32, PA-17, PA-46 | Not built |
| Isolation domains and barrier ratings | P5-24, PA-14, PA-42 | #251 (merged, D-597) adds the first rule (Pi USB ground); an ERC voltage-domain check is in the D-612 work; no ratings. #257 (merged, D-618) adds checks of a board's 5 V regulator heat and USB back-feed, not re-read here |
| USB port count and the shared 1.6 A budget | PA-15, P5-43, P5-152 | Not modelled |
| Bus length per link type (USB segments and hub tiers, CAN length and stubs) | PA-16, PA-39, J-16, P5-139 | Not modelled |
| E-stop contacts, relay ratings and latching | PA-1, PA-30, D-441, D-509 | Not modelled |
| Districts, boosters, trip settings, latches | D-440, D-441 | Not in the wiring data |
| Turnouts, frogs, track geometry | D-541 (allowed, advice only) | Not built |
| Mains wiring | Q-012 | NOT CHECKED by design; #244 (merged, D-597) makes it so per wire; mains identification is in the D-612 work |
| Commissioning steps (Test panel) | X12, D-537 (2) | #94 to be redone from `main`; unblocked since C49 merged (D-604, D-612) |

P5-512 recommends adding ERC rules in this order, after the hardware-library schema: (1) connector collision, (2) logic level, (3) isolation domain and rating, (4) USB port count and budget, (5) bus length with each isolator counted as a hub tier. Each stays advice only (D-229) and reports CANNOT CHECK when a fact is missing. Until then the physical connection audit (D-527) stays a manual job.

**Expansion (D-569).** The order is unchanged: rules (1) to (3) catch faults that can damage parts or people (a J5 lead in J3, PA-6) and come first under D-569's rule that safety and D-527 lead. Rules (4) and (5) would show growth headroom as it is used up: PA-15 counts 9 to 12 USB devices on the Pi's four ports (`system-review.md:1656`); PA-16 finds the full-size station links longer than one USB segment, and one of its fixes (adapters at the boards with a station hub fed through an active repeater) comes to about four hub tiers (`system-review.md:1658`); the CAN chain at full build-out is about 64 to 71 m installed with 17 to 22 nodes against 168 to 198 m allowed (`system-review.md:3206`). The full-size lengths wait on joe-braun-FLOW's site measurements (D-600). The wiring data grows by file: `kitt-system.toml` lists the wiring files it includes (`hardware/wiring/kitt-system.toml:27`, today `test-track.toml` only), each in the same folder (`cirkitt_model.py:345-355`), so full-size and later wiring can be added as more files without a code change.

### B.6 How the code is tested and changed

**O&M: shared** (B.6.1, B.6.2); **Report only** (B.6.3).

Figure B3 shows how a change reaches `main`.

![Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue](fig/B3-change-process.svg)

*Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue. File: fig/B3-change-process.svg.* The figure is OUT OF DATE in part: since D-605 Ron approves PRs that are not SAFETY or MAJOR and touch no `CLAUDE.md`, power, hardware actions or GitHub settings, and since D-599 Bassam II adds approved PRs to the queue (B.6.2).

#### B.6.1 Tests

A *unit test* is a small program that runs one piece of code with known inputs and checks the output. KITT's tests are in `tests/unit/` and run with:

```
python -m unittest discover -s tests -p "test_*.py"
```

Rules from `CLAUDE.md` ("Code rules"): tests are run before every PR; CI runs the same command on Python 3.11; tests never open real hardware and use fakes or demo modes (`--demo`, `--no-*`). Some tests read the source code itself to enforce a safety rule: no viewer or Cirkitt module may import a serial, pty or fcntl module, use a transport or lamp write-path name, open a device, start a program or send a signal. The viewer's rules are in `tests/unit/test_link_monitor.py:446-505` (class `StaticSafetyTests` at `:455`) and `tests/unit/test_link_debug.py:572` (class `LaunchSafetyTests`); Cirkitt's modules are held to the same rules in `tests/unit/test_cirkitt_checks.py:279-332` (`:1536-1589` at `2c4fc6d`) (B.7 and Appendix 3, excerpt 7). Sockets are not forbidden: KITT LINK listens for tap datagrams on a local socket by design. Tests of the GTK windows are skipped on CI because GTK is not installed there (`review/cirkitt-status-2026-12-22.md` section 1.3; planned fix C55); #252 added a test of the Cirkitt tab gate that needs no display (`review/pr250-252-review-2026-12-23.md:67`). On the Windows workstation two `link_admin` tests fail because they read a GUI source file without an encoding; they pass on CI (Linux), and a one-line fix is in the D-612 work (D-604; `review/pr250-252-review-2026-12-23.md:69`, `:79`).

#### B.6.2 From a branch to `main`

1. **Branch.** Work is done on a branch named `member/<github-login>/<topic>`, in the author's own clone or worktree. Nobody pushes to `main` (`CLAUDE.md`, "Branches").
2. **Pull request.** A PR asks for the branch to be merged into `main`. Each push to it makes a new *head* (the newest commit).
3. **CI.** GitHub runs the `tests` job on the head (`.github/workflows/ci.yml`). It is a required check: a failure blocks the merge (D-281).
4. **Review.** Ron reviews the head, usually in adversarial rounds recorded under `review/` on the coordination branch, and gives a verdict: ready, or changes needed with numbered findings. A change to the safety rules or the project fundamentals needs the owner (`CLAUDE.md`, "What needs someone else").
5. **Approval at the head.** A merge needs an approval of the PR at its current head; a new push needs a new approval. The owner approves from the owner's own login (a PR review, or a PR or issue comment) or by a dashboard row in the owner's own `members/<uid>/` area; a relayed message is not an approval (`CLAUDE.md`, "What counts as an approval"). Since D-605, at 00:55 UTC 2026-12-23 (17:55 Vancouver 2026-12-22, UTC-7), Ron approves a PR for the owner when Ron's review finds it ready at its current head and CI has passed there; Ron records the approval in `decisions.md` (PR, head, review record) and tells the owner, and writes no row under the owner's uid. The owner's own approval is still required for every PR marked SAFETY or MAJOR and for any PR that touches `CLAUDE.md`, power, hardware actions or GitHub settings (D-605).
6. **Merge queue.** Once Ron's review is ready at the current head and the approval exists at that same head, Ron tells Bassam II, and Bassam II adds the PR to the merge queue on `main` with that head as the expected head; never a direct merge and never an admin bypass (D-599). No separate go from the owner is needed: D-599 dropped the "Go: queue" step of D-590. The queue builds the PR merged with the newest `main`, runs `tests` again, and merges it with a merge commit (D-234, D-281). A PR therefore does not need `main` merged into it first. Ron records each merge in `decisions.md`.
7. **After the merge.** On the Pi, the `run-main` worktree is moved to the new `main` and KITT LINK is restarted there; Ron sets any version tag (`CLAUDE.md`, "Versions and desktop icons").

`CLAUDE.md:123-126` on `main` still says that a merge needs the owner's approval and that only Ron adds PRs to the queue. D-605 and D-599 change both; no wording PR for them is recorded in the decisions read (to D-624).

Who does what. Ron reviews every PR, approves under D-605, records decisions and merges in `decisions.md`, and keeps `questions.md` and the other Ron-only files. Bassam II keeps the dashboard (page publishes, heartbeat, decision log `dlog`, question cards and answers, `meta/phases`, `meta/prs`, `meta/prmap` and the approval order; D-490, D-598) and queues approved PRs (D-599). Anything posted under the owner's login (task notices, PR notes and closing notes, issue and PR comments) is shown to the owner in full first and posted only after the owner's yes, by Ron, Bassam II and every session Ron runs (D-608).

Stacked Cirkitt PRs merge strictly in order, each at an approval at its head; a stacked PR whose base changes gets a new head, Ron's re-review and a fresh approval (D-560). Votes of core users are no longer needed for removals or refactors: the owner's yes is enough (D-516). `CLAUDE.md:126` still says "Refactoring or removing code needs a majority vote of core users"; D-516 replaces it, and the wording PR it calls for is pending, so a reader of `CLAUDE.md` will find the two in conflict until it merges.

Hardware actions are outside this process. Flashing a board, opening a port, powering the track, moving a train or changing wiring needs the yes of the owner or the person at the hardware, directly in the session doing it; flashing also needs the owner and a saved backup of the current firmware (`CLAUDE.md`, "What needs someone else"). Merged code changes none of this.

#### B.6.3 Delegation, for the record

D-561 let Ron approve and queue Cirkitt PRs for two Ron sessions under stated conditions; it has ended. D-565 (#92 at `d9681d9`) was the first Cirkitt approval by the owner after it; #92 was queued at 20:44:45 UTC (13:44 Vancouver, UTC-7) on the owner's go in Ron's session and merged as `01e24ed` at 20:46:39 UTC 2026-12-22 (13:46 Vancouver, UTC-7) (D-565, D-570). D-590, at 23:29 UTC 2026-12-22 (16:29 Vancouver, UTC-7), added a "Queue now" button whose row was the owner's go; D-598 moved the board to Bassam II and D-599 dropped the go step within the hour. The owner still clicked "Go: queue" for #250 and #252, which D-599 no longer requires (D-601, D-602). D-605 is the standing delegation now (B.6.2). Its first use was #246 at `2cc21b8` (D-606), merged as `c9923e6` (D-607); #247 was approved by the owner (D-609).

### B.7 Code excerpts: the safety ideas in the code

**O&M: shared** (the ideas). The eight excerpts are reproduced in full, each with what it shows, in Appendix 3; the line numbers are for `main` at `01e24ed` (the same as at `8f52c19` for every file quoted). At `2c4fc6d` excerpts 1 to 5 and 8 are unchanged; the files of excerpts 6 and 7 were changed by the merges (B.10 item 17). In short:

| Excerpt | The safety idea | Where on `main` |
|---|---|---|
| 1 | A stale or doubtful occupancy report makes every block UNKNOWN, and UNKNOWN counts as occupied (D-001) | `services/pi_services/link_occupancy.py:137-145` |
| 2 | A block with no proof is UNKNOWN, never CLEAR | `services/pi_services/occupancy.py:1156-1166` |
| 3 | One owner per serial port | `services/pi_services/dccex_serial.py:222-228` |
| 4 | A remote session is view only; stops never call the check | `services/pi_services/kitt_admin.py:265-276` |
| 5 | Live runs are refused in code until their conditions are recorded | `services/pi_services/lap_scheduler.py:677-678` and `:684-693` |
| 6 | Cirkitt names what it is missing (CANNOT CHECK), the value Q-192 is about | `services/pi_services/cirkitt_checks.py:275-286`; at `2c4fc6d` the same idea in `check_short`, now over the whole feeder path with the `short_margin` setting (`cirkitt_checks.py:1086-1112`) |
| 7 | A test that reads the code to keep Cirkitt a viewer | `tests/unit/test_cirkitt_checks.py:307-316` (`:1564-1573` at `2c4fc6d`, unchanged text) |
| 8 | The tap never blocks the program that stops the train | `services/pi_services/link_tap.py:8-12` |

Two open gaps are named with the excerpts: a missing or damaged occupancy file returns no report at all, and the Throttle then still falls back to last-seen FREE until S47 lands (excerpt 1; P5-503, P5-509); and the exclusive serial mode is used by the supervised drive and `prog_reader` but not by the supervised lap and the dispatcher (excerpt 3; B.3.3).

### B.8 What is not built yet that operation depends on

**Report only** (this list shrinks as work lands).

| Item | What it is for | Finding or decision | Waits on |
|---|---|---|---|
| Nine Phase 2 KITT LINK safety fixes: S39 (damaged halt file drops the latch), S46 (assumed turnouts used as set), S47 (no usable report falls back to last-seen FREE), S48 (assumed placement only in throttle debug), S49 (checked by eye in developer mode only, expiring, no preselection), S50 (lap gate counts a port free when holders could not be read), S54 (`--log` and `--replay` refuse device paths), S55 (reloaded history reaches the plan and loco book), S56 (viewer pins) | Correct block protection and history handling before the Throttle is armed or any live run | P5-503; D-310, D-321, D-326, D-001; required before the first live run (D-574 PQ-503 (a)) | PRs |
| Written operator's day: start, power-up order, trip recovery, e-stop reset, shutdown | A procedure for every day of running | P5-505; `docs/SAFETY.md:78-81` lists the reset procedure as missing | Q-181 for the e-stop reset; Q-164 answered (D-589; trip recovery in B.3.4) |
| Last-known snapshot written by KITT LINK, and the CHECKED gate | Safe start | D-258, D-306; P5-505, P5-52 | PR |
| Link registry with fixed names, one pane and staleness per link; usbmon bound to a port path | See every Pi link | P5-506; D-545; required before the first live run (D-574 PQ-503 (a)) | Link owners (P5-102, P5-115) |
| Districts, latch state, expiries and node point contacts in the layout model; the latch display | See what the CSB1 and nodes report | P5-507; D-249, D-400, D-440, D-441, D-587; district names such as CS-MAIN and CS-PROG (D-589 PQ-123 (a), D-567 JQ-8 (a)); the latch display is required before the first live run (D-574 PQ-503 (a)) | Node, CAN and district detector designs (item J, PA-26) |
| E-stop indication: station states from each Rev H's J6 input over J5, and a status contact on the master stop and on the track power stop; indication only, never a stop path through the Pi | The operator sees which stop has acted | D-574 PQ-501 (a); D-509; P5-504 | Rev H firmware and link specs; two hut 0 Mega inputs (UNVERIFIED, HW-6); status contact parts |
| Commissioning register by device class | Record every device's commissioning | P5-508; D-534 | Power (D-451) for the tests themselves; the #94 Test panel rework (`system-review.md:3727`) |
| Occupancy engine in its own service | Block protection that does not depend on the viewer | P5-107, P5-509 | S47 first |
| Turnout-aware occupancy: a block counts as occupied while a turnout in it is not lined, its frog is dead or its node is silent | Block protection through turnouts | D-567 JQ-5 (a) | Node reports (CAN reader, P5-115); turnouts in the layout model (P5-507) |
| Exclusive open of the CSB1 port by the supervised lap, or `CLAUDE.md:86` corrected to say only the drive and `prog_reader` set `TIOCEXCL` | During a lap, a program that does not use `flock` can open the CSB1 port (B.3.3) | Found in the check of this section; no finding id yet | A PR (code or wording) for the owner's approval |
| Test-oval wiring data for Cirkitt | Cirkitt can check the decided oval | P5-511 | D-440 data PR (the D-612 salvage includes a wiring data PR, merged as #260, D-620, not re-read); Q-181 for the e-stop |
| D-527 checks in Cirkitt | Connectors, logic levels, isolation, port budgets, bus lengths | P5-512 | Hardware-library schema; the ERC voltage-domain check is in the D-612 work |
| Pi health on the System tab | The Pi box shows OK whenever KITT LINK runs, with no undervoltage, temperature or disk input | P5-513 | PR |
| Software stops labelled as software stops; throttle panel designs refreshed | Nothing on screen mistaken for the e-stop | P5-514; D-295, D-358, D-441, D-497, D-509, D-545 | Design refresh of #130, #134, #135 |
| CAN reader on `can0`, listen-only, with checks after a replug | Turnout node reports on the Pi, including the BD20 block reports of D-587 PQ-115 (a) | P5-115; D-400, D-587 | Design |
| Machine and BOS-1 link owners, each with a written link spec (identity, heartbeat each way, safe state on silence, message classes, allowlist) | Station control from the Pi | P5-102; D-545 (2) | Station designs; Rev H firmware |
| Standing CSB1 writer for the Pi-alive expiry, the lined latches and the per-block "block clear" latches | D-441, D-400, D-587 | P5-103 | Design |
| Lined confirmation | Test laps and runs through turnouts | D-249; refused by D-302; runs through turnouts stay supervised until a Pi-independent source exists (D-587 PQ-103 (A)) | Node and EX-RAIL work |
| Alarms tab with sources for every link and stop | D-001 "ambiguous sensor state: STOP and alert" | P5-133; six owner questions in `docs/kitt-link-alarms.md:123-134`, on no card; core tab required before the first live run (D-574 PQ-503 (a)) | Link owners |
| CROR signal aspect logic: the CROR 400-series summary, one light configuration per signal location, aspects (stale or unknown = Stop; route locking), sent as DCC signal packets from the CSB1 to the turnout controller | Signals on the layout | D-611 (T-cror-signals); D-245, D-614 (the CROR, version of January 28, 2025), D-228, D-320 | A dedicated session, not yet started at the last checkpoint (`handoff/ron.md:6`); since then #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout) are open and in review, with Ron XXI's findings on Q1 and Q9 and the owner questions Q1 to Q12 of #263 section 5.5 in E.3 item 17; no power or hardware (D-215); the lamp driver (KQ-1) waits for this report, so pins and drivers stay open |
| Delivery run service | The beer chain from order to TAKEN | `docs/beer-delivery-runs.md` (design only) | Everything above |
| Rev H station firmware for J5 with a link-loss stop | Station machines | P5-13 (PR #189 is Rev G and wires J5 to the Pi header) | Rewrite for Rev H J5 through a USB-serial adapter |
| Fixed USB device names | D-545 (1) | udev rules are examples only | PR; serial numbers UNVERIFIED on the replacement CSB1; for the Mega, #258 (R-12) merged as `bd22de0` (D-623): one `/dev/serial/by-id` setting, the by-id name UNVERIFIED until read on the new Pi |
| Stops independent of the Pi (B.3.4) | D-441, D-509, D-506, D-540, D-397, D-408 | PA-1, PA-30, P5-2, P5-40 | Designs; Q-181 |

Built since draft 2: the Cirkitt tab in developer mode (D-217, P5-510, T10; #252, D-604).

**Expansion (D-569).** The list does not change. Several items set how easily the full layout can grow, so the expansion-friendly form of each is stated here; none is a decision, and the cost of each is not estimated:
- the link registry (P5-506) and the machine and BOS-1 link owners (P5-102) read their links from data, one entry per named device, so an added station or BOS unit is a data change (B.9, PQ-503);
- the CAN reader (P5-115) takes node ids and their blocks and turnouts from the layout data, sized for the full build-out of 17 to 22 nodes (`system-review.md:3206`) with room above it; the node id field is six straps, 64 ids (D.2.5), and the six Mega pins per node this needs stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn;
- districts, latches and node contacts (P5-507) go into the layout model as lists, not as the test oval's three districts plus PROG (D-440) written into the code;
- the block light logic reads its file from the layout folder like the other tools, and its 16-block limit is either justified by the board it drives or lifted (table below).

Limits in the code on `main` that bear on growth, read at `01e24ed`; the merges to `2c4fc6d` change none of them (only the line of the table routing path moves):

| Subject | What the code assumes | Where | Effect on growth |
|---|---|---|---|
| Layout data (blocks, turnouts, detectors, signals, plan) | Read from a layout folder; default `kitt/layouts/oval-4x8` | `link_layout.py:1-6`, `:50`; `--layout DIR` on KITT LINK (`link_monitor.py:1109`), the Throttle window (`throttle_gui.py:2045`), `prog_reader` (`prog_reader.py:224`) and the occupancy commissioning checklist (`occupancy.py:1527-1528`); the occupancy engine reads `occupancy.toml` from the same folder (`occupancy.py:88`, `:317-318`; `link_occupancy.py:251`) | A full-layout folder (F1) and later growth are data changes for these tools; no full-layout folder exists |
| Block light logic | Fixed path to the oval's file; at most 16 blocks with lights | `block_lights.py:66`, `:77`, `:166-167` | Needs a code change for another layout or more than 16 lit blocks; the reason for 16 is not stated in the code (UNVERIFIED) |
| Table routing | Fixed path to the oval's plan | `table_routing.py:44` (`:50` at `2c4fc6d`) | Needs a code change for another layout |
| Supervised lap and drive | Test track only; `--layout full` refused | `lap_scheduler.py:877`; `supervised_lap.py:546-552` (D-316); `supervised_drive.py:286` | A decision, not a code ceiling: lifted only by a PR the owner approves at its head |
| Pi links KITT LINK shows | Two, `csb1` and `rfid`, fixed in the code | `link_monitor.py:63`, `:66-68` | Each added link is a code change until the registry reads data (PQ-503) |
| Block, EX-RAIL and sensor ids in `map.toml` | Integers from 1 with no upper bound; route ids 1 to 3 reserved for routes that only throw or close turnouts | `dispatch_map.py:191-196`, `:255-274`; `:25` | No ceiling in the Pi code; EX-RAIL's own id limits UNVERIFIED |
| Turnout ids and loco addresses in CSB1 replies | Up to five digits | `link_layout.py:53`; `link_decode.py:50-52` | No practical ceiling in parsing |
| CSB1 track outputs | Letters A to H in the track manager replies | `link_layout.py:60-61` | Districts are not modelled yet (T2, P5-507); how many outputs a CSB1 has is a hardware fact, not checked here (UNVERIFIED) |
| Wiring for Cirkitt | Any number of included wiring files in the same folder | `hardware/wiring/kitt-system.toml:27`; `cirkitt_model.py:345-355` | Data change; full-size wiring not written |
| CAN nodes, machine and BOS-1 link owners | Not on `main` | P5-115, P5-102 | Set when designed; see the list above |

### B.9 Questions in this section

Shown per D-533 and D-550. Since draft 2 the owner has answered Q-197 (D-574), Q-192 (D-578, in B.5.5) and Q-196 (D-580); whether D-580 also covers supervised delivery runs stays open. Each card also offered "Wait for stakeholder report" (D-526) and "Not yet".

**Card Q-197 (MAJOR): KITT LINK and operation, answered at 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7) (D-574).** It groups PQ-501, PQ-503, PQ-504 and PQ-306. The owner chose PQ-501 (a), PQ-503 (a) and PQ-504 (a), as Ron advised, and PQ-306 (a), against Ron's advice (c).

**PQ-306, where unloading is confirmed at full size: answered (a).** Unloading (TAKEN, which releases the next leg) is confirmed on the Pi keyboard placed within sight of the pickup. The keyboard becomes a train-release trigger; its placement must give the operator a clear view of the pickup; its USB cable run from the Pi to that place must be within USB limits or use a powered extension, and no wireless keyboard is used under the no-wireless rule (D-574, D-527). The cable run waits on joe-braun-FLOW's site measurements (D-600). The option table, Ron's advice (c) and its expansion note are in E.1.4.

**Expansion (D-569), PQ-306 (a).** (a) uses no board input, so the pickup-corner inputs stay free (the wall-lift board's one spare, IN6, or IN5 with JP3 re-bridged, is also wanted for hand clear, an unloader input and a local reset; `system-review.md:2837`, `:2983`; P5-303, P5-309). (b), not chosen, would have made the order station a train-release trigger that any card, a copied UID included, could fire while a hand is at the car or gondola (`system-review.md:2982`, `:2986`; P5-138). It ties each pickup to a keyboard within sight, which does not extend to pickups far from the Pi; each further pickup needs its own confirm path and D-545 message class (this report's reading, not costed). If the answer is revisited, (c)'s expansion-friendly form is the CONFIRM input on a board with inputs to spare, such as the second Glacier Station board, whose hub port, J5 adapter and 24 V feed are not checked (`system-review.md:2652`; UNVERIFIED until the input allocation is made, P5-303; not costed).

PQ-501: should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

Options, with how each works, pros, cons, effect on the rest of the design and the D-527 status of each: D.2.10. In short: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none.

Answer: (a), as Ron advised (D-574): station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop; never a stop path through the Pi (D-509). Not built (B.8).

**Expansion (D-569).** Each added Rev H station reports its e-stop over its own J5 link spec, at no cost in Mega inputs; the master and track power stop contacts use two fixed hut 0 Mega inputs, whose availability is UNVERIFIED (HW-6, D.2.10). Stations not on a Rev H (BOS units, hatches, the wellness room) have no reporting path, and more BOS units (D-501 (2)) add to that gap. The expansion-friendly form is to give every new station type a Rev H or a written link spec with an e-stop message class (not estimated).

PQ-503: which KITT LINK work must be on `main` before the test oval's first live run?

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Safety fixes plus the views the first run depends on (chosen, D-574) | The nine fixes (P5-503), the link registry (P5-506), latch and expiry display (P5-507), core Alarms with link-silent alarms (P5-133) | The operator sees every link and latch the first run uses | Several PRs first | The first live run waits for them |
| (b) As (a), plus snapshot and commissioning register | Also D-258 and P5-508 | The whole operator day is supported from the first run | More work first | First run later |
| (c) Only the nine fixes | The rest after the first run | Soonest | No view of the CAN gateway, booster state or latches; a lost link shows only as a quiet pane | More reliance on the written procedure |

Answer: (a), as Ron advised (D-574): the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56) plus the link registry, the latch display and the core Alarms tab, before the test oval's first live run. None is on `main` yet (B.8).

**Expansion (D-569).** The link registry (T1, P5-506) should read any number of named links from data, so that added Rev H stations and BOS units (D-501 (2)) are a data change; today two links are fixed in the code (`link_monitor.py:63`, `:66-68`). (c) would have kept the fixed list longer; (b)'s commissioning register (P5-508) grows by device class. The cost difference is not estimated.

PQ-504: may the developer-mode gate for the Cirkitt tab (C49, D-217) be built now from `main`, ahead of PR #127 (amending D-560's order)? #127 targets `feature/bms-model`, not `main`, and retargeted to `main` it conflicts in three files (P5-510).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Amend D-560: C49 now, #127 later (chosen, D-574) | C49 from `main`; #127 gets a new head on top later | D-217 met now; the Test panel rework can start | #127 needs one more conflict fix | Cirkitt tab shown only in developer mode; flag tests change |
| (b) Keep D-560 | Retarget #127 to `main`, fix conflicts, review, approval at its head, then C49 | One order of work | #127 is large (+573 -176) and removes the Wiring tab; D-217 waits | C49 and #94 rework wait |
| (c) Amend D-560: close #127, C49 now | Keep the System and Wiring tabs as they are | Simplest | Drops the owner-approved BMS System view (Q-058, V-001) | Reverses the Q-058 outcome |

Answer: (a), as Ron advised (D-574). C49 was built as #252 and merged as `c9b945f` (D-604; B.5.2, B.5.4); #127 follows.

**Expansion (D-569):** no effect; the choice set the order of software work and the tab's gate, not what the layout can grow to. (a) lets the Test panel rework (#94 after C49, D-537 (2)) start sooner; the commissioning register for every device class (T7, P5-508) waits on that rework (`system-review.md:3727`), and added devices are recorded there.

**Card Q-196 (SAFETY), answered, scope to confirm: PQ-502, who watches the train during a supervised delivery run on the full layout, and where do they stand relative to KITT LINK's keyboard?** The route passes through several rooms, so the person typing ON and GO is not expected to see the train (P5-501).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Operator and escort | Operator at KITT LINK types the prompts; an escort walks with the train within reach of the route e-stops | Meets the two-person rule with clear roles; any screen position; the escort's stop is hardwired | Two people for every run; the escort cannot answer prompts | Route e-stop spacing must suit a walking escort (L5) |
| (b) One person who walks with the train | Prompts answered at the start, then the person follows | One person | Against `CLAUDE.md:56`; prompts during the run cannot be answered | Needs the owner to change the live-test rule |
| (c) Operator with wired route cameras, plus the second person | Wired USB cameras on the Pi shown in a KITT LINK tab | Operator sees more of the route | USB 2.0 reaches at most about 30 m from the Pi (PA-16; the 30 m figure is UNVERIFIED, PA-16 does not state it) against a route of about 72 m (237 ft, D-523; system-review.md:3996), or about 78 m of main on combined route revision 2 (about 255 ft, layout study 6.3b), so cameras can cover only part of the route; video uses the shared USB bandwidth; extends the Pi ground domain; a camera is not a stop | Adds USB devices and hub tiers (PA-15, PA-16); camera link unaudited |

Ron's advice was (a).

Answer (D-580, 22:15 UTC 2026-12-22 (15:15 Vancouver, UTC-7)): one person for any testing, against Ron's advice (a); the nearest option is (b). That person must be within reach of a hardwired e-stop for the whole run (D-509). **Open:** whether it also covers supervised delivery runs that are not tests. The owner's words, Ron's reading (to confirm with the owner), Ron's notes, the scope options and the `CLAUDE.md` wording PR (the owner's own approval, D-605; not yet written) are stated once, in E.1.6, entry Q-196.

**Expansion (D-569).** USB cameras cannot reach past about 30 m from the Pi (UNVERIFIED, above), already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each takes Pi USB capacity that added stations also need (PA-15). Under (a) a longer route asks only for more route e-stops within an escort's reach (L5). Under the one-person answer, a longer route asks for hardwired e-stops within reach of the person walking with the train along the whole route (this report's reading of D-580 and D-509).

**Also relevant to KITT LINK, in Section E:** Q-170 (KITT LINK screen and control enclosure positions; answered "wait for the stakeholder report" with two more locations each to be proposed, D-543; E.1.5); PQ-118 (wired keyboard and mouse, Pi Bluetooth off; deferred to this report by D-544 (4); a wired set costs about $20 to $30 CAD, D-544; E.1.6); Q-181 (how the track power stop latches; needed before the e-stop goes into Cirkitt's data; E.1.1). Under PQ-306 (a) the keyboard's position is also tied to the pickup (D-574).

**Expansion (D-569), Q-170 and PQ-118.** Each operator position, now or on a grown layout, is tied to the Pi's position by HDMI and USB cable reach (B.4.2, B.4.3; HW-2, HW-3), which waits on joe-braun-FLOW's site measurements (D-600). The advice on PQ-118 (the wired set, E.1.6) does not change: a wired set serves one position and adds no radio path to the motion prompts (D.2.11); a later position adds one more wired set. Q-181's expansion result is with its option table (C.3.1).

### B.10 Not verified in this section

1. Nothing was run on a Pi; KITT LINK's GTK behaviour (tabs, lap terminal, Ctrl-C mapping, SIGHUP on close) was read from code only (step 5 unverified item 10).
2. The Cirkitt results in B.5.3 are step 5's runs on Windows with stub modules, not Linux CI, made on `main` at `8f52c19` and on the PR heads as of 20:06 UTC 2026-12-22 (13:06 Vancouver, UTC-7). The heads that later merged were not re-run there (step 5 unverified item 14); they were checked only in Ron's review rounds (Cirkitt tests and probes on Windows, and CI on Linux), and the Cirkitt tools were not re-run on `main` at `2c4fc6d` for this draft. #93's GUI side of N2 and #252's tab gate in GTK are UNVERIFIED at runtime (no GTK in the reviews; `review/pr250-252-review-2026-12-23.md:49`, `:75`).
3. The test count (2,192 at `2c4fc6d`) is a count of `def test_` lines in `tests/`, not a test run; CI on #252's head ran 2,152 tests, 11 skipped.
4. The lap's 45 s self-stop on the CSB1 depends on the KITT sketch, which is not yet flashed on the replacement boards (D-553 (2)).
5. Whether the replacement command station CSB1's USB bridge has a serial number, for D-545's fixed names (step 5 unverified item 3).
6. usbmon capture through the Adafruit 2107 isolator (HW-5).
7. #249 had no review record in `review/`; it is replaced by a rebuild from `main` (D-607), which gets its own review.
8. Whether `LayoutState` ignores reloaded history (S55's plan-side half; step 5 unverified item 1).
9. Whether the supervised lap keeps running its stop logic when KITT LINK stops reading its terminal (KITT LINK hung, lap alive); the lap has no watchdog thread (step 5 unverified item 12).
10. Ron's reading that D-441 and D-509 apply on the test oval and supersede the "no e-stop on the test track" wording (P5-502; step 5 unverified item 13). The owner confirms it by approving the wording PR.
11. Whether JMRI DecoderPro uses `flock` when it opens the CSB1 port (B.3.3).
12. Whether every throttle debug action is logged on `main`, as `CLAUDE.md:49-50` requires (B.4.2).
13. Why the block light logic allows at most 16 blocks (`block_lights.py:77`); the code does not say whether it is set by the board that drives the lights (B.8).
14. EX-RAIL's own limits on route, sensor and turnout ids, and how many track outputs a CSB1 has; the Pi code accepts ids from 1 with no upper bound and track letters A to H (B.8).
15. The merged Cirkitt code was not read for count limits (B.5.4); the 30 m USB camera reach in Q-196 (c) is not stated in PA-16 (B.9).
16. D-580's scope (whether one person also covers supervised delivery runs that are not tests) is open; where the D-587 per-block "block clear" latch is held is placed in B.3.4 with the EX-RAIL expiries, as D-587 settles how occupancy reaches EX-RAIL; its design is not made. Whether a `CLAUDE.md` wording PR for D-599 and D-605 is open was not checked on GitHub.
17. Cited lines that have moved at `2c4fc6d` (text unchanged unless noted): `cirkitt_checks.py:13-16` is `:53-58`, `:18-19` is `:62-63`, `:25` is `:70`, the thresholds at `:44-50` are the settings at `:125-148`, and excerpt 6 at `:275-286` is replaced by `check_short` at `:1086-1112` (changed by #242 and #250); `tests/unit/test_cirkitt_checks.py:279-332` is `:1536-1589` (its module list adds `cirkitt_live.py`, #93) and `:307-316` is `:1564-1573`; `link_admin.py:56-72` is the developer gate at `:45`, `:56-83` (changed by #252); `table_routing.py:44` is `:50`; `link_system.py:350`, `:397` are `:356`, `:403`; `link_monitor_gui.py:4414` is `:4430`; `docs/cirkitt-designer.md:681` is `:686`; `docs/link-monitor.md:1146-1147` is `:1159-1160`; `cirkitt_model.py:345-355` is `:346-356`. Appendix 3 excerpts 6 and 7 are as at `01e24ed`.

Ron's readings of D-564 (one O&M manual for both layouts) and D-569 are listed once under "Owner to confirm" in Section E.
## C. Power, protection, the 2026-12-15 incident, and the fail-safes

**Status of this section.** States are as at D-612 (01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7)); the owner's answers since draft 2 (D-574 to D-612) are worked into the entries they settle. Draft 3.1 adds D-613 to D-624 where they bear on this section (C.3.8, C.4.1 principle 6, C.4.5 H-1, C.4.8). Under D-569 (amends D-525) each open option, proposal and piece of Ron's advice states its effect on growth beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501) in an "Expansion (D-569)" line, a short phrase where growth has no effect; safety rules and D-527 come first. A point that depends on joe-braun-FLOW's site measurements is marked "Waits on joe-braun-FLOW's site measurements (D-600)"; they are due 2026-12-23 at the earliest, before the stakeholder meeting. Nothing in KITT is powered: the power ban of D-215, as amended by D-451, stands. Everything below is a paper design or a desk audit unless it says otherwise. A statement marked UNVERIFIED was not read from a maker's document or measured. Costs are in CAD as the records state them; approved purchases are tracked in finances.md (D-596).

**How facts are cited.** The identifiers and citation short forms (SR:n, FS and the others) are listed under "How to read this report". Code and documents on main are cited at 2c4fc6d (the #247 merge, D-610). The cited lines were compared with 01e24ed, the basis of draft 2; two moved with the #245 merge (D-575): hardware/parts/ex-csb1.toml:25 is now :26 and hardware/wiring/inventory.toml:298 is now :300.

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
| EX-CSB1 (command station) | Burnt; two replacement CSB1 approved (D-384, D-402), order not recorded (finances.md F-1) | None; kept for the record until H2 is closed |
| Raspberry Pi 5 | Red LED only; NVMe drive to recover (H1) | Replacement approved (D-401: Pi 5 16 GB and M.2 HAT+), order not recorded (finances.md F-2) |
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

**Expansion (D-569).** No effect; the advice stands (H6 concerns only equipment from the fault; the Pi supply is in C.3.10).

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

Ron's advice on Q-126 was a stricter condition (protection fitted and tested, GFCI included, H2 settled); the owner chose D-451. Ron's note recorded in D-451: the isolators protect the Pi and the boards, not people (P5-24); on the test oval without a GFCI, D-436 (feeders unplugged for any mains tool) protects against a repeat of the D-206 damage to equipment; it does not protect a person (C.1.6).

**Expansion (D-569).** No effect; D-451 supersedes the Q-126 advice, and each rule in this table applies again to every item added (C.1.5).

#### C.1.5 Mitigations and their status

| Id | Mitigation | Acts on | Traced to | Status at D-612 |
|---|---|---|---|---|
| M1 | Vacuum removed; unplug to vacuum | The source | D-208 | Done |
| M2 | GFCI on the outlet that mains tools use near the layout | The source's outlet; the only item that protects people | D-327 item 1; D-451 | Decided, not designed. Not required before the test oval's first power-on; required for the full layout (D-451; D-522 L7). No device chosen (PA-41) |
| M3 | Feeders unplugged at the CSB1 before cleaning and before any mains tool touches the track | The path into the CSB1 | D-208, D-327 item 3, D-436 | Rule done: written on main in docs/SAFETY.md:66-71 (P5-41). Plug-in connector not fitted; each CSB1 output needs a pigtail to a terminal block (PA-23) |
| M4 | USB isolator between the CSB1 and the Pi | The path into the Pi | D-327 item 2, D-267; condition of D-451 | Decided, designed. No purchase yes is recorded and the part is on no order list (P5-20; finances.md C-4: needs the owner's yes to buy); this is the D-451 condition for power to return. The board's chips are ADuM4160 and ADuM5000, not the ADuM3160 named in SR:41; no barrier rating read (PA-14) |
| M5 | CSB1 and Mega supplies floating (0 V not tied to earth) | The path to earth | D-327 | Decided, not designed. CSB1 supplies not chosen (P5-19); only the GST40A12 node supply is confirmed floating from its datasheet (P5-22) |
| M6 | USB isolator between the Pi and the hut 0 Mega; isolators on the CAN gateway and BOS-1 links | Other paths into the Pi | D-327 item 2, D-400, D-503, D-520 | Decided, designed. Hut 0 isolator: no purchase yes, on no order list (P5-20; finances.md C-4); it is part of the D-451 condition. Gateway isolator: on the D-403 order list (P5-20). BOS-1 isolator: purchase approved (D-520, 03:07 UTC 2026-12-22 (20:07 Vancouver 2026-12-21, UTC-7)). Delivery of any of them is not recorded |
| M7 | Pi links by USB only, nothing on the header | Paths that bypass M4 and M6 | D-267, D-333 | Decided. PR #189's elevator firmware still wires J5 to the Pi header (P5-13); PA-29 shows that lead would damage a Rev H isolator |
| M8 | Every board on its own certified supply, USB for data only | Back-feed and shared 0 V | D-242, D-333 | Decided. Hut 0 supply not chosen (P5-23); the turnout nodes share one 12 V supply under D-403 and D-408, open on Q-132 and Q-187 (C.3.2) |
| M9 | H6 checks of everything from the fault before it is powered again | Damaged equipment | D-215 condition 1; D-451 reading (2) | Open; not assigned. The BD20 DCC test and 6313's decoder test need power, so H6 cannot pass in full before power returns (P5-53) |
| M10 | Replacement Pi and CSB1; Pi supply replaced | Damaged equipment | D-401, D-402; P5-12, Q-131 (PQ-4) | Purchases approved; orders and delivery not recorded (finances.md F-1, F-2; UNVERIFIED). Replacing the old Pi supply regardless of H6 is open: Q-131 (PQ-4) answered "Not yet" (C.3.10) |
| M11 | Fuse or current limit in each track feeder | Feeder wiring | SR:42 (option 4a); PA-2; D-566 | MAX_CURRENT to be set explicitly in both CSB1 builds (P5-19, PA-2); feeder size decided (D-566). No feeder fuse decided |
| M12 | A written first power-on procedure | Order and checks at power-up | P5-1; D-451 | Open: not written (C.2.8) |
| M13 | A yes for every power-on | People | D-215, D-451 | Decided |
| M14 | Certified products only, one supply per job, a fuse per branch, no home-built mains wiring | Product quality | Q-012; Q-130 (PQ-5) | Open. Q-012 was answered "Not yet" on 2026-12-20; the re-ask is Q-130, deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7) until Ron's proposal after Phase 5, which is this report (C.3.9) |

Not adopted: a TVS diode across the CSB1 track output (SR:43, option 4b). Against sustained 120 V it conducts every half cycle and fails; it is not proposed without a design and a bench test.

**Expansion (D-569).** None of M1 to M14 sets a ceiling; each applies to every item added, and the advice stands. Per added item: M3, a pigtail and terminal block per added CSB1 output (PA-23; TB-1 to TB-5 at full build-out, SR:3236); M4 and M6, a USB isolator per added Pi link (D-267) and a port on a self-powered hub (PA-15, C.2.7); M5 and M8, a floating certified supply per added board (D-242, D-327), which adds GFCI leakage (M2, C.3.5); M11, MAX_CURRENT on every added output (PA-2); M14, the same rule for every added supply (C.3.9).

#### C.1.6 If the same fault happened after power returns under D-451

This is Ron's reading of the design, not a test.

- **The Pi and the display.** With M4 in line and the CSB1 supply floating (M5), the path through the Pi and the display is broken. The current would be limited to leakage (SR:41). Whether the new CSB1 survives is not established.
- **People.** No device protects a person from a mains tool on the test oval until the GFCI of D-327 item 1 is fitted, and D-451 does not require it before the first power-on (D-436: GFCI requirement added later). M3 keeps the CSB1 and everything behind it out of the fault path (SR:44, option 4c); it does not limit a shock. A mains tool that touches a rail, with the feeders connected or not, puts 120 V on that rail, and a person touching that rail and something earthed is exposed (SR:31-33). The remaining protection for people is procedural: battery tools where they exist (Ron's advice on Q-136, PQ-14, SR:407-412) and D-208 (unplug to vacuum).
- **Other mains tools.** D-436 extends M3 to soldering irons, rotary tools and heat guns; on Q-136 the owner added "GFCI requirement later".
- **On the full layout.** GFCI is required (D-451). Its grouping and leakage budget are open (C.3.5).
- **Expansion (D-569).** No effect; the advice on Q-136 (battery tools, PQ-14) stands. D-436 and D-208 apply to every added length of rail.

### C.2 Power and protection as designed

Sources: system-review.md Phase 5 step 1 (SR:129-470) and the physical connections audit (SR:1277-1883, D-527). Existing figures: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures) (wall to every board, with connector and voltage on each line) and review/physical-audit/isolation-domains.svg (every ground domain, every barrier and every conductive join).

![Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop](fig/C2-power-domains.svg)

Figure C2: fig/C2-power-domains.svg.

#### C.2.1 How power is arranged

Mains enters through a switched power bar. GFCI protection is decided for the outlet that mains tools use (D-327 item 1) and for the layout bar (D-331); D-451 requires it on the full layout. Every board has its own certified plug-in supply, and USB is used for data only (D-242, D-333). The CSB1 and Mega supplies float (D-327). The Pi reaches the command station CSB1, the hut 0 Mega and the CAN gateway only through USB isolators, and reaches the turnout nodes through an isolated CAN network (ISO1042 transceiver at each node, SH-C30G gateway; D-327, D-400, D-408). The CSB1 is the sole authority for track power (D-001), with a BD20 on the red feeder of each block (D-213). A district counts as live only on fresh DCC proof from a tap at the far end of its bus, upstream of the BD20s (D-395, D-412), and only on valid decoded DCC packets, with PWM, retry pulses and noise rejected (D-589, PQ-116 (a)). Each Rev H machine runs from its own 24 V supply and links to the Pi only through J5 (D-333) (SR:137).

In the paper design every decided path from a rail to the Pi crosses at least one barrier. None of these barriers protects people (SR:137; P5-24).

#### C.2.2 Supplies

Condensed from SR:150-171 and the power sums of the physical audit (SR:1598-1622).

| Supply | Feeds | Output and connector | 0 V to earth | Status |
|---|---|---|---|---|
| Raspberry Pi 27 W supply | Pi 5, its USB devices | 5.1 V 5 A, USB-C; two-pin plug | Not earthed; the Pi is earthed only through a 3-prong display cord, if any (PA-56) | Approved with D-401 unless the old unit passes H6; Ron advises replacing it regardless (Q-131, PQ-4, open "Not yet", C.3.10) |
| Command station CSB1 supply | CSB1 logic, main district output, programming track | DC into the J201 barrel jack (rated 5 A, 24 V); 14 to 16 V advised (P5-19) | Floating required (D-327) | Not chosen |
| Booster CSB1 supply | Booster logic, districts A1 and A2 | As above | Floating required | Not chosen. Two outputs at the default 5 A trip can draw about 10 A through the 5 A jack (PA-2); MAX_CURRENT 2250 mA or less per output fixes it |
| MEAN WELL GST40A12-P1J | Turnout nodes T1 to T4 | 12 V 3.34 A 40 W, 2.1 x 5.5 mm plug | Floating per datasheet ("-V not connected to AC FG") | On the order list. Undersized: about 58.7 W worst case for four nodes (J-10); open on Q-187 JQ-1 (C.3.2) |
| psu_mega | Hut 0 Mega, BD20 light 1 | 7 to 12 V into the barrel jack | Floating required | Not chosen (P5-23). The isolator's 100 mA cannot run the Mega. Must stay up when the master is pressed, for the D-574 status contacts (UNVERIFIED, C.2.6) |
| psu_acc | EPICAC lamps | 5 V | Floating required; its 0 V joins the Mega's (hardware/wiring/inventory.toml:300) | Not chosen |
| Hub supply | USB hub H1 (J5 adapters, BOS-1) | Not chosen; must be a self-powered hub of 7 or more ports (PA-15) | Unknown | Not chosen |
| Rev H 24 V (one per machine) | Elevator, fridge, unloader, wall lift | 24 V; board fuse F1 3 A slow-blow | Floating not stated | Not chosen; motor currents not recorded (P5-44) |
| Fridge compressor relay box | Donor compressor, 120 V | Unnamed plug-in relay box | Earthed cord not stated | Open; D-377 statement of mains and refrigerant handling not met (P5-11) |

**Expansion (D-569).** The advised settings (14 to 16 V CSB1 supplies, P5-19; MAX_CURRENT 2250 mA or less per output, PA-2) apply per board; the advice stands. Growth adds supplies rather than load on an existing one, except the 12 V node supplies (sized per zone, C.3.3) and the hub supply, whose port count grows with stations and BOS units (C.2.7). Every added supply adds GFCI leakage (C.2.4, C.3.5).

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
| Turnout nodes and CAN island | ISO1042, in parallel with the R1SX-0505 isolated supply | ISO1042 1060 Vrms; R1SX 1 kVDC (PA-42). The isolated CAN supply is Q-189 JQ-16, which waits for this report (D-584; D.2.5) |
| CAN island and Pi | SH-C30G, then Adafruit 2107 isolator | SH-C30G not rated (PA-44); 2107 not read (PA-14) |
| Track and Pi; hut 0 and Pi | Adafruit 2107 isolator | Not read. The records named the ADuM3160 at 2,500 V rms; the board uses ADuM4160 and ADuM5000 (PA-14) |
| Command station and booster | TLP2361 optocoupler on the booster's RailSync input (J110) | Not in the barrier table. The RailSync input resistor R115 is overdriven at 12 to 16 V (PA-24): an external series resistor of about 1.8 k, 0.25 W is required at J110 |

Physical joins that must not be made (P5-24, PA-7, PA-57, P5-9):

- No conductor joins the track domain to any other domain (P5-24 action).
- Domains 2 and 4 join if one BD20 output is wired to both a turnout Mega and hut 0. D-587 (Q-163 PQ-115 (a)) puts block detection on the turnout Megas, reported on CAN; which board reads each BD20 is Q-178 part 6, recorded as waiting for this report (D-541; E.1.2).
- A USB lead from the Pi or a PC into a turnout Mega on the layout joins the whole node 0 V group to that host. D-439: installed turnout Megas are flashed on the bench only, with the 12 V, DCC tap, frog feed and CAN unplugged; PA-57 adds unplugging the node 5 V link.
- A USB-C lead from a Rev H board's ESP32-S3-Zero to the Pi or a hub bypasses its ISO7742 isolator and back-feeds about 4.6 V into the host (PA-7).

What isolation does and does not do: it stops a track-side fault or a ground difference from reaching the Pi and breaks ground loops. It is equipment isolation, not a certified barrier for people, and it works only if nothing else ties the track side to the Pi or to earth (SR:41).

**Expansion (D-569).** The domain scheme has no ceiling and the advice stands: an added booster joins domain 1 through its J110 input with the PA-24 series resistor (about 4.8 mA more on the RailSync output each, SR:3106 item 5); an added turnout or monitor node joins domains 2 and 3 through its own 6N137 tap and ISO1042 (D-408); an added Pi link needs its own isolator (D-267). Growth adds places for a forbidden join (a BD20 output wired to two boards, a USB lead into an installed node); the rules above apply to every added board.

#### C.2.4 GFCI

- **Decided.** A GFCI on the outlet that mains cleaning tools use (D-327 item 1) and on the layout's switched power bar (D-331). D-451: GFCI is required for the full layout, not before the test oval's first power-on. D-522 L7 (03:24 UTC 2026-12-22 (20:24 Vancouver 2026-12-21, UTC-7)): GFCI covers the full layout; only the number of GFCI devices is open.
- **Fitted today.** UNVERIFIED (D-319 (b), task H-GFCI-check). The cleaning procedure on main states that no GFCI is fitted or confirmed (docs/SAFETY.md:70-71).
- **Leakage.** Each plug-in supply leaks a little current to earth, and a GFCI sees the sum. The GST40A lists up to 0.75 mA at 240 V; its 120 V figure is not stated (about half by scaling, UNVERIFIED). Ten to fourteen mains items may share the layout GFCI (P5-21). At full build-out, seven to nine GST supplies alone reach about 2.6 to 3.4 mA against a trip of about 4 to 6 mA (P5-415; both figures UNVERIFIED). Every supply added for growth beyond the build-out adds to that sum (D-569). No 120 V leakage register exists.
- **Effect of a trip.** A trip drops everything on that GFCI at once, including the Pi; a reset re-powers everything together. A GFCI reset counts as a power-on that needs the D-215 yes, and nothing may move on power-up (P5-21).
- **Full layout.** The supplies sit on circuit N17 with four K receptacles at 2400 mm above the floor (FS:145; breaker size not read). A plug-in GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41). D-542: no receptacle changes in the fit-out for now, so the floor-level GFCI receptacle for the fridge and a receptacle at the enclosure are not in scope (P5-415). The grouping is open (C.3.5). Waits on joe-braun-FLOW's site measurements (D-600): the receptacle and enclosure positions on site.
- **Expansion (D-569).** Growth adds GFCI leakage (see Leakage above) and may add GFCI points; the decided rule (D-451, D-522 L7) does not change. Q-129 (C.3.5) decides the number of devices, and its option (c) scales. The layout study's Phase II receptacles are set out in C.3.3.

#### C.2.5 Current limits, fusing and wire

| Item | Value | Status and source |
|---|---|---|
| CSB1 software trip | MAX_CURRENT, default about 5 A per output; KITT's setting is commented out | Set it explicitly in both builds: 2250 mA or less per output on any board with two outputs in use (PA-2; SR:3103) |
| CSB1 hardware trip | DRV8874 6 A minimum, 10 A typical, within about 3 us; retries every 2 ms in hardware | Fixed by the chip (J-7) |
| CSB1 J201 barrel jack | 5 A, 24 V | Limits each board's two outputs plus logic (PA-2) |
| Feeder wire | 20 AWG accepted where Cirkitt's check shows WARN; 24 AWG not used; 18 AWG was Ron's advice | Decided (D-566); the cable's real rating to be confirmed from the maker's datasheet before installation; the CEC governs in BC (UNVERIFIED). The Cirkitt check that reads WARN is on main since PR #242 merged (D-591; C.3.8) |
| District bus | 14 AWG twisted, one unbranched run per district, taps at the far end | Proposed (SR:3086-3109); far-end coin test is a commissioning gate: short current at least twice the trip setting (P5-19) |
| CSB1 track terminals | Accept 16 to 28 AWG | A pigtail to a terminal block per output (PA-23) |
| Turnout node fuse | 2 A fast-blow at each node | Proposed (JQ-1 (a), open on Q-187; P5-409); not selective against a shared hiccup-mode supply (J-13) |
| Frog relay contacts | A short reaches 6 A minimum, 10 A typical before the hardware trip | State 10 A DC or more (P5-46); the frog relay rating waits for this report (D-541 (7), JQ-6, C.4.8) |
| Rev H board fuse | F1, Littelfuse 0452003, 3 A slow-blow | On the board (PR #160); about 2.3 A left for the motor (SR:1612) |

**Expansion (D-569).** Each value is set per output, node or board and sets no ceiling; the advice stands, with two limits. (1) MAX_CURRENT of 2250 mA or less per output fixes what each district can draw; loco draw for D-501 growth on the 255 ft route is not estimated, and a district with several sound locos and lit cars may exceed 2.25 A (SR:3103, UNVERIFIED). More trains are then met by more districts and outputs (C.3.4), not a larger output: a booster above 5 A drops the BD20 to 2 turns (P5-407). (2) The district bus rule passes the coin test with margin up to the 41 m single run to the oval's far end (0.68 ohm, SR:3104 item 3; L-119); longer runs are not computed and rail resistance is not known (UNVERIFIED). Waits on joe-braun-FLOW's site measurements (D-600): the full-size run lengths. Every DCC tap of a district is at its bus's single far end (D-412; P5-403; SR:3088), so extending a bus moves every tap of that district. This report's reading: track added beyond the build-out is fed as a new district with its own run from the enclosure, which needs an output (C.3.4). Feeder size is in C.3.8.

#### C.2.6 The track power stop, the master e-stop and the station e-stops

**What is decided.**

1. D-441 (07:14 UTC 2026-12-21 (00:14 Vancouver, UTC-7)): a latching TRACK POWER STOP is fitted and proven on the bench before the first live run, wired so that release cannot restore stored loco speeds. After a trip the district latches off, EX-RAIL sets its locos to speed 0, and power returns only on a person's command (no automatic retry). A CSB1-side Pi-alive expiry in EX-RAIL stops every loco when the Pi stops refreshing it.
2. D-509 (02:03 UTC 2026-12-22 (19:03 Vancouver 2026-12-21, UTC-7)): an e-stop at every station (elevator, unloader, lift, fridge, hatches, BOS) and a master e-stop for layout power. No e-stop runs through the Pi. Each station's e-stop removes that station's motor power directly; the master drops track and station power.
3. D-518 (03:04 UTC 2026-12-22 (20:04 Vancouver 2026-12-21, UTC-7)): an e-stop button inside the wellness room, as one of the station e-stops; every delivery run is a supervised live test.
4. Positions on the full layout, paper only, at about 1.2 m above the floor (FS:699-706): station e-stops ES1 loading station; ES2 unloading, wall lift and BOS-1; ES3 hatch 1; ES4 hatch 2; ES5 inside the wellness room. Layout candidate C3 adds reach stops ES6 at the oval's west end and ES7 near X 40, so that a button is within reach from any point (L5; FS:703-704). Phase 1 has ES1 to ES5 and the master only (SR:3070). The master e-stop is at the control enclosure. Waits on joe-braun-FLOW's site measurements (D-600): the positions on site.
5. The test oval today: one person and no e-stop are allowed (CLAUDE.md:56-57). The only stop that does not depend on the Pi is a hand on the track power cut (CLAUDE.md:66-70; docs/supervised-drive.md). Its physical form before the fault is not recorded (SR:467). Staffing of live runs under D-580 (one person for any testing) is set out in C.4.1 principle 5.
6. D-574 (Q-197 PQ-501 (a), 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)): KITT LINK shows e-stop states as an indication only, never a stop path through the Pi (D-509). Station states come from each Rev H's existing J6 input over its J5 link, with no new contact. The master stop and the track power stop each get a second contact block, apart from the stop contacts, as one NC contact into one hut 0 Mega input: pressed or a broken wire reads PRESSED, a stale hut 0 Mega reads UNKNOWN, and the Pi only refuses a start while a stop reads pressed or unknown (HW-6; SR:3756, :3956). UNVERIFIED under D-527 (SR:3856, :4054; no e-stop part is chosen): the contact blocks, the contact current and a low-level contact rating, two free hut 0 Mega inputs, and whether hut 0 Mega (psu_mega) stays powered when the master is pressed. BOS-1, the hatches and the wellness room stop are not on a Rev H and have no reporting path yet.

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
- A station e-stop stops its own machine, not the train (P5-308). Trains are stopped by the master, by the reach e-stops ES6 and ES7 on the full build-out (candidate C3), and by the people supervising the run (C.4.1 principle 5). Phase 1 has ES1 to ES5 and the master only; e-stop reach along the kitchen legs is not shown and no reach distance is defined (P5-414, MAJOR: add an e-stop ES-K at the kitchen or lockers if the reach rule needs it; size the master relay for three DC contacts, one per CSB1 at full build-out).
- A welded master relay contact leaves power on: the master relay needs monitoring (SR:2760).
- The e-stop loop on the full layout is about 112 m of conductor, about 5.9 ohm on 22 AWG (SR:1622). Waits on joe-braun-FLOW's site measurements (D-600): the loop length on site. Whether the master also drops the 12 V node supplies waits for this report (D-577; C.3.6).

**Expansion (D-569).** Growth adds e-stops, station relays and master contacts:

- **Master relay contacts.** P5-414 sizes the master relay for three DC contacts, one per CSB1 at full build-out (two in phase 1). D-501 growth needs a fourth CSB1 or an 8874 shield (SR:3102); each board's DC lead needs its own contact (PA-1, P5-414), and on this report's reading so does a shield's own J201 supply lead (tracks C and D; P-12, SR:1338). **D-569 changes this recommendation:** size the master relay or contactor for at least four DC contacts (one spare pole beyond the build-out), or choose a scheme that adds contacts without replacing the relay. The relay is not chosen or priced, so the spare pole's cost is not known. Each contact must still be DC-rated and the relay monitored (SR:2760). C.3.1 (Q-181) points here. The two D-574 status contacts (item 6) are one per stop and do not grow with the layout.
- **Reach e-stops.** L5 asks for a stop within reach from any point (FS:200). The staging table adds one at the U-turn end for stage A and one at the arrival leg for stage B (SR:3081-3082); each route extension needs the same check once the reach distance is defined (U-414); the count at full build-out is "8 or more" (SR:3286). The loop (about 112 m of conductor at full build-out, L-93) grows with each e-stop; loop current and relay coil are not designed, so its headroom is UNVERIFIED.
- **Station relays.** One relay per station, de-energised = stop (PA-30), adds one relay and its contacts per added station or BOS unit and sets no ceiling. Each added Rev H board needs its own J6 contact (PA-30) and reports its e-stop state over its own J5 link with no new contact (D-574; SR:3855).

#### C.2.7 What the physical audit found not possible or unsafe as drawn (power)

From the audit summary (SR:1304-1312) and the power sums (SR:1598-1622):

| Finding | What is wrong | Change needed |
|---|---|---|
| PA-1 (SAFETY) | Stop on the CSB1 DC input does not latch | C.3.1 |
| PA-2 (SAFETY) | Booster can draw about 10 A through a 5 A jack | MAX_CURRENT 2250 mA or less per output |
| PA-3, J-1 (SAFETY) | Turnout node keep-alive part (2N7000, 200 mA) cannot switch the servo (about 1 A stall) or the lamp rail; the servo has no supply part | A G2R-2 DC5 relay contact after a dedicated 5 V accessory regulator per node, coil switched by the keep-alive timer. D-579: the servo supply is switched per move; part and pin UNVERIFIED (C.3.2). D-585 (PQ-121 (a)): the keep-alive-switched lamp rail meets D-397 addition 2 once the datasheet confirms the TBD62083 input pull-downs (UNVERIFIED) |
| PA-4 (SAFETY) | Cutting Rev H motor power removes holding torque and does not open the unloader plates | D-540 mechanisms |
| PA-22, J-10 (MAJOR) | 12 V node supply undersized; its over-voltage protection latches until re-plugged | C.3.2 |
| PA-24 (MAJOR) | Booster RailSync input resistor overdriven at 12 to 16 V | External series resistor at J110, about 1.8 k, 0.25 W (about 4.8 mA at 15 V, computed) |
| PA-26 (MAJOR) | The command-station district detectors (test oval, D-440) have no 5 V supply and no designed read path | Separate floating 5 V supply, 3.3 V pull-ups and an edge-counting input on a free GPIO (D-440; the same constraint applies to PQ-403 (b) at full size) |
| PA-31 (MAJOR) | Rev H has no bulk capacitor ahead of J2; a live-plugged supply, or J2 run out to a distant e-stop, can ring toward the 38 V limit of its regulator (not measured) | Switch the 24 V supply on its mains side; scope VIN at hot-plug; bulk capacitance or a TVS at VIN in a later revision if needed. This bears on how a station e-stop opens J2 |
| PA-40, PA-41 (MAJOR) | No full-size 12 V distribution or GFCI design | C.3.3, C.3.5 |
| PA-15 (MAJOR) | Nine to twelve USB devices on four Pi ports; the 5 A supply is required | Self-powered hub of 7 or more ports |

**Expansion (D-569).** Most changes in this table are per item and scale without a ceiling: PA-2 and PA-24 per added booster (MAX_CURRENT, the J110 series resistor), PA-3 per added turnout node (one G2R-2 relay, a 5 V accessory regulator and the D-579 servo switch), PA-4 and PA-31 per added Rev H machine (a D-540 mechanism, mains-side switching of its 24 V supply). PA-26 has a limit: each CSB1-side detector needs a free GPIO on its board (IO4, IO13, IO18 or IO26 without the 8874 shield, none with it, PA-26; L-34), and a board's pins do not grow, so detectors added with districts are limited by each board's pin plan (D.2.3). PA-1 is covered in C.2.6, PA-22 and PA-40 in C.3.2 and C.3.3. PA-15 also has a fixed count: hub H1 must take 6 to 9 devices, a self-powered hub of 7 or more ports, 9 with the hatch boards (L-5, SR:1433), and the beer chain's Rev H boards bring it to 7 to 10 (SR:2810), before any station or BOS unit added under D-501. **D-569 adds a condition to the PA-15 change:** choose the hub's port count from the device register with spare ports for added stations and BOS units, or plan a second station hub (H2, Q-184, D.2.7), rather than the minimum of 7. The hub is not chosen and no price is recorded. Every hub port still sits behind the Pi's own ports, so the hub is a single point of failure for every link on it (C.4.6).

#### C.2.8 Before the first power-on

The ordered list in SR:420-439 predates D-451. It is repeated with the changes of D-438, D-440, D-441, D-451, D-553 and D-574, and the booster steps of the physical audit. Nothing on it is done unless it says so.

**Decided** means an owner decision requires the step (the D-id is given). **Ron's proposal** means it comes from Ron's ordered list or a finding and no decision requires it. Under D-451 the owner declined Ron's condition 3 (protection fitted and tested, GFCI included, H2 settled), so Ron's proposals are not conditions for power to return unless the owner adopts them.

| Step | What | Tag |
|---|---|---|
| 0 | The open cards behind PQ-1 to PQ-8 are answered or recorded as deferred (SR:422). Today: PQ-1 and PQ-2 answered on Q-126 (D-451); PQ-6 on Q-128 (D-440); PQ-7 and PQ-8 on Q-127 (D-441); PQ-3 open on Q-129 ("Not yet", C.3.5); PQ-5 deferred to this report on Q-130 (C.3.9); PQ-4, which SR:422 does not list, open on Q-131 ("Not yet", C.3.10) | Ron's proposal (SR step 1) |
| 1 | USB isolators bought and fitted in line on CSB1 to Pi and hut 0 Mega to Pi (and gateway to Pi when the gateway is connected); each supply's 0 V confirmed floating; nothing on the Pi header (D-267). Note: the CSB1 and hut 0 isolators have no purchase yes and are on no order list (P5-20; finances.md C-4); the gateway isolator is on the D-403 order list; one BOS-1 isolator is approved for purchase (D-520). Delivery of any of them is not recorded | Decided (D-451 reading (1), confirmed on Q-141; D-267) |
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
| 11a | Booster CSB1 (districts A1 and A2, D-440): booster configuration written (BOOSTER_INPUT 32, Wi-Fi off, MAX_CURRENT 2250 mA or less per output, PA-2); external series resistor fitted at J110 (about 1.8 k, 0.25 W, PA-24); no turnout block on A1 or A2 until the booster trip latch of P5-110 is fixed (J-7; restore at the booster decided, PQ-104 (b), D-589, C.3.7). D-567 (JQ-8 (a)) puts the test oval's turnout blocks on the command station's main district | Ron's proposal (PA-2, PA-24, J-7); turnout blocks on the main district decided (D-567) |
| 12 | Plug in the feeders with T3 and T4 in the non-shorting position or the B5/B6 feeders off, no loco on the rails, and only roster locos nearby. Run the coin test at the far end of every block: it must trip, with short current at least twice the setting (P5-19) | Ron's proposal (SR step 14), applying D-307 (only roster locos) and D-323 (B5/B6 shorts) |
| 13 | Connect the hut 0 Mega through its isolator, on psu_mega | Ron's proposal |
| 14 | Power the 12 V node supply. The nodes come up red with track power off, and show aspects only with track power on | Ron's proposal |
| 15 | Locos last, programming track first: read CV29 on every roster decoder and clear bit 2 (analog mode off) | Decided (D-438: done at the first decoder programming session) |
| 15a | Read 645's CV122 from the decoder and turn off "remember current speed" (P5-3) | Ron's proposal |
| 16 | Before the first live lap or drive: the district latch and ONOVERLOAD handling, the D-306 CHECKED gate and S24, and the D-400 latch expiry. Before the test oval's first live run, on main: the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56), the link registry, the latch display and the core Alarms tab (PQ-503 (a)). Live lap testing with locomotives also waits for the train interlock | Decided (D-441, D-306, D-400, D-481, D-574) |
| 17 | On the full layout, in addition: GFCI fitted, TEST and RESET recorded, and the D-331 nuisance-trip test run with every planned load on | Decided (D-331, D-451, D-522 L7) |

**Expansion (D-569).** Steps 0 to 16: no effect; the advice stands. Step 17: this report proposes (Ron's proposal; no decision requires it) that the D-331 nuisance-trip test is repeated, and the leakage register (C.3.5) updated, each time supplies are added to a GFCI for growth, because each added supply adds leakage (P5-415).

### C.3 Open power items

Each item gives the question, why it matters, the options (how each works, pros, cons, effect on the rest of the design), Ron's advice and its D-527 status (whether the hardware as designed can physically do it). Options are quoted from the system-review.md entries named; the cards are the owner's dashboard cards. An item answered since draft 2 keeps its option table as the record and states the decision in place of the advice. Each item ends with an "Expansion (D-569)" paragraph: whether growth beyond the D-554 build-out (spare CSB1 outputs, supply margin, enclosure space, node count headroom) changes the advice, and any option or condition friendlier to growth, with its cost in CAD where recorded; safety and D-527 come first. The E.1 register entries point here for the options.

#### C.3.1 How the track power stop latches (SAFETY; Q-181, PAQ-1)

**Card status.** Q-181: the owner answered "Wait for stakeholder report" (06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7), D-533 list). Open.

**Why.** D-441 requires a stop that latches and cannot restore stored speeds on release. As drawn it does not (PA-1, C.2.6). This also decides how the master e-stop (D-509) acts on track power, because both open the same CSB1 leads. Under every option the stop's status contact for KITT LINK (D-574, C.2.6 item 6) is a separate contact block and indication only.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Relay stop, VBUS-open USB lead, KITT firmware build | The master e-stop and the TRACK POWER STOP de-energise a latching relay or contactor with a DC-rated contact in each CSB1 J201 lead, reset by a separate manual button. The command station's USB lead has its 5 V wire (VBUS) open, so every cut reboots the CSB1 into AUTOSTART POWEROFF (main kitt/ex-csb1/myAutomation.ino:206-208). The booster stays off because the command station sends no DCC. A KITT build of CommandStation-EX does not retry after an overload | Deterministic; meets D-441's release condition and its no-auto-retry rule | A custom firmware build to keep up with DCC-EX releases; the command station drops off the Pi's USB at every stop; relay and contact ratings to choose | KITT services treat every stop as a link loss (D-001); bench test of P5-2 after the D-451 conditions. At full size the command station reboots at every stop, so the wellness reversing district PD-2 boots as PROG and must have its mode set and locked at every boot (SR:3324; PQ-401 on Q-194, waiting for this report, D-577). The KITT build removes the overload retry but not the auto-reverse inversion of MAIN_AUTO (SR:3332) |
| (b) Relay stop and VBUS-open lead, stock firmware | As (a), without the firmware change | No custom firmware | An overload still re-energises the track 40 ms later, and the DRV8874 retries every 2 ms: D-441's no-auto-retry rule is not met | D-441 would need amending for overloads |
| (c) Cut the rail feeds instead of the DC input | Relay contacts in the track outputs | The CSB1 stays on USB | DCC returns with stored speeds on release, against D-441 | The P5-3 risk remains |
| (d) Wait for stakeholder report | Chosen on Q-181 | | | |

**Ron's advice.** (a) (SR:1809); stated with its reason in E.1.1, entry Q-181.

**D-527 status.** (a) and (b): possible with stated changes (relay and contact ratings, VBUS-open lead, and for (a) a firmware build), proven only by the bench test with USB connected (PA-1 action). (c): possible, but fails D-441.

**This report's reading (not a recorded note).** Stock CommandStation-EX 5.6.6 starts every output off (main kitt/ex-csb1/myAutomation.ino:201-203); the replacement boards' firmware version is unknown until it is read (H3), so power-off at boot is UNVERIFIED for them. Option (a) also needs its no-retry build flashed. Under D-553 (2) the KITT build is flashed after the first power-on, so the bench proof that D-441 requires before the first live run comes after that flash.

**Expansion (D-569).** The master relay's DC contacts (two in phase 1, three at full build-out, P5-414; a fourth for a fourth CSB1 or an 8874 shield's supply lead) and the spare-pole condition are set out once, in C.2.6. Option (c) would need a contact in every track output, two per CSB1. Under (a) an added booster stays off on a stop for the same reason as the first (the command station sends no DCC) and inherits P5-110 until the booster latch is fixed (C.3.7); under (b) the stock overload retry, which fails D-441, applies to every added output. Growth does not change Ron's advice; it adds the spare-pole condition.

#### C.3.2 The 12 V supply rule for the turnout nodes (SAFETY; Q-187 JQ-1, with Q-132)

**Card status.** Q-187: JQ-2 answered (a) at 22:28 UTC 2026-12-22 (15:28 Vancouver, UTC-7), as Ron advised (D-579); JQ-1 and JQ-3 were not picked and stay open (D-579; D-550: not chased). Q-132 (do D-403 and D-408 amend D-242 for the turnout nodes, and does hut 0 run on its own supply): the owner deferred it at 07:09 UTC 2026-12-21 (00:09 Vancouver, UTC-7), "wait until Ron is done ... Ron needs to propose a practical system after phase 5". JQ-1 and PQ-406 (C.3.3) are that proposal for the supplies.

**Why.** D-242 says every Arduino gets its own supply. D-403 approved "the 12 V accessory supply" in the singular, which makes the four turnout Megas one 0 V group: a barrier failure or a lead touching a rail would put track potential on the wiring of all four nodes, and nothing trips (P5-26). The four-node worst case is about 58.7 W (every servo stalled, every lamp lit, every reader field on) and the typical load about 20 W; the ordered GST40A12 is 40 W and would sit in its overload hiccup band, so all four nodes would cycle together (J-10). That is the safe direction, but it would happen in service.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) One GST60A12-P1J for T1 to T4 | One certified floating 60 W supply, a 2 A fast-blow fuse per node, after a bench measurement confirms the four-node worst case under about 48 W | One mains plug; matches PQ-10 (a) | 98 % of rating on the paper worst case, no margin; derating at 120 V not read | D-403 and D-408 recorded as amending D-242 for these nodes; one 0 V group |
| (b) Two GST40A12-P1J, two nodes each | Each supply feeds two nodes through fused radial pairs | About 73 % each on the paper worst case; one supply fault stops two nodes | Two mains plugs and twice the earth leakage; two 0 V groups, so a frog feed or BD20 lead between boxes on different supplies joins them | Pair the nodes so cross-box frog feeds stay within one supply (T1 with T4, T2 with T3) |
| (c) One certified supply per node (D-242 as recorded) | Four supplies | Full fault separation | Four plugs, four 0 V groups, more leakage on the GFCI | Every cross-box feed joins 0 V groups |
| (d) Wait for stakeholder report | | | | |

**Ron's advice.** (b), unless the bench-measured worst case is under about 48 W, then (a) (SR:2402); stated with its reason in E.1.3, entry Q-187. Given here only: for hut 0, Ron's reading on Q-132: the EPICAC lights from psu_mega (barrel 7 to 12 V), the LEDs from a separate 5 V supply, USB for data only.

**D-527 status.** The GST40A12 as ordered is not possible (40 W against 58.7 W). (a) and (b) are possible with a stated change (J-10). (c) is not assessed separately in item J.

**Same card, decided: JQ-2 (D-579).** Keep the Peco over-centre spring and power the servo only during a move, as Ron advised: with node power off or between moves the spring holds the blades, with no standing servo stall. The firmware and node wiring switch the servo supply per move, UNVERIFIED on the node as drawn (the 2N7000 cannot switch the servo and no servo regulator is chosen, PA-3, C.2.7); the switching part and its pin get a D-527 check before the build. JQ-2's options are in E.1.3.

**Same card, open: JQ-3, brown-out.** The Mega's stock brown-out reset is 2.7 V and it is specified only from 4.5 V. Options (set out in full in E.1.3): (a) brown-out reset at 4.3 V by fuse, written at the bench, with an undervoltage cut-off on each keep-alive timer; (b) a 4.3 to 4.6 V supervisor chip on each Mega reset and timer; (c) both. Ron advises (a): it closes the brown-out window with no new part. (b) and (c) name no supervisor part (UNVERIFIED).

**Expansion (D-569).** JQ-1 decides the test oval's T1 to T4; the full-size node supplies are PQ-406 (C.3.3). (a) at about 98 % of rating leaves no margin for an added node or node load; (b) at about 73 % per supply leaves about a quarter of each supply's rating; (c) adds one supply per added node. Growth favours (b) or (c), which matches Ron's advice. Prices of the GST60A12 and a second GST40A12 were not read on a seller page (SR:2593, :2615). JQ-2 and JQ-3 are per node and set no ceiling.

#### C.3.3 Where the full-size 12 V node supplies sit (MAJOR; Q-195 PQ-406)

**Card status.** Q-195 PQ-406: the owner answered "Wait for stakeholder report" at 22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7) (D-582; D-533 list), so it is an open question of this report. PQ-407 on the same card is decided (C.3.4).

**Why.** The location decides the receptacles, the GFCI points and the run lengths. The nodes are constant-power loads: on a shared 14 AWG zone run of 15 to 25 m, two worst-case nodes is the limit; 18 AWG over 20 m to three worst-case nodes has no operating point (P5-409). Phase 1 needs four GST60A12 (five with hut fans and 8 turnouts, SR:3282); full build-out seven (eight or nine with fans). Waits on joe-braun-FLOW's site measurements (D-600): the run lengths, receptacle positions and enclosure position on site.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Central at the enclosure | 4 (phase 1) to 7 (full; 5 and 8 to 9 with hut fans, SR:3533) GST60A12 on the enclosure GFCI; 14 AWG zone runs with two worst-case nodes each; a 2 A fuse at each node | One GFCI point; works with D-542 (no new receptacles); supplies reachable for the over-voltage re-plug | 10 to 25 m runs; heat in the enclosure; leakage summed on one device (P5-415) | A raceway along the track for the 12 V pairs |
| (b) At K receptacles near node groups | Supplies at the receptacles at 2400 mm (FS:889) | Short runs | GFCI tests from a ladder (PA-41); no receptacle near T-W, T-L or T-A without new ones (D-542); several GFCI points | Depends on receptacle changes |
| (c) Wait for stakeholder report | Chosen on Q-195 (D-582) | | | |

**Ron's advice.** (a) for phase 1; revisit (b) for districts PD-4 and PD-5 once receptacles can change (SR:3537); stated in E.1.1, entry Q-195 (PQ-406).

**D-527 status.** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542).

**Linked.** If JQ-1 (c) (one supply per node) is chosen on Q-187, the supplies sit at the huts and need receptacles along the shelf. The phase 1 node count depends on Q-190, open under D-533 (D-568; E.1.5 shows the owner's superseded partial lean to (b), 8 turnouts); both cases are kept, and with 6 turnouts M-PD1 is needed. The supply count is 4 GST60A12 in phase 1 either way without hut fans, and 4 (6 turnouts) or 5 (8 turnouts) with them (SR:3192-3193).

**Expansion (D-569).** Headroom, re-checked against SR:3186-3196, SR:3212, SR:3236, SR:3282-3284 and P5-409:

| Quantity | Phase 1 | Full build-out (D-554, 14 turnouts) | Each step of growth beyond D-554 | Source |
|---|---|---|---|---|
| Nodes (turnout plus monitor and reader nodes) | 8 to 11 | 17 to 22 | One turnout node per added turnout (D-408) | SR:3065-3067 |
| Node load, worst case | about 99 to 133 W | about 221 to 247 W | about 14.7 W per added turnout node; about 5.2 W per reader or monitor node; about 4.3 W per hut with fans | SR:3186; P5-409 |
| GST60A12 supplies | 4 (5 with hut fans and 8 turnouts) | 7 (8 to 9 with hut fans) | One per two further worst-case turnout nodes (plus at most one 5.2 W node) on a shared zone run | SR:3192-3194; P5-409 |
| Load per zone supply against the 48 W (80 %) rule | Two worst-case nodes plus one 5.2 W node: the supply delivers about 37.0 to 39.0 W on 15 to 25 m runs | Same rule | Same rule; a third worst-case node per supply exceeds 48 W beyond about 15 m | P5-409; SR:3188 |
| 14 AWG zone runs | Z1 about 10 m, Z2 about 20 m, Z3 about 22 m, Z4 about 25 m (Z5 about 20 m with fans); about 80 m of pair (about 100 m with Z5) | 7 zones (8 to 9 with fans); about 150 to 180 m of pair | One zone run per added supply | SR:3212; SR:3284 |
| Run length checked | 15 to 25 m | 15 to 25 m | Runs longer than 25 m are not computed (UNVERIFIED); the oval's far end is about 41 m from E1 by a single run (L-119; FS:640). Waits on joe-braun-FLOW's site measurements (D-600): run lengths on site | P5-409; SR:3104 item 3 |
| CAN chain | about 28 m installed, 234 to 252 m allowed | about 64 to 71 m installed, 168 to 198 m allowed | CAN length is not the limit at 22 nodes; the chain extends only at its far end | SR:3206; P5-410 |

What growth needs under each option:

- **(a) Central.** Every added GST60A12 goes in the enclosure, which at full build-out already holds the Pi and its supply, three isolators, hub H1, the gateway, three CSB1 with three floating supplies, the master relay, terminal blocks TB-1 to TB-5, the PROG changeover, the 7 to 9 node supplies, the GFCI devices and possibly a UPS, with heat, ventilation and front access open (SR:3236). Each added supply adds a zone run from the enclosure, and track beyond the build-out's far end puts those runs past the 25 m that P5-409 checked. A radial pair per node takes about 45 W for three worst-case nodes per GST60A12, at about three times the cable (SR:3196).
- **(b) Local.** Supplies near the node groups keep runs short wherever the track is extended, but only where a receptacle exists. The layout study names two Phase II receptacles (near the arrival loop, about X 45, Y 30; a K receptacle near X 15, Y 24.5 for the oval's west end; FS:746, :756-757), and D-542 keeps every receptacle change out of the fit-out for now (Q-172 answered "neither for now"). Each local supply is a further GFCI point or a further load on a GFCI at 2400 mm (PA-41).

**Does growth change the advice?** The option stays: (a) for phase 1, (b) revisited for PD-4 and PD-5 once receptacles can change (SR:3537). D-569 adds two conditions:

1. The enclosure design leaves space, a heat allowance and GFCI capacity for more node supplies than the 7 to 9 of the build-out (one more per two further turnout nodes).
2. When receptacle changes are next possible (Q-172, D-542), the Phase II receptacles that the layout study names (FS:746, :756-757) are included, so that growth beyond PD-4 and PD-5 can use (b) with short runs instead of zone runs longer than 25 m from the enclosure.

Cost: not estimated (GST60A12 price not read on a seller page, SR:2593; enclosure not designed; receptacle work not priced). Safety and D-527 are unchanged: each run keeps the 2 A fast-blow fuse at each node's tee (J-13), and a run longer than 25 m is computed with its node load before use (UNVERIFIED until then).

#### C.3.4 The booster scheme at full size (MAJOR; Q-195 PQ-402)

**Card status.** Q-195 PQ-402: the owner answered "Wait for stakeholder report" at 22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7) (D-582; D-533 list), so it is an open question of this report. Same card, decided (D-582): PQ-407 (b), the test oval's two CSB1 and four node Megas move to phase 1 after the oval's tests pass (SR:3541), against Ron's advice (a) (keep the oval as the bench, buy new boards for phase 1); no new CSB1 boards are bought for phase 1 by this answer. Ron's notes: the oval then stops being the bench, so the firmware gates and later bench tests (for example the D-216 watchdog test and the booster trip fix P5-110) are done before the move or need a bench board then.

**Why.** One CSB1 has two outputs. The full layout's first-pass plan has five districts (PD-1 to PD-5) plus a RailSync feed and a programming track (SR:3086-3098). The owner asked on 2026-12-21 whether the full layout needs a second or third CSB1 as a booster. A booster adds no new turnout control path, because each turnout node takes its DCC from its own district's bus (D-412). The constraint is that a booster trip is not yet latched, reported or restored (P5-110; the restore method is decided, PQ-104 (b), D-589, but not built), and under J-7 no turnout block may be powered on a booster district until that is fixed.

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) CSB1 boosters, one per two districts | Phase 1 one booster, full build-out two; each takes RailSync from the command station through a series resistor and runs a KITT booster script; MAX_CURRENT 2250 mA or less per output | Same board as the oval, so a booster can be re-flashed as the command station; 4-turn BD20 sensitivity kept; one supply each | About 4.5 A per board, two districts sharing one jack and supply (U-420); booster restore not designed (P5-110; method decided, Q-164 PQ-104 (b), D-589); every turnout ends up on a booster output; RailSync checks (PA-24, PA-27) | Three CSB1 at full build-out; one master relay contact per board |
| (b) 8874 shields on booster CSB1 boards | Each booster gains tracks C and D on an EX-MotorShield8874 | Four districts per board | The shield covers the CSB1's RailSync, J111 and barrel jack positions (J110, J111 and J201), so stacking headers and clearance checks are needed (P-12); the shield's current-sense factor disagrees between sources (PA-58); the shield's jack limits C plus D the same way; BOOST on tracks C and D UNVERIFIED; one more supply per shield | Fewer boards, more supplies |
| (c) A commercial booster above 5 A with an electronic breaker per district | One booster, per-district breakers | One booster | The BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407); its RailSync input and breaker latching against D-441 UNVERIFIED; no part chosen | Detection rules change |
| (d) Wait for stakeholder report | Chosen on Q-195 (D-582) | | | |

**Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered (SR:3475); stated in E.1.1, entry Q-195 (PQ-402).

**D-527 status.** (a) possible with a stated change (PA-2, PA-24, P5-110, U-420); (b) UNVERIFIED (access to J110, J111 and J201, clearance, jack rating, BOOST on C and D); (c) not possible with 4-turn BD20 sensitivity.

**Interaction with a recorded decision.** D-567 (JQ-8 (a), confirmed by D-589 PQ-123 (a)) puts the turnout blocks on the command station's main district. At full size with one command station it cannot be followed: CS A is the RailSync feed and CS B is PD-2, which has no turnout. If PAQ-2 (b) is chosen (Q-183, deferred to this report), one district (PD-1 or PD-3) could move to CS A, at the cost that a short there drops every booster district after 100 ms (SR:3106, :3108; P5-127).

**Expansion (D-569).** Headroom, re-checked against the district plan (SR:3088-3109), the enclosure contents (SR:3236) and P5-406, P5-407 and P5-414:

| Quantity | Phase 1 | Full build-out (D-554) | Source |
|---|---|---|---|
| Districts | 3 (PD-1, PD-2, PD-3) | 5 (adds PD-4 at stage A, PD-5 at stage B) | SR:3080-3082, :3092-3096 |
| CSB1 boards (command station plus boosters) | 2 | 3 | SR:3102 item 1; SR:3261 |
| Outputs used | 4 of 4: CS A RailSync feed (no track), CS B PD-2 (MAIN_AUTO; PROG by changeover), booster 1 A PD-1, booster 1 B PD-3 | 6 of 6: as phase 1, plus booster 2 A PD-4 and B PD-5 | SR:3092-3098 |
| Spare outputs | None | None | SR:3102 item 1 |
| Current per output | 2.25 A or less on every two-output board; loco draw on the 255 ft route not estimated; a district with several sound locos and lit cars may exceed it (UNVERIFIED) | Same | SR:3103 item 2; PA-2 |
| District bus runs (14 AWG, one unbranched run each) | about 12 to 31 m | 12 to 31 m; the 41 m single run to the oval's far end also passes the coin test | SR:3092-3096, :3104 item 3; L-119 |
| RailSync load on CS A | about 4.8 mA (one booster) | about 10 mA (two boosters), against an output whose trip is amps | SR:3106 item 5 |
| RailSync pairs | under 0.5 m, inside the enclosure | same, to each booster | L-25; SR:3236 |
| Terminal blocks for district buses | TB-1 to TB-3 | TB-1 to TB-5 | SR:3236 |
| Master relay DC contacts | 2 | 3 | P5-414 |

What growth beyond D-554 needs:

- **More turnouts within existing districts.** No new output: each turnout node takes its DCC from its own district's bus (D-412) and its power from the 12 V node supplies (C.3.3). Each added turnout block on a booster district waits for the P5-110 fix, as every turnout in the plan does (J-7).
- **More track or trains, and so more districts.** Within the build-out, PD-4 (stage A) and PD-5 (stage B; SR:3081-3082) need booster 2 under (a), or a shield on booster 1 under (b). Beyond it a sixth district has no free output: under (a) a fourth CSB1 gives the sixth and seventh (SR:3102 item 1; SR:3356 recommends adding a booster for D-501 growth); under (b) a shield on a booster gives two; (c) is excluded by the 4-turn BD20 rule (P5-407). Track beyond the far end is fed as a new district (C.2.5). A district measured above 2.25 A (SR:3103 item 2) is again met by more districts and outputs.
- **One output without a new board.** Under PAQ-2 (b) (Q-183) CS A can feed PD-1 and RailSync together, freeing booster 1 B (SR:3106 item 5), at the safety cost that a PD-1 short drops every booster district after 100 ms (P5-127); this report does not offer it as the growth path.
- **Per added board, under (a).** About $190 CAD per CSB1 ($132.00 USD each; $380.85 CAD for two from the DCC-EX store, before tax, duty and shipping, D-384); one floating supply of 14 to 16 V (P-13, P5-19; not chosen, not priced); one master relay contact (C.2.6); one terminal block per added district; a RailSync pair under 0.5 m, so the board sits in the enclosure (L-25); the J110 series resistor (PA-24); MAX_CURRENT set (PA-2); the booster script and the P5-110 latch (C.3.7).
- **Per added shield, under (b).** About $57.70 CAD per shield (SR:955; Q-164 card), plus its own supply on its own J201 (P-12; not chosen); one master contact in that supply lead (this report's reading, C.2.6). Its fit on a CSB1 (J110, J111 and J201 covered), its jack rating and BOOST on tracks C and D are UNVERIFIED (D-527 status above).
- **Spare boards under PQ-407 (b) (D-582).** The oval's two CSB1 become phase 1's two boards, so while phase 1 runs no CSB1 is kept as a bench or spare unless one is bought; the third board (stage A) and a fourth for growth are bought when needed (about $164.00 to $173.11 CAD each, SR:3548, or about $190 CAD at the D-384 store price). This report's reading: a booster fault in phase 1 then has no board in hand to swap. Ron's advice on PQ-402, (a), is unchanged; PQ-407 (b) changes when boards are bought, not how districts grow.

**Does growth change the advice?** No. (a) stays Ron's advice and the expansion-friendly option: it is the only growth path whose D-527 status is possible with stated changes, it keeps every district at 5 A or less with 4-turn BD20 detection (P5-407), and a booster can be re-flashed as the command station (TI:69). (b) is cheaper per added pair of districts (costs above) only if its UNVERIFIED points pass a bench check. D-569 adds one condition to (a): the enclosure reserves a position for a fourth CSB1 and its floating supply within 0.5 m RailSync reach of CS A, sixth and seventh terminal block positions and a spare master relay pole (C.2.6), so that a sixth and seventh district need no enclosure rebuild. The reservation is not costed (enclosure not designed); using it later costs the board as above plus its supply and relay pole (not priced). The P5-110 fix stays the gate before any turnout block is powered, on every added booster district.

#### C.3.5 GFCI grouping (SAFETY, MAJOR; Q-129)

**Card status.** Q-129 (PQ-3): the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** Q-129 decides the grouping and the number of GFCI devices only: D-522 L7 already requires GFCI on the full layout. A Class A GFCI trips at about 4 to 6 mA (UNVERIFIED, P5-415). Candidate loads are two or three CSB1 supplies, the 12 V node supplies, psu_mega, psu_acc, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). A trip drops everything on that GFCI at once, the Pi included. The relay box is unnamed and the refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Everything on one GFCI bar, compressor included | One GFCI device for every load | One GFCI point | A compressor trip drops the layout and the Pi (SR:343); all leakage summed on one device (P5-21) | One reset re-powers everything at once (P5-21) |
| (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies | Two GFCI points (main docs/full-size-layout.md:282-283) | A compressor trip does not drop the layout and the Pi (SR:343) | D-542 keeps the floor-level fridge GFCI receptacle out of the fit-out for now | The fridge stands near its own protected outlet |
| (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one | Register first, then split | Leakage kept under the trip level on each device (P5-21) | Each GFCI at 2400 mm needs a ladder for the monthly TEST (PA-41) | A 120 V leakage register is required before the count is fixed (P5-415) |
| (d) The compressor on an ordinary outlet | No GFCI for the compressor | None recorded | Leaves a modified mains appliance unprotected (SR:343) | Conflicts with D-522 L7 and D-451, which require GFCI on the full layout |

**Ron's advice.** (b), with (c) if the register calls for it (SR:343); stated in E.1.1, entry Q-129. Given here only, PA-41 adds: a GFCI per receptacle group, the fridge on its own floor-level GFCI circuit, and N17 split as the electrician advises.

**D-527 status.** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).

**Expansion (D-569).** Every supply added for growth adds leakage to its GFCI; at full build-out the GST supplies alone may reach about 2.6 to 3.4 mA (P5-415, UNVERIFIED). Under (a) one device reaches its limit first and every added load makes nuisance trips more likely; (c) scales, since the register shows when a further split is needed and D-522 L7 leaves the number of devices open. The advice stands; the register is kept up to date as loads are added, with the nuisance-trip test repeated (C.2.8). The layout study's Phase II receptacles (C.3.3) would be further GFCI points under (c). A plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (SR:39; P5-20).

#### C.3.6 Whether the master e-stop also drops the 12 V node supplies (SAFETY; Q-194 PQ-404)

**Card status.** Q-194: the owner answered every part "Wait for stakeholder report" at 22:23 UTC 2026-12-22 (15:23 Vancouver, UTC-7) (D-577; D-533 list), so PQ-404 is an open question of this report. Work continues without it; no full-size wiring, reversing hardware or turnout placement is fixed until the report's answers (D-577).

**Why.** D-509 drops track and station power. It does not say whether the turnout and monitor nodes, and so their servos, lose power (item J gap G13, SR:2611).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Nodes stay powered | The master opens the CSB1 leads and the station relays only | Nodes keep reporting on CAN; dead districts already force signals red and drop lined confirmation (D-412); the servo is powered only during a commanded move (JQ-2 (a), decided, D-579) | A node fault can still move a servo during an e-stop | None on node design |
| (b) Nodes off too | Master contacts also open the 12 V supplies (mains or DC side) | Every motor in KITT stops | Every e-stop makes all nodes silent (all blocks unknown) and invokes the node passive state (J-5); restart inrush (J-36); more contacts on the master (4 to 9 supplies) | Longer restart procedure |
| (c) Wait for stakeholder report | Chosen on Q-194 (D-577) | | | |

**Ron's advice.** (a), with servo power only during moves (JQ-2 (a), now decided, D-579) (SR:3506); stated in E.1.1, entry Q-194 (PQ-404).

**D-527 status.** Both possible; (b) needs master contacts rated for the supplies.

**Expansion (D-569).** Under (b) the master needs one more contact per node supply added (4 to 9 before growth), and with local supplies (C.3.3 (b)) contacts away from the enclosure (this report's reading); under (a) growth adds nothing to the master. The advice stands; growth adds to the case for (a).

#### C.3.7 Restoring a booster district after a trip (SAFETY; decided: D-589, Q-164 PQ-104)

**Card status.** Q-164: answered at 23:12 UTC 2026-12-22 (16:12 Vancouver, UTC-7) (D-589): PQ-104 (b), PQ-116 (a), PQ-117 (b) and PQ-123 (a), each as Ron advised; PQ-111 "Wait for stakeholder report" (D-533 list), so it is an open question of this report. Q-164 is otherwise fully answered. Included because PQ-104 sets how D-441's district latch works on the booster districts.

**Why.** D-441 says power returns only on a person's command. The booster sees only RailSync, so it cannot tell a person's restore from a reconnect, and the documented booster script re-powers on RailSync by itself (P5-110).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Restore from the command station | A person switches track power off and on at the output that feeds RailSync, with every loco e-stopped first | No extra hardware at the booster | Also drops and restores the command station's main district (and the programming track if the whole board is cycled); a supply cycle may reset the CSB1 (with USB through the isolator: UNVERIFIED); meets D-441 only with that output's auto-retry disabled (PQ-111) and the RailSync pair fixed in place | Ties every booster restore to the command station |
| (b) Restore at the booster | A person presses the booster's own reset button (SW101) or a wired reset, with every loco e-stopped first; the booster script must not power on from RailSync alone | The restore is tied to a person at the booster; the main district and programming track are not touched | Whether EX-RAIL on the booster can hold its outputs off until a local input is UNVERIFIED | A reset button within reach of each booster |

Restoring automatically when RailSync returns would conflict with D-441 and is not offered (PQ-104, SR:901-906).

**Decided (D-589).** (b), as Ron advised: restore at the booster's own reset button, with the booster script holding its outputs off until then, so that power returns only on a person's command (D-441). Ron's condition stands: a bench check must show the booster holds its outputs off until the local reset; otherwise (a) (SR:906).

**D-527 status.** Not stated in PQ-104. The reset button SW101 is on the board (main hardware/parts/ex-csb1.toml:26); whether the booster script can hold its outputs off is UNVERIFIED until the bench check. Under PQ-407 (b) that bench check is made before the oval's boards move to phase 1, or on a bench board then (D-582; C.3.4).

**Expansion (D-569).** Under (b) each added booster brings its own reset button, which must be within reach; if the bench check fails and (a) applies, every booster restore also drops and restores the command station output that feeds RailSync, whatever the number of boosters. The decision stands.

**Other parts of the same card.** Q-164 also decided PQ-116 (a), a district counts live only on valid decoded DCC packets (D.2.12; C.2.1), PQ-117 (b) (below) and PQ-123 (a), rename the districts, which confirms D-567 JQ-8 (a), for example CS-MAIN and CS-PROG (D.2.11). PQ-111 (MAJOR, P5-127) waits for this report; it is summarised below and set out in full in D.2.3. The register entries are in E.1.1.

**PQ-111, where RailSync comes from (MAJOR; Q-164, the same question as Q-183 PAQ-2).** Open: both cards wait for this report (D-589; D-539). The options are set out in full in D.2.3, the one entry for them, with how each works, pros, cons, effect, D-527 status and the command station pin budget: (a) = PAQ-2 (a), an 8874 shield on the command station with track C as the dedicated feed (about $57.70 CAD, or $0.00 CAD if owned; SR:955); (b) = PAQ-2 (b), RailSync from B2's terminal with B2's auto-retry disabled, recorded as a departure from D-412, so a B2 short or a RailSync pair fault stops all three districts after 100 ms; (c) Q-128 option B, which removes district B2 and replaces D-440. Ron's advice: the physical audit's PAQ-2 (b) for the test oval, revisited with the full-size district plan (PA-40; system-review.md:1819); step 2 had advised (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c) (system-review.md:959). The Q-183 card states that its answer settles PQ-111 too. Since D-587 (Q-163, as Ron advised; D.2.1, D.2.2) route c is not used and block occupancy uses no CSB1 input; route c may be studied again once the CSB1 schematic of the board in hand and this RailSync choice settle whether GPIO 16 and 17 are free.

**Expansion (D-569), PQ-111.** D.2.3 governs: growth supports PAQ-2 (b) on the test oval, and the advice stands. The shield leaves only I2C for later inputs (PA-25); (b) leaves about 5 pins after route c and three detectors (P5-301; UNVERIFIED, U-301; not recomputed here for route c not being used under D-587). At full size added districts come from boosters (C.3.4), each adding about 4.8 mA on CS A's RailSync output (SR:3106 item 5).

**PQ-117, what the command station does when a district goes dead (SAFETY; Q-164; decided, D-589).** From system-review.md:999-1006 and E.1.1.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Stop trains in and towards that district only | The interlock note's handler (turnout-interlock:494) | Least disruption | EX-RAIL has no map of which loco is in which district, so the stop may miss a train; a district with power and no DCC stops its locos only when power is removed (P5-109) | Needs a loco-to-district map first | EX-RAIL behaviour on the command station; no new connection (this report's reading, as E.1.1) |
| (b) E-stop every loco and power off the dead district's output | EX-RAIL sends an e-stop to every loco and turns that output off | Stops every loco DCC can still reach and removes power from those it cannot | Every train stops for one district's fault | Restart is a person's command (D-441) | As (a) |
| (c) Power off every output | All districts lose power | Removes power from every loco | Every train on every district stops for one district's fault | Not stated in the record | As (a) |

Decided (D-589): (b), as Ron advised, until EX-RAIL knows which loco is in which district. Ron's advice then reviews (a) (system-review.md:1005).

**Expansion (D-569), PQ-117.** (b) and (c) need no loco-to-district map and work for any number of districts; with more districts and trains (D-501), (b) stops every train for one district's fault and (c) also removes power from every district. (a) disrupts least but needs the map, which grows with every district and train. The decision provides for that ("until EX-RAIL knows"); growth does not change it, because (b) stops every loco DCC can reach until the map exists (safety first).

#### C.3.8 Feeder wire size (decided: D-566, Q-191)

Decided 20:13 UTC 2026-12-22 (13:13 Vancouver, UTC-7): **20 AWG accepted where Cirkitt's check shows WARN** (rating UNVERIFIED), against Ron's advice of 18 AWG. 24 AWG stays a FAIL and is not used; 22 AWG (OK at its 5.00 A limit, no margin) was not picked. Conditions recorded with the decision: Cirkitt's check still reads WARN for 20 AWG; the real rating of the cable actually bought (insulation temperature, stranding, bundling with the return) is confirmed from the maker's datasheet before installation (D-527); the CEC governs in BC, which is not confirmed here (UNVERIFIED). The check's trip ceilings follow NEC 240.4(D), a US reference (Q-191 card).

**State of the check.** The check is on main. PR #242 (SAFETY S58, the DCC checks over the whole feeder path) was approved by the owner at 388ef24 (D-588) and merged as d8878c8 at 23:33:58 UTC 2026-12-22 (16:33 Vancouver, UTC-7) (D-591). PR #244 (SAFETY S59, per-wire checks) merged as 7ee8490 at 23:43:46 UTC (16:43 Vancouver, UTC-7) (D-594, D-597); it marks mains wires NOT CHECKED, so the check says nothing about 120 V wiring. Q-192 (SAFETY) was answered (a) at 22:25 UTC (15:25 Vancouver, UTC-7), as Ron advised (D-578): a check setting looser than its recommended range is refused, with loose-side hard limits at the range ends (short_margin 2.0; the full list is in D-578); a stricter value is accepted and flagged on every report. Under option (c), not chosen, short_margin could have gone down to 1.0 and removed the WARN band that D-566 relies on (Q-192 card); under (a) that band stays. PR #250 (SAFETY S61, the check thresholds as settings with these limits) was approved at 11539b3 (D-601) and merged as d1eee08 at 00:52:19 UTC 2026-12-23 (17:52 Vancouver 2026-12-22, UTC-7) (D-603); the answer also approved the recommended ranges and defaults (D-557, D-578). B.5 gives the review records. A Cirkitt mains identification and an ERC voltage-domain check are follow-ups that D-612 opens (Ron's reading of the owner's go to advance Cirkitt; handoff/ron.md:128 item 9 (a)); each PR still needs Ron's review and approval under D-605, or the owner's for SAFETY and MAJOR. #257 (SAFETY: Cirkitt checks of a board's 5 V regulator heat and USB back-feed, the regulator check salvaged from #120) merged as d8a6d86 at 02:41:25 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) (D-618); the owner's approval also covers its three settings, all UNVERIFIED: rail_v_tolerance_pct 5 % (range 2 to 10 %), regulator_warn_share 0.5 (0.25 to 0.75) and regulator_example_v 9 V (7 to 12 V). #258 (SAFETY, R-12) merged as bd22de0 (D-623): the Mega's port comes from one /dev/serial/by-id setting, and the by-id name stays UNVERIFIED until read on the new Pi. Neither was re-read for this section (B.5.4).

**Expansion (D-569).** No effect; the decision stands. Feeders are under 1 m each, 3 to 7 per block (L-115, L-121; SR:3209), so added blocks add feeders of the same size, each graded against its output's trip. The decision rests on every district staying on a CSB1 output (5 A or less): a commercial booster above 5 A (C.3.4 (c), not advised, P5-407) would need the feeder size checked again.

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

**Expansion (D-569).** No ceiling; the advice stands. Each added supply adds a register entry (P5-20), and its leakage feeds the GFCI register (C.3.5).

#### C.3.10 The old Pi supply (SAFETY; Q-131, PQ-4)

**Card status.** Q-131: the owner answered "Not yet" (07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7)). Open.

**Why.** D-401 adds the official 27 W supply unless the old CanaKit supply (model not recorded) passes H6. The old supply was in the fault path. A supply can power up correctly with a degraded internal insulation barrier, and no H6 step tests that (P5-12).

| Option | How it works | Pros | Cons | Effect on the rest of the design |
|---|---|---|---|---|
| (a) Buy the official 27 W supply and retire the old one | New supply, about $18.68 CAD (Q-131 card) | Removes a supply from the fault path whose isolation cannot be tested | Small cost; the 27 W product page names no certification mark and its conformity documents were not read (P5-22) | The Pi is earthed only through a 3-prong display cord, if any, because the 27 W supply has a two-pin plug (PA-56) |
| (b) Reuse the old supply if it passes H6 | H6 functional check, then reuse | No purchase | H6 cannot test internal isolation (P5-12) | Model and earthing still to be recorded |

**Ron's advice.** (a), replace the supply (SR:348; Q-131 card); stated with its reason in E.1.1, entry Q-131.

**D-527 status.** Both possible. For (b), the old supply's model and rating are not recorded (P5-12: "model not recorded"), so whether it meets the 5 A that PA-15 requires (a 3 A supply does not work, SR:1656) is UNVERIFIED; L-1 states the check: the old unit only if the replacement Pi reads max_current 5000 with it after H6 (SR:1429).

**Expansion (D-569).** No effect; the advice stands. USB devices added with growth go on a self-powered hub with its own supply (PA-15; C.2.7), not on the Pi supply. (a) gives the known 5.1 V 5 A rating PA-15 requires; (b) leaves it unknown.

#### C.3.11 Summary of the power items

The advice and the D-569 conditions are stated once, in the item named; this table gives the status and the option only.

| Item | Card | Status | Ron's advice or the decision |
|---|---|---|---|
| Track power stop latch | Q-181 (PAQ-1) | Open: waits for this report (D-533) | (a); relay sizing in C.2.6 (C.3.1) |
| Node 12 V supply rule | Q-187 (JQ-1), Q-132 | Open; Q-132 deferred to Ron's proposal | (b), or (a) if measured under about 48 W (C.3.2) |
| Servo holding | Q-187 (JQ-2) | Decided (D-579) | (a); switching part and pin UNVERIFIED (C.3.2) |
| Brown-out | Q-187 (JQ-3) | Open | (a) (C.3.2; E.1.3) |
| Full-size node supply location | Q-195 (PQ-406) | Open: waits for this report (D-582) | (a) for phase 1, (b) revisited for PD-4 and PD-5; D-569 conditions (C.3.3) |
| Booster scheme | Q-195 (PQ-402) | Open: waits for this report (D-582); PQ-407 (b) decided, the oval's boards move to phase 1 | (a), P5-110 fix as a gate; D-569 reservation for a fourth CSB1 (C.3.4) |
| GFCI grouping | Q-129 (PQ-3) | Open ("Not yet"); GFCI on the full layout already required (D-522 L7) | (b), (c) if the register calls for it (C.3.5) |
| Master e-stop and node supplies | Q-194 (PQ-404) | Open: waits for this report (D-577) | (a) (C.3.6) |
| Booster district restore | Q-164 (PQ-104) | Decided (D-589) | (b), subject to the bench check; otherwise (a) (C.3.7) |
| RailSync source | Q-164 (PQ-111) = Q-183 (PAQ-2) | Open: waits for this report (D-589; D-539) | PAQ-2 (b) for the test oval (C.3.7; D.2.3) |
| Reaction to a dead district | Q-164 (PQ-117) | Decided (D-589) | (b) until EX-RAIL knows which loco is in which district (C.3.7) |
| Certified products only | Q-130 (PQ-5) | Deferred to this report (Q-130); Q-012 "Not yet" | (a), before the first power-on (C.3.9) |
| Old Pi supply | Q-131 (PQ-4) | Open, "Not yet" (Q-131) | (a), replace it (C.3.10) |
| Feeder wire size | Q-191 | Decided (D-566): 20 AWG where WARN; the check is on main (#242, D-591; #244, D-597); looser settings refused (Q-192 (a), D-578; #250, D-603) | Ron had advised 18 AWG (C.3.8) |

**Expansion (D-569).** Each item's own Expansion line governs. Other D-569 points in this section: the hub port count (C.2.7), track beyond the build-out fed as a new district (C.2.5) and the repeated nuisance-trip test (C.2.8).

### C.4 The fail-safes and safety considerations

#### C.4.1 Safety principles

These rules apply to every part of KITT. Each is a recorded decision or a rule in main's CLAUDE.md.

1. **Unknown counts as occupied** (D-001; CLAUDE.md:40-41). Nothing automatic enters an occupied or unknown block, in any mode. An ambiguous sensor state means STOP and alert. Unknown turnout clearance counts as fouled (CLAUDE.md:42-43). D-567 (JQ-5 (a), 20:17 UTC 2026-12-22 (13:17 Vancouver, UTC-7)): a block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent. D-587 (Q-163 PQ-115 (a)): an expiring 'block clear' latch per block, set by the Pi; with the Pi offline every block counts occupied and nothing runs.
2. **No separation by timing** (D-222). Two trains are never kept apart by timing alone; two-train runs wait for per-block detection. In the beer chain design every release between a train and a machine is a sensor or a person (Ron's step 3 design, review/phase5-steps-3-5/step3-beer-chain-safety.svg (OUT OF DATE in part, see List of figures); D-425, D-510 (2)); this extension is a design rule, not a separate decision.
3. **Every stop works without the Pi** (D-509). No e-stop, stop or power cut is wired to the Pi or decided by KITT LINK. KITT LINK is not a safety device (CLAUDE.md:75); it shows e-stop states as an indication only (D-574, C.2.6 item 6). The CSB1 is the sole authority for track power and motion (D-001).
4. **Passive safe states** (D-540). Every machine has a passive safe state proven with power removed: a spring or weight opens the unloader plates; a brake, self-locking stage or counterweight holds the elevator, the wall lift and the fridge barrel; each is shown under rated load with 24 V removed before any motor run.
5. **People on live runs** (CLAUDE.md:56-58; docs/SAFETY.md:61-63; D-518). As written on main: the full layout needs two people and e-stop access for every live test, with start and end announced; on the test oval one person is allowed and no e-stop is required. Ron reads D-441 and D-509 as applying on the test oval too (P5-502), to confirm with the owner (A.1.2). Every delivery run is a supervised live test; the person answers the checklist, ON and GO prompts (D-498). **D-580** (Q-196 PQ-502, 22:15 UTC 2026-12-22 (15:15 Vancouver, UTC-7)): one person for any testing, against Ron's advice (a), an operator and an escort. The one person must stay within reach of a hardwired e-stop for the whole run (D-509; none through the Pi), so on the full layout that person walks with the train; a camera is not a stop. Open: whether it also covers supervised delivery runs that are not tests (D-518 records every delivery run as a supervised live test). The owner's words, Ron's reading (to confirm with the owner), Ron's notes, the scope options and the CLAUDE.md wording PR (the owner's own approval, D-605; not written yet) are stated once, in E.1.6, entry Q-196. Until the wording PR merges, CLAUDE.md:56-58 stands. Other staffing mentions in this section refer here.
6. **Power ban** (D-215, D-451). Nothing is powered until the conditions are met, and each power-on needs a yes from the owner or the person at the hardware. D-616 (Q-198, SAFETY, 02:01 UTC 2026-12-23 (19:01 Vancouver 2026-12-22, UTC-7)) allows one bench-only exception: the Glacier Station unloader may run its motor on the bench before the USB isolators are fitted, on the owner's condition 'not connected to the pi'. Ron's reading of the condition, with the standing rules it lists (D-540 safe state shown first, D-535, a person at STOP, a yes at the bench for each power-on), is item 3 under "Owner to confirm" at the start of Section E.
7. **USB only to the Pi** (D-267). Nothing on the Pi's header pins; every Pi link behind an isolator.
8. **No live laps with locomotives** until the train interlock is developed (D-481).
9. **Debug mode never bypasses** the e-stop, the stop sequence or power-off on a fault (CLAUDE.md:49-50; D-510 (3)).

**Expansion (D-569).** No effect; each principle applies to every added train, track section, station and BOS unit, and none sets a size limit. Principle 2: a second train running needs per-block detection on every block it uses (D-222).

#### C.4.2 The layers

![Figure C3. KITT fail-safe layers: what acts, whether it works with the Pi offline, and its status](fig/C3-failsafe-layers.svg)

Figure C3: fig/C3-failsafe-layers.svg. The stage-by-stage view of the same protections along the beer chain is in review/phase5-steps-3-5/step3-beer-chain-safety.svg (OUT OF DATE in part, see List of figures).

The layers, from the most direct to the one that depends most on software:

1. **Hardwired e-stops.** A person opens a circuit by hand. Master: track and station power. Station: that station's motor power (D-509, D-518).
2. **Track power stop.** Latches track power off; release cannot restore stored speeds (D-441).
3. **District latch after a trip.** A tripped district stays off until a person restores it (D-441).
4. **CSB1 Pi-alive expiry and lined-latch expiry.** EX-RAIL on the CSB1 stops every loco when the Pi stops refreshing it; a route set by the Pi expires on its own (D-441, D-400). The Pi-alive expiry stops a hand-driven train when the Pi stops; the lined-latch expiry does not (I-19, I-7). Under D-587 the Pi sets 'lined' with the D-400 expiry (no route c), and a 'block clear' latch per block, set by the Pi, also expires: with the Pi offline every block counts occupied and nothing runs.
5. **Turnout node keep-alive.** A hung node goes passive: servo, lamps and frog feed off, points on the spring, signals dark or red (D-397, D-329, D-412). The servo is powered only during a move (D-579); the lamp rail is keep-alive-switched with the driver inputs pulled down (D-585, PQ-121 (a); datasheet check open). The lamp driver (KQ-1) waits for this report (D-585; C.4.8).
6. **Track cut-outs.** A siding section dead unless its machine is in the safe position (D-506; PQ-301 proposed, waiting for this report, D-583).
7. **Passive safe states.** Machines hold or open with no power (D-540).
8. **Pi checks.** Occupancy from fresh detectors, a block occupied while a turnout in it is not lined, its frog is dead or its node is silent (D-567), arrival checks, leg and hand-off gates (D-001, D-213, D-222, D-425).
9. **People.** Supervision, confirmations, e-stop reach (D-518, D-498; staffing under D-580 in C.4.1 principle 5).

A train driven by hand from the CSB1 console bypasses the Pi and every Pi gate (D-425, P5-39). It is stopped only by the e-stops and the track power stop (layers 1 and 2), a district trip (layer 3), the Pi-alive expiry when the Pi stops (part of layer 4) and the track cut-outs (layer 6). A further protection outside the layers is D-438: analog (DC) mode off on every decoder, so a steady DC level on a district cannot drive a loco past every software stop (P5-5).

**Expansion (D-569).** No effect; each layer is repeated per added item (layer 1 per station and reach point, C.2.6; layers 2 and 3 per CSB1 output, C.3.1, C.3.7; layer 5 per node; layer 6 per station siding; layer 7 per machine; layer 9 along a longer route, C.4.1 principle 5). Layer 3 on booster districts depends on the P5-110 fix, and every district added for growth is a booster district (C.3.4).

#### C.4.3 Stops that must work without the Pi or KITT LINK

From system-review.md step 5 (SR:3673-3685).

| Stop or protection | Decision | State | Covered in |
|---|---|---|---|
| Master e-stop: drops track and station power | D-509, D-522 L5 | Drafted only as one stop in a CSB1 DC lead (POWER.md on feature/control-enclosure); main records it as a placeholder (hardware/wiring/kitt-system.toml:74-85); does not latch as drawn; phase 1 reach along the kitchen legs not shown (P5-414) | PA-1; Q-181; P5-414 |
| Station e-stops (elevator, unloader, lift, fridge, hatches, BOS, wellness room) | D-509, D-518 | Not designed: one relay per station, contacts into each Rev H J2 and J6 | P5-40, PA-30 |
| Latching track power stop, proven on the bench before the first live run | D-441 | Not built | PA-1, P5-2 |
| District latch-off after a trip; power back only on a person's command | D-441; D-589 (PQ-104 (b)) | Not built; booster districts cannot latch or report until P5-110 is fixed; restore at the booster's reset button decided, subject to a bench check | P5-3, P5-110; C.3.7 |
| CSB1-side Pi-alive expiry; lined latches expire in EX-RAIL | D-441, D-400; D-587 (PQ-103 (A)) | Not built; needs one standing CSB1 writer. The Pi sets 'lined' with the D-400 expiry; no route c; runs through turnouts stay supervised until a Pi-independent source exists | P5-103; E.1.2 |
| Expiring 'block clear' latch per block: with the Pi offline every block counts occupied and nothing runs | D-587 (PQ-115 (a)) | Not built; BD20 detectors on the turnout Megas, reported on CAN; no CSB1 inputs | E.1.2 |
| Turnout node keep-alive: node passive, points on the spring | D-397, D-408; D-579 | Not built; the switch part is not buildable as drawn; the servo supply is switched per move, part and pin UNVERIFIED | J-1, J-5, PA-3 |
| Elevator track cut-out on cart at bottom, fail-safe | D-506, D-510 (1) | Not built | P5-13, PA-8 |
| Machine passive safe states, proven with power removed | D-540 | Not built | PA-4, PA-5 |
| Test oval today: a hand on the track power cut | Owner acceptance of 2026-12-11, not a D-id (CLAUDE.md:66-70) | The only Pi-independent stop on the test oval, for the supervised drive | docs/supervised-drive.md; P5-2, P5-4 |

Rules for KITT LINK that follow from D-509 and CLAUDE.md:75 (SR:3694-3698, rules 1 to 3): no stop is wired to the Pi or decided by KITT LINK; any e-stop state KITT LINK shows is an indication only, read from a contact on a board already on a Pi link (decided by D-574, PQ-501 (a); the form is in C.2.6 item 6); KITT LINK's software stops are labelled as software stops and never presented as the e-stop. D-574 (PQ-503 (a)) also sets the KITT LINK work needed on main before the first live run (C.2.8 step 16).

**Expansion (D-569).** No effect; each stop is per item (CSB1, station, node, machine) and is added with it. The master e-stop's contact count is the fixed quantity (C.2.6). Each added Rev H station reports its e-stop state over its own J5 link with no new contact (D-574; SR:3855); a station not on a Rev H (BOS units, the hatches, the wellness room stop) has no reporting path yet (UNVERIFIED, SR:3856).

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
| I-7 | Lined confirmation with latch expiry, IR foul check, reservation (D-249, D-400, D-001) | EX-RAIL with a Pi-set latch | Latch expires | No | Decided; not built. D-587 (PQ-103 (A)): the Pi sets 'lined' with the D-400 expiry; no route c |
| I-8 | Every block known EMPTY by a fresh BD20; no timing separation (D-001, D-213, D-222) | Pi dispatcher and EX-RAIL reservation | Reservation only; with the D-587 'block clear' expiry every block counts occupied | No | Decided; a cut section reads clear (P5-305). D-587 (PQ-115 (a)): BD20s on the turnout Megas, reported on CAN |
| I-9 | Fridge releases only after STATE ARMED | Pi | Nothing released | n/a | Sketch only; the protocol's example releases before ARMED |
| I-10 | Fridge door interlock, thermistor range fault, compressor minimum off time (D-437) | Fridge board | Yes | n/a | Decided; not designed |
| I-11 | Unloader moves only after the Pi confirms the train stopped; plates open and clear otherwise, proven by a fail-safe sensor (D-425, D-511 (3)) | Pi and unloader board | Plates stay open | No | Decided; "train stopped" undefined (P5-306) |
| I-12 | Not-home hold at the CSB1 or the station node, checked by every leg (D-511 (4)) | EX-RAIL | Yes, if a CSB1 input | Routes only | Decided; no CSB1 pin; how station holds reach the CSB1 (PQ-305) waits for this report (D-583) |
| I-13 | Next leg held until S7 reads clear (D-425) | Pi | No new leg | No | Decided |
| I-14 | Gondola at top and empty before the roll-off (PA-10) | Pi | Unloader does not start | n/a | Through the Pi only today; D-583 (PQ-303 (a)) adds a hardwired gondola-in-place check at the roll-off (I-27) |
| I-15 | Hand clear before the lift moves | Lift board | Lift stops | n/a | Decided in principle: D-583 (PQ-304 (a)), detect-and-release with a no-trap hold (C.4.5 H-2); design asked of riley316; parts UNVERIFIED (D-527) |
| I-16 | Hatch OPEN proven and fresh before entry; never closes on a train | Open (Q-155) | Open | Open | Deferred to task R-wall-hatch (D-502) |
| I-17 | Station e-stop: removes that station's motor power (D-509) | Relay per station into J2 and J6 (PA-30) | Yes | Not the train (P5-308) | Decided; not designed |
| I-18 | Master e-stop: drops track and station power (D-509) | Master relay | Yes | Yes | Decided; does not latch as drawn (PA-1, Q-181) |
| I-19 | Pi-alive expiry stops every loco (D-441) | EX-RAIL | Yes | Yes | Decided; not built |
| I-20 | No station moves after power-up or RESET until the Pi has confirmed the train state (D-510 (2)) | Station firmware | Nothing moves | n/a | Decided; the elevator firmware breaks it (PA-5, P5-304) |
| I-21 | A station debug mode never bypasses the hand and pinch protections (D-510 (3), D-504) | KITT LINK and firmware | n/a | n/a | Decided; not built |
| I-22 | Passive safe state, proven with power removed (D-540) | Each machine | Yes | n/a | Decided; no mechanism designed except riley316's plate study |
| I-23 | Every delivery run supervised; ON and GO answered by a person; on the full layout two people and e-stop access as written on main (D-518, D-498; CLAUDE.md:56-57) | People | n/a | n/a | Decided; the full-size test order does not yet state the two-person rule (review/delivery-bod-check-2026-12-22.md MAJOR 6); the rule itself is under revision (D-580, C.4.1 principle 5) |
| I-24 | Unloading siding cut-out: feed closed only with the plates open and clear, a pickup key switch at RUN and the ES2 relay energised (PQ-301 (a)) | Relay in the unloading siding feed | Yes | Yes | Proposed; UNVERIFIED (BC-307, BC-309); PQ-301 waits for this report (D-583) |
| I-25 (report) | A block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent (D-567, JQ-5 (a)) | Pi occupancy and EX-RAIL reservation | Reservation only | No | Decided 2026-12-22; not built |
| I-26 (report) | Analog (DC) mode off on every loco decoder (CV29 bit 2 off), re-checked after any decoder reset (D-438) | Each decoder | Yes | n/a: it stops motion from a steady DC level, not a DCC command (P5-5) | Decided; done at the first decoder programming session (C.2.8 step 15) |
| I-27 (report) | A catch under every can transfer point (elevator shaft and ramp, fridge outlet, unloader roll-off, gondola path) and a hardwired check that the receiving car or cart is in place, not a Pi check alone (D-583, PQ-303 (a); SR:2938-2942) | Catch at each transfer point; a mechanical stop or contacts read by the station boards | Yes | n/a | Decided 2026-12-22; not designed; the catch, the in-place sensors and their hardwired path UNVERIFIED (D-527; BC-301 to BC-310) |

I-25 to I-27 are added by this report; they are not in the step 3 table (SR:2718-2745), which was written before D-567 and D-583 and does not list D-438. For I-25 the "Pi offline" and "Hand-driven train" cells follow I-8, the occupancy rule it extends; for I-27 the "Pi offline" cell follows from D-583's hardwired check; both are this report's reading. No entry in this table is recorded as built or tested.

**Expansion (D-569).** Most interlocks are repeated for each item added: the station and machine interlocks (I-1 to I-6, I-9 to I-17, I-20 to I-22, I-24 and I-27) per station or machine, I-7 per turnout, I-8 and I-25 per block and I-26 per loco decoder; I-18, I-19 and I-23 are layout-wide (this report's reading). The advice stands. Those that need a CSB1 input do not scale (I-3 in its CSB1-input form, I-4 and I-12): the command station has about 5 free pins after route c and three detectors (P5-301; count UNVERIFIED, U-301; route c is not used under D-587), so added stations cannot each take one. How station holds and stop beams reach the CSB1 is Q-193 PQ-305, waiting for this report (D-583), set out with its expansion line in D.2.8 (Ron advises (b), with (a) for the remaining inputs, moved to (a)'s I2C expander form with growth; expander support UNVERIFIED, U-302). Each added relay cut-out (I-2, I-24) is a further single point of failure unless monitored (C.4.6).

#### C.4.5 Pinch and fall hazards

From system-review.md step 3 (SR:2780-2795). Every figure is an estimate from a model or a design note, not a measurement.

| Id | Hazard | Figures (estimate, source) | Covered by | Open |
|---|---|---|---|---|
| H-1 | Unloader plates close on a hand | Up to about 48 N for up to about 2.5 s; about 3.3 N left on power cut, freed by hand at about 3.7 N (riley316's model, #173) | D-482, D-511, D-535, D-540, D-616 | Release links left off for bench testing only (D-535). Bench motor run allowed with nothing connected to the Pi (D-616, Q-198; C.4.1 principle 6); the A4988 and bench supply ratings are UNVERIFIED (D-527); the force reading goes to D-482 (R-unloader-pinch) |
| H-2 | Wall lift basket crushes a hand at the pickup opening | Lead screw force up to about 460 N before losses at 0.59 N.m (P5-303) | D-583 (PQ-304 (a)): D-482's detect-and-release rule, with a hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path), required so that the D-540 hold cannot keep a trapped hand trapped | Mechanism not designed; release path and parts UNVERIFIED (D-527) |
| H-3 | Elevator cart, belt and ramp | 150 mm/s mid-shaft (PR #189 main.py:98) | D-510 (2) | Guarding UNVERIFIED; homing at power-up (PA-5) |
| H-4 | Fridge barrel | Inside the box; motor and switches on the warm side (#172) | D-437 door interlock | Door interlock not designed |
| H-5 | Fingers between the train and station parts | 2.5 mm to the gondola and 3.3 mm to the tower legs at 193 mm track offset (#173) | None | P5-315; PQ-301 waits for this report (D-583) |
| H-6 | Hatch slab on a hand or a train | Slab of 356 g; about 2.4 N on a train (#173 comments, riley316) | None | R-wall-hatch (D-502) |
| F-1 | Can falls at the elevator top transfer with no car present | Rail at about 2.30 m (D-523). Waits on joe-braun-FLOW's site measurements (D-600): the rail height check. Can about 0.37 to 0.39 kg | Pi arrival check today; D-583 (PQ-303 (a)): a catch under the elevator shaft and ramp and a hardwired car-present check (I-27) | Catch and sensor not designed; UNVERIFIED (D-527) |
| F-2 | Can released at the fridge outlet with the cart off the bottom | Outlet height not recorded | Pi sequence (I-9); D-583 (PQ-303 (a)): a catch under the fridge outlet (I-27) | P5-311; catch UNVERIFIED |
| F-3 | Can thrown from the car at a stop, or on a curve over people | Deceleration momentum set to 0 (myAutomation.ino:97-99) | L22 containment, required over desks, kitchen island, lounge and pool table (D-531, D-532) | Can retention on the car not designed (P5-302) |
| F-4 | Can rolls off the unloader with no gondola under it | Not quantified | Pi today; D-583 (PQ-303 (a)): a catch under the roll-off and a hardwired gondola-in-place check (I-27) | PA-10; catch and check UNVERIFIED |
| F-5 | Gondola rises with a can or a hand in it when the empty beam fails clear | Not quantified | For a can only: D-583 (PQ-303 (a)), a catch under the gondola path (I-27). Nothing for a hand | PA-9: break-beam sensors read clear on a broken wire; catch UNVERIFIED |
| F-6 | Person on a step reaching to the car at about 2.30 m at the first full-size runs | D-511 (1), D-519, D-524 | ES2 in reach (FS:701); the supervising people (C.4.1 principle 5) | A dead siding during the pickup needs the key switch of PQ-301 (a), which waits for this report (D-583). Waits on joe-braun-FLOW's site measurements (D-600): the step and reach heights |

**Expansion (D-569).** No effect on the hazards listed; the advice stands. Each station, lift or BOS unit added under D-501 brings its own hazards, listed in this form before it is built; each route section added over desks, the kitchen island, the lounge, the pool table or the arrival seating needs L22 containment (F-3; D-531, D-532).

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
| Supervising people (C.4.1 principle 5) | Every live run | Run cannot continue | Safe |

Power items that add single points of failure: one 12 V supply for all four turnout nodes (all four drop together, C.3.2); one GFCI for the whole layout (a trip drops the Pi with everything else, C.3.5); one booster supply shared by two districts (whether it holds one district up during a short on the other is UNVERIFIED, SR:3109).

**Expansion (D-569).** Growth enlarges two of these points and repeats two; the recommendations (a monitored master relay, a force-guided or read-back cut-out relay) stand. Hub H1 takes 7 to 10 devices before any station or BOS unit is added (SR:2810), so each added device widens what one hub fault loses; spare ports or a second station hub H2 (C.2.7, Q-184) also split that loss (P5-152). One GFCI drops more with each added load, which C.3.5 (c) addresses. Under C.3.4 (a) each added booster repeats the shared-supply point for its pair of districts (U-420), and each added relay cut-out repeats the welded-contact point unless monitored.

#### C.4.7 What a person must confirm

From SR:2765-2778.

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | As written on main: two people, one at the pickup or station, one with e-stop reach watching KITT LINK; start and end announced. Under revision to one person for any testing (D-580; C.4.1 principle 5; reading, scope and wording PR in E.1.6) | CLAUDE.md:56-57; docs/SAFETY.md:61-62; D-580 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1) |
| Start a run | Checklist, ON and GO answered by a person; CHECKED typed | D-498; CLAUDE.md:56-58 |
| Unloading | Types TAKEN until the unloader is commissioned. At full size TAKEN, which releases the next leg, is typed on the Pi keyboard placed within sight of the pickup (against Ron's advice (c), a wired CONFIRM button), so the keyboard becomes a train-release trigger; no wireless keyboard. Its USB run from the Pi is UNVERIFIED (D-527: within USB limits or a powered extension). Waits on joe-braun-FLOW's site measurements (D-600): the keyboard position and cable run | D-511 (1); D-574 (PQ-306 (a)) |
| Make the unloading siding dead before reaching in | Pickup key switch at PICKUP, if PQ-301 (a) is chosen | PQ-301 (proposed, UNVERIFIED; waits for this report, D-583) |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | P5-102 |
| Restore track power after a trip | A person; no automatic retry; a booster district at the booster's own reset button (PQ-104 (b), C.3.7) | D-441; D-589 |
| Each power-on, including a GFCI reset | The owner or the person at the hardware | D-215, D-451; P5-21 |

**Expansion (D-569).** No effect; each confirmation is per run, order or power-on. Each added BOS unit is a further place to tap a card (D-501 (1)); on a longer route the staffing rule asks more of the person with e-stop reach (C.4.1 principle 5).

#### C.4.8 Open safety cards in other sections that bear on the fail-safes

| Card | Question and state | Where it is set out |
|---|---|---|
| Q-193 | SAFETY. Answered in part at 22:39 UTC 2026-12-22 (15:39 Vancouver, UTC-7) (D-583): PQ-303 (a) and PQ-304 (a), as Ron advised (I-15, I-27, C.4.5; parts UNVERIFIED, BC-301 to BC-310). Waiting for this report: PQ-301 (unloading siding cut-out) and PQ-305 (how station holds and stop beams reach the CSB1) | E.1.4; SR:2915-2987 |
| Q-194 | SAFETY. Every part waits for this report (D-577): wellness reversing section (PQ-401), proof that PD-2 is live (PQ-403), master e-stop and node supplies (PQ-404, C.3.6), turnouts over desks (PQ-405). No full-size wiring, reversing hardware or turnout placement is fixed until the report's answers | E.1.1; E.1.5; SR:3443-3540 |
| Q-180 | SAFETY. Rev H J5 and J3 share one connector part: a J5 serial lead fits the motor connector and would put up to 24 V motor output on the Pi side (PA-6); waits for this report (D-551) | E.1.4; SR:1862-1872 |
| Q-187 | SAFETY. JQ-2 decided (a) (D-579); JQ-1 (12 V supply) and JQ-3 (brown-out) open, with their options | C.3.2; E.1.3 |
| Q-165 | SAFETY. KQ-1, the lamp driver (Ron advises (a), keep the TBD62083APG and PCA9685, no MAX7219), waits for this report (D-585); PQ-108 (a), PQ-110 (a) (D.2.6) and PQ-121 (a) (C.4.2 layer 5) decided, as Ron advised. The CROR signal task (D-611) works the aspect logic (stale or unknown = Stop) and leaves pins and drivers open until KQ-1 is answered | E.1.3 |
| Q-190 | MAJOR. Phase 1 with 6 or 8 turnouts: an open question under D-533 (D-568), with the owner's superseded partial lean to (b) shown in E.1.5. Ron advises 8, fixed and dead until their nodes exist (questions.md:20). Both cases are kept | A.5; E.1.5; C.3.3 |
| Q-196 | SAFETY. PQ-502, who watches the train on the full layout: answered by the owner's own text (D-580), against Ron's advice (a); the safety rule is C.4.1 principle 5; Ron's reading and the open scope (supervised delivery runs) are in E.1.6. Bears on C.4.7 and layer 9 | B.9; E.1.6; SR:3941-4047 |
| Q-164 | MAJOR part open: PQ-111, where RailSync comes from (P5-127), waits for this report. PQ-104 (b) and PQ-117 (b) decided (D-589) | C.3.7; D.2.3; E.1.1 |
| Q-183 | MAJOR. PAQ-2, the RailSync source (= Q-164 PQ-111): waits for this report (D-539). Ron advises (b) for the test oval; (b) would also let one full-size district move to the command station (C.3.4) | C.3.7; D.2.3; E.1.1 |
| No card (JQ-6) | SAFETY. Frog relay rating, deferred to this report by D-541 (7): (a) accept the G2R-1-E with the switching rule and firmware delays, or (b) a heavier relay. Ron advises (a); options, pros and cons in E.1.3 (Q-178 part 7) | E.1.3; SR:2438-2444; C.2.5 |

**Answered since draft 2, worked in above.** Q-197 (D-574): PQ-501 (a), e-stop indication only (C.2.6 item 6, C.4.3); PQ-503 (a), the KITT LINK work before the first live run (C.2.8 step 16); PQ-504 (a), the Cirkitt tab in developer mode (#252 merged, D-604); PQ-306 (a), against Ron's advice (C.4.7). Q-192 (D-578): a looser check setting is refused; #250 merged (D-603; C.3.8). Q-163 (D-587): PQ-103 (A), PQ-115 (a) (C.3.7, C.4.2, C.4.4). Q-198 (D-616), after draft 3's stamp: the unloader bench test is allowed, not connected to the Pi (C.4.1 principle 6, C.4.5 H-1); the reply to riley316 was posted on #173 on the owner's ok at 02:35 UTC 2026-12-23 (19:35 Vancouver 2026-12-22, UTC-7) (issue comment 7976610564).

**Expansion (D-569).** Each card's result is stated once, at the entry named in the table (Q-193 PQ-305 in D.2.8; Q-194 PQ-404 in C.3.6, and PQ-405, which keeps the D-569 passing-place note under D-577, in E.1.5). Q-193 PQ-301, PQ-303 and PQ-304, Q-180, Q-187, Q-165 and JQ-6 are made per station, board or node and set no ceiling.
## D. Communications and physical possibility (D-527)

This is a paper review: nothing has been bought, built, wired, flashed or powered for it (D-215 as amended by D-451).

This section answers the following.

1. How does each part of KITT talk to each other part, and why is it arranged that way? (D.1)
2. Which communication choices are still open, which the owner has settled, and what the options are. (D.2)
3. Can the proposed hardware actually be connected as designed, considered as one whole system? (D.3, the owner's standing rule D-527)

Sources: the coordination branch system-review.md, Phase 5 step 2 "Communications" (system-review.md:471-1112), "Physical connections audit" (system-review.md:1277-1882), item J (system-review.md:1884 onward) and steps 3 to 5; the dashboard question cards; main at 01e24ed for the current code, with the D.1.8 lines re-read at 2c4fc6d (D-610). Card and PR states are as at D-612 (01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7)); draft 3.1 adds D-613 to D-624 where they bear (D.1.1 item 2, D.1.8). Identifiers are listed under "How to read this report". Anything not verified is marked UNVERIFIED.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: CSB1; DCC; EX-RAIL; RailSync; District; Pi; USB isolator; CAN; Turnout node; Gateway; Listen-only; Latch, "lined"; Route c; BD20; Rev H, J5; BOS-1; Station bus; Port owner; Hut 0; EPICAC; Glacier Station; 8874 shield; PN532; SPI, I2C, UART; VBUS; Open collector; Physical possibility.

### D.1 Communications as designed

#### D.1.1 The rules that shape every link

The link design follows from these owner decisions.

1. **One authority for motion.** The command station CSB1 is the only device that moves trains or throws turnouts (D-001, D-228). No node and no Pi service commands a turnout on its own (D-228). A person may throw a turnout by hand from the Throttle at the Pi's own screen; that command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
2. **Commands out one way, feedback back another.** Commands leave the CSB1 as DCC on the rails (speeds, throws, signal aspects; D-228, D-320, D-412). The only proof that a command was acted on is the node's point contacts, reported on CAN (system-review.md:485). The CROR aspect logic is assigned to task T-cror-signals, a dedicated session that starts its work after the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset (D-611), with aspects sent as DCC signal packets from the CSB1 (D-320); lamp pins and drivers stay open while KQ-1 waits for this report (D-585). The work cites the CROR, version of January 28, 2025 (D-614); #263, #264 and #265 are open and in review (E.3 item 17).
3. **The Pi connects only through its USB ports** (D-267). Nothing is wired to the Pi's header pins. Ron's reading of D-267 is that no Pi-to-board link can be wireless; D-553 (1) turns the radios off on every layout board, with 13.56 MHz RFID sensing allowed.
4. **Every Pi link to a layout board crosses an isolation barrier.** USB isolators for the command station and the hut 0 Mega (D-327), for the CAN gateway (D-400 (3)) and for BOS-1 (D-503, D-520); the Rev H boards use their own ISO7742DWR on J5 (D-333).
5. **The CAN gateway only listens** and sends no heartbeat; the nodes do not depend on hearing it (D-400 (2)).
6. **No safety stop travels over a Pi link.** Every e-stop is hardwired and none runs through the Pi (D-509). Where the Pi takes part, its silence is what stops things: each machine stops by itself when the Pi falls silent (D-267, D-545 (2); D-540 for the passive hold when power is removed), and the CSB1 stops every loco and withdraws "lined" when the Pi stops refreshing it (D-441, D-400 (1)).
7. **Unknown counts as unsafe** (D-001). A link that is silent, stale or swapped counts as unknown; unknown blocks count as occupied.
8. **One owner per port, fixed names, identity first.** Every KITT USB device gets a fixed name and its identity is checked before the first write; J5 and BOS-1 adapters have a serial number (FTDI or CP2102N class); every machine and BOS-1 link has a written link spec before use (D-002, D-545).
9. **The Pi is not a server.** It joins the office network by Wi-Fi as a client only, with no SSH and a firewall that blocks every incoming connection (D-544); no screen-sharing server (D-553 (3)).

#### D.1.2 Diagram

Figure D1 (fig/D1-links-test-oval.svg) shows the links on the test oval with their medium, connector, logic level and isolation; the district presence detectors appear only as a note in the command station box, and D.1.3 gives their row. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/data-links.svg (OUT OF DATE in part, see List of figures) (every data link with its connector) and review/physical-audit/isolation-domains.svg (every ground domain and the barrier between it and the Pi).

![Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation](fig/D1-links-test-oval.svg)

*Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation. File: fig/D1-links-test-oval.svg.*

#### D.1.3 Every link on the test oval

Who talks to whom, what each link is for, and what happens when it fails. "Today" means main (re-read at 2c4fc6d, D.1.8) and the parts in hand; nothing below is powered. The station bus, a full-size option, is listed after the table.

| Link | Ends: who talks to whom | What travels, and in which direction | Medium, connector, logic level | Isolation | If it fails | Today |
|---|---|---|---|---|---|---|
| Command station serial (L-2) | Pi and command station CSB1 | Pi to CSB1: allowlisted DCC-EX text commands (speed, power, status), and later the `</ LATCH id>` and Pi-alive refresh (D-249, D-441). CSB1 to Pi: replies, power state, turnout echoes | USB-A to USB-C at the CSB1 (CH340C), 115200 baud, CSB1 logic 3.3 V; lead with VBUS open required (L-2, PA-1) | Adafruit 2107 #1 (D-327); its chip ratings not read (PA-14, U-1) | End of file gives LinkDown; nothing reopens; a loco keeps its speed (accepted gap). The Pi-alive expiry that would stop it is not built (P5-103, P5-136) | Port by kernel name /dev/ttyUSB0, held by "whichever program has it open" (main CLAUDE.md:81); isolator not fitted |
| Booster serial (L-14, L-37) | None in operation | Flashing only | USB-C, from a PC through its own isolator | n/a | Opening its port resets the booster (P5-135) | No Pi link: not possible (no port left, and an unisolated lead joins the A1/A2 track to the Pi) |
| RailSync (L-25) | Command station output to booster J110 | The DCC waveform the booster amplifies; one-way | Twisted pair under 0.5 m; from B2's terminal as drawn (PQ-111 waits for this report, D-589) | TLP2361 optocoupler at the booster input, 3750 Vrms | Booster turns its outputs off after 100 ms unless a handler says otherwise; the DCC-EX documented script re-powers on RailSync return (P5-110). Decided (PQ-104 (b), D-589): the booster script holds its outputs off until a person presses the booster's own reset button, if a bench check shows it can; otherwise PQ-104 (a). A B2 short also drops A1 and A2 (P5-127) | Booster script not written; input resistor overdriven at 12 to 16 V (PA-24) |
| DCC on the rails | CSB1 outputs to every loco decoder | Speeds, functions, e-stop packets; one-way | Rails | Floats with each CSB1 supply (D-327) | A district with power and no DCC reaches no decoder with any stop (P5-109). Decided (PQ-117 (b), D-589): on a dead district EX-RAIL e-stops every loco and powers off that output, until it knows which loco is in which district | Not audited physically (L-100, UNVERIFIED) |
| DCC tap to each node (L-49) | District bus far end to each turnout node's 6N137, into Mega D3 | Accessory packets (throws) and signal aspects; one-way | 22 AWG twisted pair | 6N137 optocoupler, 5000 to 5300 Vrms | A dead district gives signals red and nothing lined (D-412); an edge count can read PWM or noise as live (P5-108); decided: live only on valid decoded packets (PQ-116 (a), D-589; D.2.12) | Tap parts on no order list (PA-21) |
| Turnout CAN chain (L-41 to L-44, L-114) | Four turnout nodes to the gateway | Point position, IR foul state (per-beam drive, PQ-108 (a), D-585), district live, node health, RFID tags and BD20 state (PQ-115 (a), D-587); nodes to Pi only | Cat5e, RJ45 to NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND), 125 kbit/s proposed, 120 ohm at each end, about 5 to 7 m | ISO1042 at each node: 5000 Vrms for 1 minute, 1060 Vrms working (P-18, system-review.md:1349; step 2's map, system-review.md:522, quotes the working figure), with its R1SX supply in parallel (1 kVDC 1 s, PA-20); isolated island (D-397) | No message set, freshness rule or node id rule exists (P5-105, P5-106); on CAN loss the Pi unlatches at expiry (P5-117) | No node firmware; no CAN code on the Pi (main 2c4fc6d: no can0, AF_CAN, SocketCAN or gs_usb in services, deploy, kitt or firmware) |
| Gateway to Pi (L-3) | SH-C30G to the Pi, as network interface can0 | Every CAN frame, received only | USB-A to USB-B (1 m lead supplied) | 2107 #2 plus the gateway's own barrier, whose rating is not published (PA-44) | can0 disappears on USB loss; listen-only is not restored after a replug unless configured (P5-115) | Not bought; nothing sets listen-only |
| Hut 0 Mega (L-4) | Pi and hut 0 Mega 2560 | Mega to Pi: occupancy and tag lines every 1 s; Pi to Mega: lamp letters and '?' | USB-A to USB-B (16U2), 115200 | 2107 #3 (D-327) | Occupancy stale at 5 s and counted occupied; DTR reset after 3 s of silence (system-review.md:524) | Owned by mega_feed at /dev/ttyACM0 (main CLAUDE.md:82); isolator not fitted |
| BD20 outputs (L-50) | Each BD20 to the Mega that reads it | Block occupied or clear | Wire; open collector read with a pull-up | BD20 transformer, not rated | An open lead reads CLEAR; the D-378 loop-back test is not designed (L-51 UNVERIFIED) | Landing decided: the turnout Mega, reported on CAN (PQ-115 (a), D-587; as D-456); the merged O&M still shows hut 0. This report reads it as settling D-541 (6) in substance; Q-178 part 6 stays open until answered (D.2.1; E.1.2) |
| Rev H J5, four machines on at least five boards (L-10; the unloader needs a second board, L-68, BC-310) | Pi and the elevator, fridge, Glacier Station unloader (two or more boards) and wall lift boards | Pi to board: GO, STOP, RESET, STATUS, PING. Board to Pi: heartbeat every 1 s, state, and the unloader's train release and interlock data (D-425, D-481) | USB from hub H1 (7 to 10 devices with every Rev H board, U-318) to one USB-to-serial adapter per board, then an XH-4 lead to J5 (VISO, GND_ISO, TXO, RXI), 3.3 V TTL, 115200 | ISO7742DWR on each board, 5000 Vrms (D-333) | No Pi heartbeat in the protocol yet; RESET makes the cart home (P5-102). Each board must reach its own safe state on Pi silence (D-267, D-545 (2)) | No Pi service exists. J5 and the motor connector J3 are the same part (PA-6, Q-180 open); the only written J5 table is Rev G and would damage a Rev H isolator (PA-29) |
| BOS-1 (L-11) | Pi and the order station | Station to Pi: card taps (requests). Pi to station: OK, NO, DONE, CANCEL, TEST. Heartbeat both ways every 1 s | 2107 #4, then a 3.3 V USB-to-serial adapter, 3-wire TTL, 9600 8N1, adapter VCC not connected | 2107 #4 (D-503, D-520) | Station goes offline after 3.5 s; a late answer can put station and Pi out of step (P5-138); display and request only, no actuator | 2107 #4 not fitted; until it is, the perfboard link departs from D-267 (step 1 P5-45). Perfboard works on the bench; board v1 cannot be fitted or run behind the isolator (L-12, L-81, PA-33) |
| Keyboard and mouse (L-13) | Operator to Pi | Typed answers to the run's ON and GO prompts | USB HID on hub H1 | Pi domain | n/a | Wired keyboard advised; PQ-118 waits for this report (D-544 (4)). At full size the keyboard also confirms unloading (TAKEN, which releases the next leg, so the keyboard becomes a train-release trigger), placed within sight of the pickup (PQ-306 (a), D-574, against Ron's advice (c), a wired CONFIRM button); its USB run is UNVERIFIED (D-527) and waits on joe-braun-FLOW's site measurements (D-600) |
| Display (L-18) | Pi to the KITT LINK screen | Picture only | Micro-HDMI to HDMI | A 3-prong display cord earths the Pi through the HDMI shield (PA-56) | n/a | Screen position waits for this report (D-543) |
| Pi network (L-17) | Pi to the office network | Outgoing only: git fetch, NTP, Claude sessions | Wi-Fi client (D-544), Ethernet allowed | n/a | No layout input may arrive over a network (P5-132) | Interface decided: Wi-Fi client (D-544); coverage at the enclosure UNVERIFIED (L-17) |
| District presence detectors (L-33 to L-35) | One 6N137 detector per district (B2, A1, A2; D-440) to the command station CSB1 | District live or dead, for EX-RAIL; one-way | 6N137 output to a direct header pin (IO4, IO13, IO18 or IO26, without the 8874 shield, L-34) or to a 3.3 V I2C expander on Qwiic (with the shield, L-35) | 6N137 optocoupler | A polled expander cannot count edges and can keep a stale "live" (P5-108); see D.2.12 | Not designed and not on the BOM (P5-32); detector supply not possible as drawn (L-33: no 5 V at the CSB1); read path possible with a stated change (L-34, L-35); system-review.md:519 |
| Hut 0 I2C (L-97) | Hut 0 Mega to the PCA9685 temperature bar (0x43) and the planned EPICAC boards | Bar and lamp data, Mega to boards | I2C | None (one board group) | 3 ms timeout, outputs dark (OE), retry each second; no safety output after D-421 (P5-146) | UNVERIFIED: no area checked pins, pull-ups, supply or OE (L-97; system-review.md:527) |
| Grove 125 kHz reader (L-98) | Grove 125 kHz RFID reader to hut 0 Serial2 | Tag reads, reader to Mega | UART on hut 0 Serial2; VCC 4.75 to 5.25 V | None (hut 0 group) | Not analysed; listed by PA-48 as a link no audit area checked | UNVERIFIED: current and connector pitch not published (L-98; system-review.md:524) |
| Turnout Mega SPI (L-41, L-45) | Each turnout Mega to its MCP2515 (CS D53) and about 3 PN532 readers (CS D22 to D24), as drawn | CAN frames to and from the controller; tag reads from the readers | SPI on D50 to D52; 6-core shielded reader leads to the block ends | None between the readers and the MCP2515 | A reader or lead fault silences the node on CAN (P5-118) | As drawn not possible (level margin and clamp current, J-14); decided: readers move to Serial1 to Serial3 (HSU), leaving the MCP2515 alone on SPI (PQ-110 (a), D-585; D.2.6); system-review.md:528 |

**Full-size option, not a test oval link.** Station bus (L-82, L-113): the Pi and the order stations and machines at full size; requests and commands, with the Pi transmitting; RS-485 or a second CAN segment on Cat5e; an isolated adapter at the Pi (not chosen, L-110). Option only (D.2.7 (c)).

Links that are not designed at all: the wellness room hatch command path (Q-155, deferred by the owner to research task R-wall-hatch, D-502); a camera "from the beer train" named in a systemd unit, which implies a radio on a moving train (main deploy/systemd/system/kitt-camera.service:2; L-99 UNVERIFIED; against D-553). The track lift is no longer in the design (Q-168, D-524, 03:25 UTC 2026-12-22 (20:25 Vancouver 2026-12-21, UTC-7)).

#### D.1.4 Who talks to whom

- **Commands.** A person at KITT LINK or an EX-RAIL sequence asks the command station CSB1. The CSB1 sends DCC on its outputs. The booster repeats it from RailSync. Decoders and turnout nodes act on it. The Pi only sends allowlisted strings over its USB link; the allowlist is widened only through a PR the owner approves (D-255). A person may throw a turnout by hand from the Throttle at the Pi's own screen; the command goes through the CSB1 as DCC and the node applies its IR and route-in-use checks (D-548, P5-116).
- **Turnout feedback.** Each node reports its sensed position on CAN. The gateway passes every frame to the Pi without sending anything back. The Pi sets the CSB1 latch for a turnout only from a fresh report of that position (D-249, P5-104). EX-RAIL moves a train through the turnout only while that latch is set.
- **Occupancy.** BD20s report to whichever Mega reads them. Today that is hut 0 over USB, and no built path takes occupancy to EX-RAIL (P5-107). The owner chose the path (PQ-115 (a), D-587; D.2.1): BD20s on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set on the CSB1 by the Pi; with the Pi offline every block counts occupied and nothing runs. Under D-567 (JQ-5 (a)) a turnout block counts occupied while any turnout in it is not lined, its frog is dead or its node is silent; the rule goes into the Pi's occupancy.py and the EX-RAIL path (system-review.md:2054).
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

**Expansion (D-569).** No effect on the advice. Listen-only sets no node count limit: a node added at the far end needs, at the Pi, only its inventory row (id, tag and turnout must match, P5-106), and one gateway serves the full build-out (system-review.md:3281). The limit is the other direction: every Pi-to-node function added for growth travels as DCC (D.2.9 (a)) or is local to the node (street lamps by node clock, D-555), because D-400 (2) gives the Pi no path onto the chain.

#### D.1.6 No safety stop travels over a Pi link

| Stop or safe state | How it acts | Role of the Pi | Source | Status |
|---|---|---|---|---|
| Master e-stop | Drops track power (both CSB1 DC inputs) and station power, hardwired | None | D-509 | Not designed. A DC cut alone does not latch: the CSB1 runs on from USB, its driver resumes and the booster re-powers on RailSync (PA-1; Q-181 PAQ-1 waits for this report). Whether it also drops the 12 V node supplies waits for this report (Q-194 PQ-404, D-577): with the nodes powered, CAN reports continue after a stop; with the nodes off, every block reads unknown after every stop (system-review.md:3495-3504) |
| Station e-stops ES1 to ES7 | An NC contact in each Rev H J2 (motor power) and an isolated contact in J6 (the firmware stop input) | None; their state is shown on KITT LINK as an indication only (PQ-501 (a), D-574; D.2.10) | D-509, D-518, PA-30 | Not designed; needs one relay per station (PA-30) |
| Latching TRACK POWER STOP | Hardwired; release must not restore stored speeds | None | D-441 | Not designed (PA-1) |
| Machine safe state on Pi silence | Each board stops and latches by itself; passive safe state proven with power removed; unloader plates open, can lowered | Pi silence triggers it; no Pi command needed | D-267, D-511 (2), D-540, D-545 | Protocol has no Pi heartbeat yet (P5-102) |
| Pi-alive expiry on the CSB1 | EX-RAIL stops every loco when the Pi stops refreshing it | The refresh keeps trains running; its absence stops them | D-441 | Not built; needs one standing CSB1 writer (P5-103) |
| Lined latch expiry | EX-RAIL drops "lined" unless refreshed | As above | D-400 (1) | Not built |
| Node fail-safe | Dead district gives red and no "lined"; the keep-alive drops servo, lamps and frog on a hang | None | D-397, D-412 | The ordered 2N7000 cannot switch the servo or lamp rail (PA-3). Decided: the servo is powered only during a move, the Peco spring holding the blades otherwise (JQ-2 (a), D-579); the keep-alive-switched lamp rail with the TBD62083 inputs pulled down meets D-397 addition 2 once the datasheet confirms the pull-downs (PQ-121 (a), D-585). Switching parts and pins UNVERIFIED (D-527). Q-187 stays open for JQ-1 (12 V supply) and JQ-3 (brown-out) (D-579; E.1.3) |
| Station holds at the CSB1 | Stop beams and the unloader's not-home hold checked by EX-RAIL | Meant to work with the Pi offline | D-511 (4), D-517 | No physical path to the CSB1 yet (P5-301; D.2.8); PQ-305 waits for this report (D-583) |

Rule: the Pi may refuse a start, and may add a stop request (a stop moves nothing, D-495), but no stop depends on the Pi or on a Pi link working.

#### D.1.7 Loss of DCC against loss of CAN

From P5-117 (system-review.md:702-708):

| Case | What happens | What stops a train |
|---|---|---|
| DCC lost at a node, CAN working | No throws, stale aspects, signals red, "lined" lost; the node reports its district dead on CAN (D-412) | Nothing new moves through that turnout; locos already in a powered district with no DCC are reached only by removing power (P5-109) |
| CAN lost at a node, DCC working | The node keeps acting on DCC; its reports stop; the Pi unlatches at expiry and EX-RAIL withdraws the proceed | Needs a running Pi or the D-400 CSB1 expiry (not built) |
| Both lost, or CAN lost with the Pi down | No reports, no Pi | Only the D-441 Pi-alive expiry stops a moving train; the D-400 expiry withdraws "lined". Neither is built |

With the BD20s on the nodes (PQ-115 (a), D-587), a CAN loss is also an occupancy loss, and every affected block counts occupied. Under D-567 (JQ-5 (a)) a turnout block counts occupied whenever its node is silent, whichever board reads its BD20, so a CAN loss at a node makes that node's turnout blocks occupied under every D.2.1 option.

#### D.1.8 What exists on main today (2c4fc6d)

First checked at 01e24ed (PR #92 merged 20:46:39 UTC (13:46 Vancouver, UTC-7), D-570; #92 changes only Cirkitt files and their docs); the lines cited below were re-read at 2c4fc6d, the #247 merge of 01:14:07 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610), with git show. Merged since 01e24ed (B.5): #245 (stale facts in the wiring and CSB1 data files) and #93 (LIVE panel, read only; approved at 0a186a8 after round 2 cleared N1, a SAFETY blocker (a stale track current shown green on the wires and track box), and N2, SAFETY (a frozen view), D-573; review/pr93-245-review-2026-12-22.md:35-63; handoff/ron.md:108-109) as 2fb7d2f and c5683a6 (D-575); #243 (S60) and #242 (S58) as 15ae192 and d8878c8 (D-591); #248 (C45) as 67f646f (D-595); #251 and #244 (S59) as e0513c0 and 7ee8490 (D-597); #250 (S61) as d1eee08 (D-603); #252 (C49) as c9b945f (D-604); #246 (C46) as c9923e6 (D-607); #247 (C52) as 2c4fc6d (D-610). None of them changes CLAUDE.md, deploy, kitt or firmware (git diff 01e24ed 2c4fc6d). Outside the Cirkitt files and the wiring and part data, #242 changes link_system.py (D-588), #242 and #250 change table_routing.py, #93 changes link_monitor_gui.py, and #252 changes link_monitor.py, link_monitor_gui.py and link_admin.py. #249 (C48) is being rebuilt as a new PR from main (D-607, D-612). Merged after 2c4fc6d and not re-read here (B.5.4): #257 as d8a6d86 (D-618), #266 as e226f8e (D-619), #260 as 64e52b0 (D-620), #255 (the C48 rebuild) as 7aec720 (D-621), #262 as 878ed8f (D-622), #258 (R-12) as bd22de0 (D-623) and #259 as 86dc1b7 (D-624). By the file lists, #257 also changes link_system.py (new regulator fields); the two checks of the last bullet below are at :373 and :420 at 86dc1b7, unchanged (read with git show). #258 changes deploy, the Mega feed service (services/pi_services/mega_feed.py) and its tests, the Mega firmware READMEs and five docs, docs/link-monitor.md among them; it does not change CLAUDE.md, whose port table (first bullet) still names /dev/ttyACM0. With #258, mega_feed takes the Mega's port from one /dev/serial/by-id setting with no ttyACM0 fallback, and the Mega's by-id name is UNVERIFIED until read on the new Pi (D-623).

- The port table lists two links: the CSB1 at /dev/ttyUSB0 and the hut 0 Mega at /dev/ttyACM0 (main CLAUDE.md:81-82).
- The udev rules file has only commented examples, so no fixed device names exist (main deploy/udev/99-kitt-devices.rules:8-17).
- No Pi code reads CAN (no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware).
- The Throttle refuses `</ LATCH>` and `</ UNLATCH>` (main services/pi_services/throttle_modes.py:278-279).
- The command station config sets ENABLE_WIFI false and leaves MAX_CURRENT commented out (main kitt/ex-csb1/myConfig.h:21, :28). It takes effect only once flashed, which D-553 (2) puts after the first power-on.
- Step 2 found that nothing on main could drive a train (live laps and drives refused in code, the Throttle window a dry run) at main 3aeddf1, apart from prog_reader's `<R>` read, which pulses the motor of a loco on the programming track (system-review.md:485). Not re-checked since: UNVERIFIED for the current head.
- The follow-up named in the #93 review record bears on rule 7 of D.1.1 (a stale link counts as unknown): main's link_system.py reads a negative age as OK (review/pr93-245-review-2026-12-22.md:53). At 2c4fc6d the two checks are at link_system.py:356 and :403 (they were :350 and :397 at 01e24ed; #242 added lines above them, not a fix).

### D.2 Open communication items

Each item gives the question, why it matters, the options (how each works, pros, cons, effect on the rest of the design), the D-527 physical status and the card status. Where the owner has answered, the item gives the decision. Where the item is still open, Ron's advice is stated once, in the item's E.1 entry, and the item names that entry; a reason or condition found only here is kept here. Where Ron's advice changed between reviews, both are given and the later one is marked current. Card states are as at D-612; answers given since draft 2 are worked into each item (D-550).

Each item also has an **Expansion (D-569)** line. D-569 (owner, about 20:43 UTC (13:43 Vancouver, UTC-7); Ron's reading of it is an "Owner to confirm" item in E) amends D-525: every proposal and piece of advice is checked for growth beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)). For communications the line reports, where they apply: bus length margin; node count and address headroom (CAN identifiers, node ids, I2C addresses, Mega serial ports); connector and port counts (CSB1 header pins, Pi and hub USB ports); and whether the link extends at its far end. Where growth changes the advice, the line says so and gives the expansion-friendly option with its cost where a cost is recorded (CAD); where it does not, the line says so in a phrase. Safety rules and D-527 still come first (D-569).

Reference figures used in these lines (full build-out of D-554, from Phase 5 step 4): 17 to 22 CAN nodes, of which 14 turnout nodes and 3 to 8 monitor and reader nodes (system-review.md:3065-3067); five power districts on three CSB1 boards (system-review.md:3059-3060); about 20 BD20s and 10 to 40 readers (system-review.md:3042); the CAN chain about 64 to 71 m installed against 168 to 198 m allowed, the allowance being 300 m less 6 m per node (system-review.md:3206). At the full build-out's average spacing of about 3.2 to 3.8 m of chain per node, that leaves room for about 10 to 13 more nodes on the one segment (computed: (168 - 71) / (6 + 3.2) and (198 - 64) / (6 + 3.8); an estimate, since the spacing of added track is not known). The full-size lengths rest on the preliminary floor plan (D-519) and the layout study; they wait on joe-braun-FLOW's site measurements (D-600). Costs recorded: a turnout node about $237.64 CAD, a monitor or reader node about $94.66 CAD (system-review.md:3267-3268), a CSB1 about $164.00 to $173.11 CAD (system-review.md:3548), a USB isolator about $51.00 CAD (repo figure, unverified, system-review.md:393).

| Item | Card and part | Severity | Card status (D-612) | Decision, or the E.1 entry with Ron's advice | D-527 status of the decided or advised option |
|---|---|---|---|---|---|
| D.2.1 How block occupancy reaches EX-RAIL | Q-163 PQ-115; D-541 (6) | SAFETY | Answered (D-587) | (a) BD20s on the turnout Megas, expiring "block clear" latch, as Ron advised | Possible with a stated change |
| D.2.2 Where "lined" comes from (route c) | Q-163 PQ-103 | SAFETY | Answered (D-587) | A: no route c; the Pi sets "lined" with the D-400 expiry; runs through turnouts supervised, as Ron advised | A possible; B possible only without the 8874 |
| D.2.3 RailSync source and CSB1 spare pins | Q-164 PQ-111; Q-183 PAQ-2 | MAJOR | Wait for this report (D-589, D-539) | E.1.1, Q-164 (PQ-111) = Q-183 (PAQ-2); full-size addition under D-569 in D.2.3 | Possible with a stated change |
| D.2.4 CAN cable pinout | Q-189 JQ-14 | MAJOR | Wait for this report (D-584) | E.1.3, Q-189 | Possible with a stated change |
| D.2.5 CAN link spec | Q-189 JQ-15 (and JQ-16) | MAJOR | Wait for this report (D-584) | E.1.3, Q-189; node id straps settled at six (64 ids) in D.2.5 | Possible with a stated change; the six strap pins UNVERIFIED against the node pin budget |
| D.2.6 Where turnout readers connect | Q-165 PQ-110; Q-183 PAQ-3; Q-167 PQ-112 | MAJOR | PQ-110 answered (D-585); Q-183 and PQ-112 wait for this report (D-539, D-547) | Oval: (a) HSU on Serial1 to Serial3, as Ron advised. Full size: E.1.3, Q-167 (PQ-112) | Possible with a stated change; Serial1 to Serial3 pins UNVERIFIED on the pin map |
| D.2.7 Full-size machine links and USB reach | Q-184 PAQ-6; PQ-114 (Q-044) | MAJOR | Q-184 waits for this report; PQ-114 deferred to after Phase 5 | E.1.4, Q-184 | Possible with a stated change; runs wait on joe-braun-FLOW's site measurements (D-600) |
| D.2.8 How station holds reach the CSB1 | Q-193 PQ-305 | SAFETY | Wait for this report (D-583) | E.1.4, Q-193 (PQ-305); expander form for growth in D.2.8 | (a) UNVERIFIED parts; expander read UNVERIFIED (U-302); as drawn not possible (BC-301) |
| D.2.9 Block light data at full size | Q-195 PQ-408 | MAJOR | Wait for this report (D-582) | E.1.2, Q-195 (PQ-408) | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| D.2.10 E-stop indication on KITT LINK | Q-197 PQ-501 | MAJOR | Answered (D-574) | (a) station states over J5, status contacts on the master and track power stops, as Ron advised | Parts UNVERIFIED (HW-6) |
| D.2.12 What "district live" means | Q-164 PQ-116 | SAFETY | Answered (D-589) | (a) live only on valid decoded DCC packets, as Ron advised | Nodes: possible with a stated change; CSB1 side UNVERIFIED |

#### D.2.1 How block occupancy reaches EX-RAIL (Q-163 PQ-115, SAFETY)

**Question.** How does block occupancy reach EX-RAIL, and where do the test oval BD20 outputs land?

**Why it matters.** Route sequences on the CSB1 check that the blocks ahead are clear, and main CLAUDE.md:19 requires EX-RAIL to stay safe with the Pi offline. No designed path takes occupancy to EX-RAIL; today it reaches only the Pi, through hut 0, and only as a best-effort tap to KITT LINK (P5-107, system-review.md:632-646). The landing point differs between records: the merged O&M wires the BD20s to hut 0; D-456 puts each BD20 in the turnout box nearest its feeder. The owner also deferred "which board reads each BD20" to this report (D-541 (6)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) BD20s on the turnout Megas, expiring latch | Each BD20 lands on the Mega in its own box (D32, D33) on a short lead and is reported on CAN in the turnout's state frame. The Pi sets a positive, expiring "block clear" latch per block on the CSB1 under the P5-104 rules | Pi offline: every block counts occupied and nothing runs (fails safe, D-001); no new CSB1 inputs; short BD20 leads | Occupancy then depends on the Pi and the CAN chain; EX-RAIL has no occupancy with the Pi offline, only "occupied". Against the J-5 action that no occupancy input depend on a turnout node's power (system-review.md:2060); under D-567 (JQ-5 (a)) a node power loss reads its blocks occupied, so the failure is toward stopping | Needs the CSB1 broker (P5-103) and latch writer rules (P5-104); a CAN loss is an occupancy loss (P5-117); occupancy depends on node power (D-541 (6), J-5). At full size, blocks with no turnout need a block or monitor node on CAN (P5-130; step 4 monitor nodes M-PD1 and M-PD2, system-review.md:3182-3183) | Possible with a stated change: external 10 kohm and 0.47 uF per BD20 (L-50); loop-back UNVERIFIED (L-51) |
| (b) Also wired to CSB1 inputs | As (a), and each BD20 output EX-RAIL needs is also wired to a CSB1 input through an optocoupler powered from the CSB1 side | EX-RAIL keeps occupancy with the Pi offline | Needs CSB1 inputs: about 5 free header pins without the 8874 shield, none with it (P5-301, PA-25); 3.3 V pins, not 5 V tolerant; leads across the table | Competes for the same pins as route c, district detectors and station holds (D.2.2, D.2.3, D.2.8); an isolated input board (PQ-305 (a)) could take them | Not possible as drawn; possible only with an isolated input board or expander (P5-301, BC-301) |
| (c) BD20s on hut 0, no EX-RAIL path | As the merged O&M (#147) | Already documented | EX-RAIL has no occupancy with the Pi offline; long BD20 leads from the turnout boxes to hut 0 beside the feeders; an open lead reads CLEAR | mega_feed needs a defined consumer interface, separate from the tap (P5-107) | Possible with a stated change (L-4, L-50); hut 0 budget not summed (PA-43) |

**Decision.** (a), as Ron advised (D-587, 23:06 UTC (16:06 Vancouver, UTC-7)): BD20 detectors on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs. No CSB1 inputs are used. Ron's reason (system-review.md:990): (a) fails to "occupied" with the Pi offline and needs no new CSB1 inputs; (c) leaves EX-RAIL blind. Still to build: the CSB1 broker (P5-103), the latch writer rules (P5-104), and per BD20 the external 10 kohm and 0.47 uF (L-50); the loop-back stays UNVERIFIED (L-51).

**D-567 and the J-5 action.** Item J asks that D-541 (6) be settled so that no occupancy input depends on a turnout node's power (J-5, system-review.md:2060), and (a) puts every BD20 on a turnout node. D-567 (JQ-5 (a), 20:17 UTC (13:17 Vancouver, UTC-7)) makes a turnout block count occupied while any turnout in it is not lined, its frog is dead or its node is silent, until the turnout is proven again and the BD20 reads clear (system-review.md:2054). Ron's reading: a node power loss under (a) therefore gives "occupied", the direction D-001 requires, so the J-5 action is met in its effect. This report's reading: D-587's (a), which places every test oval BD20 on a turnout Mega, settles D-541 (6) ("which board reads each BD20") in substance; Q-178 part 6 stays open until the owner answers it (E.1.2).

**Expansion (D-569).** Growth adds weight to the decided (a), which grows by node: each block's BD20 is read by the nearest node on CAN (system-review.md:636), blocks with no turnout node by monitor or reader nodes on the same chain (M-PD1, M-PD2), from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042). Checks for (a): length, 6 m of allowance per added node (P5-410), about 10 to 13 nodes of headroom (D.2 reference figures, computed); node ids, monitor nodes need ids outside the turnout range, because P5-106 sets node id equal to turnout id (D.2.5); pins, D32 and D33 are already in the audit's count (system-review.md:1565; D.2.5), so no new pin; far end, monitor nodes join there like any node (P5-410); cost, a monitor node about $94.66 CAD (system-review.md:3268) and 12 V load on its zone supply (PQ-406, C.3.3). Option (b) does not grow: each BD20 EX-RAIL reads takes a CSB1 input from the pool of about ten header pins shared with route c, the detectors and the station holds (U-301 UNVERIFIED), unless an isolated input board with an expander is added (U-302 UNVERIFIED). Option (c) has no full-size form: mega_feed's occupancy lines need a CAN replacement (system-review.md:636).

**Status.** Q-163 fully answered (D-587): PQ-115 (a). D-541 (6) settled in substance by it (this report's reading, above; Q-178 part 6 stays open, E.1.2).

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

**Decision.** A, as Ron advised (D-587, 23:06 UTC (16:06 Vancouver, UTC-7)): no route c; the Pi sets "lined" (D-249 first build) with the D-400 expiry, and runs through turnouts stay supervised until a Pi-independent source exists (PQ-103 (a), system-review.md:899). Route c (B) may be studied again once the CSB1 schematic of the board in hand and the RailSync choice (Q-183, D.2.3) settle whether GPIO 16/17 are free; taking RailSync from B2's terminal (PAQ-2 (b)) keeps B physically possible. C stays not advised (L-31). Ron's advice on the card was A (questions.md:54). Not built: the Pi's latch writer and the D-400 expiry (D.1.6). Who supervises: D-580 makes it one person for any test run (Ron's reading, to confirm with the owner), within reach of a hardwired e-stop for the whole run (D-509); whether it also covers supervised delivery runs that are not tests is open.

**Expansion (D-569).** No effect on the decision. A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249), a software cost only. B adds one listen-only device to the CAN chain, counted as a node against the length allowance (L-32; system-review.md:3206), uses the CSB1's only spare UART (Serial2, IO16 and IO17), so no second serial device can be added to the command station, and two of its about ten free header pins (U-301 UNVERIFIED), and rules out the 8874 shield (D.2.3); it also needs every turnout's latch index, so each added turnout changes its firmware or tables (Ron's inference from `<L index>`; UNVERIFIED).

**Status.** Q-163 fully answered (D-587): PQ-103 (A). The card had come back with the route c desk check at 03:44 UTC 2026-12-22 (20:44 Vancouver 2026-12-21, UTC-7).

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

**Ron's advice.** Stated in E.1.1, Q-164 (PQ-111) = Q-183 (PAQ-2): PAQ-2 (b) for the test oval, the physical audit's advice and the current one (PA-40; system-review.md:1819); step 2's earlier advice was PQ-111 (a) with conditions, otherwise (c) (system-review.md:959). Since D-587 chose no route c for now, (b) keeps route c (B) possible for a later study (D.2.2). At full size, step 4 proposes the command station's output A as a RailSync feed only, with no track, and output B for the reversing section (review/phase5-steps-3-5/step4-districts-and-buses.svg; P5-401; Q-194 PQ-401 waits for this report, D-577).

**Expansion (D-569).** The 8874 shield uses every CSB1 header pin and leaves only I2C for later inputs (PA-25; system-review.md:1566); PAQ-2 (b) leaves about 5 pins after route c and three detectors (P5-301; U-301 UNVERIFIED). At full size output A is a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (Q-195 PQ-402 (a), which waits for this report: one CSB1 booster per two districts), and D-440 needs one more CSB1-side detector input per added district. Checks: outputs, two per CSB1 (P-10); phase 1 uses all four of two boards and the full build-out all six of three, so D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); under PQ-407 (b) (D-582) the oval's boards move to phase 1 after its tests pass and no new CSB1 boards are bought for phase 1, so fewer boards are spare for growth (C.3.4); RailSync, one output feeds every booster's J110 in parallel at about 4.8 mA each through the PA-24 resistor, so it does not limit the booster count (system-review.md:3106); header pins, five full-size detectors and route c take 7 of the about ten (computed; U-301 UNVERIFIED), leaving about 3 before any station input (D.2.8). Route c is not built under D-587; its two pins stay counted while B may be studied again (this report's reading). Expansion supports PAQ-2 (b) on the test oval; at full size the booster scheme (PQ-402) and the detector inputs set the command station pin plan.

Where expansion adds to the advice (full size). Step 4 keeps a dedicated RailSync output (P5-401). PAQ-2 (b) at full size would free one booster output by feeding PD-1 and RailSync from output A, but a PD-1 short would then drop every booster district after 100 ms (system-review.md:3106; PA-23, P5-127). Safety comes first (D-569): the expansion route at full size is an added CSB1 booster per two added districts (PQ-402 (a), C.3.4), about $164.00 to $173.11 CAD per board (system-review.md:3548; about $190 CAD at the D-384 store price), plus a floating supply (not chosen or priced), a master relay contact (C.3.1; system-review.md:3264) and the PA-24 resistor. The 8874 shield is not the route, because it uses every header pin (PA-25).

**Status.** PQ-111 waits for this report (D-589, 23:12 UTC (16:12 Vancouver, UTC-7); D-533); the rest of Q-164 is answered (D.2.11, D.2.12). Q-183 waits for this report (D-539).

#### D.2.4 CAN cable pinout (Q-189 JQ-14, MAJOR)

**Question.** Which pinout do the CAN leads use?

**Why it matters.** The pinout is written three ways (J-20, PA-52, P5-129). The turnout wiring diagram follows NMRA S-9.7.1.1 (pin 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND). Main's O&M page puts CAN on the blue pair (pins 4 and 5) and ground on the brown pair (7 and 8). Nodes wired to different rules do not communicate, and main's rule puts CAN on the pins D-412 keeps open.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) S-9.7.1.1 | Pins 1 and 2 CAN_H and CAN_L, 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed between jacks and connected to nothing at the node; main's colour rule corrected by PR | Matches the standard and D-412 | A jack or breakout that fits perfboard needed (the Wurth part has a 1.27 mm footprint) | One PR to main docs/om/full-layout.md; every lead labelled "CAN, NOT ETHERNET"; 60 ohm check at commissioning | Possible with a stated change (L-44, J-20) |
| (b) Main's colour rule | Blue pair CAN, brown pair ground, screw terminals | Already on main | Conflicts with D-412 and S-9.7.1.1 section 6 | D-412 would need amending | Possible only with an amendment to D-412 |

**Ron's advice.** (a), stated in E.1.3, Q-189. A condition found only here: any RS-485 station bus must use a pin-numbered pinout on a connector that cannot mate with the CAN chain (PA-46).

**Expansion (D-569).** No effect; the advice stands, with the phase 1 jack below. One pin rule for every lead, pins 4, 5, 7 and 8 passed between jacks (D-412). The chain is extended only at its far end, the far terminator moved to the new last node at each stage (P5-410; system-review.md:3207); length headroom is in the D.2 reference figures; two RJ45 per node (system-review.md:3279), so neighbours need no change. P5-410's end of the phase 1 chain at T-S, with a jack for the extension and a 60 ohm check after each stage (system-review.md:3380), is the expansion-friendly form of (a) and is adopted here (no cost recorded). P5-410's lengths are from enclosure position E1; E2 or E3 changes them (system-review.md:3202). Full-size cable runs wait on joe-braun-FLOW's site measurements (D-600).

**Status.** JQ-14 waits for this report (D-584, 22:41 UTC (15:41 Vancouver, UTC-7); D-533). The rest of Q-189 is answered or waits as follows: JQ-11 (a), JQ-12 (b), JQ-13 (a) (D.2.6); JQ-15 and JQ-16 wait (D.2.5).

#### D.2.5 The CAN turnout link spec (Q-189 JQ-15, MAJOR)

**Question.** D-545 requires every machine and BOS-1 link to have a written link spec with an identity check and a heartbeat each way. How is that applied to the CAN turnout link, where the Pi may not transmit?

**Why it matters.** No CAN message set, frame format, freshness rule or node id rule exists (P5-105, P5-106, J-6). Two nodes on one id, or a box fitted at the wrong turnout, let one turnout's "lined" stand for another's. A repeated frame can look fresh.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Written spec, heartbeat node to Pi only | Node id written to EEPROM at commissioning and checked against node id straps at every boot (six straps: A8 to A11 and two more free pins; see below) (mismatch: FAULT, no keep-alive); every frame states the id, the D-444 tag, the firmware build and the DCC address obeyed; sequence and boot counters and a maximum age; Pi to node direction covered by DCC presence (D-412) and the CSB1 expiries (D-400 (1), D-441); listen-only enforced and checked on the Pi; fixed name for the gateway | Meets D-545's intent with no Pi transmit path onto CAN | Reads D-545's "each way" as met by other paths | Firmware and Pi service work; spec goes to main as a docs PR before any node firmware (P5-105); relies on the meaning of "district live" (D.2.12) | Possible with a stated change (J-6); gateway USB serial number UNVERIFIED (item J); otherwise key its fixed name on a labelled port (D-545 (1)) |
| (b) Gateway heartbeat | A fixed, rate-limited heartbeat frame from the gateway | Literal "each way" | Reverses D-400 (2); the gateway is no longer listen-only | A Pi transmit path onto the safety bus | Possible physically; conflicts with D-400 |

Minimum content of the spec (P5-105, P5-123, P5-140): 125 kbit/s and 11-bit identifiers; identifier = message class, then node id; full-state frames only; a fixed report period plus an immediate frame on change; RFID tags repeated as "last tag, age"; a diagnostic frame; any gateway overflow or error frame drops every latch; a per-node transmit rate limit; timings set from the stopping distance, with freshness on the Pi's monotonic clock.

Related, same card: **JQ-16, the isolated CAN supply.** The R1SX-0505 is unregulated and specified only from 10 % load, so at the ISO1042's idle load it can exceed the transceiver's 5.5 V recommended maximum (PA-20, J-21). Options in the table below. Ron's advice (E.1.3, Q-189): (a) for the oval with VCC2 measured before the ISO1042 is fitted; price (c) for full size.

| JQ-16 option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) R1SX-0505 with preload or regulator | 250 ohm 0.25 W preload or a small regulator on VCC2; the 1 kVDC barrier recorded | Parts already ordered | About 20 mA wasted per node | The node logic budget includes it | Possible with a stated change; voltage at 2 % load UNVERIFIED (J-21, L-43) |
| (b) R1SX-0505/H | The 3 kVDC version, with the same preload | Higher barrier | Different part | Order change | Not audited separately |
| (c) Integrated isolated transceiver | For example TI ISOW1044 in place of the ISO1042 and R1SX | One part fewer per node | SMD on an adapter; not checked | BOM change | UNVERIFIED (price, stock, footprint) |

Source of the table: system-review.md:2527-2531 (JQ-16).

**Expansion (D-569), JQ-16.** No effect; the advice stands. Each option is per node, with no node count ceiling. Under (a) the 20 mA preload is about 0.1 W per node from its 5 V supply (R1SX input, P-19), about 1.7 to 2.2 W for 17 to 22 nodes before buck losses (computed; zone sizing in PQ-406, C.3.3); under (c) each node has one part fewer.

**Ron's advice.** JQ-15 (a), stated in E.1.3, Q-189. The Pi-to-node direction rests on DCC presence (D-412), so the meaning of "district live" is part of this spec's safety case; the owner settled it as valid decoded DCC packets (Q-164 PQ-116 (a), D-589; D.2.12), and the spec relies on that rule.

**Node id straps: settled at six.** J-6 draws four straps on A8 to A11 and does not state the encoding. Read as a binary id, four straps give 16 ids, fewer than the 17 to 22 nodes at full build-out (P5-410; computed). The spec under (a) therefore reserves **six straps, read as a binary node id: 64 ids** (computed: 2 to the 6th), with a node id field of the same 6 bits. This covers the 17 to 22 nodes now plus growth (D-569). A.5.7 and E.1.3 use the same six straps and point here. How the count was set:

1. Node count. The chain's length allowance stops growth at about 38 nodes if no cable were added (computed: (300 - 71) / 6), and at about 30 to 32 nodes at the build-out's average spacing (17 plus about 13, or 22 plus about 10, D.2 reference figures, computed). Six straps (64 ids) cover that length-limited count with ids to spare; five (32 ids) may not (computed).
2. Pins. Six Mega pins per node: A8 to A11 and two more. Item J's pin table counts 49 of 68 pins with the audit proposals (A8 to A11 included), 50 with the servo power gate on D6 that item J proposes for JQ-2 (a), the option D-579 chose, and 53 with three optional reader resets, leaving 15 free (system-review.md:1957, :1963-1966). The two added straps make 52, or 55 with the resets, leaving 16 or 13 (computed). The six strap pins, and the whole budget after D-579 (the servo switch part and its pin) and D-585 (three emitter enables on D25 to D27 for PQ-108 (a); Serial1 to Serial3 on D14 to D19 for PQ-110 (a)), stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn; review/physical-audit/mega-node-pinmap.svg is OUT OF DATE in part (see List of figures).
3. Node ids. P5-106 sets the node id equal to the turnout id, but the full build-out also has 3 to 8 monitor and reader nodes with no turnout (system-review.md:3066). The spec gives those nodes their own range within the 64 ids.
4. CAN identifiers. 11-bit identifiers give 2048 values (computed: 2 to the 11th). The identifier is message class, then node id (P5-105 (b)). A 6-bit node id field leaves 5 bits for 32 message classes (computed); the split is not yet written, and the spec under (a) fixes it.
5. Gateway. One SH-C30G serves the full build-out (system-review.md:3281); its fixed name keys on its USB serial number if it has one (UNVERIFIED, item J).

Cost: two more Mega pins per node and the strap parts (not priced). Expansion (D-569) does not change the choice of (a); it adds these requirements to the spec.

**Status.** JQ-15 and JQ-16 wait for this report (D-584, 22:41 UTC (15:41 Vancouver, UTC-7); D-533).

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

| Option (full size, PQ-112 and JQ-10) | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Reader nodes on CAN | One node per reader group with the turnout node's design (Mega, isolated CAN, HSU readers) | One board type, one firmware base, one spare pool | More CAN nodes and 12 V load (PA-40) | Node count into the full-size plan | Possible with a stated change (J-16); HSU reach about 1 m decides which readers need a node (P5-411) |
| (b) Readers on the nearest turnout node over long SPI | SPI line drivers | None recorded (PQ-112) | Long SPI leads beside the track feeders (system-review.md:965); not the short lead D-409 condition 5 requires (L-122) | None beyond the cons | Not possible (L-122) |
| JQ-10 (b): reader nodes on a Nano R4 | As (a) on a cheaper board, about $33 CAD less per node, after the J-32 prototype (system-review.md:2476) | Lower cost | Second firmware and spare pool; unproven libraries | Depends on the JQ-17 (b) bench results (the Mega or Nano evaluation for D-539 is in the system overview) | UNVERIFIED (J-32 prototype) |
| (c) Readers only at turnouts | No reader nodes | No reader nodes | Blocks without turnouts get no identity or direction | Tracking gaps | Possible; tracking gaps |

Pros and cons of the full-size options: JQ-10 (system-review.md:2475-2477) and PQ-112 (system-review.md:961-965).

**Decision, oval.** (a), as Ron advised (Q-165 PQ-110, D-585, 22:46 UTC (15:46 Vancouver, UTC-7)): PN532 readers on the Mega's Serial1 to Serial3 (HSU), off the MCP2515's SPI bus. The card first advised (c) if a bench check held the loop budget, else (a) (system-review.md:951); the physical audit and item J, which read the reader board's interfaces, advised (a) (PAQ-3 (a), JQ-9 (a)). Ron's notes (D-527): (a) uses all three spare hardware serial ports, so a node has at most three readers and no other serial device; the Serial1 to Serial3 pins (D14 to D19) must be free of the node's other uses on the pin map, UNVERIFIED until review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) is redrawn (pin budget in D.2.5). Q-183 PAQ-3 and JQ-9 ask the same oval question; this report reads PQ-110 (a) as settling them in substance (not confirmed by the owner), while the Q-183 card waits for this report for its other parts (D-539).

**Reader rules decided (Q-189, D-584, 22:41 UTC (15:41 Vancouver, UTC-7)).**

1. JQ-11 (a), as Ron advised: widen the D-547 RFID bench lot with one pack of anti-metal tags and tests at real car height, with and without the car weight, and on a die-cast loco. The added pack's price is shown to the owner before any order (D-246, D-547).
2. JQ-12 (b), against Ron's advice (a) (direction from the straight-block pairs only): a longer pairing window for direction on the curve blocks (a code and configuration change by PR, occupancy.toml). Ron's notes: a longer window can pair reads from two different cars or a stopped and restarted train, so the window length and a rule for ambiguous pairs are set from the bench lot's measurements, and a curve-block direction never overrides the straight-block pairs.
3. JQ-13 (a), as Ron advised: keep D-409 (1); reader fields alternate until the bench lot measures interference.

**Ron's advice, full size.** Reader nodes on CAN (PQ-112 (a), JQ-10 (a)), stated in E.1.3, Q-167 (PQ-112) = JQ-10. A classic Nano cannot take the readers within D-409 (PA-45); the Mega or Nano question (D-539) is covered in the system overview.

**Expansion (D-569).** No effect on the oval decision or the full-size advice; growth supports reader nodes on CAN. HSU caps each Mega at three readers, so more readers mean more nodes; at full size 10 to 40 readers, depending on JQ-10 and the D-409 pattern (system-review.md:3042), and HSU reach of about 1 m (U-409) decides which need a node. Checks: UARTs, the KS0002 has four with Serial0 on the USB chip (P-15), so HSU leaves no spare UART and no RS-485 (L-111); pins, D.2.5; node count, reader nodes are among the 3 to 8 non-turnout nodes (system-review.md:3066) with their own ids (D.2.5); far end, each joins there, 6 m of allowance each (P5-410), about $94.66 CAD per Mega reader node (system-review.md:3268). Oval option (d) is that pattern on the oval, at four more nodes. The Mega keeps pins free (D.2.5); the Nano R4 uses 21 of 21 (system-review.md:2537) and the classic Nano node has no free UART or pin (L-112); the board choice is D-539's. JQ-11 to JQ-13 apply to each reader and set no ceiling.

**Status.** Q-165 answered in part (D-585): PQ-108 (a), PQ-110 (a), PQ-121 (a); KQ-1 (lamp driver) waits for this report (D-533; D.3.3). Q-189 JQ-11 to JQ-13 answered (D-584). Q-183 waits for this report (D-539). PQ-112 waits for this report (D-547).

#### D.2.7 Full-size machine links and the USB reach (Q-184 PAQ-6, with PQ-114, MAJOR)

**Question.** How do the full-size machines (elevator, fridge, Glacier Station, wall lift, hatches) and order stations link to the Pi?

**Why it matters.** From a control enclosure in the print area (position E1), the stations are 7.7 to 10.9 m away by route: loading 9.4 m, unloading 10.9 m, hatch 1 8.6 m, hatch 2 7.7 m (PA-16). These routes, and the positions E1 to E3 below, rest on the preliminary floor plan (D-519) and the layout study; they wait on joe-braun-FLOW's site measurements (D-600). One passive full-speed USB segment reaches about 5 m (U-18, the USB 2.0 specification not read), and each isolator counts as a hub tier toward the five-tier limit. A TTL serial lead of 8 to 11 m is outside any standard (L-20). The owner also requires room for more trains, lifts and order stations (D-501 (2)) and asks whether BOS-1 can link by CAN or a Cat cable (D-501 (3)).

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Enclosure in the print area, station hub H2 | J5 adapters and the BOS-1 isolator sit at the stations on a self-powered hub H2, fed from H1 through an active USB repeater; short J5 leads | Keeps the D-333 and D-503 links as decided | H2 brings the Pi's ground domain into the stations beside 24 V and DCC wiring; one hub loss stops every machine (P5-152); a spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7); hatches are not within 5 m of H2 | A station receptacle for H2; the hatches need their own plan | Possible with a stated change (L-20) |
| (b) Enclosure at E2 (pool table room, against the corridor wall east of the lockers) | Pi, CSB1 boards and boosters near the stations | Stations and BOS-1 within about 2 to 6 m: one USB segment and short J5 leads (PAQ-6 (b)); an operator at the stations also has the master e-stop | Hatch 1 about 12 m, beyond one 5 m segment; district runs to the oval's west end about 7 to 8 m longer than from E1, so the L-119 margin shrinks; no floor-level receptacle; screen and keyboard move with it (T3) | District and booster plan redone (PA-40): heavier bus or a second booster position; Q-170 positions | Possible with a stated change (layout study, enclosure table E2; D-543) |
| (c) Station bus on Cat5e | One isolated adapter at the Pi; a transceiver at each station (RS-485 polled by the Pi, or a second CAN segment with an active gateway) | Made for distance (RS-485 1200 m at 100 kbit/s); one barrier point; room for more stations (D-501 (2)) | New hardware and firmware at every station; Rev H has no transceiver header; BOS-1 needs a 3.3 V transceiver (L-82) | Answers PQ-114; pinout must not mate with the CAN chain (PA-46); never on the turnout CAN segment | Possible with a stated change (L-82, L-113); the Pi adapter UNVERIFIED (L-110) |
| (d) Enclosure at E3 (arrival area, against the boardroom's east face) | Pi, CSB1 boards and boosters near the oval's west half | Shortest district runs to the oval's west half; close to T4; general receptacle on that face | Stations about 13 to 16 m by route, so a station bus or H2 with repeaters (PA-16); under the arrival loop (catch, D-532); in a seating area beside the suite entry (L9) | Machine links become the longest of the three positions | Possible with a stated change (layout study, enclosure table E3; D-543) |

PQ-114 (the deferred Q-044, which bus the huts, machines and stations use) gives the long-term frame (P5-134, system-review.md:780-816): (a) CAN for every sensing and turnout node with the Pi listen-only, and the machines and order stations on their own isolated links (USB within reach; beyond it a separate RS-485 station bus or point-to-point RS-485), never the turnout CAN segment; (b) one RS-485 polled bus for huts, machines and stations beside the CAN bus; (c) everything on CAN with a transmitting gateway, which needs a change to D-400. Machines and BOS stations need answers from the Pi, so on the turnout CAN bus they would need a transmitting gateway, which D-400 (2) excludes.

Positions E1, E2 and E3 come from the layout study's control enclosure table (review/full-size-layout-study-2026-12-22.md, rows E1 to E3), prepared for D-543.

**Ron's advice.** Stated in E.1.4, Q-184 (PAQ-6): decide the enclosure position first (Q-170; E1, E2 and E3, D-543); with the print area, (a) for the first full-size runs and (c) as the long-term path under PQ-114 (system-review.md:1860). PQ-114 (deferred, E.3): (a), confirmed after the test-track CAN bench checks and once the station and service block locations are known (system-review.md:982).

**Expansion (D-569).** Growth strengthens (c) as the long-term path; no effect on the advice for the first full-size runs. Option (c) has room for more stations and BOS units (D-501 (2)) on one cable with one barrier point at the Pi. Option (a) is limited by hub ports (H1 already takes 7 to 10 devices, U-318), the five-tier limit with each isolator a tier (U-18 UNVERIFIED) and a hub port within reach of each added station; each added BOS unit on USB needs its own isolator (D-503). E2 shortens the machine links and lengthens the district runs; E3 does the reverse. Checks:

1. Ports. The Pi's four USB-A ports are all used (L-2 to L-5; P-1; L-14), so every added machine or BOS unit on USB takes a hub port. H1 needs 7 or more ports, 9 with hatch boards (L-5); the owned hub has 4 (P-5). Each added BOS unit on USB also takes a 2107 isolator (D-503), about $51.00 CAD (repo figure, unverified, system-review.md:393), and an adapter with a serial number (P-7).
2. Spare ports. A spare hub port within reach of a Rev H invites the USB-C lead that bypasses its isolator (PA-7, SAFETY), so spare capacity is kept as labelled spare ports on H1 in the enclosure (D.3.3), not on a station hub H2; safety comes first (D-569).
3. Boards. Rev H has no I2C, SPI, CAN or RS-485 header (P-32), so under (c) a Rev H station needs a transceiver board, and BOS-1 a 3.3 V transceiver and a spare GPIO for its enable line (L-82; U-38 UNVERIFIED). Of 10 Rev H boards ordered (D-530), six are named for machines (system-review.md:3290), a seventh if the unloader needs a second (L-68, U-318), so 3 to 4 are spare (computed).
4. Bus length. About 11 m plus the BOS stations at full build-out against RS-485's 1200 m at 100 kbit/s (system-review.md:3214); the Pi's isolated adapter is not chosen (L-110, UNVERIFIED).
5. Enclosure. At full build-out it holds three CSB1 boards with their supplies, the gateway, isolators #1 to #3, hub H1, the master relay and TB-1 to TB-5, with heat, ventilation and front access open (system-review.md:3236); D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102).

Where expansion adds to the advice: whichever position is chosen, size the enclosure for a fourth CSB1 with its floating supply and a fourth DC contact on the master relay (system-review.md:3264; C.3.1); the CSB1 is about $164.00 to $173.11 CAD (system-review.md:3548), its supply not chosen or priced. Before phase 1 is wired, choose and read the Pi's isolated RS-485 adapter (L-110) and check the ESP32-S3-Zero's spare GPIO (U-38), so that (c) is physically checked before stations are added; until then D-527 keeps (a) for the first full-size runs. PQ-114 (a) keeps machines and order stations off the turnout CAN segment (P5-134), so added stations take no node count or length from it; PQ-114 (c) would need a transmitting gateway, a change to D-400. No effect on the PQ-114 advice.

**Status.** Q-184 waits for this report (D-533, 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7)). PQ-114 stays deferred to after Phase 5 (D-547). Q-170 (screen and enclosure positions) waits for this report. The station distances and enclosure positions wait on joe-braun-FLOW's site measurements (D-600).

#### D.2.8 How station holds reach the CSB1 (Q-193 PQ-305, SAFETY)

**Question.** How do the stop beams and the station holds (the unloader's not-home hold, and cart at bottom if a CSB1 input is the chosen method) reach EX-RAIL on the CSB1?

**Why it matters.** These holds are meant to work with the Pi offline (D-511 (4), D-517 DR3 (a), D-510 (1)), but they have no physical path to the CSB1 (P5-301, BC-301). The oval needs 4 stop-beam inputs, up to 2 more if the parking siding gets beams (UNVERIFIED), and up to 2 station holds: 6 to 8 inputs, up to 10 at full size with the hatches (system-review.md:2815), against about 5 free pins without the 8874 shield and none with it. The pins are 3.3 V; at full size the runs are 9 to 11 m; no isolation is designed. A "station node" hold does not reach EX-RAIL without the Pi, because the gateway only listens and no route c is built (PQ-103 (A), D-587).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) One isolated input board at the CSB1 | An optocoupler per input; field loops powered from the station side, wired so an open loop reads "stop" or "not home"; into direct pins or a 3.3 V I2C expander EX-RAIL reads | Pi-independent as decided; one barrier point; could also take BD20 outputs, which PQ-115 (a) does not need (D-587: no CSB1 inputs) | A new board and cable runs; expander support on the KITT build UNVERIFIED (U-302) | CSB1 pin plan; the 8874 choice (D.2.3) sets direct pins or expander | Parts not chosen; UNVERIFIED |
| (b) Relay cut-outs where possible | The D-506 pattern at each station siding (PQ-301); only the stop beams need CSB1 inputs | Fewer inputs (4 on the oval, up to 6); also stops a hand-driven train | Replacing the not-home hold with a cut-out amends D-511 (4) unless accepted as the station-node hold; the beams still need (a) | As (a), smaller | Relay parts UNVERIFIED (L-94, BC-306) |
| (c) Through the Pi until a CSB1 bridge exists | Holds read by station boards and enforced by the Pi | No new hardware | Not Pi-independent; against D-511 (4), D-517 DR3 (a) and the purpose of D-510 (1) | Those decisions amended | Possible (existing links) |

**Ron's advice.** (b) with (a) for the remaining inputs, stated in E.1.4, Q-193 (PQ-305). The reason, given here only: cut-outs need no pin and also stop a hand-driven train, and the 4 to 6 beam inputs still need isolation over 9 to 11 m (system-review.md:2960-2975).

**Expansion (D-569).** Each added station adds stop beams and holds. Cut-outs (b) need no CSB1 pin and are added per station, one D-506 relay per siding (relay not chosen or priced, L-94); the remaining inputs go through (a), where an I2C expander adds inputs without header pins (U-302 UNVERIFIED). Checks: station inputs reach up to 10 at full build-out with the hatches (system-review.md:2815); with route c (2) and five district detectors (D.2.3), about 17 inputs against about ten free header pins (computed; U-301 UNVERIFIED), so direct pins do not cover the D-554 build-out; cut-outs reduce the station inputs to the stop beams. How many expanders the KITT build can read, and at which addresses on the CSB1's IO21 and IO22 bus (system-review.md:1566), is not checked (UNVERIFIED; added to U-302).

Where expansion changes the advice: the inputs that remain after (b) go to (a) in its I2C expander form, not to direct header pins, subject to the U-302 bench read (including the stop-beam read rate). If U-302 fails, direct pins take at most about 5 inputs (route c and three detectors, P5-301), or about 3 with all five full-size detectors (D.2.3; computed, U-301 UNVERIFIED), and the station count cannot grow beyond what cut-outs cover. Expander part not chosen or priced. Safety is unchanged: an open loop reads "stop" or "not home" in either form.

**Related answers on the same card (D-583).** PQ-303 (a) adds a catch under every transfer point and a hardwired check that the car or cart is in place, not a Pi check alone; PQ-304 (a) gives the wall lift D-482's detect-and-release rule with a hold that cannot trap a hand. Where the in-place check is read (a station board, a cut-out or a CSB1 input) is not yet designed; if it takes CSB1 inputs, it adds to the count above (this report's reading). The catch, the in-place sensors and their hardwired path, and the lift's release path are UNVERIFIED under D-527 (BC-301 to BC-310) until checked from datasheets or the parts before any build or purchase.

**Status.** Q-193 answered in part (D-583, 22:39 UTC (15:39 Vancouver, UTC-7)): PQ-303 (a) and PQ-304 (a), as Ron advised; PQ-301 and PQ-305 wait for this report (D-533). No automated leg runs before these inputs exist (D-517, D-510).

#### D.2.9 Block occupancy light data at full size (Q-195 PQ-408, MAJOR)

**Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data?

**Why it matters.** The owner approved five lights per block (2026-12-12). On the oval, lights 2 to 4 are driven from Pi data through hut 0's USB link. At full size the nodes are on CAN and the gateway only listens, so these three lights have no data path. Lights 1 (BD20) and 5 (node lost) work locally (P5-420).

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) DCC accessory commands | EX-RAIL sends per-block accessory states from the Pi's occupancy data, and a "Pi lost" state when the Pi-alive expiry fires; each reading node decodes them from its own district tap and drives a PCA9685 | No new link; D-400 (2) unchanged | More DCC traffic for 20 blocks; a dead district leaves its lights showing unknown (the correct reading); for street lamps the owner chose node clocks over DCC commands (D-555) | An accessory address plan for the blocks; a PCA9685 per node | Possible with a stated change (EX-RAIL and node firmware); PCA9685 and its pins on the node UNVERIFIED (U-423) |
| (b) Light controllers on USB, as hut 0 | Megas with PCA9685 boards on hub H2, with leads to each fixture | The approved hut 0 design | I2C bus length across the layout UNVERIFIED; more USB devices beyond one segment (D.2.7) | More USB devices and a light bus | UNVERIFIED |
| (c) The Pi transmits on CAN for lights only | A transmit socket for one frame type | Direct | Amends D-400 (2) and the J-6 no-transmit rule on the safety bus | A Pi-sourced frame type on CAN | Possible physically; conflicts with D-400 |
| (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK | Fixtures with two LEDs fitted, or five with three unused | No new path | Changes the owner's 2026-12-12 approval for the full layout | Fixture changes | Possible |

**Ron's advice.** (a), stated in E.1.2, Q-195 (PQ-408): it needs no new link and keeps D-400 (2) (system-review.md:3556-3571).

**Expansion (D-569).** No effect on the advice, with two reservations. Option (a) grows with the accessory address plan; DCC traffic above 20 blocks is not computed (UNVERIFIED); no new link or node; a block added at the far end is lit by the node that reads its BD20. The address plan for 20 blocks is not written, and the I2C addresses on each node (PCA9685 for the lights, U-423; real-time clock for the street lamps, D-555, U-418) are not checked (UNVERIFIED). Reservations: accessory addresses for added blocks, and two free I2C addresses on each node (U-418, U-423). Option (b) adds USB devices and light buses beyond one segment (D.2.7); (c) adds a Pi transmit path on the safety bus; (d) needs nothing per block.

**Status.** Q-195 answered in part (D-582, 22:36 UTC (15:36 Vancouver, UTC-7)): PQ-407 (b), against Ron's advice (a); PQ-402, PQ-406 and PQ-408 wait for this report (D-533).

#### D.2.10 E-stop indication on KITT LINK (Q-197 PQ-501, MAJOR)

**Question.** Should KITT LINK show the state of the e-stops and the track power stop, as an indication only?

**Why it matters.** D-509 keeps every e-stop off the Pi. As a result nothing on the screen says which stop is pressed, and after a stop the CSB1 can keep showing its last power state while the rails are dead (P5-504, PA-1). Each Rev H station board already reads its own e-stop contact on J6, so the station states exist on boards with a Pi link; the master stop and the track power stop are read by no board.

| Option | How it works | Pros | Cons | Effect | D-527 |
|---|---|---|---|---|---|
| (a) Station states plus master and track power stop | Each Rev H reports its J6 state as a message class over J5 (in its D-545 link spec), with no new contact or input. The master stop and the track power stop each get a second contact block, electrically apart from the stop contacts, as one NC contact into one hut 0 Mega input: pressed or a broken wire reads PRESSED; a stale hut 0 reads UNKNOWN. The Pi only refuses a start while any stop reads pressed or unknown | The operator sees which stop is pressed before resetting; the station part needs no hardware | Two contact blocks and two hut 0 inputs; low-level contacts needed; hut 0 must stay powered when the master is pressed (UNVERIFIED); BOS-1, the hatches and the wellness room stop have no reporting path until their boards are designed | Two hut 0 inputs; one message class per Rev H spec; new Alarms sources (P5-133); no change to any stop circuit | Contact blocks, contact current and free hut 0 inputs UNVERIFIED (HW-6) |
| (b) Station states only | As (a) for the stations | No new contact or input | The two stops that drop track power are not visible at the screen | hut 0 unchanged | Possible (existing J6 and J5) |
| (c) Master and track power stop only | As (a) for those two | Two inputs on one board; no Rev H firmware work | A pressed station e-stop is not visible at the screen | Rev H link specs unchanged | As (a), HW-6 UNVERIFIED |
| (d) No status to the Pi | Each e-stop has its own lamp or flag; the operator walks the layout before a reset | Nothing on screen can be mistaken for the stop | No help after a stop; relies on the written procedure (P5-505) | None | Possible |

**Decision.** (a), as Ron advised (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)): station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop; indication only, never a stop path through the Pi (D-509). Ron's reason: on the test oval for the stops that exist there, and on the full layout, where walking to every button over about 237 ft is slow (system-review.md:3977). (237 ft is the route length at D-523, system-review.md:3996; the combined route revision 2 has about 255 ft of main, system-review.md:3035.)

**Expansion (D-569).** No effect on the decision. Each added Rev H station reports over its own J5 with no new hardware; the master and track power stops stay two hut 0 inputs whatever the station count (free inputs UNVERIFIED, HW-6). E-stops grow from ES1 to ES5 and the master in phase 1 to ES1 to ES7 or more (system-review.md:3070), each with its station relay (PA-30), the ES2 relay with up to seven isolated contacts (U-317). A station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed. Option (c) scales the same way for the two stops; (b) and (d) add nothing per station.

**Status.** Q-197 fully answered (D-574). The status contact parts, their contact current and two free hut 0 inputs stay UNVERIFIED (HW-6), and each Rev H link spec needs the J6 message class (D-545). The other Q-197 parts (PQ-503 (a), PQ-504 (a), PQ-306 (a)) are in B.9; PQ-503 (a) puts the core Alarms tab, to which option (a) adds alarm sources (P5-133), before the test oval's first live run.

#### D.2.11 Related items covered elsewhere in this report

| Item | Card | Why it bears on communications | Status |
|---|---|---|---|
| Rev H J5 and the motor connector J3 are the same JST XH-4 part; a J5 lead in J3 puts motor output onto the Pi side (PA-6, PAQ-7) | Q-180 | Every Rev H link; the 10-board order (D-530) | Waits for this report (D-551) |
| Wired keyboard and Pi Bluetooth off for the run's ON and GO answers | PQ-118 | A wireless keyboard is a radio path to the motion prompts | Waits for this report (D-544 (4)). At full size the keyboard also confirms unloading within sight of the pickup (Q-197 PQ-306 (a), D-574, against Ron's advice (c)); its USB run waits on joe-braun-FLOW's site measurements (D-600) |
| How the track power stop latches (PA-1, PAQ-1) | Q-181 | The CSB1 stays up on USB after a DC cut unless the lead has VBUS open | Waits for this report (answered "Wait for stakeholder report" at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7); the power ban of D-215 and D-451 holds meanwhile; questions.md, Q-181 row) |
| District restore after a booster trip, what "district live" means, the reaction to a dead district, district names (PQ-104, PQ-116, PQ-117, PQ-123) | Q-164 | DCC is the command path to the nodes; these decide how its loss is read | Answered (D-589, 23:12 UTC (16:12 Vancouver, UTC-7)), each as Ron advised: PQ-104 (b), restore at the booster's own reset button (D-441; bench check condition, else (a)) and PQ-117 (b), e-stop every loco and power off a dead district (both in D.1.3); PQ-116 (a) (D.2.12); PQ-123 (a), rename the districts, confirming D-567 (JQ-8 (a), for example CS-MAIN and CS-PROG). PQ-111 waits for this report (D.2.3) |
| Signal heads that lead into another district (PQ-120) | Q-166 | A node lowers its heads only for its own district | Answered (b), as Ron advised (D-581, 22:31 UTC (15:31 Vancouver, UTC-7)): district gaps placed so no signal head leads across a district boundary, no new parts; where a gap cannot be placed so, Ron's fallback (a), a second DCC-presence input on that node, comes back as a new card. Q-166 fully answered |
| Mega or Nano; one controller per turnout or per pair (PAQ-4, JQ-17, JQ-18) | Q-183 | Pins, UARTs and the reader options above depend on the board | Waits for this report (D-539). Its PAQ-3 (oval readers) is settled in substance by PQ-110 (a) (D-585; D.2.6, this report's reading, not confirmed by the owner) |
| Phase 1 turnouts, 6 or 8 | Q-190 | Sets the phase 1 CAN node count (8 to 11) and where the phase 1 chain ends (T-S, P5-410) | Answered "Wait for stakeholder report" (D-568, 20:42 UTC (13:42 Vancouver, UTC-7)); an open question (D-533) in E.1.5, with Ron's advice (questions.md:20) and the superseded lean for (b) 8 of 20:14:24 UTC (13:14 Vancouver, UTC-7). Step 4 keeps both cases (6 or 8; M-PD1 needed with 6) |
| Wellness room hatch command path | Q-155 | Through the Pi, from the CSB1 like a turnout, or both; Rev H cannot take a CAN command (PA-34) | Deferred to research task R-wall-hatch (D-502) |
| Reversing section output and proof that it is live (PQ-401, PQ-403); whether the master e-stop also drops the 12 V node supplies (PQ-404) | Q-194 | A monitor node on CAN is one option for PD-2; nodes powered or off after a master stop decides whether CAN reports continue | Waits for this report, all parts (D-577, 22:23 UTC (15:23 Vancouver, UTC-7)); no full-size wiring, reversing hardware or turnout placement is fixed until the report's answers |

**Expansion (D-569), per row.** The options and advice are where each row points; the communication side is checked here.

1. Q-180 (J5 and J3). No effect; the advice stands. The keyed-lead fix applies to every added Rev H board (10 ordered, 3 to 4 spare, D.2.7).
2. PQ-118 (wired keyboard). No effect; the advice stands. One keyboard at the Pi whatever the layout size; its reach (within 5 m of the Pi or a hub, HW-3) follows the enclosure position (D.2.7) and, under PQ-306 (a), the pickup position (D-574: USB limits or a powered extension, no wireless keyboard; UNVERIFIED).
3. Q-181 (track power stop latch). The advice stands. The master relay needs one DC contact per CSB1 lead: 2 in phase 1, 3 at full build-out (system-review.md:3264), a fourth if D-501 growth adds a fourth CSB1 (system-review.md:3102); a relay with a spare DC contact keeps that open (part not chosen or priced, C.3.1).
4. Q-164 (PQ-104, PQ-116, PQ-117, PQ-123). Each added booster district needs the same restore path (P5-110), under PQ-104 (b) a person pressing that booster's own reset button (D-441), and the same live or dead reading; none sets a count limit. PQ-116 is checked in D.2.12; PQ-104 in C.3.7.
5. Q-166 (PQ-120). D-581's own note: on the full layout each new district boundary is placed against its heads the same way (D-569). Added districts add boundaries, each handled by gap placement or, where that fails, a new card. No ceiling.
6. Q-183 (Mega or Nano; per turnout or per pair). The Mega has pins free (D.2.5) and no UART free once the readers are on HSU (PQ-110 (a); L-111); the Nano R4 uses 21 of 21 pins (system-review.md:2537); the classic Nano node has no free UART or pin (L-112). One controller per pair reverses D-387 (SAFETY), and at full size a dead pair node takes out both turnouts of an interlocked pair (system-review.md:2385). Growth favours one Mega per turnout; the decision is D-539's.
7. Q-190 (phase 1, 6 or 8 turnouts). T-W and T-S are where the later phases join the inner loop; laying them in phase 1 avoids lifting the loop later (review/full-size-layout-study-2026-12-22.md:519-522). Both stage orders extend the CAN chain from T-S, where P5-410 ends the phase 1 chain with a jack (system-review.md:3378-3380). With 6, M-PD1 reads three BD20s over LOGIC leads of up to about 6 m (U-426 UNVERIFIED), about $94.66 CAD (system-review.md:3268); with 8, the T-W and T-S nodes, about $237.64 CAD each (system-review.md:3267), are needed at full build-out in any case. Growth supports Ron's advice of 8; the card stays open (D-568).
8. Q-155 (hatch command path). Each added hatch needs its own Rev H board (L-77) and the command path R-wall-hatch chooses; Rev H cannot take a CAN command (PA-34). No other effect; deferred (D-502).
9. Q-194 (PQ-401, PQ-403, PQ-404). The advice stands. Each added reversing section takes one more CSB1 output (system-review.md:3038; D.2.3, C.3.4); under PQ-403's monitor node option, PD-2 proof is one more CAN node (about $94.66 CAD, system-review.md:3268). PQ-404 is checked in C.3.6.

#### D.2.12 What "district live" means (Q-164 PQ-116, SAFETY)

**Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (system-review.md:992-997)

**Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from a CSB1 output in DC mode (PWM), from CSB1 auto-retry pulses into a short and from a noisy tap, so an edge count can read a dead district live, and a stale "live" lets a dead district's blocks read clear on their BD20s (P5-108). The CAN link spec advised in D.2.5 (JQ-15 (a)) covers the Pi-to-node direction with DCC presence (D-412), so this definition is part of that spec's safety case. The CSB1-side district detectors (D-440) use the same definition.

| Option | How it works | Pros | Cons | Effect on the rest of the design | D-527 |
|---|---|---|---|---|---|
| (a) Live only on valid decoded packets | Node firmware counts good packets (preamble and checksum good) from NmraDcc's packet callback at a minimum rate within a set window. On the CSB1 side, a conditioning stage gives a steady level only for decoded DCC (for example a small decoder with its own watchdog) (P5-108 action) | Rejects PWM, retry pulses and noise; meets D-395's "fresh DCC-presence proof" | Amends D-412's edge rule; firmware at every node; a conditioning stage per CSB1-side detector, part not chosen | Node firmware and the CSB1-side detector design (D.1.3 detector row); JQ-15 (a) relies on it | Nodes: possible with a stated change (the tap already reaches D3, an interrupt pin, L-49; system-review.md:1565); firmware only. CSB1 side: UNVERIFIED (no conditioning part chosen; a polled expander cannot do it, P5-108, L-35) |
| (b) Edges with a monostable | A retriggerable monostable after the 6N137 gives a steady level while edges arrive | Meets D-412 rule 2 as written; few parts | Still accepts DC-mode PWM and retry pulses (P5-108) | No change to D-412 | UNVERIFIED (no part chosen) |

**Decision.** (a), as Ron advised (D-589, 23:12 UTC (16:12 Vancouver, UTC-7)): a district counts live only on valid decoded DCC packets; PWM, retry pulses and noise are rejected. Ron's reason: only packet decoding rejects PWM and retry pulses (system-review.md:997). This amends D-412's edge rule for the nodes and for the CSB1-side detectors. Still to build: the node firmware; the CSB1-side conditioning stage has no part chosen (UNVERIFIED).

**Expansion (D-569).** No effect on the decision. Option (a) runs in node firmware: the tap reaches D3, already in the pin map (L-49; system-review.md:1565), so no node pin is added. Each added district needs one more CSB1-side detector, conditioning stage and CSB1 input (D-440; D.3.6); five full-size detectors and route c take 7 of the about ten free header pins (D.2.3, computed; U-301 UNVERIFIED). With the 8874 shield the detectors go on an I2C expander, which a raw poll cannot use for edge counting (P5-108, L-35), so the conditioning stage is also what lets detectors move onto an expander as districts are added (Ron's reading). Option (b) has the same pin cost.

**Status.** Q-164 answered except PQ-111 (D-589); PQ-116 (a) as above.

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

Figure D3 (fig/D3-d527-verdicts.svg) shows the verdicts by group and lists every audit row (L-1 to L-123) that is not possible or UNVERIFIED; the rows later steps added are in D.3.4 (Appendix 2). Figure D2 (fig/D2-links-full-size.svg) shows the full-size buses and runs against their limits; the floor plan of those runs is review/phase5-steps-3-5/step4-districts-and-buses.svg. The power tree, the turnout node pin map and the CSB1 pin map are in review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures), review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) and review/physical-audit/csb1-pins.svg (OUT OF DATE in part, see List of figures).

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
| PA-3 | The keep-alive cannot cut the servo or lamp rail; the servo has no supply | Servo buck and a rated switch per node; the servo is powered only during a move (Q-187 JQ-2 (a), D-579), its switching part and pin UNVERIFIED (D-527); lamp rail per PQ-121 (a) (D-585) |
| PA-4 | Cutting motor power at a Rev H removes holding torque and does not reach the D-511 safe state | Q-182 answered (a): passive safe states (D-540) |
| PA-5 | The elevator moves by itself at every power-up | No motion after power-up until an explicit RESET |
| PA-6 | A Rev H J5 serial lead fits the motor connector J3 | Q-180 (PAQ-7), waits for this report |
| PA-7 | A USB-C lead from a Rev H controller to the Pi or a hub bypasses the ISO7742 | Labelled ports; no spare hub port within reach of a Rev H |
| PA-8 | The elevator bottom limit cannot also drive the D-506 cut-out relay | A second pole or switch wired to the relay |
| PA-9 | Break-beam sensors read "clear" on a broken wire or a dead receiver | Emitter-off test or an active-level sensor |
| PA-10 | The unloader-to-gondola handoff has no hardwired permissive | Second top-switch contact or a mechanical stop |
| PA-11 | Radios on safety controllers are off only by firmware | D-553 (1): radios off, checked at commissioning |
| PA-12 | The whole-fridge plan cuts air ports in a cabinet whose tubing and refrigerant are unknown | riley316 states model and refrigerant on #172 |
| PA-13 | A MAX7219 or MAX7221 is not dark when its controller fails (only if a matrix driver is picked) | Ron's advice: keep the TBD62083APG; KQ-1 waits for this report (D-585) |

**Expansion (D-569), the actions above.** Most actions repeat for each item added for growth, with no ceiling: PA-2 (MAX_CURRENT on every added booster output), PA-3 (servo buck and rated switch on every added node), PA-4, PA-5, PA-8, PA-9 and PA-10 (every added machine or station), PA-11 (radios off on every added board, D-553 (1)), PA-12 (one fridge). Three bear on growth:

1. PA-1 (Q-181). One DC contact per CSB1 lead on the master relay; a fourth CSB1 needs a fourth contact (system-review.md:3102, :3264; D.2.11 item 3).
2. PA-7. Spare USB ports for growth are kept on hub H1 in the enclosure, not on a station hub within reach of a Rev H; safety comes first (D-569; D.2.7, check 2).
3. PA-13. The TBD62083APG pair gives each node 16 lamp outputs on 16 pins (L-57); added lamps per node fit only within the Mega's free pins (budget in D.2.5) or on a PCA9685 (U-423 UNVERIFIED). A MAX7221 needs only 3 pins and fits (system-review.md:1565), but it is not dark when its controller fails (PA-13, SAFETY), so safety keeps the TBD62083APG; the advice stands. KQ-1 waits for this report (D-585); the CROR signals task (D-611) works the aspect logic with lamp pins and drivers left open until KQ-1 is answered.

#### D.3.4 Every link and power path, with its verdict

The full table is Appendix 2: all 123 audit rows (L-1 to L-123) by group, with the verdict after the adversarial checks, the change the audit names and, for rows that are not possible or UNVERIFIED, the audit's reason; then the 17 rows that later steps added under the same test (item J and steps 3 to 5). After each group a "Growth ceilings (D-569)" note names the verdicts in it that limit growth beyond the 14-turnout build-out of D-554; D.3.6 item 4 summarises them. The counts below are taken from the rows of Appendix 2.

| Group in Appendix 2 | Rows | Possible | Possible with a stated change | Not possible | UNVERIFIED |
|---|---|---|---|---|---|
| Pi and USB (L-1 to L-20) | 20 | 2 | 10 | 6 | 2 |
| Command station and booster (L-21 to L-37) | 17 | 4 | 10 | 3 | 0 |
| Turnout node (L-38 to L-59) | 22 | 3 | 16 | 1 | 2 |
| Rev H, BOS-1 and stations (L-60 to L-89) | 30 | 7 | 15 | 4 | 4 |
| Mains, supplies and e-stops (L-90 to L-100) | 11 | 2 | 4 | 0 | 5 |
| Open options (L-101 to L-113) | 13 | 1 | 10 | 1 | 1 |
| Cabling and distances (L-114 to L-123) | 10 | 3 | 6 | 1 | 0 |
| Total, audit rows | 123 | 22 | 71 | 16 | 14 |

The 16 audit rows that are not possible as designed: L-6 (a bus-powered hub on Pi port D), L-8 (the Pi's USB budget on a 3 A supply), L-12 (BOS-1 board v1 native USB behind its isolator), L-14 (booster CSB1 USB to the Pi), L-15 (Rev H Zero USB-C to the Pi or a hub), L-16 (turnout Mega USB-B to the Pi), L-30 (route c on Serial2 with the 8874 shield), L-31 (route c over Wi-Fi), L-33 (no supply for the CSB1-side detectors), L-53 (the servo power path), L-67 (the elevator bottom limit reused for D-506), L-68 (the unloader's sensors on one Rev H), L-69 (the unloader's I2C sensor), L-81 (BOS-1 board v1 controller sockets), L-112 (a MAX485 on the Nano node) and L-122 (full-size readers in blocks with no turnout). Of the 17 later rows, four are not possible as drawn or designed: J-14 (readers on the MCP2515's SPI bus as drawn; the owner chose HSU instead, PQ-110 (a), D-585), BC-301 (stop beams to CSB1 inputs; PQ-305 waits, D-583), the step 4 USB row to the stations and hatches as one segment (Q-184) and P5-420 (block light data for lights 2 to 4 at full size; PQ-408 waits, D-582). The change each needs is in its Appendix 2 row; the cards that settle them are in D.3.6.

#### D.3.5 What must be checked on parts before any purchase

D-527 (2): no option goes to the owner as workable unless its connections are verified or marked UNVERIFIED with the check it needs. The list below groups the unverified items of the audit and of the later steps (U-, L-, HW- and item J) and the part choices their findings require. Groups 1 to 4 are the audit's, by when the check can be done; group 5 holds the communication checks added by steps 3 to 5, item J and the owner's answers since draft 2 (D-574 to D-589), with the time of each check in its own column; group 6 holds the checks that the expansion lines of D.2 add (D-569). Items needing power wait for the D-451 conditions and a yes for each power-on.

**1. Before buying: read the maker data or choose the part.**

| Check | Why | Id |
|---|---|---|
| Read the ADuM4160 and ADuM5000 datasheets: isolation ratings, ADuM5000 input current at load, tolerance of back-drive | The isolator board is not the ADuM3160 the records name; no barrier rating is read for any 2107 | U-1, PA-14, PA-42 |
| Read the USB 2.0 passive segment and five-tier limits | Every full-size USB plan rests on about 5 m per segment | U-18, PA-16 |
| Choose the USB-to-serial adapters and read their chip and serial-number support | Fixed names need a serial number (D-545); J5 needs VCC connected, BOS-1 forbids it | U-19, P-7 |
| Choose a self-powered hub of 7 or more ports that does not back-feed VBUS | The owned hub has 4 ports; a bus-powered hub is not possible | U-17, PA-15, L-6 |
| Read the TMC2209 datasheet (register reset on VM loss, PDN_UART held high) | Bears on the machine safe state when the e-stop cuts motor power | U-10, PA-4, PA-50 |
| Read the TBD62083APG datasheet (pinout, input pull-down) | Lamps dark on a hung loop depend on the pull-downs; PQ-121 (a) holds once the datasheet confirms them (D-585; item J reads them from the equivalent circuit, J-44) | U-23, PQ-121 |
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
| Rail height, hatch 1 haunch depth, coffer heights. Waits on joe-braun-FLOW's site measurements (D-600) | U-33 |
| N17 breaker size; which receptacles are GFCI today | U-34 |
| HDMI route length to the chosen screen position. Waits on joe-braun-FLOW's site measurements (D-600) | U-40 |
| Keyboard USB run from the Pi to a place within sight of the pickup: within USB limits or a powered extension, no wireless keyboard (PQ-306 (a)). Waits on joe-braun-FLOW's site measurements (D-600) | D-574, P-8 |

**5. Added by steps 3 to 5, item J and the owner's answers since draft 2.**

| Check | Why | When | Id |
|---|---|---|---|
| Choose the D-506 cut-out relay: coil supply, DC contact rating at 6 to 10 A, coil-to-contact insulation, second and third poles on the bottom switch, welded-contact detection (force-guided relay with a monitored auxiliary contact, or read-back before GO) | Loading siding cut-out and the D.2.8 (b) cut-outs | Before buying | L-94, U-308, BC-306 |
| Choose the Pi's isolated USB-to-RS-485 adapter and read its datasheet | Station bus option (D.2.7 (c)) | Before buying | L-110 |
| Count the free CSB1 header pins without the 8874 shield against csb1-pins.svg (OUT OF DATE in part, see List of figures) and the EX-CSB1 pad nets (PAQ-2 gives about ten, PA-26 lists four usable for detectors) | D.2.1 (b), D.2.2 B, D.2.3, D.2.8 and D.2.12 draw on them | Desk, before buying | U-301 |
| EX-RAIL reading an I2C expander on the KITT CommandStation-EX 5.6.6 build, including the read rate for the stop beams | D.2.8 (a); D.2.3 with the shield | Bench | U-302 |
| BOS-1 Wi-Fi inactive in the flashed MicroPython build | Radios off on every layout board (D-553 (1)) | Commissioning (radio scan) | U-309 |
| ES2 relay with up to seven isolated contacts, or a second relay on the ES2 loop; J6 contacts at about 0.66 mA | Station e-stops (PA-30, BC-309) | Before buying | U-317 |
| Hub H1 port count with 7 Rev H boards (7 to 10 devices) and its supply | Rev H board count (BC-310) | Before buying | U-318 |
| TTL HSU reach at 115200 baud; station reader distance to the station turnout nodes | Readers on HSU (D.2.6); which readers need a reader node | Bench (scope at the longest lead) and a scale drawing | U-409 |
| Real-time clock module per node: module, address, current, setting method | Street lamps by node clock (D-555) | Before buying | U-418 |
| PCA9685 address and free pins on the D-408 node; light 5 wiring; LED current | Block lights (D.2.9 (a)) | Desk (item J pin map), before buying | U-423 |
| BD20 LOGIC input over about 6 m of lead with the 10 kohm pull-up and 0.47 uF, only if Q-190 is answered 6 | M-PD1 reads three BD20s (Q-190, D-568) | Bench | U-426 |
| Status contact blocks for the master and track power stops; contact current; low-level contacts; two free hut 0 inputs; hut 0 stays powered when the master is pressed | E-stop indication (D.2.10 (a), decided D-574) | Before buying | HW-6 |
| SH-C30G USB serial number, terminator switching, terminal order and USB current | Fixed name for the gateway (D-545 (1); D.2.5) | On receipt; meter before connecting | Item J |
| MCP2515 bit timing and sample point at 125 kbit/s with the 8 MHz crystal against S-9.7.1.1 section 5.1 | CAN link spec (D.2.5); L-117 | Desk: compute and record | Item J, L-117 |
| Shield identity: photograph both sides of the owned "Mega Sensor Shield v1.3"; confirm the D14 to D19, D50 to D53 and ICSP headers, the V-pin source, jumper and terminal ratings | HSU readers (D.2.6) and the MCP2515 SPI pins | Now (part owned) | Item J (G1), U-21 |
| Integrated isolated CAN transceiver (for example TI ISOW1044): price, stock and footprint | JQ-16 (c), D.2.5 | Before buying | Item J |
| Node pin map redrawn against the 68 pins: six node id straps (D.2.5), the D6 servo power gate and its switching part (JQ-2 (a), D-579), the emitter enables D25 to D27 (PQ-108 (a)), Serial1 to Serial3 on D14 to D19 for the readers (PQ-110 (a), D-585) | Pin budget per node (D-527) | Desk, before the node build | J-6, D-579, D-585 |
| RFID bench lot widened: anti-metal tag pack, car height with and without the car weight, die-cast loco; curve-block pairing window and the rule for ambiguous pairs; reader field interference | JQ-11 (a), JQ-12 (b), JQ-13 (a) (D.2.6) | Bench (D-547 lot), after the pack's price is shown to the owner | D-584 |
| The booster holds its outputs off until its own reset button is pressed | PQ-104 (b); otherwise (a) (D-589) | Bench, after the D-451 conditions; under PQ-407 (b) before the oval's boards move to phase 1, or on a bench board then (D-582) | D-589, D-582 |
| Car or cart in-place sensors and their hardwired path at each transfer point | PQ-303 (a) (D-583; D.2.8) | Before buying or building | BC-301 to BC-310, D-583 |

**6. Added for expansion (D-569) in this revision.** These checks come from the expansion lines in D.2; they are not in the audit or the later steps.

| Check | Why | When | Id |
|---|---|---|---|
| How many I2C expanders the KITT CommandStation-EX build can read, and their addresses on the CSB1's IO21 and IO22 bus | Station inputs and detectors beyond the direct header pins (D.2.8, D.2.12) | Bench, with U-302 | U-302 (extended) |
| Which turnout Mega pins beyond A8 to A11 are free for the two more node id straps (six in all, 64 ids) | Node ids for growth (D.2.5) | Desk, against review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) | J-6 (extended) |
| Two free I2C addresses on each node's bus, one for the PCA9685 and one for the real-time clock module | Block lights and street lamps on the same node (D.2.9) | Desk, before buying | U-418, U-423 (together) |
| A master relay with a spare DC contact for a fourth CSB1 | D-501 growth beyond three CSB1 (D.2.3, D.2.11 item 3) | Before buying | PA-1, C.3.1 |
| Enclosure space, heat and access for a fourth CSB1 and its floating supply | D-501 growth (D.2.7) | With the enclosure position (Q-170) | system-review.md:3236 |

#### D.3.6 What this means for the decisions still open

1. No communication option in D.2 is offered as workable unless its D-527 column says possible or names the change or the check. Where an option is physically excluded by another choice (route c and the 8874 shield, D.2.2 and D.2.3; CSB1 inputs for occupancy and station holds, D.2.1 and D.2.8), the conflict is stated in both places.
2. The command station's free header pins (about ten, UNVERIFIED, U-301; IO12 and IO5 are strap pins, IO36 and IO39 are input only) limit the communications design. Route c (2 pins), three district detectors (3; five at full build-out if every district keeps one, D.2.3), stop beams and station holds (6 to 8 on the oval, up to 10 at full size with the hatches, system-review.md:2815) and any BD20 inputs (D.2.1 (b)) compete for them; about 5 are left after route c and three detectors (P5-301), and the 8874 shield takes all of them. Q-163 is answered without CSB1 inputs (D-587: occupancy over CAN, no route c for now, so BD20 inputs are not needed; route c (B) may be studied again once the CSB1 schematic and the RailSync choice settle whether GPIO 16/17 are free). The answers still to come on Q-164 PQ-111, Q-183 and Q-193 PQ-305 should be read together.
3. Every barrier between a layout domain and the Pi, except the four ISO7742 chips, is a part whose rating is not read or not published (PA-42). The track reaches the Pi through 2107 #1 alone, because wheels join the two track domains. Reading those ratings is a check before purchase (U-1, PA-42).
4. **Expansion (D-569).** The CSB1 header pins do not grow with the layout; inputs that grow with blocks and stations go to CAN nodes (D.2.1 (a)), relay cut-outs (D.2.8 (b)) or an expander on an isolated input board (D.2.8 (a), U-302 UNVERIFIED). The CAN chain has length headroom at full build-out if extended only at its far end (D.2 reference figures, P5-410). The counts to size for growth are the node id straps (six, 64 ids, D.2.5) and the hub H1 ports (U-318). The station bus (D.2.7 (c)) has room for more stations and BOS units.

   Growth ceilings set by audit verdicts (D.3.4 notes, Appendix 2): (a) the 8874 shield uses every CSB1 header pin and leaves only I2C (PA-25; system-review.md:1566); (b) route c uses Serial2, the CSB1's only spare UART (L-29); (c) the full build-out uses all six outputs of three CSB1 boards, so D-501 growth needs a fourth CSB1 or a shield (system-review.md:3102); (d) the Pi has no USB port left (L-14), so every added USB device takes a hub port, and the five-tier limit is UNVERIFIED (U-18); (e) a turnout Mega has no UART free once the readers are on HSU (PQ-110 (a), D-585; L-46, L-111) and a fixed pin budget (L-59; D.2.5); (f) a Rev H has 5 inputs and no bus header (P-32, L-68), with 3 to 4 of the 10 ordered boards spare (computed); (g) the master relay needs one DC contact per CSB1 (system-review.md:3264); (h) node ids: four straps as drawn in J-6 would give 16 binary ids (computed), so the spec reserves six straps, 64 ids (D.2.5), with the six pins per node UNVERIFIED against the pin budget until the node pin map is drawn. The CAN length (about 10 to 13 more nodes, computed), RailSync (one output for every booster, system-review.md:3106) and the station bus length (system-review.md:3214) are not ceilings at the counts in view.

   Expansion-friendly choices in this section (D-569), each after safety and D-527: a fourth CSB1 booster, not PAQ-2 (b), at full size (D.2.3); six node id straps and a 6-bit id field (64 ids), with an id range for non-turnout nodes (D.2.5); the phase 1 CAN chain ended at T-S with a jack (D.2.4, P5-410); spare USB ports on H1 in the enclosure, not within reach of a Rev H (D.2.7, PA-7); the enclosure sized for a fourth CSB1, and the station bus parts checked before stations are added (D.2.7); the expander form of the isolated input board (D.2.8, U-302); accessory and node I2C addresses reserved for added blocks (D.2.9). Items 1 to 3 set no ceiling of their own: isolator ratings are read once per part type, and each added Pi link crosses its own barrier (D.1.1 rule 4), a 2107 for a USB device such as a BOS unit (D-503), about $51.00 CAD each (repo figure, unverified, system-review.md:393), or the ISO7742 already on a Rev H board (D-333).

## E. Open questions register (D-533) and decisions needed

This section lists everything the stakeholders are asked to settle. It is the working list for the review meeting and for the owner's answers that go into the final draft of this report (D-550). Draft 2 stayed with the owner and was not shared with the stakeholders (D-586).

**What is on the list.** Two kinds of item, as D-533 requires, and two more: the "Not yet" cards, so that this section and Section C treat the same cards the same way, and the scope question that D-580 leaves open:

1. Every question card on the owner's dashboard whose status is still open.
2. Every card part the owner answered with "Wait for stakeholder report", alone or with other picks. D-526 defines that answer: the item needs discussion first, it is not a decision, and Ron's work continues without it. D-533 adds that any part already answered is shown with the open part.
3. The two cards answered "Not yet" on 2026-12-21 whose question still stands: Q-129 (GFCI grouping) and Q-131 (Pi supply). "Not yet" records no decision. Section C presents Q-129 as an open power item (C.3.5), so both are shown here as open.
4. The D-580 scope question: whether the one-person rule also covers supervised delivery runs that are not tests (Q-196, E.1.6).

Cards and card parts answered after draft 2's stamp (D-574 to D-589) stay in E.1 in their place, marked answered with the decision id, the answer and any condition it leaves, and are listed after the table in E.2; they are not asked again (D-550).

**Source and date.** The dashboard export of 2026-12-22 (latest card change 20:35 UTC (13:35 Vancouver, UTC-7)), the owner's answer rows, `decisions.md` to D-624 (rows D-574 to D-612 read from the copy rev3/decisions-D574-D612.md; rows D-613 to D-624 from decisions.md at 7759a92, for draft 3.1), `questions.md`, `system-review.md` and handoff/ron.md on the coordination branch. Draft 2 was stamped at 22:09 UTC 2026-12-22 (15:09 Vancouver, UTC-7), at D-575 (its states: handoff/ron.md:105 to :110 and :126 to :129); this draft works in every row to D-612, recorded at 01:22 UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7), and draft 3.1 the rows D-613 to D-624, to 02:41 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7). The owner's answers since draft 2's stamp are rows D-574 to D-589 (E.2 lists them); D-568 (Q-190), recorded after the export and before the stamp, was already in draft 2. The only card still open on the dashboard is SAFETY Q-187, for JQ-1 and JQ-3 (questions.md:30). Q-190 was answered "Wait for stakeholder report" and its card is closed (D-568); Q-188 (D-567) and Q-191 (D-566) are answered. Since D-598 Bassam II keeps the question cards and answers on the dashboard; Ron records each decision in `decisions.md` and `questions.md` (D-598, scope confirmed by the owner).

**Standing conditions.** Nothing on the layout is powered (D-215, amended by D-451): no option below may be tried on hardware until the power ban is lifted and the owner or the person at the hardware gives a yes in that session. Physical possibility comes first (D-527): an option marked UNVERIFIED has a physical connection that is not yet confirmed from a datasheet or the part itself. Every proposal is also checked for room to grow on the full-size layout beyond the 14-turnout build-out (D-569): spare outputs and inputs, bus length and node count headroom, supply margin, enclosure space, routes that can be extended at the far end, and options that do not lock in a ceiling. Every entry with advice has an "Expansion (D-569)" line; where growth changes nothing it reads "no effect; the advice stands", with the reason only where the entry does not already give it. Where the full option table is in Section B, C or D, the line summarises that section's expansion paragraph. Safety rules and D-527 still come first (D-569).

**Site measurements.** joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and this report then (D-600). A point that depends on them (site material, headroom, hatch and station positions, the rail height check, cable runs at full size) is marked "Waits on joe-braun-FLOW's site measurements (D-600)" in a **Site** line of its entry. A.5.6 lists what the site material must settle and what it cannot.

**Confirmed by the owner (D-629, Q-203, 03:12 UTC 2026-12-23 (20:12 Vancouver 2026-12-22, UTC-7)).** These three readings of Ron's were confirmed by the owner's row; they are listed here once and not repeated in the entries: They are listed here once and not repeated in the entries:

1. One O&M manual covering both the test layout and the full-size layout, with shared chapters and layout-specific sections, separate from the D-534 commissioning report (D-564 (4), Ron's reading; the software parts of Section B are written for it, E.3 item 7).
2. Ron's readings of D-564 (how the software overview is structured, and that its software parts are written to be lifted into the O&M manual) and of D-569 (every proposal, recommendation and piece of advice checked for growth beyond the 14-turnout build-out, D-501). Both were given in Ron XVIII's session and are to be confirmed with a dashboard row (D-564 and D-569, proof columns). Every "Expansion (D-569)" line, every "Condition added under D-569" and every "Advice revised under D-569" in this report rests on the D-569 reading.
3. Ron's reading of D-616 (Q-198, SAFETY, the Glacier Station unloader bench test): the owner's condition, 'yes but not connected to the pi', is option (b): a separate bench supply, nothing connected to the Pi, the CSB1 or the layout, no train and no track power (D-481). The reading also lists the standing rules that apply: the D-540 passive safe state (plates open by spring or weight with 24 V removed) shown before the motor run; pinch limited by the software time limit for testing only (D-535); a person at the STOP button; and each power-on with the yes of the owner or riley316 at the bench (D-215). The A4988 and the bench supply are UNVERIFIED parts, their ratings checked from datasheets before power-on (D-527). The force reading from riley316's procedure goes to D-482 (R-unloader-pinch).

**How to read an entry.**

- **Id.** The dashboard card (Q-nnn) and the part within it. Part ids come from `system-review.md`: PQ-1nn (communications, Phase 5 step 2), PQ-3nn (beer chain, step 3), PQ-4nn (full-size layout, step 4), PQ-5nn (KITT LINK, step 5), PAQ-n (physical connections audit), JQ-n (turnout nodes, item J), KQ-1 (lamp driver, item K). Where two cards ask the same thing, the entry says so ("A = B") and one answer settles both.
- **Severity.** SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence. Figure E1 also shows items settled or answered in substance, for context, with a dashed grey outline and no fill; they are not a severity.
- **Options.** Each option with how it works, its pros and cons, and its effect on the rest of the design. Where Section B, C or D already gives the full option table for the same question, the entry names the options and points to that table instead of repeating it; the advice, the blocks and the answered parts stay here. Option text follows the card; where the card is short, the detail comes from the finding named (P5-, PA-, J-, L-, P- ids) in `system-review.md`, cited by line.
- **Ron's advice.** Ron's recommendation and the reason given on the card. It is advice, not a decision.
- **Expansion (D-569).** The effect of the options and of Ron's advice on growth beyond the 14-turnout build-out, with the reason, and whether growth changes the advice. Where it does, the line gives the expansion-friendly option and its cost where a source gives one.
- **Already answered.** Parts of the same card the owner has decided, with the decision id. An entry or part answered after draft 2 is marked "(answered, D-nnn)" in its heading; its options stay for the record, and the answer and the conditions it leaves are stated in an **Answered** line.
- **Site.** The points that wait on joe-braun-FLOW's site measurements (D-600).
- **Explained in.** The report section that gives the background, named by subject. The subjects map to the sections of this report as follows (confirmed at assembly):

| Subject | Section |
|---|---|
| Basis of design | A.3 |
| System overview and software | A.4 and B |
| The beer chain | A.2 |
| The full-size layout | A.5 |
| Turnout nodes | A.4.3 (component register, Appendix 1) and the introduction to E.1.3 |
| KITT LINK as the tool | B.4 and B.9 |
| Cirkitt checks | B.5 (B.5.5 for Q-192) |
| Power and protection | C.2 and C.3 |
| The 2026-12-15 incident and mitigations | C.1 |
| Fail-safes and safety | C.4 |
| Communications | D.1 and D.2 |
| Physical connections audit | D.3 |

**Figure paths.** Existing figures cited as `review/...` are on the repository's coordination branch, under that path. Each is also copied unchanged into `fig/cited/` beside the report; the List of figures gives its verdict (CURRENT or OUT OF DATE).

**Terms.** Abbreviations and terms (CSB1, DCC, EX-RAIL, RailSync, district, PROG, MAIN_AUTO, the 8874 shield, PD-1 to PD-5, BD20, turnout node, frog, keep-alive, Rev H, BOS-1, KITT LINK, Cirkitt, CAN, HSU, GFCI, H6, the layout rules L1 to L22 and the others) are defined once, in the glossary at the end of this report. A.3.3 lists all the layout rules.

Figure E1 (fig/E1-decisions-map.svg) groups the open items by subsystem, colours them by severity, and draws an arrow where one decision should come before another. It shows the main dependencies only; each entry's Effect column gives the rest. The figure is drawn at draft 2's stamp (D-575): the items answered since (D-574 to D-589, listed after the table in E.2) are still drawn as open (OUT OF DATE in part).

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
- **Expansion (D-569).** Advice unchanged. The master relay needs one DC contact per CSB1 J201 lead: two in phase 1, three at full build-out, and a fourth if growth adds a fourth CSB1 (C.3.1; system-review.md:3102). A relay or contactor with a spare DC pole keeps that growth open; the part is not chosen or priced. Option (c) would need a contact in every track output, two per CSB1.
- **A check the owner can make** (from the card, on the replacement boards, after the D-451 conditions): set a locomotive moving, pull the barrel jack, plug it back in with USB still connected, and watch whether it starts again by itself. If it does, PA-1 is confirmed on the real hardware.
- **Already answered.** None. Deferred to this report at 06:46 UTC 2026-12-22 (23:46 Vancouver 2026-12-21, UTC-7) (D-533).
- **Blocks.** Track power stop, master e-stop design (D-509), booster script, first power-on.
- **Explained in.** Power and protection; Physical connections audit; The 2026-12-15 incident and mitigations. Figure: `review/physical-audit/power-tree.svg` (OUT OF DATE in part, see List of figures).

##### Q-164 (PQ-104). How a tripped booster district is restored (answered, D-589)

- **Question.** After a booster district (A1 or A2) trips, how is it restored so that power returns only on a person's command (D-441)? (P5-110)
- **Severity.** SAFETY.
- **Why it matters.** A booster trip is not reported to the command station or the Pi. The booster sees only RailSync, so it cannot tell a person's restore at the command station from a RailSync pair that breaks and reconnects, or from a retry on the feeding output. Whether ONRAILSYNCON exists in the firmware that will run is UNVERIFIED. An automatic restore when RailSync returns would conflict with D-441 and is not offered. Source: system-review.md:901.
- **Options.** Set out in full in C.3.7, with how each works, its pros and cons and its effect on the rest of the design: (a) Restore from the command station; (b) Restore at the booster.
- **Ron's advice.** (b) once a bench check shows the booster script can hold its outputs off until the local reset; otherwise (a).
- **Expansion (D-569).** Advice unchanged. Under (b) each booster added for growth brings its own reset button, which must be within reach; under (a) every booster restore also drops and restores the command station output that feeds RailSync, whatever the number of boosters (C.3.7). Every added booster district inherits P5-110 until this fix exists (system-review.md:3108, item 7).
- **Answered (D-589, 23:12 UTC 2026-12-22 (16:12 Vancouver, UTC-7)).** (b), as Ron advised: restore at the booster's own reset button, with the booster script holding its outputs off until then (D-441: a person's command). Ron's condition stands: a bench check must show that the booster holds its outputs off; otherwise (a).
- **Blocks.** Booster script; district detectors; test oval wiring drawing. Every turnout block on a booster district waits for this fix (J-7), see PQ-402.
- **Explained in.** Power and protection; Communications.

##### Q-164 (PQ-111) = Q-183 (PAQ-2). Where RailSync comes from, and the command station's spare pins

- **Question.** Where does the booster's RailSync signal come from, given that the 8874 shield, route c and direct district detector inputs cannot all be fitted to the command station? (P5-127, PA-25)
- **Severity.** MAJOR.
- **Why it matters.** D-412 requires a dedicated command station output for RailSync; D-440 uses both outputs for district B2 and the programming track. From B2's output, a short in B2 or on the RailSync pair drops all three districts. With an 8874 shield fitted, the CSB1 has no free GPIO, so route c (Q-163) and the CSB1-side district detectors lose their pins. Source: system-review.md:953 and :1811.
- **Options.** Set out in full in D.2.3 (with the pin budget of each option), with how each works, its pros and cons and its effect on the rest of the design: PQ-111 (a) = PAQ-2 (a): 8874 shield on the command station, track C as the RailSync feed (about $57.70 CAD, or none if already owned); PQ-111 (b) = PAQ-2 (b): RailSync from B2's terminal; PQ-111 (c): Q-128 option B.
- **Ron's advice.** On Q-183 (after the physical audit): PAQ-2 (b) for the test oval, because it keeps route c and the detectors physically possible and the coupling fails toward stopping; revisit with the full-size district plan (PA-40). On Q-164 (before the audit): (a) if the shield passes its bench check and the detectors get a read path other than a raw I2C poll, otherwise (c). The Q-183 card states that its answer settles Q-164 PQ-111 too.
- **Expansion (D-569).** Advice unchanged. The 8874 shield uses every CSB1 header pin (PA-25), so nothing is left on the command station for later inputs except I2C; PAQ-2 (b) leaves about 5 pins after route c and three detectors (count UNVERIFIED, U-301). At full size command station output A is a RailSync feed only and B the reversing section (P5-401), so added districts come from boosters (PQ-402), and D-440's one presence detector per district needs one more CSB1-side input for each added district (D.2.3). Growth supports PAQ-2 (b) on the test oval; at full size the booster scheme and the detector inputs decide the command station pin plan.
- **Already answered.** None. Card status: Wait for stakeholder report on Q-164 (D-589) and on Q-183 (06:37 UTC 2026-12-22 (23:37 Vancouver 2026-12-21, UTC-7); D-539). Partial answers that bear on it (D-533): no route c is built now, and route c (B) is studied again once the CSB1 schematic and this RailSync choice settle whether GPIO 16/17 are free (PQ-103 (A)); block occupancy uses no CSB1 inputs (PQ-115 (a)) (D-587).
- **Blocks.** Command station hardware; the route c restudy (Q-163, D-587); district detectors; station hold inputs (PQ-305).
- **Explained in.** Physical connections audit; Communications. Figure: `review/physical-audit/csb1-pins.svg` (OUT OF DATE in part, see List of figures).

##### Q-164 (PQ-116). What "district live" means (answered, D-589)

- **Question.** Does "district live" mean valid decoded DCC packets, amending D-412's edge rule? (P5-108)
- **Severity.** SAFETY.
- **Why it matters.** D-412 treats no DCC edges for a short window as a dead district. Edges also come from DC-mode PWM, CSB1 retry pulses and a noisy tap, so an edge count can read a dead district as live. Source: system-review.md:992.
- **Options.** Set out in full in D.2.12, with how each works, its pros and cons and its effect on the rest of the design: (a) Live only on valid decoded packets; (b) Edges with a monostable.
- **Ron's advice.** (a). Only packet decoding rejects PWM and retry pulses.
- **Expansion (D-569).** Advice unchanged. Option (a) runs in each node's firmware, so it adds nothing per added node. Each added district needs one more CSB1-side detector and conditioning stage under D-440's one-detector-per-district rule, and one more CSB1 input (D.2.12).
- **Answered (D-589).** (a), as Ron advised: live only on valid decoded DCC packets.
- **Explained in.** Communications; Turnout nodes.

##### Q-164 (PQ-117). What the command station does when a district goes dead (answered, D-589)

- **Question.** What does the CSB1 do on a district-dead event? (P5-108 to P5-110)
- **Severity.** SAFETY.
- **Why it matters.** The interlock note's handler stops trains in and towards that district, but EX-RAIL has no map of which locomotive is in which district, and a district with power and no DCC stops its locomotives only when power is removed (P5-109). Source: system-review.md:999.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Stop trains in and towards that district only | As the interlock note has it. | Least disruption. | EX-RAIL cannot tell which locomotive is where, so the stop may miss a train. | Needs a loco-to-district map first. |
| (b) E-stop every locomotive and power off the dead district's output | EX-RAIL sends a broadcast e-stop and turns off that output. | Stops every locomotive DCC can reach and removes power from those it cannot. | Every train stops for one district's fault. | Restart is a person's command (D-441). |
| (c) Power off every output | All districts lose power. | Removes power from every locomotive. | Stops every train on every district for one district's fault. | Not stated in the record. |

- **Physical status (D-527).** All three options are EX-RAIL behaviour on the command station and need no new connection (this report's reading).
- **Ron's advice.** (b) until EX-RAIL can tell which locomotive is in which district; then review (a).
- **Expansion (D-569).** All three options are EX-RAIL behaviour with no connection per added district, so growth sets no ceiling. With more districts and trains, one district's fault stops more trains under (b) or (c); (a) is the option that scales, and the review of (a) once EX-RAIL can tell which locomotive is in which district stands (system-review.md:1005; this report's reading).
- **Answered (D-589).** (b), as Ron advised, until EX-RAIL knows which locomotive is in which district.
- **Explained in.** Communications; Fail-safes and safety.

##### Q-164 (PQ-123). District names (answered, D-589)

- **Question.** May the districts be renamed so they cannot be read as block names B1 and B2? (P5-144)
- **Severity.** MINOR.
- **Why it matters.** D-440 calls the programming track B1 and the command station's district B2; blocks B1 and B2 are the oval's west and east curves. A misread name could put a node's DCC tap on the programming output. Source: system-review.md:1043.
- **Options.** (a) Rename the districts in the documents, the wiring drawing and the D-440 record. (b) Keep the names (system-review.md:1043 to :1048):

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Rename the districts | New district names in the documents, the wiring drawing and the D-440 record. | A district name can no longer be read as block B1 or B2, so a node's DCC tap is not put on the programming output by a misread. | Documents, the wiring drawing and the D-440 record change. | Same change as D-567 (JQ-8 (a): for example CS-MAIN, CS-PROG). |
| (b) Keep the names | B1 and B2 stay as district names and as block names. | No document change. | A misread name can put a node's DCC tap on the programming output (P5-144). | None. |

- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. The full-size plan already uses names that equal no block, district, wall, rule or site item in the record (PD-1 to PD-5 for districts; system-review.md:3031), and every district added later follows the same rule.
- **Answered (D-589).** (a), as Ron advised: the districts are renamed, which confirms D-567 (Q-188 JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7): for example CS-MAIN and CS-PROG, with the turnout blocks on the main district). D-567's rule on turnout blocks applies to the test oval; at full size it holds for at most one district (see PQ-402).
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
- **Expansion (D-569).** Under (a) both command station outputs are in use (A feeds RailSync, B feeds PD-2; system-review.md:3454), so a second reversing section added later needs a booster output (b) or a separate reverser board (c), one board per reversing section; headroom is not sized (UNVERIFIED; Ron's reading). Growth does not change Ron's advice (a), because (b) and (c), the only options that leave command station output B free, are UNVERIFIED and D-527 comes first (D-569 revision pass, handoff/ron.md:107, :110, :126). A second reversing section beyond D-554 would need (b) or (c) proven on the bench first (this report's reading).
- **Already answered.** None; D-554 (1) chose the reversing section itself. Card status: Wait for stakeholder report, every part of Q-194 (22:23 UTC 2026-12-22 (15:23 Vancouver, UTC-7); D-526, D-533, D-577). Work continues without it; no full-size wiring, reversing hardware or turnout placement is fixed until this report is answered (D-577).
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
- **Expansion (D-569).** Every district needs one unbranched bus with its taps at the far end (system-review.md:3040, item 6). Under (a) each district added later that has no turnout node needs its own monitor node: one more CAN node (6 m off the CAN length allowance, see JQ-10) and about 5.2 W. (b) uses CSB1 header pins, of which none are free with the 8874 shield (PA-25), and they do not grow with the layout (D.3.6 item 4). Growth favours (a); the advice stands.
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the length of the PD-2 bus under (a) (about 24 m in all, doubled back, on the preliminary plan).
- **Explained in.** The full-size layout.

##### Q-194 (PQ-404). Whether the master e-stop also turns off the 12 V node supplies

- **Question.** When the master e-stop is pressed, do the turnout and monitor node supplies go off as well as track and station power? (item J G13; D-509)
- **Severity.** SAFETY.
- **Why it matters.** D-509 drops track and station power but does not say whether nodes, and so servos, lose power. Source: system-review.md:3495.
- **Options.** Set out in full in C.3.6, with how each works, its pros and cons and its effect on the rest of the design: (a) Nodes stay powered; (b) Nodes off too.
- **Ron's advice.** (a), with servo power only during moves (JQ-2 (a), decided by D-579).
- **Physical status (D-527).** Both possible; (b) needs master contacts rated for the supplies (system-review.md:3508).
- **Expansion (D-569).** Advice unchanged. Under (b) the master needs one more contact for every node supply added for growth (4 to 9 supplies before growth); under (a) growth adds nothing to the master (C.3.6). Growth adds to the case for (a).
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401). JQ-2 (a), on which the advice rests, is decided (D-579).
- **Explained in.** Fail-safes and safety; Turnout nodes.

##### Q-129. Which loads go on the layout GFCI bar, and where the fridge compressor relay box plugs in (not yet answered)

- **Question.** Which loads go on the layout GFCI bar, and where does the fridge compressor relay box plug in? (P5-11, P5-21; Phase 5 power and protection PQ-3)
- **Severity.** SAFETY, MAJOR.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. GFCI is required for the full layout (D-451). Section C.3.5 sets the item out in full.
- **Why it matters.** A Class A GFCI trips at 4 to 6 mA, and a trip drops everything on that device at once, the Pi included. The candidate loads are the CSB1 supplies, the 12 V node supplies, the Mega and accessory supplies, the Pi supply, the display, the hub supply, up to four Rev H 24 V supplies, BOS-1 and the fridge compressor relay box (P5-21). The relay box is unnamed and its refrigerant is unknown; under D-001 an unknown refrigerant counts as flammable (P5-11). Source: Q-129 card; Section C.3.5.
- **Options.** Set out in full in C.3.5, with how each works, its pros and cons and its effect on the rest of the design: (a) Everything on one GFCI bar, compressor included; (b) Layout supplies, Pi and display on the layout GFCI bar; the compressor on its own GFCI-protected outlet on a circuit away from the track and electronics supplies; (c) As (b), with the layout supplies split across two GFCI bars if the leakage register exceeds about half of 4 mA on one; (d) The compressor on an ordinary outlet.
- **Ron's advice.** (b), with (c) if the leakage register calls for it.
- **Physical status (D-527).** UNVERIFIED for every option until the leakage register exists: no GFCI device or supply class is chosen (P5-20, P5-21, PA-41).
- **Expansion (D-569).** Each supply added at full size adds leakage to its GFCI; the leakage register sets when a further GFCI bar is needed (not yet sized, UNVERIFIED). At full build-out the GST supplies alone may reach about 2.6 to 3.4 mA (P5-415, UNVERIFIED). PQ-406 (a) would put the node supplies on the enclosure GFCI. The advice stands: (a) reaches one device's limit first, and (c) is the option that scales, since D-522 L7 leaves the number of devices open; the register is kept up to date as loads are added (C.3.5).
- **Blocks.** GFCI bar layout and leakage register; the outlet statement in #172.
- **Explained in.** Power and protection.

##### Q-131. The Pi supply: replace or reuse (not yet answered)

- **Question.** Replace the old Pi supply with the official 27 W supply (about $18.68 CAD) regardless of H6, or reuse it if it passes H6 (D-401)? (P5-12; Phase 5 power and protection PQ-4)
- **Severity.** SAFETY.
- **Card status.** The owner answered "Not yet" at 07:11 UTC 2026-12-21 (00:11 Vancouver, UTC-7). No decision is recorded. Ron's explanation is written on the card.
- **Options (card).** (a) Replace the old supply with the official 27 W supply. (b) Reuse the old supply if it passes H6. Each is set out with how it works, its pros and cons and its effect on the rest of the design in C.3.10.
- **Physical status (D-527).** The official 27 W supply has a two-pin plug (PA-56; C.1.3). No other physical check is stated for this entry.
- **Ron's advice.** Replace: H6 cannot test the supply's internal isolation.
- **Expansion (D-569).** No effect; the advice stands (one Pi supply whatever the layout's size, C.3.10).
- **Blocks.** The Pi supply line of the D-401 order.
- **Explained in.** Power and protection; The 2026-12-15 incident and mitigations.

##### Q-195 (PQ-402). The booster scheme at full size

- **Question.** Where does the full layout's extra track current come from: more CSB1 boards as boosters, 8874 shields on CSB1 boards, or a commercial booster above 5 A? (P5-406, P5-407)
- **Severity.** MAJOR.
- **Why it matters.** A CSB1 can run as a booster with stock firmware; the 8874 is not a booster. Every turnout ends up on a booster output, so the booster trip fix (P5-110, PQ-104) gates every turnout block. Source: system-review.md:3463.
- **Options.** Set out in full in C.3.4, with how each works, its pros and cons and its effect on the rest of the design: (a) CSB1 boosters, one per two districts; (b) 8874 shields on booster CSB1 boards; (c) A commercial booster above 5 A with an electronic breaker per district.
- **Ron's advice.** (a), with the P5-110 fix as a gate before any turnout block is powered.
- **Physical status (D-527).** (a) possible with a stated change; (b) UNVERIFIED; (c) not possible with 4-turn BD20 sensitivity.
- **Expansion (D-569).** Under (a) each further pair of districts adds one CSB1, its supply and one master relay contact; under (b) each board serves four districts with more supplies. Output headroom: the first-pass plan uses all four outputs of two boards in phase 1 and all six of three boards at full build-out, so no output is spare at build-out; D-501 growth needs a fourth CSB1 or an 8874 shield, and the step 4 plan recommends adding a booster for D-501 growth (system-review.md:3102, :3356). Current headroom for more trains is not estimated: loco draw for D-501 growth on the 255 ft route is not known, and a district with several sound locos and lit cars may exceed 2.25 A (system-review.md:3103, UNVERIFIED). Costs under (a): about $173 to $190 CAD per added CSB1 before tax, duty and shipping ($346.22 to $380.85 CAD for two, D-384; the currency of the lower quote is not confirmed), or about $164.00 to $173.11 CAD each from another source (system-review.md:3548, the figure used under PQ-407), plus one floating supply (not chosen, not priced) and one master relay contact; each added booster adds about 4.8 mA to the RailSync output (system-review.md:3106, item 5). Under (b) about $57.70 CAD per shield (Q-164 card) plus one supply, fit UNVERIFIED. (c) fails the 4-turn BD20 rule. Each added booster district inherits P5-110 until the booster latch is fixed (C.3.4). Growth does not change the option advised, because (a) is the only growth path whose D-527 status is possible with stated changes. Condition added under D-569: size the enclosure space, the master relay poles and the supply positions for at least one CSB1 more than the three of the build-out, so that a fourth board for D-501 growth needs no redesign; that allowance is not priced, because the enclosure is not designed and the relay part is not chosen (C.3.1, C.3.4). Effect of PQ-407 (b) (D-582): the oval's two CSB1 boards move to phase 1 once the oval's tests pass and no new CSB1 is bought for phase 1 by that answer, so no spare CSB1 is left on a bench for growth; any bench test needed after the move needs a bench board then (D-582), and the boards for the rest of the build-out and for growth are bought new under (a) (this report's reading).
- **Already answered.** None. Wait for stakeholder report (22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7); D-526, D-533, D-582). Same card: PQ-407 answered (b) (D-582), below.
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-406). Where the full-size 12 V node supplies sit

- **Question.** Are the node supplies grouped in the control enclosure with zone runs, or placed at receptacles near the node groups? (P5-409)
- **Severity.** MAJOR.
- **Why it matters.** The position decides receptacles, GFCI points and run lengths. D-542 keeps receptacle changes out of the fit-out for now. Source: system-review.md:3526.
- **Options.** Set out in full in C.3.3, with how each works, its pros and cons and its effect on the rest of the design: (a) Central at the enclosure; (b) At K receptacles near node groups.
- **Ron's advice.** (a) for phase 1; revisit (b) for PD-4 and PD-5 once receptacles can change.
- **Physical status (D-527).** (a) possible with 14 AWG runs and two worst-case nodes per run; (b) needs receptacles near T-W, T-L and T-A (D-542) (system-review.md:3539).
- **Expansion (D-569).** (a) needs enclosure space and GFCI capacity for each added supply; (b) needs a receptacle near each new node group; neither is sized (UNVERIFIED). Supply headroom: (a) uses 4 GST60A12 in phase 1 (5 with hut fans) and 7 at full build-out (8 to 9 with hut fans), each zone run taking at most two worst-case nodes on 14 AWG (system-review.md:3533, :3043; P5-409). Under (a) every supply added for growth goes in the enclosure, which at full build-out already holds three CSB1 and their supplies, the GFCI devices and possibly a UPS, with heat, ventilation and front access open (system-review.md:3236). Under (b) far-end growth (PD-4, PD-5 and beyond) can be supplied locally, but only after receptacle changes, which D-542 keeps out of the fit-out for now (C.3.3). Growth does not change the options advised ((a) for phase 1, (b) revisited for PD-4 and PD-5). Conditions added under D-569: the enclosure design leaves space, a heat allowance and GFCI leakage margin (Q-129) for more node supplies than the 7 to 9 of the build-out; and, when receptacle changes are next possible (Q-172, D-542), the Phase II receptacles that the layout study names (FS:746, :756-757) are included, so that growth beyond PD-4 and PD-5 can use (b) with short runs (C.3.3). Not priced: the GST60A12 price was not read on a seller page (system-review.md:2593) and the enclosure is not designed.
- **Already answered.** None. Wait for stakeholder report (D-582). The grouping rule itself is JQ-1 (Q-187, open) and Q-132 (deferred, E.3).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the enclosure position and the zone run lengths. The receptacles come from the panel schedule and the electrician, not from the site material (A.5.6).
- **Explained in.** The full-size layout; Power and protection.

##### Q-195 (PQ-407). The test oval's boards when phase 1 is built (answered, D-582)

- **Question.** When phase 1 is built, does the test oval stay as the bench with new boards bought for phase 1, or do the oval's boards move?
- **Severity.** MINOR.
- **Source.** system-review.md:3541.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Keep the oval as the bench; buy new for phase 1 | Order 2 CSB1 and 6 or 8 turnout nodes new. | Firmware changes and bench gates tried on the oval first; spares on hand. | Cost: CSB1 about $164.00 to $173.11 CAD each; nodes about $237.64 CAD each (D-408 figure). | Bill of quantities as listed. |
| (b) Move the oval's boards after its tests pass | Both CSB1 and the 4 node Megas move. | Lower cost; proven boards. | No bench while phase 1 runs; 4 nodes cover 4 of 6 or 8 turnouts. | Bill of quantities less 2 CSB1 and 4 nodes. |

- **Ron's advice.** (a) for the CSB1 boards, so a bench stays available; reuse the oval's nodes as phase 1 spares later.
- **Physical status (D-527).** Both possible; the oval's boards are the same parts (system-review.md:3554).
- **Expansion (D-569).** Growth supported Ron's advice (a). Under (a) the oval stays as the bench where firmware changes and bench gates (P5-402, P5-110, D-395) are tried first (system-review.md:3548), which every later phase and every district or node added beyond D-554 also needs, and the oval's 4 nodes become spares. Under (b) there is no bench while phase 1 runs and fewer spare boards are left for growth (D-582); the effect on the boosters is under PQ-402. Cost of (a) over (b): as in the table above.
- **Answered (D-582, 22:36 UTC 2026-12-22 (15:36 Vancouver, UTC-7)).** (b), move the test oval's boards to phase 1 after the oval's tests pass, against Ron's advice (a). Ron's notes: once the boards move the oval stops being the bench, so the firmware gates and later bench tests (for example the D-216 watchdog test and the booster trip fix P5-110) are done before the move or need a bench board then; no new CSB1 boards are bought for phase 1 by this answer.
- **Explained in.** The full-size layout.

#### E.1.2 Interlocking, occupancy and signals

##### Q-163 (PQ-103). How "lined" reaches the command station (route c) (answered, D-587)

- **Question.** Route c has been desk-checked; which way does the "lined" permission for a turnout reach the CSB1? (P5-104)
- **Severity.** SAFETY.
- **Why it matters.** EX-RAIL on the CSB1 may run a train over a turnout only while a "lined" latch says the points are proven. In the first build the Pi sets it (D-249) and the latch must expire on its own (D-400). Route c, a direct path from the turnout bus to the CSB1, was checked against the DCC-EX 5.6.6 source and the EX-CSB1 board files (RevB): it is not a product that can be bought, so it means a KITT-built listener board. The only spare serial port is GPIO 16/17 at the header pins D11 and A5, at 3.3 V logic, not 5 V tolerant; with the 8874 shield fitted those pins drive track D, so the adapter cannot connect (confirmed). A latch never expires on its own in DCC-EX, so a dead adapter fails unsafe exactly like a dead Pi. Source: Q-163 card; `review/route-c-check-2026-12-22.md`; system-review.md:894.
- **Options.** Set out in full in D.2.2, with how each works, its pros and cons and its effect on the rest of the design: A. No route c; B. KITT-built adapter on Serial2; C. KITT-built adapter over the CSB1's Wi-Fi; D. Nodes speak LCC or CBUS to a third-party adapter. For (B), the CSB1 revision and its +3V3 current are also UNVERIFIED.
- **Ron's advice.** (A) now, with (B) studied again once the CSB1 schematic shows whether GPIO 16/17 reach a header on the revision in hand and the RailSync choice (PQ-111, Q-183) is made. (B) is not yet shown to be physically possible (D-527) and collides with the shield; (C) puts a radio on a safety signal; every option still needs the latch expiry.
- **Linked: Q-183 PAQ-2.** The Q-183 card states that its answers also settle the PQ-103 part. If PAQ-2 (a) (the 8874 shield) is chosen, option (B) has no physical path on this board; PAQ-2 (b) keeps GPIO 16/17 (IO16, IO17) free for (B) (system-review.md:1815 to :1816).
- **Expansion (D-569).** Advice unchanged. A uses no CSB1 header pins and no hardware per added turnout; each added turnout needs one more latch from the Pi's writer (D-249). B adds one listen-only device to the CAN chain (L-32), uses the CSB1's only spare UART (Serial2) and two of its header pins, and rules out the 8874 shield on the command station (D.2.2).
- **Answered (D-587, 23:06 UTC 2026-12-22 (16:06 Vancouver, UTC-7)).** (A), as Ron advised: no route c; the Pi sets "lined" (D-249 first build) with the D-400 expiry, and runs through turnouts stay supervised until a Pi-independent source exists. Route c (B) may be studied again once the CSB1 schematic of the board in hand and the RailSync choice (Q-183, PQ-111, open) settle whether GPIO 16/17 are free.
- **Blocks.** Automated runs through turnouts (supervised until a Pi-independent source exists, D-587).
- **Explained in.** Communications; Physical connections audit.

##### Q-163 (PQ-115). How block occupancy reaches EX-RAIL (answered, D-587)

- **Question.** How does block occupancy reach EX-RAIL, and where do the test oval's BD20 outputs land? (P5-107)
- **Severity.** SAFETY.
- **Why it matters.** No designed path takes occupancy to EX-RAIL; today it reaches EX-RAIL only through the Pi. With the shield fitted the CSB1 has no free GPIO. Source: system-review.md:984.
- **Options.** Set out in full in D.2.1, with how each works, its pros and cons and its effect on the rest of the design: (a) BD20s on the turnout Megas, expiring latch; (b) Also wired to CSB1 inputs; (c) BD20s on hut 0, no EX-RAIL path.
- **Ron's advice.** (a). It fails to "occupied" with the Pi offline and needs no CSB1 inputs.
- **Expansion (D-569).** Advice unchanged; growth adds weight to (a). Option (a) grows by node: detection goes from 10 BD20s in phase 1 to about 20 at full build-out (system-review.md:3042), each read by the nearest node on CAN, and each added node uses 6 m of the CAN length allowance (P5-410). Option (b) does not grow: each BD20 that EX-RAIL reads takes a CSB1 input from the same small pool as route c, the detectors and the station holds (U-301 UNVERIFIED). Option (c) has no full-size form (D.2.1).
- **Answered (D-587).** (a), as Ron advised: BD20 detectors on the turnout Megas, reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs. No CSB1 inputs are used. Q-163 is fully answered.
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
- **Expansion (D-569).** Advice unchanged; growth supports it. With the nearest turnout controller each added block's BD20 is read in its own box and reported on CAN, on the two BD20 inputs already in the item J pin map (D32 and D33, counted in the 49 of 68 pins used, system-review.md:1565), so the spare pins are not drawn on; blocks with no turnout node are read by monitor or reader nodes on the same chain (D.2.1). With the hut 0 Mega every added BD20 needs a long lead back to one board, and the hut 0 path has no full-size form, because mega_feed's occupancy lines need a CAN replacement at full size (system-review.md:636).
- **Already answered.** Parts 1 to 5 of Q-178 (D-541): 22 in radius; Cirkitt may own track geometry (advice only); the geometry file beside each layout's map; Peco SL-E88 and SL-E89 as a pair; solder every joint with rail joiners, with thermal expansion to evaluate (owner's note: indoors, worst case about 15 degrees C either way). Part 6 deferred to this report at 06:43 UTC 2026-12-22 (23:43 Vancouver 2026-12-21, UTC-7). Partial answer (D-533): PQ-115 (a) (D-587) puts the BD20 detectors on the turnout Megas, reported on CAN, which is the nearest turnout controller advised here (this report's reading); this part stays open until it is answered.
- **Explained in.** Turnout nodes; Communications.

##### Q-166 (PQ-120). Signal heads at district edges (answered, D-581)

- **Question.** Must a signal head that leads into another district show red unless its node has proof that district is live? (P5-126)
- **Severity.** MAJOR.
- **Why it matters.** The heads are physical model signals beside the track, driven by the turnout node. Trains do not obey them; people read them. A node lowers its heads only when its own district is dead, so a head guarding the entrance to a dead district can show proceed. This answers the owner's question "real or physical" on the card. Source: Q-166 card; system-review.md:1021.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Second DCC-presence input | Each such node also taps the district ahead. | Head shows the true state of the way ahead. | One more opto input and lead per such node. | Changes the approved node design (D-395, D-412). |
| (b) Place district gaps so no head crosses a boundary | Gap positions chosen so every head guards track in its own district. | No new parts. | Constrains gap positions; may not be possible everywhere. | District plan (PQ-402). |
| (c) No change | EX-RAIL and the interlocking stop the trains. | Nothing to do. | A lamp can tell a person the way is clear when it is not; depends on CSB1-side detectors not yet designed. | None. |

- **Ron's advice.** (b) where the gaps allow it, otherwise (a).
- **Expansion (D-569).** Each district added beyond D-554 adds district edges. Under D-581 each new district boundary on the full layout is placed against its heads the same way (D-581's own D-569 note). (b) needs no parts but constrains every gap position and may not be possible everywhere; (a) adds one opto input and lead per node at a district edge, and the Mega node has 15 to 19 pins spare (Q-183 PAQ-4 below). Growth did not change the option advised, because both remain available as districts are added. Provision kept (this report's reading): the node design keeps a spare input for a second DCC-presence tap, so that (a) can be fitted if the new card that D-581 provides for chooses it; the provision keeps (a) possible and does not choose it. The part cost of the extra tap is not in the record.
- **Already answered.** PQ-109 (a): a hand throw from the Throttle at the Pi's own screen stays allowed, with the node's checks (D-548). PQ-119 (c): a clock on each node switches its street lamps, with no command (D-555; clock module per node UNVERIFIED). PQ-120 (b) at 22:31 UTC 2026-12-22 (15:31 Vancouver, UTC-7), as Ron advised: place the district gaps so no signal head leads across a district boundary (no new parts); where a layout cannot place a gap that way, the fallback (a) comes back as a new card rather than being assumed (D-581). Q-166 is fully answered.
- **Blocks.** Signal head placement.
- **Explained in.** Communications; Turnout nodes.

##### Q-195 (PQ-408). How block lights 2 to 4 get their data on the full layout

- **Question.** At full size, where do block lights 2 (sensor), 3 (logic) and 4 (Pi lost) get their data, given that the Pi cannot send on CAN? (P5-420)
- **Severity.** MAJOR.
- **Why it matters.** The owner approved five lights per block on 2026-12-12. On the oval, lights 2 to 4 are driven from Pi data over hut 0's USB link. At full size the nodes are on a CAN chain where the gateway only listens (D-400 (2)). Source: system-review.md:3556.
- **Options.** Set out in full in D.2.9, with how each works, its pros and cons and its effect on the rest of the design: (a) DCC accessory commands; (b) Light controllers on USB, as hut 0; (c) The Pi transmits on CAN for lights only; (d) Lights 1 and 5 only; lights 2 to 4 on KITT LINK.
- **Ron's advice.** (a), because it needs no new link and keeps D-400 (2).
- **Physical status (D-527).** (a) possible with a stated change (EX-RAIL and node firmware; PCA9685 and pins on the node UNVERIFIED, U-423); (b) UNVERIFIED (I2C reach, USB reach); (c) possible physically, against D-400 (2); (d) possible (system-review.md:3571).
- **Expansion (D-569).** Under (a) each block added later adds accessory commands to the DCC signal of its district. The DCC bandwidth left after 20 blocks is not computed (UNVERIFIED). Under (b) each new block group far from the station hub needs its own light controller and more USB reach (Q-184). Under (c) the Pi gains a transmit path on the safety bus. Growth does not change Ron's advice (a); the accessory address plan should reserve addresses for added blocks (D.2.9).
- **Already answered.** None. Wait for stakeholder report (D-582).
- **Explained in.** The full-size layout; Communications.

#### E.1.3 Turnout nodes

The turnout node is the controller box at each turnout: it drives the servo that moves the points, reads the point contacts, IR beams and RFID readers, drives the signal lamps, switches the frog polarity, and reports on CAN. Item J (system-review.md:1884) is the full design check. Figure: `review/physical-audit/mega-node-pinmap.svg` (OUT OF DATE in part, see List of figures).

##### Q-187 (JQ-1, JQ-2, JQ-3). Node power: the supply, the servo and brown-out (JQ-2 answered, D-579; JQ-1 and JQ-3 open)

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

- **Physical status (D-527).** JQ-1: see C.3.2. JQ-2 (a) switches the servo supply: the 2N7000 drawn cannot switch the servo and no servo regulator is chosen (PA-3; J-1, J-5; SA-19 in A.4.5); the 2N7000 drop and the servo stall current are on the parts check list in D.3.5 (U-31, U-29). JQ-3 (b) and (c) name no supervisor part. JQ-2 and JQ-3 are UNVERIFIED until those parts are chosen and checked.
- **Ron's advice.** JQ-1 (b) unless the bench-measured worst case is under about 48 W, then (a); all supply options fail safe and (b) keeps margin. JQ-2 (a): no live servo between moves and no standing stall. JQ-3 (a): the fuse closes the brown-out window with no new part.
- **Expansion (D-569).** Advice unchanged on all three. JQ-1 decides the test oval's T1 to T4; growth favours (b) or (c) over (a), which at about 98 % of rating leaves no margin for an added node (C.3.2); the full-size supplies are PQ-406. JQ-2 and JQ-3 are made per node and set no ceiling: JQ-2 (a) uses one more pin (D6 in the item J design, system-review.md:2406) and a series switch per node; item J's pin table counts the servo power gate (49 of 68 pins with the audit proposals, 50 with the gate, 53 with three optional reader resets; system-review.md:1963 to :1966; D.2.5), and the pin and its switching part stay UNVERIFIED until the node pin map is drawn (D-579, D-527); the Mega node has 15 to 19 pins spare (Q-183 PAQ-4 below), from which the two added node id straps also come (Q-189, D.2.5). JQ-3 (a) adds the bench fuse procedure for every added node and after any bootloader reflash, and (b) adds one supervisor part per node (no part named).
- **Already answered.** JQ-2 (a) at 22:28 UTC 2026-12-22 (15:28 Vancouver, UTC-7), as Ron advised: with node power off or between moves the spring holds the blades, with no standing servo stall. The firmware and node wiring must switch the servo supply per move: UNVERIFIED on the node as drawn, with a D-527 check of the switching part and its pin before the build (D-579). **Open (SAFETY):** JQ-1 (12 V supply) and JQ-3 (brown-out) were not picked, so Q-187 stays open on the dashboard for them (D-579; not chased, D-550).
- **Blocks.** Node supply order; node drawing. JQ-1 feeds Q-132 (deferred, E.3) and PQ-406.
- **Explained in.** Turnout nodes; Power and protection.

##### Q-165 (PQ-108, PQ-121, KQ-1). IR emitters, lamp rail and lamp driver (PQ-108 and PQ-121 answered, D-585; KQ-1 open)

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

- **Physical status (D-527).** PQ-121 (a) rests on the TBD62083APG datasheet (pinout, input pull-down), which is on the D.3.5 list (U-23). For KQ-1, the audit found that a MAX7219 or MAX7221 is not dark when its controller fails (PA-13, D.3). No physical verdict is stated for the PQ-108 drive parts: UNVERIFIED.
- **Ron's advice.** PQ-108 (a), PQ-121 (a), KQ-1 (a).
- **Expansion (D-569).** No effect; the advice stands. All three are made inside each node and repeat with each added node: PQ-108 (a) uses three of the Mega's about 19 spare pins per node (system-review.md:930); PQ-121 changes no part; KQ-1 (a) keeps one driver channel per lamp on each node, with the lamp count per turnout set by D-396.
- **Already answered.** At 22:46 UTC 2026-12-22 (15:46 Vancouver, UTC-7), as Ron advised (D-585): PQ-108 (a), per-beam IR drive, three enables, one emitter per slot; PQ-121 (a), the keep-alive-switched lamp rail with the TBD62083 inputs pulled down meets D-397 addition 2, once the datasheet confirms the pull-downs (that check stays open, U-23). **Open (SAFETY):** KQ-1, the lamp driver: Wait for stakeholder report (D-526, D-533, D-585). The CROR signals task (D-611) leaves the lamp pins and drivers open until KQ-1 is answered (E.3 item 17). #263 proposes that its Q1 (MAJOR, lamps per location: D-245's 27 per turnout against D-396's 12, each one-head signal with an A plate) go to this report with KQ-1 (E.3 item 17).
- **Blocks.** Turnout node design and firmware (D-408); test oval order list; for KQ-1, the lamp pins and drivers of the CROR signals work (D-611, D-614) and #263's Q1 lamp count.
- **Explained in.** Turnout nodes.

##### Q-165 (PQ-110) = Q-183 (PAQ-3) = JQ-9. Where the test oval's 12 readers connect (answered, D-585)

- **Question.** Where do the RFID readers connect on each turnout Mega? (P5-118, P5-119, PA-17, J-14, J-15)
- **Severity.** MAJOR.
- **Why it matters.** As drawn, the readers share the MCP2515 CAN controller's SPI bus, so a reader or lead fault silences the node on CAN. Source: system-review.md:943, :1821, :2464.
- **Options.** Set out in full in D.2.6 (oval table), with how each works, its pros and cons and its effect on the rest of the design: (a) HSU on Serial1 to Serial3 (= PAQ-3 (a), JQ-9 (a)); (b) USART in master SPI mode; (c) software SPI on spare pins; (d) a reader controller per box on CAN (= JQ-9 (c)); (e) shared SPI with a buffer per reader (= PAQ-3 (b), JQ-9 (b)).
- **Ron's advice.** HSU on Serial1 to Serial3 (JQ-9 (a), PAQ-3 (a)). The earlier card (Q-165) advised software SPI if the loop budget held; the item J and physical audit work since found HSU the better choice.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN (system-review.md:1821, :1825). D-585 answered the oval part on Q-165; the full-size part (PQ-112, JQ-10) is open (Q-167 below).
- **Expansion (D-569).** Advice unchanged. HSU caps each Mega at three readers (every spare UART used), so more readers mean more nodes; reader nodes on CAN at full size grow by adding nodes at the chain's far end, each taking 6 m of the length allowance (P5-410). HSU reach of about 1 m (U-409) decides which readers need a node (D.2.6). Growth supports the same one answer on Q-183.
- **Answered (D-585).** PQ-110 (a), HSU on Serial1 to Serial3, off the MCP2515's SPI bus, the advice of D.2.6 (the card's first advice was (c) software SPI if a bench check held the loop budget, else (a)). By the "A = B" rule this settles PAQ-3 (a) and JQ-9 (a) for the test oval (this report's reading; Q-183 is otherwise Wait, D-539). Ron's notes (D-527): (a) uses all three spare hardware serial ports, so a node has at most three readers and no other serial device; the Serial1 to Serial3 pins must be free of the node's other uses on the pin map, UNVERIFIED until mega-node-pinmap is redrawn.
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
- **Expansion (D-569).** The Mega leaves 15 to 19 pins spare per node (49 to 53 of 68 used); the Nano R4 leaves none. A per-turnout controller adds turnouts one box at a time. Growth does not change Ron's advice; it supports JQ-17 (a) and JQ-18 (a), because the spare Mega pins are where later per-node additions go (for example a second DCC-presence input, PQ-120 (a), and the two node id straps beyond A8 to A11, D.2.5) and a pair controller does not fit as drawn (J-33, J-34).
- **Already answered.** None. Wait for stakeholder report (D-539). Owner's note on Q-183 (D-539): evaluate the Nano and the cost difference, and reconsider per turnout against per pair; D-408 stays the working assumption.
- **Explained in.** Turnout nodes.

##### Q-178 part 7 = JQ-6. Frog relay rating

- **Question.** Is the frog relay rated for a district short?
- **Severity.** MINOR (J-38); the Q-178 card is MAJOR.
- **What changed since the card.** The card compared a G5V-1 (1 A) with a 5 A district short. Item J found the order list has the Omron G2R-1-E (16 A continuous, 30 VDC resistive); BOM line 8 still lists a G2R-2 at 5 A (PA-54). The DRV8874 cuts a short at 6 A minimum, 10 A typical, and retries every 2 ms (J-38, system-review.md:2256). The card's own options were "a frog relay rated for the district short" or "keep the G5V-1", and the card advised a heavier relay, because a 1 A contact on a 5 A short welds or burns. With the G2R-1-E (16 A) on the order list, item J changes the advice to JQ-6 (a): the G2R-1-E is the rated relay, used under the switching rule (system-review.md:2438 to :2444).

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| JQ-6 (a): G2R-1-E with a switching rule | Only the enable relay's NO contact makes and breaks frog current; the route relay changes over only with the enable open (drop, wait 25 ms or more, move); BOM line 8 corrected. | 16 A continuous against 6 to 10 A pulses; already on the order list. | NC rating not listed by UL and CSA; contact wetting below 100 mA. | Periodic frog continuity check in maintenance. |
| JQ-6 (b): a heavier relay | Larger relay. | None found. | Larger coil and part. | Budget change. |

- **Physical status (D-527).** The G2R-1-E inductive DC rating is on the D.3.5 list (U-31, PA-54): UNVERIFIED until read from the maker's data.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands (one frog relay per turnout node, sized against one output's short, J-38; the short current depends on one output's driver, not on the number of districts, this report's reading).
- **Already answered.** Q-178 parts 1 to 5 (D-541), see part 6 above.
- **Explained in.** Turnout nodes.

##### Q-167 (PQ-112) = JQ-10 = Q-183 (PAQ-3 (a), full-size part). RFID readers on the full layout

- **Question.** On the full layout, where do readers in blocks with no turnout connect? (P5-130, PA-39, J-16)
- **Severity.** MAJOR.
- **Why it matters.** Many full-layout blocks have no turnout, and D-409 requires a short lead from each reader to its controller. Source: system-review.md:961, :2473.
- **Options.** Set out in full in D.2.6 (full-size table), with how each works, its pros and cons and its effect on the rest of the design: (a) reader nodes on CAN (= JQ-10 (a)); (b) readers on the nearest turnout node over long SPI; JQ-10 (b): reader nodes on a Nano R4; (c) readers only at turnouts.
- **Ron's advice.** PQ-112 (a) = JQ-10 (a), confirmed after the test oval CAN bench checks and once the full-layout station positions are known.
- **One answer for oval and full size.** The Q-183 option "Readers (a)" covers both the oval readers (HSU) and the full-size reader nodes on CAN. The oval part (PQ-110, JQ-9) is answered (a) (D-585); if (a) is chosen on Q-183 for the full-size part, that one answer settles PQ-112 and JQ-10.
- **Expansion (D-569).** The full-size CAN chain on route revision 2 is about 64 to 71 m installed for 17 to 22 nodes, against 168 to 198 m allowed (300 m less 6 m per node, S-9.7.1.1; system-review.md:3206, :3044). Each added node costs 6 m of allowance plus its own run. The installed length, the bit timing and any node count beyond 22 are to be confirmed by the bench test at the installed length (L-117). Readers range from 10 to 40 at full build-out depending on this answer (system-review.md:3042). Growth does not change Ron's advice; it supports reader nodes on CAN, which are added at the chain's far end (D.2.6).
- **Already answered.** PQ-122 (a): the RFID bench lot first ($45.40 CAD), the full order ($306.50 CAD) after its checks pass (D-547). PQ-114 stays deferred to after Phase 5 (Q-044; E.3). PQ-112 deferred to this report at 07:19 UTC 2026-12-22 (00:19 Vancouver, UTC-7). Partial answers (D-533): the oval readers are on HSU (PQ-110 (a), D-585); the bench lot is widened (JQ-11 (a)), reader fields alternate until it measures interference (JQ-13 (a)), and direction on the curve blocks uses a longer pairing window (JQ-12 (b)) (D-584).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the full-layout station positions on which the advice depends, and the installed CAN length (64 to 71 m on the preliminary plan).
- **Explained in.** Turnout nodes; Communications.

##### Q-189 (JQ-11 to JQ-16). Readers and the CAN link on the turnout nodes (JQ-11 to JQ-13 answered, D-584; JQ-14 to JQ-16 open)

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
- **Expansion (D-569).** JQ-15 (a) gives every node an id held in EEPROM and checked against straps at boot, sent in every frame (system-review.md:2519). As drawn there are four straps, on A8 to A11 (J-6; system-review.md:1957); if they are binary-coded (J-6 does not state the encoding), four give 16 ids, fewer than the 17 to 22 nodes at full build-out (system-review.md:3043; computed), so the scheme as drawn could set a node ceiling below the build-out (UNVERIFIED until the encoding is written). Condition added under D-569, with the value computed in D.2.5: the JQ-15 link spec reserves six straps (64 ids), which covers the CAN length-limited node count (about 30 to 38 nodes, computed in D.2.5) and so the 17 to 22 nodes now plus growth, with an id range for monitor and reader nodes. That is six Mega pins per node, A8 to A11 and two more from the Mega's 15 to 19 spare pins (Q-183 PAQ-4); the six pins stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn (`review/physical-audit/mega-node-pinmap.svg` is OUT OF DATE in part, see List of figures). Cost: the two added pins per node and the strap parts, not priced (D.2.5). JQ-14 and the CAN length: see Q-167 (64 to 71 m installed against 168 to 198 m allowed); the chain is extended only at its far end, with the far terminator moved to the new last node at each stage (D.2.4). JQ-11 to JQ-13 are bench and reader rules applied to each reader, and JQ-16 is one part per node; none sets a ceiling. Growth does not change Ron's advice ((a) on all six).
- **Already answered.** At 22:41 UTC 2026-12-22 (15:41 Vancouver, UTC-7) (D-584): JQ-11 (a) and JQ-13 (a), as Ron advised (the added tag pack's price is shown to the owner before any order, D-246, D-547); JQ-12 (b), against Ron's advice (a). Ron's notes on JQ-12 (b): a longer window can pair reads from two different cars or a stopped and restarted train, so the window length and a rule for ambiguous pairs are set from the bench lot's measurements, and a curve-block direction never overrides the straight-block pairs. JQ-4, JQ-5, JQ-7 and JQ-8 were answered (a) by D-567. **Open:** JQ-14 (CAN cable pinout), JQ-15 (CAN link spec under D-545) and JQ-16 (isolated CAN supply): Wait for stakeholder report (D-526, D-533, D-584).
- **Blocks.** Node drawing; RFID order; CAN cable.
- **Explained in.** Turnout nodes; Communications.

#### E.1.4 Station machines and the beer chain

The beer chain is the sequence from the fridge to the person: loading (fridge and elevator), the train run, unloading (the unloader), the wall lift, the pickup and the BOS-1 order station. Figures: `review/phase5-steps-3-5/step3-beer-chain-sequence.svg` (OUT OF DATE in part, see List of figures) and `review/phase5-steps-3-5/step3-beer-chain-safety.svg` (OUT OF DATE in part, see List of figures).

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
- **Expansion (D-569).** Advice unchanged; growth supports it. Under (a) every Rev H board made later on the changed footprint, for each station or lift added (D-501 (2)), is protected at the board with no added part. Under (c) the station hub sits behind one more USB isolator, which uses one more of the USB hub tiers (the five-tier limit, with each isolator counting as a tier, is UNVERIFIED, U-18) that added stations also need (D.2.7). Under (b) every added lead adds a place where a person must get it right.
- **Already answered.** Deferred to this report at 07:38 UTC 2026-12-22 (00:38 Vancouver, UTC-7) (D-551). The note to riley316 asking whether PCBWay has started is not posted, and the order proceeds as it stands; if the note is posted under the owner's login, its full text is shown to the owner first (D-608). Ron's note on D-551: if production starts before this report is settled, (a) is no longer open and the choice is between (b) and (c). Whether production has started is not known (UNVERIFIED).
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
- **Expansion (D-569).** No effect; the advice stands. The cut-out is made per unloading siding, so a station added later (D-501 (2)) takes its own relay, gap set, key switch and ES2 contact; (a) needs no CSB1 pin, and CSB1 header pins do not grow with the layout (D.3.6 item 4).
- **Already answered.** None. Wait for stakeholder report (22:39 UTC 2026-12-22 (15:39 Vancouver, UTC-7); D-526, D-533, D-583). Same card: PQ-303 (a) and PQ-304 (a) answered (D-583), below.
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-303). Can-fall protection at the transfer points (answered, D-583)

- **Question.** Must every can transfer point have a catch below it and a hardwired check that the receiving car or cart is in place? (P5-302)
- **Severity.** SAFETY.
- **Why it matters.** The rail is at about 2.30 m. Only the Pi checks that the car is under the elevator ramp and the gondola under the unloader. A can of about 0.37 to 0.39 kg falling from about 2.30 m lands in a room in use. Source: system-review.md:2933.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Catch and hardwired permissive | The L22 catch under every transfer point, plus a mechanical stop at the ramp end and roll-off that only the car or gondola in place opens, or contacts the station boards read. | A Pi fault or wrong port cannot drop a can on a person. | Mechanical design on #173; inputs are short. | #173 ramp and roll-off designs; L22 confirmed for stations. |
| (b) Catch only | L22 at the stations; permissives through the Pi. | No mechanism change. | A dropped can still leaves the station; only the catch stops it. | L22 confirmed for stations. |
| (c) Pi checks only | Arrival check and Pi permissives. | Nothing new. | Depends on software and the right port (P5-101). | None. |

- **Physical status (D-527).** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7).
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. The catch and the permissive are made per transfer point, and each station or lift added later (D-501 (2)) brings its own. A permissive read by contacts needs inputs on the station boards, which are already short (the unloader needs 8 inputs on a 5-input board, PA-10); a mechanical stop that only the car or gondola in place opens needs no input.
- **Answered (D-583).** (a), as Ron advised: a catch under every transfer point and a hardwired check that the car or cart is in place, not a Pi check alone. Ron's notes (D-527): every part named is UNVERIFIED (BC-301 to BC-310); the catch, the in-place sensors and their hardwired path are checked from datasheets or the parts before any build or purchase.
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the rail height of about 2.30 m (A.5.6).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-304). Pinch protection at the pickup (wall lift) (answered, D-583)

- **Question.** Does D-482's rule (detect a hand and release, not only stop) also apply to the wall lift at the pickup opening? (P5-303)
- **Severity.** SAFETY.
- **Why it matters.** The lead screw can push about 460 N before losses; the hand-clear sensor fails "clear" on a broken wire (PA-9); a power-off hold required by D-540 can keep a trapped hand trapped. Source: system-review.md:2947.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Detect and release, with a no-trap hold | Measured force at the chosen motor current; a guard that leaves the basket path reachable only at the bottom and stopped; a hand-clear sensor with an active healthy signal; a D-540 hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). | Same rule at both places a hand meets a machine; D-482 and D-540 both met. | Lift design work; one input for hand clear. | #173 lift and towers; D-540's hold narrows to non-trapping methods. |
| (b) Guard and hand-clear sensor only | As (a) without the force evaluation and with any hold method. | Less work. | Force unknown; a brake or self-locking stage can hold a trapped hand. | D-540 unchanged. |

- **Physical status (D-527).** The parts named in these options are UNVERIFIED until the step 3 physical checks are done (BC-301 to BC-310; A.2.7). The power-off hold of the wall lift with a full can is on the D.3.5 list (U-13, U-14).
- **Ron's advice.** (a): a held lift that traps a hand is the case D-482 names.
- **Expansion (D-569).** No effect; the advice stands. The rule applies per lift, and each lift added later (D-501 (2)) needs the same force evaluation, guard, hand-clear sensor and no-trap hold. The hand-clear sensor needs an input: the wall-lift board has one spare (IN6), also wanted for an unloader input, with IN5 usable only with JP3 re-bridged and the fan always on (system-review.md:2837, :2838, :2842; U-315 UNVERIFIED). The PQ-306 (c) CONFIRM button, which also wanted IN6, was not chosen (D-574).
- **Answered (D-583).** (a), as Ron advised: the wall lift follows D-482's detect-and-release rule, with a hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path). The lift's release path is UNVERIFIED under D-527 and is checked before any build or purchase (D-583).
- **Explained in.** The beer chain; Fail-safes and safety.

##### Q-193 (PQ-305). How station holds and stop beams reach the command station

- **Question.** How do the stop beams and station holds reach EX-RAIL on the CSB1? (P5-301)
- **Severity.** SAFETY.
- **Why it matters.** 6 to 8 inputs are needed against about 5 free CSB1 pins without the 8874 shield and none with it; 3.3 V logic; 9 to 11 m runs at full size; no isolation designed. Source: system-review.md:2960.
- **Options.** Set out in full in D.2.8, with how each works, its pros and cons and its effect on the rest of the design: (a) One isolated input board at the CSB1; (b) Relay cut-outs where possible; (c) Through the Pi until a CSB1 bridge exists.
- **Ron's advice.** (b) with (a) for the remaining inputs.
- **Expansion (D-569).** The test oval alone needs 6 to 8 inputs against about 5 free CSB1 pins without the 8874 shield, and none with it (system-review.md:2964); each station added later adds its holds and stop beams, and the input count at full size and beyond is not sized (UNVERIFIED). (b) takes the holds off the CSB1 inputs, so it leaves the most room; (a) adds inputs one board at a time, through direct pins or an expander (PAQ-2), and in its I2C expander form on the isolated input board adds inputs without more header pins (expander support on the KITT build UNVERIFIED, U-302); direct header pins do not cover growth (D.2.8). Growth supports Ron's advice ((b) with (a); Ron's reading). No cost is sourced.
- **Already answered.** None. Wait for stakeholder report (D-583). Partial answers that bear on it (D-533): no route c is built now (PQ-103 (A)) and block occupancy uses no CSB1 inputs (PQ-115 (a)) (D-587), so until route c (B) is studied again the station holds share the free CSB1 pins with the district detectors only, while PQ-111 decides whether any are free (this report's reading; U-301 UNVERIFIED).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the 9 to 11 m input runs at full size.
- **Blocks (Q-193 as a whole).** Station designs (#172, #173); CSB1 input plan; first full-size runs.
- **Explained in.** The beer chain; Physical connections audit.

##### Q-197 (PQ-306). Where unloading is confirmed at full size (answered, D-574)

- **Question.** At full size, how does the person who took the can confirm it, so that the next leg may start? (P5-307)
- **Severity.** MAJOR.
- **Why it matters.** TAKEN is typed at the Pi's own keyboard (D-511 (1)). It releases the next leg, so whatever confirms it is a train-release trigger and needs its own message class in a D-545 link spec. Source: system-review.md:2974.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Pi keyboard within sight of the pickup | Follows Q-170 and PQ-118. | No new hardware or trigger. | Ties the enclosure or keyboard position to the pickup. | Decided with Q-170 and PQ-118. |
| (b) BOS-1 card tap | The Pi accepts a tap at the pickup as TAKEN, logged with the card. | Existing hardware; identifies who took it. | Makes the order station a train-release trigger; any card, including a copied UID (P5-138), could start a train while a hand is at the car. | Amends D-511 (1) for full size; BOS-1 link spec changes. |
| (c) Wired CONFIRM button at the pickup | One input on a pickup-corner board, sent as its own message class. | A dedicated gesture that cannot be confused with an order. | Competes for the wall-lift board's one spare input (P5-303); still a train-release trigger. | Input allocation; link spec. |

- **Physical status (D-527).** (c) needs a free input on a pickup-corner board; the wall-lift board has one spare input, which it competes for (P5-303). UNVERIFIED until the input allocation is made.
- **Ron's advice.** (c) if the input allocation leaves an input free, otherwise wait with Q-170. The typed TAKEN stays the fallback, and the test oval stays typed.
- **Expansion (D-569).** Advice unchanged. (c) adds one input per pickup; at the first pickup it competes for the wall-lift board's one spare, with IN5 (JP3 re-bridged) or the second Glacier Station board as the other places named (system-review.md:2983), so each pickup added later needs its own free input. (b) would scale with BOS units at no input cost, but it makes the order station a train-release trigger that a copied UID could start while a hand is at the car (P5-138); safety comes first (D-569). (a) ties each pickup to a keyboard within sight, which does not extend to pickups far from the enclosure.
- **Answered (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)).** (a), the Pi keyboard placed within sight of the pickup, against Ron's advice (c). Ron's notes: the keyboard becomes a train-release trigger, and its placement must give the operator a clear view of the pickup; its USB cable run from the Pi to that place is UNVERIFIED at full size (D-527: a length within USB limits or a powered extension; no wireless keyboard, under the no-wireless rule).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the keyboard position within sight of the pickup and its USB cable run from the Pi (D-574).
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
- **Expansion (D-569).** USB through hubs and repeaters reaches at most about 30 m from the Pi (PA-16), so each added station far from the enclosure needs another tier; a station bus on Cat5e (c) is made for distance and further stations (D-501). Hub H1 already takes 7 to 10 devices (U-318), and each added BOS unit on USB needs its own isolator (D-503) (D.2.7). Growth strengthens (c) as the long-term path; it does not change the advice for the first full-size runs. Under wellness (a) any cable added later for the room also passes through the hatch frames, since no new openings are planned except the hatches (L19); the frame design (E.3 item 5) should leave room for it (this report's reading; no size or cost is in the record).
- **Already answered.** None. Deferred to this report at 06:35 UTC 2026-12-22 (23:35 Vancouver 2026-12-21, UTC-7).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the station distances from the enclosure (7.7 to 10.9 m by route from the print area, on the preliminary plan) and the hatch positions. The cable route into the wellness room is a design item that the site material does not settle (A.5.6).
- **Explained in.** Physical connections audit; The full-size layout. Figure: `review/physical-audit/data-links.svg` (OUT OF DATE in part, see List of figures).

#### E.1.5 Full-size layout and the building

Figures: `review/full-size-layout-study/fig8-combined.svg` (combined route, revision 2) and `review/full-size-layout-study/fig9-phase1.svg` (draws case (a), 6 turnouts, of the open Q-190 only; see List of figures) (phase 1).

##### Q-175. The combined route and its turnout count

- **Question.** Is the combined route the design route for the full-size layout, and with how many turnouts? (D-528, D-531)
- **Severity.** SAFETY.
- **What has changed since the card.** The card asked about the route as drawn at 03:50 UTC (20:50 Vancouver the day before, UTC-7) (about 242 ft, 12 turnouts). Route revision 2 followed the owner's markup: about 255 ft of main, six junctions, two passing sidings, 14 turnouts at maximum build-out, the wellness route as a reversing section, and a third wall opening at W2 (D-554; study 6.3b). D-554 (3) records the owner's note that the drawing shows maximum expansion and the kitchen and wellness room part is built first. Ron's reading, to confirm: whether D-554 also confirms revision 2 as the design route is not stated, so the route as a whole is shown as open here. PQ-405 (b), if chosen, brings the count to 12.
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

- **Ron's advice.** On the card (before revision 2): confirm the combined route and 12 turnouts, with the L22 catch over desks. Applied to revision 2 (Ron's reading, to confirm): confirm revision 2; turnout count 12 if PQ-405 (b) is chosen, otherwise 14. Advice revised under D-569: the count follows PQ-405's revised advice, so 14 (the north passing siding kept) if the scale drawing shows PQ-405 (a) fits, and 12 only if it does not.
- **Expansion (D-569).** Revision 2 is the maximum build-out drawn so far (14 turnouts); D-569 asks that growth beyond it stay possible. PQ-405 (b) removes one passing place; that trade-off is set out under PQ-405. Under the D-569 reading (see Owner to confirm), the count confirmed in part 2 is the build-out the design is sized for, not a ceiling: D-501 (2) requires that the full layout allow more track, trains, lifts and BOS stations. The route's CAN chain can be extended at its far end: at full build-out it is about 64 to 71 m installed against 168 to 198 m allowed, with the far terminator moved to each new last node (system-review.md:3206, :3207). Growth changes the advice on part 2 as stated above (cost under PQ-405); part 1 (confirm revision 2) is unchanged.
- **Already answered.** D-531 (04:45 UTC 2026-12-22 (21:45 Vancouver 2026-12-21, UTC-7)): the oval may run over desks on its straight section (L1 amended), and the L22 derailment catch is required wherever track is over desks. The route as a whole and the turnout count were deferred to this report. No turnout placement on the full layout is fixed until this report is answered (D-577).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the route lengths (about 255 ft on the preliminary floor plan, D-519), the heights and the hanger points (A.5.6).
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
- **Expansion (D-569).** The advice stands, because safety rules come first (D-569). L1 (a) narrows where track, including track added later, may run near the window desk row; L1 (b) gives more route freedom, with track over seated people. Wellness C2 needs two more junctions, which revision 2 already draws as a separate route; C1 cycles the hatches every lap. The private offices part has no options on the card; its answer may also narrow later routes (this report's reading).
- **Already answered.** D-532 (04:46 UTC 2026-12-22 (21:46 Vancouver 2026-12-21, UTC-7)): track is acceptable over the kitchen island, lounge seating and pool table with seismic restraint (N1) and the L22 catch. The chair zone, private offices and wellness room were deferred to this report (Ron's reading).
- **Blocks.** Choice of route; hatch use; L1 checks.
- **Explained in.** The full-size layout; Fail-safes and safety.

##### Q-190. Phase 1: lay 6 turnouts or 8 (open, D-568)

- **Question.** In phase 1 (kitchen and wellness room, D-554), are T-W and T-S, where the later main joins the inner loop, laid now as turnouts held fixed, or added later?
- **Severity.** MAJOR.
- **Why it matters.** Phase 1 is about 121 ft of main (inner loop about 76 ft, wellness route about 46 ft), with the loading and unloading sidings, the stations, both hatches and e-stops ES1 to ES5, and no track over desks. Source: Q-190 card; study 6.3c.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) 6 turnouts now | T-L, T-E and the two station sidings; T-W and T-S added later. | Two fewer turnouts now. | Later main means cutting into soldered track; three phase 1 BD20s have no reading node and need a monitor node M-PD1 (system-review.md:3042). | One more monitor node. |
| (b) 8 turnouts, T-W and T-S fixed and dead until their nodes are fitted | Both laid now, each held in one position with its frog isolated and dead until its own node exists (D-387). | The loop is not lifted later; behaves as plain track until fitted. | Two turnouts bought now. | Nodes can wait. |

- **Physical status (D-527).** The phase 1 CAN chain is within its length limit for 8 to 11 nodes (about 28 m against 234 to 252 m, P5-410; Figure D2), so both 6 and 8 turnouts are possible on the bus.
- **Ron's advice.** (b).
- **Expansion (D-569).** Growth supports (b); the advice stands. (b) leaves the two junctions to later phases already in the track; under (a) the later main means cutting into soldered track and adds monitor node M-PD1 for three phase 1 BD20s (system-review.md:3042). Cost of (b) over (a): two turnouts bought now (price not in the record); their nodes can wait.
- **Card status (D-533, D-568).** The owner answered "Wait for stakeholder report", confirmed in Ron XVIII's session at 20:42 UTC 2026-12-22 (13:42 Vancouver, UTC-7) (D-568); the card is closed and this is an open question of this report (handoff/ron.md:107).
- **Partial answer.** The owner's dashboard row at 20:14 UTC 2026-12-22 (13:14 Vancouver, UTC-7) chose (b) 8 turnouts; the owner then typed "actually, wait until the stakeholder report" in Bassam II's session. D-568 supersedes the 20:14 row, which is shown here only as a partial lean to (b) (D-533). Phase 5 step 4 keeps both cases (6 or 8; M-PD1 needed with 6) (D-568).
- **Related answer.** PQ-407 (b) (D-582): the oval's four node Megas move to phase 1 after the oval's tests pass and cover 4 of the 6 or 8 turnouts (PQ-407 table, E.1.1).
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

- **Ron's advice.** On the card: (b), unless a scale drawing shows (a) fits. Advice revised under D-569: make the scale drawing (U-425) before this is decided; choose (a) if it shows both turnouts fit on open floor and the moved U-turn stays clear of pod 1 (L1 allows track over desks only on the straight, D-531 (1)), which keeps the passing place; choose (b) only if (a) does not fit; do not choose (c). The reason and the cost are in the Expansion line below.
- **Physical status (D-527).** (a) UNVERIFIED geometry (not a site measurement); (b) possible; (c) possible with an L11 amendment (system-review.md:3524).
- **Expansion (D-569).** (b) removes a passing place and reduces growth. Revision 2 has two passing sidings, the north one (T-PN1, T-PN2) and the south one (T-PS1, T-PS2) (system-review.md:3031), so after (b) the full layout has one. D-501 (2) requires room for more delivery trains, and a passing place is where one train waits for another (this report's reading), so (b) limits running more than one train. (a) and (c) both keep the passing place: (a) only if a scale drawing shows it fits (UNVERIFIED, U-425), at the cost of a redrawn U-turn and PD-4 block plan; (c) as drawn, at the cost of an L11 amendment and maintenance over cleared desks. D-569 names this case. (c) keeps growth only by amending L11, a safety rule, and D-569 puts safety rules first, so (a) is the expansion-friendly option once D-527 is met by the scale drawing. Cost of keeping the siding, against (b): two Peco turnouts (price not in the record) and two turnout nodes at about $237.64 CAD each (D-408 figure, system-review.md:3548), about $475.28 CAD for the two nodes (computed); under (a) also the redrawn U-turn and PD-4 block plan (not costed). The north straight and U-turn are PD-4, built at full build-out and not in phase 1 (D-554 (3); system-review.md:3036, item 2), so waiting for the scale drawing and the site measurements does not delay phase 1. The D-569 revision pass changed the advice as stated above, from (b) by default to (a) if it fits, with (b) as the fallback (handoff/ron.md:107, :110, :126); D-577 keeps this note in the report.
- **Already answered.** None. Wait for stakeholder report (D-577; see PQ-401).
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the U-425 scale drawing for (a), with the moved U-turn clear of pod 1 (A.5.6).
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
- **Expansion (D-569).** The enclosure needs spare space for added boosters, supplies and isolators; E1's central position keeps track feeds short both ways; space allowances are not sized (UNVERIFIED). E2 shortens the machine links but lengthens the district runs, so the L-119 margin shrinks; E3 does the reverse (D.2.7; the enclosure table above). Growth does not change Ron's advice (T1 and E1, subject to D-527). Condition added under D-569, as under PQ-402 and PQ-406: the enclosure is sized for at least one CSB1 more than the build-out's three and for more node supplies than the 7 to 9 of the build-out, with heat, ventilation and front access, which are open (system-review.md:3236). That allowance is not priced; the enclosure is not designed.
- **Already answered.** Deferred at 06:49 UTC 2026-12-22 (23:49 Vancouver 2026-12-21, UTC-7) (D-543), with the request for two more locations each and the considerations above.
- **Site.** Waits on joe-braun-FLOW's site measurements (D-600): the screen and enclosure positions, the wall construction for E2 and the station frames (M9, M10), and every HDMI, station and district run length above (A.5.6).
- **Blocks.** Detailed design of the route and stations; Q-184; PQ-306's keyboard position (D-574); PQ-406; PQ-502.
- **Explained in.** The full-size layout; KITT LINK as the tool.

##### Q-173 question 10. Hazardous materials survey of the coffer finish

- **Question.** Is there a hazardous materials survey for the suite covering the coffer ceiling finish?
- **Severity.** SAFETY.
- **Why it matters.** Spray texture was seen on other floors; no survey was found in the folders read. A survey is needed before any anchor into the coffer slab. The site sheet says photograph only, do not touch the sprayed finish.
- **Options (card).** (a) A survey exists: say where. (b) No survey: arrange one before any anchor. No option table is given: the question asks a fact, whether a survey exists, and both card options lead to the same requirement, a survey before any anchor into the coffer slab. The only effect on the rest of the design is that every anchor and the hanger design wait for it (Blocks below).
- **Ron's advice.** No anchor of any kind until the building questions are answered, and the survey before any drilling.
- **Expansion (D-569).** No effect; the advice stands (one survey of the suite's coffer finish serves every hanger and anchor, including those for track added later).
- **Already answered (D-546, 07:16 UTC 2026-12-22 (00:16 Vancouver, UTC-7)).** Question 11: no structural engineer for this scope (against Ron's advice); the study's section 4.6 sets out how hangers, bracing and station frame anchors are sized and checked without one (rules L14, L16, L20). Question 12: ask for the base-building sprinkler layout; joe-braun-FLOW marks the existing heads on the plan and photographs them. Question 13: disregarded. Question 15: the wellness wall W1 is not rated.
- **Blocks.** Any anchor into the ceiling or walls; the hanger design.
- **Explained in.** The full-size layout; Fail-safes and safety.

#### E.1.6 KITT LINK, the Pi and operation

Figures: `review/phase5-steps-3-5/step5-kitt-link-roles.svg` (OUT OF DATE in part, see List of figures) and `review/phase5-steps-3-5/step5-operator-day.svg` (OUT OF DATE in part, see List of figures).

##### Q-162 (PQ-118). Wired keyboard, Bluetooth off

- **Question.** Are the lap's ON and GO answers typed only on a wired keyboard, with the Pi's Bluetooth off? (P5-111, P5-131)
- **Severity.** SAFETY.
- **Why it matters.** The keyboard gives the lap's ON and GO. A wireless one works out of sight of the track, can be paired by mistake or receive injected keystrokes (CVE-2023-45866, patched in current BlueZ), and can drop or repeat keys. Likelihood low; the consequence is a train moving. The lost Pi used a wireless keyboard and mouse. Source: D-544 (4); system-review.md:1007.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (a) Wired keyboard and mouse, Bluetooth off | A wired set on the Pi's hub; Bluetooth disabled and checked at commissioning. | No radio path to the motion prompts; about $20 to $30 CAD. | A cable to the screen position. | Keyboard sits within cable reach of the Pi (Q-170). |
| (b) Wireless keyboard allowed | As used on the lost Pi. | No cable. | A radio path to the prompts. | The Pi's Bluetooth stays on (D-553 covers the layout boards, not the Pi). |

- **Physical status (D-527).** (a) adds a wired keyboard and mouse to the Pi's USB hub, whose port and supply budget is an audit finding (PA-15, D.3). Not checked for the keyboard and mouse: UNVERIFIED.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands (one KITT LINK keyboard and mouse at the Pi whatever the layout's size). The wired set takes ports on the Pi's hub, which added stations and BOS units on USB also need (hub H1 already takes 7 to 10 devices, U-318; D.2.7).
- **Already answered.** The rest of Q-162: PQ-105 (a) radios off on every layout board, PQ-106 (b) flash the CSB1 KITT configuration later, PQ-107 (a) no screen-sharing server, and "don't let the Pi become a server" (D-553); PQ-113: the Pi joins the office network by Wi-Fi as a client only, no SSH, all incoming blocked (D-544). PQ-118 deferred at 07:13 UTC 2026-12-22 (00:13 Vancouver, UTC-7) (D-544 (4)). Partial answer that bears on it (D-533): under PQ-306 (a) the keyboard is a train-release trigger, and Ron's note on that answer rules out a wireless keyboard under the no-wireless rule (D-574); whether the Pi's Bluetooth is off, and PQ-118 as a whole, stay open.
- **Explained in.** KITT LINK as the tool; Communications.

##### Q-196 (PQ-502). Who watches the train on the full layout (answered, D-580; scope open)

- **Question.** On the full layout, who watches the train during a supervised delivery run, and where do they stand relative to KITT LINK's keyboard? (P5-501)
- **Severity.** SAFETY.
- **Why it matters.** Every run is a supervised live test (D-518). The route passes through several rooms, so the person typing ON and GO is not expected to see the train. The repository's CLAUDE.md requires two people and e-stop access on the full layout but names no roles. Source: system-review.md:3979.
- **Options.** Set out in full in B.9, with how each works, its pros and cons and its effect on the rest of the design: (a) operator and escort; (b) one person who walks with the train; (c) operator with wired route cameras, plus the second person.
- **Ron's advice.** (a).
- **Expansion (D-569).** (a) was the expansion-friendly option: a longer route asks only for more route e-stops within an escort's reach (L5). Under (c) USB cameras cannot reach past about 30 m from the Pi (UNVERIFIED: PA-16 does not state the figure), already short of the route (about 72 m at D-523, about 78 m of main on revision 2), and each takes Pi USB capacity that added stations also need (PA-15) (B.9). Under the owner's answer the one person walks with the train, so a longer route asks for hardwired e-stops within that person's reach along its whole length (D-509, L5; this report's reading).
- **Answered (D-580, 22:15 UTC 2026-12-22 (15:15 Vancouver, UTC-7)).** The owner's own answer, word for word: 'revise rule  to only one person required for any testing.' It is against Ron's advice (a); the nearest option is (b). Ron's reading, to confirm with the owner: the two-person rule in `CLAUDE.md` (lines 56 to 58) becomes one person for every test run, on the test oval and the full layout. Ron's notes: the one person must be within reach of a hardwired e-stop for the whole run (D-509: station e-stops and the master e-stop, none through the Pi), so on the full layout that person walks with the train and starts the run from KITT LINK first; a camera is not a stop. Changing `CLAUDE.md` needs a wording PR approved by the owner at its head (D-580; D-605 keeps any PR that touches `CLAUDE.md` for the owner's own approval); it can join the P5-502 wording PR (D-441, D-509) and is written once the scope below is confirmed; it is not yet written (handoff/ron.md:128, item 9 (c)). Until it merges, CLAUDE.md:56-58 stands. This entry is the one statement of D-580 in the report; A.2.4, B.9 and C.4.1 point here.
- **Open: the D-580 scope (SAFETY).** Does the one-person rule also cover supervised delivery runs that are not tests? D-518 (DR2) calls every delivery run a supervised live test, so the answer sets who is present on every delivery run (this report's reading). No advice on the scope is recorded; Ron's notes above apply under either answer. The table is this report's reading of the two answers.

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| (i) One person for test runs and delivery runs | One person on every run, who walks with the train within reach of a hardwired e-stop and starts the run from KITT LINK first. | One staffing rule; consistent with D-518 DR2. | No second person on the route or at KITT LINK during a delivery run. | The `CLAUDE.md` two-person rule is replaced for every run; the run procedure and the D-534 report are written for one person. |
| (ii) One person for test runs only | Test runs have one person; delivery runs keep a second person, as PQ-502 (a) or (c) (B.9). | Keeps an escort on delivery runs, the case PQ-502 asked about. | Two rules to keep apart, while D-518 calls every delivery run a test. | The wording PR keeps two people for delivery runs and names the roles. |

- **Blocks.** Full-layout run procedure; D-534 commissioning report; the `CLAUDE.md` wording PR (handoff/ron.md:128).
- **Explained in.** KITT LINK as the tool; Fail-safes and safety.

##### Q-197 (PQ-501, PQ-503, PQ-504). E-stop indication, work before the first live run, Cirkitt tab gate (answered, D-574)

- **Question.** Should KITT LINK show e-stop states (indication only); which KITT LINK work must be on main before the test oval's first live run; and may the Cirkitt tab's developer-mode gate be built ahead of PR #127?
- **Severity.** MAJOR.
- **Source.** system-review.md:3951, :4002, :4025.
- **Options.** PQ-501 (e-stop indication): set out in full in D.2.10: (a) stations plus master and track power stop; (b) stations only; (c) master and track power stop only; (d) none. PQ-503 (KITT LINK work before the first live run) and PQ-504 (Cirkitt tab gate, C49, against PR #127): set out in full in B.9: PQ-503 (a) the nine safety fixes plus the views the first run depends on, (b) as (a) plus snapshot and commissioning register, (c) only the nine fixes; PQ-504 (a) amend D-560, C49 now and #127 later, (b) keep D-560, (c) amend D-560, close #127 and build C49 now.
- **Ron's advice.** PQ-501 (a), PQ-503 (a), PQ-504 (a). (PQ-306 on the same card is in E.1.4.)
- **Expansion (D-569).** PQ-501 (a): each Rev H station added later reports its e-stop over its own J5 link with no new hardware, and the master and track power stops stay two inputs; a station not on a Rev H (a BOS unit, a hatch) needs its own reporting path when its board is designed (D.2.10). Condition added under D-569 (B.9): give every new station type a Rev H or a written link spec with an e-stop message class. PQ-503 (a): build the link registry for any number of named links read from data, so that added Rev H stations and BOS units need a data change, not a code change (B.9; cost difference not estimated). PQ-504: no effect; it sets the order of software work, not what the layout can grow to (B.9).
- **Answered (D-574, 22:11 UTC 2026-12-22 (15:11 Vancouver, UTC-7)).** As Ron advised: PQ-501 (a), KITT LINK shows e-stop states, indication only: station states from each Rev H's existing J6 input over J5, plus a status contact on the master stop and the track power stop, never a stop path through the Pi (D-509); PQ-503 (a), before the test oval's first live run, the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56) plus the link registry, the latch display and the core Alarms tab; PQ-504 (a), the Cirkitt tab in developer mode (C49, D-217) built now from main and #127 later (amends D-560's order). C49 merged as PR #252 (c9b945f) at 00:53:50 UTC 2026-12-23 (17:53 Vancouver 2026-12-22, UTC-7) (D-604).
- **Blocks.** KITT LINK work order; station link specs.
- **Explained in.** KITT LINK as the tool; System overview and software.

#### E.1.7 Cirkitt checks

##### Q-192. Loose-side hard limits for the Cirkitt check settings (#250, S61) (answered, D-578)

- **Question.** Should a check setting looser than its recommended range be refused, or accepted and flagged?
- **Severity.** SAFETY.
- **Why it matters.** D-334 made the check thresholds settings with recommended ranges and hard limits. On the loose side several hard limits sit far past the range: short_margin can go to 1.0 (range 2.0 to 4.0), which removes the WARN band so a 5.6 A predicted short against a 5 A trip reads OK; led_vf_min_v can go to 5.0 V (range 1.5 to 2.0), and 3.2 V hides a 32 mA pin current against a 20 mA limit. Source: Q-192 card; `review/pr244-250-review-2026-12-22.md`.
- **Options.** Set out in full in B.5.5 (with the table of settings and their ranges), with how each works, its pros and cons and its effect on the rest of the design: (a) loose-side hard limits at the range ends; (b) a bounded loose band; (c) as the PR is; (d) change the ranges themselves.
- **Ron's advice.** (a).
- **Expansion (D-569).** No effect; the advice stands. A longer full-size feeder whose drop exceeds the range reads WARN or FAIL under every option; under (a) the result cannot be hidden by loosening the setting, so the answer is heavier wire or another feeder (B.5.5).
- **Status.** The D-578 round of #250 moved the hard limits. The owner approved #250 at 11539b3 after Ron's review at that head (D-601); Bassam II queued it under D-599, which drops the owner's separate queue go (amending D-590 and D-598; the owner also clicked "Go: queue" for #250, D-601), and it merged as d1eee08 at 00:52:19 UTC 2026-12-23 (17:52 Vancouver 2026-12-22, UTC-7) (D-603). With it the Cirkitt PRs of the D-537 approval order are fully merged: #245 and #93 (D-575), #243 and #242 (D-591), #248 (D-595), #251 and #244 (D-597), #250 (D-603). #252 (C49) merged after it (D-604), and #246 (D-607) and #247 (D-610) also merged. #249 (C48) conflicts with main and is being rebuilt as a new PR from main (D-607, D-612).
- **Answered (D-578, 22:25 UTC 2026-12-22 (15:25 Vancouver, UTC-7)).** (a), as Ron advised: a looser value is refused (amends D-334's words). Hard limits on the loose side: short_margin 2.0, psu_warn_share 0.9, resistor_derate 0.5, DC drop 5.0 / 8.0 %, DCC drop 1.0 / 2.0 V, led_vf_min_v 2.0. A stricter value outside the range is still accepted and flagged on every report; short_margin, resistor_derate and both wire heat shares can only be tightened from today's values. The answer also approves the recommended ranges and defaults in #250's PR body table (D-557).
- **Explained in.** System overview and software (Cirkitt).

### E.2 Decision summary

One line per open item. "Blocks" is the card's own blocks field where the line covers a whole card; for a card part it is what that part holds up (Ron's reading). Severity: S = SAFETY, M = MAJOR, m = MINOR. Card status: Open (open on the dashboard), Wait (answered "Wait for stakeholder report", with the decision id that records it; D-526, D-533), Not yet (answered "Not yet", no decision). Ron's advice is stated once, in the E.1 entry named in the "Advice and options in" column, so that it changes in one place when the owner answers; the full option table is where that column points. "Condition added under D-569" and "Advice revised under D-569" mark the entries the D-569 revision pass changed. The readings for the owner to confirm are in the "Owner to confirm" paragraph at the start of this section. The card parts answered since draft 2 are listed after the table.

| Id | Topic | Sev. | Card status | Advice and options in | Blocks |
|---|---|---|---|---|---|
| Q-181 PAQ-1 | Track power stop latch | S | Wait (D-533) | E.1.1 Q-181; table C.3.1 | Track power stop, master e-stop, booster script, first power-on |
| Q-164 PQ-111 = Q-183 PAQ-2 | RailSync source, CSB1 pins | M | Wait (D-589); Q-183 Wait (D-539) | E.1.1 Q-164 (PQ-111); table D.2.3 | Command station hardware; route c restudy (D-587); detectors; PQ-305 |
| Q-194 PQ-401 | Wellness reversing section | S | Wait (D-577) | E.1.1 Q-194 (PQ-401), table there | Full-layout district plan; reversing section |
| Q-194 PQ-403 | Proof PD-2 is live | S | Wait (D-577) | E.1.1 Q-194 (PQ-403), table there | Full-layout district plan |
| Q-194 PQ-404 | Master e-stop and node 12 V | S | Wait (D-577) | E.1.1 Q-194 (PQ-404); table C.3.6 | E-stop design |
| Q-195 PQ-402 | Full-size boosters | M | Wait (D-582) | E.1.1 Q-195 (PQ-402); table C.3.4. Condition added under D-569; effect of PQ-407 (b) | Full-layout boosters |
| Q-195 PQ-406 | 12 V node supply position | M | Wait (D-582) | E.1.1 Q-195 (PQ-406); table C.3.3. Condition added under D-569 | Node supplies; receptacles |
| Q-129 (not yet) | GFCI grouping; fridge relay box | S, M | Not yet | E.1.1 Q-129; table C.3.5 | GFCI bar layout and leakage register; the outlet statement in #172 |
| Q-131 (not yet) | Pi supply: replace or reuse | S | Not yet | E.1.1 Q-131; table C.3.10 | Pi supply line of the D-401 order |
| Q-178 part 6 | Which board reads each BD20 | M | Wait (D-541); partial answer (D-587) | E.1.2 Q-178 part 6, table there | Track features; BD20 wiring |
| Q-195 PQ-408 | Block lights 2 to 4 at full size | M | Wait (D-582) | E.1.2 Q-195 (PQ-408); table D.2.9 | Block lights |
| Q-187 JQ-1, JQ-3 | Node 12 V supply; brown-out | S | Open (JQ-2 answered, D-579) | E.1.3 Q-187, JQ-3 table there; JQ-1 table C.3.2 | Node supply order; node drawing |
| Q-165 KQ-1 | Lamp driver | S | Wait (D-585) | E.1.3 Q-165 (KQ-1), table there | Node design and firmware; CROR signal lamp pins and drivers (D-611, D-614); #263 Q1 lamp count (E.3 item 17) |
| Q-183 PAQ-4 = JQ-17; JQ-18 | Controller board; per turnout or pair | M, S | Wait (D-539) | E.1.3 Q-183 (PAQ-4), table there | D-408 final; node count |
| Q-178 part 7 = JQ-6 | Frog relay rating | m | Wait (D-541) | E.1.3 Q-178 part 7, table there | BOM line 8; frog wiring |
| Q-167 PQ-112 = JQ-10 (= Q-183 PAQ-3 (a), full-size part) | Full-size readers | M | Q-167 Wait (D-547); Q-183 Wait (D-539) | E.1.3 Q-167 (PQ-112); full-size table D.2.6 | Full-layout reader placement |
| Q-189 JQ-14 to JQ-16 | CAN cable, link spec, isolated supply | M | Wait (D-584) | E.1.3 Q-189, JQ-16 table there; JQ-14 D.2.4, JQ-15 D.2.5. Condition added under D-569 (six straps, D.2.5) | Node drawing; CAN cable |
| Q-180 PAQ-7 | Rev H J5 and J3 same part | S | Wait (D-551) | E.1.4 Q-180, table there | Rev H order; J5 leads |
| Q-193 PQ-301 | Unloading siding cut-out | S | Wait (D-583) | E.1.4 Q-193 (PQ-301), table there | Station designs #172, #173 |
| Q-193 PQ-305 | Station holds to the CSB1 | S | Wait (D-583) | E.1.4 Q-193 (PQ-305); table D.2.8 | CSB1 input plan; first full-size runs |
| Q-184 PAQ-6, PAQ-8 | Machine links; wellness cables | M | Wait (D-533) | E.1.4 Q-184, wellness table there; links table D.2.7 | Machine links; enclosure; wellness cabling |
| Q-175 | Combined route and turnout count | S | Wait (D-531) | E.1.5 Q-175, table there. Part 2 advice revised under D-569 | Route design; L1; turnout count |
| Q-169 | L1 chair zone and offices; wellness lap | S | Wait (D-532) | E.1.5 Q-169, table there | Route; hatch use; L1 checks |
| Q-190 | Phase 1: 6 or 8 turnouts (partial lean (b)) | M | Wait (D-568); card closed | E.1.5 Q-190, table there | Phase 1 track order and node count |
| Q-194 PQ-405 | Siding turnouts over desks | S | Wait (D-577) | E.1.5 Q-194 (PQ-405), table there. Advice revised under D-569 | Full-layout plan; L11 |
| Q-170 | Screen and enclosure positions | M | Wait (D-543) | E.1.5 Q-170, tables there. Condition added under D-569 | Route and station design; Q-184; PQ-406 |
| Q-173 q10 | Hazardous materials survey | S | Wait (D-546) | E.1.5 Q-173 question 10 (factual; no table) | Any anchor; hanger design |
| Q-162 PQ-118 | Wired keyboard, Bluetooth off | S | Wait (D-544 (4)) | E.1.6 Q-162 (PQ-118), table there | Pi setup; lap prompts |
| Q-196 PQ-502, D-580 scope | One person: test runs only, or delivery runs too | S | Answered (D-580); scope open | E.1.6 Q-196 (PQ-502), scope table there; PQ-502 table B.9 | Run procedure; D-534 report; `CLAUDE.md` wording PR |

Answered since draft 2 (D-574 to D-589). Each E.1 entry keeps its options and states the answer and the conditions it leaves.

| Id | Topic | Sev. | Answer | Decision | Entry |
|---|---|---|---|---|---|
| Q-164 PQ-104 | Booster restore after a trip | S | (b), with Ron's bench-check condition | D-589 | E.1.1 |
| Q-164 PQ-116 | Meaning of "district live" | S | (a) | D-589 | E.1.1 |
| Q-164 PQ-117 | Action on a dead district | S | (b) | D-589 | E.1.1 |
| Q-164 PQ-123 | District names | m | (a), confirming D-567 | D-589 | E.1.1 |
| Q-195 PQ-407 | Test oval boards at phase 1 | m | (b), against Ron's advice (a) | D-582 | E.1.1 |
| Q-163 PQ-103 | How "lined" reaches the CSB1 | S | (A), no route c | D-587 | E.1.2 |
| Q-163 PQ-115 | Occupancy to EX-RAIL | S | (a) | D-587 | E.1.2 |
| Q-166 PQ-120 | Signal heads at district edges | M | (b); fallback (a) only through a new card | D-581 | E.1.2 |
| Q-187 JQ-2 | Servo and Peco spring | S | (a) | D-579 | E.1.3 |
| Q-165 PQ-108, PQ-121 | IR drive, lamp rail | S, M | (a), (a); PQ-121 once the pull-down datasheet check passes | D-585 | E.1.3 |
| Q-165 PQ-110 = Q-183 PAQ-3 = JQ-9 | Where oval readers connect | M | (a), HSU (oval part; PAQ-3 and JQ-9 by this report's reading) | D-585 | E.1.3 |
| Q-189 JQ-11 to JQ-13 | Bench lot, direction, reader fields | M | JQ-11 (a); JQ-12 (b), against Ron's advice (a); JQ-13 (a) | D-584 | E.1.3 |
| Q-193 PQ-303 | Can-fall protection | S | (a) | D-583 | E.1.4 |
| Q-193 PQ-304 | Wall lift pinch | S | (a) | D-583 | E.1.4 |
| Q-197 PQ-306 | Unloading confirm at full size | M | (a), against Ron's advice (c) | D-574 | E.1.4 |
| Q-197 PQ-501, PQ-503, PQ-504 | E-stop display; work before first run; C49 order | M | (a), (a), (a); C49 merged (D-604) | D-574 | E.1.6 |
| Q-192 | Cirkitt loose-side hard limits | S | (a); #250 merged (D-603) | D-578 | E.1.7 |

Counts (computed): 29 open lines covering 22 cards: Q-187 open on the dashboard (JQ-1, JQ-3); 18 cards answered "Wait for stakeholder report" for every part or for the parts still listed (Q-164, Q-165, Q-189, Q-193 and Q-195 are partly answered); Q-129 and Q-131 answered "not yet"; and Q-196, answered (D-580) with its scope open. Of the 29 lines, 16 are S, 2 have a SAFETY and a MAJOR part, 10 are M and 1 is m. The 17 answered lines close Q-163, Q-166, Q-192 and Q-197 in full. Of the 26 cards in this register: 1 open, 18 Wait, 2 not yet and 5 answered (Q-196 with its scope to confirm). Draft 2 had 43 lines; splitting Q-187, Q-165 (PQ-108, PQ-121, KQ-1) and Q-189 into answered and open parts gives 46 (29 open, 17 answered).

**Since draft 3 (D-613 to D-624), outside the counts above.** Q-198 (SAFETY, riley316's Glacier Station unloader bench test, #173) was answered at 02:01 UTC 2026-12-23 (19:01 Vancouver 2026-12-22, UTC-7): 'yes but not connected to the pi' (D-616), a bench-only exception to the power ban. Ron's reading of the condition is item 3 under "Owner to confirm"; C.4.1 principle 6 and C.4.5 H-1 give the rules. The reply to riley316 was posted on #173 on the owner's ok at 02:35 UTC 2026-12-23 (19:35 Vancouver 2026-12-22, UTC-7) (issue comment 7976610564). The CROR owner questions Q1 to Q12 on #263 (section 5.5) are open and are not dashboard cards; E.3 item 17 lists those tagged SAFETY or MAJOR.

### E.3 Items deferred to after Phase 5 or to other tasks

These are recorded and not forgotten. They are not asked in this report because the owner placed them later, or because they wait on another task.

**Expansion (D-569).** These items have no options or advice in this report, so no expansion result is given for them here; each is checked under D-569 when it is asked. Items 2 (hut, machine and station links) and 3 (node supply rule) bear most on growth; the E.1 entries that feed them (Q-184 option (c), PQ-112, JQ-1 and PQ-406) have their expansion results in E.1.

1. **Huts and the shopping list (D-246).** The huts are acquired only after all of Ron's phases are complete; Ron then produces an updated shopping list with a confidence level for each item.
2. **Hut, machine and station links (Q-044, PQ-114; D-547).** CAN or RS-485 for the huts, and the links for machines and BOS stations. Deferred to after Phase 5; Ron re-asks with the node power and communication proposal. Q-184 option (c) and PQ-112 in this report feed it.
3. **Node supply rule (Q-132).** Whether D-403 and D-408 (one shared 12 V accessory supply for the turnout nodes) amend D-242 (every Arduino on its own supply), and whether hut 0 has its own supply. Deferred by the owner to after Phase 5, with a review of the track layout wiring diagrams; JQ-1 and PQ-406 in this report feed it.
4. **Certified plug-in products only (Q-130).** Deferred by the owner at 16:47 UTC 2026-12-21 (09:47 Vancouver, UTC-7); it waits for Ron after Phase 5 with the supply register. GFCI is required for the full layout (D-451). Q-129 (GFCI grouping) and Q-131 (Pi supply), answered "not yet", are shown as open in E.1.1.
5. **Wall hatches (D-502, R-wall-hatch; Q-155, Q-156).** How the wellness room hatches are commanded, how they act on an obstruction and on power loss, proof of open and closed, and a test oval stand-in. A Claude research task; Q-155 and Q-156 are re-asked with its result. PAQ-8 (cables through the hatch frames) depends on it. The hatch positions, including hatch 1 under the grid 8 beam (PA-35), wait on joe-braun-FLOW's site measurements (D-600; A.5.6).
6. **Commissioning report for the full layout (D-534).** Installation and testing of everything on the full layout; written later, full layout only. PQ-301's key procedure and the run roles under D-580, with its scope (E.1.6), go into it.
7. **O&M manual (D-564).** Parts of Section B are written to be lifted into the train's O&M manual. That it is one manual for both layouts is listed under "Owner to confirm" at the start of this section.
8. **Glacier Station release links (D-535).** The unloader may run without its magnetic release links for testing; the design documents include them and they are installed before full-layout commissioning. D-616 (Q-198) allows its motor to run on the bench before the USB isolators are fitted, with nothing connected to the Pi (item 12; C.4.5 H-1).
9. **Wall backing and receptacles (D-542).** Not in the fit-out for now; if the walls close first, hatches and any wall-mounted screen need surface frames or opened boards, and receptacles need surface conduit.
10. **Thermal expansion of soldered track (D-541 (5)).** The owner asked for an evaluation of whether the block gaps take the movement (about 1.5 mm across a 6 m block at 15 degrees C, handbook value). Not done in item J; handed to the Cirkitt track work (gap G14).
11. **KITT LINK Wiring tab (Q-058, PR #127).** D-516 (02:57 UTC 2026-12-22 (19:57 Vancouver 2026-12-21, UTC-7)) ended core-user votes; #127 is authorised by the owner's yes (V-001) and waits on Ron's review and an approval at its head (D-516), now under D-605 (the owner's own approval for a SAFETY or MAJOR PR or one that touches `CLAUDE.md`, power, hardware actions or GitHub settings; Ron's otherwise), then Bassam II's queue (D-599). The dashboard card still showed "needs-vote" and the vote issue #151 was still open at the export; both are out of date. PQ-504 (a) set the order (D-574): C49 merged as #252 (D-604), and #127 follows and stays as D-537 set it (D-612).
12. **Power ban (Q-010, D-215, D-451).** Power returns only when the USB isolators are bought and fitted in line, each supply's 0 V is confirmed floating and the H6 checks are recorded (D-451, Ron's reading to confirm). Every option above that needs power waits for this. D-616 (Q-198) is the one bench-only exception: the Glacier Station unloader may run its motor on the bench with nothing connected to the Pi; Ron's reading of the condition is item 3 under "Owner to confirm".
13. **PR #97.** Kept open until after Phase 5 (D-537 (5)); D-612 leaves it as D-537 set it.
14. **Cirkitt track and wiring features.** Planned in Phases 3 and 4 and built after Phase 5 (D-341); the Q-178 parts 1 to 5 answers (D-541) feed them. Under D-612 (Ron's reading of the owner's words) the open Cirkitt work runs in parallel: follow-up PRs for mains identification and an ERC voltage-domain check (the #244 record), the C48 rebuild that replaces #249 (D-607), the #94 Test panel rework from main, the #96, #98 and #120 salvage into two PRs from main, and the Windows encoding fix for two link_admin tests (D-604). Each goes through Ron's review, an approval under D-605 and Bassam II's queue (D-599). By D-624 the C48 rebuild merged as #255 (D-621), the salvage as #260 (wiring data, D-620) and #257 (the regulator check, D-618), and the encoding fix as #259 (D-624); #96 and #98 are closed (D-617). Mains identification, the ERC voltage-domain check and the #94 rework have no merge recorded (B.5.4).
15. **Whether a GFCI has been fitted since the fault.** Hands-on task H-GFCI-check (Q-046 (b), D-319 (b)).
16. **JQ-7 meter checks and the Electrofrog modification on the laid turnouts.** Decided by D-567 (JQ-7 (a)); the hands-on work needs its own task and stays under the power ban (D-567, D-215).
17. **CROR signals (T-cror-signals, D-245; D-611).** A dedicated session works the CROR signals packet to done after the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset: the CROR 400-series summary, one light configuration per signal location, the aspect logic (stale or unknown = Stop, D-228; route locking), where it runs (D-320: aspects as DCC signal packets from the CSB1 to the turnout controller), then code and tests in small PRs. No power or hardware (D-215). The lamp driver (KQ-1, E.1.3) waits for this report, so pins and drivers stay open; installation follows the layouts. The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout) are open and in review. Ron XXI's review (02:44 UTC 2026-12-23 (19:44 Vancouver 2026-12-22, UTC-7); review/cror-263-265-review-2026-12-23.md) asked for changes on all three and found the first Q1 premise wrong: the CROR has one-lamp short-mast forms of 431, 435 and 438, so the lamp count question is D-245's 27 lamps per turnout against D-396's 12, with each one-head signal needing an A plate (without one, its red reads 437 Stop and Proceed instead of 439 Stop). Q9 (SAFETY): D-581 (b) cannot be met with a signal on every turnout leg (on the oval all four facing signals lead into a booster district); the options are a second DCC-presence input per controller (UNVERIFIED) or EX-RAIL proving the far district from D-440's CSB1-side district detectors. The owner questions are Q1 to Q12 in #263 section 5.5 (head 2579c94); each also offers "Wait for stakeholder report" (D-526). Open, and not dashboard cards; those tagged SAFETY or MAJOR:
   - Q1 (MAJOR). Lamps per location: 27 per turnout as D-245 is worded, or D-396's 12 with an A plate on each one-head signal; #263 proposes it go to this report with KQ-1.
   - Q2 (MAJOR). The Diverging family: Slow aspects with no DV plate, fixed DV plates, or a lit DV marker under rule 404.
   - Q5 (SAFETY). 30 s after a cleared signal drops before its route may be released by time alone.
   - Q6 (SAFETY). Every signal shows 439 until the sensors are commissioned; lamps fitted before then only once D-215 is met, J-1's keep-alive relay is built and bench checks pass, with the owner's yes.
   - Q7 (SAFETY). During supervised drives and laps (D-317, D-315) every signal on the route shows 439, or something else such as dark; no option may show a proceed aspect on typed checks.
   - Q8 (SAFETY). Reservations held when the Pi goes offline stay held until a person releases them.
   - Q9 (SAFETY). D-581 (b) on a layout with more than one district: (a) a second DCC-presence input per controller (UNVERIFIED), (b) EX-RAIL with D-440's CSB1-side district detectors, or another answer.
   - Q10 (MAJOR). Block signals between turnouts, the wye, the reversing section and rule 440 designed with the full-layout track plan; block signals cannot go on the turnout Megas' plain pins, which conflicts with D-305 as worded.
   - Q11 (SAFETY). Turnouts another controller leads over: EX-RAIL's reservation alone, or also a refusal of throws at that turnout's controller.
   - Q12 (SAFETY). The controller refuses an aspect whose speed does not fit the location's routes, and 438 where no special instruction names the signal.
18. **Costs and spending (D-596).** Ron tracks approved purchases, conditional costs and actual spending in `finances.md` on the coordination branch and mirrors it to the dashboard's "Parts and costs". The costs in this section are estimates from the records cited at each entry; a purchase that follows from an answer is added to `finances.md` when it is decided.
19. **Scheduled, randomised train runs on the full-size layout (D-615).** A future task, not started; the owner's words: 'Don't start this. This can be done later.' What the owner wants: (1) automated runs on random routes that make sense as train routes and change every day, never the same paths in the same order; (2) schedules with settings, the owner's examples: noon daily, 20:00 UTC (12:00 Vancouver, UTC-7), all trains start with bells and sounds for one minute, run silent for the rest of the hour, then return to a reasonable resting spot (a train pulls into a siding if one is free); 15:00 UTC (08:00 Vancouver, UTC-7) in the morning; an evening default with one minute of sound; a Friday mode with lights and sounds after 22:30 UTC Friday (15:30 Vancouver, UTC-7); a run-for-8-hours mode; (3) sound modes: full sound, engine only, bells and lights, and others, with a default the owner chooses; (4) geography: named points on the full-size layout (beer loading at Creston, unloading at Vancouver); each railway on its own lines (BC Rail on BCR or CN lines); beer trains as leased units with CP flat cars; a VIA Rail passenger consist later. Bounds named in the row: the power ban (D-215, D-451), the live-run rules (D-481, D-580, D-518 supervised runs), D-228 (the CSB1 is the only turnout and track-power authority) and the CROR signal work (D-611, D-614). Not started until the owner says.

## Glossary

Each term is defined once, here. The sections define a term in passing only where the text needs it. "First used" names the section where the term matters first. Identifier prefixes (D-, Q-, PA- and the others) and the status words are listed under "How to read this report".

| Term | Meaning in this report | First used |
|---|---|---|
| 0 V, earth, floating | 0 V is the negative side of a low-voltage supply. Earth is the building's protective earth (the round pin of a plug). A floating supply has its 0 V not connected to earth (D-327) | C.1 |
| 8874 shield (EX-MotorShield8874) | An add-on board for a CSB1 that gives two more track outputs, C and D. It uses every free header pin of the CSB1 and needs its own supply (PA-25). It is not a booster | C.3, D.2 |
| Advisory lock | A lock that only programs which check for it respect; `flock` is one. A program that does not check can still open the file or port | B.3 |
| Allowlist | The fixed list of commands a program may send; anything else is refused | B.4 |
| Approval at the head | A PR merges only with an approval at its current head; a new push needs a new one. The owner approves every SAFETY or MAJOR PR and any PR that touches `CLAUDE.md`, power, hardware actions or GitHub settings; Ron approves the others when Ron's review and CI pass at that head, recorded in decisions.md (D-605; first merge on it, #246, D-607) | B.6 |
| AUTOSTART, POWEROFF | AUTOSTART is the EX-RAIL block that runs at every CSB1 start; KITT's contains only POWEROFF, which keeps track power off (main kitt/ex-csb1/myAutomation.ino:199-208) | C.3 |
| BD20 | NCE BD20 current-sensing block detector. A coil around a feeder senses the current drawn by a locomotive, a lit car or a resistor wheelset in the block, and the BD20 gives an open-collector output: block occupied (D-213: one per block, on the red feeder). That it adds no electrical connection to the rail is still to confirm, and its insulation rating is not published (P5-24). D-587 (PQ-115 (a)) puts the test oval's BD20s on the turnout Megas, reported on CAN; not built | A.2 |
| Block | A length of track with its own occupancy detector. "Unknown" counts as occupied (D-001) | A.1 |
| BOM (bill of materials) | The list of parts to buy, with quantities; Cirkitt's build lists include one | B.5 |
| BOS-1 | The beer order station: an ESP32-S3 board with a 13.56 MHz card reader (PN532) and an LED ring, where a person requests a delivery (PR #189) | A.2 |
| Branch | A named line of commits in the repository. `main` is the version to be installed on the Pi; `coordination` has Ron's records and is never merged into `main` | B.2 |
| CAN | Controller Area Network, a two-wire differential data bus with error checking built into the hardware, made for electrically noisy places. KITT's turnout nodes report to the Pi on one CAN chain over Cat5e cable (D-207, D-228, D-397) | A.4 |
| CI (continuous integration) | GitHub running the tests automatically on every push, PR and merge queue group | B.6 |
| Cirkitt | The wiring and track design and check tool, part of the KITT code; it runs on the command line and, in developer mode only, inside KITT LINK (D-217; C49, D-604). Its results are advice only (D-229); a check threshold looser than its recommended range is refused (S61; D-578, D-603) | A.4, B.5 |
| Command line (CLI) | Running a program by typing its name and options in a terminal, for example `python3 -m services.pi_services.cirkitt_checks` | B.5 |
| Commit | One recorded change to the repository, with an id such as `01e24ed` | B.2 |
| CROR | Canadian Rail Operating Rules (Transport Canada); KITT cites the version of January 28, 2025 (D-614, amending D-245's 2022-2023 edition). KITT's trackside signals are to show their 400-series aspects (D-245). The T-cror-signals task works the rules, light configurations, aspect logic (stale or unknown input = Stop) and code from 2026-12-23 (D-611); the lamp driver (KQ-1) and pins wait for this report | A.4 |
| CSB1 (EX-CSB1), command station, booster | The DCC-EX command station board: an ESP32 processor, two track outputs on DRV8874 driver chips and a USB-C link to the Pi. The command station CSB1 makes the DCC signal, runs EX-RAIL and is the only authority for track power and train motion (D-001, D-228). A booster is a second CSB1 that copies the command station's signal, received on its RailSync input through an optocoupler, onto its own two outputs (D-440). Track voltage equals the CSB1 supply voltage; 14 to 16 V is advised (P5-19) | A.1 |
| Cut-out | A relay in a track feed that makes a section of track dead unless a stated condition holds, for example the elevator cart at the bottom (D-506) | A.2 |
| Datagram | One self-contained message sent over a socket, with no reply expected | B.3 |
| DCC | Digital Command Control. The rails supply a square-wave voltage that powers the locomotives and also encodes the commands; each locomotive's decoder, and each accessory decoder, obeys only commands addressed to it. DCC is one-way: nothing on the rails answers, so a command sent is not a command confirmed | A.1 |
| Developer mode | A KITT LINK mode entered on the Console tab with `dev` and the Pi password (PAM). It shows the Test & routes tab and, since C49 (D-604), the Cirkitt Designer tab (D-217; D-574, PQ-504 (a)); a remote session stays view only (D-497) | B.4 |
| District | A length of track fed by one CSB1 output, gapped in both rails at its ends, with its own current trip. On the test oval: B2 (command station), A1 and A2 (booster) and a separate programming track, PROG (D-440). D-567 (JQ-8 (a)) renames the command station districts (for example CS-MAIN, CS-PROG) and puts the turnout blocks on the main district; the sections keep the D-440 names until the new names are fixed. D-589 confirms the rename (PQ-123 (a)), counts a district live only on valid decoded DCC packets (PQ-116 (a)) and, on a dead district, e-stops every loco and powers that output off (PQ-117 (b)). Where two districts share one booster supply, whether the other stays up after a short is UNVERIFIED (U-420) | A.1 |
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
| HSU | The PN532 reader's serial (UART) mode; the turnout Mega's readers use it on Serial1 to Serial3, at most three per node (D-585, PQ-110 (a)) | D.2 |
| Hut 0 | The Arduino Mega 2560 on USB to the Pi, through its own isolator, that reports test oval sensors (BD20 lines) and RFID tags to the Pi program `mega_feed` and drives EPICAC. It is not one of the turnout nodes (D-408; main CLAUDE.md:82). D-587 (PQ-115 (a)) moves the test oval's BD20s to the turnout Megas; not built | A.4 |
| JSON | A plain-text format for structured data (names and values in braces); used for the tap datagrams and the shared files in `services/data` | B.3 |
| K receptacles, N17 | The four office receptacles marked K at 2400 mm above the floor, on the electrical drawings' circuit N17 "KITT train rec." (layout study FS:23, :145) | C.3 |
| Keep-alive | A hardware timer on each turnout node that needs a regular pulse from the node firmware. When the pulses stop, it switches off the servo, the lamps and the frog feed, so a hung node goes passive (D-397, J-1). The servo is powered only during a move (D-579, JQ-2 (a)); the lamp rail is keep-alive-switched, with the TBD62083 inputs pulled down (D-585, PQ-121 (a); pull-downs UNVERIFIED until the datasheet is read) | C.4 |
| KITT LINK | The program on the Pi that the operator looks at: it shows the layout's state, places orders, keeps users and totals, and starts and stops supervised tests. It never opens a serial port itself and is labelled "NOT A SAFETY DEVICE" (main CLAUDE.md:22-26, :75) | A.1, B.4 |
| L1 to L22 (layout rules) | The full-size layout rules of D-522: L1 to L12 confirmed, L13 to L22 proposals. For example L1 no trains over desks (as amended by D-531), L11 every turnout, station, hatch and fixing reachable from a stepladder on open floor, L22 a continuous catch wherever track is over occupied floor. A.3.3 lists all of them. Written without a hyphen; L-1 to L-123 with a hyphen are audit link rows | A.3 |
| Latch | A state that stays set until a person, or a stated condition, resets it. A district latch keeps a tripped district off until a person restores it (D-441); a booster district is restored at the booster's own reset button (D-589, PQ-104 (b)) | C.2 |
| Latch, "lined" | A flag on the CSB1 that EX-RAIL reads before moving a train through a turnout. Under D-249 the Pi sets it from the node's sensed point position; no latch means the train waits. A DCC-EX latch never expires on its own, so KITT adds an expiry (D-400). D-587 (PQ-103 (A)) keeps this; runs through turnouts stay supervised until a Pi-independent source exists | D.1 |
| Leg | One short move of the train from one stopping place to the next, run as an EX-RAIL routine on the command station | A.2 |
| Listen-only | A CAN mode in which a device receives every frame but never transmits anything, not even an acknowledgement | D.1 |
| MAIN_AUTO, BOOST_AUTO | DCC-EX output modes that invert an output's polarity by themselves on a short, for reversing sections | C.3 |
| MAX_CURRENT | The CSB1 firmware's software trip setting per output (default about 5 A; PA-2) | C.2 |
| Mega 2560 | Arduino Mega 2560 microcontroller board. The hut 0 Mega reads the BD20s on main today (D-587 moves them to the turnout Megas, PQ-115 (a)) and drives EPICAC; each test oval turnout has its own Mega turnout node (D-408, the working assumption until the evaluation this report presents on Q-183 PAQ-4) | A.1 |
| Merge commit | The commit that joins a PR's branch into `main`; `01e24ed` is the merge commit of #92 | B.6 |
| Merge queue | GitHub's queue that tests each approved PR against the newest `main` and merges it in order; Bassam II adds a PR once Ron's review and the approval exist at its head (D-599) | B.6 |
| Module | One Python file, for example `occupancy.py` | B.2 |
| MQTT | A network message bus described in older documents (`docs/ARCHITECTURE.md`); not used on `main` | B.2 |
| Net and netlist | A net is a set of pins joined by wires, which are at one voltage; a netlist is the list of every net | B.5 |
| O&M manual | The operation and maintenance manual for the train. Ron's reading of D-564: one manual for the test oval and the full layout, with layout-specific sections; the owner is asked to confirm it once, in Section E (Owner to confirm) | B |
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
| Route c | A Pi-independent path that would let EX-RAIL hear "lined" from the CAN bus directly (D-249). The desk check found it is not a product; it would be a KITT-built listener board (D.2.2). Not used for now (D-587, PQ-103 (A)); it may be studied again once the board's schematic and Q-183 show whether GPIO 16 and 17 are free | D.2 |
| Service | A process started and restarted by the Pi's service manager (systemd) | B.3 |
| Severity: SAFETY, MAJOR, MINOR | SAFETY: a wrong choice can move a train, a can or a machine where a person can be hurt. MAJOR: a design, purchase or wiring choice the rest of the system depends on. MINOR: low consequence | E |
| Siding | A side track off the main line, for example the loading and unloading sidings | A.2 |
| Signal (operating system) | An operating-system message to a process. SIGINT is what Ctrl-C sends; SIGHUP is sent when a terminal closes. Both run the supervised lap's stop sequence | B.4 |
| Signal head | A model signal beside the track, driven by the turnout node. Automated trains and a person driving by hand must follow it, and a hand-driven train is speed-capped as the signals require (D-626); how that is enforced is not designed yet (E.3 item 17). Gaps are placed so that no head leads across a district boundary (D-581); aspects follow the CROR, version of January 28, 2025 (D-611, D-614); under D-396's count each one-head signal needs an A plate (Ron XXI's review of #263; E.3 item 17) | A.4 |
| Sketch | A program for a microcontroller board (Arduino or CSB1) | B.1 |
| Socket | An operating-system channel between programs on the Pi; KITT uses local Unix sockets, never network ones (D-553 (4)) | B.3 |
| SPI, I2C, UART | Short-distance serial links between chips or boards on the same table. SPI and I2C are shared buses with one controller; a UART is a two-wire serial port between two devices | D.1 |
| SSH, mosh, tmux, screen | Tools for working on a computer from another computer (SSH, mosh) or for keeping a terminal session open (tmux, screen). KITT LINK treats any of them as remote and view only (D-497); the Pi runs no SSH server (D-544 (2)); a screen-sharing server also counts as remote (D-496) and is not installed (D-553 (3)) | B.4 |
| Stacked PR | A PR built on another open PR; it merges after it (D-560) | B.5 |
| Station bus | A proposed cable bus (RS-485 or a second CAN segment) for the machines and order stations at full size, on which the Pi transmits (D-501 (3), D-503, PQ-114). Not designed | D.1 |
| Stub module | A stand-in for a module that is not available on the computer running a test (here GTK on Windows), so the rest of the code can run | B.5 |
| systemd | The Pi's service manager: it starts services at boot and restarts them | B.2 |
| Tap | KITT's one-way copy of every serial line, sent by the port owner to KITT LINK | B.3 |
| Test oval | The 4 ft by 8 ft table layout that exists now, with four turnouts T1 to T4; not run since 2026-12-15 (D-215). Older records and documents call it the test track. Its boards move to phase 1 after its tests pass (D-582, PQ-407 (b)) | A.1 |
| `TIOCEXCL` | A Linux setting that makes any further open of a serial port fail while it is set; on `main` only the supervised drive and `prog_reader` set it | B.3 |
| TOML | The plain-text settings format used for KITT's data files | B.2 |
| Track power stop | A latching switch that cuts the CSB1 power and stays off until a person resets it; release cannot restore stored speeds (D-441) | C.2 |
| Trip | The CSB1 switching an output off when its current passes a limit: a software limit (MAX_CURRENT, default about 5 A) and a hardware limit in the DRV8874 (6 A minimum, 10 A typical) (SR:154; PA-1) | C.2 |
| Turnout | A track switch | A.1 |
| Turnout node | The controller beside each turnout: on the test oval one Arduino Mega 2560 per turnout (D-387, D-408 working assumption) with an MCP2515 CAN controller and an ISO1042 isolated CAN transceiver. It throws its turnout on DCC commands, reads its position contacts and foul sensors, switches its frog and lamps, and reports on CAN. Its id is checked against six id straps (64 ids, D.2.5; pins UNVERIFIED, D-527) | A.1 |
| udev | The Linux part that names devices under `/dev` when they are plugged in; D-545's fixed names under `/dev/kitt` need udev rules | B.3 |
| Unit test | A small program that runs one piece of code with known inputs and checks the result | B.6 |
| usbmon | The Linux kernel's passive copy of USB traffic, read by KITT LINK | B.4 |
| USB isolator | Adafruit 2107 board between a Pi USB port and a device. It passes full-speed USB data across an insulation barrier, so a fault on the layout side cannot reach the Pi (D-327). It protects equipment, not people (SR:41; PA-14) | A.1 |
| VBUS | The 5 V supply wire in a USB cable. A lead with VBUS open passes data but not this supply | C.3, D.2 |
| "Wait for stakeholder report" | The card answer defined by D-526: the item needs discussion first, it is not a decision, and Ron's work continues without it. Every such item is in this report as an open question (D-533) | A.1 |
| Worktree | An extra checkout of the repository in its own folder; the KITT LINK icon runs the `run-main` worktree | B.2 |

## List of figures

Figures drawn for this report (folder `fig/` beside this report). Each parses as XML; each has a title, labelled parts and a legend or key; the spatial ones include a "schematic, not to scale" note. They were drawn for draft 2 and are not redrawn for draft 3; the last column gives the labels that decisions D-576 to D-612 have overtaken (each figure's labels read again for draft 3). Whether to redraw them is for Ron to decide.

| Figure | File | Shown in | State after D-576 to D-612 |
|---|---|---|---|
| Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22) | fig/A1-system-overview.svg | A.1.1 | Out of date in part: "full size: two people and e-stop access" (D-580: one person for any testing, scope to confirm); servo supply and keep-alive switch drawn NOT DEFINED without the method D-579 chose (JQ-2 (a); the item stays NOT DEFINED until its part is chosen, SA-19); BD20 landing and reader connection drawn open (D-587, PQ-115 (a); D-585, PQ-110 (a)) |
| Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22) | fig/A2-beer-chain.svg | A.2.1 | Out of date in part: the pickup confirmation at full size is drawn open (PQ-306, Q-197); D-574 chose PQ-306 (a), the Pi keyboard within sight of the pickup |
| Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22) | fig/A3-status-map.svg | A.4.2 | Out of date: the counts (39, 25, 38) and the list of open cards are at draft 2's state. Appendix 1 now has SA-29 and SA-31 DECIDED: 41 DECIDED, 23 PROPOSED, 38 NOT DEFINED (computed). SA-07 and SA-19 stay NOT DEFINED under A.4.2: D-589 and D-579 chose their methods, not their parts. Of the cards listed, answered since in whole or part: Q-163, Q-164, Q-165, Q-187, Q-189, Q-192, Q-193, Q-195 |
| Figure B1. The KITT repository on main at 01e24ed: top folders, what each contains, and where it runs | fig/B1-repository-map.svg | B.2 | Drawn from main at 01e24ed, as its title says. Main is now 2c4fc6d (merges D-575 to D-610), which changes only Cirkitt files, KITT LINK's admin, monitor and System modules, table_routing.py, docs, wiring data and the ex-csb1.toml part file (git diff 01e24ed 2c4fc6d); there are now 18 cirkitt_*.py modules (cirkitt_live.py, #93). File and test counts are as at 01e24ed |
| Figure B2. Runtime picture: the programs on the Pi, the boards, how they talk, and the stops that must not depend on the Pi | fig/B2-runtime.svg | B.3 | Out of date in part: KITT LINK's stop indication is drawn open (PQ-501, Q-197); D-574 chose PQ-501 (a), not built. The Cirkitt Designer tab is now shown only in developer mode (C49, D-604) |
| Figure B3. How a code change reaches main: branch, tests, review, the owner's approval at the PR head, and the merge queue | fig/B3-change-process.svg | B.6 | Out of date in part: step 7, "Only Ron adds PRs to the queue". Since D-599 Bassam II adds a PR once Ron's review and the approval exist at its head; since D-605 Ron approves PRs that are not SAFETY or MAJOR (glossary: Approval at the head, Merge queue) |
| Figure C1. The 2026-12-15 fault path as recorded, and where mitigations M1 to M7 break it (M8 to M14 in C.1.5) | fig/C1-incident-path.svg | C.1.3 | No change found |
| Figure C2. Test oval power: supplies, ground domains, isolation barriers, the track power stop and the e-stop | fig/C2-power-domains.svg | C.2 | Out of date in part: booster trips "not latched or reported (P5-110, Q-164)" cites Q-164 as open; D-589 chose PQ-104 (b), restore at the booster's reset button, not built |
| Figure C3. KITT fail-safe layers: what acts, whether it works with the Pi offline, and its status | fig/C3-failsafe-layers.svg | C.4.2 | Out of date in part: the booster restore (Q-164 PQ-104) and the servo power rule (JQ-2) are drawn open; D-589 (PQ-104 (b)) and D-579 (JQ-2 (a)) decided them; neither is built |
| Figure D1. Test oval communications as designed: every link with medium, connector, logic level and isolation | fig/D1-links-test-oval.svg | D.1.2 | Out of date in part: the BD20 landing (PQ-115) and the reader connection (PQ-110) are drawn open or advised; D-587 (PQ-115 (a)) and D-585 (PQ-110 (a)) decided them. PQ-111 still waits for this report (D-589) |
| Figure D2. Full-size control buses and runs: length against limit (combined route revision 2, D-554) | fig/D2-links-full-size.svg | D.3.3 | No change found. Its run lengths come from the layout study and wait on joe-braun-FLOW's site measurements (D-600) |
| Figure D3. Physical connections audit (D-527): verdict of each of the 123 links and power paths, by group | fig/D3-d527-verdicts.svg | D.3.3 | No change: D-576 to D-612 change no audit verdict |
| Figure E1. Open decisions for the stakeholders, grouped by subsystem (D-525, D-533) | fig/E1-decisions-map.svg | Section E, opening | Out of date: drawn at draft 2's state. Answered since: Q-163 PQ-103, PQ-115 (D-587), and with PQ-115 the question of Q-178 part 6 (this report's reading); Q-164 PQ-104, PQ-116, PQ-117, PQ-123 (D-589); Q-166 PQ-120 (D-581); Q-165 PQ-108, PQ-121 and PQ-110, which by the figure's own "A = B" rule also settles PAQ-3 and JQ-9 (D-585); Q-189 JQ-11 to JQ-13 (D-584); Q-187 JQ-2 (D-579); Q-193 PQ-303, PQ-304 (D-583); Q-195 PQ-407 (D-582); Q-192 (D-578); Q-196 PQ-502 (D-580, scope to confirm); Q-197 PQ-306, PQ-501, PQ-503, PQ-504 (D-574). Its "Q-190 (held open)" label is wording draft 2 removed from the text (D-568) |

Existing figures cited by repository path and not redrawn. Each is copied unchanged into `fig/cited/` beside this report (gap G8). The figure check read each figure's titles, labels and legends against decisions.md to D-575, questions.md and system-review.md (review/stakeholder-report-draft-2026-12-22/rev2/out/fig-cited-log.md), and for draft 3 every label was read again against D-576 to D-612: 6 are CURRENT and 8 are OUT OF DATE (draft 2: 8 and 6; step3-beer-chain-safety.svg is now OUT OF DATE on D-583 and csb1-pins.svg on D-587). CURRENT means no label contradicts a recorded decision or a later design step; OUT OF DATE means at least one label does, and the note says what. No figure was edited; whether to redraw the out-of-date figures or to add caption notes is for Ron to decide. In the text, every citation of an OUT OF DATE figure is followed by "(OUT OF DATE in part, see List of figures)", and every citation of fig9-phase1.svg says that it draws only case (a) of the open Q-190.

| Figure (source path) | Copy | Verdict | Note from the figure check | Cited in |
|---|---|---|---|---|
| main kitt/layouts/oval-4x8/track-plan.svg | fig/cited/main-track-plan.svg | CURRENT | Test oval only: 4 ft by 8 ft table, blocks B1 to B6, turnouts T1 to T4, PROG track, gaps, signals, 22 in radius. Last changed 392c5da (2026-12-10). Block and turnout names match main's occupancy.toml (T1 to T4, block names from map.toml). The "?" label is the PROG state placeholder that KITT LINK recolours live. D-567 JQ-8 (a) renames the command station's districts, not the blocks, so the block names B1 and B2 stay (system-review.md:2072); D-589 (PQ-123 (a)) confirms the rename. | A.1.2 |
| review/full-size-layout-study/fig8-combined.svg | fig/cited/fig8-combined.svg | CURRENT | Combined route revision 2 (study 6.3b), last changed 80e0af8 (08:00 UTC (01:00 Vancouver, UTC-7) 2026-12-22) for D-554: wellness route as a reversing section with an auto-reverser, about 34 ft between gaps; W2 opening; catch zones for D-531 and D-532. It shows the 14-turnout maximum build-out of D-554 (3): T-A, T-W, T-L, T-E, T-S, T-J named, plus two turnouts on each of the loading, unloading and two passing sidings, matching the 14 in step4-districts-and-buses.svg. The siding turnouts are not named here (step 4 proposes T-LD1 to T-PS2). It shows the north passing siding that PQ-405 (b) would delete. Q-194 waits for this report (D-577); Ron's advice under D-569 is a U-425 scale drawing first and (a) if both turnouts fit (E.1.5), and D-577 keeps the note that (b) removes a passing place. Its geometry waits on joe-braun-FLOW's site measurements (D-600). | A.1.2, A.5.1, E.1.5, Appendix 1 |
| review/full-size-layout-study/fig9-phase1.svg | fig/cited/fig9-phase1.svg | CURRENT | Phase 1 extent matches D-554 (3) and study 6.3c (review/full-size-layout-study-2026-12-22.md:511-532): inner loop, wellness route as a reversing section, loading and unloading sidings, both hatches. Caveat: its legend draws T-W and T-S as "(later)", "laid as a curve until later", which is only case (a), 6 turnouts, of Q-190. Q-190 is open (D-568, 20:42 UTC (13:42 Vancouver, UTC-7)); case (b), 8 turnouts with T-W and T-S fixed and dead, is Ron's advice and the owner's superseded partial lean, and is the case drawn in step4-phase1-wiring.svg. The report caption at A.1.2, A.5.3 and E.1.5 should say the figure shows case (a) only. | A.1.2, A.5.3, E.1.5 |
| review/phase5-steps-3-5/step3-beer-chain-sequence.svg | fig/cited/step3-beer-chain-sequence.svg | **OUT OF DATE** | (1) Step 24 and the footnote say what confirms the pickup after commissioning is "not decided (PQ-306)". D-574 (22:11 UTC (15:11 Vancouver, UTC-7), decisions.md:371) chose PQ-306 (a): at full size, unloading (TAKEN) is confirmed on the Pi keyboard placed within sight of the pickup, against Ron's advice (c), a wired CONFIRM button; the keyboard's cable run at full size is UNVERIFIED (D-527) and waits on joe-braun-FLOW's site measurements (D-600). (2) The footnote "At full size every live run has two people (CLAUDE.md:56-57)": D-580 makes it one person for any testing; whether that also covers supervised delivery runs is to confirm, and CLAUDE.md changes only by a wording PR. The rest holds: the "not built" Pi links are still not built at 2c4fc6d (the merges D-575 to D-610 add no station link), and step 22's "S6 open item" stays open as a part (D-583 sets the rule, PQ-304 (a); the sensor is UNVERIFIED). Based on main 8f52c19. | A.2.1, E.1.4 |
| review/phase5-steps-3-5/step3-beer-chain-safety.svg | fig/cited/step3-beer-chain-safety.svg | **OUT OF DATE** (on D-583) | Out of date: the fridge row's train interlock ("release onto cart via Pi only (P5-311)", Open) and the wall lift row ("Crush force; D-540 hold can trap a hand (P5-303, PQ-304)", Open). D-583 (22:39 UTC (15:39 Vancouver, UTC-7), decisions.md:380) chose PQ-303 (a), a catch under every transfer point and a hardwired check that the car or cart is in place, and PQ-304 (a), D-482's detect-and-release rule with a hold that cannot trap a hand; every part named is UNVERIFIED (D-527). The rest holds: hatches in the reversing section (D-554); Q-181 latch method still open; PQ-301 and PQ-305 wait for this report (D-583); D-506 loading cut-out, D-509 and D-518 e-stops, D-511, D-540. "No Pi program exists for any station link on main 8f52c19" is still true at 2c4fc6d. | A.2.1, C.4.1, C.4.2, E.1.4 |
| review/physical-audit/isolation-domains.svg | fig/cited/isolation-domains.svg | CURRENT | As designed for the test oval (audit a3055cc, 06:21 UTC 2026-12-22 (23:21 Vancouver 2026-12-21, UTC-7)). Step 4 reuses these domains for phase 1 (step4-phase1-wiring.svg text: "Isolation domains as the physical audit"). Not drawn: booster 2 at full build-out (a further track domain; by the same reasoning as [T2], joined to the others by wheels across district gaps: inference, not in the audit) and the M-PD2 monitor node (step4-districts-and-buses.svg). "[N] ... shared GST40A12 0 V joins every node" is the as-designed supply; JQ-1 (Q-187, open, D-579) and PQ-406 (Q-195, waits for this report, D-582) may change it to one supply per zone. District names B2, PROG, A1, A2 predate D-567 JQ-8 (a) (rename, for example CS-MAIN, CS-PROG, confirmed by D-589 PQ-123 (a); final names not set). | A.3.2, A.4.1, C.2, C.2.3, D.1.2, E.1.4, Appendix 4 |
| review/physical-audit/power-tree.svg | fig/cited/power-tree.svg | **OUT OF DATE** | Full-size count: "Turnout node box: 4 (oval), 12 (D-528)". D-554 (3) sets 14 turnouts at maximum build-out, and step 4 counts 17 to 22 nodes at full build-out (8 to 11 in phase 1) and 7 GST60A12 supplies (8 to 9 with hut fans) (system-review.md:3043). Booster 2 at full build-out is not drawn. Test-oval content holds: one GST40A12 for four nodes is the as-designed state, with JQ-1 open on Q-187 (D-579; 40 W against a 58.7 W worst case, system-review.md:2087). E-stop loop "about 56 m (D-528)" is still the full-size figure in step 4 (system-review.md:3215, L-93). District names as in isolation-domains.svg (D-567 JQ-8 (a)). | A.4.1, C.2, D.3.3, E.1.1, Appendix 4 |
| review/physical-audit/data-links.svg | fig/cited/data-links.svg | **OUT OF DATE** | (1) Typical turnout node: "reeds D30, D31". D-567 JQ-4 (a) (20:17 UTC (13:17 Vancouver, UTC-7)) decided the point contacts are microswitches on the tie-bar side of the linkage, not reeds. (2) "D-528 about 60 to 65 m for about 20 nodes" of Cat5e: step 4 gives 64 to 71 m at full build-out on route revision 2, 28 m in phase 1 (step4-districts-and-buses.svg; system-review.md step 4, P5-410). (3) District names B2, PROG, A1, A2 (D-567 JQ-8 (a)). (4) Route c (PQ-103) is drawn as a proposal: D-587 chose PQ-103 (A), no route c for now. (5) The BD20 inputs (PQ-115) and the readers ("proposed: HSU Serial1-3") are drawn open: D-587 (PQ-115 (a)) and D-585 (PQ-110 (a)) decided them. (6) "PQ-113 open": answered by D-544 before draft 2. The rest (USB, isolators, CAN, UART, RailSync, the other proposals) agrees with the audit and later records. | A.4.1, D.1.2, E.1.4, Appendix 4 |
| review/physical-audit/mega-node-pinmap.svg | fig/cited/mega-node-pinmap.svg | **OUT OF DATE** | (1) D30 and D31 "reed to 0 V": D-567 JQ-4 (a) makes the point contacts microswitches (the pins stay normal and reverse contact, system-review.md:1949-1950). (2) D20 SDA and D21 SCL shown free: D-555 (Q-166 PQ-119 (c)) puts a real-time clock module on each node to switch its street lamps, on the Mega's I2C pins (system-review.md:1893); module, address and setting method UNVERIFIED. (3) Item J's later pin table (system-review.md:1926-1968) adds actions not on the figure: about 1 kohm series and a clamp on D30 (J-40), D31 separated from the route relay gate (J-22, PA-19). (4) D-585 (PQ-110 (a)) chooses the HSU readers; the figure still draws the SPI option on D22 to D24 beside them. (5) D-579 (JQ-2 (a)) switches the servo supply per move; the switching part and its pin are not on the figure (UNVERIFIED). (6) It draws four node id straps on A8 to A11 (P5-106); D.2.5 sizes six (64 ids), and which of the pins it shows free (A3 to A7, A12 to A15) take the other two is UNVERIFIED against the pin budget until the pin map is redrawn (D-527). | A.4.1, D.2.5, D.3.3, D.3.5, E.1.3, Appendix 4 |
| review/physical-audit/csb1-pins.svg | fig/cited/csb1-pins.svg | **OUT OF DATE** (in part, on D-587) | Board and header facts from DCC-EX/EX-CSB1 KiCad 1551b3c and CommandStation-EX v5.6.6; radios off by config agrees with D-553 (1). It shows test-oval use (command station J101 B2 MAIN, J103 PROG; booster A1, A2; RailSync from B2). Out of date: route c on IO16 and IO17 is drawn as a proposal; D-587 (23:06 UTC (16:06 Vancouver, UTC-7)) chose PQ-103 (A), no route c for now; it may be studied again once the CSB1 schematic of the board in hand and the RailSync choice (Q-183) settle whether GPIO 16 and 17 are free. The district detector inputs drawn as proposals stay proposals (D-589, PQ-116 (a)). Step 4's full-size proposal differs: CS A RailSync feed only, CS B PD-2 in MAIN_AUTO for the reversing section (PQ-401; Q-194 waits for this report, D-577). District names as in isolation-domains.svg (D-567 JQ-8 (a), D-589). | A.4.1, D.3.3, D.3.5, E.1.1, Appendix 4 |
| review/phase5-steps-3-5/step4-phase1-wiring.svg | fig/cited/step4-phase1-wiring.svg | CURRENT | Written 20:34 UTC (13:34 Vancouver, UTC-7), after D-566 and D-567, before D-568. Draws T-W and T-S as turnouts with the later route stopped and labels it "Q-190 open; Ron's advice", which agrees with D-568. Radios off (D-553), reversing section gaps G1 and G2 (D-554; G1 position UNVERIFIED, U-422). It puts the turnout nodes on booster outputs, which departs from D-567 JQ-8 (a); the report already states this departure (rev2/parts/A.md:634, A.md:712, C.md:367). JQ-1 (D-579), PQ-406 (D-582) and JQ-14 (D-584) are still open, as drawn. | A.5.3 |
| review/phase5-steps-3-5/step4-districts-and-buses.svg | fig/cited/step4-districts-and-buses.svg | CURRENT | Route revision 2 at the 14-turnout build-out (D-554); feeders "20 AWG or heavier, D-566"; phase 1 "6 or 8 turnouts (Q-190)" (agrees with D-568); booster 2 and a spare booster for D-501 growth "not counted". "All 14 turnouts on booster outputs ... (J-7; Q-188)": Q-188 was answered (D-567) and JQ-8 (a) puts turnout blocks on the main district; the departure is stated in the report (A.md:634, A.md:712, C.md:367). PQ-401 to PQ-406 shown as proposals; they wait for this report (Q-194, D-577; Q-195 PQ-402 and PQ-406, D-582). PQ-407 (b) moves the test oval's boards to phase 1 (D-582), which agrees with the 2 CSB1 drawn for phase 1. Run lengths wait on joe-braun-FLOW's site measurements (D-600). | A.5.4, D.2.3, D.3.3, E.1.1 |
| review/phase5-steps-3-5/step5-kitt-link-roles.svg | fig/cited/step5-kitt-link-roles.svg | **OUT OF DATE** (in part) | Drawn from main 8f52c19. Since then #92 (01e24ed, D-570), #93 (c5683a6, D-575; the Cirkitt Designer LIVE panel, read only, which shows track current and health from KITT LINK's link data, review/pr93-245-review-2026-12-22.md:59) and the Cirkitt PRs up to #247 (2c4fc6d, D-610) merged. Out of date: (1) the Cirkitt tab is "Shown only with --cirkitt-preview, in any mode", with the D-217 developer gate not built: C49 (#252, merged as c9b945f, D-604) shows it only in developer mode, and the flag is accepted and ignored; (2) the Cirkitt Designer box shows neither the DCC packets on the scope (#92) nor the LIVE panel (#93); (3) D-574 decided PQ-501 (a) (e-stop states on KITT LINK, indication only), not built, so "KITT LINK sees none of these states today" still holds, but the figure does not show it as decided; (4) "Not built; booster districts open (P5-110, Q-164)": Q-164 is answered (D-589, PQ-104 (b)), and the restore is still not built. | B.3, E.1.6 |
| review/phase5-steps-3-5/step5-operator-day.svg | fig/cited/step5-operator-day.svg | **OUT OF DATE** (on D-574 and D-580) | (1) Step 6b gives "KITT LINK: nothing about the e-stop itself (P5-504, PQ-501)" as open; D-574 decided PQ-501 (a) (indication only, station states from each Rev H J6 over J5, status contacts on the master stop and the track power stop, never a stop path through the Pi, D-509). Not built, so the state on main is unchanged; the figure's "decided, not built" category now applies. (2) Step 4, "Full layout: who watches the train (PQ-502)", is drawn open; D-580 answered Q-196 with one person for any testing, against Ron's advice; whether it also covers supervised delivery runs is to confirm. Step 5 "Person types TAKEN at the pickup (D-511)" agrees with D-574 PQ-306 (a). | E.1.6 |

## Appendix 1. Component register (from A.4.3)

This appendix holds the full component register summarised in A.4.3. Status words are defined in A.4.2; the items with status NOT DEFINED are listed in one place in A.4.5.

One row per component or design item shown in Figure A1, grouped as in Figure A1. The basis column gives the decision, finding or card the status rests on; the last column gives what is still open.

**Command and track power**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-01 | EX-CSB1 command station | DECIDED | D-384, D-402, D-440; P-10 | Arrival of the replacement boards not recorded in the sources read (UNVERIFIED); KITT build flashed later (D-553 (2)). The test oval's boards move to phase 1 after the oval's tests pass; bench tests that need them (for example the D-216 watchdog test, P5-110) come first or need a bench board (D-582, PQ-407 (b)) |
| SA-02 | EX-CSB1 booster 1 | DECIDED | D-440; P-11 | No KITT booster script; trip not latched, reported or restored (P5-110); the restore is set at the booster's own reset button (D-589, PQ-104 (b); SA-07). Expansion: two districts per board at MAX_CURRENT 2250 mA or less per output (PA-2); every booster district added for growth inherits P5-110 until it is fixed (C.3.4) |
| SA-03 | Booster scheme at full size | PROPOSED | P5-406, P5-407; PQ-402 on Q-195 (waits for this report, D-582) | CSB1 boosters, 8874 shields or a commercial booster. Expansion: phase 1 uses all four outputs of two CSB1 and full build-out all six of three; D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); a booster above 5 A halves the BD20 turns (P5-407); moving the test oval's boards to phase 1 (D-582, PQ-407 (b)) leaves fewer spare boards for growth. A.5.7 |
| SA-04 | CSB1 DC supplies (floating) | NOT DEFINED | P-13; P5-19; PA-2 | Model, voltage (14 to 16 V advised) and rating not chosen |
| SA-05 | RailSync source output | PROPOSED | D-412; PQ-111 on Q-164 (waits for this report, D-589); PAQ-2 on Q-183 | Dedicated output or shared with PD-1 |
| SA-06 | Reversing method, wellness route | PROPOSED | D-554; P5-401, P5-402; PQ-401 on Q-194 (waits for this report, D-577) | MAIN_AUTO output, BOOST_AUTO, or a separate board; bench gate. Expansion: under PQ-401 (a) both command station outputs are in use (A RailSync, B PD-2), so the programming track needs a changeover (P5-413) and a second reversing section would need a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED) |
| SA-07 | Booster trip latch and restore | NOT DEFINED | D-441; P5-110; D-589 (Q-164 PQ-104 (b)) | Nothing latches or reports a booster trip yet. Method chosen, design not: a person restores a booster district at the booster's own reset button, every loco e-stopped first, with the booster script holding its outputs off until then; if a bench check does not show that hold, the restore is from the command station, PQ-104 (a) (D-589). Not built: no booster script exists (SA-85), so the item stays NOT DEFINED (A.4.2) |
| SA-08 | District presence detectors (CSB1 side) | NOT DEFINED | D-440; P-14; P5-32 | 6N137 per district required; no 5 V source; not on any BOM. They count a district live only on valid decoded DCC packets (D-589, PQ-116 (a)); block occupancy uses no CSB1 input (D-587) |
| SA-09 | PROG changeover switch | NOT DEFINED | P5-413; U-417 | Part, DC rating, break-before-make |
| SA-10 | District buses PD-1 to PD-5 | PROPOSED | Step 4 (system-review.md:3086) | 14 AWG unbranched runs; rail resistance UNVERIFIED; run lengths wait on joe-braun-FLOW's site measurements (D-600). Expansion: runs of 12 to 31 m leave a wide coin-test margin, and a 41 m single run (0.68 ohm) still passes at 4.5 A (system-review.md:3104); each added district is one more unbranched run with its taps at the far end (P5-403) |
| SA-11 | Feeders 20 AWG or heavier | DECIDED | D-566 (20 AWG accepted where the check shows WARN, against Ron's advice of 18 AWG) | Real rating from the maker's datasheet (UNVERIFIED) |
| SA-12 | Track: code 100, 22 in radius, SL-E88/89 | DECIDED | D-541 (1), (4), (5); J-39 | Track brand not recorded; expansion gaps (U-424) |
| SA-95 | Track terminal blocks at each CSB1 output | PROPOSED | PA-23; step 4 (TB-1 to TB-3 in phase 1) | CSB1 terminals take 16 to 28 AWG; 14 AWG bus lands on a terminal block. Expansion: TB-1 to TB-5 at full build-out, one per district output (system-review.md:3236); each added district adds one, in the enclosure |
| SA-96 | Insulated gaps; G1 and G2 positions | PROPOSED | D-214 (double gaps at block boundaries); U-422 | G1 does not fit south of the north duct band on the layout study's Figure 8, review/full-size-layout-study/fig8-combined.svg (UNVERIFIED) |

**Turnout nodes and other node boards**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-13 | Mega 2560 + KS0006, test oval | DECIDED | D-408 (working assumption) | KS0002 regulator and switch-over UNVERIFIED |
| SA-14 | Full-size board: Mega or Nano, per turnout or pair | PROPOSED | D-539; Q-183 (PAQ-4); JQ-17, JQ-18 | Owner choice after this report. The test oval's boards move to phase 1 after the oval's tests pass (D-582, PQ-407 (b)). Expansion: the Mega leaves 15 to 19 pins spare per node; the Nano R4 leaves none; a per-turnout controller adds turnouts one box at a time (E.1.3) |
| SA-15 | CAN interface MCP2515, ISO1042, R1SX | DECIDED | D-397, D-408; P-17 to P-19 | RESET RC and isolated-side preload (J-21); isolated supply choice JQ-16, cable pinout JQ-14 and link spec JQ-15 wait for this report (D-584; Ron: (a) on each, R1SX with preload for JQ-16). Expansion: the chain allows 300 m less 6 m per node; about 64 to 71 m is installed for 17 to 22 nodes at full build-out against 168 to 198 m allowed (system-review.md:3206; P5-410). Node ids: six straps, 64 ids, for 17 to 22 nodes plus growth (D.2.5); the six Mega pins are UNVERIFIED against the node pin budget (D-527) |
| SA-16 | CAN gateway SH-C30G, listen-only | DECIDED | D-400; P-6 | USB current and isolation rating not published |
| SA-17 | DCC tap 6N137 from own district | DECIDED | D-412; P-24 | Pull-up value not drawn (P-24). A district counts live only on valid decoded DCC packets (D-589, PQ-116 (a)); district gaps are placed so that no signal head leads across a district boundary, and a layout where that cannot be done comes back as a new card (D-581, PQ-120 (b)) |
| SA-18 | Node 12 V supply | PROPOSED | J-10; Q-187 (JQ-1, open, D-579); PQ-406 on Q-195 (waits for this report, D-582) | GST60A12 count and where the supplies sit. Expansion: two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m; 7 supplies (8 to 9 with hut fans) at full build-out (P5-409); each added supply adds GFCI leakage (P5-415) |
| SA-19 | Servo supply and keep-alive switch | NOT DEFINED | PA-3; J-1, J-5; D-579 (Q-187 JQ-2 (a)) | Method chosen: the Peco over-centre spring holds the blades; the servo is powered only during a move, so the firmware and node wiring switch its supply per move (D-579). 2N7000 cannot switch the servo; no servo regulator or switching part chosen; part and pin UNVERIFIED (D-527), so the item stays NOT DEFINED (A.4.2) |
| SA-20 | Brown-out protection | NOT DEFINED | J-2; JQ-3 on Q-187 (open, D-579) | Method not chosen |
| SA-21 | Point contacts: microswitches | DECIDED | D-395; D-567 (JQ-4 (a)) | Part number and mounting detail |
| SA-22 | Frog relays G2R-1-E | PROPOSED | D-541 (7); J-38; Q-178 part 7 | Contact rating against a 6 to 10 A short |
| SA-23 | IR foul sensors TSSP4038, TSAL6200 | DECIDED | D-416; P-22, P-23; D-585 (PQ-108 (a)) | Per-beam drive chosen: three enables, one emitter per slot (D-585); gate part not chosen (P5-113) |
| SA-24 | Lamp drivers TBD62083APG | DECIDED | D-408; P-28 (MAX7219 evaluated, item K) | Pin data from search only (UNVERIFIED); KQ-1 waits for this report (D-585; Ron: (a), keep the TBD62083APG). The keep-alive-switched lamp rail with the inputs pulled down meets D-397 addition 2 once the datasheet confirms the pull-downs (D-585, PQ-121 (a); UNVERIFIED). Aspects: T-cror-signals (D-611) |
| SA-25 | Real-time clock for street lamps | DECIDED | D-555 | Module, address and setting method UNVERIFIED |
| SA-26 | Huts, one per node | DECIDED | D-250, D-246 | Bought after all phases; fit of the item J node UNVERIFIED (P5-412) |
| SA-27 | Monitor nodes M-PD2, M-PD1 | PROPOSED | P5-403; PQ-403 on Q-194 (waits for this report, D-577) | Prove the reversing district (and PD-1 with 6 turnouts) live. Expansion: every district added without a turnout node needs its own monitor node, one more CAN node and about 5.2 W (E.1.1, PQ-403) |
| SA-93 | Hut 0 Mega (test oval only) | DECIDED | D-408, D-248 | Stays on USB to the Pi behind its D-327 isolator; supply choice decides the isolator load (PA-43) |
| SA-94 | CAN terminators, 120 ohm, two ends only | DECIDED | D-397 (3) | Gateway terminator switching not described by the maker (PA-44). Expansion: the E1 end is fixed; the chain is extended only at its far end and the far terminator moves to the new last node at each stage (P5-410) |

**Detection and RFID**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-28 | NCE BD20, one per block | DECIDED | D-213; P-25 | 10 in phase 1, 20 at full build-out. Expansion: 4 turns only on outputs of 5 A or less; 2 turns above 5 A miss a single resistor-wheelset car (P5-407), so added districts stay on 5 A outputs |
| SA-29 | Which board reads each BD20 | DECIDED | D-541 (6); D-587 (Q-163 PQ-115 (a)) | The turnout Megas read the BD20s and report on CAN; the Pi sets an expiring "block clear" latch per block on the CSB1, and with the Pi offline every block counts occupied (D-587). This report reads it as the answer to the question D-541 (6) deferred; the card part, Q-178 part 6, stays open until the owner answers it (E.1.2). Blocks with no turnout node at full size are not covered by D-587 (monitor node, SA-27) |
| SA-30 | PN532 V3 readers, 13.56 MHz | DECIDED | D-409, D-446; D-547 (bench lot first); D-584 (JQ-11 (a)) | Clone boards against the Elechouse V3 (UNVERIFIED). The bench lot is widened by one pack of anti-metal tags, with tests at real car height, with and without the car weight, and on a die-cast loco; the pack's price is shown to the owner before any order (D-584; D-246, D-547) |
| SA-31 | Reader wiring on the oval nodes | DECIDED | D-585 (Q-165 PQ-110 (a)); D-584 (Q-189 JQ-12 (b), JQ-13 (a)); JQ-9 (the same question as PQ-110) | HSU on Serial1 to Serial3, off the MCP2515's SPI bus (D-585); those pins must be free on the node pin map (UNVERIFIED until it is redrawn); pull-ups, reach about 1 m (UNVERIFIED). Reader fields alternate until the bench lot measures interference (JQ-13 (a)). Curve blocks get a longer pairing window for direction, against Ron's advice; its length and a rule for ambiguous pairs come from the bench lot, and a curve-block direction never overrides the straight-block pairs (JQ-12 (b), D-584). Expansion: HSU caps each Mega at three readers (every spare UART used), so more readers mean more nodes (D.2.6) |
| SA-32 | Full-size readers and reader nodes | NOT DEFINED | PQ-112 on Q-167 (D-547); JQ-10 | Count 5 to 20 in phase 1; board and position. Expansion: 10 to 40 readers at full build-out (system-review.md:3042); reader nodes grow at the chain's far end, 6 m of CAN allowance each (D.2.6; P5-410) |
| SA-33 | Stop-spot beams via a siding node | DECIDED | D-517 DR3 (a); D-416 | Siding node not designed |
| SA-34 | Stop-beam path to a CSB1 input | NOT DEFINED | P5-301; BC-301; PQ-305 on Q-193 (waits for this report, D-583) | 6 to 8 inputs against about 5 free pins; no isolation. The count of about 5 assumed route c's two pins; with no route c and no BD20 on CSB1 inputs (D-587) it is about 7 (computed from the UNVERIFIED count of about ten, U-301). Expansion: the CSB1 header pins do not grow with the layout; relay cut-outs or an expander on an isolated input board take added inputs (D.2.8; U-302 UNVERIFIED) |
| SA-35 | Block lights 2 to 4 data at full size | NOT DEFINED | P5-420; PQ-408 on Q-195 (waits for this report, D-582) | Pi cannot send on the CAN chain (D-400 (2)). Expansion: under PQ-408 (a) DCC traffic for more than 20 blocks is not computed (UNVERIFIED); the address plan should reserve addresses for added blocks (D.2.9) |
| SA-36 | Car-present check at the elevator top | NOT DEFINED | P5-302; BC-304; D-583 (Q-193 PQ-303 (a)) | Input only with the JP3 change or another board. D-583 requires a hardwired check that the car or cart is in place (not a Pi check alone) and a catch under every transfer point; sensor, hardwired path and catch not chosen, UNVERIFIED (D-527; BC-301 to BC-310), so the item stays NOT DEFINED (A.4.2) |

**Stations and machines**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-37 | BOS-1 perfboard station | DECIDED | D-311; PR #189; P-41 | Not tested with the Pi; no Pi-side owner |
| SA-38 | BOS-1 board v1 (design approved, D-311) | NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED |
| SA-39 | Fridge and can release (Rev H board 2) | DECIDED | D-437; D-377 | Detailed design approved; fridge unit, relay box, refrigerant open (P-44, PA-12, PA-37) |
| SA-40 | Beer elevator (Rev H board 1) | DECIDED | D-333, D-530; P-43 | Firmware stops on link loss not written (P5-13, P5-102) |
| SA-41 | Rev H J5 and J3 share one connector part | PROPOSED | PA-6; PAQ-7 on Q-180 (D-551) | Production state not confirmed by riley316 |
| SA-42 | Glacier Station unloader | DECIDED | D-426, D-480, D-511; P-45 | Passive opening mechanism (D-540) not designed |
| SA-43 | Glacier Station second board | NOT DEFINED | PA-28; BC-310; P5-309 | 8 inputs needed on a 5-input board; tower holds one. Expansion: with this board the chain uses 7 of the 10 Rev H boards approved (BC-310; D-530, order not confirmed by riley316), leaving 3 (computed) for added stations, lifts or hatches; each added board needs a hub port, a J5 adapter, its own 24 V and e-stop contacts (BC-310) |
| SA-44 | Wall lift and pickup (Rev H board 4) | DECIDED | D-426, D-427, D-524; P-46 | Not integrated until fully tested |
| SA-45 | Wall lift hold and hand-clear sensor | NOT DEFINED | P5-303; D-583 (Q-193 PQ-304 (a)); I-15 | Brake or self-locking stage; S6 fails clear. D-583: the wall lift follows D-482's detect-and-release rule, with a hold that cannot trap a hand (no-trap guard, liftable counterweight or a release path); hold and sensor not chosen, UNVERIFIED (D-527), so the item stays NOT DEFINED (A.4.2) |
| SA-46 | Wellness room hatches 1 and 2 | NOT DEFINED | D-502 (R-wall-hatch); P-47 | Command path, power-loss state, board. Hatch positions and headroom wait on joe-braun-FLOW's site measurements (D-600); D-536 |
| SA-47 | Loading cut-out relay and its drive (D-506) | NOT DEFINED | D-506; P-48, L-67, L-94, PA-8; BC-306 | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) |
| SA-48 | Unloading siding cut-out | PROPOSED | PQ-301 on Q-193 (waits for this report, D-583); BC-307 | Plates contact, pickup key switch, ES2 contact in series |
| SA-49 | Can retention on the car | NOT DEFINED | P5-302; D-583 | Not designed; D-583 (PQ-303 (a)) adds a catch under every transfer point (UNVERIFIED, D-527) |
| SA-50 | L22 derailment catch | NOT DEFINED | D-531, D-532; study rule L22 | Required over desks, kitchen island, lounge, pool table; design open; positions wait on joe-braun-FLOW's site measurements (D-600) |
| SA-51 | Beer train loco 6313 | DECIDED | D-517 (DR9: 3176 not yet) | Train length not recorded (P5-404) |
| SA-97 | Cable route into the wellness room | NOT DEFINED | PA-38; PAQ-8 on Q-184 | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) |

**Pi and its links**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-52 | Raspberry Pi 5 16 GB, M.2 HAT+, 27 W | DECIDED | D-401; P-1 to P-3 | Total 5 A sum with the reused SSD UNVERIFIED |
| SA-53 | USB isolators, four | DECIDED | D-327, D-400 (3), D-503, D-520; P-4 | Not procured; records name the wrong chip (PA-14). Expansion: each BOS unit added on USB needs its own isolator (D-503; D.2.7) |
| SA-54 | Self-powered hub H1, 7 ports or more | PROPOSED | PA-15; L-5 | Model not chosen. Expansion: 9 to 12 USB devices for four Pi ports (PA-15); H1 takes 7 to 10 devices with 7 Rev H boards (U-318), so the port count chosen sets how many stations can be added on USB (D.2.7) |
| SA-55 | USB-to-serial adapters, FTDI or CP2102N | DECIDED | D-545; P-7 | Model not chosen; J5 and BOS-1 wired differently |
| SA-56 | Full-size machine links (H2 or station bus) | NOT DEFINED | PA-16; PAQ-6 on Q-184 | Stations 7.7 to 10.9 m from E1 (layout study; waits on joe-braun-FLOW's site measurements (D-600)). Expansion: one passive USB segment is about 5 m (U-18); the station bus (PAQ-6 (c)) has room for more stations and BOS units on one cable (D.2.7) |
| SA-57 | BOS-1 by CAN or Cat cable | NOT DEFINED | D-501 (3); PQ-114 (after Phase 5) | Station bus not chosen. Expansion: the layout study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761) |
| SA-58 | Network: Wi-Fi client, no SSH, firewall | DECIDED | D-544; D-553 (3), (4) | Firewall rules to be written; no remote viewing (D-553 (3)); no service on the Pi accepts network connections (D-553 (4), Ron's reading, to confirm) |
| SA-59 | Keyboard wired, Bluetooth off | PROPOSED | PQ-118 on Q-162 (D-544); D-574 (PQ-306 (a)) | Owner choice after this report. At full size the Pi keyboard, placed within sight of the pickup, confirms unloading (TAKEN), against Ron's advice of a wired CONFIRM button (D-574); its USB cable run is UNVERIFIED (D-527: within USB limits or a powered extension, no wireless keyboard) and waits on joe-braun-FLOW's site measurements (D-600) |
| SA-60 | Link spec per machine and BOS-1 | NOT DEFINED | D-545 (2) requires them | None written |
| SA-61 | Camera stream from the train | NOT DEFINED | P5-111 | Implies a radio link; no decision covers it |

**Enclosures**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-62 | Control enclosure contents | PROPOSED | Step 4 proposal (system-review.md:3236); FSL section 10 | Not put to the owner; layout inside the box not drawn. Expansion: at full build-out it holds three CSB1 with supplies, terminal blocks TB-1 to TB-5, possibly 7 to 9 node supplies and a UPS; heat, ventilation and front access are open (system-review.md:3236); spare space for added boosters, supplies and isolators is not sized (C.3.3; E.1.5, UNVERIFIED) |
| SA-63 | Enclosure position E1, E2 or E3 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report; positions wait on joe-braun-FLOW's site measurements (D-600). Expansion: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7) |
| SA-64 | KITT LINK screen position T1 to T4 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-65 | Enclosure heat and ventilation | NOT DEFINED | FSL:393-394; FS:663-664 | Not designed |
| SA-66 | Test oval track boxes | DECIDED | D-456 | One box beside each turnout |

**Power supplies**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-67 | Rev H 24 V supplies, one per board | NOT DEFINED | P-37; D-426, D-427 | Rating follows the motor current, not chosen |
| SA-68 | BOS-1 5 V supply | NOT DEFINED | P-41 | Model not recorded |
| SA-69 | GFCI devices and arrangement | PROPOSED | D-451; L7; Q-129 | Count and type open (owner flexible on the count, D-522). Expansion: 7 to 9 GST supplies alone may leak about 2.6 to 3.4 mA against a Class A trip of about 4 to 6 mA (P5-415, UNVERIFIED); the leakage register sets when a further device is needed (C.3.5) |
| SA-70 | Switched power bar | NOT DEFINED | P-52 | Not chosen |
| SA-71 | Receptacles at enclosure and stations | NOT DEFINED | P5-415, P5-419; D-542 | From the panel schedule and the electrician. Expansion: the study advises a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); D-542 keeps receptacle changes out of the fit-out for now |
| SA-72 | UPS for the Pi (optional) | NOT DEFINED | FSL:353-354 | Not chosen |
| SA-98 | Fridge 120 V relay box | NOT DEFINED | P-44; PA-37; Q-129 | Not chosen; GFCI and outlet open |

**E-stops and stops**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-73 | Station e-stops ES1 to ES5 (ES6, ES7) | DECIDED | D-509, D-518; study 6.6 | Heads and contacts not chosen. KITT LINK is to show station e-stop states from each Rev H's J6 over J5, indication only (D-574, PQ-501 (a)); not built. Expansion: the loop is about 30 m in phase 1 and about 56 m at full build-out (system-review.md:3215; L-93); a longer route needs more route e-stops within reach (L5; B.9) |
| SA-74 | Master e-stop | DECIDED | D-509 | Drops track and station power. A status contact is to show its state on KITT LINK, indication only (D-574, PQ-501 (a); parts UNVERIFIED, HW-6); not built |
| SA-75 | Master stop latch method | NOT DEFINED | PA-1; PAQ-1 on Q-181 | Does not latch as drawn. Expansion: one DC contact per CSB1 J201 lead, two in phase 1 and three at full build-out (P5-414); a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| SA-76 | E-stop loop and station relays | PROPOSED | PA-30; L-93 | One relay per station, contacts into J2 and J6. Expansion: the loop is about 30 m in phase 1 and about 56 m of cable (112 m of conductor) at full build-out (system-review.md:3215; L-93); each added station adds a relay and its loop contacts (PA-30) |
| SA-77 | Master stop and the 12 V node supplies | PROPOSED | PQ-404 on Q-194 (waits for this report, D-577) | Nodes stay powered, or drop with the stop. Expansion: under (b) the master needs one more contact per added supply; under (a) growth adds nothing to the master (C.3.6) |
| SA-78 | Latching track power stop | NOT DEFINED | D-441; PA-1, P5-2 | Decided; design open. A status contact is to show its state on KITT LINK, indication only (D-574, PQ-501 (a); parts UNVERIFIED, HW-6); not built |
| SA-79 | Pi-alive expiry in EX-RAIL | DECIDED | D-441 | Not built |
| SA-80 | Passive safe state rule | DECIDED | D-540 | Proven with power removed before any motor run |
| SA-81 | Brake, spring or counterweight per machine | NOT DEFINED | D-540; PA-4 | Only riley316's plate study exists |
| SA-82 | Welded-contact detection on relays | NOT DEFINED | BC-306, BC-307; U-308 | Force-guided relay or read-back; UNVERIFIED |

**Software (state on main 01e24ed)**

SA-83 and SA-84 are brought to main at 2c4fc6d (the merges in D-575 to D-610). The other rows were read at 01e24ed; those merges change only Cirkitt files, KITT LINK's admin, monitor and System modules, table_routing.py, docs, wiring data and the ex-csb1.toml part file (git diff 01e24ed 2c4fc6d), none of the files those rows rest on.

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-83 | KITT LINK viewer and front desk | DECIDED | system-review.md:3646; U-12; D-574 | Nine Phase 2 safety fixes not on main (P5-503); D-574 (PQ-503 (a)) requires them, with the link registry, the latch display and the core Alarms tab, before the test oval's first live run. E-stop states as indication only (D-574, PQ-501 (a)): not built. On main at 2c4fc6d the System page's track:main text shows a stale current as current, and link_system.py:356, :403 (:350, :397 at 01e24ed) read a negative age as OK (review/pr93-245-review-2026-12-22.md:53; follow-up item, handoff/ron.md:128). Expansion: it knows two links today (system-review.md:3638); B.9 (PQ-503) asks for a link registry read from data, so added stations and BOS units need a data change, not a code change |
| SA-84 | Cirkitt design and check tool | DECIDED | D-537; system-review.md:3759; D-575 to D-610 | Reads the pre-fault model, so it cannot check the decided test oval (P5-511); the merged checks do not change that, which needs the test-oval wiring data (system-review.md:3820). The D-527 checks (connectors, logic levels, isolation ratings, port budgets, bus lengths) are not built; #251 adds the first isolation-domain rule, the Pi USB ground (P5-512). Merged on main, each at the head the owner approved unless stated: #245 (data) as 2fb7d2f and #93 (LIVE panel, read only) as c5683a6 (D-575); #243 (S60, D-267: a wire to a Pi pin other than USB) as 15ae192 and #242 (S58, DCC checks over the whole feeder path) as d8878c8 (D-591); #248 (C45, a pull-up must return to a supply) as 67f646f (D-595); #251 (D-267: a device on a Pi USB path shares the Pi ground) as e0513c0 and #244 (S59, per-wire checks; mains wires NOT CHECKED) as 7ee8490 (D-597); #250 (S61, check thresholds as settings with D-578's loose-side hard limits) as d1eee08 (D-603); #252 (C49, the Cirkitt tab only in developer mode) as c9b945f (D-604); #246 (C46, chained bridges; approved by Ron under D-605) as c9923e6 (D-607); #247 (C52, solver start argument) as 2c4fc6d (D-610). #249 (C48) is rebuilt as a new PR from main (D-607). Open under D-612: the mains identification and ERC voltage-domain follow-ups, the C48 rebuild, the #94 Test panel rework, the #96, #98 and #120 salvage in two PRs and the Windows encoding fix for two link_admin tests; #127 and #97 stay as D-537 set them (A.4.4) |
| SA-85 | EX-RAIL leg routes and booster script | NOT DEFINED | BDR:144-151; P5-110; D-587, D-589 | Not written. The booster script holds its outputs off after a trip until the booster's reset (D-589, PQ-104 (b)); on a dead district every loco is e-stopped and that output powered off (D-589, PQ-117 (b)); the Pi sets "lined" with the D-400 expiry and runs through turnouts stay supervised (D-587, PQ-103 (A)) |
| SA-86 | Dispatcher (dry run only) | DECIDED | docs/dispatch-design.md:3 | Not armed |
| SA-87 | Run service | PROPOSED | BDR:150 (#196, D-455) | Designed in BDR; not built |
| SA-88 | Pi owners for station and BOS-1 links | NOT DEFINED | P5-102; D-545 | None exist |
| SA-89 | Turnout node firmware | NOT DEFINED | item J; D-395, D-409 | None on main. It switches the servo supply per move (D-579) and reports the BD20s on CAN (D-587); signal aspects come from T-cror-signals (D-611). Expansion: J-6's four straps on A8 to A11 give 16 ids if binary-coded, fewer than 17 to 22 nodes (computed; encoding not stated, UNVERIFIED); the link spec reserves six straps, 64 ids, for the full count plus growth (D.2.5), the six pins UNVERIFIED against the node pin budget until the node pin map is drawn (D-527) |
| SA-90 | Elevator (Rev G) and BOS-1 firmware (PR #189) | PROPOSED | PR #189 head 681375a | Open PR at 681375a; the elevator firmware is written for Rev G and no Rev H firmware exists; it homes at power-up (PA-5) and can be built with the local STOP ignored (P5-304) |
| SA-91 | Fridge, unloader, wall lift firmware | NOT DEFINED | P5-42 | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe |
| SA-92 | Occupancy engine as its own service | PROPOSED | P5-107, P5-509 | Runs inside the viewer today |
| SA-99 | Web ordering app | NOT DEFINED | D-501 (1) (later) | Not designed; must meet D-553 (4): no service on the Pi accepts network connections |
| SA-100 | Supervised lap and drive (port owners) | DECIDED | D-317, D-323, D-302, D-481 | Code on main; no lap or drive until the B5 and B6 shorts are fixed and the lap gates are met. D-580: one person for any testing, against Ron's advice of an operator and an escort; whether it also covers supervised delivery runs is to confirm, and the rule in CLAUDE.md changes only by a wording PR the owner approves at its head |
| SA-101 | Hut 0 Mega firmware (kitt_mega) | DECIDED | D-248, D-429 | Code on main; flashing needs the owner's yes and a saved backup (D-248) |
| SA-102 | Programming track reader (prog_reader) | DECIDED | D-432, D-472 | Code on main; leaves the port alone while a supervised drive runs (D-472) |

## Appendix 2. Every link and power path, with its verdict (from D.3.4)

This appendix holds the full link and power path table summarised in D.3.4. The method and the counts are in D.3.2 and D.3.3; what must be checked on parts before any purchase is in D.3.5; the parts themselves are in Appendix 4.

The table below lists all 123 audit rows by group, with the verdict after the adversarial checks and the change the audit names. For rows that are not possible or UNVERIFIED, the audit's reason is added. Each group header gives the source lines, where the full row (medium, reason and sources) can be checked. After each group, a "Growth ceilings (D-569)" note names the verdicts in it that limit growth beyond the 14-turnout build-out of D-554; D.3.6 item 4 summarises them.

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
| L-20 | Full-size Pi to stations and hatches: Pi in the print area to loading (9.4 m), unloading (10.9 m), hatch 1 (8.6 m), hatch 2 (7.7 m) by track route | possible with a stated change | Adapters at the boards, station hub H2 fed through an active repeater; or move the enclosure; or a station bus (D-501, D-503): owner question PAQ-6. Distances wait on joe-braun-FLOW's site measurements (D-600) |

**Growth ceilings in this group (D-569).** The Pi's four USB-A ports are all used (L-2 to L-5; P-1) and no Pi port is left (L-14), so every added USB device (a J5 adapter, a BOS isolator, a light controller) takes a port on hub H1 or a station hub. H1 needs 7 or more ports, 9 with hatch boards (L-5); the five-tier limit, with each isolator counting as a tier, is UNVERIFIED (U-18). The Pi's own USB and FAN budget is 1.6 A on a 5 A supply (L-7), so added isolators go on the self-powered hub, whose supply must be sized for them (U-318). Beyond about 5 m (L-20) the station bus (D.2.7 (c)) is the path with room for more stations.

**Command station and booster** (L-21 to L-37, 17 rows; system-review.md:1450-1466)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-21 | Command station supply via master e-stop: Floating supply to relay contact to J201 | possible with a stated change | MAX_CURRENT set; supply 24 V or less; latching relay with manual reset; VBUS-open lead (L-2); firmware change (PA-1) |
| L-22 | Booster supply, A1 and A2: Floating supply to relay contact to booster J201 | possible with a stated change | Booster config.h with MAX_CURRENT 2250 mA or less, BOOSTER_INPUT 32, Wi-Fi off |
| L-23 | CSB1 outputs to district buses: J101, J103 (16 to 28 AWG) to 14 AWG bus | possible with a stated change | 16 or 18 AWG pigtail to a terminal block in the enclosure |
| L-24 | PROG output: Command station J103 (or J101) to programming track | possible | none |
| L-25 | RailSync from B2 to booster: Command station B2 terminal to booster J110 (R115 1 k, TLP2361, D106) | possible with a stated change | External series resistor at J110, about 1.8 k 0.25 W at 15 V (about 4.8 mA, computed); record which wire goes to pin 1 and 2; D-412 phase check; PQ-111 (waits for this report, D-589) |
| L-26 | 8874 stacked on command station (logic): CSB1 J107, J108, J112, J113 to 8874 | possible | Check plug clearance over J110, J111, J201 with stacking headers |
| L-27 | 8874 motor supply: Third supply to 8874 J201 | possible with a stated change | Floating supply, 26 V or less (J110 limit), dropped by the master; confirm board revision |
| L-28 | 8874 track C to booster J110: Shield J101 to booster J110 | possible with a stated change | As L-25 for the resistor; track C fixed as MAIN |
| L-29 | Route c on Serial2, no shield: Adapter UART to CSB1 IO16 (J107 pin 7) and IO17 (J112 pin 6) plus GND | possible with a stated change | Translation both ways for a 5 V adapter; CSB1 build with the Serial2 command port; retained connector. Not used for now (D-587, PQ-103 (A)); may be studied again (Q-183) |
| L-30 | Route c on Serial2 with the 8874: Adapter to CSB1 with shield | **not possible** | Owner picks: PAQ-2. Reason: IO16 is track D power pin, IO17 its fault pin; shield alternates land on D5 (no ESP32 net) or D1 (the Pi link) (CS MotorDrivers.h:114-118; MS JP103, JP106) |
| L-31 | Route c over Wi-Fi: ESP32 adapter to CSB1 | **not possible** | Not advised. Reason: KITT CSB1 config turns Wi-Fi off; wireless on a safety path (main myConfig.h:20-21; D-344) |
| L-32 | Route c adapter to the CAN chain: Adapter to Cat5e chain | possible | none. Not used for now (D-587, PQ-103 (A)) |
| L-33 | CSB1-side detector supply: Nothing to 6N137 VCC | **not possible** | Floating 5 V supply for the detectors, BOM lines (P5-32). Reason: CSB1 offers only 3.3 V on its connectors; its +5V pin is live only on barrel power (KC; optocoupler-6n137.toml:21) |
| L-34 | Detector read path, no shield: 6N137 outputs to IO4, IO13, IO18, IO26 (or IO36/39 with external pull-ups) | possible with a stated change | 3.3 V pull-ups; avoid IO12 and IO5; edge counting (P5-108). D-589 (PQ-116 (a)) replaces edge counting: a district counts live only on valid DCC packets decoded at the CSB1-side detectors; a read path that decodes them is not designed (UNVERIFIED) |
| L-35 | Detector read path with the 8874: 6N137 outputs to an I2C expander on Qwiic | possible with a stated change | Expander at the CSB1 with an edge-counting read path. D-589 (PQ-116 (a)) replaces edge counting with valid decoded DCC packets; a read path that decodes them is not designed (UNVERIFIED) |
| L-36 | Command station J113 pins 7 and 8: ESP32 GPIO3/GPIO1 (CH340C) to nothing | possible | Keep empty |
| L-37 | Booster USB for flashing: PC to booster J114 | possible with a stated change | Write the booster config.h; unplugged in operation |

**Growth ceilings in this group (D-569).** With the 8874 shield (L-26 to L-28) every CSB1 header pin is taken and only I2C is left (system-review.md:1566), and route c is excluded (L-30). Without it, route c (L-29) takes Serial2, the CSB1's only spare UART, and two of about ten free pins (U-301 UNVERIFIED). Each CSB1 has two outputs (P-10); the full build-out uses all six outputs of three boards, so D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102). RailSync is not a limit: one output feeds every booster's J110 in parallel at about 4.8 mA each (L-25, L-28; system-review.md:3106). Each added district adds one detector on the floating 5 V supply and one read input (L-33 to L-35).

**Turnout node** (L-38 to L-59, 22 rows; system-review.md:1468-1489)

| Id | Link and its ends | Verdict | Change needed (from the audit row) |
|---|---|---|---|
| L-38 | 12 V supply to four nodes: GST40A12 to fused strip to node bucks | possible with a stated change | 60 W or larger supply, or one 40 W per two nodes; C13 cord; 2 A fast-blow per OKI input |
| L-39 | Logic 5 V into the Mega: OKI buck to Mega 5 V rail | possible with a stated change (corrected) | Land 5 V on a Mega 5V pin and draw it; check the stacked shield leaves the power header reachable |
| L-40 | 12 V into KS0002 jack or VIN: 12 V to jack or VIN | UNVERIFIED | Keep the 5V-pin feed unless the regulator is shown to cope. Reason: Keyestudio warns of overheating above 12 V; regulator not identified (KS2) |
| L-41 | Mega to MCP2515: D2, D50 to D53 to INT, SO, SI, SCK, CS | possible with a stated change | RESET RC; D53 OUTPUT first; CS pull-up |
| L-42 | MCP2515 to ISO1042: TXCAN, RXCAN to TXD, RXD | possible | none |
| L-43 | R1SX to ISO1042 VCC2: R1SX-0505 output to VCC2 | possible with a stated change | About 20 mA preload, clamp, LDO, or a regulated isolated supply; bench check. JQ-16 waits for this report (D-584) |
| L-44 | Node to CAN chain: ISO1042 CANH, CANL, GND2 to two RJ45 | possible with a stated change | RJ45 breakout or screw terminals; pass 4, 5, 7, 8 through; one pinout (JQ-14 waits for this report, D-584) |
| L-45 | Readers on the shared SPI bus (as drawn): D50 to D52 and CS D22 to D24 to 3 PN532 | possible with a stated change | Prefer L-46; otherwise a tri-state buffer per reader, CS pull-ups, 1 MHz or less. Not chosen: D-585 picks L-46 |
| L-46 | Readers on HSU (PQ-110 (a)): Serial1 (D18/D19), Serial2 (D16/D17), Serial3 (D14/D15) to 3 PN532 | possible with a stated change | Confirm KS0006 header for D14 to D19; set each board from its HSU default; non-blocking driver. Chosen (D-585, PQ-110 (a)) |
| L-47 | IR emitters: D10 38 kHz drive plus D25 to D27 enables to 3 TSAL6200 | possible with a stated change | Per-beam gate part. Per-beam drive chosen (D-585, PQ-108 (a)) |
| L-48 | IR receivers: TSSP4038 to D34 to D36 | possible with a stated change (corrected) | VS from logic 5 V; wire map on the drawing; never a 6 V servo rail on those pins |
| L-49 | DCC tap: District bus far end to 6N137 to D3 | possible with a stated change | 1 to 4.7 k pull-up; resistor or fuse at the tap end; order list lines |
| L-50 | BD20 outputs to the Mega: BD20 LOGIC, GND to D32, D33 | possible with a stated change | Settle PQ-115; external 10 k and 0.47 uF. PQ-115 settled (a): BD20s on the turnout Megas (D-587) |
| L-51 | D-378 loop-back: D4, D5 via 330 ohm through each BD20 hole to 0 V | UNVERIFIED | Bench test. Reason: Pin current fine (about 15 mA); BD20 response to a DC pulse unknown (P5-29) |
| L-52 | Servo signal: D9 to servo | possible | none |
| L-53 | Servo power path: 12 V to servo regulator to keep-alive switch to servo V+ | **not possible** | Servo buck per node; logic-level P-MOSFET or load switch rated well above stall, off by default; D-579 (JQ-2 (a)) powers the servo only during a move (part and pin UNVERIFIED). Reason: No servo regulator on any list; 2N7000 (200 mA, N-channel) cannot high-side switch about 1 A (N7K; SR:193, :249) |
| L-54 | Keep-alive to lamp rail and frog-enable coil: Keep-alive switches to 0.16 A lamp rail (high side) and 106 mA coil (low side) | possible with a stated change | High-side switch for the lamp rail; timer supply stated; readback on D28. D-585 (PQ-121 (a)): lamp rail switched by the keep-alive, TBD62083 inputs pulled down, once the datasheet confirms |
| L-55 | Frog relays: Reverse contact node and D8 to two G2R-1-E; contacts to the frog | possible with a stated change | Separate D31 sense from the gate; both rail feeds drawn; BOM to G2R-1-E |
| L-56 | Point contacts: Reeds to D30, D31 | possible with a stated change | Add parts; isolate D31. Superseded by D-567 (JQ-4 (a)): microswitches on the tie-bar side of the linkage, not reeds |
| L-57 | Lamps: D37 to D49, A0 to A2 to 2 TBD62083APG to 16 LEDs on the lamp rail | possible with a stated change | Read the Toshiba datasheet before layout |
| L-58 | Reader 5 V: Per-node buck (TW) or one central 2 A regulator (RFID, OL) to readers | possible with a stated change | One reader buck per node, 0.6 A or more |
| L-59 | Turnout Mega pin budget: All node functions to 68 usable pins | possible | none |

**Growth ceilings in this group (D-569).** With every proposal a turnout Mega uses 49 of 68 pins, leaving 19 (L-59; system-review.md:1565, computed); the servo power gate on D6 that item J proposes for JQ-2 (a), the option D-579 chose, makes 50, and the two more node id straps (D.2.5) make 52, leaving 16 (system-review.md:1957, :1963-1966; computed in D.2.5); the switching part, its pin and the six strap pins stay UNVERIFIED against the pin budget until the node pin map is drawn (D-527). HSU readers take all three spare UARTs (L-46), so each Mega takes at most three readers and no RS-485 (L-111). These are limits per node, not per layout: growth adds nodes. For the 12 V feed (L-38), at full size two worst-case nodes per GST60A12 on a 14 AWG zone run is the limit beyond about 15 m (system-review.md:3043; PQ-406, C.3.3).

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
| L-86 | Glacier Station headroom (118 mm): Rail at about 2300 mm to soffits | possible | Site measurement; waits on joe-braun-FLOW's site measurements (D-600); D-536 |
| L-87 | Hatch 1 headroom (220 mm needed): Rail to the grid 8 beam | UNVERIFIED | Measure the haunch; waits on joe-braun-FLOW's site measurements (D-600); D-536. Reason: Study gives about 216 mm here and about 316 mm generally, with no reason for the gap (FS:412-414, :609-611) |
| L-88 | Wall lift travel at 2.30 m: C-beam 1500 mm | possible | none; the rail height of about 2.30 m waits on joe-braun-FLOW's site measurements (D-600) |
| L-89 | Unloader and C-beam fixing: Unloader and lift to the demising wall | possible with a stated change | Floor-standing frame holding the 193 to 205 mm track offset |

**Growth ceilings in this group (D-569).** Each Rev H has 5 inputs (6 with JP3 re-bridged), one stepper output and no I2C, SPI, CAN or RS-485 header (P-32; L-68, L-69), so a station that needs more sensors or a bus connection needs another board. 10 boards are ordered (D-530): six are named for machines (L-77; system-review.md:3290) and a seventh if the unloader needs a second board (L-68, U-318), so 3 to 4 are spare (computed). BOS-1 on a station bus needs a 3.3 V transceiver and a spare GPIO for its enable line (L-82; U-38 UNVERIFIED).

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

**Growth ceilings in this group (D-569).** The master e-stop needs one DC-rated contact per CSB1 lead (L-21, L-92): 2 in phase 1, 3 at full build-out (system-review.md:3264), and a fourth for a fourth CSB1 (system-review.md:3102). The e-stop loop grows from ES1 to ES5 and the master in phase 1 to ES1 to ES7 or more (L-93; system-review.md:3070); the ES2 relay may need up to seven isolated contacts (U-317). Hut 0's I2C bus (L-97) is UNVERIFIED, so its address headroom is not known.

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

**Growth ceilings in this group (D-569).** The Nano node has no free UART or pin (L-112), so it has no growth path for RS-485 or added functions; L-106's "keep the Mega (PAQ-4)" is supported by expansion (L-59: 19 pins free). L-111: a MAX485 on a turnout Mega needs a spare UART, which HSU readers take (one use for the spare UARTs). L-113: the station bus has length margin (about 11 m plus the BOS stations against 1200 m at 100 kbit/s, system-review.md:3214).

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

**Growth ceilings in this group (D-569).** L-117: one CAN segment at full build-out (about 64 to 71 m installed against 168 to 198 m allowed for 17 to 22 nodes), with room for about 10 to 13 more nodes at the build-out's average spacing (D.2 reference figures, computed), if the chain is extended only at its far end (P5-410). L-119: district buses about 41 m from E1 to the far end; E2 makes the runs to the oval's west end about 7 to 8 m longer (layout study, enclosure table E2). L-122: readers more than about 1 m from a node need reader nodes (P5-411), so reader growth is node growth. Full-size lengths in this group (L-117 to L-123) come from the layout study and wait on joe-braun-FLOW's site measurements (D-600).

**Communication links checked after the audit.** Later steps added these rows under the same test; the audit rows above are not changed by them unless stated.

| Id | Link | Verdict | Source |
|---|---|---|---|
| J-14 | Readers on the MCP2515's SPI bus as drawn | Not possible as drawn (level margin and continuous clamp current); possible with HSU or a buffer per reader. Tightens L-45. HSU chosen (D-585) | Item J |
| J-15 | Readers on HSU, Serial1 to Serial3 | Possible with a stated change (one pull-up per reader TX, at most three per Mega); shield header, clone board, receive tolerance and KS0002 clock UNVERIFIED. Chosen (D-585, PQ-110 (a)) | Item J |
| J-16 | Full-size readers in blocks with no turnout | Possible only by reader nodes on CAN; not possible on turnout Mega SPI | Item J |
| J-6 | CAN link spec and node identity | Possible with a stated change (EEPROM id plus straps on A8 to A11). This report sizes the straps at six, 64 ids (D.2.5); the six pins are UNVERIFIED against the node pin budget (D-527) | Item J |
| J-20 | CAN cable pinout | Possible with a stated change (S-9.7.1.1 with pass-through; perfboard-fit jack). JQ-14 waits for this report (D-584) | Item J |
| J-21 | R1SX output at the ISO1042 idle load | Possible with a stated change; voltage at 2 % load UNVERIFIED. JQ-16 waits for this report (D-584) | Item J |
| BC-301 | Stop beams to CSB1 inputs | Not possible as drawn (pins, level, isolation). PQ-305 waits for this report (D-583) | Step 3 |
| BC-302 | Cart at bottom to a CSB1 input | Possible only if a pin is left after BC-301 | Step 3 |
| BC-303 | Unloader not-home to a CSB1 input | UNVERIFIED, as L-72 | Step 3 |
| BC-308 | Unloading confirmation at the pickup | Keyboard and BOS-1 wiring possible; a wired button needs a free input. D-574 chose the Pi keyboard within sight of the pickup (PQ-306 (a)); its cable run at full size is UNVERIFIED and waits on joe-braun-FLOW's site measurements (D-600) | Step 3 |
| P5-410 | Full-size CAN chain, one segment, extended only at its far end | Possible (about 28 m phase 1, 64 to 71 m full build-out, against 168 m or more) | Step 4 |
| Step 4 bus table | USB to stations and hatches | Not possible as one segment (Q-184) | Step 4 |
| Step 4 bus table | Station bus, if chosen | Possible with a stated change (pinout that cannot mate with CAN) | Step 4 |
| P5-420 | Block light data, lights 2 to 4, at full size | Not possible as designed (PQ-408; waits for this report, D-582) | Step 4 |
| HW-3 | Keyboard reach | Within 5 m of the Pi or a hub, or behind an active repeater; wired or wireless open (PQ-118). At full size the keyboard is placed within sight of the pickup (D-574, PQ-306 (a)) | Step 5 |
| HW-6 | Status contacts for the master and track power stops | Parts UNVERIFIED; D-574 (PQ-501 (a)) chose these contacts, indication only | Step 5 |
| HW-7 | A second or remote KITT LINK screen | Only by HDMI and USB: no SSH, no screen sharing, the Pi is not a server (D-544, D-553) | Step 5 |

**Growth ceilings in these rows (D-569).** BC-301: station inputs reach up to 10 at full size with the hatches against about 5 free CSB1 pins (system-review.md:2815; about 7 with no route c and no BD20 on CSB1 inputs, D-587, computed from the UNVERIFIED count of about ten, U-301), so growth goes through relay cut-outs and an expander (D.2.8). The step 4 USB row: stations do not fit one USB segment, and growth in stations favours the station bus (D.2.7). P5-420: lights 2 to 4 have no data path at full size (D.2.9). J-6: the four node id straps on A8 to A11 give 16 combinations if binary-coded, fewer than the full build-out's 17 to 22 nodes; this report reserves six straps, 64 ids, for 17 to 22 nodes plus growth (D.2.5), the six pins UNVERIFIED against the node pin budget (D-527).

## Appendix 3. Code excerpts: the safety ideas in the code (from B.7)

This appendix holds the code excerpts summarised in B.7.

**O&M: shared** (the ideas); the line numbers are for `main` at `01e24ed` (the same as at `8f52c19` for every file quoted). Checked again at `2c4fc6d` (main after #247, D-610): the files of excerpts 1 to 5 and 8 are unchanged since `01e24ed`; excerpts 6 and 7 are marked where main has changed or moved them.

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

**Excerpt 6. Cirkitt names what it is missing.** `services/pi_services/cirkitt_checks.py:275-286` at `01e24ed` (changed on main since; see the note after the excerpt)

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

**Changed on main after `01e24ed`.** At `2c4fc6d` this check is `check_short`, `cirkitt_checks.py:1086-1114`, and the excerpt's lines are at `:1102-1114` in changed form. S58 (#242, merged as d8878c8, D-591) follows the whole feeder path from the booster: CANNOT CHECK asks for the facts "on every link from the booster" (`:1103-1104`), and the text names the path instead of "the wire alone" when the path has more than one link (`:1106-1108`). S61 (#250, merged as d1eee08, D-603) replaces the `SHORT_MARGIN` constant with the setting `short_margin` (`:1109`, `:1113`): default 2.0, recommended range 2.0 to 4.0, hard limits 2.0 and 10.0 (`:134-135`), so a margin looser than 2 x is refused (D-578, the answer to Q-192). The OK, WARN and FAIL rule is unchanged, and the reason for the 2 x margin is now in the function's description (`:1087-1089`).

**Excerpt 7. A test that reads the code to keep Cirkitt a viewer.** `tests/unit/test_cirkitt_checks.py:307-316` at `01e24ed` (`:1564-1573` at `2c4fc6d`)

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

**Moved on main after `01e24ed`.** At `2c4fc6d` the excerpt's text is unchanged at `test_cirkitt_checks.py:1564-1573`; the signal test is at `:1575-1578`, the static class at `:1536`, `cirkitt_dcc.py` on the list at `:1541`, and the list also names `cirkitt_live.py` (#93). `test_link_monitor.py` is unchanged.

**Excerpt 8. The tap never blocks the program that stops the train.** `services/pi_services/link_tap.py:8-12`

```
Rules this module keeps, because it sits beside the code that stops the train:
- ``emit`` never blocks: the socket is non-blocking and nothing waits for the monitor.
- ``emit`` never raises: every ``Exception`` is swallowed (``KeyboardInterrupt`` is not, so Ctrl-C
  still reaches the stop sequence).
- ``emit`` never changes what the transport does. If nobody listens, the datagram is dropped.
```

What it shows: KITT LINK's view of the links can never slow or stop the port owner; a closed or hung KITT LINK only loses its copy of the traffic.

## Appendix 4. Physical audit: every part, its power input and data ports (D-527)

This appendix reproduces the parts table of the physical connections audit, so that each part's power input and data ports can be read in the report itself (D-527 (3); gap G2). The rule is D-527, physical possibility first: no option is put as workable unless its power input and data ports are verified from datasheets or the part; anything not read from the maker or measured is marked UNVERIFIED with the check it needs. The audit covers 64 parts (P-1 to P-64) and 123 links and power paths (L-1 to L-123) (system-review.md:1279, D.3.3). The verdict for each link and power path is in Appendix 2 (the D.3.4 table); a part row has no verdict of its own, so the Verdict or status column gives the audit's notes, including its UNVERIFIED marks. The audit is a desk audit only: nothing was bought, built, wired or powered (system-review.md:1293).

Source: system-review.md:1314-1420 (section 'Parts' of the Phase 5 physical connections audit), moved there by Ron XVI at 07:25 UTC 2026-12-22 (00:25 Vancouver, UTC-7) from review/physical-audit-2026-12-22.md with the text unchanged (system-review.md:1279); the 64 rows in the two files are identical. No later P-row and no correction to a P-row was found in system-review.md, review/physical-audit-2026-12-22.md or review/phase5-steps-3-5/. Each row's values are reproduced as written; the audit's 'Logic level' column is shown inside the Data ports column, and its 'Notes' column as the Verdict or status column. Owner decisions recorded after the audit (which read decisions.md up to about D-530, system-review.md:1281) are added at the end of the row concerned, marked 'After the audit', with their D-number.

Source keys in the Source column are those of the audit (system-review.md:1297-1300): main = the KITT-cirkitt repository main at cea6630; DEC = decisions.md; QS = questions.md; SR = system-review.md; TW, BOM, OL, RFID, NN, CG, DF, DBOD, FS, RC, RH, IK and I159 are the review files listed at system-review.md:1299; PR160, PR189 and POWER are the PR and branch paths listed there; the maker keys (KC, MS, CS, ESP32, S3, ADA, ADU, RPI, SHC, LCSC, TLP, DRV, ISO1042, ISO7742, R1SX, MCP, AVR, KS2, KS6, TSSP, N7K, G2R, OKI, GST, LMR, BTT, WZ, PN3, PN1, WE, S971, TN971, M485, JST, A2167, TBD) are the datasheets and pages listed at system-review.md:1300. Diagrams: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures), data-links.svg (OUT OF DATE in part, see List of figures), isolation-domains.svg, mega-node-pinmap.svg (OUT OF DATE in part, see List of figures; also named in row P-15), csb1-pins.svg (OUT OF DATE in part, see List of figures) (system-review.md:1295). Expansion headroom for each group (D-569) is in the growth ceilings notes of the D.3.4 table, Appendix 2.

| Part | Power input (connector, voltage, current) | Data ports (connector or pins, protocol, logic level, count) | Verdict or status | Source (system-review.md:line) |
|---|---|---|---|---|
| **Pi, USB and isolation** | | | | |
| P-1 Raspberry Pi 5 16 GB (pi_2, D-401) | USB-C 5 V 5 A with PD; at least 3 A to boot; low-voltage warning below 4.63 V | 4 USB-A host (2 USB 3.0, 2 USB 2.0, on two RP1 controllers); USB-A and FAN share 1.6 A with a 5 A supply, 600 mA otherwise; Gigabit Ethernet; Wi-Fi 802.11ac and Bluetooth 5.0; 2 micro-HDMI; 40-pin J8 (unused, D-267); FAN and debug UART on JST-SH. Logic level: USB 2.0 on all ports; GPIO 3.3 V, not 5 V tolerant | Which socket is on which controller is UNVERIFIED. Over-current behaviour above 1.6 A is not published. Bare board about 800 mA typical. After the audit: the Pi joins the office network by Wi-Fi as a client only, never an access point or hot spot; Ethernet remains allowed; no SSH server; a firewall blocks every incoming connection (D-544 (1) to (3)) | system-review.md:1322; audit sources: RPI brief p.2 and documentation; main hardware/parts/raspberry-pi-5.toml:17-22, :151 |
| P-2 Raspberry Pi 27 W USB-C supply (D-401) or the old CanaKit unit | 100 to 240 V AC; US Type A plug | Output only: USB-C on a fixed 1.2 m 17 AWG lead, 5.1 V 5.0 A, PD 9 V 3 A, 12 V 2.25 A, 15 V 1.8 A. Logic level: n/a | The 5 A profile is what gives the USB ports 1.6 A. No certification mark named. Old CanaKit unit: model not recorded | system-review.md:1323; audit sources: RPI 27 W page; main hardware/wiring/inventory.toml:236-250 |
| P-3 M.2 HAT+ with reused NVMe SSD; Active Cooler (D-401) | HAT supplies 'up to 3A to connected M.2 devices'; Active Cooler on FAN (same 1.6 A limit) | PCIe 16-pin FFC; 16 mm stacking header. Logic level: n/a | Whether the HAT takes power from the header 5V pins, the SSD draw and the cooler draw are UNVERIFIED | system-review.md:1324; audit sources: RPI M.2 HAT+ page; DEC D-401 |
| P-4 Adafruit 2107 USB isolator, 4 boards (D-327 x2, D-400 (3), D-503/D-520) | Upstream VBUS from the Pi or hub; isolated 5 V from an ADuM5000 isoPower converter, 100 mA, of which about 3 mA goes to the board LED (1 k) | Upstream USB (mini-B on the 2014 schematic, Micro-B from 2018, SMT since 2023: most likely Micro-B, UNVERIFIED); downstream USB-A; data isolator ADuM4160; SW1 sets low or full speed for both sides. Logic level: USB low or full speed only, one speed set by SW1 | The records (SR:41, :157) name ADuM3160 at 2,500 V rms; the maker's schematic shows ADuM4160 plus ADuM5000, whose ratings were not read. ADuM5000 draw from the Pi up to about 290 mA at full isolated load (search summary, UNVERIFIED). PIN tied to VDD2, so a downstream unplug may not look like a disconnect | system-review.md:1325; audit sources: ADA (U1 ADuM4160, U2 ADuM5000, SW1, D1, R5, note 'Limited to 100mA supply'); ADU Table 10; SR:41, :157 |
| P-5 USB hub: owned Genesys 05e3:0610, or a new self-powered hub H1 (and H2 at full size) | Genesys: supply unknown, bMaxPower 100 mA | 1 upstream, 4 downstream (Genesys). Logic level: USB 2.0 high speed | Four ports cannot take the devices planned (7 or more). Back-feed of VBUS into the Pi not checked | system-review.md:1326; audit sources: main hardware/parts/usb-hub-genesys-0610.toml:5, :11, :12; I159:13-16; SR:167 |
| P-6 DSD TECH SH-C30G USB-to-CAN gateway (D-400) | USB only; own isolated DC-DC; current not published | USB Type B; 4-pin 5.0 mm terminal (maker page gives 'CAN_L, CAN_H, isolated GND, isolated +5V' and also 'CAN_H,CAN_L,GND'); built-in 120 ohm terminator (switching method not stated); STM32F072C8T6, candleLight gs_usb; 1 m cable supplied. Logic level: USB full speed; CAN differential on the isolated side | Isolated +5V output must stay unconnected (it draws from the isolator's 100 mA). No isolation rating published | system-review.md:1327; audit sources: SHC; CG:30-35, :43-47, :128-131 |
| P-7 USB-to-serial adapters: 4 for Rev H J5 (6 with Rev H hatch boards), 1 for BOS-1 (model not chosen) | USB VBUS | USB full speed; TTL TX, RX, GND, VCC pin. Logic level: J5: adapter VCC must equal its logic level (ISO7742 VIH 0.7 x VCC2); BOS-1: 3.3 V | Wired two opposite ways: J5 needs VCC connected, BOS-1 forbids it. Serial number support for fixed device names (PQ-101) UNVERIFIED. After the audit: every KITT USB device gets a fixed name under /dev/kitt keyed on serial number or labelled port, with an identity check before the first write; the J5 and BOS-1 links use FTDI or CP2102N class adapters that have a serial number (D-545 (1)) | system-review.md:1328; audit sources: PR160 pcb/board.py J5 block; PR189 firmware/bos1/BOS1_PROTOCOL.md:3, :11; SR:530, :550 |
| P-8 Keyboard and mouse (PQ-118 open; old Logitech Unifying receiver 98 mA) | USB bus power | USB HID. Logic level: Low or full speed | Must not go behind an isolator set to full speed. After the audit: PQ-118 (wired keyboard and mouse, Pi Bluetooth off) waits for the D-525 report (D-544 (4)); at full size, unloading is confirmed on the Pi keyboard placed within sight of the pickup, and its USB cable run from the Pi to that place is UNVERIFIED (D-574, PQ-306 (a)) and waits on joe-braun-FLOW's site measurements (D-600) | system-review.md:1329; audit sources: main hardware/parts/logitech-unifying-receiver.toml:5, :15; SR:537 |
| P-9 Display or KITT LINK TV | Own mains cord (type unknown, H6) | HDMI from Pi micro-HDMI. Logic level: n/a | A 3-prong cord earths the Pi 0 V through the HDMI shield. After the audit: the KITT LINK screen position waits for the D-525 report, with two more locations (D-543) | system-review.md:1330; audit sources: SR:26-27, :165-166; main hardware/parts/raspberry-pi-5.toml:52, :62 |
| **Command station and booster (EX-CSB1)** | | | | |
| P-10 EX-CSB1 command station (csb1_2; B2 MAIN and PROG, D-440) | J201 barrel jack XKB DC-005-5A-2.0: 5 A, 24 V max, 2.0 mm pin (mates a 5.5 x 2.1 mm plug); DCC-EX gives 10 to 25 V or 12 to 25 V; Q201 AO4407C reverse protection to VM; TPS54302 makes +5V (about 5.08 V, computed); +5V via D203 and USB VBUS via D204 (both SS14) feed the AMS1117-3.3 for the ESP32 and CH340C | J114 USB-C (CH340C 1a86:7523, 115200; DTR/RTS reset the ESP32); J101 track A, J103 track B (Phoenix MC 1,5/2-G-3,5, 3.5 mm, 16 to 28 AWG, 5000 mA firmware trip each, DRV8874 hardware trip 6 A min); J110 RailSync in (unused here); I2C on IO21/IO22 at J105 Qwiic, J106, J111, J107 pins 1-2; Uno-shaped headers J107, J108, J112, J113 (see csb1-pins.svg). Logic level: 3.3 V everywhere on the logic side; ESP32 VIH max VDD + 0.3 V, VOH min 0.8 x VDD | Ships in Wi-Fi AP mode; KITT config turns Wi-Fi off only once copied as config.h. MAX_CURRENT is commented out. J204 (VM to a shield) is DNP. Repo v_max 25 V disagrees with the jack's 24 V. After the audit: radios off on every layout board, checked at commissioning (D-553 (1)); the CSB1 KITT configuration is flashed later, not before the first power-on, against Ron's advice; until then the first power-on is done with no rail connected or with the access point confirmed off by a scan (D-553 (2)); the test oval's boards move to phase 1 after the oval's tests pass (D-582, PQ-407 (b)) | system-review.md:1336; audit sources: KC pad nets and power.kicad_sch; LCSC C381116, C2480, C469397; CS MotorDrivers.h:109-111; main hardware/parts/ex-csb1.toml:19-31; main kitt/ex-csb1/myConfig.h:20-28 |
| P-11 EX-CSB1 booster (second board; A1 and A2, D-440) | As P-10; both outputs draw through one 5 A jack | J110 RailSync: pin 2 Booster-D via R115 1 k 0402 (62.5 mW) to TLP2361 anode, pin 1 Booster-C to cathode, D106 SS14 antiparallel; TLP2361 output to IO32 (BOOSTER_INPUT); J114 for flashing only. Logic level: Opto-isolated input, 3750 Vrms; ESP32 side 3.3 V | In BOOST mode IO32 is routed in hardware to the output signal pin; RailSync lost after 100 ms switches BOOST tracks off unless a handler is defined. No KITT booster config exists. After the audit: radios off on every layout board, checked at commissioning (D-553 (1)); a tripped booster is restored at its own reset button (SW101), every loco e-stopped first, with the booster script holding its outputs off until then, if a bench check shows that hold (D-589, PQ-104 (b)) | system-review.md:1337; audit sources: KC (J110, R115, D106, U104); TLP p.1-4; LCSC C106235; CS TrackManager.cpp:84, :229-236, Sniffer.cpp, EXRAIL2.cpp:1572-1587 |
| P-12 DCC-EX EX-MotorShield8874 (option for PQ-111 (a); ownership not recorded) | Own J201 2.1 mm barrel, 9 to 30 V (10 to 24 V advised), through its own Q201 to VM; CSB1 cannot feed VM (J204 and J203 DNP, CSB1 VIN pin connects to nothing) | Stacks on J107, J108, J112, J113; tracks C (IO26, 5, 13, 36, 18) and D (IO16, 4, 12, 39, 17) per CS EXCSB1_WITH_EX8874; outputs J101 (C), J103 (D) 3.5 mm. Logic level: IOREF = 3.3 V on a CSB1 | Uses every free CSB1 header GPIO. Sense factor 1.24 (MS README) disagrees with 1.52 (CS). Covers the CSB1's J110, J111 and J201 positions. After the audit: PQ-111 waits for this report (D-589) | system-review.md:1338; audit sources: MS README and motor-shield.kicad_pcb (J201, J203, Q201, JP202, JP203); CS MotorDrivers.h:114-118; KC J108, J204 |
| P-13 CSB1 DC supplies, two (not chosen) | 120 V AC | None. Logic level: n/a | 14 to 16 V advised (P5-19), floating (D-327), 24 V max at the jack, rating above the summed trips. Repo records only '12 V DC, amps ?' | system-review.md:1339; audit sources: SR:224 (P5-19); main hardware/wiring/kitt-system.toml:53-61; LCSC C381116 |
| P-14 CSB1-side district detectors (6N137 per district B2, A1, A2; proposed MCP23017 expander) | 6N137 VCC 4.5 to 5.5 V; no 5 V source on the CSB1 except J108 pin 5 (buck output, live only on barrel power) | 6N137 open-collector out; Qwiic I2C 3.3 V. Logic level: Output may be pulled up to 3.3 V (VO max 7 V) | Not designed, not on any BOM (P5-32); polled I2C cannot count edges (P5-108). After the audit: a district counts live only on valid decoded DCC packets, at the nodes and at these detectors (D-589, PQ-116 (a)) | system-review.md:1340; audit sources: main hardware/parts/optocoupler-6n137.toml:21, :74; KC J105, J108; SR:267, :648-650 |
| **Turnout node (Mega 2560, D-408 working assumption)** | | | | |
| P-15 Keyestudio KS0002 Mega 2560, one per turnout (4 on the oval, 12 on D-528) | Design: regulated 5 V into a 5V pin from the node buck. Jack and VIN 7 to 12 V per Keyestudio; USB-B with 500 mA polyfuse. Reference-board T1 joins USB VBUS to +5V when VIN is absent | 54 digital, 16 analog; 4 UARTs (Serial0 to the 16U2); SPI D50 to D53; I2C D20/D21; interrupts D2, D3, D18 to D21; 20 mA per pin. Logic level: 5 V; VIH 0.6 VCC (3.0 V at 5 V), VIL 0.3 VCC; pull-ups 20 to 50 kohm | KS0002 regulator, switch-over circuit and USB chip as delivered UNVERIFIED. Full pin map in mega-node-pinmap.svg. After the audit: Mega or Nano, and one controller per turnout or per pair of turnouts, wait for the D-525 report; D-408 stays the working assumption (D-539); readers on Serial1 to Serial3 (D-585, PQ-110 (a)), so those pins must be free (UNVERIFIED until the pin map is redrawn); six node id straps, 64 ids (D.2.5), the pins UNVERIFIED against the pin budget (D-527) | system-review.md:1346; audit sources: KS2; AVR p.355; main hardware/parts/arduino-mega-2560.toml:12, :19-28 |
| P-16 Keyestudio KS0006 Mega sensor shield | Blue screw terminal; jumper on ties it to the shield 5 V; jumper off: digital-side V pins take the terminal voltage, analog-side V pins stay 5 V; no limits published | G-V-S 3-pin headers for every pin; no I2C header named. Logic level: Pass-through | Which headers bring out D14 to D19, D50 to D53 and the Mega power pins is shown only in an image: UNVERIFIED | system-review.md:1347; audit sources: KS6; TW:138, :146 |
| P-17 Microchip MCP2515-I/P with ABL-8.000MHZ-B2 crystal and 22 pF caps | VDD 2.7 to 5.5 V, 10 mA max | PDIP-18: 1 TXCAN, 2 RXCAN, 12 INT, 13 SCK, 14 SI, 15 SO, 16 CS, 17 RESET, 18 VDD, 9 VSS; SPI to 10 MHz; SO high impedance while CS is high. Logic level: VIH 0.7 VDD (SCK, CS, SI); RESET VIH 0.85 VDD | RESET needs an RC (Figure 9-1, 1 to 10 k plus capacitor), on no list. 22 pF on an 18 pF crystal runs slightly fast | system-review.md:1348; audit sources: MCP p.1, DC table, section 9; BOM:50 |
| P-18 TI ISO1042BDWR isolated CAN transceiver | VCC1 1.71 to 5.5 V (node 5 V); VCC2 4.5 to 5.5 V, 6 V abs max; ICC2 2.8 typ, 4.1 max mA recessive, up to 73.4 mA dominant | DW-16: 3 TXD, 5 RXD, 13 CANH, 12 CANL, 11 and 16 VCC2, 9, 10, 15 GND2. Logic level: Side 1 at VCC1 | 5000 Vrms 1 min, 1060 Vrms working (basic). SOIC needs an adapter on perfboard | system-review.md:1349; audit sources: ISO1042 p.5, p.9 |
| P-19 RECOM R1SX-0505 isolated DC-DC, 5 V to 5 V, 200 mA | 5 V +/-10 % in; quiescent 40 mA (max column) | None. Logic level: n/a | Unregulated; output specified only from 10 % load (envelope +15 % at 10 %); the ISO1042 idles at about 2 % load, so VCC2 can reach about 5.75 V. Isolation 1 kVDC 1 s, 500 VAC 1 min: this sets the CAN barrier. After the audit: the isolated CAN supply (JQ-16) waits for this report (D-584) | system-review.md:1350; audit sources: R1SX p.1-3; ISO1042 p.5 |
| P-20 Wurth 615008144221 RJ45, 2 per node | None | 8P8C; drawn use 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND, 4, 5, 7, 8 open. Logic level: CAN differential | 1.27 mm staggered land pattern: does not fit 2.54 mm perfboard | system-review.md:1351; audit sources: WE; TW:209 |
| P-21 PN532 NFC module 'V3' (red generic), about 3 per box, 12 plus 1 spare on the oval | VCC 3.3 to 5 V; 120 mA max (Elechouse V4 guide); about 150 mA (repo estimate) | Switch: HSU (factory default on V3), I2C (address 0x24, fixed), SPI; SPI header SCK, MISO, MOSI, SS, VCC, GND. Logic level: V3 guide: SPI 3.3 V TTL with 100 ohm in series, 'could be connected directly to 5V' Arduino; I2C and UART level-shifted 5 V TTL | Whether the clone matches the Elechouse V3 (resistors, shifter, switch) is UNVERIFIED. After the audit: the RFID bench lot first ($45.40 CAD, D-410); the full order ($306.50 CAD) only after the bench checks pass and PQ-110 is answered; PQ-112 (where the full-layout readers connect) waits for the D-525 report (D-547); PQ-110 is answered (a), HSU (D-585); the bench lot is widened by one pack of anti-metal tags with tests at car height and on a die-cast loco, the pack's price shown before any order, and reader fields alternate until the bench lot measures interference (D-584, JQ-11 (a), JQ-13 (a)) | system-review.md:1352; audit sources: PN3 p.2-5; PN1; RFID:19, :22, :28 |
| P-22 Vishay TSSP4038 38 kHz receiver, 3 per node | VS 2.0 to 5.5 V, 6.0 V abs max | Pin 1 OUT (33 k internal pull-up, 5.5 V max), 2 GND, 3 VS. Logic level: Output swings to VS | Not G-V-S order: the lead wire map must be stated. On a 6 V rail VS reaches its abs max | system-review.md:1353; audit sources: TSSP; TW:221-222 |
| P-23 Vishay TSAL6200 emitter, 3 per node, each through a 2N7000 | IF 100 mA DC max; about 20 mA planned | 2-wire. Logic level: 2N7000 gate from 5 V | Per-beam gating needed (P5-113; PR #193 600 us bursts). After the audit: per-beam drive, three enables, one emitter per slot (D-585, PQ-108 (a)) | system-review.md:1354; audit sources: PR #193 docs/turnout-clearance-sensors.md; N7K |
| P-24 6N137 DCC tap (1 k 1 W, 1N4148, 0.1 uF) | VCC 4.5 to 5.5 V; LED IF about 10.6 mA at 12 V, 13.3 mA at 15 V | DIP-8: 2 anode, 3 cathode, 6 VO (open collector), 7 VE, 8 VCC, 5 GND. Logic level: VO needs a 330 ohm to 4 kohm pull-up (Vishay); none drawn | 5000 to 5300 Vrms. Not on any order list or BOM | system-review.md:1355; audit sources: main hardware/parts/optocoupler-6n137.toml:14, :21, :77; TW:147, :227 |
| P-25 NCE BD20 current-sense detector | Terminal 4 V+ 5 to 12 V for LED and relay outputs only | 4-way screw: 1 GND, 2 LOGIC (open collector, 10 mA at 12 V, specified with 10 k to 5 V and 0.47 uF), 3 RELAY, 4 V+; sense hole, 1 to 4 turns on a 5 A booster. Logic level: Active-low open collector | Hole size not published. Transformer isolation not rated. After the audit: which board reads each BD20 was deferred to the D-525 report (D-541 (6)); D-587 (PQ-115 (a)) has since answered it for the test oval and puts the test oval's BD20s on the turnout Megas, reported on CAN, with an expiring 'block clear' latch per block set by the Pi | system-review.md:1356; audit sources: main hardware/parts/nce-bd20.toml:12-15, :38-67 |
| P-26 SG90-class servo | 5 V switched rail; stall about 1 A (estimate) | JR 3-pin: signal, V+, GND. Logic level: 5 V pulse | No servo regulator on any list. After the audit: the servo is powered only during a move and the Peco spring holds the blades (D-579, JQ-2 (a)); switching part and pin UNVERIFIED | system-review.md:1357; audit sources: TW:216, :246, :257 |
| P-27 Omron G2R-1-E DC5 frog relays, 2 per node | Coil 5 V, 106 mA, 47 ohm; must operate 3.5 V | Coil 2 pins; SPDT contacts, 16 A at 30 VDC resistive. Logic level: n/a | 5,000 VAC coil to contact. BOM line 8 still lists G2R-2 DC5 (5 A): too low for a 6 to 10 A short. After the audit: the frog relay rating waits for the D-525 report (D-541 (7)) | system-review.md:1358; audit sources: G2R; BOM:27; OL:15 |
| P-28 Toshiba TBD62083APG sink driver, 2 per node, 16 lamps | No logic supply pin; 50 V, 500 mA per output | DIP-18 inputs 1 to 8, 9 GND, 10 COMMON, 11 to 18 outputs (search summary, UNVERIFIED). Logic level: Input on 2.5 V min, about 0.1 mA | Open inputs held off by internal pull-down (Toshiba note via search, UNVERIFIED). After the audit: with these pull-downs on a keep-alive-switched lamp rail, D-397 addition 2 is met once the datasheet confirms them (D-585, PQ-121 (a)); the lamp driver choice (KQ-1) waits for this report (D-585) | system-review.md:1359; audit sources: TBD; jlcpcb C114143 |
| P-29 Keep-alive timer and switches | Timer supply not stated (P5-25) | D7 pulse in; three switched rails out. Logic level: 5 V | Ordered switch is 2N7000 (200 mA continuous; N-channel): cannot switch 1 A servo stall or the 5 V lamp rail on the high side. After the audit: the servo supply is switched per move (D-579); the lamp rail is keep-alive-switched (D-585, PQ-121 (a)) | system-review.md:1360; audit sources: N7K; OL:16, :59; SR:193, :249, :743 |
| P-30 Murata OKI-78SR-5/1.5-W36-C logic buck, one per node | 7 to 36 V in; 1.5 A out (1.2 A derated in the BOM); no reverse-polarity protection; Murata recommends a 2 A fast-blow input fuse | None. Logic level: 5 V | Output 'not intended to sink appreciable reverse current' (matters during USB flashing) | system-review.md:1361; audit sources: OKI notes 7 to 9; BOM:25 |
| P-31 Servo buck and reader buck per node (not chosen) | 12 V | None. Logic level: 5 V | Reader supply exists in two designs (per-node buck in TW; one central 2 A regulator in RFID and OL) | system-review.md:1362; audit sources: TW:136, :224, :249; RFID:22; OL:54 |
| **Rev H and BOS-1 boards** | | | | |
| P-32 Rev H control board (riley316, PR #160; 10 ordered, D-530) | J1 Phoenix MKDS 1,5/2-5.08 screw terminal, 24 V; F1 0452003 3 A slow-blow; D1 SS54 series; VIN has only 2 x 4.7 uF plus 100 nF; J2 (JST-XH 2) switches VIN to VM; C1 470 uF on VM | J5 XH-4 1 VISO, 2 GND_ISO, 3 ISO_TXO, 4 ISO_RXI (ISO7742); J6 STOP (3V3 via 330 R, 4.7 k pull-down, to GP44); J3 motor XH-4 B1 B2 A1 A2 (same part as J5); inputs IN1 to IN6 (IN5 disconnected as made); J7 fan; J8, J9 WS2812; Zero USB-C bench only. Logic level: 3.3 V inputs, no clamp; WS2812 data 5 V via 74AHCT125 | All 18 controller socket positions used; no I2C, SPI, CAN or RS-485 header. Only J24 (IN4) has a sensor power pin, and its jumper JP2 is open as made. After the audit: 10 boards approved (D-530); the audit's 'the order is placed' is not confirmed by riley316 (system-review.md:1290); Q-180 (J5 and J3 are the same part, PA-6) waits for the D-525 report and the 10-board order proceeds as it stands (D-551); radios off (D-553 (1)); station e-stop states reach KITT LINK from the existing J6 input over J5, indication only (D-574, PQ-501 (a)) | system-review.md:1368; audit sources: PR160 pcb/board.py:64-285, README.md:11-41, BOM_RevH_full.csv:2-26; RH:9-21 |
| P-33 Waveshare ESP32-S3-Zero (Rev H and BOS-1 controller) | 5V pin = USB-C VBUS, no diode; 3.7 to 6 V; ME6217C33 LDO 800 mA | 18-pin header (IO43 via 499 R, IO44, IO13 to IO1, 3V3, GND, VBUS); USB-C native USB. Logic level: 3.3 V, not 5 V tolerant (VIH max VDD + 0.3 V) | Rows 15.24 mm apart, matching Rev H. GP43 is UART0 TX: boot text at every reset. After the audit: radios off on every Rev H and BOS-1 board, checked at commissioning (D-553 (1)) | system-review.md:1369; audit sources: WZ; S3 Table 5-4 |
| P-34 TI ISO7742DWR digital isolator (Rev H U4) | VCC1 3V3; VCC2 from the adapter on J5.1; 2.25 to 5.5 V each side; about 0.85 mA per channel | INA GP1 to OUTA J5.3; INC J5.4 to OUTC GP2; INB, IND tied low. Logic level: VIH 0.7 x VCCI | 5000 Vrms (DW), VIOWM 1500 Vrms; output defaults high on input loss | system-review.md:1370; audit sources: ISO7742 Table 4-1, 5.1, 5.3, insulation table |
| P-35 BTT TMC2209 V1.3 StepStick (Rev H U2) | VM 12 to 28 V (BTT); VIO 3.3 V | STEP GP6, DIR GP5, EN GP4 (pull-up off at boot), PDN_UART from GP43 via 1 k; MS1 = MS2 = VIO (1/16). Logic level: 3.3 V | 2 A peak; cooling needed above 1.2 A. The PR #189 firmware never writes the UART, so current is set by the Vref trimmer. Register behaviour on VM loss UNVERIFIED | system-review.md:1371; audit sources: BTT wiki and manual p.4, p.8; PR160 pcb/board.py:147-173 |
| P-36 TI LMR51430 5 V buck (Rev H U1) | VIN 4.5 to 36 V, 38 V abs max | None. Logic level: 5 V, 3 A | Shared by LEDs, Zero (via D2), fan, 74AHCT125. Firmware main.py:85 says 3.2 A: TI says 3 A | system-review.md:1372; audit sources: LMR 7.1, 7.3, Table 9-1; PR189 firmware/beer_elevator/main.py:62-89 |
| P-37 Rev H 24 V supplies, one per board (not chosen) | 120 V AC | None. Logic level: n/a | Floating (D-327); rating from motor current, which is not chosen | system-review.md:1373; audit sources: PR160 README.md:30; DEC D-426, D-427 |
| P-38 NEMA 17 motors on hand (elevator, fridge barrel, unloader, wall lift, hatches) | From J3 | 4 wires. Logic level: n/a | Model, rated current, coil pairing unknown | system-review.md:1374; audit sources: #173, #172 (issue comments) |
| P-39 Adafruit 2167 IR break-beam (3 mm), 2 pairs unloader, 2 pairs gondola towers | 3.3 to 5.5 V; emitter 10 mA at 3.3 V, 20 mA at 5 V | Receiver open collector, 100 mA sink. Logic level: LOW = beam broken | A cut signal wire or a dead receiver reads HIGH, the same as clear | system-review.md:1375; audit sources: A2167 |
| P-40 Lever microswitches (KW11 class): 6 unloader, 2 wall lift, 2 fridge | None (dry contact) | One contact to a Rev H input. Logic level: 3.3 V via 10 k | Allocation of the 6 unloader switches not stated | system-review.md:1376; audit sources: #173 comment 7931187866 |
| P-41 BOS-1 order station: perfboard (in use) and board v1 (designed, not ordered) | Perfboard: 5 V outlet supply, 1 A or more, to PN532, ring via D1, Zero 5V via D2. v1: Zero USB-C from the Pi (JP1 USB, about 0.5 A est.) or J6 charger with the Zero still on VBUS (JP1 EXT); F1 0.75 A PTC | Perfboard: UART1 GP7 TX, GP8 RX, 9600 8N1 to a 3.3 V adapter, adapter power pins not connected; PN532 SPI GP1, GP2, GP4, GP5; ring GP6. Logic level: 3.3 V | v1 controller sockets J1 and J2 are mirrored against Waveshare's top view: the Zero's VBUS lands on the GP43 net. After the audit: radios off (D-553 (1)); the BOS-1 adapter is FTDI or CP2102N class with a serial number (D-545 (1)) | system-review.md:1377; audit sources: PR189 hardware/bos1/README.md:8-46, pcb_v1/README.md:13-36, pcb_v1/bos1_station_v1.kicad_pcb J1, J2, firmware/bos1/BOS1_PROTOCOL.md:3-13; WZ |
| P-42 BOS-1 24-LED WS2812 ring | Station 5 V via D1 (about 4.2 V); firmware cap 300 mA | DIN from GP6 via 220 ohm (wiring sheet) or 330 ohm (main.py:8). Logic level: 3.3 V data | Works on the bench | system-review.md:1378; audit sources: PR189 firmware/bos1/main.py:8, :28-35; perfboard wiring sheet |
| **Delivery machines** | | | | |
| P-43 Beer elevator (Rev H board 1) | Own 24 V on J1 | J5 to Pi; IN1 bottom limit (NC), IN2 beer on cart, IN3 top limit (NC), IN4 beer on train, IN6 reset; LED1 GP7 (202 LEDs); LED2 GP3 free (FLOW panel proposed, about 1.1 A est.); STOP GP44. Logic level: 3.3 V; WS2812 5 V | GT2 20 T belt, holds only with the driver enabled; homes downward at every power-up. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the elevator, shown under rated load with 24 V removed before any motor run (D-540); a catch under every transfer point and a hardwired check that the car or cart is in place (D-583, PQ-303 (a); parts UNVERIFIED) | system-review.md:1384; audit sources: PR189 firmware/beer_elevator/main.py:36-49, :57, :93-94, :128, :662-670; #173 comment 7937913418 |
| P-44 Fridge (#172): whole small compressor fridge on the can box, barrel on a NEMA 17 (Rev H board 2) | 120 V AC fridge via a relay box (not chosen); board on 24 V | HOME, LOAD, door, can waiting, 10 k NTC on IN4 or IN6 (ADC1); relay trigger from LED1 or LED2; fan on J7. Logic level: 3.3 V; trigger 5 V via 330 ohm | Fridge model, refrigerant and wall tubing unknown. What the relay box switches under the whole-fridge plan is not stated. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the fridge barrel, shown under rated load with 24 V removed before any motor run (D-540) | system-review.md:1385; audit sources: #172; #173 comment 7936992884 item 8; #153 comment 7900534264; DEC D-377, D-437 |
| P-45 Glacier Station unloader (Rev H board 3) | Own 24 V | 6 lever switches, 2 break-beam pairs (8 inputs); earlier sheet also one I2C sensor. Logic level: 3.3 V | Plates close at up to 48 N; on power loss about 3.3 N stays on a hand, opened by hand at about 3.7 N (riley316 model estimates); no spring to open. After the audit: a spring or weight opens the unloader plates with no power (D-540); for testing the station may run without the magnetic release links; the design documents include the links and they are installed before the full-layout commissioning (D-535, D-534) | system-review.md:1386; audit sources: #173 comments 7898522714, 7931187866, 7937913418; QS Q-177 |
| P-46 Wall (gondola) lift: C-beam 1500 mm, T8 8 mm lead screw (Rev H board 4) | Own 24 V | Top and bottom switches; break-beams top and pickup; tower lights on J8/J9. Logic level: 3.3 V | Lead screw not self-locking; power-off hold untested. After the audit: a passive safe state proven with power removed: a brake, self-locking stage or counterweight holds the wall lift, shown under rated load with 24 V removed before any motor run (D-540); detect-and-release under D-482 with a hold that cannot trap a hand (D-583, PQ-304 (a); parts UNVERIFIED) | system-review.md:1387; audit sources: #173 body risk 5; #159 comments |
| P-47 Wellness room hatches, two on D-528 | One NEMA 17 each; board not chosen | OPEN, CLOSED, opening beam. Logic level: n/a | Slab lifts 95 mm, needs 220 mm above the rail. After the audit: headroom and hatch positions wait on joe-braun-FLOW's site measurements (D-600); D-536 | system-review.md:1388; audit sources: #173 comment 7936992884 item 5; #190; DEC D-502 |
| P-48 D-506 loading cut-out relay | Coil supply not designed | Contacts in the loading siding feeder. Logic level: n/a | Contacts must be rated above the district short (6 to 10 A) | system-review.md:1389; audit sources: DEC D-506 |
| P-49 Station e-stops ES1 to ES7 and the master (D-509, D-518) | No loop supply designed | Per Rev H: one NC contact in J2 (motor current) and one isolated contact in J6 (3.3 V, about 0.66 mA). Logic level: n/a | Nothing chosen. After the audit: KITT LINK shows e-stop states, indication only: station states from each Rev H's J6 over J5, plus a status contact on the master stop and the track power stop, never a stop path through the Pi (D-574, PQ-501 (a); D-509); one person for any testing (D-580; whether it also covers supervised delivery runs is to confirm); Ron's note: that person stays within reach of a hardwired e-stop | system-review.md:1390; audit sources: FS:574-583; PR160 pcb/board.py:83-88, :200-208 |
| **Power and protection** | | | | |
| P-50 Mains: test-track outlet; circuit N17 with four K receptacles at 2400 mm (full layout) | 120 V AC | n/a. Logic level: n/a | N17 breaker size not read; split advised. After the audit: the receptacle changes (K receptacles, N17 split) are not in the fit-out scope for now, against Ron's and the study's advice (D-542) | system-review.md:1396; audit sources: FS:143-152, :614-636 |
| P-51 GFCI devices (none chosen) | 120 V AC | n/a. Logic level: n/a | Required for the full layout (D-451); Class A 4 to 6 mA; count open (Q-129, Q-172, Q-174). After the audit: the floor-level fridge GFCI receptacle is not in the fit-out scope for now (D-542) | system-review.md:1397; audit sources: DEC D-331, D-451; SR:152-153 |
| P-52 Switched power bar (not chosen) | 120 V AC | n/a. Logic level: n/a | Grounded, own breaker proposed | system-review.md:1398; audit sources: POWER:21-36 |
| P-53 MEAN WELL GST40A12-P1J 12 V node supply | IEC C14 inlet, 90 to 264 V AC, inrush 35 A at 115 V; leakage 0.75 mA at 240 V | Output 12 V 3.34 A 40 W on a 1 m 16 AWG lead, P1J 2.1 x 5.5 mm centre positive. Logic level: n/a | Overload 105 to 150 % hiccup; OVP latches until re-plugged; -V not tied to FG; UL and CSA 62368-1. No C13 cord on any list | system-review.md:1399; audit sources: GST p.1-3 |
| P-54 Hut 0 Mega 2560 with psu_mega (not chosen) and psu_acc 5 V (not chosen) | psu_mega into the barrel, 7 to 12 V; LD1117S50 passes 125 C at 12 V with 200 mA load (repo derivation) | USB-B via 2107 #3; I2C PCA9685 0x43; Grove 125 kHz reader on Serial2; BD20 inputs. Logic level: 5 V | If psu_mega fails or feeds the 5V pin, the board falls onto or parallels the isolator's 100 mA | system-review.md:1400; audit sources: main hardware/parts/arduino-mega-2560.toml:24-28; main hardware/wiring/inventory.toml:270-303; main hardware/parts/grove-rfid-125khz.toml:23, :64-68 |
| **Open options** | | | | |
| P-55 Arduino Nano A000005 (Nano node, D-395) | 7 to 15 V on VIN or 5 V regulated on the 5V pin | 18 usable digital pins (A6, A7 analog only); one UART shared with USB; SPI D10 to D13; I2C A4/A5. Logic level: 5 V | Node pin map uses 18 of 18. After the audit: whether a Nano can meet the turnout node requirements, and its cost against the Mega, is evaluated for the D-525 report (D-539) | system-review.md:1406; audit sources: Arduino A000005 manual; NN:30-48 |
| P-56 MCP23017-E/SP I/O expander | Node 5 V | I2C 0x20; GPA7 and GPB7 output only. Logic level: 5 V | RESET on A3 with pull-down | system-review.md:1407; audit sources: NN:28, :47, :118-121 |
| P-57 Adafruit 815 PCA9685 board | VCC 3 to 5 V; V+ servo only | SCL, SDA (10 k pull-ups), OE (R7 10 k pull-down), 16 outputs via 220 ohm. Logic level: 3 to 5 V | OE pull-up must be 4.3 k or less per board and sit at the board end | system-review.md:1408; audit sources: Adafruit 815 pinouts page; main hardware/parts/adafruit-pca9685-815.toml:15-20 |
| P-58 MAX7219 or MAX7221 (item K) | V+ 4.0 to 5.5 V; up to 330 mA | DIN, CLK, LOAD or CS, DOUT (never high impedance). Logic level: VIH 3.5 V | No reset pin: keeps the last aspect while V+ is above about 2 V | system-review.md:1409; audit sources: IK:19-21, :32-55; SR:1162-1166 |
| P-59 MAX485 RS-485 transceiver | VCC 4.75 to 5.25 V | RO, RE_N, DE, DI, A, B. Logic level: VIH 2.0 V; RO VOH 3.5 V min at -4 mA | Not isolated; open-input fail-safe only | system-review.md:1410; audit sources: M485 p.1-2; main hardware/parts/max485.toml:9-17 |
| P-60 Isolated USB-to-RS-485 adapter at the Pi (not chosen) | Pi USB | USB; A, B, signal ground. Logic level: n/a | Unique serial number required (PR #122) | system-review.md:1411; audit sources: PR #122 docs/full-layout-block-control.md:249-251 |
| P-61 Route c listener adapter (KITT-built, not designed) | Own floating supply needed | Isolated CAN, listen-only; UART 115200 to CSB1 IO16/IO17. Logic level: CSB1 side 3.3 V | A 5 V adapter needs translation both ways (ESP32 VOH 2.64 V min is below AVR VIH 3.0 V). After the audit: no route c for now (D-587, PQ-103 (A)) | system-review.md:1412; audit sources: RC:17-24, :74-84; ESP32 Table 15 |
| **Cabling** | | | | |
| P-62 Cat5e plant with RJ45 to S-9.7.1.1 | None (12 V on its own cable, D-397) | Pin 1 CAN_H, 2 CAN_L, 3 CAN_GND, 6 CAN_SHIELD, 4/5 ALT, 7/8 power (unused); a two-jack node must pass 1 to 8 through. Logic level: CAN differential, 125 kbit/s | Segment up to 300 m less 6 m per node; at least 0.3 m between nodes; terminators 100 to 130 ohm, 220 mW or more. After the audit: the CAN cable pinout (JQ-14) waits for this report (D-584) | system-review.md:1418; audit sources: S971 sections 4, 5, 5.1, 7; TN971 2.2, 2.5, 3.1 |
| P-63 District track bus and feeders | CSB1 output (5000 mA firmware trip; DRV8874 6 A min, 10 A typ) | DCC on the rails. Logic level: Track voltage, bipolar | Drawn: 14 AWG bus, 22 AWG feeders under 300 mm ('common HO practice'). After the audit: 20 AWG accepted as the smallest DCC feeder where the Cirkitt check shows WARN (rating UNVERIFIED: confirm from the maker's datasheet for the cable bought), against Ron's advice of 18 AWG; 24 AWG stays a FAIL; 22 AWG was not picked (D-566) | system-review.md:1419; audit sources: TW:226-228, :263; main docs/cirkitt-designer.md:263-267, :537 |
| P-64 CAN terminators (120 ohm plugs) and the gateway RJ45 breakout | None | RJ45 or screw. Logic level: n/a | One terminator at each end only; SH-C30G internal plus breakout gives 40 ohm | system-review.md:1420; audit sources: TN971 3.1; CG:131; SR:299 |
