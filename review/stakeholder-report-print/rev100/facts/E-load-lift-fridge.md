# Fact sheet E: loading lift at A (ELEV-LOAD-01), Rev H board, elevator firmware, fridge (COLD-01), lift and track interlocks

Read 2026-12-27 for the 100-page revision (D-824). Read only; nothing was changed in the repo or on GitHub. Every row names its source. Where a source is a proposal and not a decision, the status column says so.

## 1. Scope

### 1.1 Subsystems on this sheet

1. **ELEV-LOAD-01**, the beer elevator ("loading lift") that takes one can from the fridge up to the beer car at place A. Tag from D-719 (amends D-715: ELEV-01 became ELEV-LOAD-01); place A from D-739. The builder calls it **BE-1** (riley316, #173, 2026-12-25 05:51 UTC). The coordinator's paper design calls it the "track lift" (LH line 5, section 3.3); this is the same machine, not the dropped track lift of PR #105 (D-524).
2. **Rev H control board** (PR #160), the controller board used for the elevator and proposed for the fridge, unloader and wall lift.
3. **Elevator firmware**: `firmware/elevator_controller` on main (placeholder) and `firmware/beer_elevator` on PR #189 (the builder's working code for the Rev G board).
4. **COLD-01**, the fridge and can dispenser (barrel). The builder calls it **BF-1** (#173, 2026-12-25 05:51 UTC). Includes `docs/fridge-research.md` and `firmware/fridge_controller` on main.
5. **Interlocks between the loading lift and the track at A** (rail cut relays, permission chain, hold of the train).

Not on this sheet: unloader and wall lift (BDT-1, PR #282), BOS-1, hatches, barrier arm mechanics. They appear only where they share a part or a rule with the loading lift.

### 1.2 Sources read, and the short names used below

| Short name | Source | Authority |
|---|---|---|
| main | `origin/main` at `e60094dd` (2026-12-27 00:43 UTC): `firmware/elevator_controller/elevator_controller.ino`, `firmware/fridge_controller/fridge_controller.ino`, `firmware/lift_controller/lift_controller.ino`, `docs/fridge-research.md`, `hardware/wiring/inventory.toml`, `hardware/wiring/kitt-system.toml`, `docs/equipment-tags.md`, `docs/SAFETY.md`, `docs/beer-delivery-runs.md`, `docs/full-size-layout.md`, `docs/inventory.md`, `services/pi_services/beer_orders.py` | merged text |
| P160 | PR #160 head `a6d956c` (branch `member/riley316/beer-elevator`, open): `hardware/beer_elevator/control_board/revH/README.md`, `pcb/board.py` (schematic as code), `pcb/BOM_RevH_full.csv`, `pcb/BOM_RevH_factory_assembly.csv` | design, not merged |
| P189 | PR #189 head `c06d8f4` (branch `feature/bos-1`, open): `firmware/beer_elevator/README.md`, `PI_PROTOCOL.md`, `main.py`; `hardware/beer_elevator/bottom_frame/bottom_frame_v2_preview.json` | builder's code, not merged |
| I153 | Issue #153 (Rev H order), body and 19 comments | builder and coordinator statements |
| I172 | Issue #172 (fridge), body and 7 comments | builder and coordinator statements |
| I173 | Issue #173 (unloader), riley316's comments only | builder statements |
| DEC | `decisions.md` in this worktree, by D-number | host decisions; the latest on a topic wins |
| LH | `review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md` (copy of 2026-12-26; newer than `review/lift-and-hatch-design-2026-12-25.md`) | coordinator's paper design, **proposed**; its line 3 says "Everything here is proposed" |
| WC | `review/stakeholder-report-print/study/lift-design/waiting-with-can.md` | coordinator's paper design; D-804 and D-811 are decided, the rest **proposed** (its line 3) |
| AC | `review/barrier-arms-changes-to-lift-design-2026-12-25.md` | coordinator's paper design, **proposed** |
| R160 | `review/pr160-review-2026-12-24.md` | coordinator's review of PR #160 (findings confirmed by riley316 on I153 2026-12-27 04:25 UTC) |
| FC | `review/full-size-connections-fable-2026-12-25.md` | coordinator's connection check (D-746) |
| ST | `review/drafts/host-questions-2026-12-25/stations.md` | coordinator's notes on station sizes |

Line numbers are of the file at the stated head. "I172 2026-12-20 22:49" means the comment posted at that UTC time.

## 2. Hardware

### 2.1 ELEV-LOAD-01, mechanism

| Part | Model or number | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Elevator machine (belt drive, cart, shaft, bottom box, top box) | builder's own design, files on riley316's machine | 1 | place A, beside the bypass track | BUILT-TESTED by the builder's statement ("It is built and it works"); no test record in the repo | I173 riley316 2026-12-25 05:20 and 2026-12-27 03:17 |
| Bench status of the firmware and motor | Rev G board, breadboard | 1 | bench | BUILT-TESTED in part: "The motor runs on the breadboard (20 mm/s up and down test). Driver current still to be set, and the full sequence is not confirmed" (status 2026-12-04) | P189 `firmware/beer_elevator/README.md:5` |
| Drive | GT2 belt, 20-tooth pulley, 2 mm pitch, 1:1, 1/16 microstep, 80 steps/mm | 1 | shaft | as coded | P189 `main.py:92-94` |
| Motor | stepper on the TMC2209 driver; type **not recorded** | 1 | top box (by I173 riley316 2026-12-27 04:06, "top box is redrawn") | type NOT KNOWN | WC section 4.1 ("motor type not recorded"); WC section 5 |
| Bottom frame | 190 x 110 mm, 60 mm high | 1 | elevator foot | DESIGNED | ST line 21 (read from P189 `bottom_frame_v2_preview.json`; first vertex at x -95, y -55 agrees) |
| Brake (power-off, spring applied) | none fitted. Required by D-540 and D-754 | 0 fitted | on the pulley shaft (proposed) | NOT fitted; proposed part not chosen: 24 V to release, 0.5 Nm or more, 0.5 A or less | D-754; LH section 2 row "Power-off brake"; WC section 4 |
| Foam pads at the foot | builder's design | not stated | shaft foot | BUILT by builder's statement | I173 riley316 2026-12-25 05:20 ("added foam pads") |
| Limit switches: top, bottom | NC recommended in code (`LIMIT_PRESSED_VALUE = 1`) | 2 | shaft ends | in the built machine, type NOT KNOWN | P189 `main.py:57` |
| Beer-on-cart switch | NO recommended (`BEER_PRESSED_VALUE = 0`) | 1 | cart at the bottom | in the built machine, type NOT KNOWN | P189 `main.py:39`, `:58`, `:247` |
| Sensor 4, beer on train | NO switch assumed | 1 | top, at the track | in the code; type NOT KNOWN | P189 `main.py:41`, `:59` |
| Reset button | NO | 1 | at the machine | in the code | P189 `main.py:40`, `:60` |
| WS2812 LED chain | 6 logo + 8 bottom status + 90 shaft strip A + 8 top status + 90 shaft strip B = 202 LEDs | 1 chain | logo, status, shaft | as coded | P189 `main.py:65-75`, `:139-145`; LH section 3.3 ("202 lamps") |
| FLOW backlit panel | 182 x 212 mm, 25 mm proud, 18 LEDs, about 1.1 A at full white (est.) | 1 | one mid section of the tower | DESIGNED, print file ready | I173 riley316 2026-12-22 item D |
| Loader at the top (can onto car) | "the owner's existing loader is already tested" | 1 | top of elevator | BUILT-TESTED by builder's statement | I173 riley316 2026-12-23 item 1 |
| Loading point | 244.5 mm from the wall; track runs straight at 193 mm and the elevator is placed on site to meet it | | A | DESIGNED | I173 riley316 2026-12-22 item 2, 2026-12-23 item 1 |

### 2.2 ELEV-LOAD-01, proposed additions in the coordinator's paper design (none decided except where a D-number says so)

| Part | Model | Qty at A | Where | Status | Source |
|---|---|---|---|---|---|
| Machine card (hand-wired, about 100 x 80 mm): stop relay, permission relay K-P, alive relay K-RUN, brake output | relays below | 1 | beside the Rev H | PROPOSED | LH line 14, section 3.4 |
| K-P (permission) | Omron G7SA-2A2B 24 V, 15 mA | 1 | card | PROPOSED | LH section 2 ("K-P 4") |
| K-RUN (program alive) | Omron G7SA-3A1B 24 V | 1 | card | PROPOSED | LH section 2 |
| Station safety relay SR | 24 V, 2 channels, cross-fault detection, monitored manual reset, 4 NO contacts of 4 A at 24 V DC inductive | 1 | card | NOT chosen | LH section 2 |
| Rail relays K-R1, K-R2 | Omron G7SA-2A2B 12 V, 30 mA (LH) or G7SA-3A3B 12 V, 41.7 mA (with barrier arms) | 2 | node A box | PROPOSED; type conflict, section 7 | LH section 2; AC section 1.5 |
| Hold relay K-H, keep-alive relay K-KA | Omron G2R-2 5 V | 1 each | zone node A | PROPOSED | LH section 2 |
| Photorelays T1, T2, CS | Toshiba TLP241A | 3 at A | zone node A | PROPOSED | LH section 2, 1.1 row 1 |
| Zone node A | Arduino Mega 2560 with hut electronics, no servo, no frog relays; CAN id 19, rail address 119 | 1 | A | PROPOSED; none ordered | LH section 2, 3.1, 7.1; D-746 |
| Switches on the lift: bottom 3 contacts on one plunger, S-WAIT 2, top 1, Z1 1, Z2 2, guard 3, can on cart 1 | single-pole low-current type, not chosen | 13 contacts | shaft | PROPOSED; S-WAIT follows D-804 | LH section 3.5; WC section 3 |
| HOME A button (hold to run) | 1 NO | 1 | A | NOT chosen | LH section 2 |
| RESET A, 3 NO blocks | | 1 | A | NOT chosen | LH section 2, 1.1 row 10 |
| Station stop ES1, latching, 4 NC blocks | not chosen (an LA38 22 mm 2 NC in riley316's render was a placeholder) | 1 | A | NOT chosen | LH section 2; I173 riley316 2026-12-27 04:06 |
| Light beams at A (38 kHz, hut type), one is "opening empty" | | 3 | A | PROPOSED; "opening empty" from D-811 | LH section 2; WC section 1 item 9 |
| Beam "can on train" | Adafruit 2167 | 1 | top of shaft | PROPOSED (riley316's list) | LH section 2 |
| Tag reader | PN532 | 1 (2 with arms) | under the beer car at A | BOUGHT (of those ordered) | LH section 2; AC section 1.5 |
| BD20 detector | | 1 | A section | BOUGHT (4 in hand overall) | LH section 2 |
| 24 V supply, Class 2, floating, 3.5 to 4.2 A | not chosen | 1 per machine | cupboard | NOT chosen; riley316: "The 24 V supplies are not in hand" | LH section 2; I173 riley316 2026-12-27 03:17 |
| 24 V to 5 V converter for the FLOW panel, 1.5 A or more | not chosen | 1 | A, on 0V-TLIFT | NOT chosen | LH section 2 |
| Soft charge: 22 ohm flameproof 5 W, bypass closed 0.1 s after feed, 3 A diode | | 1 | card, motor feed | NOT chosen | LH section 2 |
| 100 uF 50 V and clamp below 38 V | | 1 each | card 24 V input | NOT chosen | LH section 2 |
| Latch on the lower guard, opened only by the cart at the bottom; steel pin through the shaft below S-WAIT | | 1 each | shaft | PROPOSED | WC section 4 |
| Foam foot that gives 50 mm or more | | 1 | foot | PROPOSED; "no room for that under the cart today" | WC section 4 |
| Fixed hood at the upper opening | | 1 | top | PROPOSED, not drawn (hand in the upper opening "not solved") | WC section 4.1 |

### 2.3 Rev H control board (PR #160)

Board: 100 x 40 mm, 2 layers, 24 V input (P160 README:11). Design dated 2026-12-19, revised 2026-12-20 (README:3, :5).

| Ref | Part, value | Mfr / number | Qty | Function | Status | Source |
|---|---|---|---|---|---|---|
| J10, J11 | 1x9 female header 2.54 mm | any | 2 | sockets for the Waveshare ESP32-S3-Zero | DESIGNED | BOM_full row 24; board.py:123-140 |
| (module) | Waveshare ESP32-S3-Zero | Waveshare | 1 | controller; fitted by the owner, not in either BOM | DESIGNED | README:15, :57 |
| U2 | stepper driver module in 2 x 1x8 sockets | BigTreeTech TMC2209 V1.3 | 1 | motor driver; V1.3 marking to be confirmed | DESIGNED | BOM_full row 25; README:18, :66 |
| U1 | buck regulator 36 V 3 A 500 kHz | TI LMR51430XDDCR | 1 | 24 V to 5 V | DESIGNED | BOM row 16; board.py:93-110 |
| L1 | 6.8 uH shielded, 9 A rated | Bourns SRP6060FA-6R8M | 1 | buck inductor | DESIGNED | BOM row 8 |
| R1, R2 | 100 k, 13.7 k 1 % | | 2 | buck feedback (4.98 V by R160 check) | DESIGNED | BOM rows 10, 11; R160 "circuit" |
| U3 | quad buffer | TI SN74AHCT125DR | 1 | 3.3 V to 5 V for the two WS2812 outputs | DESIGNED | BOM row 17; board.py:211-232 |
| U4 | digital isolator, 2 forward 2 reverse, default high | TI ISO7742DWR | 1 | isolates the J5 serial link | DESIGNED | BOM row 18; board.py:257-285 |
| F1 | 3 A slow-blow SMD fuse | Littelfuse 0452003.MRL | 1 | 24 V input fuse; footprint is NANO2 451/453, pad match to be confirmed | DESIGNED | BOM row 7; README:19, :67 |
| D1 | Schottky 5 A 40 V | SS54 | 1 | reverse polarity, in series after F1 | DESIGNED | BOM row 4; board.py:75-82 |
| D2 | Schottky 1 A 40 V | SS14 | 1 | +5V to the Zero's 5V pin | DESIGNED | BOM row 5; board.py:113-116 |
| D3 | 1N4148WS | | 1 | across the fan | DESIGNED | BOM row 6; board.py:246-248 |
| Q1 | N-MOSFET 30 V, logic gate | Alpha & Omega AO3400A | 1 | fan low-side switch | DESIGNED | BOM row 9; board.py:240-245 |
| C1 | 470 uF 35 V electrolytic, 105 C | any | 1 | on the motor supply VM, behind J2 | DESIGNED | BOM_full row 19; board.py:86-88 |
| C2, C3 | 4.7 uF 50 V X7R | | 2 | buck input | DESIGNED | BOM row 1 |
| C6, C7 | 22 uF 25 V | | 2 | buck output | DESIGNED | BOM row 3 |
| JP1 | solder jumper, bridged as made | | 1 | +5V to Zero 5V; cut = Zero from USB only (bench) | DESIGNED | board.py:117-120; README:32 |
| JP2 | 3-way solder jumper, open as made | | 1 | IN4 sensor power 3V3 or 5V | DESIGNED | board.py:177-181 |
| JP3 | 3-way solder jumper, 1-2 bridged | | 1 | GP9 drives fan (1-2) or reads IN5 (2-3) | DESIGNED | board.py:249-253; README:24 |
| J1 | screw terminal 2 pole 5.08 mm | Phoenix MKDS 1,5/2-5,08 | 1 | 24 V in | DESIGNED | BOM_full row 20; board.py:71-74 |
| J2, J6, J7, J21, J22, J23, J25, J26 | JST B2B-XH-A | JST | 8 | motor switch, STOP, fan, inputs 1, 2, 3, 5, 6 | DESIGNED | BOM_full row 21 |
| J3, J5 | JST B4B-XH-A | JST | 2 | motor, serial (same part: Q-180, D-551) | DESIGNED | BOM_full row 22 |
| J8, J9, J24 | JST B3B-XH-A | JST | 3 | LED1, LED2, IN4 | DESIGNED | BOM_full row 23 |
| H1 to H4 | M3 mounting holes | | 4 | no copper keepout (R160-fault-6) | DESIGNED | board.py:287-288 |
| Board order | 10 boards of the 2026-12-20 revision, PCBWay | PCBWay | 10 | | BOUGHT (on order; not received by any record) | D-530; I153 riley316 2026-12-27 04:25; I173 riley316 2026-12-27 04:06 |
| Board checks | KiCad DRC 0 unconnected; not reviewed by another person (as of README) | | | | DESIGNED, not built, not tested | README:3, :61-66 |

Proposed use of the ten boards: 1 elevator, 2 fridge, 3 unloader pusher, 4 unloader basket lift, 5 spare (I153 riley316 2026-12-21 03:24); the coordinator had no objection (I153 2026-12-21 03:35). LH section 2 names 4 of 10 for fridge, track lift, unloader, wall lift.

### 2.4 COLD-01 fridge and dispenser

| Part | Model | Qty | Where | Status | Source |
|---|---|---|---|---|---|
| Whole unit | fridge parked: "parked until a cooling unit is chosen. Nothing is being printed or built for it" | 1 | behind the elevator at A | DESIGNED (concept), parked | I172 riley316 2026-12-27 04:20 |
| Cold box | about 285 deep x 246 wide x 1018 high; 1268 high with the first cooling unit on top; motor 63 mm out of the back | 1 | gap between wall and elevator | DESIGNED | I172 riley316 2026-12-20 21:53 and 22:49 |
| Can track | 24 cans on one zig-zag track of 9 ramps at 4 degrees, 30 degree kicker at each turn | 1 | in the box | DESIGNED | I172 riley316 2026-12-20 21:53 |
| Release barrel | 76 mm diameter, 144 mm long, one pocket; turns 95 degrees back (load) and 95 degrees forward (release) | 1 | under the stack | DESIGNED (tester rev 3 not printed or tested) | I172 body |
| Barrel motor | NEMA 17, direct on the shaft, no gears; 0.59 N.m holding torque | 1 | outside the cold box, printed pull-through cartridge, 5 mm stainless extension shaft, flexible coupling | DESIGNED | I172 body; I172 2026-12-20 22:49 |
| Position switches | lever microswitches KW11 / SS-5GL size with printed cam: LOAD and HOME | 2 | motor tail shaft, warm side | DESIGNED | I172 body; I172 2026-12-20 22:49 |
| Barrel hold (D-540) | none chosen: brake, self-locking stage or counterweight; 3:1 gear question open | 0 | | NOT KNOWN; riley316 to decide | I172 2026-12-23 18:28 item 1; I172 riley316 2026-12-27 04:20; LH section 8 q15 proposes "gear and the same brake" |
| Outlet door | light insulated door about 11 g, 8 mm foam core, closes by weight, pushed open by the can (about 0.26 N); two weak magnets as keepers | 1 | outlet | DESIGNED | I172 2026-12-20 22:49 |
| Outlet ramp | 5.0 degrees; speed at the cart 0.31 to 0.37 m/s (est.) | 1 | outlet to cart | DESIGNED | I172 2026-12-20 22:49 |
| Loading door | clear double wall, magnetic gasket, two 3 mm acrylic panes | 1 | front | DESIGNED | I172 2026-12-20 21:53, 22:49 |
| Insulation | 25 mm wall and elevator sides, 50 mm back, top, bottom; XPS foam, PETG liner, 3 mm sheet shell | | | DESIGNED | I172 2026-12-20 22:49 |
| Cooling | (a) donor compressor loop, accepted by D-377; (b) later plan: a small whole compressor fridge on top of the can box as the cold source, two air ports and a fan, no lines cut; not chosen | 1 | on top | NOT chosen | D-377; I173 riley316 2026-12-22 item 8; I172 2026-12-23 18:28 item 3 |
| Compressor switching | certified plug-in relay box, 120 V; board sends only a low-voltage trigger | 1 | outside the cold box if R600a (asked) | NOT chosen | I153 riley316 2026-12-21 03:24; I153 2026-12-21 03:35; I172 2026-12-21 07:22 item 2 |
| Fan inside the cold box | 5 V, on Rev H J7, switched from GP9 | 1 | cold box | PROPOSED | I153 riley316 2026-12-21 03:24 |
| Box temperature probe | 10 k thermistor on a switch input (a DS18B20 is not expected to work through the input filter) | 1 | cold box | PROPOSED | I153 riley316 2026-12-21 03:24 |
| Sensors (builder's list) | HOME, LOAD, clear door switch, can waiting at the barrel, box temperature; optional low stock and outlet door shut; the beer-on-cart sensor is the elevator's | | | PROPOSED | I172 2026-12-20 22:49 |
| Controller | Rev H board no. 2 | 1 | fridge | PROPOSED | I153 riley316 2026-12-21 03:24 |
| 3-can bench tester (rev 3) | 237 x 208 mm footprint, 299 mm tall, about 306 g PLA | 1 | bench | DESIGNED; "Nothing is printed or tested yet" | I172 body |
| 5-can bench tester (rev 4) | about 133 g new parts | 1 | bench | DESIGNED (planned next) | I172 2026-12-20 21:53 |
| Fridge on main (older) | ESP32 MicroPython draft: servo, door and dispense sensors, Peltier and fan relays, simulated temperature | | | DESIGNED placeholder, "never built. A suggestion only" | main `docs/fridge-research.md:15`; main `fridge_controller.ino:1-5` |
| Inventory items on main | `fridge_door` Mega D47, `fridge_dispense` D48, `fridge_stock` (type ?), `fridge_temp` (1 analog), `fridge_servo` (board ?), `fridge_relays` (2) | | | planned, pins proposed | main `inventory.toml:1659-1707`, `:1785-1807` |
| Can | 355 mL assumed; 66 mm diameter, about 122 mm long; full can about 0.39 kg (assumed) | | | NOT measured (D-644 measurement owed by the owner) | main `fridge-research.md:76`; I172 body; WC section 2; D-644 |
| Order-light row (blue, from EPICAC) | count and placement not chosen | | on the fridge | PROPOSED | main `fridge-research.md:112-131` |

## 3. Power

### 3.1 Supplies, fuses, wire and what removes power

| Load | Supply | Fuse | Wire (mm2 / AWG) | Connector | Switching device | Removed on a stop by | Status | Source |
|---|---|---|---|---|---|---|---|---|
| Rev H board, whole (elevator) | own 24 V DC supply, model "to be confirmed by the owner"; LH proposes 24 V Class 2 floating 3.5 to 4.2 A | F1 3 A slow on board; LH adds 4 A at the cupboard on W17 | W17 cupboard to terminal block: 1.3 mm2 (16 AWG) pair, 4 to 8 m; W18 block to J1: 16 AWG | J1 Phoenix MKDS 1,5 (1.5 mm2 terminal) | none on board for logic; LH: K-S1, K-S2 at the supply output (master stop) | master stop SR-M drops K-S1/K-S2 (LH 4.6); bench: unplugging | DESIGNED (board); PROPOSED (wiring) | P160 README:19, :30; LH 4.3 W17, W18; LH 4.6 |
| Elevator logic (ESP32-S3-Zero, 3V3 rail, LEDs, fan) | Rev H 5 V buck U1 from VIN (ahead of J2) | F1 | on board | J10 pin 1 via D2, JP1 | not switched; stays powered with J2 open | only by removing 24 V | DESIGNED | P160 README:20-21, :30; board.py:93-120 |
| Elevator motor | VIN through J2 to VM, C1 470 uF, TMC2209 VM | F1 | J2 lead: 22 AWG under 0.3 m (W19) | J2 JST XH 2 pin "MOTOR SW" | J2 contact; LH: SR-1, K-P, K-RUN in series inside the J2 loop, plus soft charge 22 ohm and 3 A diode | opening J2 removes motor supply; "With nothing across J2 the driver has no motor supply" | DESIGNED (J2); PROPOSED (contacts) | P160 README:20; board.py:83-88; LH 4.1 "MOTOR"; LH 4.3 W19 |
| Motor phases | TMC2209 outputs | | W21: 22 AWG x 4, 1 to 3 m, 1.2 A setting or less | J3 JST XH 4: B1 B2 A1 A2 | driver EN (GP4, active low, R3 10 k pull-up = off at boot) | J2 open; EN high | DESIGNED / PROPOSED | board.py:157-173; LH 4.3 W21 |
| Brake (proposed) | machine 24 V | 1 A | W20: 20 AWG pair, 2 m | brake's own leads on screw terminal | SR-2, K-P, K-RUN, transistor driven from J9 (LED2, GP3) | SR or K-P or K-RUN drop: brake coil off, spring applies | PROPOSED; brake not chosen | LH 4.1 "BRAKE"; LH 3.3 "J9 (LED2) = brake"; LH 4.3 W20 |
| LED chain (202 LEDs) | Rev H +5V | none separate; firmware cap 1200 mA (`LED_LIMIT_MA`) | W64: 22 AWG 3-core | J8 JST XH 3 (5V, DAT, GND) | U3 buffer, 330 R | not removed by J2 | DESIGNED / as coded | P189 `main.py:85-89`; board.py:217-228; LH 4.3 W64 |
| FLOW panel | own 24 V to 5 V converter, 1.5 A or more (LH) | 1 A on W39 | W39: 20 AWG pair 24 V side, 18 AWG 5 V side, 1 m | panel's own plug | none | master stop (supply output) | PROPOSED | LH 2, 3.3, 4.3 W39 |
| Fan J7 | Rev H +5V | | | J7 XH 2 | Q1 AO3400A from GP9 via JP3; R36 holds gate high: fan runs at boot or if GP9 not driven | not removed by J2 | DESIGNED | P160 README:24, :76; board.py:233-253 |
| Machine card relays, optos | machine 24 V; clear lines from node A's 12 V | card fuses 1 A (W18 20 AWG behind 1 A fuses); node 12 V 0.25 A on clear lines | 24 AWG | screw terminals | | SR-3, SR-4 in the clear lines (A and B only) | PROPOSED | LH 4.1, 4.3 W10a, W10b, W14, W18 |
| Zone node A | 12 V supply GST40A12 (one for node A) | 2 A on W6 | W6: 18 AWG pair, 4 to 7 m | C5 pluggable 5.08 mm | none | not by the station stop; node drops K-H | PROPOSED (type decided D-633) | LH 2, 4.3 W6 |
| Rails of section A | command station or booster output, DCC 15 V | trip 2.0 or 3.0 A (not settled, D-822) | W1 16 AWG 0.5 m; W2 14 AWG loop bus 10 m; W3 16 AWG 2 m to K-R1, K-R2, BD20, section; feeders 20 AWG under 0.3 m | screw terminals; feeders soldered | K4a, K4b (hatches), K-R1, K-R2 in series, both rails | K-R1/K-R2 drop when a clear line opens or K-H opens; SR-T drops K-T1/K-T2 ahead of command station and booster | PROPOSED | LH 4.1 "RAILS", 4.3 W1 to W3, 4.6; D-822 |
| Elevator 24 V worst case | | | 16 AWG over 8 m loses 2.6 % | | | | estimate | LH 7.3: motor 1.0 A, board and lamps 0.8, panel 0.3, brake 0.5, relays 0.4, sum 3.0 A |
| Fridge Rev H and barrel motor | own 24 V supply (group a of the master stop with the elevator and hatch 1) | 4 A on W17 | W17 16 AWG pair | J1 | J2 loop with SR-1, K-P, K-RUN (LH) | master stop; station stop ES1 also feeds the fridge SR (W25) | PROPOSED | LH 4.3 W17, W25; LH 4.6 |
| Fridge 24 V worst case | | | 1.8 % over 8 m | | | | estimate | LH 7.3: motor 1.0, board 0.3, brake 0.5, relays 0.2, sum 2.0 A |
| Fridge compressor or whole fridge | 120 V mains, own circuit and GFCI | breaker not read | not stated | plug-in relay box (not chosen) | relay box, triggered from Rev H J8 (5 V through 330 ohm, low at start) | relay box "off when its 5 V trigger is dark" (requirement, box not chosen); the fridge's 120 V stays on in a master stop | PROPOSED / NOT chosen | LH 3.3, 4.6 ("the fridge's 120 V stay on"), 7.4 table; I153 2026-12-21 03:35 |
| Fridge GFCI receptacle | floor-level GFCI receptacle | | | | | | not in the fit-out scope for now; GFCI requirement stands | D-542; D-451 |
| Peltier option (main draft only) | 12 V, up to about 6 A (TEC1-12706 class) | not stated | not stated | | MOSFET or relay | | PROPOSED in research only | main `fridge-research.md:89-92` |

### 3.2 Rev H power path inside the board (as drawn)

```
J1.1 V24 -> F1 3 A slow -> V24F -> D1 SS54 (A->K) -> VIN -+-> U1 LMR51430 VIN, EN -> SW -> L1 6.8 uH -> +5V -+-> D2 SS14 -> JP1 -> ZERO_5V (J10.1)
J1.2 GND                                                  |                                                  +-> J7.1 fan +, J8.1, J9.1 LED 5V, U3 VCC
                                                          |                                                  +-> JP2 pin 3 (IN4 sensor power option)
                                                          +-> J2.1 ... J2.2 -> VM -> C1 470 uF, U2 VM (pin 8)
Zero 3V3 pin (J10.3) -> +3V3 -> U2 VIO, input pull-ups, STOP loop, U4 VCC1
J5.1 VISO (from the USB-to-serial adapter) -> U4 VCC2 (isolated side only)
```
Source: P160 board.py:64-120, :149-156, :176-181, :201-208, :257-285; README:19-21, :30.

### 3.3 Power facts and limits stated in the sources

1. With J2 open the 5 V buck and the logic stay powered (P160 README:20).
2. J2 "is not the stop circuit; STOP is the button on J6" (P160 README:20). J6 reaches only GP44; no net joins STOP to EN or VM (R160-circuit-3; confirmed by riley316 on I153 2026-12-27 04:25 item 5).
3. On J2 reclose VIN collapses to about 0.5 V by charge sharing; a Zero reset at every J2 reclose is "likely" (R160-circuit-2 verifier). Not measured.
4. Hot-plug of 24 V into J1 with J2 open may overshoot past the LMR51430 38 V absolute maximum (R160-circuit-2). Fix proposed: 47 to 100 uF 50 V on VIN and a TVS; not adopted in any design.
5. No clamp on VM; a falling cart back-drives the motor into C1 (R160-fault-4). TMC2209 operating range 4.75 to 29 V; absolute maximum UNVERIFIED (R160-fault-4).
6. The Zero's 5V pin is "understood to be tied" to USB VBUS, not confirmed against the Waveshare schematic; an isolator is required when USB-C is used with 24 V present (P160 README:39).
7. JP1 USB-only mode is for bench programming and early testing only, 24 V off (P160 README:32; D-333).
8. In reset all GPIO are high-Z: EN high (driver off, no holding torque), LED data low, fan on (R160 "circuit", boot state paragraph). The cart can drop on an ESP32 reset (R160 single faults, PA-4).
9. The elevator firmware keeps the driver enabled (`enable` value 0) at all times, including in FAULT and STOPPED; `motor_stop()` only sets step duty to 0 (P189 `main.py:128`, `:456-459`, `:363-366`). WC section 5: "Today's lift program never switches the motor off. It holds the cart with full current all the time."
10. Firmware LED note: "the board's 5 V buck (3.2 A total, J8 and J9) also runs the ESP32" (P189 `main.py:85-86`). LH 3.3 states that the 3 A converter of Rev H is not enough for the 202 lamps and the FLOW panel together, so the panel gets its own converter.
11. Every Arduino gets its own supply; USB is data only (D-242). The board takes no power from the Pi (D-344 (2), D-333).
12. Before D-215 is met, a new board may run only on its own bench supply, not connected to the layout, CSB1 or Pi (D-264). Power returns when the USB isolators are procured; GFCI required for the full layout (D-451). No Rev H motor before the firmware stop is approved and merged (D-333); no motor before the emergency stop is finished (D-756).
13. Mains budget (LH 7.4): about 4.5 A at 120 V by load sums, 7.8 A by nameplates, against 12 A allowed on a 15 A circuit; the fridge has its own circuit. Estimates.
14. GFCI groups proposed: G3 machines (6 x 24 V, K-S at their outputs); fridge on its own circuit and GFCI, "not ours" (LH 7.4).

## 4. Logic connections

### 4.1 Rev H board, every connector pin (as drawn at a6d956c)

| Connector, pin | Net | To / from | Electrical | Meaning | Broken wire / controller stopped | Source |
|---|---|---|---|---|---|---|
| J1.1, J1.2 | V24, GND | 24 V supply | 24 V DC | power | | board.py:71-74 |
| J2.1, J2.2 | VIN, VM | motor supply switch loop | 24 V, motor current | closed = motor supplied | open = no motor supply | board.py:83-88 |
| J3.1 to J3.4 | B1, B2, A1, A2 | stepper coils | chopped 24 V | | | board.py:169-173 |
| J5.1 | VISO | USB-to-serial adapter supply | adapter's supply, isolated side | powers U4 side 2 only | | board.py:281-285; README:16 |
| J5.2 | GND_ISO | adapter ground | isolated | | | same |
| J5.3 | ISO_TXO | adapter RX | UART from GP1 via U4 INA/OUTA | board TX | ISO7742DWR outputs default high when the far side is unpowered | board.py:269, :276-277; D-287 |
| J5.4 | ISO_RXI | adapter TX | UART to GP2 via U4 INC/OUTC; R8 10 k pull-up to VISO | board RX | idle high when adapter TX not connected | board.py:270, :280 |
| J6.1, J6.2 | STOP_V, STOP_C | local stop button, "wired closed to run" | 3V3 via R5 330 R; R6 4.7 k to GND; R7 1 k to GP44; about 3.1 V and 0.66 mA | closed = run, high | open wire, unplugged button or unpowered board reads low = STOP; firmware only (no hardware path to EN or VM) | board.py:201-208; README:17; R160-circuit-3, -5 |
| J7.1, J7.2 | +5V, FAN_N | 5 V fan | Q1 low side | | fan on if GP9 not driven | board.py:233-253 |
| J8.1 to J8.3 | +5V, LED1_OUT, GND | WS2812 chain 1 | GP7 via U3, R33 330 R; R31 10 k pull-down | data | data low while ESP32 boots | board.py:217-228 |
| J9.1 to J9.3 | +5V, LED2_OUT, GND | WS2812 chain 2 (LH: brake transistor) | GP3 via U3, R34 330 R; R32 10 k pull-down | | | same; LH 3.3 |
| J21 (IN1) | IN1_C | input 1, 2 pin SIG GND | 10 k pull-up to 3V3, 4.7 k series, 100 nF, to GP13 | | open reads high | board.py:183-198; PIN map :143-145 |
| J22 (IN2) | IN2_C | input 2 | same, GP12 | | | same |
| J23 (IN3) | IN3_C | input 3 | same, GP11 | | | same |
| J24 (IN4) | VSENS, IN4_C, GND | input 4 with sensor power | same, GP10; VSENS by JP2 (3V3 or 5V, open as made) | | | board.py:185-189 |
| J25 (IN5) | IN5_C | input 5 | filter behind JP3; not connected as made (JP3 1-2) | | | board.py:194-195; README:22, :24 |
| J26 (IN6) | IN6_C | input 6 | same, GP8 | | | board.py:183-198 |
| (internal) | GP4 EN, GP5 DIR, GP6 STEP | TMC2209 | 3.3 V; EN active low, R3 10 k pull-up | | driver off while ESP32 boots | board.py:157-160 |
| (internal) | GP43 TMC_UART | TMC2209 PDN_UART via R4 1 k | write-only UART | MS1 = MS2 = 3V3: UART address 3, 1/16 step without UART | boot text on GP43 reaches PDN_UART at every reset (PA-50, raised on I153 2026-12-23 item 5) | board.py:161-166 |
| (internal) | GP9 | Q1 gate via JP3 1-2 | | fan on/off or PWM | no firmware drives GP9 yet | README:24, :76 |

Zero pins on the sockets: J11 = TX43, RX44, GP13, GP12, GP11, GP10, GP9, GP8, GP7; J10 = 5V, GND, 3V3, GP1 to GP6 (board.py:19-21, :123-124).

### 4.2 Elevator firmware on PR #189 (Rev G board), inputs and outputs

| Signal | Pin | Board input | Pressed value | Meaning | Source |
|---|---|---|---|---|---|
| Bottom limit | GP13 | IN1 | 1 (NC recommended) | cart at bottom | P189 `main.py:38`, `:57` |
| Beer on cart | GP12 | IN2 | 0 (NO recommended) | can on the cart; must hold 1 s (`BEER_CONFIRM_MS`) | `main.py:39`, `:58`, `:111` |
| Top limit | GP11 | IN3 | 1 (NC) | cart at top | `main.py:37`, `:57` |
| Beer on train (sensor 4) | GP10 | IN4 | 0 (NO assumed) | can on the train; must hold 300 ms | `main.py:41`, `:59`, `:115` |
| Reset button | GP8 | IN6 | 0 (NO) | hold 1 s in a fault to restart | `main.py:40`, `:60`, `:121` |
| STOP | GP44 | Rev G: J5 pin 4; Rev H: J6 | low = stop; firmware turns on the internal pull-up | `STOP_WIRE_USED = True` | `main.py:49-50`, `:135`, `:272-274` |
| STEP, DIR, EN | GP6, GP5, GP4 | driver | EN 0 = on | step pulses from hardware PWM | `main.py:34-36`, `:126-128` |
| LED data | GP7 | J8 | | WS2812 | `main.py:42` |
| Pi UART | TX GP1, RX GP2, UART1, 115200 8N1 | J5 | 3.3 V logic | text lines | `main.py:46-48`, `:136`; PI_PROTOCOL.md:3 |

The input switches are wired "between its pin and GND" with the ESP32's internal pull-ups (`main.py:31-32`, `:54`). On Rev H the inputs have 10 k external pull-ups (board.py:196). On Rev H, STOP has a 4.7 k pull-down; the coordinator asked that the firmware use `Pin.IN` with no internal pull (I153 2026-12-23 18:05 item 5).

### 4.3 Elevator to Pi messages (PR #189 PI_PROTOCOL.md)

| Direction | Message | Meaning | Source |
|---|---|---|---|
| board to Pi | `HELLO BOS-ELEV 1.0` | board started, also after every restart | PI_PROTOCOL.md:27 |
| board to Pi | `STATE HOMING`, `BOTTOM`, `ARMED`, `UP`, `TOP`, `DOWN`, `STOPPED`, `FAULT` | state; STOPPED and FAULT wait for RESET | PI_PROTOCOL.md:28-33 |
| board to Pi | `FAULT <text>` | fault description, before `STATE FAULT` | :34 |
| board to Pi | `BEER 1` / `BEER 0` | beer-on-cart switch changed | :35 |
| board to Pi | `LOADED` | sensor 4 saw the beer on the train. Protocol text: "Restart the train" | :36 |
| board to Pi | `DONE <n>` | cart back at the bottom; n = total delivered | :37 |
| board to Pi | `NOBEER` | no can within 30 s of GO; back to BOTTOM | :38 |
| board to Pi | `POS <mm> <mm/s>` | every 250 ms while moving; -1 while homing | :39 |
| board to Pi | `HB` | heartbeat, once a second | :40 |
| board to Pi | `PONG`, `STATUS ...`, `ACK <cmd>`, `NAK <cmd> <reason>`, `RESTARTING` | replies | :41-44 |
| Pi to board | `GO` | arm; refused unless in BOTTOM (`NAK GO NOT_READY <state>`) | :50 |
| Pi to board | `STOP` | stop now; never refused | :51 |
| Pi to board | `RESET` | clear STOPPED or FAULT; board restarts and homes; refused while the STOP wire is low | :52 |
| Pi to board | `STATUS`, `PING` | | :53-54 |

Timeouts: `ARM_TIMEOUT_MS` 30 s, `ON_TRAIN_TIMEOUT_MS` 10 s (PI_PROTOCOL.md:68; `main.py:114-116`). The board sends HB but does not check any heartbeat from the Pi (`main.py:330-344`; no receive timeout in the code). D-664 (1) and I153 2026-12-23 18:05 ask for a Pi heartbeat, a latched stop, no motion at power-up until RESET. riley316 on I173 2026-12-27 03:17: "Final firmware has not been started."

### 4.4 Placeholder firmware on main (not the builder's code)

| File | Pins | Messages | Source |
|---|---|---|---|
| `elevator_controller.ino` (MicroPython in an .ino file) | motor enable GPIO25, direction 26, top limit 33, bottom limit 32, e-stop 27 (all inputs pull-up, active low) | UART0 115200 lines `elevator/status <s>`, `elevator/position level=<n>`; commands `LEVEL n`, `UP`, `DOWN`, `STOP` | main `elevator_controller.ino:13-21`, `:53`, `:67-76`, `:160-198` |
| same | 3 levels, 2500 ms per level by time, 15 s command timeout, 5 s stall | e-stop LOW = fault | `:24-30`, `:208-218` |
| `fridge_controller.ino` | servo GPIO14, door 27, dispense sensor 26, Peltier relay 25, fan relay 33 | `fridge/status`, `fridge/telemetry temp_c= humidity= dewpoint_c=`; command `DISPENSE` | main `fridge_controller.ino:15-23`, `:83-101`, `:161-195` |
| same | target 3.0 C, deadband 1.0 C, dew point margin 1.0 C, dispense 1500 ms; temperature and humidity simulated | refuses dispense with door open (`error_door_open`) | `:25-34`, `:56-69`, `:173-180` |
| `lift_controller.ino` | track lift (PR #105), dropped from the full layout (D-524); fails unsafe per D-435 | not this machine | main `lift_controller.ino:1-5`; D-524; D-435 |
| `inventory.toml` elevator items | `elevator_limit_top` Mega A10, `elevator_limit_bottom` A11, `elevator_estop_in` A12; requirement D-265: NC contact, closed reads LOW, open or broken reads HIGH = STOP | | main `inventory.toml:1710-1747` |
| `inventory.toml` `elevator_drive` | motor and driver not chosen; 1 PWM + 1 digital | | main `inventory.toml:1809-1821` |
| `inventory.toml` `esp32_nodes` | "ESP32 subsystem controllers (lift, fridge, elevator)", board ?, qty ? | | main `inventory.toml:220-233` |
| `kitt-system.toml` | elevator and fridge as placeholders "Planned on the Mega", link "pins: ?" | | main `kitt-system.toml:296-320`, `:610-624` |
| `docs/inventory.md` | bus address 49 = elevator (proposal from PR #105) | | main `docs/inventory.md:167` |

### 4.5 Loading lift at A: interlock signals (coordinator's paper design, PROPOSED unless a D-number is given)

| # | From (device, pin) | To (device, pin) | Medium | States | Broken wire / controller stopped | Source |
|---|---|---|---|---|---|---|
| L1 | node A 12 V, 0.25 A fuse, T1 (D37), SR-3, S-CLR1 (bottom, pressed) parallel with S-WAIT contact 1 | node A D28 (S1), K-H pole 1, K-R1 coil | own 4-core 24 AWG W10a; W14; W106 | lit = clear line 1 closed (cart at bottom or at S-WAIT) | open: K-R1 drops, rails dead | LH 4.1 "NODE"; LH 3.1; WC 3 |
| L2 | node A 12 V, T2 (D38), SR-4, S-CLR2 (Z2, closed while **not** pressed) | node A D30 (S2), K-H pole 2, K-R2 coil | own cable W10b; W14 | lit = cart below Z2 | open: K-R2 drops | LH 4.1; LH 1.1 row 4 |
| L3 | K-R1, K-R2 rest contacts | node A D31, D4 | contact | closed = relay at rest | | LH 3.1 |
| L4 | DCC tap 2 behind K-R2 (two 510 ohm) | node A A12 | 22 AWG pair W5 | DCC present = LIVE | dark: not LIVE | LH 3.1, 4.3 W5 |
| L5 | DCC tap 1 ahead of K4a (two 510 ohm and about 32 mA fuse in cupboard) | node A D3 | W4 22 AWG pair | dark = DISTRICT DEAD | | LH 3.1, 4.3 W4 |
| L6 | node A D6 | K-H coil (G2R-2 5 V) via K-KA switched 5 V | | closed only on RELEASE with S1, S2 closed, K-R at rest, no FAULT, at A opening beam clear and arms timer at zero; opens within 20 ms on HOLD, a clear line opening without HOLD, a K-R rest contact closing, opening beam blocked 50 ms, tap dark 250 ms, FAULT, every start; RESET never closes it | frozen node: K-KA drops, D6/D23/D37/D38 lose 5 V: rails dead and CS gone | LH 3.1, 4.1 K-H table |
| L7 | node A D7 | K-KA keep-alive | pulse from main loop only | | stop: outputs off | LH 3.1 |
| L8 | node A D23 (CS photorelay TLP241A) | machine card, "car at its mark" path | W11 4-core 24 AWG, machine 24 V 46 mA | on = can car at spot proven by the node's program | off: no permission | LH 3.1, 4.1 "A", 4.3 W11 |
| L9 | machine card RD path (K-R1 rest and K-R2 rest in series) | K-P chain | W11 | closed = both rail relays at rest (rails dead) | welded K-R: RD stays open, machine locked, also on the way down | LH 4.1; LH 6 |
| L10 | Z1 (closed below the zone, -100 mm) and Z2 contact 2 (-110 mm), in series after RD | K-P chain, then guard, then K-P coil | W40, W108 own 2-core 24 AWG | closed = cart below the stop line | | LH 4.1 "A"; WC 2, 3 |
| L11 | HOME A (held) | K-P chain, parallel path after RD | W42 | held = permit any move with rails dead | program refuses "up" until bottom seen (weak) | LH 4.1 "HOME A" |
| L12 | K-P chain end, K-RUN work contact 3 | K-P coil | | K-P in = motor and brake may have power | | LH 4.1 "[K-P]" |
| L13 | Rev H J7 (fan output) | card K-RUN timer, 1 k to 5 V | W62 24 AWG pair | pulses from the main loop = program alive | pulses stop about 0.1 s, or steady high or low: K-RUN drops, motor and brake off | LH 3.3, 4.1 "ALIVE", 4.3 W62 |
| L14 | optos P1 (RDS), P2 (CSS) on the card | node A A4, A5 | W10a, W10b | low = on | RDS on while LIVE: FAULT; CSS on while CS off: FAULT | LH 3.1, 4.1 |
| L15 | optos P4 (Z1), P5 (Z2) | Rev H IN1 b, IN3 b | W53 | read only while rails dead | | LH 4.1, 3.3 |
| L16 | card opto "stop relay is on" | Rev H J6 | W61 24 AWG pair | run / stop | | LH 3.3, 4.3 W61 |
| L17 | card "feed live" opto at (M) | Rev H IN6 a | W57 | | "feed live" changing more than twice in 0.5 s: FAULT | LH 3.3, 4.1 "FEED" |
| L18 | Rev H J9 (LED2) | card brake transistor | W63 data and 0 V only | | | LH 3.3, 4.3 W63 |
| L19 | Rev H J5 | card, then station bus RS-485 (Pi RS-485 adapter behind a USB isolator; cards 1 to 4 in a line, 120 ohm at both ends) | W29 4 wires; W28 Cat5e one pair and reference | text frames: order number, GO, DONE, AT WAIT, LOADED | bus silent: no GO, train held | LH 3.3, 4.3 W28, W29; WC 9 |
| L20 | beam "opening empty" receiver | node A A6; sender on D46 | W109 | light = low; must be seen blocked then clear with each can | blocked: no RELEASE | LH 3.1; WC 10.1 |
| L21 | tag reader PN532 | node A D18, D19 | W12, 1 m or less | | no tag | LH 3.1, 4.3 W12 |
| L22 | beams 1, 2 (inner blocked, outer clear 0.5 s) | node A D34, D35; 38 kHz on D10 | W12 IDC | | blocked | LH 3.1; LH 5.1 step 5 |
| L23 | BD20 | node A D32; self-test D11 | W13 | occupied / free | self-test fail: occupied | LH 3.1 |
| L24 | HOLD / RELEASE | from the command station over the rails to address 119, three times | DCC accessory address | one direction HOLD, other RELEASE | | LH 5, 7.1 |
| L25 | node A frames | RONALD | CAN, node id 19, Cat5e W9 | LIVE, HELD, MACHINE, DISTRICT DEAD, LOOP DEAD, FAULT/UNKNOWN; frame older than 250 ms = UNKNOWN | CAN cut: full stop | LH 5, 6 |
| L26 | fridge chain: lift third bottom contact, then guard contact 3 | fridge card K-P chain | W22 2-core 24 AWG, fridge's 24 V, 34 mA | closed = cart at bottom and guard closed | open: barrel cannot leave HOME | LH 4.1 "FRIDGE", 4.3 W22; WC 4 |

Rev H inputs proposed for the lift (two switches per input by a resistor ladder: 2.2 k series, 4.7 k across contact a, 10 k across b; volts 0, 0.60, 1.35, 1.81, 2.07, 3.3; UNVERIFIED, test B2): IN1 bottom / Z1 opto; IN2 can on cart / guard; IN3 top / Z2 opto; IN4 S-WAIT / can on train (beam); IN6 feed live / permission (LH 3.3). These differ from the PR #189 firmware allocation (section 4.2).

### 4.6 Decided interlocks and links (host decisions)

| Rule | Decision |
|---|---|
| A Pi-commanded controller may move the elevator, with a hardware STOP that fails safe, the Pi link isolated, the train held until the elevator reports BOTTOM | D-265, confirmed D-294 |
| Nothing on the Pi's GPIO header; Pi connects only by USB; the elevator must stop by itself on a missed heartbeat or USB disconnect and should have a local stop button | D-267 |
| Rev H: STOP no longer passes through the isolator; isolator is ISO7742DWR | D-287 |
| On the layout the Pi connects only through J5 (ISO7742DWR, then a USB-to-serial adapter); whole board on its own 24 V; USB-C bench only; firmware stop before any motor run | D-333; main `docs/SAFETY.md:70-72` |
| Rev H boards may be used as designed behind a separate rated USB isolator (the 0.2 mm gap at U4 accepted on that condition); J5 counts as functional isolation only. Open: socket holes for the driver, reversed back labels, STOP needs firmware | D-695 |
| Fixed USB names, identity check before the first write, a heartbeat each way, the machine's own safe state when the Pi falls silent; FTDI or CP2102N class adapters | D-545 |
| No wireless; radios off on every layout board, Rev H included | D-344 (3); D-553 (1) |
| Track cut-out at the elevator loading spot: a relay in the section feed driven by the cart-at-bottom switch, fail-safe | D-506 |
| DR8 in principle (cart at bottom holds the train off the Pi, method to be evaluated); no station moves after power-up or RESET until the Pi confirms the train state; station debug mode never bypasses hand and pinch protections | D-510 |
| A separate debug mode per station | D-504 |
| An e-stop at every station and a master e-stop; none through the Pi; each station's e-stop removes that station's motor power directly | D-509 |
| Every machine has a passive safe state proven with power removed (brake, self-locking stage or counterweight for the elevator and the fridge barrel) | D-540; timing amended by D-671 (required before connecting to the Pi and before live testing); not waived, elevator needs a brake that holds a full can without power (D-754) |
| The loading lift may wait with a can just below the track before the train arrives; needs one more switch in the train path protection, the brake and a safety check | D-804 |
| The train may leave A as soon as the empty cart is back below the track (one more light beam proves the upper opening empty); subject to the second safety check | D-811 |
| Simulations use a 30 s loading stop; assumption until the lifts are built and timed | D-794 |
| Phase 1: bypass with 2 turnouts at A; the beer train loads on the track beside the fridge | D-739 |
| Barrier arms in Phase 1 (four, two at A); dead track in front of each arm is the barrier | D-758; D-653; D-662 |
| Fridge barrel: detailed design as a Pi-commanded device on the elevator's conditions, plus a thermistor range fault, a compressor minimum off time and a door interlock; D-377 statement of mains and refrigerant before any build | D-437 |
| A Rev H board per machine, each on its own J5 and USB-to-serial adapter; boards may share a powered hub | coordinator's answer, I153 2026-12-21 03:35 (not a D-number) |
| What the boards report and on which link: direction confirmed after the stakeholder meeting | D-756 (5) |

### 4.7 Delivery run gates on main (docs/beer-delivery-runs.md)

| Step | Gate | Source |
|---|---|---|
| Pre-run | elevator `STATE BOTTOM` with heartbeat; fridge not known empty | main `beer-delivery-runs.md:86` |
| Arm | Pi elevator service sends GO; ACK GO and STATE ARMED within 2 s (est.) | :88 |
| Dispense | Pi fridge service (not designed); elevator BEER 1 then STATE UP; 30 s then NOBEER | :89 |
| Can onto train | STATE TOP then LOADED; 10 s then FAULT | :90 |
| Cart clear | DONE and STATE BOTTOM; 15 s after LOADED (est.); the train is never started on LOADED alone | :91 |
| Lost heartbeat | no HB for 3 s (est.): HOLD; the run never sends RESET | :248-250 |
| Fridge stock | `Fridge(commissioned, stock)`; until commissioned: "fridge level unknown", no stock limit | main `beer_orders.py:28-29`, `:112-113`, `:161-175` |

## 5. Sequence

### 5.1 Builder's sequence (PR #189, pi mode), as coded

| Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|
| 0 | at power-up, if both limits on: FAULT | top and bottom limits | elevator board | `main.py:662-663` |
| 1 | if not at bottom, homes down at 50 mm/s, by itself, unless STOP is held | bottom limit; STOP wire | elevator board | `main.py:665-670`, `:552-554` |
| 2 | none; STATE BOTTOM, green | waits for GO | elevator board | `main.py:672-681` |
| 3 | none; STATE ARMED, blue | beer switch held 1 s within 30 s, else NOBEER and back to 2 | elevator board | `main.py:682-687`, `:604-621` |
| 4 | cart up; first trip at 50 mm/s measures the shaft (min 500 mm, max 3500 mm); later 150 mm/s, 25 mm/s for the last 100 mm | top limit; start switch must release within 1.5 s; overrun 50 mm; timeout | elevator board | `main.py:694-696`, `:98-105`, `:564-592`, `:535-542` |
| 5 | none; STATE TOP | sensor 4 on for 300 ms within 10 s, else FAULT; then LOADED | elevator board | `main.py:698-705` |
| 6 | cart down | bottom limit | elevator board | `main.py:710-712` |
| 7 | none | beer switch must be off 0.5 s after arrival, else FAULT; DONE n | elevator board | `main.py:714-721` |
| any | stop | STOP wire low or STOP message: halt, STATE STOPPED, flashing red; restart by RESET (refused while STOP low) or reset button 1 s; restart homes | elevator board | `main.py:346-351`, `:363-395` |

Pi side example in PI_PROTOCOL.md:87-91 sends GO and starts the fridge in the same step, before ARMED (noted by the coordinator, I172 2026-12-23 18:28 item 4).

### 5.2 Loading at A, coordinator's paper design (PROPOSED; D-804 and D-811 decided)

| # | What moves | What is checked | Kind | Device | Source |
|---|---|---|---|---|---|
| 1 | fridge barrel gives a can to the cart | cart at bottom (own contact in the fridge chain); door closed | wired | fridge card | LH 5.1 step 1 |
| 2 | none | "can on cart"; "outlet jammed" off | program | lift board | LH 5.1 step 2 |
| 2a | cart rises to S-WAIT while A is HELD (if the order comes at least 67 s before the car is at its mark) | S-WAIT closed; brake holds 2 s with motor and brake off; "feed off" read: AT WAIT | program; wired: cannot pass Z2 without CS | lift board | LH 5.1 step 2a; WC 4 |
| 3 | rails at A made LIVE | S1 and S2 closed; lift asleep; RELEASE; relays in; tap 2 live; RDS off | wired + node | node A | LH 5.1 step 3 |
| 4 | BEER-01 arrives at Slow, route locked | turnout contacts | wired + program | huts, RONALD | step 4 |
| 5 | | own tag read now; inner beam blocked, outer clear 0.5 s | node | node A | step 5 |
| 6 | speed 0, HOLD: rails dead | K-R1, K-R2 at rest, tap 2 dark within 250 ms | wired | node A | step 6 |
| 7 to 9 | | RDS on, CSS off; train still in place 0.5 s; CS on, CSS on | wired, node | node A, card | steps 7 to 9 |
| 10 | | GO for this order | program | RONALD, station bus | step 10 |
| 11 | cart rises; needs RD all the way and CS above the zone switches | K-P | wired | card | step 11 |
| 12 | can rolls onto the car | beam "can on train" | program, one sensor | lift board | step 12 |
| 12a | CS removed 0.3 s, cart on its brake at the top | K-P drops, feed returns; CS back only if the opening beam was blocked and is clear | program | node A | step 12a |
| 13 | cart down to S-WAIT | Z2 back, S-WAIT, S1 and S2 closed, both seen open after HOLD; opening beam clear; lift asleep | wired; program | node A, lift | step 13 |
| 14 | | CS off, CSS off | node | node A | step 14 |
| 15 | rails LIVE | DONE; speed 0 again; RELEASE; relays in, RDS off, tap 2 live | wired + node | node A | step 15 |
| 16 | train leaves | block and next route free | RONALD | | step 16; D-811 |
| 17 | rails dead again | detector and both beams clear 3 s; K-R1, K-R2 at rest | wired + node | node A | step 17 |
| 18 | cart down to the bottom | bottom switch; "can on cart" off | wired; program | lift | step 18 |

HELD is the rest state of A; its rails are live only from step 3 to step 17 (LH 5.1). Time at A: 20 s, plan with 23 s (estimate); 34 s if the cart goes back to the bottom; 47 s without the waiting place (LH 5.1; WC 1 item 8, item 9). Timeline to the lift (WC 9): CAN to fridge at T minus 80 s; AT WAIT at T minus 49 s; RELEASE at T minus 36 s; GO at T plus 2 s; LOADED at T plus 14 s; AT WAIT at T plus 19 s; train leaves T plus 20 s. Estimates.

### 5.3 Fridge dispense (builder's description)

| Step | What moves | What is checked | Device | Source |
|---|---|---|---|---|
| 1 | barrel re-homed on the HOME switch before each cycle; stepper off at rest | HOME | fridge board | I172 2026-12-20 22:49 |
| 2 | barrel turns 95 degrees back: pocket up, one can drops in | LOAD switch | fridge board | I172 body |
| 3 | barrel turns 95 degrees forward: can rolls out over the ramp, through the outlet door, onto the cart | HOME | fridge board | I172 body; I172 2026-12-20 22:49 |
| 4 | cart does not move until beer-on-cart is on; no next cycle if a can stalls in the outlet | beer-on-cart (elevator); stalled-can sensor not chosen | elevator board, fridge board | I172 2026-12-20 22:49 "Interlock to agree" |
| 5 | cooling loop runs from the box temperature probe; compressor held off 3 to 5 min after each stop and after every board start | thermistor | fridge board | I153 riley316 2026-12-21 03:24; I153 2026-12-21 03:35 |

## 6. Failure cases a source states, and what is not covered

### 6.1 Stated

| Failure | What happens | Source |
|---|---|---|
| Pi off or starting (Rev G with GPIO17 STOP) | STOP low, elevator stops | PI_PROTOCOL.md:21 (superseded by D-267) |
| Rev H J6 open wire, unplugged button, unpowered board | reads STOP (firmware acts) | P160 README:17 |
| ESP32 hung, PWM running | stepping continues; STOP is firmware only; only J2 or the supply stops it | R160 single faults |
| ESP32 resetting | EN high, driver off, cart can drop | R160 single faults (PA-4) |
| 24 V lost | driver off, no holding torque; J5 idles high, the Pi sees silence; on return the firmware homes by itself | R160 single faults (PA-4, PA-5) |
| J5 adapter lost | GP2 idles high; protection is the firmware heartbeat only, not written | R160 single faults; I173 2026-12-27 03:17 |
| Broken limit wire | reads "at limit": motion toward it stops; a limit wire shorted to 0 V reads "not at limit" for ever, not detected | R160 single faults |
| STOP lead shorted wire to wire | reads RUN (single channel) | R160 single faults |
| Shorted driver | F1 blows if the supply can deliver | R160 single faults |
| Driver module fitted reversed | 24 V onto the 3V3 rail through the driver; Zero lost | R160-fault-5 |
| Back-silk legends | reversed; LED polarity, motor direction or dead J5 from a harness made to the legend | R160-fault-2 |
| U2 socket holes 0.8 mm | a 0.64 mm square tail does not fit | R160-fault-3; riley316 I153 2026-12-27 04:25 item 2 |
| J5 and J3 same B4B-XH-A part | a J5 lead fits J3 | D-551; riley316 I153 2026-12-27 04:25 item 4 |
| Any 2-pin lead in J2 | bridges the motor switch or e-stop pole | R160-circuit-6 |
| Can not on train within 10 s | FAULT "beer not on train" | `main.py:702-704` |
| No can within 30 s of GO | NOBEER, back to BOTTOM | `main.py:684-687` |
| Can still on cart after descent | FAULT | `main.py:716-717` |
| Shaft longer than measured + 50 mm | FAULT | `main.py:538-540`, `:104` |
| Start switch still on after 1.5 s | FAULT "wrong-end switch still on" | `main.py:536-537` |
| Power loss with a can on the cart | builder: rare, can lands on foam, no person under it | I173 riley316 2026-12-27 03:17 item 2 |
| Brake does not grip | falls to the foam foot, about 17 J | LH 6 "Lifts" |
| Brake transistor shorted | waiting lift asleep: can stays up; on waking it falls | LH 6; WC 3 |
| Belt breaks | cart falls in the closed shaft; brake does not help; latch keeps lower guard shut | LH 6; WC 4 |
| Welded K-R1 or K-R2 | other relay cuts; RD stays open; machine locked also on the way down; steel pin then | LH 6; WC 8 |
| K-P welded | K-RUN drops when permission ends: motor off, brake on | LH 6 |
| Zone node frozen or 12 V lost | rails dead and CS off; machine stops | LH 6 |
| RONALD or the Pi stops | command station stops the trains (D-441); machine finishes or stops in its own lock | LH 6; WC 8 ("never starts a new trip"; the 10 min limit does not run) |
| Can stuck half way | opening beam: CS does not return, no RELEASE | LH 6 |
| Barrel back-drive | return stroke worst case 0.92 N.m (no friction) against 0.59 N.m holding; about 0.4 with friction; steps lost, switches re-reference | I172 body; I172 2026-12-20 22:49 |
| Outlet flap sticks | could stop a can under it | I172 2026-12-20 21:53 |
| Thermistor shorted or pinched | reads 0 V, taken as very hot: compressor runs without stopping; open reads very cold | I172 2026-12-21 07:22 item 1 |
| Fridge relay box | must be off when trigger unpowered or low, so a reset or broken wire leaves the compressor off | I153 2026-12-21 03:35 |
| Condensation | DHT22 often does not recover; SHT3x/SHT4x have heaters | main `fridge-research.md:64-65` |

### 6.2 Not covered (stated as open by a source)

1. A hand in the upper opening of the shaft: "not solved"; no unattended running at A before (a) a fixed hood is drawn (WC 4.1; LH 5.5, 6).
2. A train derailing beside the lift: a car or can could fall into the shaft opening (WC 6).
3. A can lost between A and B is noticed only at B (LH section 12 Part C).
4. HOME A held while the program orders "up": wires allow it with rails dead; program only (LH 6, "weak").
5. One shorted diode at K-RUN found only by a meter every six months (LH 6).
6. Loco keep-alive run-on: roster rule only (LH 6).
7. "Stay dead" after a stop rests on the node program until a wired latch is drawn (LH 4.1, question 18; test B24).
8. Foot shock: 14 mm gap gives about 150 g; no room today for the 50 mm foot (WC 4).
9. The foam stop at the top and a train on the second track overlap on paper if that track lies on that side (WC 6; LH 4.4; test B15).
10. Rev H has no output for a 24 V brake; LED2 is claimed by the FLOW panel and the brake (FC item 6; FC line 76). LH resolves it on paper by a card transistor on J9 and the panel on its own converter.

## 7. Conflicts between sources

| # | Topic | Source A | Source B | Newer |
|---|---|---|---|---|
| C1 | Elevator controller | main: placeholder ESP32 MicroPython, 3 levels by time, pins 25/26/27/32/33 (`elevator_controller.ino`); inventory: limits and e-stop on Mega A10 to A12 (`inventory.toml:1710-1747`); `kitt-system.toml` "Planned on the Mega" | PR #189 builder's code for Rev G (ESP32-S3-Zero, GP pins); PR #160 Rev H; D-265, D-333 | PR #189 / #160 and D-333 (2026-12-20); main files 2026-12-25 or older. README of P189 says the main draft is separate (`README.md:5`) |
| C2 | E-stop polarity | main `elevator_controller.ino:212`: LOW = emergency stop active | main `inventory.toml:1743` (D-265): NC contact, closed reads LOW = run, open reads HIGH = STOP | inventory note follows D-265 (2026-12-20) |
| C3 | Pi link | P189 PI_PROTOCOL.md:3-21: J5 wired to Pi header pins 6, 8, 10, 11, STOP on GPIO17 | D-267 (nothing on the Pi header), D-333 (J5 through ISO7742DWR and a USB-to-serial adapter); P160 README:34-41 | D-267, D-333 |
| C4 | Train release | P189 PI_PROTOCOL.md:36: on LOADED "Restart the train" | D-265, D-294; main `beer-delivery-runs.md:35`, `:244-246`: held until STATE BOTTOM | D-265, D-294 |
| C5 | Train release at A | D-265, D-294, beer-delivery-runs: held until the elevator reports BOTTOM | D-811: train may leave as soon as the empty cart is back below the track (S-WAIT), subject to the second safety check; WC 10.1 "Until they are met, the train waits for the bottom switch" (LH 5.5) | D-811 (2026-12-25 21:38 UTC) |
| C6 | Brake on the elevator | D-540, D-754: brake required, not waived | riley316: built without a brake, foam pads, accepts the risk; asks again for a waiver (I173 2026-12-25 05:20, 2026-12-27 03:17, 04:06) | D-754 (2026-12-25 08:14 UTC) is the decision; riley316's 2026-12-27 requests are newer but are requests, not decisions |
| C7 | Rev H USB-C role | P160 README:15 and board.py:6-7: "Its USB-C port is the link to the Pi" | P160 README:36-37: J5 only on the layout; USB-C never to the Pi (D-333) | README:36-37 (2026-12-20, a6d956c); R160-circuit-4 |
| C8 | STOP input pull | P189 `main.py:135`: internal pull-up on GP44 | P160 board.py:206: 4.7 k pull-down (open = low = STOP) | P160 (Rev H) |
| C9 | Rev H regulator | I153 body (2026-12-19): Pololu D36V28F5 | P160 BOM row 16: TI LMR51430; the D36V28Fx footprint file is unused (R160-circuit-8) | P160 |
| C10 | Rev H size | I153 body: 124 x 68 mm, then 92 x 40 mm | P160 README:11: 100 x 40 mm | P160 |
| C11 | Rev H order quantity | D-287: 5 boards | D-530: 10 boards; riley316 2026-12-27: ten on order | D-530 |
| C12 | Rev H inputs | P160: 6 inputs, IN5 not connected as made (5 usable); FC item 3, B-20: elevator needs 8, "not possible" | LH 3.3: two switches per input by a resistor ladder, 10 used; UNVERIFIED (B2); fallback a second Rev H | LH (2026-12-26) is newer, proposed only |
| C13 | Lift input allocation | P189 `main.py:37-41`: IN1 bottom, IN2 beer on cart, IN3 top, IN4 beer on train, IN6 reset | LH 3.3: IN1 bottom/Z1, IN2 can on cart/guard, IN3 top/Z2, IN4 S-WAIT/can on train, IN6 feed live/permission | LH, proposed |
| C14 | Pi link topology | D-333, D-695, I153 2026-12-21 03:35: each Rev H J5 to its own USB-to-serial adapter, hub allowed, rated USB isolator | LH 3.3, 4.3 W28: J5 to the card, cards on one RS-485 station bus to a Pi adapter behind a USB isolator; D-702 (2) Cat5e station bus, Rev H joining "not checked"; D-756 (5): link direction confirmed after the meeting | D-756 (2026-12-25) leaves it open |
| C15 | Rail relay type | LH 2: K-R1, K-R2 G7SA-2A2B 12 V 30 mA | AC 1.5: G7SA-3A3B 12 V 41.7 mA (barrier arms); hardware-check G-02 | AC (with D-758 arms decided) |
| C16 | Track cut-out method | D-506: one relay driven by the cart-at-bottom switch | LH: two relays K-R1, K-R2, two clear switches (S-CLR1 or S-WAIT; S-CLR2), plus the node's K-H; LH 10 says D-506 changes | D-506 is the decision; LH is a proposal |
| C17 | Fridge controller and cooling | main: ESP32 with Peltier (`fridge_controller.ino`); inventory: Mega D47/D48 | Rev H board 2 (I153 2026-12-21); D-377 donor compressor loop; later a whole small fridge on top (I173 2026-12-22 item 8) | the later plan, not chosen; fridge parked (I172 2026-12-27) |
| C18 | Fridge dispenser | main research and firmware: servo | I172: NEMA 17 barrel, direct drive | I172 (2026-12-20) |
| C19 | Fridge gap | I172 2026-12-20 21:53: about 300 mm | I173 riley316 2026-12-23 item 1: about 248 mm; FC: box fits turned with 2 mm to spare; riley316 2026-12-27: gap not measured, box sized to the measured gap | 2026-12-27 |
| C20 | Fridge capacity | I172 body: 3-can tester | I172 2026-12-20: 24 cans; main research q2 asks the owner | 2026-12-20, not decided |
| C21 | Cart at bottom to the fridge | coordinator I172 2026-12-23 item 4: fridge board has no free input (BC-305); needs a mechanical stop or a freed input | LH 4.1 "FRIDGE": cart-at-bottom contact wired into the fridge's K-P chain (no input needed); opto copy | LH (2026-12-26), proposed |
| C22 | Name "track lift" | LH, WC: "track lift" = loading lift at A | D-524: no track lift on the full layout; D-719: tag ELEV-LOAD-01; main `equipment-tags.md:58` LIFT- = track lift | D-719 |
| C23 | Rail height | D-523: about 2.30 m | riley316: models at 2400, rough note 2642 (I173 2026-12-27 04:26); WC 2: cart bottom about -2,210 mm from the rail | not measured |
| C24 | Reader and spot proof at A | D-741: reader "on the lift's own small controller" | D-746 proposal and LH q9: on a zone node (Rev H has no input or serial port for it) | D-746 (proposal, 2026-12-25 06:15) |
| C25 | Fridge temperature target | main `fridge_controller.ino:26`: 3.0 C | main research q5 asks the owner | not decided |

## 8. Not known, and who finds out

| # | Item | Who |
|---|---|---|
| N1 | Elevator motor type, current setting, coil data | lift designer (riley316) |
| N2 | Elevator total height, shaft travel as built, top box size | lift designer; site rail height by the coordinator with the host (D-644 measurements are the host's) |
| N3 | Brake: part, ratings, mounting, which output drives it | lift designer to propose; host to accept (D-754, I173 2026-12-27 04:06 asks the host to propose) |
| N4 | Elevator 24 V supply model and rating; fridge 24 V supply | lift designer; host approves purchase |
| N5 | Rev H firmware for the elevator (heartbeat, latch, no motion at power-up, pin table, WDT) | lift designer ("not started", I173 2026-12-27 03:17) |
| N6 | Heartbeat timeout figure | lift designer proposes, host approves (D-333; I153 2026-12-23 item 2) |
| N7 | Whether PCBWay production of the ten boards has started; delivery date | lift designer |
| N8 | U2 socket tail size against 0.8 mm holes; PCBWay finished hole size | lift designer (caliper) |
| N9 | Station stop button part and contact blocks (minimum load at 3.1 V 0.66 mA on J6) | coordinator (stop design is the host's, done on paper by the coordinator, D-756) |
| N10 | Safety relay SR type, K-V, loop supply, 100 uF and clamp, soft charge parts | coordinator |
| N11 | Limit, zone and S-WAIT switch types; one-plunger multi-contact switch; low-current rating at 0.3 mA | lift designer with coordinator |
| N12 | Whether the two-switch ladder works on the Rev H inputs (B2) | lift designer, bench |
| N13 | Room for the Z1, Z2 cams (140 and 150 mm) and slots in the base; room for a 50 mm foot | lift designer |
| N14 | Hood over the upper opening (hand protection) | lift designer; host decides |
| N15 | Measured run-on of each loco into a dead section; keep-alive capacitors | coordinator, bench (B16) |
| N16 | Whether anything at A reaches over the main beside A (61 mm centres) | coordinator, scale drawing then tape (B15) |
| N17 | Station link: J5 per board to the Pi, or RS-485 station bus | host (D-756 (5)) |
| N18 | Fridge cooling unit model, refrigerant, mains connection (D-377 statement) | lift designer (fridge) |
| N19 | Fridge barrel hold (D-540): brake, self-locking stage or counterweight | lift designer (fridge) |
| N20 | Sensor for a stalled can in the outlet | lift designer (fridge) |
| N21 | Fridge capacity, can size (355 or 473 mL), target temperature, restock confirmation | host (main `fridge-research.md` section 7) |
| N22 | Fridge relay box model and its trigger behaviour | lift designer (fridge) |
| N23 | Fridge thermistor input pin and filter values | lift designer (fridge) |
| N24 | Measured gap behind the elevator; which way the fridge box faces | coordinator with lift designer, joint measurement after the stakeholder meeting (I172 2026-12-27) |
| N25 | Fridge stock sensor type and count | host and lift designer (main `inventory.toml:1684-1694`) |
| N26 | Equipment tags (NODE-) for the elevator and fridge boards | coordinator; tag rule D-225 |
| N27 | Track trip current at A (2.0 or 3.0 A) and measured contact resistance | host decision (D-822); coordinator bench B1 |
| N28 | Fridge 120 V receptacle (own circuit, GFCI) installed | host (D-542 keeps it out of fit-out scope for now) |
| N29 | Time the fridge takes to deliver a can (10 s used is a guess) | lift designer, bench (WC 9) |
| N30 | Loaded car height and outline (80 mm or 137 mm) | host (D-644) |

## 9. Proposed connection diagrams (plain text)

Line codes: `==P==` power, `--L--` logic, `##T##` track (DCC). [ ] = device. Status words as above.

### 9.1 Page E1: Rev H board (PR #160, DESIGNED, 10 on order)

```
                 24 V supply (own, not chosen)
                      ==P== J1 (MKDS 1,5)
                            |
                     F1 3 A slow -> D1 SS54 -> VIN ==P==+==P== U1 LMR51430 -> +5V ==P== D2 -> JP1 -> [ESP32-S3-Zero 5V]
                                                        |                         ==P== J7 fan (Q1 low side, GP9 via JP3)
                                                        |                         ==P== J8 LED1, J9 LED2 (U3 buffer)
                                                        |
                                    J2 "MOTOR SW" (external loop: stop contacts) ==P== VM ==P== C1 470 uF, [TMC2209 U2] ==P== J3 -> [stepper]
 [ESP32-S3-Zero]
   GP4 EN, GP5 DIR, GP6 STEP, GP43 UART(1 k) --L--> [TMC2209]
   GP44 <--L-- R7 1 k <-- J6 STOP (3V3 via 330 R, 4.7 k pull-down; closed = run)
   GP13 IN1 J21, GP12 IN2 J22, GP11 IN3 J23, GP10 IN4 J24 (+VSENS), GP8 IN6 J26 <--L-- switches (10 k pull-up, 4.7 k, 100 nF)
   GP9 --L--> Q1 fan (JP3 1-2), IN5 J25 not connected
   GP7 --L--> U3 --> J8 data;   GP3 --L--> U3 --> J9 data
   GP1 TX --L--> U4 ISO7742DWR --> J5.3 TXO
   GP2 RX <--L-- U4 <-- J5.4 RXI          J5.1 VISO, J5.2 GND_ISO from the adapter (isolated side)
   USB-C: bench programming only (D-333)
 J5 --L--> [USB-to-serial adapter, FTDI or CP2102N class] --L--> [rated USB isolator] --L--> [Pi USB]  (D-333, D-545, D-695)
```

### 9.2 Page E2: ELEV-LOAD-01 power and stop (PROPOSED wiring around a DESIGNED board)

```
 120 V (GFCI group G3, proposed) ==P==> [24 V supply, Class 2, floating, 3.5 to 4.2 A]
     ==P== 4 A fuse ==P== K-S1 ==P== K-S2 (master stop SR-M) ==P== W17 16 AWG 4 to 8 m ==P== [terminal block at A]
         ==P== W18 16 AWG ==P== Rev H J1
         ==P== W18 20 AWG, 1 A fuses ==P== [machine card]
 Rev H J2.1 ==P== SR-1 ==P== K-P ==P== K-RUN ==P== 3 A diode ==P== 22 ohm (bypassed after 0.1 s) ==P== Rev H J2.2   (W19 22 AWG)
 card 24 V ==P== 1 A ==P== SR-2 ==P== K-P ==P== K-RUN ==P== [brake coil] ==P== transistor <--L-- Rev H J9 (W20, W63)
 [ES1, 4 NC] --L-- 2 channels --> [SR, station safety relay]  ; RESET A --> SR (reset path through K-RUN rest contact)
 Rev H J7 pulses --L--> [K-RUN timer]   ; card opto "stop relay on" --L--> Rev H J6
 Rev H J3 ==P== W21 22 AWG x 4 ==P== [stepper];   Rev H J8 --L-- [202 WS2812] ;  [FLOW panel] <==P== own 24/5 V converter (W39, 1 A)
 Stop removes: motor feed (SR-1, J2), brake feed (SR-2), clear lines (SR-3, SR-4: rails at A dead).  Master stop removes the 24 V at the supply output.
```

### 9.3 Page E3: rails at A and the lift lock (PROPOSED; D-506, D-804, D-811 decided in principle)

```
 [command station / booster] ##T## W1 16 AWG ##T## K4a ##T## K4b (hatches) ##T## W2 14 AWG loop bus 10 m ##T## W3 16 AWG
     ##T## K-R1 (12 V coil) ##T## K-R2 (12 V coil) ##T## tap 2 ##T## [BD20] ##T## feeders 20 AWG ##T## [dead section A, both rails cut]
 [zone node A, Mega, id 19, addr 119] (12 V GST40A12, W6 18 AWG, 2 A)
     12 V, 0.25 A --L-- T1 (D37) -- SR-3 -- S-CLR1 (bottom) || S-WAIT c1 --(S1 -> D28)-- K-H p1 -- K-R1 coil
     12 V         --L-- T2 (D38) -- SR-4 -- S-CLR2 (Z2, closed below)  --(S2 -> D30)-- K-H p2 -- K-R2 coil
     D6 -> K-H ; D7 -> K-KA ; D3 <- tap 1 ; A12 <- tap 2 ; D31, D4 <- K-R rest ; D23 -> CS photorelay
     D18/D19 <- PN532 ; D34/D35 <- beams 1, 2 ; A6 <- beam "opening empty" ; D32 <- BD20 ; A4, A5 <- RDS, CSS
     CAN (Cat5e W9) --L-- [RONALD]
 machine card at A, lift's 24 V:
     24 V -- RD (K-R1 rest, K-R2 rest) -+- Z1 -- Z2 c2 -- D -+- guard -- [K-P coil via K-RUN work 3]
                                        +- CS ------------ D -+
                                        +- HOME A (held) -- D -+
     RD and CS taps -> optos P1 (RDS), P2 (CSS) --L--> node A ; Z1, Z2 -> P4, P5 --L--> Rev H IN1 b, IN3 b
 fridge card: 24 V -+- barrel HOME -------------------------------- D -+- door -- [fridge K-P]
                    +- lift bottom contact 3 -- lift guard contact 3 -- D -+          (W22)
```

### 9.4 Page E4: COLD-01 fridge (DESIGNED concept, parked)

```
 120 V own circuit, GFCI ==P==> [plug-in relay box, not chosen] ==P==> [compressor or whole small fridge, not chosen]
                                     ^ trigger 5 V through 330 ohm --L-- Rev H J8 (fridge board)   (box off when trigger dark: required)
 [24 V supply, group a of master stop] ==P== 4 A ==P== Rev H J1 (board no. 2)
 Rev H J3 ==P== [NEMA 17 barrel motor, 0.59 N.m] -- shaft extension -- [barrel 76 x 144 mm]
 Rev H J2 loop ==P== SR-1 -- K-P (chain: HOME or lift-at-bottom-and-guard-closed; then door) -- K-RUN
 brake (proposed, not chosen) <==P== card, J9 transistor
 Rev H inputs (LH 3.3): IN1 HOME / LOAD ; IN2 door / can waiting ; IN3 outlet jammed / cart at bottom (opto) ;
                        IN4 HOME copy (opto) / feed live ; IN6 thermistor alone
 Rev H J7 ==P== [5 V fan in the cold box] (GP9)
 Rev H J5 --L--> card --L--> station link (open, D-756)
 [ES1] --L--> fridge SR (W25)
 Outlet door (gravity, can-pushed) -> ramp 5 degrees -> [elevator cart at the bottom] -> beer-on-cart switch (elevator board IN2)
```
