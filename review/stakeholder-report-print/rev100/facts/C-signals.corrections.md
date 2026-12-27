# Checker corrections to C-signals.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- WRONG: F016: a turnout laid for a later phase gets a signal always red toward the unbuilt part (D-712, D-727)
  Problem: Same as B TH-67: rule holds, cited rows are superseded for phase order and counts.
  Correct: Cite D-738 ('signals stay red only toward unused track') with D-733 and D-739 for the phases and counts.
  Source: decisions.md D-733 (530), D-738 (535), D-739 (536)
- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
