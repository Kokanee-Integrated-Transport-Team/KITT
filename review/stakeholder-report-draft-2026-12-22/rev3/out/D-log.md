# Part D, draft 3: change log

Input: rev3/parts/D.md (19,832 words, wc -w). Output: rev3/out/D.md (20,897 words). States worked in to D-612. Main re-read at 2c4fc6d (D-610) with git show only; no git command that changes anything was run.

## Changes

1. Opening "Sources": basis D-612 and main 2c4fc6d added; question 2 reworded to cover settled items (G11).
2. D.1.1 rule 2: CROR aspect task running (D-611); lamp pins and drivers open while KQ-1 waits (D-585).
3. D.1.3 table: RailSync row, PQ-111 waits and PQ-104 (b) with its bench condition (D-589); DCC on the rails row, PQ-117 (b) (D-589); DCC tap row, PQ-116 (a) (D-589); CAN chain row, PQ-108 (a) (D-585) and BD20 state (D-587); BD20 row, landing decided on the turnout Mega (D-587), D-541 (6) settled in substance (Ron's reading); keyboard row, PQ-306 (a) (D-574) and the USB run marked as waiting on site measurements (D-600); turnout Mega SPI row, readers on HSU decided (D-585). "Today" now means main re-read at 2c4fc6d.
4. D.1.4 Occupancy: the chosen path (PQ-115 (a), D-587).
5. D.1.5 Expansion: shortened to the G5 phrase.
6. D.1.6 table: Q-181 and PQ-404 shown as waiting (D-577); station e-stop indication decided (D-574); node fail-safe row, JQ-2 (a) (D-579) and PQ-121 (a) (D-585) with switching parts and pins UNVERIFIED; station holds row, PQ-305 waits (D-583).
7. D.1.7: "If the BD20s land on the nodes" now the decision (D-587).
8. D.1.8 (heading now "(2c4fc6d)"): every PR merged since 01e24ed listed with merge commit and decision (D-575, D-591, D-595, D-597, D-603, D-604, D-607, D-610); #249 rebuild (D-607, D-612); each main statement re-read at 2c4fc6d; link_system.py negative-age checks now at :356 and :403 (#242 added six lines; not a fix). Closes the D.1.8 part of G9.
9. D.2 intro: answered items give the decision; open items name their E.1 entry for Ron's advice (G10); D-569 reading moved to E's "Owner to confirm" line instead of "to confirm with a dashboard row" (G7); Expansion lines may be a phrase (G5); full-size lengths marked as waiting on site measurements (D-600).
10. D.2 summary table: "Ron's advice (current)" column replaced by "Decision, or the E.1 entry with Ron's advice" (G10); card states moved to D-612 (D-574, D-582, D-583, D-584, D-585, D-587, D-589); D.2.5 row names the six straps (G13); D.2.7 row marked D-600.
11. D.2.1: Decision (a) (D-587) replaces Ron's advice; to-build list; D-567/J-5 paragraph shortened, D-541 (6) settled in substance (Ron's reading); Expansion shortened; Status fully answered.
12. D.2.2: Decision A (D-587) with the condition for studying B again; Expansion "no effect on the decision"; Status fully answered.
13. D.2.3: advice now points to E.1.1 (both histories kept in brief); Q-194 PQ-401 waits (D-577); PQ-407 (b) effect on spare boards (D-582); route c pins kept counted while B may be studied again (D-587, this report's reading); corrected "Q-194 PQ-402" to "Q-195 PQ-402"; Expansion shortened; Status PQ-111 waits (D-589).
14. D.2.4: advice points to E.1.3 with the PA-46 condition kept here; Expansion shortened, full-size runs wait on site measurements (D-600); Status JQ-14 waits (D-584).
15. D.2.5: G13 settled: six straps, binary, 64 ids, 6-bit node id field, ids for non-turnout nodes; pin budget recomputed from item J's table (49, 50 with the D-579 servo gate, 53 with resets; 52 or 55 with the two added straps, computed); the six pins UNVERIFIED against each node's pin budget until the pin map is drawn (D-527); option (a) row and "district live" sentence updated (D-589); JQ-16 prose list of options removed (duplicated the table); Status JQ-15, JQ-16 wait (D-584).
16. D.2.6: Decision for the oval PQ-110 (a) with Ron's D-527 notes (D-585); PAQ-3 and JQ-9 settled in substance (Ron's reading); JQ-11 (a), JQ-12 (b) against advice with Ron's notes, JQ-13 (a) (D-584); full-size advice points to E.1.3; duplicated Effect cells in the full-size table trimmed; pin counts point to D.2.5; Status updated (KQ-1 waits).
17. D.2.7: station distances and enclosure positions marked as waiting on site measurements (D-600); advice points to E.1.4; Expansion and check list shortened.
18. D.2.8: route c not built (D-587) in "Why it matters" and option (a); advice points to E.1.4 (reason kept here); new "Related answers" paragraph for PQ-303 (a) and PQ-304 (a) with UNVERIFIED parts (D-583); Expansion shortened; Status answered in part.
19. D.2.9: advice points to E.1.2; Expansion shortened; Status answered in part (D-582).
20. D.2.10: Decision (a) (D-574); Status fully answered, other Q-197 parts pointed to B.9; Expansion shortened.
21. D.2.11 (heading now "Related items covered elsewhere in this report"): PQ-118 row adds PQ-306 (a) and D-600; Q-164 row answered (D-589); Q-166 row answered (D-581); Q-183 row PAQ-3 note (D-585); Q-190 row shortened to point to E.1.5 (G10); Q-194 row waits, all parts (D-577). Per-row Expansion items shortened; item 5 quotes D-581's own D-569 note (critic note 3).
22. D.2.12: Decision (a) (D-589) with to-build list; Expansion shortened; Status answered.
23. D.3.3: PA-3 row (D-579, D-585); PA-13 row and expansion item 3 (KQ-1 waits, D-585; D-611); Expansion items shortened.
24. D.3.4: the four later not-possible rows annotated with the decisions or waits (D-582, D-583, D-585).
25. D.3.5: group 5 heading and intro cover the owner's answers; U-23 row notes PQ-121 (a) and J-44; U-33 and U-40 rows and a new keyboard USB run row marked as waiting on site measurements (D-574, D-600); HW-6 row decided (D-574); four new group 5 rows (node pin map, D-579 and D-585; widened RFID bench lot, D-584; booster output hold, D-589; in-place sensors, D-583); group 6 strap row says six in all.
26. D.3.6: item 2 reads D-587 into the pin conflict; item 4 ceilings (e) and (h) and the choices list use the six straps (G13); item 4 shortened.
27. Time format: "03:25 UTC 2026-12-22, 20:25 Vancouver" in D.1.3 put in the D-358 form.

