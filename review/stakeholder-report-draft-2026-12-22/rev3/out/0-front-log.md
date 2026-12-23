# Front matter, draft 3: change log

Input: rev3/parts/0-front.md (draft 2 front matter, 3,955 words, `wc -w`). Output: rev3/out/0-front.md (3,384 words; executive summary 651). Sources read: completeness-2.md, rev3/decisions-D574-D612.md, handoff/ron.md:107 and :125 to :129, finances.md (id format F-n, C-n only; no figures taken), the revised parts rev3/out/A.md to Z.md (headings, A.1 to A.2.1, A.4.1 to A.4.4, A.5.6 to A.5.8, D.2.5, D.3.3, E opening, E.2, E.3, List of figures) and their logs A-log.md to Z-log.md with the Verification sections. git log read only (cd1548e, 5611ae6, origin/main 2c4fc6d). No git command that changes anything was run; no file other than out/0-front.md and this log was written.

## Changes

1. Title: "draft 3".
2. Status: stamped 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7); decisions to D-612; main at 2c4fc6d after the #247 merge (D-610); answers worked in (D-550), Wait items stay open (D-526, D-533); D-600 marking rule; draft 2 kept with the owner (D-586); power ban stands. Draft 2's stamp text and the G1 "still awaiting" wording replaced by D-600.
3. "Moved after the stamp" list removed: every row in it (D-574, D-576 to D-584) is now worked into the parts (G11; each part log's Verification confirms).
4. "What changed in draft 2" replaced by "What changed in draft 3", nine items: (1) G11, with the card answers, the Wait answers and their partial answers, what stays open (Q-187 JQ-1 and JQ-3, the D-580 scope, every Wait item), the eleven merges with decision ids, #249 rebuild (D-607), process rows D-590, D-598, D-599, D-605, D-608, and D-586, D-596, D-600, D-611, D-612; (2) G13 at six straps, 64 ids, pins UNVERIFIED (D-527); (3) G1, D-536, D-600 marking; (4) G4 and G7 listed once in E "Owner to confirm"; (5) G5 and G10 with a word count table; (6) G12; (7) figures (List of figures verdicts after D-576 to D-612); (8) main at 2c4fc6d and the changed headings; (9) checks and logs.
5. How to read: answered-part marking in E.1 headings; "Owner to confirm" pointer; figure paragraph reworded so the List of figures holds where a text citation differs (see For Ron, item 3); section table rows A, E and Appendix 2 updated; identifier row added for finances.md F-n and C-n (cited in A.1.3, A.1.5, C.1.5, C.2.8); status phrase "Waits on joe-braun-FLOW's site measurements (D-600)" defined; times line notes both dates where they differ; names line points to A.1.4 for the D-598, D-599, D-605 roles.
6. Basis line: "Decisions to D-612, 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7)", then the sources in short (cd1548e for D-574 to D-612; main 2c4fc6d with each section naming its commit; finances.md; card states from decisions.md and questions.md, export not re-read; PR states from merge rows, meta/prs not read, D-379).
7. Executive summary (G12) rewritten, 892 to 651 words (`wc -w` between its heading and Contents): what KITT is and the four rules; where it stands (incident, D-215 and D-451, Phase 5 done to step 5 per handoff/ron.md:107, 38 of 102 NOT DEFINED, 16 of 123 links not possible, eleven merges with S58 to S61 and none touching the kitt code, firmware or CLAUDE.md per D.1.8); four safety points with D-583 (parts UNVERIFIED) and D-580 (one person, e-stop reach, scope open, CLAUDE.md:56-57 until a wording PR); decisions needed from E.2 (29 open lines, 22 cards, 18 with a SAFETY part; 1 open, 18 Wait, 2 Not yet; gates Q-181, Q-180, Q-170, Q-173; 17 parts answered since draft 2); site measurements (D-600, D-523, D-536, A.5.6); room to grow (fourth CSB1 or 8874 shield, relay pole, enclosure, D-582 effect, CAN to about 30 to 32 nodes, six straps, pins UNVERIFIED, the one advice change on PQ-405).
8. Contents regenerated from the level 2 and 3 headings of out/A.md to out/Z.md (script; GitHub anchor rule as draft 2). Only B.9 changed at this level ("Questions in this section"). The level 4 headings that changed (B.5.4, B.5.5, C.3.7, D.1.8, D.2.11) are not in the Contents, as in draft 2.

## Word counts (`wc -w` on the part files)

| Part | Draft 2 (rev3/parts) | Draft 3 (rev3/out) |
|---|---|---|
| Front matter to the end of the Contents | 3,955 | 3,384 |
| Executive summary (included) | 892 | 651 |
| A | 19,561 | 20,502 |
| B | 13,522 | 15,489 |
| C | 21,666 | 21,767 |
| D | 19,832 | 21,102 |
| E | 22,545 | 24,642 |
| Glossary | 3,517 | 3,960 |
| Main body | 104,598 | 110,846 |
| List of figures | 2,012 | 3,109 |
| Appendices 1 to 4 | 17,290 | 19,600 |

completeness-2.md gives 103,770 (assembly) and 104,329 (after the critic) for draft 2's assembled file; the 104,598 above is the sum of the part files, counted the same way as draft 3, so the comparison is like for like.

## Checks

- ASCII only; no em-dash or en-dash; no form of the banned word; no "not only" or "it's not"; no emoji; every table has a constant column count (script).
- Every UTC time has its Vancouver time in the D-358 form, with both dates where they differ.
- Every section id cited in the front matter exists as a heading in out/A.md to out/E.md (A.1.1, A.1.4, A.1.5, A.4.5, A.4.6, A.5, A.5.6, A.5.7, B.5.4, B.6.2, B.8, B.10, C.1, C.1.6, C.4.3, C.4.5, D.1.8, D.2.5, D.3.3, D.3.6, E.1.3, E.1.5, E.1.6, E.2, E.3 items 14 and 17).
- Counts taken from the parts: E.2 (29 lines, 22 cards, 16 S, 2 S and M, 10 M, 1 m; 1 open, 18 Wait, 2 not yet; 17 answered lines), D.3.3 (16 of 123 not possible), A.4.5 (38 NOT DEFINED), D.2.5 (six straps, 64 ids, about 30 to 32 nodes, about 38 at most), A.5.7 ($164 to $190 CAD per CSB1), List of figures (6 CURRENT, 8 OUT OF DATE).
- The eleven merges and their decision ids match rev3/decisions-D574-D612.md (D-575, D-591, D-595, D-597, D-603, D-604, D-607, D-610).
- No figure from finances.md, no invoice, order number or private ledger is cited (D-596).

## For Ron (not fixable in the front matter)

1. **Register counts disagree inside the report.** out/A.md A.4.2 and A.4.3 (and Figure A3) give 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED "as at draft 2"; out/Z.md Appendix 1 now has SA-29 (D-587) and SA-31 (D-585, D-584) DECIDED, 41, 23, 38 (Z-log Verification item 2). The executive summary states only the 38 NOT DEFINED, on which both agree. A.4.2 and A.4.3 should take 41, 23, 38, or SA-29 and SA-31 revert.
2. **G5 not met.** The main body grew from 104,598 to 110,846 words. The front matter is 571 words shorter, but each part grew (A +941, B +1,967, C +101, D +1,270, E +2,097, glossary +443). The part logs name structural cuts for a decision: drop the option tables and "Why it matters" text of answered parts in E (E-log Not done 1); move the B.5.4 PR table and B.10 item 17 to Appendix 3 (B-log Not done 1); move the C.3.3 and C.3.4 headroom tables or the C.2.8 step table to an appendix (C-log Not done 1); drop A.4.5's Group column (A-log Not done 1).
3. **OUT OF DATE marks at citations.** step3-beer-chain-safety.svg (A.2.1, C.4.1, C.4.2, E.1.4) and csb1-pins.svg (A.4.1, D.3.3, D.3.5, E.1.1) are now OUT OF DATE in the List of figures, but their citations in A, C, D and E have no "(OUT OF DATE in part, see List of figures)" mark (Z-log Not done 1; confirmed by grep). The front matter now says the List of figures holds where they differ; marking the citations would make that sentence unnecessary.
4. **Q-196 stated twice.** The D-580 answer text is in B.9 and in E.1.6 (B-log Not done 9), against G10.
5. **Readings left as this report's reading:** Q-178 part 6 settled in substance by D-587; PAQ-3 and JQ-9 settled for the oval by D-585; the D-580 scope options table in E.1.6. The executive summary does not rely on them.
6. **Figures not redrawn:** A1, A2, A3, B2, B3, C2, C3, D1 and E1 (List of figures, last column). The executive summary does not cite Figure E1, because it still draws the 17 answered parts as open.
7. **"Phase 5 done".** The summary says the paper evaluation is done to step 5 (handoff/ron.md:107 for steps 3 to 5; :218 and :252 for steps 2 and 1). D-600 sends the site measurements into the Phase 5 evaluation, so Phase 5 is not closed until they are taken in.
8. **D-611.** The front matter names the CROR signals task without saying it is running: no row read records that the session started (E-log Verification item 8). out/D.md D.1.1 rule 2 says the aspect logic "is being worked as task T-cror-signals (D-611)"; worth aligning with E.3 item 17.
9. **Rows after D-612.** The coordination branch has moved on (D-613 exists; Q-198 and PRs #255 to #260 appear in git log after the stamp). They are outside this draft's stamp and are not mentioned.
