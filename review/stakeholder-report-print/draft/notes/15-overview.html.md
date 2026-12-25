# Notes: 15-overview.html
D = KITT-coordination/decisions.md. DR3 = review/stakeholder-report-draft-2026-12-22/kitt-stakeholder-report-draft3.md. FS = review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md (old phase order, a draft). FIN = finances.md section 4.

## Diagram: facts and sources
- KITT LINK program exists, unfinished: DR3 A.1.5, SA-83; code-list-full-size (nothing on it started).
- Order station works on the bench, not tested with the Pi: DR3 A.1.5, SA-37. Card taps: DR3 D.1.3 (L-11).
- Order by phone: only "a web ordering app later", D-501; no design, SA-99. No program on the Pi accepts network connections, D-553.
- RONALD = Pi, hut 0 and network: D-690. First Pi broken: DR3 C.1.2. Replacement approved D-401, not in the purchases (FIN), and listed as still to buy in fig/cost.png.
- Hut 0 board exists, passed its pin test: DR3 C.1.2. Stop status D-574; stop lamp FS section 8. DR3 SA-93 says hut 0 is for the test oval only; D-690 and FS keep it, so it is shown.
- USB isolators: 4 ordered, D-686 (command station, hut 0, order station, one for the listening adapter or spare). The one for the lift cable is a fifth: planned, FS 5.4.
- Command station and booster ordered with two 15 V 5 A supplies: D-687, F-1. Only the command station drives trains: D-001, D-228.
- Listening adapter: chosen D-400, not ordered (oval-C-pi.md section 9).
- Lift cable and adapters: D-702 (2), FS 5.4 "part TO SELECT".
- Turnout huts: 16, one per turnout (D-739; fig/turnout-hut-wires.png). Planned, controller still open for full size (D-539).
- Lift boards: Rev H, D-530, D-695. No purchase recorded, so planned.
- Detectors 4: FIN. Three more are to be bought by the host (D-697), no receipt recorded. Need 16, one per block: D-741, D-213.
- Tag readers 15 of 16: D-741, F-14.
- 8 servos, 16 microswitches: D-687, D-737. Two switches per turnout (D-567), so 8 turnouts.
- Beams, signals, block lights planned: D-725, D-729, D-416. Some beam sensors were bought (FIN) but are not recorded as the planned type.
- Fridge parts bought: FIN. Lift A, unloader, lift B: D-733, D-739, plans only. Two wall openings: D-733.
- 12 V supply type: D-633, number for full size open. 24 V: one supply per machine, fig/power24.png, D-724; size open SA-67.
- Stops: D-509. Latching not designed: SA-75, SA-78. That the 12 V stays on is a proposal (Q-194 PQ-404 open), so not written in the diagram.
- Nothing powered: D-451.

## Table: facts and sources
- Stop buttons SA-75, SA-78, D-441. GFCI D-451, SA-69; electrician D-720. Supplies SA-18, SA-67, D-582. Track power check SA-08. Cabinet and screen D-543, SA-63 to SA-65.
- Hatches D-733, D-739, SA-46. Lift cable FS 1.2 O4, SA-56, SA-60. Brakes D-540, SA-81; catch D-583. Rail cut SA-47 (loading decided D-506), SA-48 (unloading open). Unloader board SA-43. Can holder SA-49. Huts D-539, D-738. Small parts DR3 A.4.5 list and SA-54. Programs SA-85, SA-89, SA-91.
- Triangle and wye D-734, fig/wye.png. Boosters SA-03, Q-195 PQ-402. Catch SA-50. Block lights 3, 4: D-735, PQ-408. Cancelled orders D-740.

## Left open or uncertain
- "2 boards may not be enough for Phases 2 and 3": DR3 proposes three boards for the older, larger plan. Not recalculated for 16/44/94 m.
- The unloader input count (8 needed, 5 on the board) is from DR3 and was not checked again after D-744, which adds switches.
- The hatch design work of the open PR #267 was not read.


## Changes by the checker, 2026-12-24
- Stop box: it said one master button and left out the track stop. Now it names master, track and machine stop, as chapters 30 and 38 (FS section 4).
- Triangle and wye moved from "later" to Phase 1: the triangle's track is laid in Phase 1 (D-734, D-739), and chapter 78 question 8 says the choice cannot wait.
- Catch under the track moved from "later" to Phase 1: the Phase 1 loop passes the lounge; chapter 12 and step 7 of chapter 86 have it in Phase 1.
- Open: three more detectors were to be bought (D-697); no receipt, so 4 of 16 stays.

## Draft 3
Language revised to STYLE.md. Changed or added in substance:
- Main computer: "destroyed in December 2026" (was "broken"): D-206, DR3 C.1.2. Footer now refers to the section "Re-Energizing the Test Track" (D-451) in place of "nothing may be powered now".
- 15 V supplies: two 5 A units, one each for command station and booster: finances.md F-1, D-687.
- "Listening adapter" is now "CAN listening adapter": D-400, D-686.
- Emergency stops, why the reset is open: does not latch as drawn, SA-75, SA-78, D-441.
- GFCI: combined leakage of all supplies can trip one device: full-size-connections-fable row 13. On paper only.
- 24 V rating follows the motor current: SA-67. Track power detection: a detector on dead rails reads empty: fable, "Between the areas".
- Hatches: state on loss of power: SA-46. Track cut-out: required at A (D-506), open at B (PQ-301, D-583).
- Unloader: approximately 11 inputs, 5 per board: fable row 3 (its own estimate; the motor and switch list is still missing). DR3 said 8.
- Triangle and wye: insulating gaps added; the short is there from the day the track is laid: fable row 5.
- Not in the table, only referred to: no controller assigned to the RFID reader and beams at A and B, hut address links (fable rows 1 and 4; section 41-fit).
- The wide section is 7.15 in high so that the page reads 98 %.

## Draft 3, checker, 2026-12-25
- The mention of an electrician is removed (STYLE.md rule 11); the number of GFCI devices follows a leakage measurement (connection review row 13, full-size system 3.5).
- New row: detection of a hand at the lifts and of a can on the track, needed for unattended operation (D-749, D-750; D-482, D-583).
- Occupancy detector and polarity explained.
