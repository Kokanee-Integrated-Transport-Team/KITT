# Checker corrections to F-unload-order.md (Fable, 27 December 2026)

These override the sheet where they conflict.

- MISSING: Coverage note. About 680 of roughly 1,090 fact rows were opened at the cited source (most test-oval-system, decision, part-sheet, PR 280/121/263/160/105/189/282, ES, LH, TD, FS, BKD, BAD, main-branch rows). Every one of those matched except the items listed. Not opened row by row: the hardware-check hut.md rows cited in sheet C (H-numbers), SIG/CHK/FIG/CH60/MECH5 lines in sheet C, occupancy.py and link_layout.py lines in sheet D, PR 193 lines, TIL/DCCF lines in sheet B, and rows marked 'lead, not re-read'.
  Source: n/a
- WRONG: Section 9.1 diagram (and 9.2 by reference): 'J1 -> F1 3 A slow blow -> D1 -> C1 470 uF' with U1 and J2 branching after C1
  Problem: Wrong position of C1. C1 is not on the 24 V rail ahead of J2. It sits on the motor supply net VM, behind J2. With J2 open, C1 is disconnected from the input.
  Correct: J1 -> F1 -> D1 -> VIN; VIN feeds U1 (5 V buck) and J2 pin 1; J2 pin 2 -> VM -> C1 470 uF 35 V and TMC2209 VM (sheet E section 3.2 has it right).
  Source: PR #160 a6d956c pcb/board.py:83-88 (j_msw[1] += vin, j_msw[2] += vm, cp[1] += vm); README.md:20
- WRONG: 2.4 and conflict 8: Rev H boards A and B, 'Ordered, not delivered' against '2 (in hand)'; 'v3 text is the later design; delivery not confirmed in decisions'
  Problem: Out of date. The newest statements are riley316's of 2026-12-27, which the sheet does not cite: the boards are on order, none in hand.
  Correct: Ten Rev H boards of the 2026-12-20 revision are on order from PCBWay; whether production has started is not checked; the only quote on file is $97.19 USD for 5. 'In hand' in bdt1_electronics_v3/README.md:194 is not supported.
  Source: Issue #153 comment 8111804375 (2026-12-27 04:25 UTC); issue #173 comment 8111475567 (2026-12-27 04:06 UTC); PR #189 comment 8124401935 (2026-12-27 15:58 UTC); finances.md F-9
- WRONG: 2.4 STOP button: 'LA38, 22 mm latching mushroom, 2 NC contacts (DIYCNC $4.69 CAD)', status DESIGNED (to buy); used again in 4.1, 4.2 and diagrams 9.1, 9.2
  Problem: Out of date. riley316 withdrew the LA38 as a choice on 2026-12-27; sheet E records this, sheet F does not.
  Correct: The LA38 in the BDT-1 files 'was a placeholder in the render, not a choice'; it is not bought. The button and its contacts are to be specified by the stop design (coordinator and host); riley316 fits what is specified. The stop design proposes ES2a and ES2b with 4 NC blocks each at B.
  Source: Issue #173 comments 8110654576 (03:17 UTC) and 8111475567 (04:06 UTC), 2026-12-27; review/emergency-stop-design-2026-12-25.md:25, 35
- WRONG: 2.4 and 8 item 2: 24 V supply Mean Well LRS-75-24, status NOT KNOWN ('Count'); 'Whether the LRS-75-24 is bought: NOT KNOWN'
  Problem: Out of date. riley316 stated on 2026-12-27 that the supplies are not in hand and nothing but the Rev H boards is ordered.
  Correct: Not bought: 'The 24 V supplies are not in hand. They have to be bought.' Price list: one 24 V 75 W LRS-75-24, $15.89 CAD (DIYCNC), 'likely enough for the loading lift and the unloader (not checked against the load)'; 'Nothing below is ordered except the Rev H boards'.
  Source: Issue #173 comment 8110654576 (2026-12-27 03:17 UTC); PR #189 comment 8124401935 (2026-12-27 15:58 UTC)
- WRONG: 2.2 'Top and pick-up beams: IR break-beam pair, 2 pairs', status BOUGHT
  Problem: Status not supported. The cited line says 'Count. v3 buys 2 for a need of 4 with the unloader', and the 2026-12-27 price list has two break-beam pairs ($15.90, PiShop) and one more for the catch tray as items to buy, with nothing ordered.
  Correct: Not confirmed on hand: stock to be counted; 2 pairs to buy for B plus 1 pair for the catch tray; not ordered.
  Source: PR #282 gondola_lift_test_kit/hardware_list.md:66; PR #189 comment 8124401935 (2026-12-27 15:58 UTC)
