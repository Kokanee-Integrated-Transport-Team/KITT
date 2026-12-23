# Completeness check of the KITT stakeholder report, draft 3

Report checked: the draft 3 parts in rev3/out/ (0-front.md, A.md, B.md, C.md, D.md, E.md, Z.md), stamped 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7), decisions to D-612, `main` at 2c4fc6d (D-610). Checked by the whole-report consistency critic against completeness-2.md, rev3/decisions-D574-D612.md, questions.md (card answer column), handoff/ron.md:6 and each part log (A-log.md to E-log.md, Z-log.md, 0-front-log.md, with their Verification sections). No git command that changes anything was run; only the out/ part files and this file were edited.

## 1. Requirements and where draft 3 meets them

Status: Met; Partly met (the gap is in section 2); Waits on D-600.

| # | Requirement | Source | Where draft 3 meets it | Status |
|---|---|---|---|---|
| 1 | One full KITT summary report, after Phase 5 and joe-braun-FLOW's site information | D-525; D-600 | Whole report; status line states D-600; every site-dependent point marked "Waits on joe-braun-FLOW's site measurements (D-600)"; A.5.6 lists what the measurements must settle | Waits on D-600 (G1) |
| 2 | The basis of design | D-525 | A.3.1 to A.3.5 (A.3.2 adds D-577, D-580, D-582 and the D-574 to D-589 pointer row) | Met |
| 3 | System overview naming every component not yet defined | D-525 | A.4.3 summary (41 DECIDED, 23 PROPOSED, 38 NOT DEFINED of 102, recounted from Appendix 1); A.4.5 lists the 38; Appendix 1 | Met |
| 4 | Communication items to finalise, with a few solutions each | D-525 | D.2.1 to D.2.12 (answered items give the decision, open items point to their E.1 entry); E.1.2, E.1.3 | Met |
| 5 | Power items to finalise, with a few solutions each | D-525 | C.3.1 to C.3.10, C.3.11 summary; E.1.1 | Met |
| 6 | The 2026-12-15 electrical incident | D-525 | C.1.1 to C.1.3, Figure C1; A.1.3 | Met |
| 7 | Proposed mitigations for the incident | D-525 | C.1.4 to C.1.6, C.2.8 (finances.md C-4 states the protection parts as a conditional cost, no order recorded, D-596) | Met |
| 8 | Many meaningful, representative diagrams | D-525 | 13 drawn figures, 14 cited figures in fig/cited/ (6 CURRENT, 8 OUT OF DATE); every body citation of an OUT OF DATE cited figure now has the mark (fix 7) | Met; drawn figures not redrawn (G8) |
| 9 | Every option clear: how it works, pros, cons, effect | D-525 | Option tables kept for answered parts as the record (E.1, B.9, C.3, D.2); D-580 scope table in E.1.6 | Met |
| 10 | The full beer chain understood | D-525 | A.2 with D-574, D-583, D-589 worked in; Figure A2 and the step 3 figures marked OUT OF DATE in part | Met |
| 11 | Fail-safes and safety considerations understood | D-525 | C.4.1 to C.4.8 (D-574, D-579, D-583, D-587, D-589 worked in), executive summary safety points 1 to 4 | Met |
| 12 | Usable by the stakeholders to finalise outstanding items | D-525 | E.1 (open and answered entries), E.2 (29 open lines on 22 cards; 17 answered lines), E.3 (18 items), "Owner to confirm" | Met |
| 13 | Every "Wait for stakeholder report" card shown as an open question with options and Ron's advice | D-526, D-533 | E.1 entries and E.2: Q-194 (D-577), Q-195 PQ-402, PQ-406, PQ-408 (D-582), Q-193 PQ-301, PQ-305 (D-583), Q-189 JQ-14 to JQ-16 (D-584), Q-165 KQ-1 (D-585), Q-164 PQ-111 (D-589), and the earlier Wait cards | Met |
| 14 | Parts already answered shown with the open part | D-533 | "Already answered", "Partial answer" and "Answered" lines in E.1; partly-answered columns in A.2.7, A.3.5, A.4.6, A.5.8 | Met |
| 15 | Cards answered "Not yet" (Q-129, Q-131) shown as open | D-533 | C.3.5, C.3.10, C.3.11, E.1.1, E.2 | Met |
| 16 | System overview covers KITT LINK, Cirkitt and the whole codebase | D-564 (2) | Section B, brought to `main` 2c4fc6d; B.7 summary and Appendix 3 (excerpts 6 and 7 relocated at 2c4fc6d) | Met |
| 17 | Written for engineers who read code, with short excerpts | D-564 (2) | B.2, B.3, B.5, B.6, B.7, Appendix 3, glossary | Met |
| 18 | Software parts written for the O&M manual | D-564 (3) | O&M marks on each B chapter | Met |
| 19 | One O&M manual for both layouts | D-564 (4) | Listed once under "Owner to confirm" in E; A.1.6, A.4 intro, B.10, E.3 item 7 and the glossary point there | Partly met (G4) |
| 20 | Proposals and advice emphasise flexibility for growth | D-569 | Expansion (D-569) line on every entry with advice (short phrase where growth changes nothing); A.5.7 headroom table and items; D-582's expansion effect beside PQ-402 (A.5.7 item 2, C.3.4, E.1.1); D-581's own D-569 note (D.2.11, E.1.2); executive summary "Room to grow" | Met; the D-569 reading is to confirm (G7) |
| 21 | The owner's answers incorporated into the final draft | D-550 | Every row D-574 to D-612 that bears on a part is worked into the text where it belongs (each part log, Verification); front matter "What changed in draft 3" item 1 | Met |
| 22 | Physical possibility first; no option put as workable unless verified or UNVERIFIED | D-527 (as amended into D-525) | D-527 lines kept; new UNVERIFIED marks for D-579 (servo switching part and pin), D-583 (catches, in-place sensors, release path), D-585 (Serial1 to Serial3 pins, TBD62083 pull-downs), D-574 (status contacts, keyboard USB run), G13 (six strap pins) | Met |

