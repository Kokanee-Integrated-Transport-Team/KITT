# Checker corrections to G-hatches-layout.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- WRONG: G-090 cites [290] L161 for hatch 1 'north wall (W1), under beam 8'; G-102 cites [290] L162 for hatch 2 'south wall'
  Problem: Line numbers off by one at head b3e1cd34.
  Correct: HW-1 (hatch 1, north wall (W1), under beam 8, one track) is docs/wall-hatches.md line 160; HW-2 (hatch 2, south wall, two tracks) is line 161; line 162 is the make_openings.py note.
  Source: PR #290 b3e1cd34 docs/wall-hatches.md:160-162
- MISSING: Phase of the TB turn-back leg: the turning design heads it 'TB (turn-back leg at the wellness room), Phase 2' and the layout study code says 'from Phase 2'; D-793 uses it for long trains only while a beer is on order, simulated first. G-079, G-157 and G-165 give no phase.
  Source: review/stakeholder-report-print/study/turning/turning-design.md:112; study/layout-study/variants.py:12; decisions.md D-791, D-793
- MISSING: Hatch motor board and node counts that follow from the lift and hatch design: hatch node uses '61 of 68 at most' pins; hatch motor boards get station bus ids 5 and 6 'later'; each K4 has three rest contacts (one per hatch start path, one spare); tap (p) of the stop-pole optos lies behind K-S2. Also the dead-rail length at a hatch: 1.99 m each side without keep-alive, 2.25 m with 3 s keep-alive (FREIGHT-01), which does not fit in the room (reason for one K4 pair and all track dead).
  Source: lift-and-hatch-design.md:147, 301, 303, 465, 693; study/hatch-review/review.md:56
- MISSING: Track voltage budget through the hatch relays: eight relay contacts in the path to A and B (four K4, four K-R); wires 0.252 ohm, 0.76 V at 3.0 A or 0.50 V at 2.0 A; each contact may have 0.010 ohm at 3.0 A or 0.031 ohm at 2.0 A against Omron's 0.1 ohm limit; advice 2.0 A trip and measure every contact (B1). Bears on D-822's open trip current.
  Source: lift-and-hatch-design.md:697-712
