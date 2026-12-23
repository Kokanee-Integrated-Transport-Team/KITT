# Part Z, draft 3: change log

Input rev3/parts/Z.md; output rev3/out/Z.md. Decisions read: rev3/decisions-D574-D612.md (D-574 to D-612). Code read on origin/main at 2c4fc6d (the #247 merge, D-610) with git show and git diff, read only. Figures read: the SVG text of fig/ and fig/cited/. All headings unchanged; every SA, L, P, J, BC, HW and P5 row kept (102, 123, 64, 15). Scan of the output: ASCII only, no em-dash or en-dash, no form of the banned word, every table has a consistent column count.

Word counts (wc -w, whitespace tokens): whole part 22,819 before, 26,374 after. Glossary 3,517 to 3,914; List of figures 2,012 to 3,074; Appendix 1 3,894 to 5,045; Appendix 2 5,992 to 6,289; Appendix 3 1,348 to 1,575; Appendix 4 6,056 to 6,477.

## Changes

### Glossary
1. New "Approval at the head" (D-605, D-606, D-607; owner keeps SAFETY, MAJOR, CLAUDE.md, power, hardware and GitHub-settings PRs).
2. New "Developer mode" (D-217, D-574 PQ-504 (a), C49 merged D-604, D-497); source main link_admin.py:43-82.
3. New "CROR" (D-245, D-611).
4. "Merge queue": Bassam II queues after Ron's review and the approval at the head (D-599).
5. "Cirkitt": developer mode only inside KITT LINK (D-604); loose thresholds refused (S61; D-578, D-603).
6. "BD20": test oval BD20s report through the turnout Megas on CAN (D-587 PQ-115 (a)).
7. "District": D-589 PQ-123 (a), PQ-116 (a), PQ-117 (b).
8. "HSU": D-585 PQ-110 (a).
9. "Keep-alive": D-579 JQ-2 (a); D-585 PQ-121 (a).
10. "Latch": booster restore at the booster's reset button (D-589 PQ-104 (b)).
11. "Latch, lined" and "Route c": D-587 PQ-103 (A).
12. "Signal head": D-581 PQ-120 (b); CROR (D-611).
13. "Test oval": D-582 PQ-407 (b).
14. "Turnout node": six id straps, 64 ids, pins UNVERIFIED (G13; D.2.5; D-527).
15. "O&M manual": "to confirm" replaced by a pointer to Section E's Owner to confirm line (G4).

### List of figures
16. Drawn figures: new column "State after D-576 to D-612" with what each figure's labels now miss. A1 (D-580, D-579, D-587, D-585), A2 (D-574), A3 (counts 43/23/36 and cards answered), B1 (main now 2c4fc6d; 18 cirkitt_*.py modules), B2 (D-574, D-604), B3 (D-599, D-605), C2 (D-589), C3 (D-589, D-579), D1 (D-587, D-585, D-589), D2 (D-600), E1 (all answers D-574 to D-589; its "Q-190 (held open)" label). C1 and D3: no change.
17. Cited figures intro: re-read against D-576 to D-612; now 6 CURRENT, 8 OUT OF DATE.
18. step3-beer-chain-safety.svg: CURRENT to OUT OF DATE on D-583 (fridge "via Pi only" and wall lift PQ-304 labels).
19. csb1-pins.svg: CURRENT to OUT OF DATE in part on D-587 (route c drawn as a proposal); Q-194 Wait (D-577).
20. step3-beer-chain-sequence.svg: "after the stamp" removed; D-580 note on the two-people footnote; keyboard run waits on D-600; S6 still open as a part (D-583).
21. step5-kitt-link-roles.svg: developer gate now built (C49, D-604); Q-164 answered (D-589); merges to 2c4fc6d.
22. step5-operator-day.svg: PQ-502 answered by D-580 (scope to confirm).
23. data-links.svg: added D-587 (route c, PQ-115) and D-585 (HSU); PQ-113 already answered by D-544.
24. mega-node-pinmap.svg: added D-585, D-579 and the six straps against the four drawn on A8 to A11 (G13).
25. fig8, isolation-domains, power-tree, main-track-plan, step4-phase1-wiring, step4-districts-and-buses: card states moved to Wait or answered (D-577, D-579, D-582, D-584, D-589); D-600 on geometry and run lengths. fig8's "Ron advises (b)" replaced by the D-569 advice (scale drawing, (a) if it fits), which E.1.5 holds.

### Appendix 1
26. Status changes: SA-07 NOT DEFINED to DECIDED (D-589 PQ-104 (b)); SA-19 NOT DEFINED to DECIDED (D-579); SA-29 PROPOSED to DECIDED (D-587); SA-31 PROPOSED to DECIDED (D-585, D-584). New counts 43 DECIDED, 23 PROPOSED, 36 NOT DEFINED (computed from the rows).
27. SA-36 and SA-45 stay NOT DEFINED: D-583 sets the rule (PQ-303 (a), PQ-304 (a)) but no part or method; stated in the rows with A.4.2.
28. Wait states added to bases: SA-03, SA-18, SA-35 (D-582); SA-05 (D-589); SA-06, SA-27, SA-77 (D-577); SA-34, SA-48 (D-583); SA-15 JQ-14 to JQ-16 (D-584); SA-18, SA-20 JQ-1 and JQ-3 open (D-579).
29. Other decisions worked in: SA-01, SA-14 (D-582); SA-02, SA-85 (D-589, D-587); SA-08, SA-17 (D-589, D-587, D-581); SA-23, SA-24 (D-585, D-611); SA-30 (D-584); SA-49 (D-583); SA-59 (D-574); SA-73, SA-74, SA-78 (D-574 PQ-501 (a)); SA-83 (D-574; link_system.py lines moved to :356, :403 at 2c4fc6d); SA-84 (every merge D-575 to D-610, #249 rebuild D-607, D-612 open work); SA-89 (G13, D-579, D-587, D-611); SA-100 (D-580).
30. G13: SA-15 and SA-89 use six straps, 64 ids (D.2.5), pins UNVERIFIED (D-527).
31. D-600: SA-10, SA-46, SA-50, SA-56, SA-59, SA-63 marked "waits on joe-braun-FLOW's site measurements (D-600)".
32. Software group: one line under the heading that SA-83 and SA-84 are at 2c4fc6d and the other rows' files are unchanged since 01e24ed (git diff).

### Appendix 2
33. Route c rows L-29, L-32: not used for now (D-587). L-25 PQ-111 Wait (D-589). L-43, L-44, J-20, J-21: JQ-14, JQ-16 Wait (D-584). L-45, L-46, J-14, J-15: HSU chosen (D-585). L-47: D-585 PQ-108 (a). L-50: D-587. L-53: D-579. L-54: D-585 PQ-121 (a). BC-301: D-583. BC-308, HW-3: D-574. P5-420: D-582. HW-6: D-574.
34. D-600: L-20, L-86, L-87 (with D-536), L-88 (rail height), and the cabling group's growth note (L-117 to L-123).
35. G13: J-6 row and the last growth note give six straps; turnout node growth note says the two straps and the D-579 servo pin come out of the 19 free pins (servo pin count UNVERIFIED).

### Appendix 3
36. Intro: excerpts checked again at 2c4fc6d; files of excerpts 1 to 5 and 8 unchanged since 01e24ed.
37. Excerpt 6 marked: changed on main by S58 (#242, d8878c8) and S61 (#250, d1eee08); now cirkitt_checks.py:1086-1114 (excerpt lines at :1102-1114), short_margin setting at :134-135. The old excerpt text is kept, labelled as at 01e24ed.
38. Excerpt 7 marked: text unchanged, moved to test_cirkitt_checks.py:1564-1573 (signal test :1575-1578, class :1536, list :1541).

### Appendix 4
39. "After the audit" additions: P-8 (D-600), P-10 (D-582), P-11 (D-589 PQ-104 (b)), P-12 (D-589), P-14 (D-589 PQ-116 (a)), P-15 (D-585, G13), P-19 (D-584), P-21 (D-585, D-584), P-23 (D-585), P-25 (D-587), P-26 and P-29 (D-579, D-585), P-28 (D-585), P-43 (D-583 PQ-303 (a)), P-46 (D-583 PQ-304 (a)), P-47 (D-600, D-536), P-49 (D-580), P-61 (D-587), P-62 (D-584). Intro: csb1-pins.svg now marked OUT OF DATE in part.

## Not done (for Ron)

1. Other parts must follow these Z changes: A.4.3 counts (43, 23, 36) and A.4.5 (SA-07 and SA-19 leave the NOT DEFINED list, 36 items); every body citation of step3-beer-chain-safety.svg (A.2.1, C.4.1, C.4.2, E.1.4) and csb1-pins.svg (A.4.1, D.3.3, D.3.5, E.1.1) needs "(OUT OF DATE in part, see List of figures)"; the front matter's figure count (8 CURRENT, 6 OUT OF DATE) is now 6 and 8; B.7's summary of excerpt 6 (SHORT_MARGIN) is out of date on main.
2. Drawn figures A1, A2, A3, B2, B3, C2, C3, D1 and E1 are not redrawn; the List of figures says what each misses. Redraw or caption is Ron's decision. E1's "Q-190 (held open)" and data-links.svg's "PQ-113 open" were already stale before D-574.
3. Whether the merged Cirkitt checks (S58, S59, S60, S61, C45, #251) close any part of P5-511 is marked UNVERIFIED in SA-84; settling it needs Ron's review records against system-review.md:3643.
4. SA-29's reading that D-587 answers the D-541 (6) question (and Q-178 part 6 on Figure E1) is this report's reading, not a recorded decision.
5. step3-beer-chain-sequence.svg step 18 ("Gondola at top and empty, PA-10: via Pi only"): whether D-583's "every transfer point" covers the unloader-to-gondola transfer is not stated in D-583; not marked as out of date.
6. SA-36 and SA-45 kept NOT DEFINED under A.4.2 because D-583 names a rule, not a part or method; Ron may judge them DECIDED.
7. SA-83's "track:main stale current" statement rests on handoff/ron.md:128 (follow-up 9 (b) not yet written) and on no merge D-575 to D-610 naming it; the GUI text itself was not re-read at 2c4fc6d. The link_system.py negative-age lines were read at 2c4fc6d.
8. meta/prs not read (D-379); PR states come from decisions.md D-575 to D-610 and the merge commits on origin/main.
9. G5: Z has no "no effect" Expansion lines to shorten. The glossary grew by 397 words (new terms and decision notes, kept short); the List of figures and appendices grew because the task asks for their rows to be updated.
10. D-580's scope and the CLAUDE.md wording PR are open; Z states the open scope at SA-100, P-49 and the two figure notes and does not list it as an owner-to-confirm item (E holds that list).

## Verification

Adversarial check of out/Z.md against parts/Z.md (word diff of every changed line), rev3/decisions-D574-D612.md, decisions.md, questions.md, system-review.md, finances.md, out/A.md (A.4.2, A.4.5), out/D.md (D.2.5), out/E.md, the cited SVG labels and main at 2c4fc6d (git show, read only). Each finding below was confirmed against its source and fixed in out/Z.md only.

1. Status regrade broke A.4.2 (status, cross-part). SA-07 and SA-19 were moved to DECIDED, but D-589 (PQ-104 (b)) and D-579 (JQ-2 (a)) choose a method, not a part or design; A.4.2 (out/A.md:328) keeps such items NOT DEFINED, A.4.5 still lists both, and Z itself kept SA-36 and SA-45 NOT DEFINED on the same rule. Fix: SA-07 and SA-19 back to NOT DEFINED with "Method chosen" and "(A.4.2)"; SA-07 regains draft 2's "Nothing latches or reports a booster trip yet". SA-29 (D-587) and SA-31 (D-585, D-584) stay DECIDED (the arrangement is fixed, the card answered). Counts recomputed from the rows: 41 DECIDED, 23 PROPOSED, 38 NOT DEFINED (was 43, 23, 36). Figure A3 row and Figure A1 row (SA-19) corrected to match. This supersedes change 26 and "Not done" item 1's counts above.
2. For Ron (not fixable in Z): out/A.md:328 states "The statuses are as at draft 2" with 39, 25, 38. Z now has SA-29 and SA-31 DECIDED (41, 23, 38). Either A.4.2 and A.4.3 take 41, 23, 38 and drop "as at draft 2" for those two rows, or SA-29 and SA-31 revert to PROPOSED. A.4.5 needs no change (SA-07 and SA-19 stay in it).
3. SA-84 wrong id and a false UNVERIFIED (id, citation). The D-527 checks (connectors, logic levels, isolation ratings, port budgets, bus lengths) are P5-512 (system-review.md:3916), not P5-511 (pre-fault model, :3910); draft 2 had the same slip. Whether the merges close part of P5-511 is answered in the record: the stack "does not make Cirkitt check the decided test oval" (system-review.md:3820). Fix: P5-511 and P5-512 stated separately with those sources; #251's first isolation-domain rule (Pi USB ground) named. Supersedes "Not done" item 3.
4. Pin budget note contradicted D.2.5 (number). Appendix 2 turnout node growth note said whether the D-579 servo switch pin is counted in the 49 is UNVERIFIED; item J's table counts it separately (49, 50 with the D6 servo power gate for JQ-2 (a), system-review.md:1963-1966) and D.2.5 computes 52 with the two added straps, leaving 16. Fix: note gives 49, 50, 52 and 16 with the sources; the switching part, its pin and the six strap pins stay UNVERIFIED (D-527).
5. D-589 PQ-116 (a) not worked into L-34 and L-35 (decision). Both rows still gave edge counting as the change needed; PQ-116 (a) replaces edge counting with valid decoded packets at the CSB1-side detectors (system-review.md:992-996). Fix: note added to both; the decoding read path is marked not designed (UNVERIFIED).
6. D-587 not worked into the CSB1 free-pin count (decision, number). SA-34 and the BC-301 growth note gave "about 5 free pins", which assumed route c's two pins. Fix: both now give about 7 with no route c and no BD20 on CSB1 inputs (D-587), computed from the UNVERIFIED count of about ten (U-301), as out/A.md:158 and :586 do.
7. Glossary contradicted D-587 (decision). "Mega 2560" said the hut 0 Mega reads the BD20s, and "Hut 0" said it reports the BD20 lines, with no note that D-587 moves them to the turnout Megas. Fix: both entries note D-587 (PQ-115 (a)), not built; "BD20" reworded from "they report" to "D-587 puts ... ; not built".
8. P-25 contradicted itself (status). "Which board reads each BD20 waits for the D-525 report (D-541 (6)); D-587 ... puts" the BD20s on the turnout Megas. Fix: "was deferred to the D-525 report (D-541 (6)); D-587 (PQ-115 (a)) has since answered it for the test oval".
9. Decided but not built items written as existing (status). SA-73, SA-74 and SA-78 said the e-stop states and status contacts "are shown" or "shows" on KITT LINK. D-574 (PQ-501 (a)) decided them; nothing is built (SA-83 says so). Fix: "is to show ...; not built".
10. Conditions dropped from two glossary entries (UNVERIFIED, decision). "Keep-alive" gave D-585 PQ-121 (a) without the datasheet condition on the TBD62083 pull-downs; "Latch, lined" gave "runs through turnouts stay supervised" without D-587's "until a Pi-independent source exists". Fix: both conditions added.
11. Citation dropped (citation). The step3-beer-chain-sequence.svg row lost draft 2's "decisions.md:371" for D-574. Fix: restored; the matching "decisions.md:380" added for D-583 in the step3-beer-chain-safety.svg row.
12. Changed-file list incomplete (fact). The B1 figure row and the Software group intro said the merges D-575 to D-610 change only Cirkitt, KITT LINK, table_routing.py, docs and wiring data; git diff 01e24ed 2c4fc6d also changes hardware/parts/ex-csb1.toml (#245). Fix: "and the ex-csb1.toml part file" added in both places. The software rows still rest on no changed file.

Checked and found correct: every merge D-575 to D-610 in SA-84 (#245, #93, #243, #242, #248, #251, #244, #250, #252, #246, #247) with its commit, and #249 rebuilt (D-607); D-612 open work; Q-187 JQ-1 and JQ-3 open (SA-18, SA-20); D-580 scope open (SA-100, P-49, figure rows); every Wait item named with its decision (D-577, D-582, D-583, D-584, D-585 KQ-1, D-589 PQ-111); six straps and 64 ids wherever node ids appear (glossary, SA-15, SA-89, J-6, growth notes, P-15, mega-node-pinmap row); D-600 marks on SA-10, SA-46, SA-50, SA-56, SA-59, SA-63, L-20, L-86 to L-88, P-8, P-47, BC-308 and the cabling note; the O&M entry points to E's "Owner to confirm" line (out/E.md:20); PQ-104 (b) "every loco e-stopped first" and SW101 (system-review.md:904); PQ-115 (a) latch on the CSB1 (system-review.md:986); fig8's revised PQ-405 advice matches out/E.md:639; cited-figure verdicts 6 CURRENT, 8 OUT OF DATE, with the quoted labels present in the SVGs; link_system.py :356, :403 and cirkitt_checks.py :1086-1114, :134-135 and test_cirkitt_checks.py :1536, :1541, :1564-1578 at 2c4fc6d; 18 cirkitt_*.py modules; $45.40 CAD and $306.50 CAD match finances.md F-4 and C-2. Scan after the fixes: ASCII only, no em-dash or en-dash, no form of the banned word, no "not only", every table has a consistent column count, 102 SA rows. Whole part now 26,669 words (wc).

Still for Ron: the sentence in the cited-figures intro that every body citation of an OUT OF DATE figure has the "(OUT OF DATE in part, see List of figures)" mark holds only once A, C, D and E add it for step3-beer-chain-safety.svg and csb1-pins.svg ("Not done" item 1). SA-84 no longer names the open-PR sources of draft 2 (handoff/ron.md:127; the 22:13 UTC GitHub check) because those PR states are superseded by the merge rows.
