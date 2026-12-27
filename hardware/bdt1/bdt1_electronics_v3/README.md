# Glacier Station electronics v3

Both Rev H boards upright in a taller back window of the room tower. Nothing moves to reach them and there is no hole in the shelf.

Status: model, checks, pictures and a print file. Nothing is printed, wired or tested. Nothing prints until after Christmas. EST marks an estimate. All sizes in mm.

Owner decisions this version follows: "Nothing moves, taller window" and "No, keep it all on top". Earlier decisions stand: nothing under the track, the can on the car is the widest and tallest thing on the train, software time limit only for the pinch, mountain C is the cover and nothing is fixed to it.

## Files

| File | What it is |
|---|---|
| `electronics_v3_3d.png` | cover lifted with both boards in view, close views, every connector named, tower before and after, board B at the lift, STOP pod and STOP circuit |
| `wiring_routes_v3.png` | plan, section, section at a tie bar, lead list with cable and cut length |
| `route_options_v3.png` | five ways across the track compared |
| `check_electronics_v3.json` | 26 pass, 0 fail, 11 information rows |
| `GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf` | the one current print file, 4 named plates |
| `slice_result.json` | grams and time per plate |
| `stl/` | `tower_v3.stl`, `rack_v3.stl`, `deck_tray_v3.stl`, `deck_peg.stl`, `stop_pod.stl` |
| `g3_model.py`, `g3_wiring.py`, `g3_check.py`, `g3_draw.py`, `g3_build.py` | the model and how each file above is made (`py -B <name>`) |
| `_src/`, `bambu_out_fixed.py`, `g3_common.py` | private copies of the project models this folder reads, so nothing outside this folder is written |

## What changed

| | v1 | v2 | v3 |
|---|---|---|---|
| Board A | in the window | on a door in the window | lower place, 16.2 behind board B, fixed |
| Board B | behind a screwed panel | on the rack behind the door | upper place at the window plane, fixed |
| To reach board B | 2 screws and a panel | one pull of a knob | nothing |
| Service points from the room, cover off, nothing moved | A 17, B few | A 16, B 16 with the door open | A 17 of 17, B 17 of 17 |
| Bench set | no change | no change | room tower changes |
| Shelf | no hole | one 12 mm hole | no hole |
| Leads across the track | 1 cable on a tie bar | 1 over, the rest under the shelf | all at the two tie bars |
| Mountain C | no change | no change | no change |

## Arrangement

The two boards stand one above the other, long side along the track, USB end at +y. Side by side needs 200 along the track and the tower has 159 between its side walls.

- Board B (gondola lift): upper place, face at x 111.8, z 38.0 to 78.0. Its parts end 0.2 inside the tower back face.
- Board A (unloader): lower place, face at x 95.6, z -2.6 to 37.4. It is 16.2 further in, so its upper connector row and 24 V terminal are not behind board B, and its 24 V and motor leads rise behind board B's plate through two slots in the rack step.
- Each board is held by 4 x M3 from the room side. Either board comes straight out with the other still wired (checked with the 22 high part box).
- USB-C of both boards: a straight plug goes in by hand along the board through the USB opening beside the main opening. The USB dock of the v1 tray is not used.

Service points per board (17): J21 to J26 IN1 to IN6, J8 LED1, J9 LED2, J5 SERIAL, J6 STOP, J3 MOTOR, J2 MOTOR SW, J7 FAN, both J1 24 V screws, the TMC2209 trim pot, USB-C. All 17 are reached on both boards in a straight line from the room side (level or rising to 30 degrees, square or 25 degrees to one side).

## Tower change

The room tower is the only bench set part that changes (bench part `tower`, bench plate 2). The bench folder is not edited. Print the tower from plate 3 of this folder's file in place of the tower on bench plate 2; the other two parts on bench plate 2 (wall stand, room stand) are unchanged. If the bench 3MF is to stay the single source for the bench set, its plate 2 needs rebuilding with `stl/tower_v3.stl`.

