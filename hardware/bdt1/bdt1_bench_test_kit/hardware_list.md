# Glacier Station bench test: hardware list (everything except the printed parts)

Date: 2026-12-22. Nothing here is ordered. No carts, no orders: buying is the owner's decision.

Sources: `../bdt1_bench/README.md` (bought parts for the bench set), `../pusher_test_p3/README.md` (bought parts, assembly), `../BOM_train_unloader_and_gondola_2026-12-21.md` (prices), `Beer Elevator PCB/revH/RevH_hand_fit_shopping_list.md`, `firmware/beer_elevator_test_python/motor_test_breadboard.py`.

Prices are the ones already in the project BOM (read from seller pages on 2026-12-21, $CAD, before tax and shipping). Where the project has no price the cell says "none in the project".

"On hand" is marked only where a project file or the owner's brief says so. Everything else is "to buy or find", with a generic description.

Sizes are in mm.

## 1. Mechanical parts

| Part | Qty | Status | Price in the project |
|---|---|---|---|
| Steel rod 8 dia x 200, hardened and ground linear shaft: the two guide rods | 2 | To buy. The BOM buys two 400 lengths and cuts 2 x 200 and 4 x 90 from them. Hardened shaft needs an abrasive cut-off disc, and the cut ends need a chamfer | $9.00 CAD per 400 length, 2 lengths, $18.00 CAD (Spool3D) |
| Steel pin 8 dia x 90, hardened dowel pin or cut from the same shaft, ends chamfered: plates hang on these | 4 | To buy (from the two lengths above) | in the line above |
| Linear ball bushing LM8LUU, 8 x 15 x 45: two pressed into each carriage | 4 | To buy | $5.00 CAD each, $20.00 CAD (Spool3D) |
| Ball bearing 625ZZ, 5 x 16 x 5: one behind each rack | 2 | To buy | $1.50 CAD each, $3.00 CAD (Spool3D) |
| Steel set screw collar, 8 bore, 8 wide, about 16 outside: CLOSED hard stops on the rods | 2 | To buy | $1.50 CAD each, $3.00 CAD (Spool3D) |
| Steel set screw collar, 5 bore, 10 outside, 6 wide: sits in the pinion hub and clamps on the motor shaft flat | 1 | To buy. The BOM says "not found yet". A generic 5 mm shaft collar of that size | none in the project |
| NEMA 17 stepper motor, 5 mm D shaft, 4 wires | 1 | On hand (bench set README). Rated current and part number are not confirmed; the wall lift README assumes type 17HS19-2004S1, 2.0 A, 0.59 N.m | on hand |
| Springs | 0 | The design has none | |
| Nuts | 0 | The design has none: screws go into heat-set inserts, the motor, or cut their own thread in the print | |

## 2. Screws, inserts and washers

| Part | Qty | Where | Status | Price in the project |
|---|---|---|---|---|
| M3 brass heat-set insert (knurled) | 16 | 8 in the carriage bosses, 8 in the plate lugs | To buy | $0.15 CAD each, $2.40 CAD (Spool3D) |
| M3 x 6 set screw, cup point | 16 | Clamp the four pins in the bosses and the lugs | To buy | $0.15 CAD each, $2.40 CAD (Spool3D) |
| M3 x 10 set screw, flat point | 4 | Hold-down fingers, one at each end of each plate | Hardware store or on hand (BOM) | none in the project |
| M3 x 8 self tapping pan head | 8 | Rod locks (4), tie bars (4) | Hardware store or on hand (BOM) | none in the project |
| M3 x 8 machine screw | 4 | Motor to the tower deck | Hardware store or on hand (BOM) | none in the project |
| M3 x 8 machine screw | 1 | In the 5 mm collar in place of its own screw (pinion hub) | Hardware store or on hand | none in the project |
| M5 x 25 screw | 2 | Through the two 625 bearings into the tower posts (cuts its own thread) | Hardware store or on hand (BOM) | none in the project |
| M5 washer | 2 | Under the two M5 screws | Hardware store or on hand (BOM) | none in the project |
| M2 x 10 self tapping screw | 12 | Two for each lever switch, six switch seats. Four are enough for the two HOME switches | Not stated in the project | none in the project |
| Wood screw 3.5 x 16 | 16 | Tower 4, room stand 4, wall stand 4, bench ramp 4 | Hardware store or on hand (BOM) | none in the project |
| Thread lock, medium | small | The boss set screws face the track (P3 FMEA row 36) | Not stated | none in the project |

