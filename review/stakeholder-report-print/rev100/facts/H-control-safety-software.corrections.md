# Checker corrections to H-control-safety-software.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- WRONG: 3.1 'Each machine 24 V (fridge, track lift, hatch 1; unloader, wall lift, hatch 2): 4 A fuse per supply ... then W17 to the machine terminal block'
  Problem: Not right for the two hatch supplies. The stop design's sketch shows 4 A for every supply, but the lift and hatch design (which merges the stop design and states that its text wins) gives the hatch supplies a 1 A fuse on W30, and W17 serves the four machines only.
  Correct: Machines (fridge, track lift, unloader, wall lift): 4 A fuse, W84 then W17 (16 AWG). Hatch 1 and hatch 2: 1 A fuse, W84 then W30 (two 2-core 18 AWG, 12 m there and back), 0.6 A load.
  Source: lift-and-hatch-design.md:288, 420, 441, 495 (same as sheet G row G-193); emergency-stop-design-2026-12-25.md:84
- WRONG: 6.2 'No designed path takes block occupancy to EX-RAIL, so EX-RAIL has none with the Pi offline (COM:24, P5-107)'
  Problem: Out of date, and the line number is off. The communications paper is of 2026-12-22; D-587 (23:06 UTC the same day) answered the question. The text is at line 22 of the paper, not 24.
  Correct: Decided (D-587 PQ-115 (a)): BD20 detectors on the turnout Megas, reported on CAN, with an expiring 'block clear' latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs; no CSB1 inputs are used. Not built.
  Source: decisions.md D-587; review/phase5-step2-communications-2026-12-22.md:22
- WRONG: 2.3 Merge chain: 'PR #143 base is main, mergeable state UNKNOWN'
  Problem: Out of date.
  Correct: GitHub reports PR #143 as CONFLICTING with main (base main, head b029ec3, read 2026-12-27); its file list still includes the block-light files of #139.
  Source: gh pr view 143 --json mergeable,files (2026-12-27)
- WRONG: Citations COM:24, COM:46, COM:58 (P5-107 text, 'ADuM3160 (D-327)', can0 and P5-115) and TOS:380 for the M.2 HAT+
  Problem: Line numbers do not point at the quoted text. COM:24 is the booster trip finding, COM:46 the RailSync row, COM:58 the turnout Mega SPI row; TOS:380 is the wiring rules line.
  Correct: review/phase5-step2-communications-2026-12-22.md: P5-107 at line 22; ADuM3160 at lines 44 and 54; can0 and P5-115 at line 53. test-oval-system.md: Pi and M.2 HAT+ at line 162 (line 380 only says nothing of the layout goes on the Pi's 40-pin header).
  Source: review/phase5-step2-communications-2026-12-22.md; review/drafts/test-oval-2026-12-24/test-oval-system.md
- WRONG: 2.8 Roles: 'command station: main district plus programming track; booster on RailSync: districts A1 and A2', status decided (D-440)
  Problem: Scope not stated. D-440 is the arrangement of the test oval. For full-size Phase 1 the only source is the proposed stop design, which assigns the outputs differently.
  Correct: Test oval (D-440, decided): command station B2 plus programming track B1; booster A1 and A2. Full-size Phase 1 (proposed, not decided): three track outputs on two boards, stations on the command station, loop and wellness on the booster.
  Source: decisions.md D-440; review/emergency-stop-design-2026-12-25.md:50
- MISSING: Stop timing table of the stop design (estimates, test ST3): station motor off under 0.1 s; station rails dead 0.03 s; hatch output dead 0.03 s; hatch stop all track dead under 0.2 s; master brakes grip 0.1 s; master all track dead 0.15 to 0.25 s; EST under 0.2 s; at 60 scale mph 0.25 s is 78 mm plus run-on.
  Source: review/emergency-stop-design-2026-12-25.md:119-132
- MISSING: Conditions under which stored speeds are lost at a master stop: the USB lead to the command station has no 5 V wire (W88), KITT's program starts STOPPED with outputs off, and the decoder does not remember a speed itself; RONALD sends speed 0 to every loco after 'clear stop'. Also 'Only the plus is switched. Supplies float', and no fuse in the 15 V lines unless the supply can hold more than 5 A.
  Source: review/emergency-stop-design-2026-12-25.md:56-60, 95-96, 316
- MISSING: Power ban conditions as now written on main: besides fitted isolators and the H6 checks, (3) main has passed the audit of D-660 and (4) Ron has recorded in decisions.md that 1 to 3 are met. The sheet names only D-215 as amended by D-451.
  Source: origin/main docs/SAFETY.md:50-57
- MISSING: Hut 0 supply in the lift and hatch design: 'Hut 0 stays on its own floating 9 V'; with the call card and the two stop inputs hut 0 draws 0.10 A in all, regulator heat 0.32 W against 0.77 W allowed; the five new pins (D30, A6, A7 and two not chosen) must be entered in the hut 0 pin map before use. Proposed.
  Source: lift-and-hatch-design.md:214, 732