## 2. Gaps G1 to G13

| Id | Gap | State in draft 3 | What closed it, or why it stays |
|---|---|---|---|
| G1 | joe-braun-FLOW's site material not received | Waits on D-600 | D-600: the measurements arrive 2026-12-23 (Vancouver) at the earliest, before the stakeholder meeting. Every dependent point (site material, rail height about 2.30 m and headroom D-536, hatch and station positions, cable runs at full size, the keyboard USB run of D-574, the PQ-405 scale drawing) is marked "Waits on joe-braun-FLOW's site measurements (D-600)" in the text and in the Site lines of E.1; it is not shown as a gap in the report |
| G2 | Per-part audit rows not reproduced | Closed | Appendix 4 (P-1 to P-64), with "After the audit" notes to D-612 |
| G3 | Register entries without an Expansion line | Closed | Every entry with advice has one; "No effect; the advice stands." where growth changes nothing |
| G4 | One O&M manual for both layouts is Ron's reading | Open | No confirming row to D-612. Listed once, E "Owner to confirm" item 1; needs the owner's answer |
| G5 | Report length | Open | The main body grew from 104,598 (draft 2 parts) to 110,967 words. The Expansion phrases, pointer tables and history cuts removed about 5,000 words, less than the 39 decision rows added. The part logs name structural cuts for Ron (section 5) |
| G6 | Some options in prose | Closed | Tables in place since draft 2; D-580 scope table added in E.1.6 |
| G7 | Readings of D-564 and D-569 not confirmed | Open | No confirming row to D-612. Listed once, E "Owner to confirm" item 2; every other place points there |
| G8 | Cited figures beside the report | Partly closed | 14 cited figures in fig/cited/, each with a verdict (6 CURRENT, 8 OUT OF DATE); every body citation of an OUT OF DATE one is now marked. The 13 drawn figures are not redrawn; the List of figures states the labels D-576 to D-612 overtook (A3 and E1 out of date; A1, A2, B2, B3, C2, C3, D1 in part) |
| G9 | Sections written from different bases | Closed | All parts at decisions to D-612; `main` cited at 2c4fc6d where re-read, 01e24ed elsewhere, each section naming which (front matter Basis); A.4.4's Cirkitt statements marked UNVERIFIED at 2c4fc6d |
| G10 | Advice repeated in short-form tables | Closed for advice; see section 5 | A.2.7, A.3.5, A.4.6, A.5.8, C.3.11, C.4.8 and the D.2 table point to the E.1 entry. This check made C.3.1 to C.3.6 and C.3.10 name their E.1 entry and keep only the conditions found nowhere else (fix 6), and made E.1.6 the one statement of D-580 (fix 5). Remaining parallel text: the B.5.5 and E.1.7 hard-limit values for Q-192 (B.5.5 checks them against the code) |
| G11 | Rows after draft 2's stamp not worked in | Closed | Rows D-574 to D-612 worked in at their entries (part logs, Verification). Rows after D-612 (D-613 onward) are outside the stamp |
| G12 | Executive summary longer than one page | Closed | 651 words (`wc -w` between its heading and Contents), against 892 in draft 2 |
| G13 | Node id strap count differed between D.2.5 and E.1.3 | Closed | Six straps, read as a binary node id, 64 ids, computed in D.2.5 from the CAN length-limited node count; covers 17 to 22 nodes plus growth (D-569). A.4.6, A.5.7, B.8, D.2, D.3.5, D.3.6, E.1.3, the glossary and Appendices 1, 2 and 4 use six and point to D.2.5; draft 2's five-strap figure is gone; "four" appears only for J-6 as drawn. The six Mega pins per node stay UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn |

