# F-unload-order: BDT-1 unloader and wall lift at B, and BOS-1 order station

Fact sheet for the revised stakeholder report (rev100). Read only; written 2026-12-27. Every fact has a source in square brackets. Nothing here is a new design. Where a source does not say, the item is under "Not known".

Status words: BUILT-TESTED (a source says it was run on a bench or track), BOUGHT (a source says ordered or on hand), DESIGNED (drawn or written, not built), PROPOSED (an open idea or concept, or a coordinator proposal not decided), NOT KNOWN.

## 1. Scope

### 1.1 Subsystems covered

1. BDT-1 Beer Delivery Terminal at place B: the two-plate lifter that takes a can off the flat car (with its hold-down fingers), the wall lift (C-beam, T8 lead screw, cart, gondola, magnet catch), the bottom catcher and pick-up tray (option E), the sensors, the two Rev H controller boards, the STOP button, power and the delivery sequence. Earlier names: "Glacier Station", "the unloader"; "gondola" is the cart on the wall lift; "layout P3" is the two-plate lifter [282:README.md:15].
2. BOS-1 Beer Order Station (equipment tag BOS-01 [main:docs/equipment-tags.md:57]): PN532 card reader, LED ring, ESP32-S3-Zero, firmware, case, power, the serial link to the Pi, and how an order reaches the railway.

### 1.2 Source keys used in the citations

| Key | Source | Version read |
|---|---|---|
| `282:` | PR 282 head, branch `member/riley316/bdt-1-delivery-terminal`, path prefix `hardware/bdt1/` | head `16cd15d` (2026-12-26 21:18 -07:00); PR opened 2026-12-25 05:50 UTC, draft |
| `189:` | PR 189 head, branch `feature/bos-1`, paths from the repo root | head `c06d8f4` (2026-12-27 04:19 UTC) |
| `160:` | PR 160 head (Rev H board), `hardware/beer_elevator/control_board/revH/README.md` | head `a6d956c` (2026-12-20) |
| `main:` | `origin/main` | `e60094d` (2026-12-27 00:43 UTC) |
| `D-nnn` | `decisions.md` on branch `coordination` (host decisions; the latest on a topic wins) | file as read 2026-12-27 |
| `rev:` | coordinator studies under `review/stakeholder-report-print/study/` (leads and proposals, not designer files, not decided) | as read 2026-12-27 |
| `282-body`, `189-body` | the PR description text on GitHub | as read 2026-12-27 |

In `282:` citations the file name is short for the path under `hardware/bdt1/`. Abbreviated folders: `bench_kit/` = `bdt1_bench_test_kit/`, `lift_kit/` = `gondola_lift_test_kit/`, `elec_v3/` = `bdt1_electronics_v3/`, `catcher_E/` = `bdt1_catcher_E_screws_slim/`, `p3/` = `pusher_test_p3/`, `pinch/` = `pinch_design/R-unloader-pinch_design.md`, `brackets/` = `sensor_on_cbeam_print/`.

### 1.3 Files read

PR 282: `README.md`, `SEQUENCE.md`, `bench_kit/README.md`, `bench_kit/hardware_list.md`, `bench_kit/bench_test_procedure.md` (power and STOP lines), `lift_kit/README.md`, `lift_kit/hardware_list.md`, `lift_kit/lift_test_procedure.md` (T5 and safety lines), `wall_lift_v2/README.md`, `wall_lift_v2/LIFT_BUY_LIST.md`, `elec_v3/README.md`, `pinch/`, `catcher_E/README.md`, `catcher_E/test_piece/README.md`, `bdt1_catcher_simplified/README.md` (lines 1 to 30), `p3/README.md`, `bdt1_bench/README.md`, `brackets/README.md`, `lit_sensor_holders_concept/README.md`, `gondola_cart_mount/README.md` (lines 1 to 40), PR body.

PR 189: `hardware/bos1/README.md`, `firmware/bos1/README.md`, `firmware/bos1/BOS1_PROTOCOL.md`, `firmware/bos1/main.py` (all 405 lines), `hardware/bos1/pcb_v1/README.md`, `hardware/bos1/housing/README.md`, `HOUSING.md`, `rev2/README.md`, `rev3/README.md`, `rev4/README.md`, `hardware/bos1/perfboard/BOS-1_wiring_sheet.html` and `BOS-1_esp_wiring.html` (text), PR body and commit list.

PR 160: Rev H `README.md`.

main: `docs/SAFETY.md` (lines 25 to 50), `docs/beer-delivery-runs.md`, `docs/full-size-layout.md` section 8, `docs/MQTT_TOPICS.md`, `docs/equipment-tags.md`, `docs/test-track-sensors/README.md`, `kitt/beer_places.toml`, `services/pi_services/link_order_places.py` (header), `services/pi_services/link_run_mode.py` (lines 50 to 69); a search of `services/` for BOS, TAP and card intake.

Decisions: D-287, D-311, D-333, D-341, D-425, D-426, D-427, D-446, D-480, D-481, D-482, D-501, D-503, D-504, D-509, D-511, D-520, D-524, D-530, D-535, D-540, D-545, D-553, D-574, D-583, D-616, D-664, D-667, D-671, D-686, D-687, D-702, D-715, D-719, D-720, D-739, D-744, D-754, D-756, D-823.

Leads checked: `review/full-size-connections-fable-2026-12-25.md` (B-rows), `rev:mechanisms/02-unloader/page.html`, `rev:mechanisms/11-order/page.html`, `rev:lift-design/part-2-machines.md`, `rev:stop-design/emergency-stop-design.md`. They are cited only as proposals or findings by the coordinator, never as designer facts.

### 1.4 Overall state, in one table

| Item | State | Source |
|---|---|---|
| BDT-1 | Design files only. Nothing printed, built, wired, powered or tested on hardware | [282:README.md:3], [282-body] |
| BDT-1 measured values | None: no part printed, no bought part measured, no force, current, speed or time measured | [282:README.md:91] |
| BDT-1 station firmware | Not written. The two MicroPython scripts are bench scripts, one mechanism each, not to be saved as `main.py` | [282:README.md:62], [282:README.md:115] |
| BOS-1 perfboard, reader and 24-LED ring | Work on the perfboard; not tested with the Pi | [189:hardware/bos1/README.md:8], [189:hardware/bos1/README.md:10], [189-body] |
| BOS-1 board v1 | Designed, not ordered | [189:hardware/bos1/README.md:11], [189:hardware/bos1/pcb_v1/README.md:3] |
| BOS-1 case rev 3 and rev 4 | Not printed or test fitted | [189:hardware/bos1/README.md:9] |
| Pi side of the BOS-1 link | Not on main: a search of `services/` finds no BOS, TAP or card intake; the only "order station" text is the e-stop label ES6 | [main:services/pi_services/link_run_mode.py:67] |

## 2. Hardware

### 2.1 BDT-1 two-plate lifter (layout P3), including the hold-down fingers

Mechanism: a gantry on two 8 mm steel rods across the track 96 above the rail, between a room tower and two wall posts; two carriages on the rods in ball bushings, one per plate; each plate hangs on two 8 mm pins; one NEMA 17 under the tower deck, shaft up, turns one 14-tooth pinion between two racks, a ball bearing behind each rack [282:p3/README.md:15]. Nothing is under the plywood or between the rails [282:p3/README.md:15]. Height above the rail 118 [282:p3/README.md:140]. Overall 285 wall to room by 224 along the track by 122 high [282:p3/README.md:141].

| Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Stepper motor | NEMA 17, 5 mm D shaft, 4 wires; taken as 17HS19-2004S1, 2.0 A, 0.59 N.m (label not read) | 1 | Under the room tower deck, shaft up | BOUGHT (on hand; rating not confirmed) | [282:bench_kit/hardware_list.md:23], [282:README.md:101] |
| Pinion | Printed, 14 teeth, module 1.5, 65.97 mm per turn, collar pocket | 1 | On the motor shaft between the racks | DESIGNED | [282:bench_kit/README.md:71], [282:p3/README.md:295] |
| Pinion hub collar | Steel set screw collar, 5 bore, 10 OD, 6 wide, M3 x 8 in place of its screw | 1 | In the pinion hub, on the shaft flat | NOT KNOWN (not found; "not found yet" in the BOM) | [282:bench_kit/hardware_list.md:22] |
| Guide rods | 8 dia hardened ground shaft, 200 long (cut from 2 x 400) | 2 | Across the track, tower to wall posts | DESIGNED (to buy) | [282:bench_kit/hardware_list.md:17] |
| Plate pins | 8 dia x 90, hardened dowel or cut shaft | 4 | Carriage bosses into plate lugs | DESIGNED (to buy) | [282:bench_kit/hardware_list.md:18] |
| Linear ball bushing | LM8LUU, 8 x 15 x 45 | 4 | Two pressed into each carriage | DESIGNED (to buy) | [282:bench_kit/hardware_list.md:19] |
| Rack back bearing | 625ZZ, 5 x 16 x 5, on M5 x 25 with washer | 2 | Behind each rack, on tower posts | DESIGNED (to buy) | [282:bench_kit/hardware_list.md:20], [282:bench_kit/hardware_list.md:37] |
| CLOSED hard stops | Steel set screw collar, 8 bore, 8 wide, about 16 OD | 2 | On the rods, 1.5 past CLOSED | DESIGNED (to buy) | [282:bench_kit/hardware_list.md:21], [282:p3/README.md:226] |
| Hold-down fingers | M3 x 10 set screw, flat point, one at each end of each plate; tip set 0.5 above the car side rail with a feeler | 4 | A finger at each end of each plate | DESIGNED | [282:bench_kit/hardware_list.md:33], [282:p3/README.md:117], [282:p3/README.md:311] |
| Pin clamps | M3 brass heat-set insert plus M3 x 6 cup point set screw | 16 + 16 | 8 in carriage bosses, 8 in plate lugs | DESIGNED | [282:bench_kit/hardware_list.md:31], [282:bench_kit/hardware_list.md:32] |
| Printed parts | Room tower, wall stand, room stand, two carriages (long and short rack), room plate, wall plate, two tie bars, pinion, gauges | 13 pieces, 681 g, 15 h 06 min | Bench set, 3 plates | DESIGNED (print file, not printed) | [282:bdt1_bench/README.md:34], [282:README.md:49] |
| Room tower v3 | Replaces bench tower; taller back window for both boards | 1, 185.8 g | Plate 3 of electronics file | DESIGNED | [282:elec_v3/README.md:49], [282:elec_v3/README.md:184] |
| HOME switches | Lever microswitch, KW11 or SS-5GL size | 2 (one per plate) | Plate lugs (cams) | BOUGHT (on hand per owner's brief 2026-12-22; BOM listed to buy) | [282:bench_kit/hardware_list.md:61] |
| IN switches (optional) | Same lever switch | 2 | Plate lugs, make at travel 8.5 | DESIGNED (off in bench config) | [282:SEQUENCE.md:28], [282:bench_kit/README.md:118] |
| TRAIN CLEAR loop switches | Same lever switch, one per plate, in series | 2 | Other end of each plate | DESIGNED (in P3; not in the v3 lead table) | [282:p3/README.md:195], [282:p3/README.md:394] |
| Can-on-car beam (beam 1) | Adafruit-type IR break-beam pair, 3 mm LED, 5 V, open collector | 1 pair | Diagonal across the car, 55 above the rail | BOUGHT (pairs on hand per owner's brief); type for the station not defined | [282:bench_kit/hardware_list.md:62], [282:p3/README.md:395], [282:SEQUENCE.md:26] |
| Ramp-end beam (beam 2) | Same pair | 1 pair | Bench ramp only; on the shelf it moves to the gondola | DESIGNED (bench only) | [282:SEQUENCE.md:32], [282:p3/README.md:63] |
| Car-in-position sensor (S1) | Not designed | 1 | At the track | NOT KNOWN | [282:SEQUENCE.md:25] |
| Magnetic release links | 10 x 3 neodymium magnet plus M4 x 10 steel screw in an insert, per plate; lever switch on each link | 2 links, 2 switches | Between each rack and its carriage | PROPOSED (concept, not in the solid model; left off the bench set) | [282:pinch:21], [282:pinch:229], [282:pinch:235], [282:bdt1_bench/README.md:110] |
| Electronics bay (P3) | Printed bay for two Rev H, 40 mm fan, terminal strip | 1 | Behind the room tower | DESIGNED, replaced by electronics v3 arrangement | [282:p3/README.md:161], [282:elec_v3/README.md:3] |

Key lifter numbers (model or estimate, none measured): travel HOME 0, HOME switches open at 1.0, approach ends 8.5, can touched 11.0, roll-over 27.2, CLOSED 29.5, never past 30.5, hard stops -2.0 and 31.0 [282:bench_kit/README.md:73]; 48.50 steps per mm at 1/16 [282:bench_kit/README.md:72]; speeds approach 20, lift 20, open 40, slow 10 mm/s [282:bench_kit/README.md:74]; force 12 N approach, 48 N lift at stall, 56.2 N at full current (EST) [282:README.md:97]; close 1.48 s, open 0.74 s [282:p3/README.md:138]; gap to gondola 2.50, to signal bridge legs 3.30 with the track 193 from the wall [282:p3/README.md:150], [282:p3/README.md:151].

### 2.2 BDT-1 wall lift (v2)

Mechanism: cart on a 1500 C-beam 40 x 80 with a T8 lead screw, 8 mm lead, motor at the bottom; travel 1350; about 46 s each way at 30 mm/s (EST) [282:README.md:10]. Top switch is home; bottom switch is over-travel 3 below the pick-up [282:wall_lift_v2/README.md:177].

| Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Rail | C-beam 40 x 80, black, V-slot, cut to 150 cm (DIYCNC, pre-order) | 1 | On the wall, 973 to 2473 above floor in the model | DESIGNED (to buy; purchase approved D-426, seller at designer's judgment D-427) | [282:wall_lift_v2/LIFT_BUY_LIST.md:23], [282:wall_lift_v2/README.md:5], [D-426], [D-427] |
| Cart | C-Beam gantry plate 77.15 x 77.15 x 6, 4 mini V wheels inside the channel, eccentric spacers | 1 | On the rail | BOUGHT (on hand, owner 2026-12-23) | [282:lift_kit/hardware_list.md:12], [282:wall_lift_v2/LIFT_BUY_LIST.md:24] |
| Lead screw | T8, 4 start, 2 mm pitch, 8 mm lead, 1500 (Spool3D, stock not confirmed) | 1 | Hangs from the top bearing | DESIGNED (owner's choice 2026-12-23; to buy) | [282:wall_lift_v2/LIFT_BUY_LIST.md:11], [282:wall_lift_v2/LIFT_BUY_LIST.md:15] |
| Alternative screw | T8 4 mm lead, 304 stainless, 150 cm, with 4 mm nut block | 1 | Same | PROPOSED (fallback if T5 fails) | [282:wall_lift_v2/LIFT_BUY_LIST.md:13], [282:wall_lift_v2/README.md:65] |
| Nut block | Anti-backlash, OpenBuilds type, 8 mm lead, 2 x M5 x 20 low profile | 1 | Bolted to the cart plate | NOT KNOWN (possibly on the cart; lead to be checked) | [282:wall_lift_v2/LIFT_BUY_LIST.md:12], [282:wall_lift_v2/LIFT_BUY_LIST.md:121] |
| Bearings | F688ZZ flanged, 8 x 16 x 5 | 2 | Top mount (flange up), bottom tower | DESIGNED (to buy) | [282:wall_lift_v2/LIFT_BUY_LIST.md:32], [282:wall_lift_v2/README.md:30] |
| Lock collar | 8 bore, up to 25 OD x 8 | 1 | Above the top bearing | DESIGNED (to buy) | [282:wall_lift_v2/LIFT_BUY_LIST.md:33] |
| Coupler | Flexible 5 to 8, D19 L25 | 1 | Inside the bottom channel end | NOT KNOWN (possibly 1 on hand) | [282:wall_lift_v2/LIFT_BUY_LIST.md:35] |
| Motor | NEMA 17, 48 long, 5 mm shaft, taken as 2.0 A, 0.59 N.m, detent 15 mN.m assumed | 1 | Under the rail bottom end, shaft up, printed cover 915 to 963 | BOUGHT (on hand, count not stated; unloader also needs one) | [282:lift_kit/hardware_list.md:54], [282:wall_lift_v2/README.md:38], [282:wall_lift_v2/README.md:46] |
| Printed end mounts and motor cover | Grey ASA, 3 parts, 110.0 g, 3 h 49 min | 1 set | Rail ends | DESIGNED (print file, not printed) | [282:wall_lift_v2/README.md:204], [282:wall_lift_v2/README.md:210] |
| Limit switches | Lever microswitch SS-5GL or KW11-3Z, plain hinge lever, on M2 x 12 and nuts, slotted 3 each way | 2 (top home, bottom over-travel) | Ear on the +y side of each end mount, wiped by the plate side edge | BOUGHT (on hand, count not stated) | [282:wall_lift_v2/LIFT_BUY_LIST.md:46], [282:wall_lift_v2/README.md:176] |
| Hard stops | 2 thick rubber pads, 4 pieces 17 x 5 | 4 | Two each end, each side of the screw | DESIGNED (to buy) | [282:wall_lift_v2/README.md:173], [282:wall_lift_v2/LIFT_BUY_LIST.md:49] |
| Magnet catch | 8 x 3 neodymium disc N35 on the hanger; loose steel M4 x 20 SHCS (not stainless) hanging in the top mount nose on nyloc nut and washer | 1 set | Top position | DESIGNED (to buy) | [282:wall_lift_v2/README.md:81], [282:wall_lift_v2/README.md:82], [282:wall_lift_v2/LIFT_BUY_LIST.md:50] |
| Wall brackets | 2020 corner bracket, in the rear side slot at s 150, 550, 950, 1350 | 8 | Wall: 3-5/8 in. steel stud, 1/2 in. gypsum | DESIGNED (to buy; owner's call on anchors) | [282:wall_lift_v2/README.md:181], [282:wall_lift_v2/LIFT_BUY_LIST.md:61] |
| Wall anchors | 3/16 in. snap toggle on board only; no. 8 x 1-1/4 in. self-drilling on a stud flange | up to 8 | Per bracket | DESIGNED | [282:wall_lift_v2/LIFT_BUY_LIST.md:62], [282:wall_lift_v2/LIFT_BUY_LIST.md:63] |
| Gondola and hanger | Printed gondola (PLA) and hanger (grey ASA); gondola 143 inside after 2026-12-24 | 1 set | On the cart | DESIGNED, ON HOLD (cart shell not to be built) | [282:gondola_cart_mount/README.md:3], [282:README.md:66], [282:README.md:111] |
| Sensor brackets | Printed, grey ASA plus white PLA lamps, 91 g | 1 set (top pair, pick-up pair) | Rear side slot of the C-beam | DESIGNED (print file) | [282:brackets/README.md:38], [282:README.md:56] |
| Top and pick-up beams | IR break-beam pair, 3 mm LED, 5 V | 2 pairs | Top stop and pick-up stop, along the can axis | BOUGHT (count; v3 buys 2 for a need of 4) | [282:lift_kit/hardware_list.md:66], [282:lift_kit/README.md:45] |
| Pick-up lamps | 10 wide LED strip, 3 LEDs, 50 long (WS2812 type taken from elevator scripts) | 2 | Front of each pick-up bracket cabin | BOUGHT (on hand, length to check) | [282:lift_kit/hardware_list.md:68], [282:lift_kit/README.md:46] |

Lift numbers (EST unless noted): 400 steps per mm at 1/16; run 30, homing 10, slow 8, start 2 mm/s; ramp 40 mm/s2; limit 34 mm/s [282:lift_kit/README.md:107], [282:lift_kit/README.md:110], [282:lift_kit/README.md:112]; currents run 0.5 A RMS, homing 0.3 A, hold 0.15 A with a can aboard [282:wall_lift_v2/README.md:71], [282:wall_lift_v2/README.md:72], [282:wall_lift_v2/README.md:73]; stall 108 N at run current, 65 N at homing [282:wall_lift_v2/README.md:174]; whip about 327 rpm, run 225 rpm [282:wall_lift_v2/README.md:63]; lead 8 not self-locking (lead angle 20.0 deg against friction angle 8.8 deg) [282:README.md:99]; moving mass 0.73 kg [282:wall_lift_v2/README.md:46]; pick-up gondola floor 1061, can centre 1094 above floor in the model [282:wall_lift_v2/README.md:157]; the real track is about 2642 (unmeasured) against 2400 in the model [282:wall_lift_v2/README.md:5].

### 2.3 BDT-1 bottom catcher and pick-up tray (option E, owner's choice 2026-12-26)

| Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Slim tray | Printed one piece, 205 x 166 x 85, about 171 g, cradle 2.0 thick, 2 deg ramp, 45 deg stop, front flange 2.4 x 17 for the light bar | 1 | Clamped to the C-beam side face, no wall holes | PROPOSED (DRAFT, not sliced, not printed) | [282:catcher_E/README.md:34], [282:catcher_E/README.md:44], [282:catcher_E/README.md:110], [282:README.md:85] |
| Screw pegs | M5 x 60 fully threaded, head down, captive hex nut in strap pocket, jam nut on top, M5 dome nut on top end | 2 (+ 4 nuts, 2 dome nuts) | Strap under the cart, 66 centres, 34.1 from hanger face | PROPOSED | [282:catcher_E/README.md:11], [282:catcher_E/README.md:12], [282:catcher_E/README.md:13], [282:catcher_E/README.md:14], [282:catcher_E/README.md:101] |
| Clamp | M5 x 10, M5 T-nut, M5 washer | 4 each | C-beam side slots | PROPOSED | [282:catcher_E/README.md:104] |
| Gondola change | Two 14 dia holes through floor and belly, lip moved to x 58 at 3.83 high, ledge falling 2 deg to the room | 1 tub | Gondola | PROPOSED (the present gondola cannot be used) | [282:catcher_E/README.md:24], [282:catcher_E/README.md:25], [282:catcher_E/README.md:27] |
| Light bar | 144 x 16 x 7.5, 9 pixels at 16.7 pitch (concept) | 1 | Tray front flange | PROPOSED | [282:catcher_E/README.md:107], [282:lit_sensor_holders_concept/README.md:39] |
| CART-EMPTY beam and TRAY beam | Beam pairs, type not chosen | 2 | 6 holes in tray ears; tray beam 33.5 above tray floor | PROPOSED | [282:catcher_E/README.md:108], [282:catcher_E/README.md:64] |
| Peg test piece | Two printed parts, about 39 g | 1 | Bench | PROPOSED (not printed) | [282:catcher_E/test_piece/README.md:32] |

### 2.4 BDT-1 electronics (v3 arrangement)

| Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Controller board A (unloader) | Rev H, 100 x 40, 24 V in | 1 | Lower place in the room tower window | Conflict: "Ordered, not delivered" (2026-12-22) against "2 (in hand)" (v3 list); see section 7 | [282:bench_kit/hardware_list.md:71], [282:elec_v3/README.md:194], [160:README.md:11] |
| Controller board B (wall lift) | Rev H | 1 | Upper place in the tower; option O5 puts it at the lift | as above | [282:elec_v3/README.md:40], [282:elec_v3/README.md:95] |
| MCU module | Waveshare ESP32-S3-Zero in sockets J10, J11 | 1 per board | On each Rev H | BOUGHT (at least 1 on hand; 3 needed in the project) | [282:lift_kit/hardware_list.md:85], [160:README.md:15] |
| Motor driver | BigTreeTech TMC2209 V1.3 in StepStick socket, MS1 = MS2 = 3V3, UART write only on GP43 | 1 per board | On each Rev H | DESIGNED (v3 buy list: buy 3 at $10.80 CAD each) | [282:lift_kit/hardware_list.md:86], [160:README.md:18] |
| 24 V supply | Mean Well LRS-75-24, open frame, needs a cover over the mains terminals (v3 buy list) | 1 | Not decided | NOT KNOWN (status "Count"; location to be decided) | [282:lift_kit/hardware_list.md:89], [282:elec_v3/README.md:235] |
| STOP button | LA38, 22 mm latching mushroom, 2 NC contacts (DIYCNC $4.69 CAD); latching to be confirmed | 1 | Printed pod on the wall, +y side of the lift, centre 1.1 m above floor (EST) | DESIGNED (to buy) | [282:elec_v3/README.md:101], [282:elec_v3/README.md:102] |
| STOP pod | Printed, 48.8 x 48.8 x 60.4 | 1, 40.3 g | Wall beside the wall lift | DESIGNED | [282:elec_v3/README.md:105], [282:elec_v3/README.md:185] |
| Rack, deck tray, pegs | Printed | 1 set | In the tower | DESIGNED | [282:elec_v3/README.md:182], [282:elec_v3/README.md:183] |
| Fan | 40 x 10 fan on J7 (conflict on voltage, see section 7) | 1 | Tower | DESIGNED | [282:elec_v3/README.md:197], [160:README.md:24] |
| Terminal strip | 24 V star point on the deck tray; 12 way at JS, 6 way at JM | 1 + 2 | Deck tray; junctions on the ski tower chassis | DESIGNED | [282:elec_v3/README.md:198], [282:elec_v3/README.md:199] |
| Inline USB isolator | Required whenever USB-C is in with 24 V on (bench) | 1 | Bench | NOT KNOWN (lift list: "Count"); the 4 isolators of D-686 and D-687 are assigned to other links | [282:lift_kit/hardware_list.md:90], [160:README.md:37], [D-686], [D-687] |
| Bench option B controller | 30-pin ESP32-WROOM-32 DevKit, A4988, 12 V supply, 2 A fuse, 470 uF | 1 set | Bench only | BOUGHT (on hand, the elevator breadboard setup) | [282:bench_kit/hardware_list.md:85], [282:bench_kit/hardware_list.md:88], [282:bench_kit/hardware_list.md:89] |

### 2.5 BOS-1 order station

| Part | Model or part number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| MCU | Waveshare ESP32-S3-Zero, in sockets | 1 | Perfboard in the back box | BUILT-TESTED (bench, not with the Pi) | [189:hardware/bos1/README.md:18], [189:hardware/bos1/README.md:8] |
| Card reader | Generic red "PN532 NFC RFID Module V3", about 43 x 40, NXP PN532, 13.56 MHz, switches set to SPI; Amazon kit, seller not recorded. Tag `BOS-01-RDR-01` | 1 | Reader carrier behind the tap window, antenna to the front | BUILT-TESTED (bench) | [189:hardware/bos1/README.md:28], [main:docs/equipment-tags.md:57] |
| Tags | White card and key fob from the kit; type not confirmed (kits normally MIFARE Classic 1K); firmware reads the UID only, ISO 14443A | 2 | User | BOUGHT (on hand) | [189:hardware/bos1/README.md:29] |
| LED ring | WS2812-type, 24 LEDs, 72 mm OD, data on GP6 | 1 | On the diffuser skirt behind the window | BUILT-TESTED (works on the perfboard) | [189:hardware/bos1/README.md:20], [189:hardware/bos1/housing/rev2/README.md:3], [189:firmware/bos1/README.md:14] |
| Perfboard | 40 x 38.9 (4 x 6 cm board cut at hole row 13); D2 1N5819, D1 1N4001, R1 220 ohm, two 1 x 9 sockets | 1 | Back box | BUILT-TESTED ("Built and working") | [189:hardware/bos1/README.md:10], [189:hardware/bos1/perfboard/BOS-1_wiring_sheet.html "Parts" and "Build notes"] |
| 5 V supply | USB-C power outlet or USB-C supply; rating "1 A or more" (wiring sheet) or "2 A or more" (housing README) | 1 | Wall outlet | NOT KNOWN (model not named) | [189:hardware/bos1/perfboard/BOS-1_wiring_sheet.html "Build notes"], [189:hardware/bos1/housing/README.md:78] |
| USB-to-serial adapter | 3.3 V logic adapter, appears as `/dev/ttyUSB*`, udev rule on its serial number | 1 | Pi USB port | NOT KNOWN (model not named; D-545 asks for FTDI or CP2102N class) | [189:firmware/bos1/BOS1_PROTOCOL.md:11], [D-545] |
| USB isolator for the BOS-1 link | Adafruit 2107 | 1 of 4 | Between the Pi and the BOS-1 adapter | BOUGHT (ordered from adafruit.com; delivery not recorded) | [D-686], [D-687], [D-503], [D-520] |
| Board v1 | 54 x 46, 2 layers: Zero in sockets, J3 PN532 (XH-6), J4 LED ring with U1 74AHCT1G125, R1 330R, R2 10k, C1 470 uF; J5 serial backup; BZ1 12 mm buzzer on GP12 via Q1 MMBT3904; F1 0.75 A PTC; J6 and JP1 external power | 1 | Replaces the perfboard | DESIGNED (passes KiCad DRC; not ordered, built or tested) | [189:hardware/bos1/pcb_v1/README.md:3], [189:hardware/bos1/pcb_v1/README.md:9], [189:hardware/bos1/pcb_v1/README.md:13] to [:19] |
| Case rev 4 | One-piece front plate with light shield and diffuser (white and blue), dark reader carrier, white back box; text "TAP CARD FOR HAPPINESS"; two USB-C openings | 1 | Wall, about 90 x 140 face | DESIGNED (not printed or test fitted) | [189:hardware/bos1/housing/rev4/README.md:3], [189:hardware/bos1/housing/rev4/README.md:7] to [:9], [189:hardware/bos1/housing/README.md:3] |
| Case fixings | 8 neodymium 8 x 3 magnets (plate to box), 3 x M3 x 8 (carrier), 2 x #6-32 x 1/2 in. to a single-gang old-work low-voltage bracket | as listed | Wall | DESIGNED | [189:hardware/bos1/housing/README.md:54], [189:hardware/bos1/housing/README.md:56], [189:hardware/bos1/housing/README.md:57], [189:hardware/bos1/housing/README.md:61] |
| Earlier case (rev 1) | Front plate, diffuser, carrier, back box | 1 | | NOT KNOWN whether printed; plate 3 is described "for a front plate already printed" | [189:hardware/bos1/housing/README.md:40] |
| Station e-stop ES6 | 2 NC (coordinator proposal); listed on main as ES6 "order station" on circuit M, indication only | 1 | Order station | PROPOSED (D-509 requires an e-stop at BOS) | [main:services/pi_services/link_run_mode.py:67], [main:services/pi_services/link_run_mode.py:69], [rev:stop-design/emergency-stop-design.md:31], [D-509] |

## 3. Power

AWG to mm2 by the standard AWG table (not from the sources): 20 AWG 0.52 mm2, 22 AWG 0.33 mm2, 24 AWG 0.20 mm2, 26 AWG 0.13 mm2, 28 AWG 0.08 mm2.

### 3.1 BDT-1 (Rev H boards A and B)

| Load | Wall supply | Fuse or breaker | Wire | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|
| Mains to the 24 V supply | Building outlet: NOT KNOWN | NOT KNOWN | NOT KNOWN | Open-frame terminals, need a cover | none stated | Master e-stop drops track and station power (D-509); circuit not designed | [282:lift_kit/hardware_list.md:89], [D-509] |
| 24 V supply to terminal strip (P1) | Mean Well LRS-75-24 (v3 buy list), 24 V; rating in source: "24 V DC supply, 3 A or more" | NOT KNOWN at the strip | 2 x 20 AWG thin wall (0.52 mm2), cut 600, -y tie bar top | Terminal strip on the deck tray (star point) | none | none in hardware | [282:elec_v3/README.md:152], [282:elec_v3/README.md:163], [282:bench_kit/README.md:42] |
| Strip to board A J1 (A1) and board B J1 (B1) | as above | Rev H F1: Littelfuse 0452003.MRL, 3 A slow blow SMD, then D1 reverse-polarity diode, C1 470 uF 35 V | A1: 2 x 20 AWG red and black, 150; B1: 2 x 20 AWG twisted, 140 | J1 screw terminal | none | none | [282:elec_v3/README.md:130], [282:elec_v3/README.md:142], [160:README.md:19], [160:README.md:67] |
| Board logic (ESP32-S3-Zero, 3V3) | 24 V via TI LMR51430 buck (U1) to 5 V, then D2 and JP1 to the Zero 5V pin; 3V3 from the Zero | F1 | on board | on board | J2 open does not remove logic power (buck fed ahead of J2) | Not removed by STOP | [160:README.md:20], [160:README.md:21], [160:README.md:30] |
| Lifter motor (board A) | 24 V after F1 and D1 | F1 3 A | A2: 4 x 22 AWG (0.33 mm2), each phase pair twisted, 80 | J3 MOTOR, pads B1 B2 A1 A2; 4-pin JST-XH lead | TMC2209 (EN active low, 10 k pull-up R3); J2 MOTOR SW link in series with the driver motor supply (A3: 2 x 22 AWG link plug) | Firmware: GP44 low stops pulses; unloader board may switch its driver off. J2 not wired to STOP in v3 (option: third NC block, not adopted) | [282:elec_v3/README.md:131], [282:elec_v3/README.md:132], [282:elec_v3/README.md:115], [282:elec_v3/README.md:122], [282:bench_kit/README.md:30], [282:bench_kit/README.md:40] |
| Wall lift motor (board B) | as above | F1 3 A | B2: 4 x 24 AWG (0.20 mm2), two twisted pairs, 3.4 dia, 550 to JM, about 3 m total; buy list: 4 core 22 to 24 AWG, about 3 m, screened in the lift list | J3 MOTOR, 4-pin JST-XH | TMC2209; J2 link plug (B9) | Firmware stops pulses and keeps the driver on at hold current (v3); J2 cut not recommended without a brake | [282:elec_v3/README.md:143], [282:elec_v3/README.md:150], [282:elec_v3/README.md:119], [282:elec_v3/README.md:166], [282:lift_kit/hardware_list.md:55], [282:wall_lift_v2/LIFT_BUY_LIST.md:71] |
| Motor current setting | TMC2209 Vref trimmer sets the maximum; UART (write only) scales it down | | | | | A failed UART write runs at the trimmer current; cannot be read back | [282:p3/README.md:216], [282:bench_kit/README.md:104] |
| Fan (J7) | Rev H 5 V from U1, low-side switched by Q1 AO3400A on GP9; runs while ESP32 boots | F1 | fan lead (B7) | J7 | Q1; with JP3 changed for IN5 the fan runs all the time | none | [160:README.md:24], [282:elec_v3/README.md:148] |
| Pick-up lamps (board B J8) | Rev H 5 V | F1 | B5: 3 x 26 AWG (0.13 mm2), 550 | J8 LED1 (5 V, data, GND), data via 74AHCT125 and 330 R | firmware | none | [282:elec_v3/README.md:146], [282:lift_kit/README.md:69], [160:README.md:23] |
| Beam pairs (5 V) | Rev H 5 V from J8 pin 1 (unloader), J9 pins 1 and 3 (lift), IN4 sensor pin with JP2 bridged to 5V | F1 | 26 or 28 AWG in the wall or sensor cable | J24, J26, J8, J9 | none | none | [282:bench_kit/README.md:36], [282:bench_kit/README.md:37], [282:lift_kit/README.md:67], [282:lift_kit/README.md:68] |
| Light bar (tray, 9 pixels) | 5 V, 0.54 A worst case full white (EST) | NOT KNOWN | NOT KNOWN | NOT KNOWN | NOT KNOWN | NOT KNOWN | [282:lit_sensor_holders_concept/README.md:40] |
| Bench option B | 12 V supply (rating not stated, 2 A or more) | 2 A fuse in the 12 V plus lead | breadboard jumpers | breadboard | A4988 ENABLE with new 10 k to 3V3 | STOP: driver off, pulses off | [282:bench_kit/hardware_list.md:88], [282:bench_kit/hardware_list.md:89], [282:bench_kit/README.md:59] |

Power-off holding (what keeps parts safe with power removed):

1. Lifter: with the driver off, about 3.3 N stays on a trapped hand and 3.7 N at one plate opens it (EST) [282:pinch:35], [282:pinch:36]. The design has no springs [282:bench_kit/hardware_list.md:24]. D-540 and D-754 require a spring that opens the plates without power [D-540], [D-754].
2. Wall lift, empty gondola at the top: held by the magnet catch (6 to 9 N pull EST against 3.33 N) [282:wall_lift_v2/README.md:85]. Full can, motor off: margin 3.2 to 4.0 with the assumed detent, 0.8 to 1.0 on friction alone (EST) [282:wall_lift_v2/README.md:75]. Rule: driver on at hold current whenever a can is aboard; driver off only at the top with the gondola empty [282:wall_lift_v2/README.md:77]. Upper bound fall 577 mm/s, 1.4 J, not acceptable; fallbacks: 4 mm lead, or a relay that shorts the motor windings on supply loss [282:wall_lift_v2/README.md:98], [282:wall_lift_v2/README.md:100]. D-754: a brake, or the owners look again if a fixed tray, a passed drop test with a full can and 24 V removed, and a platform that lifts off by hand are all present [D-754].

### 3.2 BOS-1

| Load | Wall supply | Fuse or breaker | Wire | Connector | Switching device | What removes power on a stop | Source |
|---|---|---|---|---|---|---|---|
| Perfboard 5 V rail (now) | USB-C power outlet or 5 V USB-C supply, 1 A or more (sheet) or 2 A or more (housing); load about 0.5 A (approx.) | none stated on the perfboard | Leads soldered at holes (1,9) +5 V and (1,10) GND; gauge not stated | Soldered leads | none | Nothing in BOS-1; no motor | [189:hardware/bos1/perfboard/BOS-1_wiring_sheet.html "External connections"], [189:hardware/bos1/housing/README.md:74], [189:hardware/bos1/housing/README.md:78] |
| PN532 reader | 5 V rail direct | none stated | 6-wire SPI lead plus VCC and GND | Soldered at holes (2,2) to (2,7) | none | none | [189:hardware/bos1/perfboard/BOS-1_esp_wiring.html "Zero pin" table], [189:firmware/bos1/README.md:24] |
| LED ring | 5 V rail through D1 1N4001; LED current capped at 300 mA in firmware | none stated | 3 leads (DIN, 5V, GND) | Soldered at holes (12,9) to (12,11) | firmware `LED_LIMIT_MA = 300` | none | [189:hardware/bos1/perfboard/BOS-1_wiring_sheet.html "Build notes"], [189:firmware/bos1/main.py:34] |
| ESP32-S3-Zero | 5 V rail through D2 1N5819 to the 5V pin; the Zero powers nothing; nothing on 3V3 | none stated | on board | sockets J1, J2 | none | none | [189:hardware/bos1/perfboard/BOS-1_esp_wiring.html "Zero pin" table] |
| Board v1 (designed) | JP1 USB: the Pi powers everything through the Zero's USB-C (about 0.5 A est.); JP1 EXT: a USB-C charger in J6 powers reader, ring and buzzer, the Pi powers only the Zero | F1 0.75 A PTC on the 5 V rail | | J6 USB-C, J3, J4 | JP1 | none | [189:hardware/bos1/pcb_v1/README.md:19], [189:hardware/bos1/pcb_v1/README.md:25], [189:hardware/bos1/pcb_v1/README.md:26], [189:hardware/bos1/pcb_v1/README.md:30] |
| Pi side adapter | The adapter's 5 V and 3.3 V pins are not connected; the station has its own power | | 3 wires, run 5 m or less, twisted pair (Cat6) suggested | Pi USB | | | [189:firmware/bos1/BOS1_PROTOCOL.md:3], [189:firmware/bos1/BOS1_PROTOCOL.md:11], [189:hardware/bos1/housing/README.md:92] |

## 4. Logic connections

### 4.1 BDT-1 board A (unloader), Rev H pins as in the bench script option A

All switches normally open to GND; a wire off reads "not made" [282:p3/README.md:221]. Rev H inputs have 10 k pull-up to 3V3, 4.7 k series, 100 nF [160:README.md:22].

| Signal | From | To (board A) | Medium | States | Broken wire or controller stop | Source |
|---|---|---|---|---|---|---|
| STEP, DIR, EN | GPIO 6, 5, 4 | TMC2209 socket | PCB | EN active low | EN pull-up R3: a reset turns the driver off | [282:bench_kit/README.md:30], [282:pinch:159] |
| TMC2209 UART | GP43 through 1 k | driver | PCB, write only | current settings | not readable back | [282:bench_kit/README.md:31] |
| HOME switch, room plate | Lever switch | J21 IN1, GP13 (lead A5, 2 x 26 AWG twisted, 200) | wire | made from 2.5 behind HOME to 1.0 past it | reads not home | [282:bench_kit/README.md:32], [282:elec_v3/README.md:134], [282:p3/README.md:394] |
| HOME switch, wall plate | Lever switch | J22 IN2, GP12 (lead A6, in 6-core 28 AWG wall cable, 580, +y tie bar top) | wire | as above | not home | [282:bench_kit/README.md:33], [282:elec_v3/README.md:135] |
| IN switch, room (optional) | Lever switch | J23 IN3, GP11 (A7, 2 x 26 AWG, 240) | wire | made from 8.5 | jam reported | [282:bench_kit/README.md:34], [282:elec_v3/README.md:136] |
| IN switch, wall (optional) | Lever switch | J25 IN5, GP9, only after JP3 cut 1-2 and bridged 2-3 (A8) | wire | as above | as above | [282:bench_kit/README.md:35], [282:elec_v3/README.md:137] |
| Beam 1, can on car (optional) | IR receiver | J24 IN4, GP10 (A9); emitter from J8 pin 1 (A10) | wire | `BLOCKED = 0` taken from P3, not checked; read only at HOME or closed | emitter dead reads blocked (CAN STUCK); receiver wire off reads clear (NO CAN) | [282:bench_kit/README.md:36], [282:bench_kit/README.md:105], [282:elec_v3/README.md:138], [282:p3/README.md:223] |
| Beam 2, ramp end (bench) | IR receiver | J26 IN6, GP8 | wire | can at ramp end | reads clear on a broken wire | [282:bench_kit/README.md:37], [282:pinch:254] |
| STOP | LA38 NC contact 1 | J6, GP44, 4.7 k pull-down (A4: own pair in 4-core 28 AWG STOP cable, 510, then S1 4 x 24 AWG, 1730 to the pod) | wire, dry loop | closed to run; open reads STOP | button pressed, wire cut, plug out or board unpowered reads STOP | [282:elec_v3/README.md:108], [282:elec_v3/README.md:110], [282:elec_v3/README.md:112], [282:elec_v3/README.md:133], [282:elec_v3/README.md:151] |
| OK / TRAIN OK | GP3 | J9 LED2 (A11: 3 x 28 AWG, 560) to the train controller side, place not decided | wire | on with the plates HOME and idle (bench: indicator only) | level during reset not verified | [282:bench_kit/README.md:39], [282:elec_v3/README.md:140], [282:p3/README.md:195], [282:elec_v3/README.md:235] |
| Plates home loop (TRAIN CLEAR) | Two loop switches in series | Dry contact to a Pi input as a status, not in track power | wire | closed: both plates home | NOT HOME | [282:pinch:255], [282:pinch:16] |
| Link to the Pi | Rev H J5 through ISO7742DWR to a USB-to-serial adapter | Pi | serial | messages not defined | behaviour on a missed heartbeat not covered | [160:README.md:16], [160:README.md:36], [D-425], [282:SEQUENCE.md:76], [282:SEQUENCE.md:77] |
| Bench link | USB-C through inline isolator when 24 V is on | PC (Thonny) | USB | | | [282:bench_kit/hardware_list.md:77] |

### 4.2 BDT-1 board B (wall lift)

| Signal | From | To (board B) | Medium | States | Broken wire or controller stop | Source |
|---|---|---|---|---|---|---|
| STEP (PWM), DIR, EN | GPIO 6, 5, 4 | TMC2209 | PCB | STEP is a PWM output | | [282:lift_kit/README.md:63] |
| Top limit switch (home) | Lever switch | J21 IN1, GP13 (B3: 6-core 28 AWG gondola sensor cable, 500, +y bar under) | wire | trips 3 above the top position | a broken lead reads "not made": homing runs onto the top pad and stalls up to about 137 s (EST) | [282:lift_kit/README.md:65], [282:elec_v3/README.md:144], [282:lift_kit/README.md:155] |
| Bottom limit switch (over-travel) | Lever switch | J22 IN2, GP12 | wire | trips about 3 below the pick-up | reads not made | [282:lift_kit/README.md:66] |
| Top beam | IR receiver | J24 IN4, GP10 (B4, 540); sensor power from IN4 pin 1 with JP2 to 5V | wire | blocked by the can, clear with an empty gondola | read only with the gondola at a stop | [282:lift_kit/README.md:67], [282:lift_kit/README.md:159] |
| Pick-up beam | IR receiver | J26 IN6, GP8; 5 V and GND from J9 pins 1 and 3 | wire | as above | as above | [282:lift_kit/README.md:68] |
| Pick-up lamps | Board | J8 LED1, GP7, data via buffer and 330 ohm; both lamps may share one data line | wire, WS2812 | lamp states, see section 7 conflict | | [282:lift_kit/README.md:69], [282:brackets/README.md:80] |
| STOP | LA38 NC contact 2 | J6, GP44 (B6: own pair, 540) | wire, separate dry loop; nothing common to the two boards | as board A | as board A | [282:elec_v3/README.md:110], [282:elec_v3/README.md:111], [282:elec_v3/README.md:147] |
| CART-EMPTY beam, TRAY beam | Beam pairs on the tray | Inputs not assigned | wire | tray beam blocked: no descent | not stated | [282:SEQUENCE.md:33], [282:README.md:83], [282:SEQUENCE.md:79] |
| "At top and empty" to the unloader | Two wall lift switches | Unloader | not designed | unloader lets go only onto a platform proven at the top and empty | not designed | [D-744] |
| Unloader clear switch | Unloader | Rail cut at B | not designed | train leaves when the unloader is proven clear | not designed | [D-744] |

### 4.3 BOS-1 (perfboard, as built)

| Signal | From | To | Medium | States | Broken wire or controller stop | Source |
|---|---|---|---|---|---|---|
| SPI SCK, MISO, MOSI, SS | Zero GP1, GP2, GP4, GP5 | PN532 SCK, MISO, MOSI, SS (NSS); IRQ and RSTO not connected | wire, SPI at 1 MHz, LSB first handled in software | reader present or not | reader not answering: `READER FAULT`, retry every 5 s, ring steady dim red | [189:firmware/bos1/README.md:18] to [:27], [189:firmware/bos1/main.py:26], [189:firmware/bos1/main.py:27], [189:hardware/bos1/perfboard/BOS-1_esp_wiring.html "PN532: 6 wires"], [189:firmware/bos1/main.py:51] |
| LED data | GP6 through R1 (220 ohm built; 330 ohm in the original design) | Ring DIN | wire, WS2812 | ring states | firmware runs without the ring | [189:hardware/bos1/perfboard/BOS-1_wiring_sheet.html "Build notes"], [189:hardware/bos1/perfboard/BOS-1_esp_wiring.html last notes] |
| Station TX | GP7 (UART1) | Adapter RXD | 3-wire serial, 3.3 V, 9600 8N1, text lines with newline, 5 m or less | messages below | | [189:firmware/bos1/BOS1_PROTOCOL.md:3], [189:firmware/bos1/BOS1_PROTOCOL.md:7] |
| Station RX | GP8 | Adapter TXD | same | same | no line from the Pi for 3.5 s: OFFLINE, taps ignored | [189:firmware/bos1/BOS1_PROTOCOL.md:8], [189:firmware/bos1/BOS1_PROTOCOL.md:13] |
| GND | GND | Adapter GND | wire | | | [189:firmware/bos1/BOS1_PROTOCOL.md:9] |
| Adapter to Pi | Adapter | Pi USB, behind a USB isolator (D-503); fixed name under `/dev/kitt` and identity check (D-545) | USB | | | [D-503], [D-545] |

BOS-1 messages [189:firmware/bos1/BOS1_PROTOCOL.md:17] to [:40]:

| Direction | Message | Meaning |
|---|---|---|
| Station to Pi | `HELLO BOS-1 1.0` | Station started, also after every restart |
| Station to Pi | `READER OK <version>` or `READER FAULT not responding` | PN532 found or not (retry every 5 s) |
| Station to Pi | `TAP <id> <uid>` | Card tapped; id 1 to 9999, uid in hex; a card held on the reader is sent once |
| Station to Pi | `STATE <state>` | IDLE, READING, ACCEPTED, QUEUED, REJECTED, OFFLINE, FAULT |
| Station to Pi | `HB` | Once a second |
| Station to Pi | `PONG`, `STATUS ...`, `ACK <cmd> [id]`, `NAK <cmd> <reason>` | Replies |
| Pi to station | `OK <id>` | Accepted, delivery started: green fill, then green chase until `DONE` or 2 min |
| Pi to station | `QUEUED <id>` | Accepted, waiting: amber spin |
| Pi to station | `NO <id>` | Refused: two red flashes |
| Pi to station | `DONE <id>` | Delivered: back to blue breathing |
| Pi to station | `CANCEL <id>` | Accepted order not delivered: two red flashes |
| Pi to station | `HB`, `PING`, `STATUS`, `TEST <state>` | Keep alive, test |

Firmware facts: the Pi must answer a `TAP` within 4 s or the station shows red and forgets the tap [189:firmware/bos1/BOS1_PROTOCOL.md:42], [189:firmware/bos1/main.py:46]; a command with an id that is neither the pending tap nor the shown order gets `NAK ... UNKNOWN_ID` [189:firmware/bos1/main.py:276]; the same card must be away 1.5 s to count again [189:firmware/bos1/main.py:50]; the card is polled every 150 ms only while the reader is up, the link is online and no answer is awaited [189:firmware/bos1/main.py:49], [189:firmware/bos1/main.py:382]; the order id counter starts at 0 at every boot (`taps = 0`), so ids restart at 1 after a restart [189:firmware/bos1/main.py:238], [189:firmware/bos1/main.py:394]; the program imports `machine`, `neopixel`, `math` and `time` only, no network module [189:firmware/bos1/main.py:20] to [:23].

### 4.4 How an order reaches the railway (what exists, what does not)

1. Ordering is from KITT LINK in person or from BOS-1 only; a web app later [D-501].
2. BOS-1 sends `TAP <id> <uid>`; the Pi decides and replies `OK`, `QUEUED` or `NO`; the Pi runs the delivery and sends `DONE` [189:firmware/bos1/BOS1_PROTOCOL.md:44] to [:51]. The protocol's example names the delivery as "train, GO to the elevator, fridge, LOADED, DONE from the elevator" [189:firmware/bos1/BOS1_PROTOCOL.md:49].
3. `card_allowed` and `start_delivery` in the Pi example are placeholders [189:firmware/bos1/BOS1_PROTOCOL.md:80]. On main no service reads BOS-1 taps (search of `services/`); the delivery-run design lists "BOS-1 card taps as orders, and where the card-to-user list lives" as not part of that document [main:docs/beer-delivery-runs.md:343].
4. On main the order queue and states are in `beer_orders.py` [main:docs/beer-delivery-runs.md:47]; the Orders tab places are in `kitt/beer_places.toml`, with ELEV-UNLOAD-01, letter B, "Wellness room", kind unload, phase 1, `exists = false` [main:kitt/beer_places.toml:37] to [:44]. An order to a place not built is accepted and waits [main:services/pi_services/link_order_places.py:16].
5. The MQTT topics `kitt/order/new`, `kitt/order/{order_id}/status` and `/event` are named on main [main:docs/MQTT_TOPICS.md:11] to [:13]; no source says BOS-1 uses them.
6. Runs are chains of EX-RAIL legs; the Pi only decides whether to start the next leg [main:docs/beer-delivery-runs.md:21] to [:25]. The unloader's interlocks reach the Pi over Rev H J5; the Pi holds the train by not starting the next leg [D-425]; a not-home hold at the CSB1 or station node that every leg checks [D-511].
7. The train leaves B when the unloader is proven clear and the rails are live again; `TAKEN` on the Pi keyboard only closes the order and frees the wall lift [D-744].

## 5. Sequence

### 5.1 BDT-1 delivery steps (proposal; station firmware not written; every time limit EST) [282:SEQUENCE.md:3]

| Step | What moves | What is checked | Device | Time limit | Source |
|---|---|---|---|---|---|
| 0 Ready | nothing | Both HOME made, cart at top (top switch), TOP beam clear 1 s; TRAY beam not defined | Board A, board B | continuous; not ready to the Pi | [282:SEQUENCE.md:48] |
| 1 Train stopped | Train, by the Pi | Block detection via the Pi and local car-in-position sensor, both needed | Pi, board A | 5 s | [282:SEQUENCE.md:49] |
| 2 Can on car | nothing | Can-on-car sensor stable 0.5 s; no can: train released, NO CAN | Board A | 1 s | [282:SEQUENCE.md:50] |
| 3 Interlocks | nothing | Both HOME, cart at top, TOP beam clear, car still in position | Boards A, B | waits up to 90 s for the cart | [282:SEQUENCE.md:51] |
| 4 Close and lift | Plates: approach to 8.5 at 20 mm/s low current; lift to 29.5 at 20 mm/s lift current | HOME switches open within 4.5 and within 1.0 of each other; with IN switches: both made by 10.0, none before 6.0 | Board A | approach 600 ms, lift 1300 ms | [282:SEQUENCE.md:52] |
| 5 Can left car | Plates held closed | Can-on-car sensor clears (read at HOME or closed only) | Board A | hold 1000 ms (1400 with beams), limit 1500 ms | [282:SEQUENCE.md:53] |
| 6 Can in cart | Can rolls down the wall plate into the cart | TOP beam blocked 400 ms | Board B input | 3 s | [282:SEQUENCE.md:54] |
| 7 Plates open | Release 3.0 back at 10 mm/s, open to HOME at 40 mm/s, driver off | Both HOME made | Board A | 800 ms, 2500 ms | [282:SEQUENCE.md:55] |
| 8 Train released | Train, by the Pi | Both HOME and can-on-car clear; then car-in-position clears | Board A to Pi (message not defined) | 20 s | [282:SEQUENCE.md:56] |
| 9 Cart lowers | Lift down 1350 at 30 mm/s, ramps, last 18 to 20 mm slow; pegs roll the can into the tray over the last 15 mm | Top switch open after 15 mm, no limit switch on the way; at bottom CART-EMPTY clear and TRAY blocked; no descent of the last 15 to 20 mm while TRAY blocked | Board B | 62 s | [282:SEQUENCE.md:57] |
| 10 Can taken | nothing; light green | TRAY beam clear (script: blocked 400 ms, then clear 5 s) | Board B | none; 120 s reported | [282:SEQUENCE.md:58] |
| 11 Cart returns | Up at 30 mm/s to 20 below top, 8 mm/s to switch, back 3 | Top switch within 2 mm of count; TOP beam clear 1 s | Board B | 64 s | [282:SEQUENCE.md:59] |

Rules in every step: no motor without a time limit; a limit stops the motor first, reports second; train released only with plates HOME; one retry at most; alarms hold until reset [282:SEQUENCE.md:38] to [:42]. Full tray: the wall lift's own board holds the lift at the top until the tray reads empty; the main computer is only told [D-756].

### 5.2 BOS-1 ring state machine (firmware)

| State | Ring | Entered when | Left when | Source |
|---|---|---|---|---|
| OFFLINE | slow dim red pulse | no line from the Pi for 3.5 s | a line arrives | [189:firmware/bos1/main.py:362] to [:367], [189:firmware/bos1/main.py:224] |
| FAULT | steady dim red | reader not OK (not while ACCEPTED or QUEUED) | reader restarts OK | [189:firmware/bos1/main.py:359] to [:361] |
| IDLE | blue breathing | online and reader OK | card read | [189:firmware/bos1/main.py:205] to [:209] |
| READING | blue spin | new card, `TAP` sent | reply, or 4 s then REJECTED | [189:firmware/bos1/main.py:370] to [:373], [189:firmware/bos1/main.py:398] |
| ACCEPTED | green fill then chase | `OK <id>` | `DONE`, or 120 s | [189:firmware/bos1/main.py:376] |
| QUEUED | amber spin | `QUEUED <id>` | `OK`, or 300 s | [189:firmware/bos1/main.py:378] |
| REJECTED | two red flashes | `NO`, `CANCEL`, or no reply | 1.2 s, then IDLE | [189:firmware/bos1/main.py:374] |

## 6. Failure cases a source states, and what is not covered

### 6.1 BDT-1 (from SEQUENCE.md fault cases, bench scripts and studies)

| Case | Seen by | Action | Source |
|---|---|---|---|
| No can | can-on-car sensor at step 2 | no lift; train released; NO CAN (not a fault) | [282:SEQUENCE.md:65] |
| Two cans | TOP beam blocked at step 3; TRAY beam at step 9 | no cycle; 90 s then alarm; cart does not lower the last 15 to 20 mm | [282:SEQUENCE.md:66] |
| Can jams or misses the cart | TOP beam not blocked in 3 s | CAN LOST; plates HOME; train held until a person resets | [282:SEQUENCE.md:67], [282:SEQUENCE.md:68] |
| Power loss mid cycle | at power-up | lifter opens slowly to HOME (limit 6000 ms), never closes; lift homes upward at 10 mm/s; can aboard at power-up: not defined | [282:SEQUENCE.md:69] |
| Train moves during a cycle | car-in-position clears or Pi reports movement | plates HOME, STOP to Pi, alarm; train side not designed (D-481) | [282:SEQUENCE.md:70] |
| Lost steps | HOME timing; top switch offset | note at 2 mm, fault at 40 mm | [282:SEQUENCE.md:71] |
| Switch fails | both limits made; top switch not found; broken top lead reads not made | motor off, alarm, no retry; fix for the broken lead not defined | [282:SEQUENCE.md:72] |
| STOP (bench) | STOP button, key, Ctrl-C | driver off at once, plates not reopened; they push open by hand at about 3.7 N (EST) | [282:bench_kit/README.md:89], [282:bdt1_bench_test_kit/bench_test_procedure.md:12] |
| STOP (lift bench) | same | pulses off and driver off; position not trusted; gondola may creep until T5 passes | [282:lift_kit/README.md:132], [282:lift_kit/lift_test_procedure.md:15] |
| Hand in the lifter (as designed for testing) | software time limit only | up to 48 N for about 1.05 s, held up to 1.5 s, then opens (EST) | [282:pinch:33], [D-535] |
| Hand at the catcher | none | pinch points at the tray entry edge (up to 108 N stall, EST), screws and under the cart; recorded as FAIL rows 5 and 6 | [282:catcher_E/README.md:60] to [:63], [282:catcher_E/README.md:75], [282:catcher_E/README.md:76] |
| Cart driven onto a waiting can | TRAY beam rule (firmware not written) | 6.4 N.m on the cart at stall, 120 % of the seller figure (FAIL) | [282:catcher_E/README.md:74], [282:catcher_E/README.md:79] |
| Lift power loss with a full can | T5 drop test | must pass before a can is left on the lift unpowered; not run | [282:lift_kit/lift_test_procedure.md:128], [282:README.md:113] |
| Hand load on the gondola | none | 50 N on the front edge gives 96 % of the cart moment figure; a "lift off, do not lean" note recommended | [282:README.md:72], [282:wall_lift_v2/README.md:196] |

Not covered by any source [282:SEQUENCE.md:76] to [:79]: the board to Pi messages and link; behaviour on a missed Pi heartbeat or lost link; STOP on the lift with a can aboard (driver off or hold); the split of inputs between the two boards. Also recorded as not covered: a can lying on the track is not detected for certain [rev:mechanisms/02-unloader/page.html, "Not covered"] (coordinator page, lead).

### 6.2 BOS-1

| Case | Action | Source |
|---|---|---|
| Pi silent 3.5 s | OFFLINE ring; pending tap dropped; taps ignored | [189:firmware/bos1/main.py:362] to [:365], [189:firmware/bos1/BOS1_PROTOCOL.md:13] |
| No reply to a TAP in 4 s | REJECTED (red), tap forgotten | [189:firmware/bos1/main.py:370] to [:373] |
| `DONE` never arrives | green chase stops after 120 s | [189:firmware/bos1/main.py:47], [189:firmware/bos1/main.py:376] |
| Reader not answering | FAULT, retry every 5 s | [189:firmware/bos1/main.py:353] to [:356] |
| Junk on the serial line | buffer over 200 bytes with no newline cleared; undecodable line skipped | [189:firmware/bos1/main.py:315], [189:firmware/bos1/main.py:319] |
| Program stops | `finally` turns the LEDs off | [189:firmware/bos1/main.py:402] to [:405] |

Not covered by any BOS-1 source: power loss (no statement beyond `HELLO` at restart); repeated order ids after a restart; card list, limits and user identity (Pi placeholders); any guard against a tag cloned or held by another person.

## 7. Conflicts between sources

| # | Topic | Source A | Source B | Newer or governing |
|---|---|---|---|---|
| 1 | D-540 waiver | README: waiver requested on issue 173 on 2026-12-24, "not answered" [282:README.md:113], [282:README.md:121] | D-754 (2026-12-25): D-540 not waived for plates, wall lift, elevator | D-754 is newer and governs; the README text is stale |
| 2 | Unloader plates without power | D-540 and D-754: a spring opens the plates | Design has no springs [282:bench_kit/hardware_list.md:24]; spring option (b) "Not chosen" [282:pinch:85] | Decisions govern; design not yet changed |
| 3 | Release links | D-535: design documents must include them; installed before full-layout commissioning | Bench set omits them; link geometry is a concept not in the solid model [282:bdt1_bench/README.md:110], [282:pinch:229] | D-535 allows omission for testing only |
| 4 | E-stop removes motor power | D-509: each station's e-stop removes that station's motor power directly, none through the Pi | v3: J2 is not wired to STOP on either board; STOP is a firmware input on J6 [282:elec_v3/README.md:115] | D-509 governs; v3 lists J2 for the unloader as an owner decision [282:elec_v3/README.md:237] |
| 5 | Unloader safe state on STOP | D-511: plates open, can lowered, on link loss, STOP or power loss | Bench script and pinch study: STOP turns the driver off with no opening move [282:bench_kit/README.md:89], [282:pinch:178] | D-511 governs |
| 6 | Lift STOP with a can aboard | Lift kit script: STOP turns the driver off [282:lift_kit/README.md:140] | wall_lift_v2 and v3: driver stays on at hold current with a can aboard [282:wall_lift_v2/README.md:77], [282:elec_v3/README.md:122] | Open question in both [282:lift_kit/README.md:177], [282:README.md:123] |
| 7 | Bench motor runs | D-616 (2026-12-23): bench motor run allowed, not connected to the Pi; D-671 relaxes D-540 timing for the bench | D-756 (2026-12-25): no motor before the emergency stop is finished | D-756 is newer |
| 8 | Rev H board stock | "Ordered, not delivered" (dated 2026-12-22) [282:bench_kit/hardware_list.md:71] | "Rev H boards 2 (in hand)" [282:elec_v3/README.md:194] | Both committed 2026-12-24; v3 text is the later design; delivery not confirmed in decisions (D-530 raised the order to 10) |
| 9 | Fan voltage | v3: "40 mm x 10 fan, 24 V" [282:elec_v3/README.md:197] | Rev H J7 is a 5 V fan output [160:README.md:24]; P3: fan 5 V [282:p3/README.md:260] | Rev H board design governs the connector |
| 10 | Wall lift lamp states | Lift kit: dim blue idle, white moving down, green ready [282:lift_kit/README.md:47] | SEQUENCE and tray concept: dim white idle, red moving, green ready, flashing fault [282:SEQUENCE.md:34], [282:lit_sensor_holders_concept/README.md:28] | Neither is from firmware; open [282:lift_kit/README.md:178] |
| 11 | Track distance from the wall at B | P3 fit uses track centre 193 from the wall [282:p3/README.md:146] | D-426: station track about 183 from the wall, open | Not settled |
| 12 | Train release trigger | D-511 (1) and D-574 PQ-306: TAKEN typed by a person releases the next leg | D-744: train leaves when the unloader is clear; TAKEN only closes the order | D-744 is newer |
| 13 | Unloader open question 5 (second order while a can is in the tray) | README open question [282:README.md:125] | D-756 (4): the wall lift's board holds the lift at the top until the tray reads empty | D-756 answers it |
| 14 | Lift motor lead | v3 B2: 4 x 24 AWG [282:elec_v3/README.md:143] | Lift lists: 4 core 22 to 24 AWG, "22 or 24 AWG preferred", screened [282:lift_kit/hardware_list.md:55], [282:wall_lift_v2/LIFT_BUY_LIST.md:71] | Not settled |
| 15 | Wall lift tag | equipment-tags on main: `LIFT-` is the track lift [main:docs/equipment-tags.md:58] | D-524: no track lift; "lift" is the wall lift. D-719: ELEV-UNLOAD-nn takes beer down to people; ELEV-UNLOAD-01 at B with BOS-01 [D-739] | Decisions newer; main doc not updated |
| 16 | Ordering station | main: "KITT LINK on a screen" [main:docs/full-size-layout.md:368] | D-501: KITT LINK in person or BOS-1 | D-501 governs |
| 17 | BOS-1 supply rating | Wiring sheet: 1 A or more | Housing README: 2 A or more [189:hardware/bos1/housing/README.md:78] | Not settled |
| 18 | BOS-1 LED data resistor | Built 220 ohm (sheet); "either works" | main.py comment 330 ohm [189:firmware/bos1/main.py:8] | Sheet records the built part |
| 19 | BOS-1 LED ring | Housing README: 16-LED ring, 68 OD [189:hardware/bos1/housing/README.md:11] | rev2: 72 mm confirmed; firmware 24 LEDs [189:hardware/bos1/housing/rev2/README.md:3], [189:firmware/bos1/README.md:14] | rev2 and firmware newer |
| 20 | BOS-1 ring fitted | ESP wiring sheet (dated 2026-11-26): ring not fitted yet | README 2026-12-18: reader and 24-LED ring work [189:hardware/bos1/README.md:8] | README newer |
| 21 | BOS-1 power through USB | rev4: the Zero's USB-C "used for power now" [189:hardware/bos1/housing/rev4/README.md:20] | Perfboard: 5 V outlet leads; USB alone does not power reader or ring [189:hardware/bos1/README.md:22] | Not settled |
| 22 | BOS-1 board v1 power from the Pi | pcb_v1: Pi powers everything through USB-C, about 0.5 A [189:hardware/bos1/pcb_v1/README.md:25], [189:hardware/bos1/pcb_v1/README.md:30] | D-686: the Adafruit 2107 gives 5 V 100 mA on the isolated side; D-311 note: Pi USB 5 V not allowed under D-242 | Decisions govern; v1 as drawn does not suit the isolator |
| 23 | BOS-1 board name | PR folder `pcb_v1` dated 2026-12-17 [189:hardware/bos1/pcb_v1/README.md:1]; rev4 case is for "station board v1.1 (54 x 46)" [189:hardware/bos1/housing/rev4/README.md:22] | D-311: v1.1 approved as design, designer moves to v1.2 | v1.1 and v1.2 files are not in PR 189 |
| 24 | BOS-1 Pi link | BOS-1 today: GP7/GP8 serial via an adapter [189:hardware/bos1/README.md:21] | pcb_v1 plans USB serial through the Zero [189:hardware/bos1/pcb_v1/README.md:36]; D-501 and D-702: station bus on Cat cable later | Open item 1 in the README [189:hardware/bos1/README.md:41] |
| 25 | Rev H Pi link | Rev H table: the Zero's USB-C is the link to the Pi [160:README.md:15] | Same README and D-333: on the layout J5 only [160:README.md:36] | D-333 governs |

## 8. Not known (and who finds out)

| # | Item | Status | Who |
|---|---|---|---|
| 1 | Mains outlet, circuit, breaker and mains fusing for the BDT-1 24 V supply; where the supply sits | NOT KNOWN [282:elec_v3/README.md:235] | Host (with the coordinator) |
| 2 | Whether the LRS-75-24 is bought | NOT KNOWN ("Count") | Lift designer |
| 3 | Fuse at the 24 V terminal strip for each board branch | NOT KNOWN | Lift designer |
| 4 | Station firmware (both boards) | NOT KNOWN, not written [282:README.md:62] | Lift designer |
| 5 | Messages and link between station boards and the Pi; heartbeat loss behaviour | NOT KNOWN [282:SEQUENCE.md:76], deferred by D-756 (5) | Coordinator, after the stakeholder meeting |
| 6 | Input split between boards A and B for the full station (loop switches, car-in-position, CART-EMPTY, TRAY, unloader clear, at-top-and-empty); the coordinator counts 11 signals for the unloader and 7 for the lift against 5 inputs | NOT KNOWN [282:SEQUENCE.md:79]; count from [review/full-size-connections-fable-2026-12-25.md:275], [review/full-size-connections-fable-2026-12-25.md:276] (lead) | Lift designer |
| 7 | Car-in-position sensor and can-on-car sensor type and housing | NOT KNOWN [282:SEQUENCE.md:25], [282:SEQUENCE.md:26], [282:README.md:128] | Lift designer |
| 8 | Spring that opens the plates (D-540, D-754) | NOT KNOWN, not designed | Lift designer |
| 9 | Brake or accepted alternative for the wall lift (D-754) | NOT KNOWN; T5 not run | Lift designer, then host |
| 10 | Where the TRAIN OK signal and the plates-home loop go on the train side | NOT KNOWN [282:elec_v3/README.md:235]; train side not designed (D-481) | Coordinator |
| 11 | Rail cut at B and the unloader-clear switch | NOT KNOWN, not designed [D-744] | Coordinator and lift designer |
| 12 | Catch under the transfer from the wall plate to the gondola (D-583 PQ-303) | NOT KNOWN; no catch found in PR 282 | Lift designer |
| 13 | Hand sensor and no-trap hold at the wall lift (D-583 PQ-304) | NOT KNOWN, not designed | Lift designer |
| 14 | Whether board B goes at the lift (O5) | NOT KNOWN [282:elec_v3/README.md:234] | Host |
| 15 | Motor labels: rated current, holding and detent torque | NOT KNOWN [282:bench_kit/README.md:128] | Lift designer |
| 16 | Room heights at B: rail top, track (about 2642), ceiling (2740) | NOT KNOWN, not measured [282:README.md:103] | Host |
| 17 | Wall stud positions and services; wall is a fire separation per a coordinator finding | NOT KNOWN [282:wall_lift_v2/README.md:263]; fire separation from [review/full-size-connections-fable-2026-12-25.md:257] (lead) | Host |
| 18 | Final theme and cart shell (gondola or container) | NOT KNOWN, on hold [282:README.md:111] | Host |
| 19 | Nut block on the owner's cart and its lead | NOT KNOWN [282:wall_lift_v2/LIFT_BUY_LIST.md:121] | Lift designer |
| 20 | STOP pod place and second pod at the shelf edge | NOT KNOWN [282:elec_v3/README.md:236], [282:elec_v3/README.md:238] | Host |
| 21 | Pi side BOS-1 program (tap intake, card list, limits, start of delivery) | NOT KNOWN, not on main | Coordinator |
| 22 | BOS-1 USB-to-serial adapter model (D-545 FTDI or CP2102N class) | NOT KNOWN | BOS designer (riley316) |
| 23 | BOS-1 5 V supply model and rating; fusing on the perfboard | NOT KNOWN | BOS designer |
| 24 | BOS-1 position on the wall at B and cable route to the Pi (5 m limit) | NOT KNOWN; BOS-01 at the unloading place [D-715], [D-719]; "BOS apart from the lifts" a wish [D-720] | Host |
| 25 | BOS-1 on the station bus (CAN or RS-485 on Cat5e) | NOT KNOWN; open [D-501], [D-503], [D-702] | Coordinator |
| 26 | BOS-1 e-stop ES6 wiring (no motor at BOS-1) | NOT KNOWN; proposal only | Coordinator |
| 27 | Tag type actually used for users (card, fob, 25 mm sticker) and read range through the rev4 window | NOT KNOWN [189:hardware/bos1/README.md:31] to [:37] | BOS designer |
| 28 | Whether the Wi-Fi radio is off on BOS-1 at commissioning (D-553 check) | NOT KNOWN (the program loads no network module; the radio state is not stated) | Coordinator at commissioning |
| 29 | Coordinator finding that board v1 controller sockets are mirrored | NOT KNOWN here; reported in [review/full-size-connections-fable-2026-12-25.md:264] (lead, not re-checked against the KiCad file) | BOS designer |

## 9. Proposed connection diagrams (plain text, one page per subsystem)

Legend: `==P==` power, `--L--` logic, `##T##` track. Status in brackets. Every block and line is taken from the tables above.

### 9.1 BDT-1 two-plate lifter (board A)

```
  MAINS OUTLET (not known)
        |
        ==P== mains, breaker not known
        |
  +-----------------------+
  | 24 V SUPPLY           |  Mean Well LRS-75-24 (v3 list), status: count
  +-----------------------+
        |
        ==P== P1: 2 x 20 AWG (0.52 mm2), 600, -y tie bar
        |
  +-----------------------+         ==P== B1 to board B (page 9.2)
  | TERMINAL STRIP (star) |=========
  +-----------------------+
        |
        ==P== A1: 2 x 20 AWG, 150
        |
  +------------------------------------------------------------+
  | REV H BOARD A (unloader)                                   |
  | J1 -> F1 3 A slow blow -> D1 -> C1 470 uF                   |
  |        |-> U1 LMR51430 5 V -> Zero 5V, J7 fan, J8/J9 5 V    |
  |        |-> J2 MOTOR SW (link plug A3) -> TMC2209 VM         |
  | ESP32-S3-Zero  GP6/5/4 STEP/DIR/EN, GP43 UART (write only)  |
  +------------------------------------------------------------+
     |J3            |J21  |J22  |J23  |J25  |J24  |J6     |J9     |J5
     ==P==          --L-- --L-- --L-- --L-- --L-- --L--   --L--   --L--
     A2: 4x22 AWG   A5    A6    A7    A8    A9    A4      A11     ISO7742DWR
     |              |     |     |     |     |     |       |       |
  +--------+  HOME room HOME wall IN room IN wall BEAM 1  STOP     TRAIN OK  USB-serial
  |NEMA 17 |  (NO to   (NO to   (opt.)  (opt., (can on  contact 1 to train  adapter
  |pinion, |   GND)     GND)            JP3)   car)     (LA38 NC) side:    -> Pi
  |2 racks |                                            closed to not       (messages
  +--------+                                            run       designed  not defined)
     |
  PLATES (room, wall) on 4 pins, 2 carriages on 2 rods; 4 hold-down set screws 0.5 over the car side rail
     |
  ##T## flat car with can, track centre 193 from wall (P3) or about 183 (D-426, open)

  Not on this board in v3: TRAIN CLEAR loop (2 loop switches in series, dry contact to a Pi input as status),
  car-in-position sensor (not designed), release links and their switches (concept, in series with IN),
  plate-opening spring (required by D-540/D-754, not designed), J2 in the STOP chain (D-509, not adopted).
```

### 9.2 BDT-1 wall lift and catcher (board B)

```
  TERMINAL STRIP (page 9.1)
        |
        ==P== B1: 2 x 20 AWG twisted, 140
        |
  +------------------------------------------------------------+
  | REV H BOARD B (wall lift)  same power chain as board A      |
  | J2 MOTOR SW: link plug B9 (cutting it on STOP not advised)  |
  +------------------------------------------------------------+
     |J3                |J21     |J22      |J24     |J26      |J8          |J6        |J7
     ==P==              --L--    --L--     --L--    --L--     --L--        --L--      ==P==
     B2: 4x24 AWG,      B3       B3        B4       B4        B5 3x26 AWG  B6         B7
     about 3 m          |        |         |        |         |            |          |
  +-----------+    TOP LIMIT  BOTTOM     TOP BEAM PICK-UP   PICK-UP      STOP       40 mm
  | NEMA 17   |    (home)     LIMIT      (can in  BEAM      LAMPS x2     contact 2  fan
  | bottom of |    NO to GND  (over-     cart at  (can at   (WS2812,     (separate
  | rail      |               travel)    top)     pick-up)  shared data)  dry loop)
  +-----------+
     | coupler 5-8
  T8 SCREW 8 mm lead -> NUT BLOCK -> CART 77 plate -> HANGER -> GONDOLA
     | top: F688ZZ + collar; magnet catch (8x3 magnet on hanger, steel M4 screw in top mount)
     |
  BOTTOM: CATCHER TRAY (option E, draft) with 2 x M5 x 60 screw pegs, light bar, CART-EMPTY beam, TRAY beam
          (inputs not assigned; firmware rule: no descent while TRAY beam sees a can)

  STOP POD (wall, +y side, 1.1 m): LA38 2 NC
     contact 1 --L-- A4 pair --+
     contact 2 --L-- B6 pair --+-- S1: 4 x 24 AWG, 1730, JS junction, +y tie bar

  Not designed: "at top and empty" two switches to the unloader (D-744), hand sensor and no-trap hold (D-583),
  brake or accepted alternative (D-754).
```

### 9.3 BOS-1 order station (perfboard as built)

```
  USB-C POWER OUTLET or 5 V USB-C SUPPLY (1 A or 2 A or more, model not known)
        |
        ==P== +5 V and GND leads (gauge not stated), no fuse stated
        |
  +------------------------------------------------------------------+
  | PERFBOARD 40 x 38.9                                               |
  |  5 V rail --D2 1N5819--> Zero 5V      5 V rail --D1 1N4001--> ring |
  |  5 V rail ------------> PN532 VCC     Zero 3V3: not connected      |
  |  ESP32-S3-Zero (MicroPython main.py)                               |
  +------------------------------------------------------------------+
     |GP1 SCK, GP2 MISO,      |GP6 via R1 220 ohm     |GP7 TX, GP8 RX, GND
     |GP4 MOSI, GP5 SS        |                       |
     --L-- SPI 1 MHz          --L-- WS2812 data       --L-- serial 3.3 V, 9600 8N1, 5 m or less
     |                        |                       |
  +-------------+     +----------------+     +-------------------------+
  | PN532 V3    |     | LED RING 24,   |     | USB-TO-SERIAL ADAPTER   |
  | 13.56 MHz   |     | 72 mm          |     | 3.3 V (model not known) |
  | SPI mode    |     +----------------+     +-------------------------+
  +-------------+                                      |
     ^ card tap (UID, ISO 14443A)                      --L-- USB
                                               +-------------------------+
                                               | USB ISOLATOR Adafruit   |
                                               | 2107 (ordered, D-687)   |
                                               +-------------------------+
                                                       |
                                                       --L-- USB, fixed name /dev/kitt (D-545)
                                               +-------------------------+
                                               | PI: tap intake program  |
                                               | NOT WRITTEN; queue in   |
                                               | beer_orders.py          |
                                               +-------------------------+
                                                       |
                                                       --L-- EX-RAIL leg start (Pi decides)
                                               ##T## beer train to ELEV-UNLOAD-01 (B), not built

  Station e-stop ES6 (D-509; label on main, circuit M): wiring not designed; BOS-1 has no motor.
```
