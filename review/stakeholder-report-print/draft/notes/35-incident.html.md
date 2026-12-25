# Notes for 35-incident.html

Short names as in 30-power.html.md. H2 = KITT-coordination/family/H2-find-120v-fault.md, H6 = family/H6-check-connected-equipment.md.

| On the page | Source |
|---|---|
| Date; vacuum on mains, running; metal part of the powered brush head touched a rail; spark at the track wire connection; board burnt; its own plug not connected | D-206, D-319 (a), H2 lines 17 to 28, LONG C.1.1 |
| Probably one rail; nobody touching; nothing tripped as far as known; brush head thrown away | H2 "Fault facts", D-208 |
| Not known if the wall outlet was a GFCI | D-319 (b) |
| Path from the controller on (USB, computer, screen, earth): only likely | H2 "Likely current path (not verified)"; D-206 "current path is not established"; LONG C.1.3. Dashed in the drawing. If the screen's plug has no earth pin the reading is wrong (LONG C.1.3) |
| GFCI "would have cut the power" listed under LIKELY | LONG C.1.3: "Probably, if the current returned through earth" |
| Main computer lost, red light only | H6; LONG C.1.2 |
| Hut 0 controller 67 of 68 pins, one BD20 bench test, both 2026-12-16 | H6. Hut 0's controller must still be re-flashed (H4); the detector still needs a test on live track |
| 6313, track, wires, screen, cables, supplies not checked | H6 (open, nobody assigned) |
| Unplug rules | D-208, D-327 (3), D-436; plug-in connector not fitted: LONG C.1.5 M3 |
| 4 isolators ordered | D-686, D-687, finances F-12. Delivery not recorded; no record of fitting |
| Floating supplies | D-327, D-451. Only one 12 V model is confirmed floating from its datasheet |
| Power ban and its conditions | D-215, D-451 (reading confirmed), D-660, D-675; review/pr271-272-review-2026-12-23.md |
| Safety review not passed yet | review/main-audit-2026-12-23.md line 9 ("main has not passed the D-660 audit") |
| Test track may start without GFCI | D-451 |
| Limits: silent live rail with floating supplies; both wires on both rails | TE section 2, cases A and B; LONG C.1.6 |
| Open: battery or hand tools only | TE section 2 (amends D-436, needs a yes) |
| Open: old computer supply | LONG C.3.10 (Q-131, "Not yet") |
| Open: certified products only | LONG C.3.9 (Q-130, waits for this report). Option "no rule" left out for space |

## Left open or left out
- The page does not say whether anybody was hurt: the records say only that nobody was touching the parts.
- Is the screen's plug earthed? One look at the plug would confirm or refute the likely path. Worth doing before the meeting.
- The incident rows of the long draft say the isolators have no purchase yes; D-686 and D-687 are newer and win.
- "Most are open" for the equipment checks: no check is recorded beyond the two tests above, and nobody is assigned (H6).
- A hand switch that disconnects all track wires (TE section 2) is only an idea without a design; left out.
- The replacement controllers are ordered (F-1); the replacement computer is approved but no order is recorded (F-2). Not on the page.
- The recovery of the old computer's drive (H1) is open; not on the page.


## Changes by the checker, 2026-12-24
- "Track controller" is now "command station"; date order as in the other chapters; drawing title says LIKELY path (D-206: path not established).
- Added: a GFCI for the layout does not help if the tool is plugged in elsewhere (track-electrics.md section 2, H2 fix item 3).
- Open: whether the screen's plug has an earth pin (H6).


## Draft 3

Language and headings follow STYLE.md. Changes in substance:
- Hut 0 controller 67 of 68 pins; occupancy detector tested on the bench only: H6.
- Neither isolators nor a GFCI saves the command station when live and neutral touch both rails: track-electrics.md section 2, case B.
- "Our check cannot see damage inside" became "a functional check cannot show damaged internal insulation": long draft C.1.2 (P5-12).
- "Known" became "Reported account": the records hold the owner's account, nothing was verified on hardware.
- The first heading is set at 20 pt so that it fits on one line.

## Draft 3, checker, 2026-12-25
- Approval of a power-on: "an owner or the operator" (D-451, reading 3). "Earth" became "ground". GFCI explained.