Still open after D-612 and shown as open in every part: SAFETY card Q-187 for JQ-1 (12 V supply) and JQ-3 (brown-out); the D-580 scope (whether one person also covers supervised delivery runs that are not tests); every Wait item.

## 3. Word counts

Counted as whitespace-separated tokens (`wc -w`) on the out/ part files after this check's fixes. Z.md is split at its level 2 headings.

| Part | Draft 2 (rev3/parts) | Draft 3 |
|---|---|---|
| Front matter, to the end of the Contents | 3,955 | 3,384 |
| Executive summary (included above) | 892 | 651 |
| Contents (included above) | | 284 |
| Section A | 19,561 | 20,587 |
| Section B | 13,522 | 15,398 |
| Section C | 21,666 | 21,760 |
| Section D | 19,832 | 21,176 |
| Section E | 22,545 | 24,702 |
| Glossary | 3,517 | 3,960 |
| **Main body (front matter, A to E, glossary)** | **104,598** | **110,967** |
| List of figures | 2,012 | 3,109 |
| Appendix 1, component register | 3,894 | 5,159 |
| Appendix 2, links and power paths | 5,992 | 6,396 |
| Appendix 3, code excerpts | 1,348 | 1,575 |
| Appendix 4, parts | 6,056 | 6,487 |
| **Appendices 1 to 4** | **17,290** | **19,617** |
| Whole report | 123,900 | 133,693 |

The front matter's word count table (item 5 of "What changed in draft 3") was updated to these figures.

## 4. Findings and fixes of the consistency check

