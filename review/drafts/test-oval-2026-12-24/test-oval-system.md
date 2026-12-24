> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# KITT test oval: the system definition

Written 2026-12-23 (Vancouver; 2026-12-24 UTC) for Ron, in answer to D-683 and D-685. Paper check only. Nothing was bought, built, wired, flashed, powered, posted or edited in a repository (D-215 as amended by D-451).

**Answer to D-683 in four sentences.** The parts and decisions as they stand today do NOT work together as one system: the five area checks found 44 places where something decided or listed cannot work (11 + 9 + 10 + 7 + 7), and putting the five side by side showed more, for example that two of the areas' own fixes exclude each other (section 11). This document defines one system that does work together on paper, using every part already bought. It needs 12 decisions or records from the owner (section 12), none of which reverses a safety decision, and it rests on 38 facts that nobody could read or measure before the command stations arrive (section 13), each with the bench test that settles it. It is not proof: 7 of the 15 programs it needs are not written, 7 more must change, and no test with power is possible before January.

**How to read it.** A figure followed by a key in square brackets was read from the source that key names (table at the end). (E) marks a length or position estimated from the 4 ft x 8 ft plan; measure before cutting. UNVERIFIED marks a figure nobody read from the maker or measured; section 13 gives its test. Where two area files disagreed, the last part of section 11 says how it was settled.

Basis: KITT-main at 53ca07c; decisions.md to D-687 (latest row wins); the five fact files oval-A-track.md, oval-B-node.md, oval-C-pi.md, oval-D-logic.md, oval-E-build.md in this folder, each read in full; decisions D-203, D-204, D-242, D-249, D-264, D-320, D-323, D-327, D-378, D-387, D-395, D-396, D-397, D-400, D-401, D-405, D-409, D-410, D-412, D-436, D-440, D-441, D-451, D-456, D-539, D-541, D-545, D-553, D-555, D-566, D-567, D-574, D-579, D-581, D-584, D-585, D-587, D-589, D-626, D-630, D-633, D-635, D-660, D-670, D-685, D-686, D-687 re-read at the source for this document.

---

## 1. What it is and what it does

### 1.1 What it is

An HO oval on a 1.22 m x 2.44 m table: two curve blocks, two straights each with a main and a bypass, four Peco Electrofrog turnouts, a separate 1 ft programming track. Six detected blocks B1 to B6, turnouts T1 to T4 [README].

| Layer | What is in it |
|---|---|
| Track power | Two DCC-EX EX-CSB1 boards, each on its own 15 V 5 A supply. The command station feeds district CS-MAIN (both curves, all four turnouts) and CS-PROG (programming track). The booster, fed by RailSync from CS-MAIN, feeds district A1 (north straight) and A2 (south straight). This is D-440's three districts plus a programming track |
| Stop | One TRACK POWER STOP on the mains side of the two 15 V supplies only |
| Turnout nodes | Four Arduino Mega 2560 boxes, MEGA-NODE-TC-01 to -04, one beside each turnout (D-387, D-408, D-456). Each moves one servo, proves the points with two contacts, switches the frog through two relays, checks three IR beams, reads three RFID readers and up to two block detectors, shows the signal lamps, and proves two districts live from the rails |
| Reporting | The nodes report on an isolated CAN bus. A listen-only USB adapter gives the Pi those reports (D-400) |
| Supervisor | One Raspberry Pi 5. It talks to the command station over USB through an isolator, to hut 0 through a second isolator and to the CAN adapter through a third. It never powers or grounds anything on the layout |
| Hut 0 | The existing Mega. On the oval it shows the three track-power lamps only |

Not part of the test oval system defined here: BOS-1, the EPICAC lights, the Pi temperature bar, street lamps, zone arms, the old Grove reader (removed, D-341), any wireless throttle, the full-size layout.

### 1.2 What it does, when built and programmed as written

1. Track power comes on only on a person's command at the Pi. Both boards start with every output off.
2. A turnout is thrown only by a DCC accessory packet from EX-RAIL on the command station (D-228), only when its IR beams are clear (D-204), and a train moves through it only after the node's two contacts prove the points and that proof has reached EX-RAIL as a fresh "lined" latch (D-249, D-587).
3. A block counts clear only on a fresh report from its detector through its node; a dead district, a silent node, an unlined turnout or a stopped Pi makes its blocks occupied (D-395, D-567 JQ-5, D-587).
4. A signal shows a proceed aspect only when EX-RAIL sends it fresh and the node's own checks agree, including that the district the signal leads into is live. Trains and hand driving follow the signals (D-626); hand driving is from the Pi's Throttle only, speed capped (D-635).
5. Any trip, any lost district, a stopped Pi or the TRACK POWER STOP ends with every loco at speed 0 and every district off, and power returns only on a person's command (D-441, D-670).
6. RFID reads identify a loco and its direction at each block end (D-409).

### 1.3 What it cannot do yet, stated plainly

- No lap of the oval until the B5/B6 shorts are fixed and recorded (D-323). Until then the A2 plug stays out and the south straight is dead.
- Nothing in items 2 to 6 runs from main today. Section 7 lists 7 programs to write and 7 to change.
- Three blocks have no detector: 3 BD20 are in hand for 6 blocks.
- The Megas, most node parts, the Pi, the CAN adapter and several supplies and leads are not ordered (section 3).

---

## 2. Block and node map

### 2.1 Plan (not to scale; north at the top; operator at the south edge)

```
            T1 [TC-01]  ====== B3 north main ======  T2 [TC-02]
          /            \----- B4 north bypass ----/            \
        /                    (district A1)                       \
   B1 west curve                                             B2 east curve
   (CS-MAIN)            [ programming track, CS-PROG ]        (CS-MAIN)
        \                    (district A2)                       /
          \            /----- B6 south bypass ----\            /
            T4 [TC-04]  ====== B5 south main ======  T3 [TC-03]

   Control panel under the table centre: command station, booster, terminal
   strips TS-MAIN, TS-A1, TS-A2, TS-PROG, three isolators, Pi, CAN adapter, hut 0.
```

Gaps: both rails cut at each end of B3, B4, B5 and B6, just past each frog on the straight side: 8 locations, 16 insulated joiners [README; installation.md]. Under this district plan every one of the 8 locations is also a boundary between CS-MAIN and a booster district. B1 never touches B2; A1 never touches A2. The oval has no reversing section, so no auto-reverser, and the firmware's AUTO track modes are never used [A 4.5].

Rail colours: red = inner rail, black = outer rail, on every block including the bypasses [installation.md]. With three districts this is also the phase rule.

### 2.2 Blocks

| Block | Track | Length (E) | District | Board and output | Feeder point (E) | BD20 read by | BD20 in hand |
|---|---|---|---|---|---|---|---|
| B1 | West curve with T1, T4 | 2.2 m | CS-MAIN | Command station J101 (track A) | West end of the table centre line | TC-01 D32 | yes |
| B2 | East curve with T2, T3 | 2.2 m | CS-MAIN | Command station J101 | East end of the centre line | TC-02 D32 | yes |
| B3 | North main | 0.5 m isolated | A1 | Booster J101 (track A) | Mid-straight | TC-01 D33 | yes |
| B4 | North bypass | 0.5 m isolated | A1 | Booster J101 | Mid-straight | TC-02 D33 | to buy |
| B5 | South main | 0.5 m isolated | A2 | Booster J103 (track B) | Mid-straight | TC-03 D32 | to buy |
| B6 | South bypass | 0.5 m isolated | A2 | Booster J103 | Mid-straight | TC-04 D32 | to buy |
| PROG | 1 ft, table centre | 0.3 m | CS-PROG | Command station J103 (track B) | one pair | none | n/a |

A1 = north straight and A2 = south straight is this document's choice (main says "needed and not decided"): one short bus per straight, each booster district lies beside two nodes that can prove it, and D-323 is enforced by leaving one plug out.

### 2.3 Turnouts and nodes

| Turnout | Peco (to confirm under each turnout) | Closed | Thrown | Node | Node id | 12 V supply | DCC accessory address | Tap 1 (commands) | Tap 2 (far district proof) |
|---|---|---|---|---|---|---|---|---|---|
| T1 north-west | SL-E88 right | north main | north bypass | MEGA-NODE-TC-01 | 1 | PSU-A | 101 (board 26 port 0) | CS-MAIN west arm | A1 bus, west end |
| T2 north-east | SL-E89 left | north main | north bypass | MEGA-NODE-TC-02 | 2 | PSU-B | 102 (26, 1) | CS-MAIN east arm | A1 bus, east end |
| T3 south-east | SL-E88 right | south main | south bypass | MEGA-NODE-TC-03 | 3 | PSU-B | 103 (26, 2) | CS-MAIN east arm | A2 bus, east end |
| T4 south-west | SL-E89 left | south main | south bypass | MEGA-NODE-TC-04 | 4 | PSU-A | 104 (26, 3) | CS-MAIN west arm | A2 bus, west end |

Each district therefore has at least two independent proofs: CS-MAIN four, A1 two (TC-01, TC-02), A2 two (TC-03, TC-04).

### 2.4 Readers (12 on 12 serial ports; 15 ordered, 3 spare) and signals

| Node | Serial1 (D18/D19) | Serial2 (D16/D17) | Serial3 (D14/D15) | Signal F (facing, curve side) | Signal M (main leg) | Signal S (bypass leg) |
|---|---|---|---|---|---|---|
| TC-01 | RFID-B1-01, curve, T1 end | RFID-B3-01, west end | RFID-B4-01, west end | address 11 | 12 | 13 |
| TC-02 | RFID-B2-01, curve, T2 end | RFID-B3-02, east end | RFID-B4-02, east end | 21 | 22 | 23 |
| TC-03 | RFID-B2-02, curve, T3 end | RFID-B5-02, east end | RFID-B6-02, east end | 31 | 32 | 33 |
| TC-04 | RFID-B1-02, curve, T4 end | RFID-B5-01, west end | RFID-B6-01, west end | 41 | 42 | 43 |

Reader positions (E, from a 500 mm isolated section, to be measured): main readers 25 mm and 475 mm from the west gap, bypass readers 175 mm and 325 mm, so no two readers are closer than 150 mm; curve readers on the curve, 150 mm or more beyond the turnout toe [E 6]. There is no margin: if the measured section is shorter than 500 mm the 150 mm rule cannot be kept on the straights.

Signal F at every turnout leads from CS-MAIN into a booster district. That is why each node has tap 2 (section 12, Q2).

---

## 3. Parts list

State: IN HAND, ORDERED, APPROVED (decided, no order recorded), TO BUY (needed, no approval recorded), TO SELECT (no part can be named from a datasheet that was read). Quantities are for the oval only.

### 3.1 Track power and stop

