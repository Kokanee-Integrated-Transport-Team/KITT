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