## Checks

- Every D-, Q-, PQ-, PAQ-, JQ-, KQ-, P-, L-, PA-, U-, J-, BC-, HW-, P5- id in the input is still present; every system-review.md line citation in the input is still present; UNVERIFIED marks 72 to 81.
- ASCII only; no em-dash or en-dash; no form of the banned word; no emoji; 28 tables, each with a constant column count; every UTC time has its Vancouver time in brackets.

## Not done

1. Length (G5): the part grew by 1,065 words (19,832 to 20,897). The decisions worked in added about 2,300 words; shortening the Expansion lines, D.1.8 and duplicated cells removed about 1,250. Further cuts would drop check results, citations or UNVERIFIED marks.
2. Headings changed: D.1.8 and D.2.11. The contents links in 0-front.md need regenerating.
3. G10: the D.2 subsections keep the option tables and, for open items, a one-line pointer with the advised option; the reasons and conditions found only in D stay in D. If the E reviser moves advice out of E.1, the pointers in D.2.3 to D.2.9 must be checked so they do not point at each other.
4. E.1.2 lists "Q-178 part 6. Which board reads each BD20" as open; D now reads D-587 as settling D-541 (6) in substance (Ron's reading). Ron to align E.1.2 or confirm the reading with the owner.
5. PAQ-3 = PQ-110 = JQ-9: D reads D-585 as settling PAQ-3 in substance while Q-183 waits. Ron's reading, not confirmed; D.3.3's PAQ count line ("PAQ-1 to PAQ-4, PAQ-6 to PAQ-8 wait") left as the audit gives it.
6. Item J reads the TBD62083 pull-downs as confirmed from the equivalent circuit (J-44); D-585 keeps the datasheet check open. Both shown; Ron to settle.
7. The D6 servo gate: whether D-579's switching part needs a pin beyond D6 is UNVERIFIED; the pin counts in D.2.5 assume item J's table.
8. D-580 (one person for testing), D-586, D-590, D-596, D-598, D-599, D-605 and D-608 have no bearing on Section D; not worked in here.
9. Prices: the JQ-11 anti-metal tag pack has no price in finances.md or decisions.md; none given (D-246, D-596).

## Verification

Adversarial check of out/D.md against parts/D.md and rows D-574 to D-612. Main checked read-only with git show, git grep and git diff at 2c4fc6d. Each confirmed finding was fixed in out/D.md; 21,102 words after the fixes (wc -w).

1. (c) D.1.8 said every PR merged since 01e24ed changed "Cirkitt or data files, #242 also link_system.py". git diff 01e24ed 2c4fc6d shows that #242 and #250 also change table_routing.py, #93 changes link_monitor_gui.py, and #252 changes link_monitor.py, link_monitor_gui.py and link_admin.py. None of them changes CLAUDE.md, deploy, kitt or firmware. Fix: D.1.8 now lists the non-Cirkitt files for each PR and states that none of these four areas changed.
2. (b) D.1.8 had dropped what N1 and N2 were on #93 (SAFETY blocker: a stale track current shown green; SAFETY: a frozen view) and the note that #92 changes only Cirkitt files. Fix: both restored in brief.
3. (c) In D.1.3, the turnout CAN chain row still cited "main 01e24ed" for "no CAN code on the Pi", although "Today" now means 2c4fc6d. git grep at 2c4fc6d finds no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware. Fix: the cell now cites 2c4fc6d. The other D.1.8 citations were re-read at 2c4fc6d and are correct (CLAUDE.md:81-82, udev rules :8-17, throttle_modes.py:278-279, myConfig.h:21 and :28, link_system.py:356 and :403, kitt-camera.service:2).
4. (a) D-574 PQ-306 (a): the D.1.3 keyboard row left out that the owner chose this against Ron's advice (c), a wired CONFIRM button, and that the keyboard becomes a train-release trigger (TAKEN releases the next leg). Fix: both added to the row.
5. (a) D-579: the D.1.6 node fail-safe row gave JQ-2 (a) but did not say that Q-187 stays open for JQ-1 (12 V supply) and JQ-3 (brown-out). Fix: one sentence added, pointing to E.1.3.
6. (a) D-580 bears on D.2.2, where runs through turnouts stay supervised. It was not worked in, and the log listed it as having no bearing. Fix: D.2.2 Decision now gives D-580 (one person for any test run, Ron's reading to confirm with the owner), the D-509 condition that this person stays within reach of a hardwired e-stop, and the open question of whether it also covers supervised delivery runs.
7. (a) D-582: Ron's note that the bench tests, including the booster trip fix P5-110, must be done before the oval's boards move to phase 1 under PQ-407 (b), or else on a bench board, was missing from the new PQ-104 (b) bench check. Fix: added to that row's "When" cell in D.3.5 group 5, with Id D-582.
8. (b) In the D.2.1 Expansion, "unless an isolated input board with an expander is added" had been shortened to "an expander board". The D.3.6 item 4 list of expansion-friendly choices had also dropped "isolated". Fix: "isolated" restored in both places.
9. (b) In the D.2.2 Expansion, option B's growth limit "no second serial device can be added to the command station" was dropped. Fix: restored.
10. (d) D.2.6 and the Q-183 row in D.2.11 called "PQ-110 (a) settles PAQ-3 and JQ-9 in substance" "Ron's reading". No record holds this reading; the reviser inferred it. Fix: now "this report's reading, not confirmed by the owner" (see Not done item 5).
11. (d) D.3.6 item 2 said "IO16 and IO17 stay unused while route c (B) may be studied again". No record says this. Fix: replaced with D-587's own condition: route c (B) may be studied again once the CSB1 schematic and the RailSync choice settle whether GPIO 16/17 are free.
12. (d) D.2.11 Expansion item 4 added "its own reset button within reach" for every added booster. No record says "within reach". Fix: now "a person pressing that booster's own reset button (D-441)", as D-589 records it.
13. (c) In D.2.5 item 2, "the servo power gate on D6, which D-579 has now chosen" credited D-579 with choosing D6. D-579 chose JQ-2 (a), and the D6 gate is item J's proposal (system-review.md pin table, "D6 Servo power gate, if JQ-2 (a) is chosen"). Fix: reworded. The pin counts were checked against the item J table: 49, 50, 53, 15 free; with the two added straps, 52 or 55, leaving 16 or 13.
14. (c) In D.2.5 item 4, "the spec fixes that split" read as if the split were already written down. Fix: "the split is not yet written, and the spec under (a) fixes it". The draft 2 point that the split is not set is restored.

Checked and found correct: every D-574 to D-612 row that bears on D (D-574, D-577, D-579, D-581 to D-585, D-587, D-589, D-600, D-607, D-610 to D-612) against its row; each status matches. Process rows D-586, D-590, D-596, D-598, D-599, D-605 and D-608 have no bearing on D. G13: all node id mentions in D say six straps and 64 ids (D.2 table, D.2.5 option (a), D.2.5 text, D.3.5 group 6, D.3.6 item 4 and (h)), and the six pins are UNVERIFIED against the pin budget. The E.1 pointers resolve in out/E.md: E.1.1 Q-164 (PQ-111) = Q-183 (PAQ-2); E.1.2 PQ-408; E.1.3 Q-189 and Q-167 (PQ-112) = JQ-10; E.1.4 Q-184 (PAQ-6) and PQ-305; E.1.5 Q-190; E.3 PQ-114. E.1.1 has the PQ-111 reasons and conditions that D.2.3 cut, so no advice is lost (G10). D-600 marks are in D.1.3, D.2 reference figures, D.2.4, D.2.7 and D.3.5 group 4. Every id and citation in parts/D.md is still present, apart from two superseded commit hashes (04cee58, 8f52c19) from the old #93 history. UNVERIFIED count: 61 before, 81 now. No non-ASCII characters, no form of the banned word, no "not only" or "it's not". Every UTC time has its Vancouver time. Table column counts are constant.

Still for Ron, not fixed here: out/E.md still lists "Q-178 part 6. Which board reads each BD20" as open, while D reads D-587 as settling D-541 (6) in substance (Not done item 4). The D-580 reading is for the owner to confirm, as D-580 records. If E's "Owner to confirm" line does not already include it, it should go there.