1. Back window: was 112 x 42 (y -72 to 40, z 2 to 44). Now a main opening 107.5 x 83 (y -74 to 33.5, shelf to deck underside, no sill and no head) and a USB opening 28.5 x 68.6 beside it (y 39.5 to 68).
2. Mullion 6 x 4 between the two openings, full height.
3. Both under-deck ribs end at 45 degrees (x 93 at their lower edge to x 105.5 at the deck). They clear board B and still print without support.
4. New rear rib 6 x 12 on the mullion, joined to the +y rib by a block.
5. The +y deck opening is 5.5 shorter (y 39.5 to 68).
6. Kerb 2 wide x 8 high on the back edge of the deck over the main opening.

Foot print, screw ears, motor seat, rod blocks, switch seats and side windows are the same. Volume 275.5 to 250.5 cm3.

Stiffness and strength (hand sums on sections cut from the model, E 2125 MPa, EST):

| | before | after |
|---|---|---|
| Second moment at the shelf, push across the track | 820,710 mm4 | 638,195 mm4 |
| Least second moment over the height | 457,693 mm4 | 398,570 mm4 |
| Deflection at the rack, 48 N stall | 0.015 | 0.018 |
| Bending stress at the shelf, 48 N | 0.18 MPa | 0.21 MPa (45 allowed in the layer plane) |
| Push along the track 20 N, side walls bending on their own | 0.015 | 0.029 |
| Deck back edge, 20 N finger load at mid span | head of the window held it | 11 MPa with the kerb, 0.8 deflection (63 MPa without the kerb) |
| Mullion as a strut | none | load about 18 N, Euler load 143 N |

Layout P3's own sum counts the two side walls only (433,541 mm4); they are not touched. The tower does not need a frame. The kerb is needed. Do not lift the unloader by the deck back edge.

## Crossing the track

Recommended: O1, on and under the two tie bars. See `route_options_v3.png`.

| Option | Result |
|---|---|
| O1 on and under the two tie bars | Recommended. Can 8.1 clear, cover 4.25, lift-off clear, carriages 0.6 (the same as the printed bars). Nothing printed. Cables 3.4 dia or less |
| O2 printed cable bridge or second bar | No. Carriages at y 108.0, bar to 112.0, cover rule line 112.25. A bridge leaves 0.85 or less to mountain C |
| O3 round the +y end over the snow shed | Fallback only. Needs a notch about 16 x 10 in mountain C, about 650 more cable per lead, depends on the shed |
| O4 at shelf level between the sleepers | Not possible. Touches the rails and is under the track |
| O5 board B at the lift | Best electrically. Not what was asked. Same bars, 3 thin cables in place of 7 |

O1 in detail:

- +y bar, sensor way. On top: wall cable of board A (A6, A8, A9). Under it, one under the other: gondola sensor cable (B3, B4), lamps (B5), STOP (A4 and B6 as two pairs in one cable), TRAIN OK (A11).
- -y bar, power way. On top: 24 V in (P1). Under it: gondola motor cable (B2).
- Space: 3.4 wide x 5 high on top of a bar, 3.4 wide x 16.8 high under it. The four cables under the +y bar are 11.8 high together.
- Held by 6 mm polyimide tape, two turns round bar and cables at each of the 6 notch pairs. A cable tie does not fit.
- Leads leave the tower by its two side windows, rise outside the side walls to the bar ends, come down 4 in front of the wall posts and end at two junctions on the ski tower chassis on the wall side (JS sensors at +y, JM power at -y). The runs on from there go down the wall lift through the gondola notch the shelf already has.
- The tight place: the cables are 0.6 from the carriages, the same gap the printed bars have. They must lie in the line of the bar.

Board B at the lift, plainly: yes, it belongs there. The gondola motor lead would be about 0.2 m in place of about 3 m, and the board would be serviced from the floor in place of a ladder at 2.4 to 2.6 m. The owner gives up having both boards in one place under the mountain and gets a second box (about 120 x 60 x 35, not designed) on show at the lift with its own 24 V and USB. The v3 tower and rack are the same either way.

## STOP button

Glacier Station has its own STOP button (owner requirement; a whole-train stop button is not decided, so this one is local).

