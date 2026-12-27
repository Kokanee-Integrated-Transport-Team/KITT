# Checker corrections to D-detection.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- WRONG: H04: BD20 on B1 'Unwired since 2026-12-11/12', status BUILT-TESTED
  Problem: Incomplete against its own cited source. INV:376 also says this BD20 'was wired to the rails during the 2026-12-15 fault; DCC test after power returns (H6)'. That conflicts with 'unwired since 2026-12-11/12' (INV:369, 372) and puts this unit under the H6 gate of the power ban before it is used again. The sheet shows neither the conflict nor the pending H6 test.
  Correct: Bench test passed 2026-12-16 (PR 148). The inventory states both 'not wired right now' (owner, 2026-12-11) and 'wired to the rails during the 2026-12-15 fault'; DCC test (H6) is still to be done after power returns. Add to section 7 and to the status.
  Source: origin/main:hardware/wiring/inventory.toml:369-376; origin/main:docs/SAFETY.md:55-56
- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- MISSING: Conflict not in section 7: BAD:325 'nothing is pushed through B' (dead rails cannot stop cars pushed ahead of a loco) against D-764 and D-774 (backing into loading and unloading must work; no rule may forbid a direction) and the backing design's guard beams at B, which are there so pushed trains stop.
  Source: barrier-arms-design.md:325; backing-design.md:12-13; decisions.md D-764, D-774
- MISSING: Dead rail length at B is in three versions and only A is in C21: 1.97 m with a 3 s keep-alive, 1.45 m without (LHD:462); 2.20 m if the section grows (BAD:57); 1.04 m needed, 1.10 m there (BKD:12).
  Source: lift-and-hatch-design.md:462; barrier-arms-design.md:57; backing-design.md:12
- MISSING: D-741 also states '15 are ordered, 1 more is needed' for the 16-reader proposal, and names place D beside A and B for a reader under the beer car.
  Source: decisions.md D-741