| # | Check | Finding | Fix (file, place) |
|---|---|---|---|
| 1 | (1) count between parts | A.4.2 and A.4.3 gave 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED "as at draft 2"; Appendix 1 has SA-29 (D-587) and SA-31 (D-585, D-584) DECIDED: 41, 23, 38 (recounted from the rows; by group, Detection and RFID 5, 0, 4) | A.md A.4.2 paragraph (41, 23, 38 from Appendix 1; Figure A3 drawn at 39, 25, 38 and marked OUT OF DATE in part; the four method-only items named); A.4.3 table Detection row and Total |
| 2 | (1) status between parts | Q-178 part 6: E.1.2 and E.2 show it open (Wait, partial answer D-587); Appendix 1 SA-29 said D-587 "answers" it and D.1.3, D.2.1 called that "Ron's reading" (no record holds it; the D and Z checks had already reclassed the parallel PAQ-3 reading as this report's) | Z.md SA-29: this report's reading, the card part stays open (E.1.2). D.md D.1.3 BD20 row, D.2.1 J-5 paragraph (Ron's draft 2 reading on J-5 kept as Ron's) and Status: this report's reading, Q-178 part 6 stays open. A.md A.3.5 Q-178 row likewise |
| 3 | (1) status between parts | A.4.6 Q-183 called PAQ-3's settlement "Ron's reading"; D.2.6, D.2.11, E.1.3 and E.2 say this report's reading, not confirmed by the owner | A.md A.4.6 Q-183 cell |
| 4 | (1) decision ids | E.2 gave Q-178 parts 6 and 7 as "Wait (D-533)" and Q-167 as "Wait (D-533)"; E.2's own rule gives the decision that records the Wait: D-541 (questions.md Q-178) and D-547 (questions.md Q-167; D.2 table already says D-547) | E.md E.2 three cells |
| 5 | (1), (3) D-580 and G10 | The D-580 answer (owner's words, Ron's reading, Ron's notes, open scope, wording PR) was stated in full in A.2.4, B.9, C.4.1 principle 5 and E.1.6. A.2.4 also labelled the open scope "Ron's reading", while the other parts give Ron's reading as one person for every test run and the scope as open | E.1.6 is now the one statement (gains D-441, D-509, "not yet written", item 9 (c) and "Until it merges, CLAUDE.md:56-58 stands" from B.9 and C.4.1, and the UNVERIFIED mark on the 30 m camera reach that only B.9 had). B.9, C.4.1 principle 5 and A.2.4 keep the rule, the e-stop reach safety point and the open scope, and point to E.1.6. C.4.8 Q-196 row and C.4.7 staffing row repointed |
| 6 | (3) G10 | C.3.1 to C.3.6 and C.3.10 repeated the advice of their E.1 entries with no pointer (completeness-2 critic note 1) | Each "Ron's advice" line names its E.1 entry; conditions found only in C (hut 0 reading on Q-132, PA-41) are marked "given here only"; the duplicated reason sentences that E.1 states are removed. C.3.9 (Q-130, no E.1 entry) unchanged |
| 7 | (1) figure verdicts | step3-beer-chain-safety.svg and csb1-pins.svg (now OUT OF DATE) and one mega-node-pinmap.svg and one csb1-pins.svg citation had no "(OUT OF DATE in part, see List of figures)" mark, though the List of figures says every citation has one (0-front-log For Ron 3; Z-log Not done 1) | Mark added: A.md A.2.1 (:102), A.4.1 (:307); C.md C.4.1 (:593), C.4.2 (:608); D.md D.2.6 (:302), D.3.3 (:489), D.3.6 checks (:610); E.md E.1.1 (:102), E.1.4 (:489) |
| 8 | (1) D-611 state | D.1.1 rule 2 said the CROR aspect logic "is being worked"; no row to D-612 records that the session started (E-log Verification 8; B.8 cites handoff/ron.md:6, not started at the last checkpoint) | D.md D.1.1: assigned to T-cror-signals, a dedicated session that starts after the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) reset (D-611) |
| 9 | (1) PR set wording | E.1.7 Status said "the Cirkitt set from D-537 is fully merged" (D-603's words), while #94, #96, #98, #120 and #97 (D-537 items) are not merged; A.4.4 and B.5.4 had been corrected to the approval order | E.md E.1.7 Status: "the Cirkitt PRs of the D-537 approval order are fully merged" |
| 10 | (6) time format | 15 times in E and one in B used "HH:MM UTC date, HH:MM Vancouver, UTC-7" (E-log Not fixed 2); B.5.4 gave "01:40 UTC" with no Vancouver time | All put in the D-358 form, for example "(D-589, 23:12 UTC 2026-12-22 (16:12 Vancouver, UTC-7))"; B: "01:40 UTC 2026-12-23 (18:40 Vancouver 2026-12-22, UTC-7)" |
| 11 | (6) wording | A.2.4 pointer used "his notes" for Ron | "Ron's notes" |
| 12 | Word counts | The front matter table predated the part checks' fixes and this check | 0-front.md table updated (section 3) |

Checked and found consistent (no change): node id straps six, 64 ids, pins UNVERIFIED, in every part (four only for J-6 as drawn); PR states (#245, #93 D-575; #243, #242 D-591; #248 D-595; #251, #244 D-597; #250 D-603; #252 D-604; #246 D-607; #247 D-610; #249 rebuilt from main, D-607) against the decision rows in every part; D-605 limits stated the same in A.1.4, B.1, B.6.2, the glossary and Figure B3's note; the open card list (Q-187 JQ-1, JQ-3 only) in A.4.6, E opening, E.1.3, E.2; E.2 counts (29 open lines, 22 cards, 16 S, 2 S and M, 10 M, 1 m; 17 answered lines; 1 open, 18 Wait, 2 not yet) against the executive summary and the table rows; A.4.5's 38 rows; cited figure verdicts (6 and 8) between the front matter and the List of figures; CSB1 cost ranges ($164.00 to $173.11 CAD, SR:3548; $173 to $190 CAD, D-384) each with its source; G4 and G7 appear once, as E "Owner to confirm", with pointers elsewhere; no figure, invoice or order number from finances.md beyond its F- and C- ids and the D-547 bench lot figures. Every section id (1,311 references), every "E.1.x, entry Q-nnn" pointer, every "E.3 item n" and every numbered item or step reference resolves; every Contents anchor resolves. Scan of all seven files after the fixes: ASCII only, no em-dash or en-dash, no form of the banned word, no "not only X but also Y" or "it's not X, it's Y" (the one "not only" is D-482's quoted rule), no emoji, every table row has its table's column count, every UTC time has its Vancouver time in the D-358 form, no "see draft 2" or stale stamp text (the one "Moved after the stamp" mention says that list was removed).

## 5. Not fixed (for Ron)

1. **G5 length.** The main body is 110,967 words, 6,369 more than draft 2's parts. Structural cuts named by the part logs, each for Ron's decision: drop the option tables and "Why it matters" text of answered parts in E.1, or turn E.2's answered table into a sentence (E-log Not done 1); move the B.5.4 PR table and B.10 item 17 to Appendix 3 (B-log Not done 1); move the C.3.3 and C.3.4 headroom tables or the C.2.8 step table to an appendix (C-log Not done 1); drop A.4.5's Group column, which Appendix 1 repeats (A-log Not done 1). An alternative is to issue the front matter, A.1, A.2, A.5.7, C.4 and E as the core review pack.
2. **Readings that rest on this report, not on a record.** Q-178 part 6 settled in substance by D-587 (A.3.5, C.2.3, D.1.3, D.2.1, E.1.2, SA-29); PAQ-3 and JQ-9 settled for the oval by D-585 (A.4.6, D.2.6, E.1.3, E.2); the D-580 scope options table (E.1.6). Each is labelled; the owner may confirm them with the Wait items. SA-29 and SA-31 are DECIDED in Appendix 1 on the A.4.2 rule (the answer fixes the arrangement); SA-07, SA-19, SA-36 and SA-45 stay NOT DEFINED (method only). Ron may judge either set differently, which moves the 41, 23, 38 counts.
3. **D-580 reading.** "One person for every test run, on the test oval and the full layout" is Ron's reading, to confirm with the owner (D-580 says so); it is stated at E.1.6 and is not on the "Owner to confirm" list, which holds G4 and G7 only as the task set it. Whether to add it there is Ron's call.
4. **Drawn figures** A1, A2, A3, B2, B3, C2, C3, D1 and E1 are not redrawn (G8). Figure A3's counts (39, 25, 38) and Figure E1's open items are at draft 2's state; the text now says so at A.4.2 and E opening.
5. **D.2.5 node count basis.** "The chain's length allowance stops growth at about 38 nodes ((300 - 71) / 6)" reads as a node total in the front matter and A.5.7 ("about 38 at most") but the formula gives added nodes. Six straps (64 ids) cover either reading; the wording should be settled from the D.2 reference figures.
6. **Q-192 hard limits** are listed in B.5.5 (checked against cirkitt_checks.py:125-148) and E.1.7 (from D-578). The values agree; one copy could become a pointer.
7. **C.3.2 heading** names only Q-187 JQ-1 though the subsection also states JQ-2 (decided) and JQ-3 (open); left to keep its anchor (C-log Not done 2).
8. **Appendix 3 excerpt 6** is kept as at 01e24ed with a label; on `main` at 2c4fc6d the code is check_short at cirkitt_checks.py:1086-1114 (Z-log 37). B.7's summary of excerpt 6 should say the same.
9. **Card states** come from decision rows and questions.md; the dashboard export (20:35 UTC (13:35 Vancouver, UTC-7) 2026-12-22) was not re-read, and meta/prs was not read (D-379).
10. **Rows after D-612** (D-613, D-614 and PRs #255 onward on the coordination branch) are outside the stamp. handoff/ron.md:6 at the current file records Bassam II's D-612 workers from 01:40 UTC 2026-12-23 (18:40 Vancouver 2026-12-22, UTC-7), after the stamp; B.5.4 cites it.
11. **Logs.** The part logs (A-log.md to Z-log.md) give word counts and line numbers from before this check; the figures in section 3 and the line numbers in section 4 supersede them.