- Button: 22 mm latching mushroom, 2 normally closed contacts (LA38 2NC on the buy list, DIYCNC $4.69 CAD). Confirm that it latches.
- Place chosen: a printed pod on the wall beside the wall lift on the +y side, button centre 1.1 m above the floor (EST), 64 beyond the side of the gondola path. Reason: the station is 2.4 to 2.6 m up, so a button at the station is out of reach from the floor; the person collecting the can stands at the pick-up, and a hand comes to this button from the room beside the gondola path, not through it and not past the unloader plates. It is on the sensor side, so the STOP cable goes down the wall with the lift sensor leads and away from the motor cable.
- Alternative: a second pod on the front edge of the train shelf beside the station, for work from the ladder. Its contacts go in series with the first (still one loop per board). The same printed pod fits; it is not in the print file. If a whole-train stop button is later put at the pick-up, this pod can move to the shelf edge.
- Not on mountain C: the pod is on the wall about 1.36 m below the station and its cable starts at JS outside the cover. The mountain lifts clean off as before.
- Pod: 48.8 wide x 48.8 high x 60.4 deep, back plate with a screw ear above and below, 22.3 hole, open underneath (contact blocks and wiring are reached from below), cable in at the top against the wall. Inside depth 55 (EST for the LA38). No anti-turn notch is modelled: file one if the button has a key.
- Checks: pod and button 39.6 clear of the gondola path over its whole travel; 1358 below the shelf, so nowhere near the train, the can or the plates; cable S1 clear of the gondola path by 19.4 and through the gondola notch of the shelf (no new hole).

Wiring (Rev H README: J6 STOP reads GP44 with a 4.7 k pull-down; wired closed to run; an open wire, an unplugged button or an unpowered board reads STOP):

- Contact 1 across the two pins of J6 on board A. Contact 2 across the two pins of J6 on board B. One twisted pair each.
- The two contacts are separate dry loops. Nothing is common to the two boards: no ground and no 3V3 goes from one board to the other. So yes, the two boards can share the one button, one contact each.
- Fail safe: button pressed, wire cut, plug out or board unpowered gives GP44 low on that board, which is STOP.
- Route: J6 of each board, own pair in the 4 core STOP cable under the +y tie bar to JS, then cable S1 (4 x 24 AWG, two twisted pairs) down the wall to the pod.

MOTOR SW (J2) and 24 V: J2 is in series with the driver motor supply and the logic stays on with it open. It is not wired to the STOP button in this design; both boards keep their link plug.

| Cut motor supply on STOP | For | Against |
|---|---|---|
| Board B (gondola lift) | a stop that does not depend on firmware | the 8 mm lead lift is held by motor current: with the driver unpowered a loaded gondola can creep down. Not recommended without a brake |
| Board A (unloader) | a stop that does not depend on firmware; the plates are level and nothing falls | needs a third NC block on the button and 2 x 20 AWG from J2 down to the pod and back, about 4.5 m of motor supply loop beside the signal pairs; the lift stop would still depend on firmware |

Firmware is not changed here. What it needs: GP44 low stops the step pulses at once on both boards; the lift board keeps its driver on at hold current; the unloader board may switch its driver off; the stop stays until the button is released and a resume command is given; STOP is reported to the Pi; GP44 is read at start-up before any move. The Rev H README says the board is not to run a motor until the firmware stop is approved by the owner.

## Lead table

Cut length = route plus slack, EST. Crossing leads end at JS or JM.

