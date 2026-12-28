# Sources, page 400 Turnout Assembly

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = test-oval system draft (marked do not build). DEC = decisions.md.

| Fact on the page | Source |
|---|---|
| Peco code 100 Electrofrog SL-E88 (right), SL-E89 (left); BOUGHT | TH-01 (DEC D-541 L338 item 4; D-737 L534; D-567 L364) |
| Test oval: T1 to T4 laid; four servos fitted on top of the board, wires not connected; no hut exists | Overall status paragraph; TH-65; TH-05 (DEC D-730 L527, D-732 L529) |
| Full size: 6, 12, 16 laid; 2, 8, 16 in use in Phases 1, 2, 3 (estimates) | TH-66 (DEC D-739 L536) |
| Points held by the Peco over-centre spring; servo powered only during a move | TH-04; TP-31 (DEC D-579 L376) |
| One hut per turnout; controller beside its turnout | TH-34 (DEC D-250, D-387, D-456) |
| Commands start only in EX-RAIL on the command station; no node or Pi service throws a turnout | TL-31 (DEC D-228 L96; D-207 L77) |
| Hazard 1: two microswitches prove each end; lined only when proven and fresh | TH-18 (DEC D-395 L192: "points proven by two end-of-travel contacts, lined only when sensed and fresh") |
| Hazard 1 causes: link unhooked, debris, servo stalled | TF-06 (link unhooked); TF-08 (servo stalls); sample page 126 cause list re-stated (debris) from HUT servo_top.png table ("a stone sits between the rails") |
| Hazard 2: three IR beams, occupancy detector, hold in the hut, move lock in EX-RAIL | TH-27; TF-22 (D-567 JQ-5); TS-01; TS-13 |
| Hazard 3: K-RT follows contacts in hardware; K-FE keeps frog dead during a move | TP-33 (DEC D-397 L194); TS-03, TS-11 |
| Hazard 4: keep-alive drops servo, lamps, frog in about 100 ms; dark signal = stop | TF-03; TP-32 (DEC D-329 L625) |
| Hazard 5: entering from the leg not set shorts the track; train moves only after positive lined confirmation | TF-24 (INST:124); TL-49 (DEC D-249 L680) |
| Status column DESIGNED: all mitigations are paper designs | Overall status paragraph |
| Control loop: EX-RAIL, DCC, hut, microswitches, CAN state frame, Pi lined latch, EX-RAIL | TL-30, TS-08, TL-34, TL-49 |
| DCC 15 V | TP-15 (15 V track supply) |
| CAN reports only | TL-31 ("CAN is for feedback") |
| Blind spot: about 55 mm + turnout length + 55 mm (estimate: each beam at least 55 mm outside the moving part, positions set on the bench at step 5 and measured at step 24; turnout length not read); vehicle drawing no current seen by nothing | TF-26 (TOS:712: "about 55 mm + the turnout's length + 55 mm apart ... neither length was read, U-45"); TH-30 ("estimate, set on the bench"); TN-06 (turnout length to be read: coordinator; measured at step 24: hut designer) |
| Hut 48 mm wide beside a single track; not constructed, fit not verified | TH-56 |
| Triangle and wye need a polarity-swap section, not designed | TH-68 (DEC D-734 L531; D-703 L500) |
| Spring holding the blade against the switch at both ends not tested; spring and switch forces not known | TN-03, TN-04 |

## Revision of 27 December (host marks)

HM = rev100/host-marks-219.md (host marks of 27 December on the 219-page sample).

| Change | Source |
|---|---|
| "Pi" replaced by R.O.N.A.L.D. (main computer software) in the control loop, the CAN term and the lined latch term; R.O.N.A.L.D. added to the terms | HM "Rules for the whole report" (design calls: call the main computer software R.O.N.A.L.D.); HM p12 ("Main computer" struck, "R.O.N.A.L.D." written) |
| Triangle and wye: "changes the direction of travel of a train" in place of "turns a train" | HM p43 ("CHANGE ITS DIRECITON OF TRAVEL") |


## R.O.N.A.L.D. meaning (after the Fable check, 28 December)

"Main computer software" changed to the central control system: the main computer, hut 0 and the control network they run (decisions.md D-690, D-767).