- WRONG: 2.2 and 8 item 16: wall lift heights use rail top 2400 (model); 'the real track is about 2642 (unmeasured)'; room heights NOT KNOWN
  Problem: Leaves out the governing decision and the designer's newer check. D-523 (2) sets the rail at about 2.30 m and says the unloader and wall lift must be checked for 2.30 m; PR #289 is drawn for rail 2300. The 2642 figure is riley316's rough note, which the coordinator answered on #173 (a rail at 2642 could not pass under the beams).
  Correct: Planning value: rail about 2300 mm (D-523; PR #289 height stack). riley316, 2026-12-27: at rail 2300 the gondola floor is 11 mm above the rail top; option 1 whole lift 100 lower, travel 1350, C-beam 873 to 2373, pick-up floor 961, 45 s; option 2 pick-up kept at 1061, travel 1250, 42 s, bottom mount 96 to 196 long; largest travel with these mounts 1365, lowest pick-up 946; hand-off, mountain, bracket and cart checks not re-run; site measurement needed before the C-beam is cut.
  Source: decisions.md D-523 (2); issue #173 comment 8111814999 (2026-12-27 04:26 UTC); PR #289 docs/track-supports.md:132
- WRONG: 6.1 'Hand in the lifter: up to 48 N for about 1.05 s, held up to 1.5 s' citing pinch:33 and D-535
  Problem: Neither cited source says 1.05 s.
  Correct: pinch study: '48 N on one plate for 1.1 s (56 N if the trimmer is at full current), then held for up to 1.5 s'. D-535: 'about 48 N up to about 2.5 s'.
  Source: PR #282 pinch_design/R-unloader-pinch_design.md:33; decisions.md D-535
- WRONG: 2.1 CLOSED hard stops 'on the rods, 1.5 past CLOSED' citing [282:p3/README.md:226]
  Problem: Cited line does not support it: p3/README.md:226 is FMEA row 34 on light beam 1.
  Correct: The 1.5 follows from CLOSED 29.5 and hard stop 31.0 (model values, not measured).
  Source: PR #282 bdt1_bench_test_kit/README.md:73
- WRONG: Conflict 1: 'D-754 is newer and governs; the README text is stale' (D-540 waiver)
  Problem: Incomplete as of 2026-12-27: riley316 asked again for the waiver after D-754 (a request, not a decision). Sheet E records it; sheet F does not.
  Correct: D-754 still governs. riley316 (2026-12-27 03:17 and 04:06 UTC) does not accept it, asks to waive D-540 for the elevator and the unloader plates and to accept the three conditions for the wall lift, and asks the host to propose the accepted fix (part, ratings, mounting, Rev H pin). He states the fixed tray condition is met, the drop test is promised, and a brake motor is about $47 USD each with no brake output on Rev H.
  Source: Issue #173 comments 8110654576 and 8111475567 (2026-12-27); decisions.md D-754
- MISSING: Designer's price list of 2026-12-27 for B (before tax and shipping, nothing ordered except Rev H): unloader $41.00 CAD (two 8 mm rods $18.00, four linear bearings $20.00, two 625ZZ $3.00); wall lift $164.04 CAD (C-beam 1500 $94.50, lead screw about $33.00, coupler, bearings, brackets, T-nuts, anchors; cart and motor on hand); sensors and screws $19.75 CAD; catch tray $9.81 CAD plus about 170 g filament; BOS-1 'complete: built and working', no further cost; brakes, guards and floor frames not designed, no price.
  Source: PR #189 comment 8124401935 (2026-12-27 15:58 UTC)
- MISSING: D-754's three wall lift conditions with their status: fixed tray, drop test with a full can and 24 V removed, platform that lifts off by hand. riley316 states the tray is now fixed to the C-beam and the cart never descends while the tray reads full (condition 1 met by his statement), the drop test is promised and not run, and the third condition needs explaining ('lifts off what, and when').
  Source: Issue #173 comment 8110654576; PR #282 comment 8111699171 (2026-12-27 04:19 UTC); decisions.md D-754
- MISSING: Lead screw alternative, corrected by the designer: the 4 mm lead (90 s each way) is self-locking at friction 0.20 only, not at 0.10 or 0.15 (EST; hold on friction alone margin 2.6 to 7.7); the 2 mm lead self-locks at all three values, takes 180 s and is not recommended; the 8 mm lead does not self-lock (needs 0.35). Nothing tested.
  Source: PR #282 wall_lift_v2/README.md:50-62; issue #173 comment 8111814999
- MISSING: J2 on the BDT-1 boards after the stop design: riley316 reads the requirement as 'no wire link on J2, because your stop relay goes there' and asks for confirmation (not yet answered). The stop design puts station SR contact 1 in the Rev H J2 motor feed and contact 2 in the brake feed, with ES2a and ES2b (4 NC each, in series) feeding the unloader SR and the wall lift SR. Sheet F shows only the v3 link plugs.
  Source: Issue #173 comment 8110654576 item 5; review/emergency-stop-design-2026-12-25.md:25, 101-109
- MISSING: Coordinator's proposed wiring for B (lift and hatch design), which gives the hardware, power and logic connections the sheet marks 'not designed': zone node B (Mega, CAN id 20, rail address 120); K-C1 and K-C2 (G7SA-3A1B) from the plate-open switches; K-E1 and K-E2 from wall lift 'ready 1' (top A, lever) and 'ready 2' (beam, top B); REL contact and RELS opto; rail relays K-R1, K-R2 at B; Rev H input allocation for unloader and wall lift (3.3); wires W15, W16, W23, W24, W26, W45 to W51, W54 to W56, W60; 24 V sums unloader 1.6 A, wall lift 2.2 A; unloading sequence 5.2 steps 1 to 12 (spring return with every can). All proposed.
  Source: review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md:114-141, 159-166, 198-199, 232-245, 350-351, 373-374, 384-390, 400-406, 541-560, 716-724
- MISSING: TRAIN OK behaviour claimed by the designer: 'BDT-1 also has a TRAIN OK line that reads not OK when its board has no power' (sheet 4.1 says only 'level during reset not verified').
  Source: Issue #173 comment 8110654576 (2026-12-27 03:17 UTC)