| Id | From | To | Cable | Cut | Crossing |
|---|---|---|---|---|---|
| A1 | A J1 24 V | terminal strip on the deck tray | 2 x 20 AWG red and black | 150 | none |
| A2 | A J3 MOTOR | unloader motor | 4 x 22 AWG, each phase pair twisted | 80 | none |
| A3 | A J2 MOTOR SW | link plug | 2 x 22 AWG | 30 | none |
| A4 | A J6 STOP | STOP button | own pair in the 4 core 28 AWG STOP cable | 510 | +y bar, under |
| A5 | A J21 IN1 | HOME switch, room plate | 2 x 26 AWG twisted | 200 | none |
| A6 | A J22 IN2 | HOME switch, wall plate | in the 6 core 28 AWG wall cable of board A | 580 | +y bar, top |
| A7 | A J23 IN3 | IN switch, room plate (optional) | 2 x 26 AWG twisted | 240 | none |
| A8 | A J25 IN5 | IN switch, wall plate (optional, JP3) | in the wall cable of board A | 590 | +y bar, top |
| A9 | A J24 IN4 | beam 1 receiver (optional) | in the wall cable of board A | 590 | +y bar, top |
| A10 | A J8 pin 1 and GND | beam 1 emitter (optional) | 2 x 26 AWG twisted | 250 | none |
| A11 | A J9 LED2 | TRAIN OK signal | 3 x 28 AWG | 560 | +y bar, under |
| A12 | A USB-C | by hand | straight plug, isolator when 24 V is on | - | none |
| B1 | B J1 24 V | terminal strip | 2 x 20 AWG red and black, twisted | 140 | none |
| B2 | B J3 MOTOR | gondola lift motor | 4 x 24 AWG, two twisted pairs, 3.4 dia | 550 | -y bar, under |
| B3 | B J21, J22 | lift limit switches | in the 6 core 28 AWG gondola sensor cable | 500 | +y bar, under |
| B4 | B J24, J26, 5 V | gondola beam pairs | in the gondola sensor cable | 540 | +y bar, under |
| B5 | B J8 LED1 | lamps on the ski tower heads | 3 x 26 AWG | 550 | +y bar, under |
| B6 | B J6 STOP | STOP button, own contact | own pair in the STOP cable | 540 | +y bar, under |
| B7 | B J7 FAN | 40 mm fan | the fan's own lead | 130 | none |
| B8 | B USB-C | by hand | as A12 | - | none |
| B9 | B J2 MOTOR SW | link plug | 2 x 22 AWG | 30 | none |
| S1 | JS (pairs of A4 and B6) | STOP pod on the wall, 1.1 m above the floor | 4 x 24 AWG, two twisted pairs, about 4.5 dia | 1730 | none (down the wall) |
| P1 | terminal strip | 24 V supply | 2 x 20 AWG thin wall, one above the other on the bar | 600 | -y bar, top |

Inside the tower each board has two harness lanes in front of its connector rows. Sensor leads run in the lower lanes to +y, pass between the two USB plug spaces and leave by the +y side window. Board B's motor lead and the 24 V run in the lane under the deck to -y and leave by the -y side window.

## EMI notes

1. Two ways over the track 221 apart: sensors at +y, motor and 24 V at -y.
2. Both cross the rails at 90 degrees, 88 or more above the rail top. No lead is nearer than 100 to a rail. Nothing is fixed to the track.
3. Motor phases: each coil as its own twisted pair.
4. Least distance between a motor lead and a sensor lead is 5.9, inside the tower where board B's STOP lead leaves its connector 8.7 from the MOTOR connector. The board fixes that.
5. Cables at the bars are 3.4 dia or less, so not screened there. If screened cable is wanted down the C-beam it starts at JS and JM, screen to GND at one end only.
6. 24 V as a star from the strip: one pair in, one pair to each board.
7. STOP: each board has its own pair and its own contact.
8. USB only with 24 V off or through an isolator. Nothing is left plugged in.
9. The gondola motor lead is about 3 m in total with board B in the station. That is the weakest point of this arrangement (see board B at the lift).

## Cooling

One 40 mm fan is enough (sums as v2, EST): both boards about 2 W at rest, 3 W average, 5 W worst; at half of the fan's free air flow the air warms 2.6 K at 3 W and 4.4 K at 5 W. Air path: in by the open wall side of the cover, down through the fan and the +y deck opening (now 741 mm2, was 884) into the USB bay, along the faces of both boards (the window is closed 4.25 in front of board B by the room wall of mountain C), out by the -y side window and the open tower front.

## Mountain C

No change and no notch. Every new part and lead is 4.25 or more from the cover. The 177 lift-off sweep is clear. No lead goes to the cover; the leads leave by its open wall side.

## Print file

`GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf`, written by `bambu_out_fixed.py`, sliced by the Bambu Studio command line. Bambu Studio was not opened and no load test was made, on the owner's instruction.

| Plate | Parts | Grams | Time |
|---|---|---|---|
| 1 | rack v3 | 26.1 | 48 min |
| 2 | deck tray v3 and 2 pegs | 22.0 | 49 min |
| 3 | room tower v3 | 185.8 | 4 h 9 min |
| 4 | STOP button pod | 40.3 | 46 min |
| Total | | 274.2 | 6 h 32 min |

X1C, 0.4 nozzle, 0.20 layer, 4 walls, 30 % infill on every plate (the writer has no per part settings, so the tower setting is used for all), no support, auto brim, textured PEI, grey PLA Basic. One colour; the AMS is not needed for these parts. The STOP pod can be any colour (yellow is usual behind a red stop button). The slicer gave the note "bed temperature too high than filament" on each plate: check the plate type and bed temperature before printing.