The electronics bay is not part of the bench set, so its screws (six M3 x 12, eight M3 x 8 board screws, three wood screws), the 40 mm fan and the terminal strip are not needed.

## 3. Bench board, track, car and cans

| Part | Qty | Status |
|---|---|---|
| Plywood about 480 x 300, any thickness, flat, no cut-outs | 1 | Not stated. The layout P2 bench board can be used if it exists; its slots are not needed |
| Straight track, about the length of the board. The project notes name Peco code 100 (HO), taken as an estimate in the models | 1 length | Not stated |
| Track fixing (pins or small screws) | as needed | Not stated |
| Flat car as used in the loader test, with its can strips. Model sizes: 36 wide, 187 long, deck 13 above the rail (est.) | 1 | Assumed on hand, since the loader was tested with it. No file says so directly |
| The tallest and the widest locomotive or car on the layout, for the clearance check (pushed by hand, no power) | 1 or 2 | The owner's stock |
| 355 mL can, full (0.39 kg, est.) | 2 | Household |
| 355 mL can, empty (about 15 g, est.) | 1 | Household |

## 4. Switches and sensors

| Part | Qty | Status | Price in the project |
|---|---|---|---|
| Lever microswitch, KW11 or SS-5GL size. The script needs 2 (HOME room, HOME wall). The printed set has seats for 6 (HOME, IN and loop on each plate) | 2 to 6 | On hand (owner's brief, 2026-12-22). The 2026-12-21 BOM listed 6 to buy | $1.95 CAD each (PiShop) |
| IR break-beam pair, 3 mm LED, Adafruit type, 5 V, open collector receiver. Optional: beam 1 over the car, beam 2 at the ramp end | 0 to 2 | On hand (owner's brief, 2026-12-22). The BOM listed 2 to buy | $7.95 CAD each (PiShop) |
| STOP button with a normally closed contact (opens when pressed). A latching mushroom type is better | 1 | To buy or find. A wire link works for the first input checks only | none in the project |
| Two-core flexible lead, about 26 AWG, for the switches. The wall side leads run along the tie bars | about 3 m | Not stated | none in the project |
| Small cable ties, 2.5 wide | 20 | Not stated | none in the project |

## 5. Electronics, option A: Rev H board (ordered, 25 to 30 days)

| Part | Qty | Status |
|---|---|---|
| Rev H control board | 1 | Ordered, not delivered |
| Waveshare ESP32-S3-Zero with header pins | 1 | On hand (Rev H shopping list) |
| BigTreeTech TMC2209 V1.3 driver module | 1 | To buy ("driver from Amazon" in the BOM). Not stated as on hand |
| Hand-fit parts for the board: 2 x 1x9 and 2 x 1x8 female headers, JST-XH headers (8 two-pin, 3 three-pin, 2 four-pin), 470 uF 35 V capacitor, 2-pin 5.08 screw terminal | 1 set | Listed to buy in `RevH_hand_fit_shopping_list.md` |
| JST-XH plug leads: 2-pin x 4 (IN1, IN2, STOP, MOTOR SW), 3-pin x 1 (IN4, if beam 1 is fitted), 4-pin x 1 (motor), or a kit and crimp tool | 1 set | To buy (same list) |
| 24 V DC supply, 3 A or more | 1 | "If not already on hand" (same list). Not confirmed |
| Inline USB isolator | 1 | To buy or find. The Rev H README requires it whenever USB-C is plugged in with 24 V on, which is the case when the script is run from Thonny |
| Wire link or switch for J2 (MOTOR SW) | 1 | A short 2-pin XH lead with its ends joined |
| USB-C data cable | 1 | Not stated |

## 6. Electronics, option B: what is on hand now

| Part | Qty | Status |
|---|---|---|
| 30 pin ESP32-WROOM-32 DevKit with MicroPython | 1 | On hand: the elevator breadboard setup (`motor_test_breadboard.py`, `main_breadboard.py`) |
| A4988 driver module | 1 | On hand: same setup |
| Breadboard and jumper wires | 1 set | On hand: same setup |
| 12 V DC supply | 1 | On hand as part of that setup (VMOT 12 V in `HANDOFF.md`). Current rating not stated; 2 A or more |
| Fuse, 2 A, with holder, in the 12 V plus lead | 1 | In the wiring note of `motor_test_breadboard.py`. Taken as on hand with the setup |
| Electrolytic capacitor 470 uF, 25 V or more, across VMOT and GND | 1 | Same note. Taken as on hand with the setup |
| Resistor 10 k, from A4988 ENABLE to 3V3 | 1 | To find. New for this test: it keeps the driver off while the ESP32 is in reset |
| Micro USB data cable | 1 | On hand with the setup |

Using the elevator's breadboard parts takes them away from the elevator for the length of the test. The elevator firmware is not touched: this script is run from Thonny and is not saved on the board.

## 7. Tools and test aids

| Item | Use | Status |
|---|---|---|
| Printed setting gauge and train outline gauge 45 x 80 | Assembly and the clearance check | In the print file (plate 3) |
| Kitchen scale, reading to about 5 kg | Force readings edge-on between the plate tips | Not stated. The pinch study lists it |
| Luggage or spring scale, 0 to 5 kg, with a peak hold if possible | Pull tests, power-cut test | Not stated. The pinch study lists it |
| Feeler gauge 0.5, steel rule, a 3.0 spacer | Hold-down screws, plate HOME setting | Not stated |
| Soldering iron with a tip for M3 heat-set inserts | Inserts | Not stated |
| Hex keys for M3 set screws (1.5) and the collars, small screwdrivers | Assembly | Not stated |
| Multimeter | Input and supply checks | Not stated |
| Rolled towel or a strip of 10 thick closed-cell foam, and a 12 x 80 wooden dowel | Stand-in for a finger. No hand is used in any test | Not stated |
| Small wood block, about 30 x 30 x 50 | Stall and force tests | Not stated |
| Paint marker | Marks on the set screws | Not stated |
| Stopwatch or a phone camera | Times | Household |
| Thermometer (probe or infrared) | Motor pad after 20 cycles | Not stated |

## 8. Still to buy, in short

Taken from the tables above. Items the project or the brief marks as on hand are left out.

1. Two 8 mm x 400 hardened shafts (cut to 2 x 200 and 4 x 90), four LM8LUU bushings, two 625ZZ bearings, two 8 mm collars, 16 M3 heat-set inserts, 16 M3 x 6 cup point set screws. Priced lines: $48.80 CAD before tax and shipping.
2. One 5 mm bore collar, 10 outside, 6 wide. No price in the project.
3. Loose screws if not in the drawer: 4 x M3 x 10 flat point set screws, 8 x M3 x 8 self tapping, 5 x M3 x 8 machine, 2 x M5 x 25 with washers, 4 to 12 x M2 x 10 self tapping, 16 x wood screw 3.5 x 16.
4. A STOP button with a normally closed contact, and one 10 k resistor (option B).
5. Plywood and a length of track, if none is spare.
6. Scales, feeler gauge and thread lock, if not in the house.
7. For option A later: TMC2209 module, the Rev H hand-fit parts and XH leads, a 24 V 3 A supply if none is on hand, and an inline USB isolator.
