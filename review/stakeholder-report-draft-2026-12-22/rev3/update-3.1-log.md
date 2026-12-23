# Draft 3.1 update log (D-613 to D-624)

Edits to the part files in rev3/out/ that bring draft 3 to D-624. Line numbers are in the edited part files. 'Before' is the text replaced (or the text the insert follows); 'After' is the new text, shortened with '...'. The whole report kitt-stakeholder-report-draft3.md was reassembled as the plain concatenation 0-front.md, A.md, B.md, C.md, D.md, E.md, Z.md.


## Item 1. D-614 CROR edition and PRs

| File | Line | Before | After |
|---|---|---|---|
| A.md | 371 | (insert after) ...then code and tests in small PRs. | The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). Its PRs are open and in review: #263 ( ...  (E.3 item 17). |
| B.md | 470 | 228, D-320 \| A dedicated session, not yet started at the last checkpoint (`handoff/ron.md:6`) | 614 (the CROR, version of January 28, 2025), D-228, D-320 \| A dedicated session, not yet started at the last checkpoint (`handoff/ron.md:6` ...  in E.3 item 17 |
| D.md | 22 | (insert after) ...tay open while KQ-1 waits for this report (D-585). | The work cites the CROR, version of January 28, 2025 (D-614); #263, #264 and #265 are open and in review (E.3 item 17). |
| E.md | 396 | (insert after) ...drivers open until KQ-1 is answered (E.3 item 17). | #263 proposes that its Q1 (MAJOR, lamps per location: D-245's 27 per turnout against D-396's 12, each one-head signal with an A plate) go to ...  (E.3 item 17). |
| E.md | 397 | ... drivers of the CROR signals work (D-611) | , D-614) and #263's Q1 lamp count |
| E.md | 834 | (insert after) ...firmware; CROR signal lamp pins and drivers (D-611 | , D-614); #263 Q1 lamp count (E.3 item 17 |
| E.md | 900 | (insert after) ...ivers stay open; installation follows the layouts. | The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). #263 (MAJOR, docs), #264 (SAFETY, aspe ... mes the signal. |
| Z.md | 23 | ...\| CROR \| Canadian Rail Operating Rules; | (Transport Canada); KITT cites the version of January 28, 2025 (D-614, amending D-245's 2022-2023 edition). |
| Z.md | 88 | CROR (D-611 | the CROR, version of January 28, 2025 (D-611, D-614); under D-396's count each one-head signal needs an A plate (Ron XXI's review of #263; E.3 item 17 |

## Item 2. D-615 future task

| File | Line | Before | After |
|---|---|---|---|
| E.md | 912 | (insert after) ...wer is added to `finances.md` when it is decided. / | 19. **Scheduled, randomised train runs on the full-size layout (D-615).** A future task, not started; the owner's words: 'Don't start this.  ... e owner says. / |

## Item 3. D-616 Q-198 bench test

| File | Line | Before | After |
|---|---|---|---|
| C.md | 597 | (insert after) ...yes from the owner or the person at the hardware. | D-616 (Q-198, SAFETY, 02:01 UTC 2026-12-23 (19:01 Vancouver 2026-12-22, UTC-7)) allows one bench-only exception: the Glacier Station unloade ... t of Section E. |
| C.md | 691 | \| Release links left off for bench testing only (D-535 | , D-616 \| Release links left off for bench testing only (D-535). Bench motor run allowed with nothing connected to the Pi (D-616, Q-198; C. ... -unloader-pinch |
| C.md | 762 | (insert after) ...87): PQ-103 (A), PQ-115 (a) (C.3.7, C.4.2, C.4.4). | Q-198 (D-616), after draft 3's stamp: the unloader bench test is allowed, not connected to the Pi (C.4.1 principle 6, C.4.5 H-1); the reply  ... nt 7976610564). |
| E.md | 24 | (insert after) ...D-569" in this report rests on the D-569 reading. / | 3. Ron's reading of D-616 (Q-198, SAFETY, the Glacier Station unloader bench test): the owner's condition, 'yes but not connected to the pi' ... oader-pinch). / |
| E.md | 875 | (insert after) ...d and open parts gives 46 (29 open, 17 answered). / | / **Since draft 3 (D-613 to D-624), outside the counts above.** Q-198 (SAFETY, riley316's Glacier Station unloader bench test, #173) was ans ... ETY or MAJOR. / |
| E.md | 891 | (insert after) ...ey are installed before full-layout commissioning. | D-616 (Q-198) allows its motor to run on the bench before the USB isolators are fitted, with nothing connected to the Pi (item 12; C.4.5 H-1). |
| E.md | 895 | (insert after) ...very option above that needs power waits for this. | D-616 (Q-198) is the one bench-only exception: the Glacier Station unloader may run its motor on the bench with nothing connected to the Pi; ... er to confirm". |

## Item 4. PR merges and closures (D-613, D-617 to D-624)

| File | Line | Before | After |
|---|---|---|---|
| A.md | 369 | (insert after) ...T LINK System tab) and #97 stay as D-537 set them. | Merged after 2c4fc6d (listed, not re-read; B.5.4): #257, the SAFETY regulator heat and back-feed check (D-618); #266, docs (D-619); #260, th ... closed (D-617). |
| B.md | 3 | (insert after) ...s read to D-612 (coordination branch at `5611ae6`) | , and D-613 to D-624 for draft 3.1 (at `7759a92`). The seven merges after `2c4fc6d` (#257, D-618; #266, D-619; #260, D-620; #255, D-621; #26 ... in this section |
| B.md | 116 | (insert after) ...`deploy/udev/99-kitt-devices.rules:8`). Not built. | After `2c4fc6d`, #258 (R-12, D-623) takes the Mega's port from one `/dev/serial/by-id` setting with no `ttyACM0` fallback; the by-id name is ... new Pi (B.5.4). |
| B.md | 297 | (insert after) ...(#249), which is being rebuilt from `main` (D-607) | and in draft 3.1 has merged as #255 (D-621) |
| B.md | 312 | ...m `main` (D-607; as D-537 and D-559 did) \| | . Rebuilt as #255, merged (D-621, below) \| / \| #257 \| SAFETY: Cirkitt checks of a board's 5 V regulator heat and USB back-feed (the regul ... e sent (D-613). |
| B.md | 323 | (insert after) ...T LINK System tab) follows C49 (D-574 PQ-504 (a)). | Since then #96 and #98 have been closed with the closing notes the owner had seen, their source branches kept (02:34 UTC 2026-12-23 (19:34 V ...  part of D-617. |
| B.md | 332 | (insert after) ...at its head (D-605) and Bassam II's queue (D-599). | By D-624 items 2, 4 and 5 have merged: the C48 rebuild as #255 (D-621), the salvage as #260 and #257 (D-620, D-618) and the encoding fix as  ...  items 1 and 3. |
| B.md | 370 | (insert after) ...lvage includes a wiring data PR (D-537 (3), D-612) | ; it merged as #260 (`64e52b0`, D-620), not re-read here, so what it adds of the decided oval is UNVERIFIED |
| B.md | 373 | (insert after) ...no ratings | . #257 (merged, D-618) adds checks of a board's 5 V regulator heat and USB back-feed, not re-read here |
| B.md | 416 | ...s recorded in the decisions read (to D-612 | 24 |
| B.md | 461 | (insert after) ...ta PR (the D-612 salvage includes a wiring data PR | , merged as #260, D-620, not re-read |
| B.md | 473 | (insert after) ...serial numbers UNVERIFIED on the replacement CSB1 | ; for the Mega, #258 (R-12) merged as `bd22de0` (D-623): one `/dev/serial/by-id` setting, the by-id name UNVERIFIED until read on the new Pi |
| C.md | 522 | (insert after) ...under D-605, or the owner's for SAFETY and MAJOR. | #257 (SAFETY: Cirkitt checks of a board's 5 V regulator heat and USB back-feed, the regulator check salvaged from #120) merged as d8a6d86 at ... ection (B.5.4). |
| D.md | 120 | (insert after) ...eing rebuilt as a new PR from main (D-607, D-612). | Merged after 2c4fc6d and not re-read here (B.5.4): #257 as d8a6d86 (D-618), #266 as e226f8e (D-619), #260 as 64e52b0 (D-620), #255 (the C48  ... new Pi (D-623). |
| E.md | 897 | (insert after) ...pproval under D-605 and Bassam II's queue (D-599). | By D-624 the C48 rebuild merged as #255 (D-621), the salvage as #260 (wiring data, D-620) and #257 (the regulator check, D-618), and the enc ... corded (B.5.4). |

## Item 5. Front matter and decision ranges

| File | Line | Before | After |
|---|---|---|---|
| 0-front.md | 3 | , stamped 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7 | .1, stamped REVISED_STAMP (draft 3 was stamped 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7) |
| 0-front.md | 3 | 12, and `main` at 2c4fc6d after the #247 merge at 01:14 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610 | 24, and `main` at 2c4fc6d after the #247 merge at 01:14 UTC 2026-12-23 (18:14 Vancouver 2026-12-22, UTC-7) (D-610) as the basis of every cod ...  re-read (B.5.4 |
| 0-front.md | 3 | (insert after) ...e power ban of D-215, as amended by D-451, stands. | D-616 allows one bench-only exception: the Glacier Station unloader may run its motor on the bench with nothing connected to the Pi (C.4.1). |
| 0-front.md | 38 | (insert after) ...o E-log.md and Z-log.md, Verification sections). /  / | **What changed in draft 3.1.** Draft 3 is brought to D-624 with the smallest edits that fit. No section is restructured, no text is cut and  ... draft 3's. /  / |
| 0-front.md | 92 | 12, 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7 | 24, REVISED_STAMP (draft 3: decisions to D-612, 01:35 UTC 2026-12-23 (18:35 Vancouver 2026-12-22, UTC-7) |
| 0-front.md | 92 | (insert after) ...e coordination branch at cd1548e, which holds them | , and rows D-613 to D-624 at 7759a92 |
| 0-front.md | 92 | (insert after) ...est states from the merge rows D-575 to D-610 and | D-618 to D-624 and |
| A.md | 9 | (insert after) ...purchase states are from finances.md (D-596). | Draft 3.1 adds D-613 to D-624 (decisions.md:410-421, coordination branch at 7759a92); the merges after 2c4fc6d are listed from their decision rows, not re-read. |
| C.md | 3 | (insert after) ...to D-612) are worked into the entries they settle. | Draft 3.1 adds D-613 to D-624 where they bear on this section (C.3.8, C.4.1 principle 6, C.4.5 H-1, C.4.8). |
| D.md | 11 | (insert after) ...TC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7)) | ; draft 3.1 adds D-613 to D-624 where they bear (D.1.1 item 2, D.1.8) |
| E.md | 14 | 12 (rows D-574 to D-612 read from the copy rev3/decisions-D574-D612.md | 24 (rows D-574 to D-612 read from the copy rev3/decisions-D574-D612.md; rows D-613 to D-624 from decisions.md at 7759a92, for draft 3.1 |
| E.md | 14 | (insert after) ...UTC 2026-12-23 (18:22 Vancouver 2026-12-22, UTC-7) | , and draft 3.1 the rows D-613 to D-624, to 02:41 UTC 2026-12-23 (19:41 Vancouver 2026-12-22, UTC-7) |
| E.md | 20 | wo readings of Ron's have no confirming row to D-612 | hree readings of Ron's have no confirming row to D-624 |

## Word counts after the update (`wc -w`, as in completeness-3.md section 3)

| Part | Draft 3 | Draft 3.1 |
|---|---|---|
| Front matter, to the end of the Contents | 3,384 | 3,742 |
| Section A | 20,587 | 20,804 |
| Section B | 15,398 | 16,081 |
| Section C | 21,760 | 22,035 |
| Section D | 21,176 | 21,296 |
| Section E | 24,702 | 25,820 |
| Glossary | 3,960 | 4,000 |
| **Main body** | **110,967** | **113,778** |
| List of figures and Appendices 1 to 4 | 22,726 | 22,726 (unchanged) |
| Whole report | 133,693 | 136,504 |

## Not changed, for the lead

- Executive summary (G12, one page): still says eleven PRs merged (D-575 to D-610) and 17 card parts answered since draft 2; not edited (outside item 5's list).
- Title line still reads "(draft 3)"; the status line says Draft 3.1.
- Appendix 1 SA-84 (Cirkitt, "D-575 to D-610") and SA-24/SA-89 (T-cror-signals, D-611) not edited; C.md:755 and D.md:525 CROR mentions not edited.
- C has no R-12 or Mega port text; #258 is placed in C.3.8's state-of-check paragraph only.
- Q-198 has no E.1 entry; it is recorded in the E.2 note after the counts, outside the counts.

## Checker fixes

Checked against decisions.md rows D-613 to D-624 (coordination branch at 7759a92, lines 410 to 421), review/cror-263-265-review-2026-12-23.md (verdict, design-q1-dwarf-forms, design-q9-options, V-design-one-head-a-plate) and #263 at 2579c94 (docs/cror-signals.md section 5.5), with main read only at 2c4fc6d and 86dc1b7 (git show, git diff --stat).

| File | Line | Before | After | Reason |
|---|---|---|---|---|
| B.md | 323 | their wiring data merged in #260 (D-620) and the regulator check in #257 (D-618). | their wiring data merged in #260 (D-620). The regulator check, salvaged from #120, merged in #257 (D-618). | "their" (#96 and #98) took the regulator check too; #257 salvages #120 (review/pr256-257-review-2026-12-23.md:1), and #120 is not part of D-617. |
| E.md | 905 | ...or something else such as dark; no option shows a proceed aspect. | ...no option may show a proceed aspect on typed checks. | #263 section 5.5 Q7 limits the rule to typed checks. |
| E.md | 908 | block signals on the turnout Megas' plain pins conflict with D-305 as worded. | block signals cannot go on the turnout Megas' plain pins, which conflicts with D-305 as worded. | #263 Q10 says the conflict is that block signals cannot go on those pins. |
| D.md | 120 | By its file list, #258 changes deploy, the Mega feed service and the Mega firmware READMEs: mega_feed takes ... | By the file lists, #257 also changes link_system.py (new regulator fields); the two checks of the last bullet below are at :373 and :420 at 86dc1b7, unchanged (read with git show). #258 changes deploy, the Mega feed service (services/pi_services/mega_feed.py) and its tests, the Mega firmware READMEs and five docs, docs/link-monitor.md among them; it does not change CLAUDE.md, whose port table (first bullet) still names /dev/ttyACM0. With #258, mega_feed takes ... | The file list left out #257's link_system.py change (the file D.1.8's last bullet cites) and #258's tests and five docs (git diff --stat 2c4fc6d 86dc1b7). |

Word counts after the checker fixes (wc -w): Section B 16,084; Section D 21,347; Section E 25,827; main body 113,839; whole report 136,565. The other parts are unchanged. The whole report was reassembled as the plain concatenation and compared byte for byte (cmp: identical).
