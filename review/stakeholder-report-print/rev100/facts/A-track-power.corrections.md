# Checker corrections to A-track-power.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- WRONG: S-26 to S-30 and the line under them: return after a master stop in 5 steps; 'After EST alone: steps 1, 4, 5 (ES:154)'
  Problem: The source has 7 steps, not 5, and the sheet's renumbering changes the after-EST list. Sheet step 5 merges 'RESET A and B' with 'confirm, clear stop, power on', so the sheet's EST list includes RESET A and B, which the source leaves out. The hatch-stop return list is also omitted.
  Correct: ES 3.6 steps: 1 remove cause, release buttons; 2 all throttles to 0; 3 RESET M; 4 RESET 1 and 2 at the hatches; 5 RESET T; 6 RESET A and B; 7 confirm trains and cans, clear stop, speed 0 to every loco, power on, start the run. After EST: steps 1, 2, 5, 7. After a hatch stop or a shut hatch: 1, 2, 4 (that hatch), 5, 7.
  Source: review/stakeholder-report-print/study/stop-design/emergency-stop-design.md:144-154
- WRONG: H-62: wye (Fort Langley), three turnouts, 'roughed in during Phase 1 per D-727'
  Problem: Out of date. D-733 (newer) replaces the phase order of D-712 and the counts of D-727: Phase 1 is the Windermere Line through the wellness room, and the BC Rail Port Line past the offices, where the wye sits, is Phase 3. D-734 and D-739 then changed the turnout counts again.
  Correct: Phase 1 = Windermere loop only (D-733). Turnouts laid 6, 12, 16 and in use 2, 8, 16 in Phases 1, 2, 3 (D-739, estimates). No decision after D-733 says the wye's three turnouts are roughed in during Phase 1.
  Source: decisions.md D-733 (line 530), D-734 (531), D-739 (536)
- WRONG: H-13 and N-20: motor shield 'NOT KNOWN whether in hand'
  Problem: The finance record contradicts it. The host's own expense list (spending so far, D-737) has a line 'Motor shield, $56.54 CAD', beside 'Command station (the first one), $162.75 CAD'. The sheet did not read finances.md for this row.
  Correct: A motor shield was bought ($56.54 CAD, host's expense list; model not named there, the BOM names EX-MotorShield8874). Still not known: whether it was fitted at the 2026-12-15 fault and whether it survives. myConfig.h on main says none is fitted. The same list also shows '20 AWG wire, $24.62' and 'Power cord for the command station, $63.10'.
  Source: finances.md:56-60 (section 4); decisions.md D-737
- WRONG: H-70, H-71, P-48, P-49, P-52: each hatch has a 24 V supply with a 1 A fuse, load 0.6 A, 'magnet off, panel springs open'; and section 1.2: 'PR #289 and #290 give heights only'
  Problem: Out of date and the PR statement is wrong. The 0.6 A sum in LH 7.3 has 'Motor: none' for the hatch (magnet 0.25 A, relays and sensors 0.35 A): it is the hand-pulled hatch of LH question 4 (a). D-795 dropped that version ('motors from the start') and lists LH part 4, 5.3 and the stop design as 'to change'. PR 290 is the only hatch design and states a motor fed through J2 of a Rev H at up to 1.2 A, so a 1 A fuse and 0.6 A are not supported for the motorized hatch.
  Correct: Hatch: motorized from the start (D-795). PR 290 (head b3e1cd3) docs/wall-hatches.md: NEMA 17 stepper assumed, current at or under 1.2 A, feed through J2 on Rev H broken by the safety relay, spring opens the panel; cable sleeves T (track, 25 mm), L (12 V, 24 V, stops, alarm, 32 mm), D (data, 25 mm), T at least 50 mm from the others, no 120 V. Hatch 24 V load and fuse for the motorized version: not known yet.
  Source: decisions.md D-795 (line 592); PR 290 docs/wall-hatches.md:12-17, 33, 203-206, 234-237; lift-and-hatch-design.md:716-726, 753
- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- MISSING: D-582 PQ-407 (b): the test oval's two EX-CSB1 boards move to full-size Phase 1 after the oval's tests pass; no new CSB1 boards are bought for Phase 1. This is the decided source of the Phase 1 command station and booster and is not on the sheet (only PQ-402 is cited).
  Source: decisions.md D-582
- MISSING: Conflict not in section 7: D-440 requires 'the ONRAILSYNCOFF handler that powers A1 and A2 off on RailSync loss (P5-5)' before any live run. The oval draft (L-20, OV:689, 695) defines no ONRAILSYNCOFF handler on purpose, because a handler removes the firmware's own switch-off. No later decision changes D-440.
  Source: decisions.md D-440; test-oval-system.md:689, 695
- MISSING: Decided district rules not shown as decisions: D-589 PQ-116 (a) a district counts live only on valid decoded DCC packets; PQ-117 (b) on a dead district, e-stop every loco and power off that output; D-441 after a trip the district latches off, locos set to speed 0, power returns only on a person's command, plus the CSB1-side Pi-alive expiry.
  Source: decisions.md D-589, D-441
- MISSING: Track lift (PR 105) has two relays, not one: the lift-section relay and an approach relay, both opened in POWER_OFF. The lift-section coil is also energised in LOCKED_LOW with programming selected. H-60 lists one relay.
  Source: PR 105 docs/track-lift.md:127-129, 206-209
- MISSING: Hatch and track interlock facts in PR 290: a close request drops K4a and K4b (and SR-T) before the motor feed can close (W2); fixed hardware delay t_w 1.5 s from track proven dead to motor feed allowed (W3); how the panel passes the rails is open (rail gap at the panel plane, notches, or brush), and a rail gap 'must not short a booster output' (BT13).
  Source: PR 290 docs/wall-hatches.md:240-245, 321, 353-354
- MISSING: D-746 proposals that bear on N-21 and the reversing sections: control cupboard in or at the wellness room for Phase 1; rail cuts at the triangle and the wye when the track is laid, that piece left without power and locked; two or three GFCI groups.
  Source: decisions.md D-746