## Hardware list

| Item | Quantity |
|---|---|
| Rev H boards | 2 (in hand) |
| M3 x 6 pan head screws, boards to the rack stand-offs (EST, as v1) | 8 |
| Wood screws 3 x 12, rack to the shelf (blind, not through) | 2 |
| 40 mm x 10 fan, 24 V, with its screws (as v1) | 1 |
| Terminal strip on the deck tray, 24 V star point (as v1) | 1 |
| Terminal strip 12 way at JS and 6 way at JM, or JST plugs | 1 + 1 |
| JST-XH housings and crimps, pin counts as on Rev H (check on the board) | about 20 housings, 70 crimps |
| 6 core 28 AWG round cable, 3.4 dia or less (wall cable A, gondola sensors) | 1.2 m |
| 4 core 28 AWG round cable, 3.0 dia or less (STOP, two pairs) | 0.6 m |
| 3 core 28 AWG (TRAIN OK) | 0.6 m |
| 3 core 26 AWG, 2.8 dia or less (lamps) | 0.6 m |
| 4 x 24 AWG in two twisted pairs, 3.4 dia or less (gondola motor) | 0.6 m |
| 20 AWG thin wall wire, red and black | 1 m each |
| 26 AWG twisted pair (A5, A7, A10) | 0.7 m |
| 22 AWG wire (two link plugs, motor lead if the motor's own is short) | 0.4 m |
| STOP button LA38, 22 mm latching mushroom, 2 NC (buy list, DIYCNC $4.69 CAD) | 1 |
| 4 x 24 AWG cable in two twisted pairs, JS to the STOP pod (S1) | 1.8 m |
| Wall screws and plugs for the STOP pod, 4 dia | 2 |
| Cable clips on the wall for S1 | 6 |
| Polyimide tape 6 wide | 1 roll |
| Cable ties 2.5 x 100 | 20 |
| Stick-on tie bases | 4 |
| USB isolator and a USB-C lead with a straight plug | 1 |
| Printed duct | none |

Cable beyond JS and JM (C-beam lift, supply, TRAIN OK signal) is not in this list: the places are not decided.

## Assumptions

- Rev H part heights: 22 heat sink, 14.3 ESP32 and USB-C, 7 connectors, tails 3 (EST from the placement file).
- Board A is the unloader and board B the gondola lift. The places can be swapped.
- Shelf 15 thick. Cable diameters. USB plug 35 long. Device lead entry points. Junction places on the ski towers.
- E 2125 MPa, strength 45 MPa in the layer plane and 22 MPa across layers for the printed PLA (layout P3 figures).

## What the owner must measure or decide

1. Gap between the carriages and each tie bar on the printed bench set (model 0.6). With the cables taped on, turn the pinion by hand over the whole travel. If a cable rubs, use thinner cable or go to O5.
2. Real diameter of the cables bought: 3.4 or less at the bars.
3. Height of the tallest part on the real Rev H board and where it is, against the 22 box.
4. Connector pin counts on the board before buying housings.
5. Whether board B stays in the station or goes to the lift (O5).
6. Where the 24 V supply and the TRAIN OK signal go.
7. STOP pod: which side of the lift and what height (model: +y side, 1.1 m), and that the wall is free there. Depth of the real LA38 behind the panel against 55, and that it latches.
8. Whether STOP should also cut the unloader motor supply through J2 (third contact block). Not for the lift board.
9. Whether a second STOP pod is wanted at the shelf edge for ladder work.

## Not verified

- No part is printed. The 45 degree rib starts on the tower were not looked at in a slicer preview.
- The tower STL has one edge shared by four faces at the deck front; the bench set tower has the same edge and sliced. The v3 tower sliced without error by command line.
- The print file was not opened in Bambu Studio.
- Stiffness figures are hand sums, not tests.
- Heat and air flow figures are sums; the fan type is not chosen.
- The STOP circuit is on paper only: the button is not in hand and no firmware reads GP44 yet. The wall lift is shown as an outline in the STOP pod picture, not from its model.
- Cable behaviour at the bars (sag, tape hold over time) is not tested.
