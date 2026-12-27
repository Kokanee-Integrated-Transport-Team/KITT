# Checker corrections to B-turnouts.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- WRONG: TH-67: roughed-in turnouts of a later phase get a signal that stays red, cited to D-712 and D-727
  Problem: The rule stands, but both cited rows are superseded for phase order and counts by D-733, and D-738 records the corrected wording. The citation should name the newer rows.
  Correct: Signals stay red only toward unused track (D-738); phase order per D-733; counts per D-739.
  Source: decisions.md D-733 (530), D-738 (535), D-739 (536)
- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- MISSING: Conflict on copies per accessory packet: the oval draft says 3 copies (M4, TL-30); PR 263 4.4 says DCC-EX sends each accessory packet four times on the CSB1's ESP32 by the source, 'KITT's notes say three'. Not in section 7.
  Source: PR 263 docs/cror-signals.md:1031-1032; test-oval-system.md:764
- MISSING: D-746 proposal: a fifth node id strap on A13 (answers TN-23's id range gap), and a zone node defined as 'hut electronics without servo'.
  Source: decisions.md D-746
