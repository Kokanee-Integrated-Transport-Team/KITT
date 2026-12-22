# Completeness check of the KITT stakeholder report, first draft

Report checked: kitt-stakeholder-report-draft.md, assembled at about 21:35 UTC 2026-12-22 (14:35 Vancouver, UTC-7) from sec-A-final.md to sec-E-final.md. All five sections were present; none is missing. Requirements are taken from the decision rows D-525, D-526, D-527, D-533, D-550, D-564 and D-569 in decisions.md on the coordination branch, and from the assembly task. Facts in the report are as the section finals state them after their own independent checks; the assembler re-checked only the points named under "Checks made at assembly".

## 1. Requirements and where the report meets them

Status: Met; Partly met (a gap is listed in section 3); Gap.

| # | Requirement | Source | Where the report meets it | Status |
|---|---|---|---|---|
| 1 | One full KITT summary report, written after Phase 5 and joe-braun-FLOW's site information | D-525 | Whole report; executive summary; status line names the missing site material; A.5.6 lists what the site material must settle | Partly met (gap G1) |
| 2 | The basis of design | D-525 | A.3: delivery basis of design and its check (A.3.1), standing decisions (A.3.2), layout rules L1 to L22 (A.3.3), key design figures (A.3.4), open items (A.3.5) | Met |
| 3 | A system overview naming every component not yet defined | D-525 | A.4.3 component register (102 items: 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED); A.4.5 lists the 38 NOT DEFINED items in one place; Figures A1 and A3 | Met |
| 4 | Communication items to finalise, with a few solutions each | D-525 | D.2.1 to D.2.12, each with an option table (how it works, pros, cons, effect, D-527 status), Ron's advice, an expansion line and the card status; register E.1.1 to E.1.3 | Met |
| 5 | Power items to finalise, with a few solutions each | D-525 | C.3.1 to C.3.10 with option tables, D-527 status and expansion lines; C.3.11 summary; register E.1.1 | Met |
| 6 | The 2026-12-15 electrical incident | D-525 | C.1.1 (what happened), C.1.2 (what was connected and damaged), C.1.3 (cause as recorded, what is UNVERIFIED), Figure C1; summary in A.1.3 | Met |
| 7 | Proposed mitigations for the incident | D-525 | C.1.4 (decisions since), C.1.5 (mitigations M1 to M14 with status), C.1.6 (the same fault after power returns), C.2.8 (before the first power-on) | Met |
| 8 | Many diagrams, meaningful and representative | D-525 | 13 figures drawn for the report (A1 to A3, B1 to B3, C1 to C3, D1 to D3, E1), each embedded where it is used, and 14 existing repository figures cited by path; List of figures | Met (see gap G8 on the cited figures) |
| 9 | Every option very clear: how it works, pros, cons, effect on the rest of the design | D-525 | Option tables with those columns in B.5.5, B.9, C.3, D.2 and E.1; register entries point to the one full table for each question | Met, with exceptions noted in gap G6 |
| 10 | Everyone understands the full beer chain | D-525 | A.2 (one paragraph, eleven steps, who commands what, what a person confirms, test oval against full size, gaps, open items); Figure A2; step 3 sequence and safety figures cited | Met |
| 11 | Everyone understands the fail-safes and safety considerations | D-525 | C.4.1 principles, C.4.2 layers (Figure C3), C.4.3 stops that work without the Pi, C.4.4 every interlock, C.4.5 pinch and fall hazards, C.4.6 single points of failure, C.4.7 what a person confirms, C.4.8 related open safety cards; A.2.6; executive summary | Met |
| 12 | Usable by the stakeholders to finalise outstanding items | D-525 | Section E: register E.1 (43 items), one-line summary E.2 with severity and blocks, deferred items E.3, dependency map Figure E1 | Met |
| 13 | Every card answered "Wait for stakeholder report", alone or with other picks, shown as an open question with its options and Ron's advice | D-526, D-533 | E.1: Q-162 PQ-118, Q-167 PQ-112, Q-169, Q-170, Q-173 question 10, Q-175, Q-178 parts 6 and 7, Q-180, Q-181, Q-183 (PAQ-2, PAQ-3, PAQ-4 with JQ-17 and JQ-18, D-539), Q-184 (PAQ-6, PAQ-8), Q-190 | Met |
| 14 | Parts already answered shown with the open part | D-533 | "Already answered" line in every E.1 entry (for example D-531 on Q-175, D-532 on Q-169, D-546 on Q-173, D-547 on Q-167, D-551 on Q-180, D-553 and D-544 on Q-162) | Met |
| 15 | Q-190 held open, with the owner's row for (b) 8 turnouts and the later "wait until the stakeholder report" both shown | Task; D-568 | E.1.5 Q-190 "Partial answer, shown as open"; D.2.11; E.2; executive summary | Met |
| 16 | Cards answered "Not yet" whose question stands (Q-129, Q-131) shown as open | Section E rule; D-533 spirit | C.3.5, C.3.10, E.1.1, E.2 | Met |
| 17 | Physical connection audit: power input and every data port of every board, module, supply, isolator, hub, adapter and cable, from datasheets or the part | D-527 (1) | D.3.1 rule, D.3.2 method and sources, D.3.3 counts (64 parts, 123 links); the per-part rows are cited (system-review.md:1314-1420), not reproduced | Partly met (gap G2) |
| 18 | Every proposed link and power path checked end to end, across the whole system | D-527 (1) | D.3.4 (every link and power path with its verdict, including rows later steps added), Figures D2 and D3 | Met |
| 19 | No option put as workable unless its physical connections are verified or marked UNVERIFIED | D-527 (2) | D-527 columns or lines in C.3, D.2 and E.1; ten E.1 entries that had none now have a "Physical status (D-527), added at assembly" line; D.3.5 lists what must be checked on parts before any purchase; D.3.6 relates the audit to the open decisions | Met |
| 20 | The audit and its diagrams are a section of the report | D-527 (3) | D.3 with Figures D2 and D3, and the physical audit figures cited by path | Met |
| 21 | Physical possibility first, stated so future readers understand it | D-527 (4) | D.3.1 quotes the owner's words in full; A.1.1 rule 4; executive summary | Met |
| 22 | System overview covers KITT LINK, Cirkitt and the whole codebase | D-564 (2) | Section B: B.1 in brief, B.2 repository map (Figure B1), B.3 runtime (Figure B2), B.4 KITT LINK, B.5 Cirkitt, B.6 tests and change process (Figure B3), B.7 code excerpts, B.8 what is not built | Met |
| 23 | Written for mechanical and electrical engineers who read code: structure, what each part does, how they talk, where the safety logic lives, how to run and test, short code excerpts | D-564 (2) | B.2 (structure), B.3.1 and B.3.2 (what runs where, how they talk), B.3.3 (serial port owners), B.3.4 (where safety logic lives and must not), B.3.1 and B.5.2 (how to start and run), B.6.1 (tests), B.7 (excerpts); software terms in the glossary | Met |
| 24 | Software parts written so they can be lifted into the O&M manual | D-564 (3) | Each B chapter is marked "O&M: shared", "O&M: shared, update at full size" or "Report only" | Met |
| 25 | One O&M manual for the test layout and the full size (Ron's reading, to confirm) | D-564 (4) | B opening, B.10 item 9, E.3 item 7, glossary "O&M manual" | Partly met (gap G4) |
| 26 | Proposals and advice emphasise flexibility for future expansion of the full layout | D-569 | "Expansion (D-569)" lines in C.3, D.2, B.9 and B.5.5, and in 15 E.1 entries; A.5.7 | Partly met (gap G3) |
| 27 | First draft shows every open card as open; the final draft takes the owner's answers | D-550 | Status line; How to read; E | Met |
| 28 | Title, status line, "How to read this report" | Task | Front matter, with the identifier and citation table and the status words | Met |
| 29 | One-page executive summary | Task | About 660 words: what KITT is, where it stands, four safety points, decisions needed by severity with a pointer to E.2 | Met |
| 30 | Table of contents | Task | "Contents", section and subsection level, with links | Met |
| 31 | Sections A to E in order, consistent numbering | Task | A to E unchanged in order; B's glossary merged into the combined glossary, so B.11 became B.10 | Met |
| 32 | Cross-references fixed (sections and figures) | Task | Every "the ... section of this report" replaced by a section number (nine places); layout study figure numbers qualified; Section E's subject map confirmed; a scan finds no reference to a section or figure that does not exist | Met |
| 33 | Duplicate explanations reduced to one, with a pointer; no other content dropped | Task | See section 2 | Met |
| 34 | Terms used consistently | Task | One glossary; each section's term list names the glossary entries; "test track" changed to "test oval" outside quotations (five places), with the older name noted in the glossary | Met |
| 35 | Combined glossary and list of figures | Task | Glossary (102 entries from the A, C and D term tables, B's glossary and E's abbreviations); List of figures (13 drawn, 14 cited) | Met |
| 36 | Final scan: no em-dash, en-dash, the banned word in any form, emoji, email address or local path | Task | Scan run on the final file: none found (one instance of the banned word in the assembler's own figure-list text was found and reworded) | Met |

## 2. What was merged or reduced at assembly

1. Register entries in E.1 whose question already has a full option table in Section B, C or D now name the options and point to that table, keeping the question, severity, reason, Ron's advice, answered parts, blocks and expansion lines. Tables replaced: Q-181 PAQ-1 (C.3.1), Q-164 PQ-104 (C.3.7), PQ-111 = PAQ-2 (D.2.3), PQ-116 (D.2.12), Q-194 PQ-404 (C.3.6), Q-129 (C.3.5), Q-195 PQ-402 (C.3.4), PQ-406 (C.3.3), PQ-408 (D.2.9), Q-163 PQ-103 (D.2.2), PQ-115 (D.2.1), Q-187 JQ-1 (C.3.2), Q-165 PQ-110 = PAQ-3 = JQ-9 and Q-167 PQ-112 = JQ-10 (D.2.6), Q-193 PQ-305 (D.2.8), Q-196 PQ-502 (B.9), Q-192 (B.5.5); rows for JQ-14 and JQ-15 (D.2.4, D.2.5), PAQ-6 (D.2.7), and PQ-501, PQ-503 and PQ-504 (D.2.10, B.9). Before each was removed it was compared with the table it points to. Facts found only in the register were moved: P-12 and PA-58 into C.3.4 option (b); "CSB1 revision and +3V3 current UNVERIFIED" into the PQ-103 pointer; the $57.70 CAD shield price into the PQ-111 pointer. The register's camera citation L-99 was not moved: L-99 is the camera on the beer train, not route cameras.
2. B.9's PQ-501 table, a second copy of D.2.10, now points to D.2.10 (which also has the D-527 column); B.9 keeps Ron's advice and its expansion paragraph.
3. The term tables of A, C and D, B.10 (glossary) and E's abbreviations paragraph were merged into one glossary. Each section keeps a one-line list of the terms it relies on.
4. The status and identifier paragraphs repeated at the start of A, B, C and D were reduced to their section-specific basis; the shared parts are in "How to read this report".
5. Kept on purpose: A's short open-question tables (A.2.7, A.3.5, A.4.6, A.5.8), now headed "Short form" with a pointer to E.1, because they serve the system overview; E.2's one-line summary; A.1.3's short incident account with a pointer to C.1.

## 3. Gaps

### Small gaps fixed at assembly

1. A.4.6 gave the card's first advice for PQ-111 ("(a) if the shield passes") and PQ-110 ("(c) if the loop budget holds"); D.2.3, D.2.6 and E.1 give the current advice (PAQ-2 (b) for the test oval; HSU readers on Serial1 to Serial3). A.4.6 now gives both and marks the current one. C.3.7 had the same outdated PQ-111 advice and was corrected the same way.
2. B.9 Q-196 option (c) gave a route of about 72 m; the register gave about 78 m of main on revision 2. Both figures are sourced (237 ft at D-523, system-review.md:3996; about 255 ft on revision 2, layout study 6.3b). B.9 now gives both.
3. PR #93 moved on after Section B was written: Ron's re-check at 04cee58 (21:08 UTC, 14:08 Vancouver, UTC-7) found changes needed (N1 SAFETY blocker, N2), and round 2 is at 0a186a8 (GitHub read at 21:29 UTC, 14:29 Vancouver, UTC-7). B.5.4 and B.10 item 2 updated, citing review/pr93-245-review-2026-12-22.md.
4. C.4.1 item 5 said the test oval needs no e-stop without Ron's reading (P5-502) that D-441 and D-509 apply there too; the reading and its "to confirm" are now stated, with a pointer to A.1.2.
5. Ten register entries with hardware options had no physical status line (D-527 (2)). Each now has one, from the sources named: Q-164 PQ-117, Q-131, Q-187 JQ-2 and JQ-3, Q-165 PQ-108, PQ-121 and KQ-1, Q-178 part 7, Q-193 PQ-303 and PQ-304, Q-197 PQ-306, Q-162 PQ-118, Q-190. Where the sources state no verdict the line says UNVERIFIED.
6. E.1 Q-131 listed its options without pros and cons; it now points to C.3.10, which has them.
7. Nine vague references ("the safety section of this report" and similar) replaced by section numbers; Section E's subject map, written "to confirm when the report is assembled", confirmed and extended with B.9 and B.5.5.
8. Layout study figure numbers in E.1.5 and A.4.3 qualified as "layout study Figure n", with the file path where needed; two bare figure file names in A and D given their full repository paths.
9. Figure A1 (system overview) is now shown in A.1.1, before Figure A2, so the figures appear in number order; A.4.1 refers back to it.

### Large gaps, not fixed here

| Id | Gap | Why it matters | What would close it |
|---|---|---|---|
| G1 | joe-braun-FLOW's site material for the full-size layout has not been received (D-525). The full-size parts (A.5, D.2.7, D.2.9, C.3.3, C.3.4, E.1.5) rest on the preliminary floor plan (D-519) and the layout study | D-525 places the report after that material; route, enclosure position, receptacles, cable routes and anchors may change | Take the material into the final draft; A.5.6 lists what it must settle |
| G2 | The per-part audit rows (P-1 to P-64: power input, connectors, voltages, currents, data ports) are cited, not reproduced. D.3.4 reproduces the links | D-527 (3) asks for the audit to be a section of the report; a stakeholder reading the report alone cannot see each part's ports | Add the part table as an appendix in the final draft, or the owner confirms that the citation of system-review.md:1314-1420 is enough |
| G3 | 17 register entries have no "Expansion (D-569)" line and their topic sections do not give one either: Q-164 PQ-117 and PQ-123, Q-131, Q-195 PQ-407, Q-178 parts 6 and 7, Q-166 PQ-120, Q-187 JQ-2 and JQ-3, Q-165 (PQ-108, PQ-121, KQ-1), Q-180, Q-193 PQ-301, PQ-303 and PQ-304, Q-197 PQ-306, Q-169, Q-173 question 10, Q-162 PQ-118. Section E's convention is that the line appears only where expansion changes the picture, so the check is not shown for these | D-569 asks that every proposal and piece of advice be checked against growth; an absent line does not show that the check was made | Add a one-line expansion result to each (most will read "no effect on growth; advice unchanged"), with the reason |
| G4 | The reading that one O&M manual covers both the test oval and the full layout (D-564 (4)) is Ron's reading, to confirm. No card asks it | The O&M structure, and which parts of B are marked shared, depend on it | Add it to the owner's answers for the final draft, or put it on a card |
| G5 | The report is about 79,000 words. D-525 asks for detailed stakeholder review | Readers may not reach Section E | For the final draft, move the long tables (A.4.3 register, D.3.4 link table, B.7 code excerpts) to appendices, or issue A, C.4 and E as the core review pack with the rest as reference |
| G6 | Some options are in prose rather than a table with pros, cons and effect: Q-164 PQ-123 (settled in substance by D-567), Q-173 question 10 (a factual question: does a survey exist), and the "Other parts" paragraphs of C.3.7 (PQ-111 and PQ-117, which have tables in D.2.3 and E.1.1) | D-525 asks that every option be very clear | Accept these as they are, or add short tables in the final draft |
| G7 | The readings of D-564 and D-569, and several D-ids the sections cite as "to confirm with a dashboard row", are not yet confirmed rows | The report builds on them | Confirm with dashboard rows before the final draft |
| G8 | 14 existing figures are cited by repository path and are not in the report's figure folder (List of figures) | A reader of the file alone cannot open them | Copy them beside the report for the final draft, after checking each still shows the current design |
| G9 | The section finals were written from slightly different bases: A at coordination d695e1c and main 01e24ed; B at coordination acac136 and main 01e24ed; C citing code at 8f52c19 (unchanged at 01e24ed); E from the dashboard export of 20:35 UTC. "How to read this report" states this | A later change to a card or a PR after those times is not in this draft | Re-read cards and PR states when the final draft is assembled |
| G10 | Short-form tables in A (A.2.7, A.3.5, A.4.6, A.5.8) and the summary E.2 repeat Ron's advice from E.1, C.3 and D.2. Two disagreements were found and fixed (gap fix 1) | When the owner answers, every copy must change together | Update all copies in the final draft from E.1, or reduce the A tables to pointers |

## 4. Checks made at assembly

- Decision rows D-525, D-526, D-527, D-533, D-550, D-564, D-566 to D-571 read in decisions.md.
- Dashboard export: 189 cards; 13 cards open (Q-163 to Q-166, Q-187, Q-189, Q-190, Q-192 to Q-197); Q-129 and Q-131 "not yet"; Q-010, Q-044, Q-130, Q-132 deferred or conditional and Q-058 needs-vote (all in E.3). The 26 cards in E.2 match the open, "not yet" and "Wait for stakeholder report" cards.
- Owner's answer rows: the latest are Q-191 (20:13 UTC), Q-190 (20:14 UTC) and Q-188 (20:17 UTC), all reflected (D-566, D-568, D-567).
- E.2 counts recomputed from the table: 43 lines, 25 S, 14 M, 3 m, 1 "M, S".
- GitHub, read only, 21:29 UTC: #93 open at 0a186a8; #242 open at 388ef24; #244 open at 08a9ec9; #250 open at 0425bd6; #189 open at 681375a; #160 open at a6d956c; #127 open at 0e82468.
- Route length figures checked in the layout study (about 237 ft distinct main at D-523, study line 33; about 255 ft on revision 2, study line 576). L-99 checked in system-review.md:1531.
- All 13 figures parse as XML; each has a title, labelled parts and a legend or key; A1, A2, B2, C1, C2, D1, D2 and E1 include a "schematic, not to scale" note; A3, B1, B3, C3 and D3 are status, folder, process and chart figures where scale does not apply.
- Final scan of the report: no em-dash, en-dash, banned word, emoji or other non-ASCII character, email address or local file path.