| # | Part | Qty | Exact part | State | Note |
|---|---|---|---|---|---|
| 1 | Command station and booster | 2 | DCC-EX EX-CSB1, kit csb1-cp: board, OLED, mounting plate, pack D (4 wood screws), pack E (2 green track plugs, 1 black RailSync plug, puller, screwdriver) [SELL-1] | ORDERED, due 2027-01-04 to 2027-01-12; $407.38 CAD for two (D-687) | Same hardware; "booster version" is a firmware configuration only [SELL-1, SELL-2]. Which box is which: UNVERIFIED (U-1) |
| 2 | 15 V 5 A supply | 2 | In the kit; maker, model, mark, earthing unknown | ORDERED | U-2. Leads are never cut |
| 3 | TRACK POWER STOP | 1 | POWERTEC 71755 magnetic paddle switch, 120 V 9 A, corded plug and socket, both conductors switched; $35.99 USD before tax [PT] | TO BUY | Canadian mark and "stays off" behaviour UNVERIFIED (U-9) |
| 4 | Switched bar | 1 | 2 or more outlets, 15 A, Canadian mark | TO BUY | Only the two 15 V supplies plug into it |
| 5 | Always-on bar | 1 | 6 or more outlets, 15 A, own breaker, Canadian mark | TO BUY | D-242 |
| 6 | Terminal strips TS-MAIN, TS-A1, TS-A2, TS-PROG | 4 | Screw barrier strip, 4-way, 10 A or more, takes 16 AWG | TO BUY | |
| 7 | RailSync resistor | 1 + 1 spare | 1.8 kohm 0.5 W metal film | TO BUY | Section 4.6 |
| 8 | Bus wire | about 12 m of pair | 16 AWG stranded, red and black | TO BUY | The track plugs take 16 to 28 AWG [DX-C]; 14 AWG does not fit |
| 9 | Feeder and frog wire | | 20 AWG feeders (D-566; cable rating to be read when bought); 18 AWG frog wire; 22 AWG twisted pair for taps and RailSync | TO BUY | |
| 10 | BD20 block detector | 6 | NCE BD20 | 3 IN HAND, 3 TO BUY after the D-378 bench check | |
| 11 | Insulated joiners | 16 + spares | Code 100 | in hand or to buy: not recorded | 8 locations x 2 rails. (Area E's "32" counted gaps twice) |
| 12 | Closure rail bonds | 8 | 24 AWG flexible | TO BUY | D-567 JQ-7 |

### 3.2 Pi side

| # | Part | Qty | Exact part | State | Note |
|---|---|---|---|---|---|
| 13 | Raspberry Pi 5 16 GB, M.2 HAT+ | 1 | CanaKit PI5-16GB, RSP-M2HAT | APPROVED (D-401); order not recorded | SSD and cooler reused only after H6 |
| 14 | Pi supply | 1 | Raspberry Pi 27 W USB-C, 5.1 V 5.0 A [RPI-PSU] | APPROVED "unless the old supply passes H6" | Required, not optional (section 4.4) |
| 15 | USB isolator | 3 used, 1 spare | Adafruit 2107 | ORDERED (D-686) | Switch on each set to FULL speed |
| 16 | Pi to isolator lead | 3 used | USB-A to Micro-B, about 1 m | ORDERED (4) | |
| 17 | Isolator to command station lead | 1 | USB-A plug to USB-C plug, USB 2.0, 0.5 m or less, **5 V (VBUS) conductor open**; made from a USB-A breakout and a USB-C breakout with the 5 V link left out, labelled "CS ONLY, NO 5 V" | TO BUY and make | Closes D-686's open point (Q8) |
| 18 | Isolator to hut 0 lead | 1 | USB-A to USB-B, 1 m, new | TO BUY | The old lead carried the fault |
| 19 | CAN adapter | 1 | DSD TECH SH-C30G with its USB-A to USB-B lead | APPROVED (D-400); not ordered | Current behind the isolator UNVERIFIED (U-17) |
| 20 | RJ45 screw breakout | 1 | RJ45 socket to screw terminals | TO BUY | At the adapter |
| 21 | Keyboard | 1 | Wired USB keyboard with built-in touchpad | TO BUY | One device, so the Pi's four sockets are enough and no hub is needed |
| 22 | Micro-HDMI to HDMI cable; display | 1 | | cable TO BUY; display IN HAND (H6 not done) | |
| 23 | Hut 0 Mega and sensor shield v1.3 | 1 | Arduino Mega 2560 (genuine) | IN HAND; pin test passed 2026-12-16 | H6 applies before power |
| 24 | Hut 0 supply | 1 | Regulated 9 V DC, 1 A, two-prong, Canadian mark, 5.5 x 2.1 mm centre positive | TO BUY (Q-132) | Section 4.5 |

### 3.3 Each turnout node (x4)

| # | Part | Per node | Oval | Exact part | State |
|---|---|---|---|---|---|
| 25 | Controller | 1 | 4 | Keyestudio KS0002 Mega 2560 R3 | APPROVED, not ordered |
| 26 | Shield | 1 | 4 | Keyestudio KS0006; power jumper removed, blue terminal empty | APPROVED, not ordered |
| 27 | Servo | 1 | 4 | Adeept AD002 | IN HAND (8) |
| 28 | Point contacts | 2 | 8 | The change-over microswitches in hand, "5 A 250 V" | IN HAND (16); gate test in section 10 step 3 |
| 29 | Frog relays K-RT, K-FE | 2 | 8 | Omron G2R-1-E DC5 | APPROVED (10 on the order list) |
| 30 | Keep-alive relay K-KA, servo relay K-SV | 2 | 8 | Omron G2R-2 DC5 | TO BUY |
| 31 | Relay sockets | 4 | 16 | To match G2R | TO SELECT |
| 32 | 5 V regulators | 3 | 12 | Murata OKI-78SR-5/1.5-W36-C | 5 APPROVED; 7 more for the oval (10 more for five sets, $85.20 CAD at the 2026-12-20 list price, not re-read) |
| 33 | Keep-alive timer and undervoltage cut-off | 1 + 1 | 4 + 4 | Retriggerable monostable, about 100 ms; reset supervisor tripping between 4.4 V and 4.6 V | TO SELECT (U-27) |
| 34 | Small MOSFET | 8 | 32 | 2N7000 | on the order list (30 for five sets; 40 needed) |
| 35 | DCC taps | 2 | 8 | Each: 6N137, 2 x 510 ohm 0.5 W, 1N4148, 1 kohm pull-up, 0.1 uF | TO BUY |
| 36 | IR beams | 3 | 12 | Vishay TSSP4038 receiver, TSAL6200 emitter, 180 ohm | emitters APPROVED; receivers TO BUY |
| 37 | RFID readers | 3 | 12 | PN532 V3 | ORDERED (15), 10 due 2027-01-05 |
| 38 | RFID tags | | 50 | 25 mm S50 1K stickers | ORDERED, due 2026-12-29 |
| 39 | CAN controller | 1 | 4 | MCP2515-I/P, 8 MHz crystal ABL-8.000MHZ-B2, 2 x 22 pF | APPROVED |
| 40 | CAN transceiver | 1 | 4 | TI ISO1042BDWR on a wide SOIC-16 adapter | chip APPROVED; adapter TO BUY |
| 41 | Isolated DC-DC | 1 | 4 | RECOM R1SX-0505-R on an adapter, 270 ohm 0.25 W preload | chip APPROVED; adapter and resistor TO BUY |
| 42 | RJ45 | 2 | 8 | RJ45 breakout with 2.54 mm pins (the Wurth 615008144221 does not fit perfboard) | TO BUY |
| 43 | Lamp drivers | 2 | 8 | Toshiba TBD62083APG | APPROVED (10) |
| 44 | Lamps | 16 | 64 | 3 mm LEDs and resistors | TO SELECT |
| 45 | Fuse, 12 V input | 1 | 4 + spares | 2 A fast blow, 5 x 20 mm, inline holder | TO BUY |
| 46 | 5 V rail protection | 2 | 8 | Resettable fuse: 1.1 A hold (servo branch), 0.75 A hold (reader rail) | TO SELECT |
| 47 | Reverse-polarity diode | 1 | 4 | Schottky, 3 A, 40 V | TO SELECT |
| 48 | Keyed plugs, box, servo and switch brackets, link wire | 1 set | 4 | Section 6.6 | TO SELECT |
| 49 | Clock (D-555) | TC-01 only | 1 | The one module ordered from Adafruit | ORDERED; model not recorded (U-30) |

### 3.4 Shared by the nodes

| # | Part | Qty | Exact part | State |
|---|---|---|---|---|
| 50 | 12 V supply PSU-A, PSU-B | 2 | MEAN WELL GST40A12-P1J, 12 V 3.34 A | 1 APPROVED; second decided (D-633), purchase not recorded |
| 51 | IEC C13 cord | 2 | Canadian mark | TO BUY |
| 52 | Barrel socket to screw adapter | 2 | 5.5 x 2.1 mm, rated 3.34 A or more | TO BUY; rating to read |
| 53 | Cat5e patch leads | 4 + 1 spare | 2 m, straight-through | TO BUY |
| 54 | CAN terminator | 1 + spare | 120 ohm 0.25 W in an RJ45 plug | TO BUY |

Lines to drop from the 2026-12-21 order list: the central 5 V 2 A reader supply, the SG90-class servos, the 13 PN532 and Olimex tags (already ordered elsewhere), reed contacts, the 2N7000 as the keep-alive switch [B C-2, C-5; E CW-6].

---

## 4. Power

### 4.1 Mains tree

```
Wall outlet (15 A)
 +- Always-on bar (15 A breaker)
     +- Pi 27 W supply
     +- Display
     +- Hut 0 9 V supply
     +- PSU-A (12 V, nodes TC-01 and TC-04)
     +- PSU-B (12 V, nodes TC-02 and TC-03)
     +- TRACK POWER STOP (plug) -> (socket) -> Switched bar
                                               +- Command station 15 V supply
                                               +- Booster 15 V supply
```

Mains load: 2 x 75 W + 25.5 W + 2 x 40 W + 9 W = 264.5 W, plus the display (label not read). 264.5 / 120 = 2.2 A before the display and losses, against 15 A. Load on the stop: 150 W / 120 V = 1.25 A against 9 A (14 %).

The stop cuts track power only. The Pi, hut 0 and the nodes stay up so that the nodes go on reporting dead districts and the Pi can show what happened.

### 4.2 Every DC supply and its loads

| Supply | Output | Protection | Connector at the load | Wire | Loads | Budget | 0 V domain |
|---|---|---|---|---|---|---|---|
| Kit supply 1 | 15 V 5 A | Supply's own limit (behaviour UNVERIFIED, U-3); board reverse-polarity FET; firmware trip | Its own barrel plug into command station J201 (5 A, 24 V jack [JACK]) | Supply's own lead, uncut | CS-MAIN 3000 mA trip, CS-PROG 250 mA idle trip, logic about 0.15 A (estimate) | 3.00 + 0.25 + 0.15 = 3.40 A = 68 % | T1, floating |
| Kit supply 2 | 15 V 5 A | As above | Its own barrel plug into booster J201 | uncut | A1 2000 mA, A2 2000 mA, logic 0.15 A | 2.00 + 2.00 + 0.15 = 4.15 A = 83 % | T2, floating |
| PSU-A | 12 V 3.34 A, hiccup above 105 % | 2 A fast fuse per node at the supply end | Barrel socket adapter to a fuse strip; 2-pin 5.08 mm plug at each node | 18 AWG pair, up to 3 m | TC-01, TC-04 | typical 2 x 5.8 = 11.6 W (29 %); worst 2 x 15.6 = 31.2 W (78 % of 40 W) | N-A, floating |
| PSU-B | as PSU-A | as PSU-A | as PSU-A | as PSU-A | TC-02, TC-03 | as PSU-A | N-B, floating. PSU-A and PSU-B are never joined: each pair of nodes is its own island |
| Pi 27 W | 5.1 V 5.0 A | Pi's own limits | Fixed USB-C lead, 1.2 m | fixed | Pi, SSD, cooler, USB sockets | USB and fan limit 1.6 A [RPI-DOC]; section 4.4 | P |
| Hut 0 supply | 9 V 1 A regulated | Mega's own regulator | 5.5 x 2.1 mm into the Mega barrel jack | supply's lead | Mega 0.075 A (estimate) + one lamp 0.015 A | 0.09 A; regulator heat 3.2 V x 0.09 A = 0.29 W against 0.77 W [C 5.1] | H, floating |

As shipped the trips are 5000 mA per output [CS566 MotorDrivers.h:109-111], so the booster could ask 10.15 A and the command station 5.40 A from a 5 A supply through a 5 A jack. The KITT builds set `MAX_CURRENT 3000` (command station) and `MAX_CURRENT 2000` (booster). Until those builds are flashed no feeder is plugged in.

Driver heat check [DRV]: P = I x I x 0.2 ohm x 1.25. At 3 A: 2.25 W; at 2 A: 1.0 W. At the datasheet example's 35 degC/W, 3 A continuous is a rise of about 79 degC: the 3000 mA figure is a trip level, not a running level. Expected running load is one or two HO locomotives, under 1.5 A in all (loco currents UNVERIFIED, U-7).

### 4.3 Inside one node: three 5 V rails from 12 V

| Rail | Regulator | Switch | Loads | Typical | Peak or fault |
|---|---|---|---|---|---|
| Logic | OKI no. 1 | none, always on; to the Mega's 5V pin through a removable link | Mega, shield LEDs, MCP2515, ISO1042 side 1, R1SX, two 6N137, TSSP4038 x3, IR emitters, K-KA and K-SV coils, timer, BD20 V+ and loop-back, clock, pull-ups | 0.39 A | 0.61 A (41 % of 1.5 A) |
| Accessory | OKI no. 2 | K-KA contact (keep-alive); servo also behind K-SV contact (D6) and a 1.1 A resettable fuse | Servo, 16 lamps, K-FE and K-RT coils, contact wetting resistor | 0.34 A | 1.42 A with a stalled servo, all lamps and both coils (95 %) |
| Readers | OKI no. 3 | 0.75 A resettable fuse | Three PN532 | 0.25 A | 3 x 0.181 = 0.543 A |

Sums [B 4, with 0.02 A added for the second 6N137]: typical 0.39 + 0.34 + 0.25 = 0.98 A at 5 V = 4.9 W; at 85 % efficiency (assumed) 5.8 W at 12 V. Worst 0.61 + 1.42 + 0.543 = 2.573 A = 12.87 W; 12.87 / 0.85 = 15.1 W; plus 0.5 W in the input diode = 15.6 W = 1.30 A at 12 V, 65 % of the 2 A fuse. If the measured AD002 stall is above 1.08 A the accessory regulator must be a 2 A part (U-22).

Brown-out: each node Mega has its extended fuse written to 0xFC (4.3 V) by ISP at the bench (D-633).

### 4.4 Pi USB budget

Each isolator can draw about 0.30 A from the Pi at full isolated load (0.50 W out / 0.33 efficiency / 5 V; derived, U-18). 3 x 0.30 + 0.10 (keyboard) = 1.00 A, leaving 0.60 A of the 1.6 A limit for the Active Cooler (current not published, U-19). With a 3 A supply the limit is 0.60 A [RPI-DOC] and two isolators alone reach it: the 27 W supply is required.

### 4.5 Hut 0 supply voltage

The Mega leaves USB power only when its VIN net is above about 6.6 V; the jack reaches VIN through a diode (0.8 V assumed) [C 5.1]. 7.5 V leaves 0.1 V of margin; 12 V allows only 0.12 A before the regulator overheats; 9 V gives 1.6 V of margin and 0.24 A. So 9 V regulated, on the barrel jack, with a standard USB lead.

### 4.6 Small-signal power checks

| Circuit | Arithmetic | Result |
|---|---|---|
| RailSync into booster J110 through 1.8 kohm + the board's 1 kohm R115 | LED half-cycle (15 - 1.6) / 2800 = 4.8 mA; other half-cycle through D106 (15 - 0.4) / 2800 = 5.2 mA. R115: (0.0048 x 0.0048 + 0.0052 x 0.0052) / 2 x 1000 = 25 mW. External: about 45 mW | R115 at 40 % of its 62.5 mW (0402, RevB files [KC]); external at 9 % of 0.5 W. Without the external resistor R115 would carry about 0.20 W, 3 times its rating |
| Each DCC tap, 2 x 510 ohm at the bus end | (15 - 1.45) / 1020 = 13.3 mA; reverse (15 - 0.7) / 1020 = 14.0 mA; each resistor at most 0.014 x 0.014 x 510 = 0.10 W | 20 % of 0.5 W; inside the 6N137's 5 to 15 mA [repo part file]. The pair is current-limited at its source, which D-440's single 1 kohm at the node was not |
| Standing load of taps | CS-MAIN: 4 x 14 mA + RailSync 5 mA = 61 mA. A1: 28 mA. A2: 28 mA | All taps are upstream of every BD20, so no block reads occupied from them (a BD20 trips at 8 mA) |
| Short-circuit loop, CS-MAIN at 3000 mA | Needs 15 V / 6 A = 2.50 ohm or less. Driver 0.25 ohm hot; bus 2 x 1.15 m x 0.0132 = 0.03 ohm; feeder 2 x 0.3 m x 0.0333 = 0.02 ohm | 2.20 ohm left for at most 2.2 m of rail, joints and the coin. Rail resistance UNVERIFIED (U-8); proven by the coin test |
| Same, booster at 2000 mA | 15 / 4 = 3.75 ohm | Easier |

### 4.7 0 V domains and every link between two

| Domain | What is joined in it | Earthed? |
|---|---|---|
| P | Pi, its supply output, host side of three isolators, keyboard, display signal ground | Only through the display if its cord is 3-prong (not known). Accepted and recorded: no layout link reaches P except through an isolator |
| T1 | Command station 0 V, supply 1 negative, isolator 1 device side, CS-MAIN and CS-PROG rails | Must float |
| T2 | Booster 0 V, supply 2 negative, A1 and A2 rails | Must float. Joined to T1 only through wheels bridging a gap, which is normal |
| H | Hut 0 Mega, its 9 V supply, isolator 3 device side, the three lamps | Must float |
| G | CAN adapter USB side, isolator 2 device side | Floats |
| C | CAN adapter bus side, Cat5e, the bus side of four ISO1042 | Floats |
| N-A, N-B | TC-01 with TC-04 and PSU-A; TC-02 with TC-03 and PSU-B | Float |

| Link | Between | Barrier | Rating read |
|---|---|---|---|
| Pi to command station | P, T1 | Adafruit 2107 no. 1 | 2.5 kV rms 1 minute (ADuM5000 [C 3]); ADuM4160 not read (U-18) |
| Pi to CAN adapter | P, G | 2107 no. 2 | same |
| CAN adapter internal | G, C | adapter's own | none published |
| Pi to hut 0 | P, H | 2107 no. 3 | same |
| RailSync | T1, T2 | TLP2361 on the booster | not read (U-5) |
| DCC taps | T1 or T2, N | 6N137 | repo part file |
| CAN | N, C | ISO1042 + R1SX at each node | [B] |
| Frog feed | T1, N | relay contacts, 5 kV coil to contact [E 7] | |
| BD20 | T1 or T2, N | current transformer | none published |

Rules that keep the tables true: no wire between the two boards' 0 V or supplies; no USB lead on the booster in service; no USB from the Pi to any node; nothing on the Pi's 40-pin header (D-267); the adapter's "isolated +5 V" terminal left open; hut 0 connects to nothing at the track or the nodes; the node 12 V supplies feed nodes only.

---

## 5. Data links

| # | Link | From (connector) | To (connector) | Medium, length (E) | Level, speed | Protocol | Address or name |
|---|---|---|---|---|---|---|---|
| L1 | Pi to command station | Pi USB socket 1 (labelled) through 2107 no. 1 (Micro-B in, USB-A out) | Command station J114 USB-C | Ordered 1 m lead, then the 0.5 m VBUS-open lead | USB full speed; CH340C; 115200 8N1 | DCC-EX text commands | `/dev/kitt/csb1`, udev rule keyed on the Pi socket path (the CH340C has no serial number, U-20); identity check before the first write (D-545) |
| L2 | Pi to CAN adapter | Pi USB socket 2 through 2107 no. 2 | SH-C30G USB-B | 1 m + the adapter's 1 m lead | USB full speed; gs_usb | SocketCAN | interface `kittcan0`, brought up listen-only at 125 kbit/s, checked at every start |
| L3 | Pi to hut 0 | Pi USB socket 3 through 2107 no. 3 | Hut 0 Mega USB-B | 1 m + 1 m, standard lead | USB full speed; 115200 | `kitt_mega` lines and lamp letters | `/dev/serial/by-id/...` plus a `/dev/kitt/mega-hut0` link |
| L4 | Keyboard | Pi USB socket 4 | wired keyboard with touchpad | its own lead | USB low speed | HID | never behind an isolator |
| L5 | Display | Pi micro-HDMI | display HDMI | cable | HDMI | | |
| L6 | Wi-Fi | Pi | office network | radio | client only, never an access point; no listener reachable off the Pi (D-544, D-553) | | |
| L7 | DCC to each district | Board output plug (green, 3.5 mm pitch) | TS strip, bus, feeders, rails | 16 AWG bus, 20 AWG feeders | 15 V bipolar DCC | NMRA DCC | locos 6313, 3176, 645, 688 |
| L8 | RailSync | TS-MAIN, 1.8 kohm in one leg at the strip, so the pair is current-limited at its source | Booster J110 (black plug) | 22 AWG twisted pair, under 0.5 m | DCC waveform, about 5 mA | copied in hardware; "present" means a valid packet in the last 100 ms [CS566 Sniffer.cpp] | record which colour is on J110 pin 1 |
| L9 | DCC tap 1 | CS-MAIN bus arm end, through 2 x 510 ohm | Node DCC-A plug, 6N137, D3 | 22 AWG twisted pair, under 0.5 m | 13 mA; 5 V at the Mega with 1 kohm pull-up | NMRA accessory packets | turnouts 101 to 104; signals 11 to 43 |
| L10 | DCC tap 2 | A1 or A2 bus end, through 2 x 510 ohm | Node DCC-B plug, second 6N137, A12 | as L9 | as L9 | valid-packet proof only; no command is taken from it | n/a |
| L11 | CAN | Adapter 4-pin terminal to RJ45 breakout; then Cat5e: adapter, TC-01, TC-02, TC-03, TC-04, terminator plug | RJ45 in and out on each node | 0.2 m + 4 x 2 m = 8.2 m | Isolated CAN, 125 kbit/s, 8 MHz crystals: BRP 1, 16 quanta (1 + 5 + 8 + 2), sample point 87.5 % | 11-bit ids; nodes send, the adapter never sends or acknowledges | id = class x 64 + node: fault 0x001 to 0x004, state 0x041 to 0x044, RFID 0x081 to 0x084, diagnostics 0x0C1 to 0x0C4 |
| L12 | Readers | PN532 4-pin header | Node Serial1 to Serial3 | 4-core shielded, 0.3 to 0.8 m | 5 V HSU, 115200 (Mega runs it 2.1 % fast; fallback 38400); 4.7 kohm pull-up on each Mega RX | PN532 HSU frames, non-blocking | one port each |
| L13 | BD20 | BD20 terminals 1, 2, 4 | Node D32 or D33 | 3-core 24 AWG, up to 1.1 m | open collector, 10 kohm pull-up, 0.47 uF at the Mega | LOW = occupied; loop-back test wire from D4 or D5 through the BD20 hole (D-378) | section 2.2 |
| L14 | Point contacts | Two microswitches | Node contact plug | 4-core 24 AWG, under 0.3 m | 5 V, 0.05 to 0.26 A | wires +5 V, A, B, X (section 6.4) | |
| L15 | Servo | Node D9 through 1 kohm | AD002 | servo lead, 0.26 m | 5 V pulse | | |
| L16 | IR | D10 carrier, D25 to D27 enables; D34 to D36 receivers | TSAL6200, TSSP4038 | under 0.3 m | 38 kHz, 20 mA | one beam at a time | |
| L17 | I2C clock | TC-01 D20, D21 | clock module | on the node board | 5 V | 0x68 assumed | TC-01 only |

CAN cable pinout (S-9.7.1.1): pin 1 CAN_H, pin 2 CAN_L, pins 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed through and connected to nothing (D-412 keeps 4 and 5 open). The adapter's 120 ohm is one end; the plug at TC-04's "out" is the other.

CAN load: 4 nodes x 10 state frames + 4 diagnostics + 8 RFID = 52 frames per second x 135 bits = 7020 bit/s = 5.6 % of 125 kbit/s [D 7.3].

---

## 6. Pin tables

### 6.1 Command station EX-CSB1

| Connector | Pins | Wired to |
|---|---|---|
| J201 barrel | 2.1 mm pin + , sleeve - | Kit supply 1, plugged into the switched bar |
| J101 track A (green plug) | 2 | 16 AWG pair to TS-MAIN: red terminal, black terminal |
| J103 track B (green plug) | 2 | 20 AWG pair to TS-PROG, then the programming track only |
| J110 RailSync in (black plug) | 2 | Nothing. Left empty |
| J114 USB-C | D+, D-, GND; VBUS open in the lead | Isolator no. 1 |
| OLED socket J111 | 4 | Supplied display |
| Headers, Qwiic, Wi-Fi | | Nothing. Wi-Fi off in the build |

TS-MAIN carries four pairs: J101 in; CS-MAIN west arm; CS-MAIN east arm; RailSync pair out.

### 6.2 Booster EX-CSB1

| Connector | Wired to |
|---|---|
| J201 barrel | Kit supply 2, plugged into the switched bar |
| J101 track A | 16 AWG pair to TS-A1, then the A1 bus: from the panel north to mid-straight, then west to TC-01's box and east to TC-02's box |
| J103 track B | 16 AWG pair to TS-A2, then the A2 bus likewise. **Plug left out until D-323 is closed and recorded** |
| J110 RailSync in | Pair from TS-MAIN, 1.8 kohm in one leg at the TS-MAIN end |
| J114 USB-C | Nothing in service. Flashed only from a bench PC through an isolator, never from the Pi |

Five plugs clear the rails for cleaning or any mains tool (D-436): the two green plugs on each board and the booster's black RailSync plug. Four are not enough, because the RailSync pair still joins the main bus to the booster [E CW-7]. Each node's DCC-A, DCC-B, frog and BD20 plugs come out as well.

### 6.3 Turnout node Mega (same on all four)

| Pin | Dir | Use | Note |
|---|---|---|---|
| D0, D1 | | USB bridge, bench flashing only (D-439) | never wired in the box |
| D2 (INT4) | in | MCP2515 INT | |
| D3 (INT5) | in | DCC-A from 6N137 no. 1 | 1 kohm pull-up; commands and CS-MAIN proof |
| D4, D5 | out | BD20 loop-back 1, 2 | 330 ohm, wire twice through the BD20 hole; pin must toggle |
| D6 | out | Servo supply gate, 2N7000 to K-SV coil | 10 kohm pull-down |
| D7 | out | Keep-alive pulse to the timer | |
| D8 | out | Frog-enable gate, 2N7000 | 10 kohm pull-down |
| D9 | out | Servo signal through 1 kohm | held low whenever D6 is off |
| D10 (OC2A) | out | 38 kHz carrier, Timer2 | |
| D11, D12, D13 | | spare; D13 unused (LED) | |
| D14/D15, D16/D17, D18/D19 | | Serial3, Serial2, Serial1 to the readers | 4.7 kohm pull-up on each RX |
| D20, D21 | bus | Clock (TC-01 only) | no lamp may use these pins: their 10 kohm pull-ups would light it in reset |
| D22 to D24 | | spare | |
| D25 to D27 | out | IR beam enables 1 to 3 | |
| D28 | in | Contact node X (points proven) | 10 kohm in series |
| D29 | in | Accessory rail readback | 10 kohm in series |
| D30, D31 | in | Contact wires A, B | 10 kohm in series each |
| D32, D33 | in | BD20 LOGIC 1, 2 | 10 kohm pull-up, 0.47 uF |
| D34 to D36 | in | TSSP4038 outputs 1 to 3 | |
| D37 to D48 | out | Signal lamps 1 to 12 | F head 6 lamps, M head 3, S head 3 (section 12, Q10) |
| D49, A0, A1, A2 | out | Block lights 2 to 5 (D-320, D-396) | |
| A3 to A7 | | spare | |
| A8 to A11 | in | Node id straps, internal pull-ups | checked against EEPROM at every boot |
| **A12 (PCINT20)** | in | **DCC-B from 6N137 no. 2** | 1 kohm pull-up. New in this document. Pin-change capable per the Arduino pin list (U-25) |
| A13 to A15 | | spare | |
| D50 to D52, D53 | bus | SPI and CS to the MCP2515 only | |
| 5V pin | power | Logic rail through a removable link | |
| VIN, barrel jack, shield terminal | | not used | |

54 of 68 pins used (the 53 of area B's table, which already counts D20 and D21, plus A12); 14 spare. Timers: Timer0 time, Timer2 carrier, Timer5 Servo library (U-26). No hardware interrupt pin is free, which is why DCC-B is on a pin-change input and needs its own small decoder (section 7, P4).

### 6.4 Point contacts and frog relays (the hardware interlock)

Both switches are change-over types on the tie-bar side of the springy link (D-567 JQ-4): SW-N is pressed at the normal end, SW-R at the reverse end.

| Wire | Connection |
|---|---|
| +5 V accessory | SW-N common |
| A | SW-N NO, SW-R NC; 10 kohm to 0 V; 10 kohm to D30 |
| B | SW-N NC, SW-R NO; 10 kohm to 0 V; gate of the K-RT 2N7000; 10 kohm to D31 |
| X | SW-R common; 100 ohm 1 W to 0 V; high side of the K-FE coil and of the K-RT coil; 10 kohm to D28 |
| K-FE coil | X to 2N7000 (gate D8) to 0 V, flyback diode |
| K-RT coil | X to 2N7000 (gate wire B) to 0 V, flyback diode |
| Frog | K-RT NC from the red (inner) stock rail at the turnout; K-RT NO from the black (outer) stock rail; K-RT COM to K-FE NO; K-FE COM to the frog; 18 AWG |

| Blades | A | B | X | K-RT | Frog can be live |
|---|---|---|---|---|---|
| At normal only | 1 | 0 | 1 | off: frog to red | yes, if D8 is high |
| At reverse only | 0 | 1 | 1 | on: frog to black | yes, if D8 is high |
| In travel | 0 | 1 | 0 | off | no |
| Both pressed (fault) | 1 | 0 | 0 | off | no |
| Keep-alive open or accessory rail lost | 0 | 0 | 0 | off | no |

(The 10 kohm pull-down on wire A is added here; area B's drawing left A floating at the reverse end.) Contact current: 0.05 A always, 0.156 A with the frog enabled at normal, 0.262 A at reverse, which is what a silver 5 A contact needs (Omron reference 160 mA at 5 VDC [OMRON]). Coil voltage 5 - 0.106 x 5.3 = 4.44 V against 3.5 V must-operate. The frog feed is taken from the turnout's own stock rails, which are already on the track side of the block's BD20, so no frog wire runs between boxes.

Frog polarity rule, to be metered on each turnout before the relay is connected: points closed, the frog is at the potential of the inner (red) rail.

### 6.5 Hut 0 Mega, Pi sockets, CAN adapter

| Device | Pin or socket | Use |
|---|---|---|
| Hut 0 | D31, D32, D33 through 220 ohm | yellow, red, green track-power lamps |
| Hut 0 | D0, D1 | USB serial to the Pi |
| Hut 0 | D17 (Grove reader), D24 (BD20) | removed from wiring and firmware (D-341, D-587) |
| Pi | socket 1 / 2 / 3 / 4, labelled, plugs never moved | isolator 1 (command station) / isolator 2 (CAN) / isolator 3 (hut 0) / keyboard |
| SH-C30G | 4-pin terminal | CAN_H, CAN_L, isolated GND to breakout pins 1, 2, 3 and 6; isolated +5 V open. Terminal order from the unit's own marking (the maker page shows two, U-17) |

### 6.6 Plugs on a node box (no two alike)

12 V in: 2-pin 5.08 mm. DCC-A: 2-pin 3.5 mm. DCC-B: 2-pin 3.81 mm. Frog: 3-pin 5.08 mm. BD20: 3-pin 3.5 mm (two). Contacts: 4-pin latched 2.54 mm. Readers: 4-pin latched 2.5 mm of another family (three). IR: soldered leads to a 6-pin latched plug. CAN: two RJ45. Servo: its own 3-pin plug on a header fed from the gated servo rail, never on a shield V pin. Part numbers TO SELECT.

---

## 7. Programs and messages

EXISTS = on main at 53ca07c and fit for this system. TO CHANGE = on main, written for the old one-unit arrangement. TO WRITE = not on main.

### 7.1 Programs

| # | Program | Runs on | Status | What it must do in this system |
|---|---|---|---|---|
| P1 | Command station configuration | Command station | TO CHANGE | `ENABLE_WIFI false`; `MOTOR_SHIELD_TYPE EXCSB1`; `MAX_CURRENT 3000`; track A MAIN, track B PROG; no `BOOSTER_INPUT` |
| P2 | Command station EX-RAIL | Command station | TO CHANGE (old 2-turnout skeleton; the oval candidate has placeholders only) | (a) `AUTOSTART` then `POWEROFF`, never power on by itself. (b) `ONOVERLOAD` for each track: `ESTOPALL`, power off, set a trip latch; cleared only by a restart. (c) Expiry loop every 500 ms: if latch 200 is set clear it, else `ESTOPALL` and clear latches 211 to 243. (d) After a power-on command, wait up to 3 s for district latches 241 and 242 (and 243 once A2 is in service), else `ESTOPALL` and power off; the same if any of them clears while power is on (D-589 PQ-117 (b)). (e) Turnouts as DCC accessories 101 to 104; a route waits with `ATTIMEOUT` 5 s for the lined latch, re-sends the throw twice, then stops and alarms. (f) Aspects by `ASPECT(address, code)`; proceed aspects re-sent every 500 ms, Stop once. (g) A guard that e-stops a loco whose route loses its lined or block-clear latch |
| P3 | Booster configuration and script | Booster | TO WRITE | `ENABLE_WIFI false`; `BOOSTER_INPUT 32`; `MAX_CURRENT 2000`. Tracks A and B always in BOOST mode, never MAIN, never an AUTO mode. Start: power off. RailSync present: set a flag, wait 500 ms, and only if the flag is still set and the trip latch is clear, power A and B on together. RailSync lost: clear the flag, power both off. Overload on A or B: set the trip latch, power both off. The trip latch clears only by a restart of the booster (its reset button, D-589 PQ-104 (b), or the TRACK POWER STOP) |
| P4 | Turnout node firmware | Four node Megas | TO WRITE | Loop pass under 5 ms always. In order every pass: DCC-A decode (NmraDcc), DCC-B validity, keep-alive pulse, contacts, frog-enable, IR, then one bounded slice of reader work, then CAN. DCC-B: a pin-change decoder on A12 that checks preamble, bytes and checksum only, enabled for a 30 ms window every 100 ms to hold the interrupt load down; a district is live if a valid packet arrived in the last 250 ms. A signal that leads into the far district shows proceed only if DCC-B is live. Servo: D8 low, wait, D9 pulse at the present end, D6 on, ramp, contacts prove the far end, D6 off within 2 s whatever happens, wait, D8 high. Lamps dark at start, then Stop, proceed only while aspects arrive within 1250 ms. Node id from EEPROM checked against the straps; watchdog on |
| P5 | Non-blocking PN532 HSU driver | Node Megas | TO WRITE | The only driver KITT has blocks up to 200 ms; one command is lost if the loop passes 5.36 ms [D 7.1] |
| P6 | Pi CAN reader | Pi | TO WRITE | Refuses to run unless the interface is listen-only at 125000; accepts a state frame only from the expected id with an advanced sequence and age under 250 ms |
| P7 | Pi command-station broker | Pi | TO WRITE | Sole owner of `/dev/kitt/csb1`; identity check; allowlist; `</ LATCH 200>` every 250 ms; sets and clears latches 211 to 243 from fresh CAN state; re-asserts each second; resets the USB device and re-checks identity when the command station falls silent |
| P8 | Occupancy engine | Pi | TO CHANGE | A `can:` source; per-input age; D-567 JQ-5 rule |
| P9 | RFID to loco identity | Pi | TO CHANGE | Accept 8 and 14 hex digit UIDs (today exactly 10 only, so no MIFARE tag is ever accepted: link_layout.py:234, link_decode.py:55, link_occupancy.py:68, link_sensors.py:34); 12 reader ids |
| P10 | CROR aspect model | Pi, as a model | EXISTS as a reference model | The EX-RAIL generator is TO WRITE |
| P11 | Supervised drive, lap, dispatcher, Throttle | Pi | TO CHANGE | All port use through P7; "off" is confirmed only when every district is reported dead by its nodes; the D-635 speed cap |
| P12 | Hut 0 `kitt_mega` and `mega_feed` | Hut 0, Pi | TO CHANGE | Remove the BD20 on D24 and the Grove reader; the board in hand still runs the pin-test sketch and must be flashed |
| P13 | KITT LINK | Pi | TO CHANGE | Point position only from the node's CAN report, never from the command station's echo |
| P14 | Node id and commissioning tool | Bench PC | TO WRITE | Write and read back the node id; prove node N is at turnout N |
| P15 | udev rules and interface setup | Pi | TO WRITE | One name per device (main has three names for the command station and no rule) |

Docs on main TO CHANGE before anyone wires from them: installation.md (BD20s to hut 0 D24 to D29, "four plugs", which blocks A1 and A2 feed), commissioning.md (phase check, first power-on order), products.md ("5 V 5 A accessory supply", "one IR pair per turnout"), the Pi setup text (SSH step, LAN listener example).

### 7.2 Messages

| # | Message | From, to, link | Form | Id (PROPOSED: none is decided) | Rate | Receiver's timeout | Status |
|---|---|---|---|---|---|---|---|
| M1 | Loco speed | Pi or EX-RAIL to command station, L1 | `<t cab speed dir>` | cabs 6313, 3176, 645, 688 | on change | 1.0 s confirm | EXISTS |
| M2 | Track power | Pi to command station | `<1 MAIN>`, `<0>` | | on command | 1.0 s; reply forms on the new units U-12 | TO CHANGE |
| M3 | Emergency stop | Pi to command station, then DCC | `<!>` | broadcast | on command | | EXISTS; reach through the booster U-13 |
| M4 | Throw or close | EX-RAIL to node, DCC | basic accessory packet, ON then OFF 100 ms later, 3 copies | 101 to 104 | once per command | none on DCC; EX-RAIL waits for lined | TO WRITE |
| M5 | Aspect | EX-RAIL to node, DCC | extended accessory, 5-bit code, 0 = Stop | 11 to 43 | proceed every 500 ms | node 1250 ms, then Stop | TO WRITE |
| M6 | District live | any valid packet, rails to node | checksum-valid packets | | continuous | 250 ms | TO WRITE |
| M7 | Lined, block clear, district live | Pi to EX-RAIL | `</ LATCH id>`, `</ UNLATCH id>` | lined closed 211 to 214, thrown 221 to 224; block clear 231 to 236; district live 241 CS-MAIN, 242 A1, 243 A2 | on change + each 1 s | none alone; cleared by M8's loop | TO WRITE |
| M8 | Pi alive | Pi to EX-RAIL | `</ LATCH 200>` | 200 | every 250 ms | checked every 500 ms | TO WRITE |
| M9 | Node state | node to Pi, CAN | 8 bytes: sequence, boot count, contacts, moving, fault, IR per beam, DCC-A live, DCC-B live, BD20 1 and 2 with loop-back proof, keep-alive and frog readback, shown aspects | 0x041 to 0x044 | 100 ms and on change | 250 ms | TO WRITE |
| M10 | RFID read | node to Pi, CAN | reader index, UID length, UID, age; sent 3 times | 0x081 to 0x084 | on read | | TO WRITE |
| M11 | Diagnostics | node to Pi | build, node tag, address obeyed, missed packets, worst loop time | 0x0C1 to 0x0C4 | 1 per second | 3 s | TO WRITE |
| M12 | Node fault | node to Pi | code, sequence | 0x001 to 0x004 | on fault | | TO WRITE |
| M13 | RailSync | command station to booster | the waveform | | continuous | 100 ms | EXISTS in firmware |
| M14 | Hut 0 lamp letters and report | Pi and hut 0 | letters G R F B Y O; report each 1000 ms | | | lamp flashes red after 3000 ms | EXISTS |
| M15 | Keep-alive pulse | node loop to its timer | edge on D7 | | every pass | about 100 ms | TO WRITE |

Why ids 200 and up: an unset latch is read as an input pin of the same number [EXRAIL2.cpp readSensor]; 200 to 255 is inside the 256 flags and above the pin ranges recalled for the board (U-15). Address check: board 26 port 0 gives (26 - 1) x 4 + 0 + 1 = 101 at both ends; aspect address 11 gives 11 at both ends [D 6]. Loads: aspects for two signals at proceed take 73.4 ms of each 500 ms of rail time (14.7 %); re-sending all 12 would take 88 % [D 7.2]. No message goes from the Pi to a node on CAN.

---

## 8. Start-up, normal run, shutdown

### 8.1 Start-up, every session

1. Feeders plugged as the stage allows (A2 out until D-323 is closed). Stop released, switched bar ON, stop's ON paddle not yet pressed.
2. Always-on bar on: nodes boot (nothing moves, lamps dark, frogs dead), hut 0 boots, node supplies up.
3. Press ON at the TRACK POWER STOP: both boards boot with every output off. The command station's display shows power off; the booster's shows it waiting.
4. Start the Pi last (or, if it is already up, let the broker reset the command station's USB device; if the port does not appear, unplug and replug the Micro-B lead of isolator 1 at the Pi). The reason: the isolator tells the Pi a device is present whenever the Pi powers it, so a command station that starts later is not seen as a new connection [C CW-2] (U-21).
5. The broker checks the command station's identity, the CAN reader checks listen-only. The Pi starts the Pi-alive refresh.
6. A person gives the power-on command at the Pi. CS-MAIN comes up; RailSync reaches the booster; after 500 ms of continuous RailSync the booster powers A1 and A2; each node proves CS-MAIN and its far district within 250 ms and reports; the Pi sets latches 241 and 242; EX-RAIL sees them inside its 3 s wait. Expected total about 1.2 s.
7. Nodes report point positions from the contacts; the Pi sets lined and block-clear latches. Lamps show Stop until EX-RAIL sends aspects.

### 8.2 Normal run

- A route: EX-RAIL checks block-clear latches, reserves, sends the throw (on the rails within 29.5 ms), the node checks IR, moves (about 1 s, U-23), proves, reports; the Pi sets the lined latch; EX-RAIL sends the proceed aspect and starts the loco. Throw to lined about 1.16 s [D 7.7].
- Hand driving: from the Pi's Throttle only, speed capped by the block's signal (D-635). The boards' Wi-Fi is off, so there is no other throttle.
- Recorded limit: 30 scale mph over RFID readers until the reader slice time is measured [D 7.5].
- Programming: on CS-PROG only, with no train running.

### 8.3 Shutdown

1. Stop every loco; power-off command at the Pi. The Pi reports "off" only when the command station confirms and every node reports both its districts dead.
2. Press the TRACK POWER STOP.
3. Shut the Pi down from its desktop. Then the always-on bar.
4. Before cleaning or any mains tool: pull the five plugs and each node's track-side plugs (D-436).

---

## 9. Stops and every single fault

"All off" = CS-MAIN, CS-PROG, A1 and A2 dead. Points never move in any stop or fault: a node moves its servo only on a valid throw with IR clear, and the servo has no power between moves (D-579); the Peco spring holds the blades. So the points column says only what changes.

### 9.1 Stops

| Stop | Train | Points and frog | Power | Return |
|---|---|---|---|---|
| S1 TRACK POWER STOP pressed | Coasts to a stand as the supplies drain (time U-10); no decoder keeps a command | Stay; frog relays keep their state; nodes report both districts dead, signals to Stop | Both boards lose 15 V and die completely (the command station only because its USB lead has no 5 V). All off | Press ON: both boards restart with outputs off and empty speed tables. Then step 4 of 8.1 and a person's power-on command |
| S2 Stop at the Pi (`<!>` then `<0>`) | E-stop packet within about 28 ms, then dead rails | Stay | CS-MAIN off; RailSync stops; booster off within 100 ms plus its loop | Person's power-on command |
| S3 Pi-alive expiry (Pi stopped) | E-stop within 0.5 to 1.0 s: at most 0.32 m at 60 scale mph [D 7.6] | Stay; every lined and block-clear latch cleared | Stays on, nothing can move | Pi back, then a person restarts |
| S4 Five plugs pulled | n/a | n/a | Rails disconnected from both boards | Plug in |

### 9.2 Single faults

| # | Fault | Train | Points, frog, signals | Power | How it is seen; return |
|---|---|---|---|---|---|
| F1 | Short on CS-MAIN (frog, derailment on a curve) | Stops: dead rails; command station e-stops all | Stay; signals Stop (nodes lose CS-MAIN) | Driver limits within microseconds; firmware trips in 5 to 100 ms; one re-power of about one loop pass (U-11); then the handler latches CS-MAIN off. RailSync stops, booster off. All off | Trip latch; restart of the command station by the stop, then power-on command |
| F2 | Short on A1 or A2 | Loco in that district dead at once; others e-stopped about 0.35 s later through nodes, Pi and EX-RAIL | Stay; heads into that straight to Stop at once (node's own DCC-B check) | Booster latches A1 and A2 off together; EX-RAIL then powers CS-MAIN off. All off | Clear the cause; booster reset button or the stop; power-on command |
| F3 | Short on the programming track | none there | n/a | 250 mA trip; handler latches | Restart |
| F4 | RailSync pair open or shorted | As F2 for both straights | As F2 | Booster off within 100 ms; EX-RAIL powers off. A shorted pair is limited to 15 / 1800 = 8 mA by the resistor at the strip | Repair |
| F5 | Command station's 15 V fails | All stop | Signals Stop | All off (no RailSync) | It restarts with outputs off |
| F6 | Booster's 15 V fails | As F2 | As F2 | As F2 | It restarts waiting for RailSync |
| F7 | Mains outage and return | All stop | Nodes reboot: nothing moves, lamps dark then Stop | The magnetic stop drops out and stays off after mains returns (U-9). All off | A person presses ON, then as start-up |
| F8 | Pi loses power or hangs | S3 | S3 | On, idle | Restart the Pi |
| F9 | USB to the command station lost (isolator 1, lead) | S3 from the command station's side | S3 | On, idle | Fix; the Pi treats every state as unknown |
| F10 | CAN adapter, isolator 2 or the first Cat5e lost | E-stop about 0.35 s after the Pi's 250 ms age limit | Latches cleared | On, idle | Fix; the reader re-checks listen-only |
| F11 | Cat5e cut between two nodes | Trains toward the far nodes' turnouts stop | Far nodes stale: their lined and block latches cleared | On | A node left alone with the listen-only adapter gets no acknowledge and repeats one frame; its sequence does not advance, so the Pi reads it as stale |
| F12 | PSU-A or PSU-B fails (two nodes dark) | Trains toward those turnouts stop | Their servos, lamps and frogs lose power together; their blocks count occupied | On | The other pair still acknowledges each other on CAN |
| F13 | A node Mega hangs or resets | Trains toward it stop within 0.35 s | Keep-alive times out in about 100 ms: servo, lamps, frog-enable and route relay drop together. A dead frog stalls a loco on it, which is the safe direction | On | Boot counter steps; lined is reported again only from the contacts |
| F14 | Node logic rail low or lost | As F13 | Supervisor opens the keep-alive before the Mega's 4.3 V brown-out | On | |
| F15 | Node accessory rail lost | Trains toward it stop | Contacts unreadable (X low): position UNKNOWN, frog dead, lamps dark | On | Node still reports on CAN |
| F16 | Reader rail lost or a reader hangs | Runs on; identity unknown for that pass | No effect on turnout, frog, lamps or lined (D-409 (3)) | On | Reader FAULT on CAN; recovers at the next node power cycle |
| F17 | Contact wire open, switch stuck, link wire unhooked | Route through that turnout refused; a loco already cleared is e-stopped when lined clears | X low: UNKNOWN, frog dead in hardware | On | Repair |
| F18 | Contact wires A and B shorted together | As F17 if the firmware acts | X high both ways; K-RT could take the wrong polarity. The firmware must drop D8 on A and B both high. This one case rests on firmware alone | A wrong-polarity frog is a short when a wheel reaches it: F1 | Bench test before use (U-28) |
| F19 | Servo stalls or the move times out | Route refused | D6 off within 2 s; position UNKNOWN; alarm after two re-sends | On | Repair |
| F20 | IR beam blocked or failed | Route refused | No throw: unknown counts as fouled | On | Clear or repair |
| F21 | BD20 lead open or BD20 dead | Block counts occupied | Loop-back test fails, so the node reports the detector unproven (response U-29) | On | Without the loop-back an open lead reads CLEAR: no detector is commissioned before it works (D-378) |
| F22 | DCC tap A open at a node | Trains toward it stop | No throws, signals Stop, lined withdrawn at that node | On | Other nodes still prove CS-MAIN |
| F23 | DCC tap B open at a node | No proceed from that node into the straight | That node's F head stays at Stop | On | The other node on that straight still proves the district; a disagreement between the two is an alarm |
| F24 | Throw or aspect packet lost | Train waits | Lined never set: EX-RAIL re-sends twice, then alarms. A lost aspect: the head falls to Stop after 1250 ms | On | |
| F25 | Command station CPU hangs with power on | Locos get a steady level, not DCC. Decoders must have analog mode off (CV29 bit 2), per loco (U-7) | Nodes see no valid packet: signals Stop | CS-MAIN may sit at steady DC with no firmware trip; only the driver's 6 to 10 A limit and the supply remain. Booster off within 100 ms | **Not covered automatically.** The Pi sees silence and alarms; the broker pulses the USB reset line as an extra; the TRACK POWER STOP is the cover |
| F26 | Booster CPU hangs with power on | Runs on while RailSync is good | Normal | Hardware goes on copying RailSync; no firmware trip on A1 and A2 | **Not covered automatically.** Only a short would show it. Stop is the cover; watchdog check U-14 |
| F27 | Booster wired out of phase | A short at the first wheel across a gap: F1 or F2 | | Trips | Found at commissioning by the phase test (section 10 step 16), before any train crosses |
| F28 | Loco bridges a gap into a dead district that still holds a short | Carries fault current through its own pickups until the live district trips | | F2 already takes every district down within about 0.35 s | Inherent in any multi-district layout |
| F29 | Command station resets (port opened, brown-out) | All stop; speeds and latches are gone | Signals Stop | Starts with outputs off; booster off | The Pi must not re-latch until CAN state is fresh |
| F30 | Hut 0 loses its supply or USB | none | none | none | Lamp flashes red or goes dark; with the supply gone the Mega tries to run from the isolator's 100 mA and may reset repeatedly: nuisance only |
| F31 | A standard lead (5 V connected) fitted on isolator 1 | none at once | none | **The stop no longer latches:** the command station's logic can stay alive through a stop and return stored speeds [A 2.1] | The made lead is labelled and checked at every session: with the stop pressed the command station's display must be dark |
| F32 | CAN interface comes back not listen-only | none | none | none | The adapter would acknowledge and could send (against D-400). The reader refuses to run unless listen-only is confirmed |
| F33 | K-KA contact welds | none | A hung node then keeps its lamps and frog-enable as they were | On | Residual risk; D29 readback shows the rail live when it should be dead at start-up |
| F34 | K-FE stuck closed or D8 stuck high | | Both relays could change over together on arrival, breaking current on K-RT | On | Bench test with a short across the frog (U-28) |
| F35 | The stop's contact welds | Stop has no effect | | | Proven at every session's first stop drill; the switched bar's rocker and the plugs are the fall-back |

---

## 10. Build and test order

A step marked BENCH powers a part on a bench supply away from the layout and the Pi: each needs the host's yes in that session (D-215, D-264, D-451). Nothing is powered on the layout before the D-451 conditions are recorded as met.

### 10.1 Now, no power

| Step | Work | Test that must pass |
|---|---|---|
| 1 | Identify what is in hand: microswitch maker and model, turnout model under each turnout, display cord, shield on hut 0, SSD size | A line in the inventory for each |
| 2 | Track, unpowered: find and fix the B5/B6 shorts (D-323); meter checks on the laid turnouts (D-567 JQ-7) | Rail to rail open in every block with each turnout both ways; red to red open across all 8 gap locations |
| 3 | Lift one turnout. Measure tie-bar throw, the spring's holding force, and for a switch in hand: operating force, the gap at which it releases, contact resistance | Gate for the contacts: with the link unhooked from the servo the spring holds the blade against the switch at both ends; a 0.5 mm shim reads OPEN; contact under 1 ohm at 50 mA. If any fails, stop: section 12, Q7 |
| 4 | Modify that turnout (frog isolated, closure rails bonded); meter the frog polarity rule of 6.4 | Frog open to both stock rails, blades either way |
| 5 | Servo bracket, springy link (omega loop in 0.5 to 0.8 mm steel wire), switch bracket; moved by hand | Step 3's gate again on the finished assembly |
| 6 | The other three turnouts; relay | Step 2 again |
| 7 | Control panel, terminal strips, buses, feeders, BD20s threaded, all plugs made and labelled, everything unplugged | Each block's rails reach its own strip only; no continuity between any two district strips |
| 8 | Mains layout: bars, stop, cords; nothing in the wall | The two 15 V supplies are the only loads behind the stop |
| 9 | Make the VBUS-open lead | Meter: shell to shell and D+, D- continuous; 5 V pin to 5 V pin open |

### 10.2 Before the command stations arrive, BENCH

| Step | Work | Test |
|---|---|---|
| 10 | One AD002 at 5.0 V | Stall current 1.08 A or less; no power-on twitch that carries a blade over centre, with the pulse present first |
| 11 | The stop on a lamp | Lamp stays off after release and after mains is pulled and restored, until ON is pressed |
| 12 | Contact and relay circuit of 6.4 on a breadboard | All five rows; each wire opened; A to B shorted; D8 stuck high with a short across the frog |
| 13 | One reader and tags (tags due 2026-12-29, readers 2027-01-05), from a bench PC | Reads at 21.5 mm through cork, tie and rail with a chassis and a steel weight behind the tag; no cross-read at 150 mm |
| 14 | One prototype node, when Megas and parts arrive: keep-alive, undervoltage ramp, three readers, CAN, DCC-A from a bench DCC source, DCC-B decoder | Worst loop pass under 5 ms with everything running; no missed packet in 10 minutes; keep-alive opens before 4.3 V |

### 10.3 After the command stations arrive

| Step | Work | Test |
|---|---|---|
| 15 | Each kit supply, unplugged from its board: read the label; meter from barrel sleeve and centre to the mains earth pin and each blade | A Canadian mark; more than 1 Mohm on every reading. Else replace the supply before anything else |
| 16 | Record that the D-451 conditions are met (isolators fitted, 0 V floating, H6 checks, D-660 audit) | A row in decisions.md |
| 17 | Each board alone: no green plug, no black plug, no USB. Apply 15 V through the stop. Read the display. Scan for its Wi-Fi with a phone but do not join | Which is the booster; version; board revision; RailSync resistor size. Stock command station firmware powers its empty output on by itself and runs an access point [SELL-2]: that is why nothing is plugged in |
| 18 | Back up, then flash P1/P2 and P3 (owner's yes each, through an isolator, 15 V on) | Display shows the KITT build; no access point on a scan; outputs off after start |
| 19 | Command station on a short bench track: stop drill | Stop pressed: track dead, display dark, the Pi loses the port. ON: track stays off; speed table empty |
| 20 | Overload on each output with a resistor for 1.3 times the trip, then about 6 A (2.5 ohm 100 W, seconds) | Firmware trips in about 0.1 s; at most one brief re-power; then off; the board does not restart |
| 21 | Booster with RailSync: on, off, on; reset with RailSync present; overload on A, on B | Follows RailSync only after 500 ms and only with the trip latch clear; never in MAIN mode |
| 22 | Pi-alive expiry with the refresh stopped; latch tests | Every loco e-stopped and every latch clear within 1.0 s |
| 23 | Plug in CS-MAIN only. Coin test at the far point of B1 and B2 | Trip, latch, all off |
| 24 | Nodes TC-01 and TC-02 fitted, each after step 14's tests; throws, lined, frog, signals on the west and east curves with a loco shuttling inside one curve block | Section 8.2's chain, measured |
| 25 | Phase test before A1 is used: join the two black rails across one gap through 1 kohm, measure AC volts between the two red rails | Near 0 V. About 30 V: swap the pair at J110 (a meter across one gap alone reads near zero either way, because the two supplies float) |
| 26 | Plug in A1. Coin test in B3 and B4; a loco across each north gap; e-stop to a loco standing in A1 | Trip takes all districts down; no trip on crossing; the loco stops |
| 27 | TC-03, TC-04; A2 only after D-323 is recorded closed; repeat 25 and 26 for the south | |
| 28 | Stop latencies of section 9 measured with a moving loco | Each within its sum |
| 29 | First lap | Not before every step above is recorded |

---

## 11. Variants not recommended, and why

| Variant | Why not |
|---|---|
| One district first: the whole oval on the command station, booster not connected (area D's V-D1) | It removes the booster's unknowns, but the owner chose three districts over Ron's advice of one first (D-440). Steps 23 and 24 already prove the command station alone on the curves without changing D-440 |
| The command station's own RailSync input watching A1 (area A's P-1) | It proves A1 only; A2 "by pairing" leaves a dead A2 with a stalled train reading clear, which D-395 forbids. It uses a firmware path DCC-EX does not document and a CSB1 input, which D-587 excludes |
| Three opto readers on the command station (D-440 as written) | The firmware decodes packets on one pin only (IO32) [CS566 CommandStation-EX.ino:133-136]; D-589 PQ-116 (a) needs decoded packets. No 5 V for the optos either |
| EX-RAIL alone holding heads at Stop into an unproven district | D-581 wants the node itself to refuse; without tap 2 the node cannot |
| Moving the clock to software I2C and giving D21 to a second NmraDcc input | NmraDcc is one instance on one interrupt; D21 carries a pull-up; more change than the A12 pin-change input |
| RailSync from a dedicated output: command station A for RailSync only, B as main (R-b); an added EX-MotorShield8874 (R-c); whole oval on the booster (R-d) | R-b loses the programming track; R-c is a purchase, a third supply and every free header pin; R-d contradicts D-440 and D-567. From TS-MAIN a CS-MAIN fault drops every district, which fails toward stop |
| A1 = both mains, A2 = both bypasses | Each bus crosses the table; no node sits beside both ends; the south straight cannot be barred by one plug |
| Stop as a two-pole switch or relay in the 15 V leads (area A's S-a; Ron's earlier advice under Q-181) | Instant, but hand-built: the kit leads are cut, and no switch with a read 15 V DC 5 A rating is named. Kept as the fall-back if no mains stop with a Canadian mark is found |
| Stop as relays in the track outputs | Release returns DCC with every stored speed: against D-441 |
| Stop that also drops the node 12 V supplies | The nodes are the witnesses that every district is dead; dark nodes cannot report |
| Stock firmware in service; trips at 5000 mA or 3500/2250 mA | Powers on by itself, runs Wi-Fi, retries for ever; 3500 and 2250 leave 79 % and 93 % against a supply whose overload behaviour is unknown |
| A firmware fork with no retry at all | A fork to maintain; first see whether the handler's single re-power is acceptable (Q4) |
| Gold-contact low-force switches (area E's PC-B) in the circuit of 6.4 | **They cannot be combined:** the Omron SS-01 class is rated 0.1 A [OMRON] and that circuit puts 0.156 to 0.262 A through the contacts. Buying them means a different, undesigned circuit (Q7) |
| One or two 5 V regulators per node; one GST40A12 for four nodes | 2.57 A worst against 1.5 A; a reader short would reset the Mega; four nodes are 62 W on 40 W |
| Readers on SPI; a central reader supply | Settled by D-585; a central supply joins the boxes' 0 V |
| BD20s on hut 0 (main as written) | Against D-587; joins hut 0 to the track |
| USB hub, separate mouse, wireless keyboard | A hub is one more supply and failure point for no gain on the oval; a low-speed device cannot sit behind an isolator; a radio receiver conflicts with the wired-keyboard advice |
| The old 3 A Pi supply | USB limit 0.60 A |
| Hut 0 on 7.5 V or 12 V, or 5 V into its 5V pin | Section 4.5 |
| CAN adapter straight on the Pi | Only if it draws more than about 90 mA behind the isolator (U-17); needs D-267 and D-400 (3) amended |
| 14 AWG bus | Does not fit the track plugs; 16 AWG is ample at a 3 A trip |

**Disagreements between the area files, and how each was settled**

| Subject | The files said | Settled as | Basis |
|---|---|---|---|
| Districts for the first build | A: three with P-1. D: one first. B, E: three with a second input per node | Three, second input per node | D-440's own text (owner's arrangement, one-first advice not taken); D-581's own fallback; P-1 fails D-395 for A2 |
| Booster restore | A: reset button (D-589). D: amend to RailSync off then on | D-589 stands | The stored-speed worry is met by EX-RAIL's e-stop and power-off on a lost district latch, so no amendment is needed |
| Command station trip | A 3000 mA; E 3500 mA | 3000 | More margin against an unknown supply |
| Stop | A: DC two-pole. E: mains paddle switch | Mains paddle switch | No hand-built power wiring, leads uncut |
| Bus | A 16 AWG; E 14 AWG with pigtails | 16 AWG | Plug limit [DX-C]; fewer joints |
| DCC tap resistor | B: 1 kohm 1 W at the node. E: 2 x 510 ohm at the bus end | 2 x 510 ohm at the bus end | system-review L-49: the pair was unfused |
| RailSync resistor | 0.25 W or 0.5 W | 0.5 W | Either works (45 mW) |
| Point contacts | B: in hand, in the relay circuit. E: buy gold-contact types | In hand, behind the step 3 gate | The two fixes exclude each other (table above) |
| USB sockets | C: hub. E: keyboard with touchpad | No hub | BOS-1 is not in the oval, so three isolators and one keyboard fill four sockets |
| Insulated joiners | E: 32 | 16 | README: 16 gaps at 8 locations |
| Frog feed for T4 and T3 | B: run between boxes | From the turnout's own stock rails | The rails are already on the track side of the BD20 |
| MCP2515 crystal | D: unknown modules | 8 MHz | The order list names a discrete chip and an 8 MHz crystal |

---

## 12. What needs a new decision

Each as a question, with options and advice. S = SAFETY, M = MAJOR.

**Q1 (S, M). Where does the booster's RailSync come from on the test oval?** D-412 says a dedicated command-station output; D-440 uses both outputs; no shield was ordered. (a) From the CS-MAIN terminal strip through 1.8 kohm. (b) Give up the programming output. (c) Buy an EX-MotorShield8874. Advice: (a). It is card Q-183 PQ-111, which waits for the report.

**Q2 (S, M). How is each booster district proven live, and how does a signal refuse to clear into a dead one?** D-581 (b) cannot be met on this oval: with D-440 and D-567 every gap is a district boundary and all four facing signals lead across one (main's own check gives 8 errors). (a) D-581's fallback: a second DCC-presence input on each node for the straight it leads into, which also gives the Pi its proof of A1 and A2 (D-630) and replaces D-440's "CSB1-side reader". (b) The command station's RailSync input watches A1. (c) One district for the whole oval. Advice: (a), as the new card D-581 asks for, with A1 = north straight and A2 = south straight recorded in the same row.

**Q3 (S). What is the TRACK POWER STOP?** (a) A corded magnetic paddle switch on the mains side of the two 15 V supplies, with a USB lead to the command station that has no 5 V wire, and both KITT builds starting with power off. (b) A latching relay with DC contacts in both 15 V leads, same lead and builds. (c) Relays in the track outputs. Advice: (a), with (b) as the fall-back if no unit with a Canadian mark is found. (a) has no status contact, so D-574 PQ-501's stop indication would come from the command station dropping off USB and the nodes reporting every district dead: confirm that is acceptable. This is card Q-181 PAQ-1.

**Q4 (S). Is one brief re-power after a trip acceptable under D-441's "no firmware auto-retry"?** Stock DCC-EX cannot switch retry off; a handler stops it after one re-power of about one loop pass. (a) Accept, once the bench shows its length. (b) A KITT fork with the re-power line removed. Advice: (a) if step 20 measures it in milliseconds, else (b).

**Q5 (S). When are the KITT builds flashed?** D-553 (2) says later, not before the first power-on. The stock command station powers its output on at start, runs a Wi-Fi access point and retries for ever. (a) Record the reading: each board's first power-on is alone with nothing plugged into any output, and both KITT builds are flashed and bench-proven before any feeder or RailSync plug goes in. (b) Flash before the first power-on. Advice: (a); it keeps D-553 as answered.

**Q6. Trip currents.** 3000 mA (command station) and 2000 mA (booster), both outputs of a board sharing one figure. No option needed; recorded with the build PR approvals.

**Q7 (S, spending). Point contacts, only if the step 3 gate fails.** (a) Change the bracket so the switch is pressed by the link's over-travel, not against the spring, and test again. (b) Buy low-force gold-contact switches and commission a new logic-level contact circuit, with the route relay driven by transistors and its own bench proof. Advice: (a) first. Nothing to decide if the gate passes.

**Q8. The lead with no 5 V wire is hand-made.** Q-130 asks for certified products only. (a) Accept this one data lead, made from two breakouts, labelled, metered. (b) Find a stock cable sold as data-only and meter it. Advice: (a); it carries no power by construction.

**Q9 (spending). Approve the corrected order list (D-596).** Not on any order: Pi, M.2 HAT+, 27 W supply (Q-131: required), 9 V hut 0 supply (Q-132), stop, two power bars, CAN adapter and breakout (D-400: after a Canadian price is read), 4 Megas and shields, 7 more regulators, 8 G2R-2 relays, receivers, tap parts, second GST40A12, cords, fuses, RJ45 breakouts, adapters, keyboard with touchpad (PQ-118), USB-B lead, micro-HDMI cable, 3 BD20 (after the D-378 bench check), wire and strips. Advice: approve in two lots, first what one prototype node and the Pi side need, the rest after step 14.

**Q10 (M). Lamps per node.** (a) 12 signal lamps: a two-head facing signal, a one-head main signal, a one-head short-mast bypass signal, each one-head mast with an A plate (the D-396 count, corrected in the CROR review). (b) 27 lamps, three heads everywhere, 4 drivers, no spare lamp pin. Advice: (a) for the oval. The node pin table already fits it.

**Q11 (M). CAN cable pinout and link spec (JQ-14, JQ-15, waiting for the report).** Advice: S-9.7.1.1 pinout; the frame set, ids and timeouts of section 7.2; heartbeat from node to Pi only.

**Q12. Addresses and latch ids.** Turnouts 101 to 104, signals 11 to 43, latches 200 to 243, CAN ids as section 7.2. No decision sets them today. Advice: record them as the oval's numbers in the PR that first uses them.

Needs a main docs PR but no owner decision: five plugs (D-436 wording), the phase test, BD20s per D-587, the Pi setup text, the fixed device names.

---

## 13. UNVERIFIED, with the bench test that settles each

| # | Not known | Test | If it fails |
|---|---|---|---|
| U-1 | Which unit, if either, arrives as the booster; shipped version; board revision | Step 17 | Flash; both are flashed anyway |
| U-2 | Kit supply: maker, model, Canadian mark, 2 or 3 prong, floating output (seller page returned HTTP 429 on every try by three readers) | Step 15 | Replace with a marked, floating 15 V supply of 5 A or more |
| U-3 | Kit supply over-current behaviour | Step 20 | Lower MAX_CURRENT or change the supply |
| U-4 | RailSync resistor on the boards as shipped | Step 17; touch test after 10 minutes of RailSync | Keep the 1.8 kohm in any case |
| U-5 | TLP2361 input ratings (datasheet text not extractable) | Read the Toshiba sheet | Raise the external value, keeping 3 mA |
| U-6 | Board logic current at 15 V; thermal resistance | Meter; temperature at step 20 | Lower the trip |
| U-7 | Loco currents; CV29 analog bit; each decoder on steady DC | Programming track; current reading at the first run | Set CV29; raise the trip inside section 4.2 |
| U-8 | Rail resistance; real bus and feeder lengths | Coin tests, steps 23 and 26 | More feeders |
| U-9 | POWERTEC 71755: Canadian mark; stays off after release and after a mains cut | Label; step 11 | Q3 (b) |
| U-10 | Time from stop to dead rails (supply hold-up) | Step 19, timed | Q3 (b) if it is long enough to matter |
| U-11 | Length of the single re-power before the overload handler acts | Step 20 with a scope or the firmware log | Q4 (b) |
| U-12 | Reply lines of the new units to `<1 MAIN>`, `<0>`, `</ LATCH>` | Record at step 19, pin in tests | |
| U-13 | Whether an e-stop packet reaches a loco through the booster (the sniffer filters some packets from 5.6.2) | Step 26 | Rely on dead rails for A1 and A2; record it |
| U-14 | Whether the booster fires its RailSync handler at boot with RailSync present; whether its watchdog drops power on a hang | Step 21 | Script change; F26 stays with the stop |
| U-15 | What an unset latch id from 200 to 243 reads; default expander pin ranges | Step 22 | Move the id range |
| U-16 | Copies per accessory packet (3 or 4); which direction bit a node reads as thrown | Logic analyser at step 24; per turnout | Swap in the node table |
| U-17 | SH-C30G: current behind the isolator (limit about 97 mA), isolation rating, USB id, terminator switch, terminal order | Inline USB meter for an hour, listen-only, bus busy | Variant: straight on the Pi, with D-267 and D-400 (3) amended |
| U-18 | ADuM4160 rating; ADuM5000 input current; the 2107 as shipped against its published schematic | Read the Analog Devices sheets; inspect on arrival | |
| U-19 | Cooler, SSD and Pi currents; SSD size against the M.2 HAT+ (2230 or 2242 only) | `vcgencmd pmic_read_adc`, `get_throttled` under load; measure the SSD | Cut USB loads; another SSD |
| U-20 | CH340C supply net (3.3 V, not VBUS) on the boards as shipped; no serial number | Meter, unpowered; `udevadm info` | If on VBUS the no-5 V lead kills the link and Q3 must be reworked |
| U-21 | Whether the Pi re-finds a command station that starts after it, or returns after a stop, by a software reset alone | Power the device after the Pi; power-cycle it with the Pi up | Fixed order plus a manual re-plug become the written procedure |
| U-22 | AD002 stall, running and idle current, voltage range, power-on twitch | Step 10 | 2 A accessory regulator |
| U-23 | Servo travel time; relay release time with a flyback diode | Step 12, step 24 | Adjust the waits |
| U-24 | Microswitch in hand: maker, force, differential, contact material; Peco throw and spring force | Step 3 | Q7 |
| U-25 | Pin-change interrupts on A8 to A15 of the Mega (from the Arduino pin list through a search summary; datasheet not opened) | Read the ATmega2560 datasheet before the pin is drawn | Use D11 or D12 |
| U-26 | Processor load of two DCC edge streams plus three serial ports; which timer NmraDcc and the Servo library take | Step 14 | Shorter DCC-B windows; a lower reader baud |
| U-27 | Keep-alive timer and supervisor parts (two datasheet fetches refused today) | Read both sheets: supply range, clear input, trip level, output drive, package | No node board is laid out before this |
| U-28 | The contact circuit of 6.4 as a whole | Step 12 | Redesign before any node is built |
| U-29 | BD20 loop-back: frequency and turns needed against 8 mA sensitivity | One BD20 on the bench | More turns |
| U-30 | Which clock module was ordered; its address and pull-ups | Read the order line | |
| U-31 | Read distance through cork, tie and rail with metal behind a 25 mm tag; whether the readers are the Elechouse design; tag UID length | Step 13 | Tag mounting or anti-metal tags (D-584 JQ-11) |
| U-32 | Reader time per attempt; HSU reach and baud margin; reader current | Step 14 | 38400 baud; keep the 30 scale mph limit |
| U-33 | Isolated straight length (500 mm assumed) | Measure | Fewer or closer readers, with a recorded exception |
| U-34 | OKI efficiency at 12 V and derating in a closed box; R1SX output at light load | Full node current and box temperature at step 14; measure VCC2 before fitting the ISO1042 | Vent or derate |
| U-35 | G2R-1-E normally-closed contact rating; G2R pin pattern | Omron sheet | The rule that only K-FE makes or breaks frog current already covers it |
| U-36 | GST40A12 and Pi supply marks; adapter and plug ratings; 20 AWG cable rating (D-566) | Labels and sheets on purchase | |
| U-37 | KS0002 current; KS0006 header positions for D14 to D21 and D50 to D53 | Inspect one of each | |
| U-38 | LED parts and resistor values; TSAL6200 forward voltage; beam range, sunlight, crosstalk | Choose and read; bench the beams | |

---

## Source keys

| Key | Source |
|---|---|
| A, B, C, D, E | The five fact files in this folder; section numbers are theirs. Each lists its own sources and what it could not read |
| README, installation.md | KITT-main at 53ca07c: kitt/layouts/oval-4x8/README.md, docs/om/installation.md |
| SELL-1, SELL-2 | https://dccsc.ca/products/item-csb1-cp ; https://dccsc.ca/pages/csb1-software (read by area A through a page summariser) |
| KC | https://github.com/DCC-EX/EX-CSB1 commit 1551b3c, RevB KiCad files (pad nets read by area A) |
| CS566 | https://github.com/DCC-EX/CommandStation-EX tag v5.6.6-Prod, and v5.6.7-Prod by file comparison |
| DRV | TI DRV8874 datasheet SLVSF66A, https://www.ti.com/lit/ds/symlink/drv8874.pdf |
| DX-C | https://dcc-ex.com/ex-commandstation/rtr-connecting.html : plugs take 16 to 28 AWG |
| JACK | https://www.lcsc.com/product-detail/C381116.html (search summary only) |
| RPI-DOC, RPI-PSU | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html ; https://www.raspberrypi.com/products/27w-power-supply/ |
| 2107 | https://www.adafruit.com/product/2107 and the maker's schematic on GitHub (area C) |
| OMRON | https://omronfs.omron.com/en_US/ecb/products/pdf/en-ss.pdf |
| PT | https://powertecproducts.com/71755-120v-9a-on-off-magnetic-paddle-switch-with-standard-cords |

Tried again for this document and not read: https://dccsc.ca/products/csb1-p (HTTP 429), the Nexperia 74HC123 datasheet (HTTP 403), a Microchip supervisor datasheet (no text extracted), the Arduino SoftwareSerial page (empty; its pin list reached only through a search summary).
