> DRAFT saved 09:51 UTC 2026-12-24 (02:51 Vancouver 2026-12-24, UTC-7) by Ron XXIII after revision round 1. Two Fable agents are trying to break it (D-683). Do not build, buy or quote from it.

# KITT test oval: the system definition

Written 2026-12-23 (Vancouver; 2026-12-24 UTC) for Ron, in answer to D-683 and D-685. Paper check only. Nothing was bought, built, wired, flashed, powered, posted or edited in a repository (D-215 as amended by D-451).

**Answer to D-683 in four sentences.** The parts and decisions as they stand today do NOT work together as one system: the five area checks found 44 places where something decided or listed cannot work (11 + 9 + 10 + 7 + 7), and putting the five side by side showed more, for example that two of the areas' own fixes exclude each other (section 11). This document defines one system that does work together on paper, using every part already bought. It needs 13 decisions or records from the owner (section 12), none of which reverses a safety decision, and it rests on 44 facts that nobody could read or measure before the command stations arrive (section 13), each with the bench test that settles it. It is not proof: 8 of the 16 programs it needs are not written, 7 more must change, the turnout node still has six part lines that could not be named from a sheet and brackets that are not drawn, and no test with power is possible before January.

**Revision 2 (2026-12-23).** A first review round raised 59 findings (4 blocking). Every one is answered in the design itself; section 14 lists each with the change and where it is, and section 15 says where the fix differs from the one proposed. The largest changes: track power now comes on only through one EX-RAIL sequence, every stop is latched against motion until a person clears it, the build order runs on reviewed stage builds, and the node parts list says plainly what is still open.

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

1. Track power comes on only on a person's command at the Pi, through one EX-RAIL sequence that proves every district live before it reports success. Both boards start with every output off, and the command station starts STOPPED.
2. A turnout is thrown only by a DCC accessory packet from EX-RAIL on the command station (D-228), only when its IR beams are clear (D-204), and a train moves through it only after the node's two contacts prove the points and that proof has reached EX-RAIL as a fresh "lined" latch (D-249, D-587).
3. A block counts clear only on a fresh report from its detector through its node; a dead district, a silent node, an unlined turnout or a stopped Pi makes its blocks occupied (D-395, D-567 JQ-5, D-587).
4. A signal shows a proceed aspect only when EX-RAIL sends it fresh and the node's own checks agree, including that the district the signal leads into is live. EX-RAIL moves a train toward a head only after the node has reported that head showing proceed. Trains and hand driving follow the signals (D-626); hand driving is from the Pi's Throttle only, speed capped (D-635).
5. Any trip, any lost district, a stopped Pi or the TRACK POWER STOP ends with every loco at speed 0, every district off and the system STOPPED: no stored speed and no waiting route can move anything. Motion returns only by two separate commands from a person, "clear stop" and then "power on" (D-441, D-670).
6. RFID reads identify a loco and its direction at each block end (D-409).

### 1.3 What it cannot do yet, stated plainly

- No lap of the oval until the B5/B6 shorts are fixed and recorded (D-323). Until then the A2 plug stays out and the south straight is dead.
- Nothing in items 1 to 6 runs from main today. Section 7 lists 8 programs to write and 7 to change.
- Three blocks have no detector: 3 BD20 are in hand for 6 blocks.
- The Megas, most node parts, the Pi, the CAN adapter and several supplies and leads are not ordered (section 3).
- The turnout node cannot be ordered or assembled yet: six of its part lines are named by requirement only, and its brackets are not drawn (section 3).
- It does not protect a person from mains on the rails (section 9.3).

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

Each district therefore has at least two independent proofs: CS-MAIN four, A1 two (TC-01, TC-02), A2 two (TC-03, TC-04). How the Pi turns several proofs into one district latch is rule 6 of section 7.6.

Each CS-MAIN arm runs from the panel to the curve feeder and then on to both node boxes at that end of the table (T1 and T4 in the west, T2 and T3 in the east, about 1.1 m apart), so every tap pair is under 0.5 m long (lengths in section 6.1).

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

**Stated plainly: the turnout node is a design with open parts, not a buildable list.** Sections 3.3, 3.5 and 3.6 name every part the node needs, but six lines are still TO SELECT because no maker sheet could be read (items 31, 34a, 44, 46, 47, 48; U-35, U-38, U-41, U-42), item 48a is not designed, and the timer and supervisor (items 33, 33a) are named from product pages with their component values still open (U-27). No node board is laid out and no node part beyond one prototype set is ordered until those lines carry a part number read from a sheet.

### 3.1 Track power and stop

| # | Part | Qty | Exact part | State | Note |
|---|---|---|---|---|---|
| 1 | Command station and booster | 2 | DCC-EX EX-CSB1, kit csb1-cp: board, OLED, mounting plate, pack D (4 wood screws), pack E (2 green track plugs, 1 black RailSync plug, puller, screwdriver) [SELL-1] | ORDERED, due 2027-01-04 to 2027-01-12; $407.38 CAD for two (D-687) | Same hardware; "booster version" is a firmware configuration only [SELL-1, SELL-2]. Which box is which: U-1. **Pack E contents UNVERIFIED (U-43):** the seller page was read only through a summariser and returned HTTP 429 to three later readers; the order confirmation names packs D and E without contents. Plugs are counted at step 17. Spare if one is missing: Phoenix MC 1,5/2-ST-3,5 (from the repo part file ex-csb1.toml, not read at the maker) |
| 2 | 15 V 5 A supply | 2 | In the kit; maker, model, mark, earthing unknown | ORDERED | U-2, U-3. Leads are never cut |
| 3 | TRACK POWER STOP | 1 | **Candidate, part not confirmed:** POWERTEC 71755 magnetic paddle switch, 120 V 9 A, corded plug and one socket, 14 AWG SJT cord; $35.99 USD before tax [PT] | TO BUY | The page claims UL approval and shows no Canadian mark; it does not say the switch stays off after a mains cut (U-9). If the label or step 11 fails, the plan is Q3 (b). No alternative with a Canadian mark could be named from a page that was read |
| 4 | Two-outlet tap for the stop's socket | 1 | Listed two-outlet grounding tap with no cord, 15 A, Canadian mark | TO BUY | Replaces the switched bar. The stop has one socket and two 15 V supplies must share it. Whether a cordless tap on a corded switch meets the office rule is U-39 |
| 5 | Always-on bar | 1 | 8 outlets with spaced positions for plug-top supplies, 15 A, own breaker, Canadian mark | TO BUY | D-242. Six loads (section 4.1) and two free outlets |
| 5a | Plug-in GFCI for the tool outlet | 1 | Listed plug-in GFCI adapter, 15 A, Canadian mark | OPTION, not decided (Q13) | Section 9.3 |
| 6 | Terminal strip TS-MAIN | 1 | Screw barrier strip, 6-way, 10 A or more, with two jumper combs (one 3-way, one 2-way) | TO BUY | Terminal use drawn in section 6.1 |
| 6a | Terminal strips TS-A1, TS-A2, TS-PROG | 3 | Screw barrier strip, 4-way, 10 A or more, with two 2-way jumper combs each | TO BUY | Two positions red, two black |
| 6b | Tap resistor strips | 8 | Screw barrier strip, 2-way, one per DCC tap, at the bus end | TO BUY | Each holds the two 510 ohm resistors of one tap |
| 6c | Bus joints | 1 lot | 6 insulated splice connectors rated for 16 AWG stranded (two CS-MAIN tees, the A1 and A2 tees), solder and heat-shrink for 20 AWG feeder to 16 AWG bus joints | TO BUY | Rating to read on the pack |
| 7 | RailSync resistor | 1 + 1 spare | 1.8 kohm 0.5 W metal film | TO BUY | Section 4.6 |
| 8 | Bus wire | 15 m of pair | 16 AWG stranded, red and black | TO BUY | Arithmetic in section 6.1. The track plugs take 16 to 28 AWG, with 18 to 22 AWG suggested [DX-C; ex-csb1.toml]; 14 AWG does not fit |
| 8a | Plug tails | 1 m of pair | 18 AWG stranded, red and black | TO BUY | A 0.15 m tail from each green plug to its strip if 16 AWG with a ferrule will not enter the plug |
| 9 | Feeder and frog wire | | 20 AWG feeders (D-566; cable rating to be read when bought); 18 AWG frog wire; 22 AWG twisted pair for taps and RailSync | TO BUY | |
| 10 | BD20 block detector | 6 | NCE BD20 | 3 IN HAND, 3 TO BUY the day step 19a passes | Blocks without a detector count occupied |
| 11 | Insulated joiners | 16 + spares | Code 100 | in hand or to buy: not recorded | 8 locations x 2 rails |
| 12 | Closure rail bonds | 8 | 24 AWG flexible | TO BUY | D-567 JQ-7 |

### 3.2 Pi side

| # | Part | Qty | Exact part | State | Note |
|---|---|---|---|---|---|
| 13 | Raspberry Pi 5 16 GB, M.2 HAT+ | 1 | CanaKit PI5-16GB, RSP-M2HAT | APPROVED (D-401); order not recorded | SSD and cooler reused only after H6 |
| 13a | microSD card | 1 | 32 GB or more, A2 class | TO BUY | Install medium, and the boot medium if the old SSD fails H6 or is longer than 2242 (U-19) |
| 13b | Active Cooler | 1 | Raspberry Pi Active Cooler | TO BUY as the fall-back | Used if the old cooler fails H6 |
| 14 | Pi supply | 1 | Raspberry Pi 27 W USB-C, 5.1 V 5.0 A [RPI-PSU] | APPROVED "unless the old supply passes H6" | Required, not optional (section 4.4) |
| 15 | USB isolator | 3 used, 1 spare | Adafruit 2107 | ORDERED (D-686) | Switch on each set to FULL speed. Bare boards: each goes on four standoffs under an insulating cover (item 15a) |
| 15a | Isolator mounting | 3 sets | M2.5 nylon standoffs and a clear insulating cover or heat-shrink sleeve over each board, connectors left free | TO BUY | A stray strand or a board resting on a screw would bridge the only barrier between the track and the Pi |
| 16 | Pi to isolator lead | 3 used | USB-A to Micro-B, about 1 m | ORDERED (4) | |
| 17 | No-5 V lead | 2 | USB-A plug to USB-C plug, USB 2.0, 0.5 m or less, D+ and D- twisted together, GND and shell connected, **5 V (VBUS) conductor absent**. One labelled "CS ONLY, NO 5 V" (service), one labelled "BENCH, NO 5 V" (flashing either board from the bench PC) | TO BUY and make | Closes D-686's open point (Q8) |
| 17a | Breakouts for item 17 | 2 + 2 | USB-A **plug** (male) breakout; USB-C **plug** (male) breakout with D+ and D- brought out (many USB-C plug breakouts bring out power only: check before buying) | TO BUY | |
| 18 | Isolator to hut 0 lead | 1 | USB-A to USB-B, 1 m, new | TO BUY | The old lead carried the fault |
| 19 | CAN adapter | 1 | DSD TECH SH-C30G with its USB-A to USB-B lead | APPROVED (D-400); not ordered | Listen-only support, current behind the isolator, terminator: U-17. Checked on arrival before any node is built around it |
| 20 | RJ45 screw breakout | 1 | RJ45 socket to screw terminals, shell pin left unconnected | TO BUY | At the adapter |
| 21 | Keyboard | 1 | Wired USB keyboard with built-in touchpad | TO BUY | One device, so the Pi's four sockets are enough and no hub is needed |
| 22 | Micro-HDMI to HDMI cable; display | 1 | | cable TO BUY; display IN HAND (H6 not done) | Fall-back if the display fails H6: any HDMI monitor with a Canadian mark; the host decides which. Cord type (2 or 3 prong) recorded at step 15 |
| 23 | Hut 0 Mega and sensor shield v1.3 | 1 | Arduino Mega 2560 (genuine) | IN HAND; pin test passed 2026-12-16 | H6 applies before power |
| 24 | Hut 0 supply | 1 | Regulated 9 V DC, 1 A, two-prong, Canadian mark, 5.5 x 2.1 mm centre positive | TO BUY (Q-132) | Section 4.5; floating output metered at step 15 |

### 3.3 Each turnout node (x4)

| # | Part | Per node | Oval | Exact part | State |
|---|---|---|---|---|---|
| 25 | Controller | 1 | 4 + 1 bench | Keyestudio KS0002 Mega 2560 R3 | APPROVED, not ordered. The fifth is the second CAN node of step 14 |
| 26 | Shield | 1 | 4 | Keyestudio KS0006; power jumper removed, blue terminal empty | APPROVED, not ordered |
| 27 | Servo | 1 | 4 | Adeept AD002 | IN HAND (8) |
| 28 | Point contacts | 2 | 8 | The change-over microswitches in hand, "5 A 250 V" | IN HAND (16); gate test in section 10 step 3 |
| 29 | Frog relays K-RT, K-FE | 2 | 8 | Omron G2R-1-E DC5 | APPROVED (10 on the order list) |
| 30 | Keep-alive relay K-KA, servo relay K-SV | 2 | 8 | Omron G2R-2 DC5 | TO BUY |
| 31 | Relay sockets, screw terminal | 4 | 16 | Omron P2RF series: 5-pin type for G2R-1-E, 8-pin type for G2R-2 | TO SELECT: series named from memory; the exact type for the 16 A "-E" relay must be read on the Omron sheet (U-35) |
| 32 | 5 V regulators | 3 | 12 + 1 spare | Murata OKI-78SR-5/1.5-W36-C | 5 APPROVED; 8 more for the oval |
| 33 | Keep-alive timer | 1 | 4 + 1 | TI CD74HC123E (PDIP-16): 2 V to 6 V, retriggerable, a LOW on its reset pin ends the output pulse, output 5.2 mA [HC123] | TO BUY. Pulse-width formula and the R and C values: sheet not extractable, set at step 14 for 100 ms (U-27) |
| 33a | Undervoltage cut-off | 1 | 4 + 1 | TI TL7705ACP (PDIP-8): threshold 4.55 V typical, accuracy 2 %, so 4.46 V to 4.64 V; active-low and active-high outputs [TL7705] | TO BUY. Its active-low output goes to the timer's reset pin with a 10 kohm pull-up. Supply range, output current and the timing capacitor: sheet not extractable (U-27) |
| 34 | Small MOSFET | 6 | 24 + 6 | 2N7000 | on the order list (30): enough |
| 34a | Coil MOSFET for K-FE and K-RT | 2 | 8 + 2 | Logic-level N-MOSFET in TO-220 or TO-92, on-resistance 0.5 ohm or less at 4.5 V gate, 30 V or more | TO SELECT (U-41). Section 6.4 gives the reason |
| 35 | DCC taps | 2 | 8 | Each: 6N137, 2 x 510 ohm 0.5 W, 1N4148, 1 kohm pull-up, 0.1 uF | TO BUY |
| 36 | IR beams | 3 | 12 | Vishay TSSP4038 receiver, TSAL6200 emitter, 180 ohm | emitters APPROVED; receivers TO BUY |
| 37 | RFID readers | 3 | 12 | PN532 V3 | ORDERED (15), 10 due 2027-01-05 |
| 38 | RFID tags | | 50 | 25 mm S50 1K stickers | ORDERED, due 2026-12-29 |
| 39 | CAN controller | 1 | 4 + 1 bench | MCP2515-I/P, 8 MHz crystal ABL-8.000MHZ-B2, 2 x 22 pF | APPROVED |
| 40 | CAN transceiver | 1 | 4 + 1 bench | TI ISO1042BDWR on a wide SOIC-16 adapter | chip APPROVED; adapter TO BUY |
| 41 | Isolated DC-DC | 1 | 4 + 1 bench | RECOM R1SX-0505-R on an adapter, 270 ohm 0.25 W preload | chip APPROVED; adapter and resistor TO BUY |
| 42 | RJ45 | 2 | 8 + 2 bench | RJ45 breakout with 2.54 mm pins, shell pins left unconnected (the Wurth 615008144221 does not fit perfboard) | TO BUY |
| 43 | Lamp drivers | 2 | 8 | Toshiba TBD62083APG | APPROVED (10) |
| 44 | Lamps | 16 | 64 | 3 mm LEDs, one series resistor each | TO SELECT (U-38): colour, forward voltage and resistor value not chosen |
| 45 | Fuse, 12 V input | 1 | 4 + spares | 2 A fast blow, 5 x 20 mm | TO BUY |
| 45a | Fuse block | | 2 | 2-way 5 x 20 mm fuse block with screw terminals, one at each 12 V supply | TO BUY |
| 46 | 5 V resettable fuses | 6 | 24 + 6 | Radial-lead polymer resettable fuse, 16 V or more: 1.1 A hold (servo), 0.75 A hold (readers), 0.5 A hold x 3 (contact feed, lamps, BD20 V+), 0.25 A hold (IR) | TO SELECT (U-42). The contact-feed fuse must be 1.2 ohm or less after a trip (section 6.4) |
| 47 | Reverse-polarity diode | 1 | 4 | Schottky, 3 A, 40 V, axial | TO SELECT (no sheet read) |
| 48 | Plugs and headers | 1 set | 4 | Section 6.6: five families | TO SELECT by family; part numbers not read |
| 48a | Box, servo bracket, switch bracket, springy link | 1 set | 4 | Not designed. The bracket is drawn after step 3 measures the tie-bar throw and switch forces | TO DESIGN; steps 5 to 7 cannot start before it |
| 49 | Clock (D-555) | TC-01 only | 1 | The one module ordered from Adafruit | ORDERED; model not recorded (U-30) |

### 3.4 Shared by the nodes

| # | Part | Qty | Exact part | State |
|---|---|---|---|---|
| 50 | 12 V supply PSU-A, PSU-B | 2 | MEAN WELL GST40A12-P1J, 12 V 3.34 A, C14 inlet | 1 APPROVED; second decided (D-633), purchase not recorded. Output to earth metered at step 15 (U-36) |
| 51 | IEC C13 cord | 2 | Canadian mark | TO BUY |
| 52 | Barrel socket to screw adapter | 2 | 5.5 x 2.1 mm, rated 3.34 A or more | TO BUY; rating to read |
| 53 | Cat5e patch leads | 2 + 2 + 1 spare | **Unshielded (UTP)**, straight-through: 2 m x 2 (adapter to TC-01, TC-02 to TC-03), 3 m x 2 (TC-01 to TC-02, TC-03 to TC-04), one 3 m spare | TO BUY |
| 54 | CAN terminator | 1 + spare | 120 ohm 0.25 W across pins 1 and 2 of an RJ45 plug, made from a cut UTP patch lead (no crimp tool needed) | TO BUY and make |

### 3.5 Node board and small parts (per node; oval = x4 plus one bench set)

| # | Part | Per node | Note |
|---|---|---|---|
| 55 | Perfboard, 2.54 mm, about 100 x 160 mm | 1 | Layout rule in section 6.4: two empty rows between any track-side net and any node net |
| 56 | IC sockets | DIP-8 x 3 (two 6N137, TL7705A), DIP-16 x 1 (HC123), DIP-18 x 3 (MCP2515, two TBD62083) | |
| 57 | Flyback diodes | 4 | 1N4148, one across each relay coil |
| 58 | Contact wetting resistor | 1 | 100 ohm 1 W |
| 59 | Resistors, 0.25 W | 10 kohm x 12, 4.7 kohm x 3, 1 kohm x 3, 330 ohm x 2, 180 ohm x 3, 270 ohm x 1 | Values from sections 5 and 6 |
| 60 | Capacitors | 0.47 uF x 2, 0.1 uF x 8, 22 pF x 2, timer capacitor x 1 (value at step 14) | |
| 61 | Header pins, sockets, M3 standoffs, 5 V link (2-pin header and jumper, labelled "5V LINK") | 1 set | |

### 3.6 Node cabling (oval totals, (E))

| # | Cable | Arithmetic | Buy |
|---|---|---|---|
| 62 | Reader lead, 4-core shielded | 12 readers x 0.8 m at most = 9.6 m | 12 m |
| 63 | BD20 lead, 4-core 24 AWG | 6 detectors x 1.1 m at most = 6.6 m | 8 m |
| 64 | Contact lead, 4-core 24 AWG | 4 x 0.3 m = 1.2 m | 2 m |
| 65 | 12 V feed, 18 AWG pair | 4 nodes x 3 m at most = 12 m | 15 m |
| 66 | IR lead, 6-core 24 AWG | 4 x 0.3 m x 3 beams, in one 6-core per node = 1.2 m | 3 m |
| 67 | Lamp lead, 20-way ribbon with IDC sockets, and one small lamp terminal board per node | 4 x 0.5 m = 2 m | 3 m, 8 sockets |

### 3.7 Tools and test equipment

| # | Item | Needed at step | State |
|---|---|---|---|
| 68 | Multimeter with AC volts, ohms to 20 Mohm, 10 A range | all | in hand: to confirm at step 1 |
| 69 | AVR ISP programmer (USBasp class or a spare Mega as ISP) with a 6-pin lead | 14 (fuse 0xFC and bootloader on each node Mega, before its shield and MCP2515 are fitted) | TO BUY |
| 70 | 5 V USB-serial adapter | 13 (one PN532 from the bench PC) | TO BUY |
| 71 | Bench supply, 0 to 15 V, current limit and current reading, 3 A or more | 10, 12, 14, 22b | TO BUY or borrow: not recorded |
| 72 | Servo pulse source (a spare Mega running a sweep sketch) | 10 | the bench Mega of item 25 |
| 73 | Power resistors: 3.9 ohm 100 W, 5.6 ohm 50 W, 2.5 ohm 100 W, 47 ohm 5 W | 20 (arithmetic there) | TO BUY |
| 74 | Spring balance or small weights to 200 g; 0.5 mm feeler gauge | 3, 5 | TO BUY |
| 75 | Logic analyser, 8 channels, 1 MHz or more, or a scope | 14, 20, 21, 24, 28 (U-11, U-16) | TO BUY or borrow |
| 76 | Inline USB current meter | U-17, U-18 | TO BUY |
| 77 | Bench PC with the CH340 driver, never the Pi | 13, 14, 18 | in hand: to confirm |
| 78 | 1 kohm 0.5 W resistor on two clip leads | 25, 27 (phase test) | TO BUY |
| 79 | Dead-short lead, 16 AWG, 0.3 m, with a switch | 20, 21 | make |

Lines to drop from the 2026-12-21 order list: the central 5 V 2 A reader supply, the SG90-class servos, the 13 PN532 and Olimex tags (already ordered elsewhere), reed contacts, the 2N7000 as the keep-alive switch, the switched bar [B C-2, C-5; E CW-6]. Its allowance lines "Terminals, headers, perfboard, standoffs", "Flyback and clamp diodes" and "Reader wiring and connectors" are replaced by 3.5 and 3.6.

---

## 4. Power

### 4.1 Mains tree

```
Wall duplex outlet (15 A)
 +- first half:  Always-on bar (8 outlets, 15 A breaker)
 |                +- Pi 27 W supply
 |                +- Display
 |                +- Hut 0 9 V supply
 |                +- PSU-A (12 V, nodes TC-01 and TC-04)
 |                +- PSU-B (12 V, nodes TC-02 and TC-03)
 |                +- Bench PC (when in use)
 |                +- two outlets free
 +- second half: TRACK POWER STOP (its own plug) -> (its one socket) -> two-outlet tap
                                                    +- Command station 15 V supply
                                                    +- Booster 15 V supply
```

**Stop: part not confirmed** (item 3, U-9). Everything in sections 8 and 9 that says "the stop" assumes a switch that opens both 15 V supplies and stays open after a mains cut until ON is pressed; steps 11 and 17 prove it, and Q3 (b) is the plan if they fail.

No power bar is fed from another power bar: the stop plugs into the wall, not into the always-on bar. Series-connected bars are outside what such bars are listed for and are commonly barred by office fire rules (from knowledge of the listing standard for power bars; the Canadian wording was not read, U-39). The two-outlet tap on the stop's socket is to be checked against the same rule.

Mains load: 2 x 75 W + 25.5 W + 2 x 40 W + 9 W = 264.5 W, plus the display and bench PC (labels not read). 264.5 / 120 = 2.2 A before those and losses, against 15 A. Load on the stop: 150 W / 120 V = 1.25 A against 9 A (14 %).

The stop cuts track power only. The Pi, hut 0 and the nodes stay up so that the nodes go on reporting dead districts and the Pi can show what happened. Pulling the stop's plug from the wall is the fall-back if its contact welds (F35).

### 4.2 Every DC supply and its loads

| Supply | Output | Protection | Connector at the load | Wire | Loads | Budget | 0 V domain |
|---|---|---|---|---|---|---|---|
| Kit supply 1 | 15 V 5 A | Supply's own limit (behaviour UNVERIFIED, U-3: if it folds back before the firmware trips, the board restarts STOPPED and off, F37); board reverse-polarity FET; firmware trip | Its own barrel plug into command station J201 (5 A, 24 V jack [JACK]) | Supply's own lead, uncut | CS-MAIN 3000 mA trip, CS-PROG 250 mA idle trip, logic about 0.15 A (estimate) | 3.00 + 0.25 + 0.15 = 3.40 A = 68 % | T1, floating |
| Kit supply 2 | 15 V 5 A | As above | Its own barrel plug into booster J201 | uncut | A1 2000 mA, A2 2000 mA, logic 0.15 A | 2.00 + 2.00 + 0.15 = 4.15 A = 83 % | T2, floating |
| PSU-A | 12 V 3.34 A, hiccup above 105 % | 2 A fast fuse per node at the supply end. It protects the 18 AWG feed and the regulators; it does not separate the two nodes (F12) | Barrel socket adapter to a 2-way fuse block (item 45a); 2-pin 5.08 mm plug at each node | 18 AWG pair, up to 3 m | TC-01, TC-04 | typical 2 x 5.8 = 11.6 W (29 %); worst 2 x 15.6 = 31.2 W (78 % of 40 W) | N-A, must float: metered at step 15 |
| PSU-B | as PSU-A | as PSU-A | as PSU-A | as PSU-A | TC-02, TC-03 | as PSU-A | N-B, must float: metered at step 15. PSU-A and PSU-B are never joined: each pair of nodes is its own island |
| Pi 27 W | 5.1 V 5.0 A | Pi's own limits | Fixed USB-C lead, 1.2 m | fixed | Pi, SSD, cooler, USB sockets | USB and fan limit 1.6 A [RPI-DOC]; section 4.4 | P |
| Hut 0 supply | 9 V 1 A regulated | Mega's own regulator | 5.5 x 2.1 mm into the Mega barrel jack | supply's lead | Mega 0.075 A (estimate) + one lamp 0.015 A | 0.09 A; regulator heat 3.2 V x 0.09 A = 0.29 W against 0.77 W [C 5.1] | H, must float: metered at step 15 |

As shipped the trips are 5000 mA per output [CS566 MotorDrivers.h:109-111], so the booster could ask 10.15 A and the command station 5.40 A from a 5 A supply through a 5 A jack. The KITT builds set `MAX_CURRENT 3000` (command station) and `MAX_CURRENT 2000` (booster). Until those builds are flashed no feeder is plugged in.

Driver heat check [DRV]: P = I x I x 0.2 ohm x 1.25. At 3 A: 2.25 W; at 2 A: 1.0 W. At the datasheet example's 35 degC/W, 3 A continuous is a rise of about 79 degC: the 3000 mA figure is a trip level, not a running level. Expected running load is one or two HO locomotives, under 1.5 A in all (loco currents UNVERIFIED, U-7).

### 4.3 Inside one node: three 5 V rails from 12 V

| Rail | Regulator | Switch | Loads | Typical | Peak or fault |
|---|---|---|---|---|---|
| Logic | OKI no. 1 | none, always on; to the Mega's 5V pin through the removable "5V LINK" (rule in 6.3) | Mega, shield LEDs, MCP2515, ISO1042 side 1, R1SX, two 6N137, TSSP4038 x3, IR emitters, K-KA and K-SV coils, timer, BD20 V+ and loop-back, clock, pull-ups | 0.39 A | 0.61 A (41 % of 1.5 A) |
| Accessory | OKI no. 2 | K-KA contact (keep-alive); servo also behind K-SV contact (D6) and a 1.1 A resettable fuse | Servo, 16 lamps, K-FE and K-RT coils, contact wetting resistor | 0.34 A | 1.42 A with a stalled servo, all lamps and both coils (95 %) |
| Readers | OKI no. 3 | 0.75 A resettable fuse | Three PN532 | 0.25 A | 3 x 0.181 = 0.543 A |

Sums [B 4, with 0.02 A added for the second 6N137]: typical 0.39 + 0.34 + 0.25 = 0.98 A at 5 V = 4.9 W; at 85 % efficiency (assumed) 5.8 W at 12 V. Worst 0.61 + 1.42 + 0.543 = 2.573 A = 12.87 W; 12.87 / 0.85 = 15.1 W; plus 0.5 W in the input diode = 15.6 W = 1.30 A at 12 V, 65 % of the 2 A fuse. If the measured AD002 stall is above 1.08 A the accessory regulator must be a 2 A part (U-22).

Every 5 V feed that leaves the box has its own resettable fuse, because each OKI limits only at 2.5 to 5.0 A [B] and the 2 A input fuse does not see a 5 V soft fault (3.5 A x 5 V = 17.5 W is 1.5 A at 12 V):

| Feed leaving the box | Rail | Carries | Fuse hold | Wire |
|---|---|---|---|---|
| Servo | Accessory, behind K-SV | up to 1.08 A stalled | 1.1 A | servo lead |
| Readers (three) | Readers | 0.543 A peak | 0.75 A | 4-core shielded |
| Contact feed (+5 V to SW-N, and through the contacts to both frog relay coils) | Accessory | 0.262 A | 0.5 A, and 1.2 ohm or less after a trip | 4-core 24 AWG |
| Lamps (common +5 V of the lamp lead) | Accessory | 16 lamps x 0.015 A = 0.24 A (lamp current assumed, U-38) | 0.5 A | 20-way ribbon |
| BD20 V+ (two detectors) | Logic | under 0.05 A (not published; measured at step 19a) | 0.5 A | 4-core 24 AWG, up to 1.1 m |
| IR emitters and receivers | Logic | 0.02 A + 3 x 0.005 A = 0.035 A | 0.25 A | 6-core 24 AWG |

The fuse parts are TO SELECT (U-42): hold current, resistance and voltage rating must be read from the maker's sheet, which could not be extracted today.

Brown-out: each node Mega has its extended fuse written to 0xFC (4.3 V) by ISP at the bench (D-633), before its shield and MCP2515 are fitted, because the 6-pin ISP header carries the same pins as the MCP2515 (D50 to D52). The supervisor (TL7705A, 4.46 V to 4.64 V) opens the keep-alive above that level. The ATmega's own 4.3 V level has a tolerance that was not read; step 14 ramps the rail down and requires the keep-alive to open first.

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
| Short-circuit loop, CS-MAIN at 3000 mA | Needs 15 V / 6 A = 2.50 ohm or less. Driver 0.25 ohm hot; bus 2 x 2.45 m x 0.0132 = 0.065 ohm (the arm now runs on to the node boxes, but the feeder leaves it at 1.15 m: 0.03 ohm to the feeder); feeder 2 x 0.3 m x 0.0333 = 0.02 ohm | 2.50 - 0.25 - 0.03 - 0.02 = 2.20 ohm left for at most 2.2 m of rail, joints and the coin. Rail resistance UNVERIFIED (U-8); proven by the coin test |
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
| N-A, N-B | TC-01 with TC-04 and PSU-A; TC-02 with TC-03 and PSU-B | Must float. PSU-A and PSU-B are Class I (C14 inlet, earth pin used); "output not connected to earth" comes from a repo part note, not from a reading at source, so step 15 meters it (U-36) |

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

Rules that keep the tables true: no wire between the two boards' 0 V or supplies; no USB lead on the booster in service; no USB from the Pi to any node, and no USB lead of any kind into a node while its 5V LINK is in (6.3); no layout wiring on the Pi's 40-pin header, where the M.2 HAT+ is the one thing fitted (D-267); the adapter's "isolated +5 V" terminal left open; hut 0 connects to nothing at the track or the nodes; the node 12 V supplies feed nodes only; every Cat5e lead is unshielded and every RJ45 shell pin is left unconnected, so no screen joins two boxes; each isolator sits on standoffs under an insulating cover; on a node board two empty perfboard rows (5 mm) separate any track-side net from any node net (6.4); no track-side plug can seat in a node-side socket (6.6).

These tables say what is isolated from what. They do not make the layout safe to touch with mains on a rail: section 9.3.

---

## 5. Data links

| # | Link | From (connector) | To (connector) | Medium, length (E) | Level, speed | Protocol | Address or name |
|---|---|---|---|---|---|---|---|
| L1 | Pi to command station | Pi USB socket 1 (labelled) through 2107 no. 1 (Micro-B in, USB-A out) | Command station J114 USB-C | Ordered 1 m lead, then the 0.5 m VBUS-open lead | USB full speed; CH340C; 115200 8N1 | DCC-EX text commands | `/dev/kitt/csb1`, udev rule keyed on the Pi socket path (the CH340C has no serial number, U-20); identity check before the first write (D-545) |
| L2 | Pi to CAN adapter | Pi USB socket 2 through 2107 no. 2 | SH-C30G USB-B | 1 m + the adapter's 1 m lead | USB full speed; gs_usb | SocketCAN | interface `kittcan0`, brought up listen-only at 125 kbit/s, checked at every start. The adapter's firmware must offer listen-only: not stated on the maker page, checked on arrival (U-17) |
| L3 | Pi to hut 0 | Pi USB socket 3 through 2107 no. 3 | Hut 0 Mega USB-B | 1 m + 1 m, standard lead | USB full speed; 115200 | `kitt_mega` lines and lamp letters | `/dev/serial/by-id/...` plus a `/dev/kitt/mega-hut0` link |
| L4 | Keyboard | Pi USB socket 4 | wired keyboard with touchpad | its own lead | USB low speed | HID | never behind an isolator |
| L5 | Display | Pi micro-HDMI | display HDMI | cable | HDMI | | |
| L6 | Wi-Fi | Pi | office network | radio | client only, never an access point; no listener reachable off the Pi (D-544, D-553) | | |
| L7 | DCC to each district | Board output plug (green, 3.5 mm pitch) | TS strip, bus, feeders, rails | 16 AWG bus, 20 AWG feeders | 15 V bipolar DCC | NMRA DCC | locos 6313, 3176, 645, 688 |
| L8 | RailSync | TS-MAIN, 1.8 kohm in one leg at the strip, so the pair is current-limited at its source | Booster J110 (black plug) | 22 AWG twisted pair, under 0.5 m | DCC waveform, about 5 mA | copied in hardware; "present" means a valid packet in the last 100 ms [CS566 Sniffer.cpp]. Because the pair is taken from the CS-MAIN bus, a train across a gap can feed the booster's own output back into it: F36 | record which colour is on J110 pin 1 |
| L9 | DCC tap 1 | CS-MAIN bus arm at the node box, through 2 x 510 ohm on a 2-way strip | Node DCC-A plug, 6N137, D3 | 22 AWG twisted pair, under 0.5 m | 13 mA; 5 V at the Mega with 1 kohm pull-up | NMRA accessory packets | turnouts 101 to 104; signals 11 to 43 |
| L10 | DCC tap 2 | A1 or A2 bus end at the node box, through 2 x 510 ohm on a 2-way strip | Node DCC-B plug, second 6N137, A12 | as L9 | as L9 | valid-packet proof only; no command is taken from it | n/a |
| L11 | CAN | Adapter 4-pin terminal to RJ45 breakout; then Cat5e: adapter, TC-01, TC-02, TC-03, TC-04, terminator plug | RJ45 in and out on each node | Unshielded; 0.2 m + 2 m + 3 m + 2 m + 3 m = 10.2 m | Isolated CAN, 125 kbit/s, 8 MHz crystals. Registers CNF1 0x81, CNF2 0xE5, CNF3 0x83, the constants of the common Arduino MCP2515 library for 8 MHz and 125 kbit/s [MCPLIB]: quantum 2 x (1 + 1) / 8 MHz = 0.5 us, 16 quanta (1 + 6 + 5 + 4) = 8 us, sample point (1 + 6 + 5) / 16 = 75 % | 11-bit ids; nodes send, the adapter never sends or acknowledges, so a frame completes only when at least two nodes are on the bus | id = class x 64 + node: fault 0x001 to 0x004, state 0x041 to 0x044, RFID 0x081 to 0x084, diagnostics 0x0C1 to 0x0C4 |
| L12 | Readers | PN532 4-pin header | Node Serial1 to Serial3 | 4-core shielded, 0.3 to 0.8 m; screen to node 0 V at the node end only, cut back and insulated at the reader | 5 V HSU, 115200 (the Mega runs it 2.1 % fast); 4.7 kohm pull-up on each Mega RX. A lower speed is no way round a bad lead: the PN532 starts at 115200 after every power-up and changes speed only on a command sent at 115200 (from memory of the NXP manual, U-32). If a reader does not answer on its longest lead, the lead is shortened | PN532 HSU frames, non-blocking | one port each |
| L13 | BD20 | BD20 terminals 1 (0 V), 2 (LOGIC), 4 (V+, fused 0.5 A), and the loop-back wire. Block light 1 sits on terminals 3 and 4 at the BD20 itself | Node D32 or D33; loop-back from D11 or D12 | 4-core 24 AWG, up to 1.1 m: 0 V, LOGIC, V+, loop-back out | open collector, 10 kohm pull-up, 0.47 uF at the Mega | LOW = occupied. Loop-back: from D11 or D12 through 330 ohm, twice through the BD20 hole, returned to terminal 1 at the BD20 (D-378): 5 / 330 = 15 mA x 2 turns = 30 mA-turns against the 8 mA trip | section 2.2 |
| L14 | Point contacts | Two microswitches | Node contact plug | 4-core 24 AWG, under 0.3 m | 5 V, 0.05 to 0.26 A | wires +5 V, A, B, X (section 6.4) | |
| L15 | Servo | Node D9 through 1 kohm | AD002 | servo lead, 0.26 m | 5 V pulse | | |
| L16 | IR | D10 carrier, D25 to D27 enables; D34 to D36 receivers | TSAL6200, TSSP4038 | under 0.3 m | 38 kHz, 20 mA | one beam at a time | |
| L17 | I2C clock | TC-01 D20, D21 | clock module | on the node board | 5 V | 0x68 assumed | TC-01 only |

CAN cable pinout (S-9.7.1.1): pin 1 CAN_H, pin 2 CAN_L, pins 3 and 6 CAN_GND; pins 4, 5, 7, 8 passed through and connected to nothing (D-412 keeps 4 and 5 open). The adapter's 120 ohm is one end (it must be switched in: how, and its state as shipped, U-17); the terminator plug is the other, in the "out" socket of the last fitted node at every stage (TC-04 once all four are fitted). Leads are unshielded and the RJ45 shell pins of every breakout are left unconnected.

CAN load: 4 nodes x 10 state frames + 4 diagnostics + 8 RFID = 52 frames per second x 135 bits = 7020 bit/s = 5.6 % of 125 kbit/s [D 7.3].

---

## 6. Pin tables

### 6.1 Command station EX-CSB1

| Connector | Pins | Wired to |
|---|---|---|
| J201 barrel | 2.1 mm pin + , sleeve - | Kit supply 1, plugged into the tap on the stop's socket |
| J101 track A (green plug) | 2 | 16 AWG pair to TS-MAIN: red terminal, black terminal |
| J103 track B (green plug) | 2 | 20 AWG pair to TS-PROG, then the programming track only |
| J110 RailSync in (black plug) | 2 | Nothing. Left empty |
| J114 USB-C | D+, D-, GND and shell; no VBUS conductor in the lead; D+ and D- twisted | Isolator no. 1, by the lead labelled "CS ONLY, NO 5 V" |
| OLED socket J111 | 4 | Supplied display |
| Headers, Qwiic, Wi-Fi | | Nothing. Wi-Fi off in the build |

TS-MAIN is a 6-way barrier strip; each position has two screws that are joined, and no screw takes more than one wire:

| Position | Comb | Screw 1 | Screw 2 |
|---|---|---|---|
| 1 | red (3-way comb over 1 to 3) | J101 red | CS-MAIN west arm red |
| 2 | red | CS-MAIN east arm red | one lead of the 1.8 kohm resistor |
| 3 | red | free | free |
| 4 | black (2-way comb over 4 and 5) | J101 black | CS-MAIN west arm black |
| 5 | black | CS-MAIN east arm black | RailSync pair, black wire |
| 6 | none: isolated | other lead of the 1.8 kohm resistor | RailSync pair, red wire |

If 16 AWG with a ferrule will not enter the green plug (the maker suggests 18 to 22 AWG), a 0.15 m 18 AWG tail joins the plug to the strip.

Bus lengths (E): each CS-MAIN arm = 1.15 m from the panel to the curve feeder + 2 x 0.65 m on to the two node boxes = 2.45 m; two arms 4.9 m. A1 = 0.5 m north + 0.6 m west + 0.6 m east = 1.7 m; A2 the same. Total 4.9 + 1.7 + 1.7 = 8.3 m; with 20 % for routing, 10 m; 15 m is bought.

### 6.2 Booster EX-CSB1

| Connector | Wired to |
|---|---|
| J201 barrel | Kit supply 2, plugged into the tap on the stop's socket |
| J101 track A | 16 AWG pair to TS-A1, then the A1 bus: from the panel north to mid-straight, then west to TC-01's box and east to TC-02's box |
| J103 track B | 16 AWG pair to TS-A2, then the A2 bus likewise. **Plug left out until D-323 is closed and recorded** |
| J110 RailSync in | Pair from TS-MAIN, 1.8 kohm in one leg at the TS-MAIN end |
| J114 USB-C | Nothing in service. Flashed only from the bench PC through an isolator and the lead labelled "BENCH, NO 5 V", never from the Pi and never with an ordinary A to C lead (it would put the isolator's 5 V into the board's logic) |

Five plugs clear the rails for cleaning or any mains tool (D-436): the two green plugs on each board and the booster's black RailSync plug. Four are not enough, because the RailSync pair still joins the main bus to the booster [E CW-7]. Each node's DCC-A, DCC-B and frog plugs come out as well, and the stop's plug comes out of the wall (section 9.3).

### 6.3 Turnout node Mega (same on all four)

| Pin | Dir | Use | Note |
|---|---|---|---|
| D0, D1 | | USB bridge, bench flashing only (D-439) | never wired in the box. USB rule below the table |
| D2 (INT4) | in | MCP2515 INT | in code `digitalPinToInterrupt(2)`, which is Arduino interrupt 0 |
| D3 (INT5) | in | DCC-A from 6N137 no. 1 | 1 kohm pull-up; commands and CS-MAIN proof. In code `digitalPinToInterrupt(3)`, which is Arduino interrupt 1. Never pass 4 or 5: Arduino interrupt 5 is pin D18, a reader's serial line [MEGAPINS] |
| D4, D5 | | spare | D4 is a Timer0 output and Timer0 is the clock that `micros()` and so NmraDcc depend on; not used |
| D6 | out | Servo supply gate, 2N7000 to K-SV coil | 10 kohm pull-down |
| D7 | out | Keep-alive pulse to the timer | |
| D8 | out | Frog-enable gate, 2N7000 | 10 kohm pull-down |
| D9 | out | Servo signal through 1 kohm | held low whenever D6 is off |
| D10 (OC2A) | out | 38 kHz carrier, Timer2 | |
| D11 (OC1A), D12 (OC1B) | out | BD20 loop-back 1, 2 | 330 ohm each. Both are outputs of Timer1, which nothing else uses, so one 16-bit timer gives both pins whatever frequency step 19a finds the BD20 needs [MEGAPINS] |
| D13 | | spare, unused (LED) | |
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
| 5V pin | power | Logic rail through the removable 5V LINK | rule below |
| VIN, barrel jack, shield terminal | | not used | |

54 of 68 pins used (the 53 of area B's table, which already counts D20 and D21, plus A12; the loop-backs moved from D4, D5 to D11, D12, so the count is unchanged); 14 spare. Timers: Timer0 time, Timer1 BD20 loop-back, Timer2 carrier, Timer5 Servo library (the library takes Timer5 first on a Mega [SERVOT]); Timer3 and Timer4 free (U-26). No hardware interrupt pin is free, which is why DCC-B is on a pin-change input and needs its own small decoder (section 7.5).

**USB rule for a node.** A node never powers VIN, so the Mega's own USB power switch stays closed whenever a USB lead is in, and USB 5 V is then tied to the whole logic rail. Therefore: (1) pull the 5V LINK before any USB lead goes into a node, and put it back only after the lead is out; (2) with the link out the Mega runs from USB alone and the peripherals from the OKI, which is the only state in which USB and 12 V may both be present; (3) loop times and missed-packet counts are read from the M11 frame on CAN, never from USB serial; (4) flashing is done on the bench with 12 V unplugged and the link out. The box lid carries this rule.

### 6.4 Point contacts and frog relays (the hardware interlock)

Both switches are change-over types on the tie-bar side of the springy link (D-567 JQ-4): SW-N is pressed at the normal end, SW-R at the reverse end.

| Wire | Connection |
|---|---|
| +5 V accessory, through the 0.5 A contact-feed fuse | SW-N common |
| A | SW-N NO, SW-R NC; 10 kohm to 0 V; 10 kohm to D30 |
| B | SW-N NC, SW-R NO; 10 kohm to 0 V; gate of the K-RT 2N7000; 10 kohm to D31 |
| X | SW-R common; 100 ohm 1 W to 0 V; high side of the K-FE coil and of the K-RT coil; 10 kohm to D28 |
| K-FE coil | X to coil MOSFET (item 34a, gate D8, 10 kohm pull-down) to 0 V, flyback diode |
| K-RT coil | X to coil MOSFET (item 34a, gate wire B) to 0 V, flyback diode |
| Frog | K-RT NC from the red (inner) stock rail at the turnout; K-RT NO from the black (outer) stock rail; K-RT COM to K-FE NO; K-FE COM to the frog; 18 AWG |

| Blades | A | B | X | K-RT | Frog can be live |
|---|---|---|---|---|---|
| At normal only | 1 | 0 | 1 | off: frog to red | yes, if D8 is high |
| At reverse only | 0 | 1 | 1 | on: frog to black | yes, if D8 is high |
| In travel | 0 | 1 | 0 | off | no |
| Both pressed (fault) | 1 | 0 | 0 | off | no |
| Keep-alive open or accessory rail lost | 0 | 0 | 0 | off | no |

(The 10 kohm pull-down on wire A is added here; area B's drawing left A floating at the reverse end.) Contact current: 0.05 A always, 0.156 A with the frog enabled at normal, 0.262 A at reverse, which is what a silver 5 A contact needs (Omron reference 160 mA at 5 VDC [OMRON]).

Coil voltage, worst case at reverse (both coils on). Both switches are in series with node X, and so is the contact-feed fuse, so all three count:

| Drop | Arithmetic | Volts |
|---|---|---|
| Accessory rail at its lowest (servo stalled) | assumed 4.75 V; measured at step 12 | 4.75 |
| Contact-feed fuse, 1.2 ohm at most | 0.262 x 1.2 | - 0.31 |
| Two contacts at the 0.2 ohm gate of step 3 | 2 x 0.2 x 0.262 | - 0.10 |
| Contact lead, 0.6 m of 24 AWG loop at 0.084 ohm per m | 0.05 x 0.262 | - 0.01 |
| Coil MOSFET, 0.5 ohm at most | 0.5 x 0.106 | - 0.05 |
| At the coil | | **4.28** |

4.28 V is 86 % of 5 V against the 70 % (3.5 V) must-operate figure, which is a cold-coil figure. With the rail at 5.0 V it is 4.53 V. The 2N7000 first drawn here (5.3 ohm at 4.5 V gate [B]) would cost 0.106 x 5.3 = 0.56 V and two 1 ohm contacts 2 x 1 x 0.262 = 0.52 V, leaving 4.75 - 0.31 - 0.52 - 0.01 - 0.56 = 3.35 V: below must-operate. That is why the two coil drivers are a lower-resistance part and the contact gate is 0.2 ohm at 0.25 A. Step 12 requires 4.0 V or more measured at each coil. The 2N7000 stays for the K-KA and K-SV coils, which are not behind the contacts: 5 - 0.106 x 5.3 = 4.44 V.

Board layout rule: the frog relay contacts and the two tap resistor inputs are track-side nets. Two empty perfboard rows (5 mm) are left between any track-side net and any node net, and the relays sit in screw sockets at the board edge so no frog wire crosses the board.

The frog feed is taken from the turnout's own stock rails, which are already on the track side of the block's BD20, so no frog wire runs between boxes.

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

Telling plugs apart by pin count within one pitch is not enough: a 2-pin pluggable terminal plug normally seats in a 3-pin header of the same pitch, offset by one position (from experience with this plug family, to be checked on the chosen part). So track-side and node-side plugs are of different families, and no family is used for two different jobs on one side.

| Side | Job | Family | Pins | What a wrong seat would do |
|---|---|---|---|---|
| Node | 12 V in | 5.08 mm pluggable screw terminal: the only one of this pitch on the box | 2 | n/a |
| Track | Frog | 3.81 mm pluggable screw terminal | 3 | n/a: the only 3-pin of the family |
| Track | DCC-A, DCC-B | 3.81 mm pluggable screw terminal with the maker's coding keys, A and B keyed differently | 2 + 2 | Without keys a DCC plug seats in the frog header (track to track through 2 x 510 ohm: harmless) or A and B swap (the node would take commands from the booster district: caught by P14). The keys prevent both |
| Node | BD20 (two) | JST PH class, 2.0 mm, crimp, latched | 4 | the two are alike: a swap reads the wrong block, caught at commissioning (steps 23, 26); labelled |
| Node | Readers (three) | JST XH class, 2.5 mm, crimp, latched | 4 | alike: a swap gives the wrong reader id, caught at commissioning; labelled |
| Node | Contacts | Molex KK 254 class, 2.54 mm, with locking ramp | 4 | n/a |
| Node | IR | 2 x 3 boxed IDC header | 6 | n/a |
| Node | Lamps | 2 x 10 boxed IDC header and ribbon to a lamp terminal board | 20 (fused +5 V and 16 returns) | n/a |
| Node | Servo | its own 3-pin plug on a 2.54 mm header fed from the gated, fused servo rail, never on a shield V pin | 3 | n/a |
| Bus | CAN | two RJ45 | 8 | "in" and "out" are alike and passed straight through |

Families are named; part numbers are TO SELECT, and the wire range of each crimp family must be read against 24 AWG before buying. Step 7 tries every plug in every other socket on one finished box: none may seat. A 12 V plug that could enter the frog header would put a 3.34 A supply across the stock-rail contacts and tie node 0 V to the track, which is the join section 4.7 forbids; that pair is now two pitches apart.

---

## 7. Programs and messages

EXISTS = on main at 53ca07c and fit for this system. TO CHANGE = on main, written for the old one-unit arrangement. TO WRITE = not on main. 8 of the 16 programs are TO WRITE and 7 are TO CHANGE.

### 7.1 Programs

| # | Program | Runs on | Status | What it must do in this system |
|---|---|---|---|---|
| P1 | Command station configuration | Command station | TO CHANGE | `ENABLE_WIFI false`; `MOTOR_SHIELD_TYPE EXCSB1`; `MAX_CURRENT 3000`; track A MAIN, track B PROG; no `BOOSTER_INPUT`. A task watchdog on the main loop, 2 s: v5.6.6 starts none on the ESP32 [CS566 DCCTimerESP.cpp, read 2026-12-23], so the KITT build adds it (the call to use is UNVERIFIED, U-14) |
| P2 | Command station EX-RAIL | Command station | TO CHANGE (old 2-turnout skeleton; the oval candidate has placeholders only) | Section 7.3 in full |
| P3 | Booster configuration and script | Booster | TO WRITE | Section 7.4 in full |
| P4 | Turnout node firmware | Four node Megas | TO WRITE | Section 7.5 in full |
| P5 | Non-blocking PN532 HSU driver | Node Megas | TO WRITE | The only driver KITT has blocks up to 200 ms; one command is lost if the loop passes 5.36 ms [D 7.1] |
| P6 | Pi CAN reader | Pi | TO WRITE | Refuses to run unless the interface is listen-only at 125000. Accepts a state frame only from an expected id with an advanced sequence. Stamps every accepted frame with the Pi's monotonic clock at receipt and hands frame and stamp to P8 and P7. It makes no latch decision itself |
| P7 | Pi command-station broker | Pi | TO WRITE | Section 7.6 in full |
| P8 | Occupancy engine | Pi | TO CHANGE | A `can:` source; the D-567 JQ-5 rule. Every output value carries the receive stamp of the oldest CAN frame it was computed from. Its stale time for CAN sources is 250 ms (today 5.0 s in occupancy.toml) |
| P9 | RFID to loco identity | Pi | TO CHANGE | Accept 8 and 14 hex digit UIDs (today exactly 10 only, so no MIFARE tag is ever accepted: link_layout.py:234, link_decode.py:55, link_occupancy.py:68, link_sensors.py:34); 12 reader ids; drop a frame whose reader index and read counter repeat (M10) |
| P10 | CROR aspect model | Pi, as a model | EXISTS as a reference model | The EX-RAIL generator is TO WRITE |
| P11 | Supervised drive, lap, dispatcher, Throttle | Pi | TO CHANGE | All port use through P7. **`</ KILL ALL>` is removed from every sequence** (today in supervised_lap.py lines 167 and 168 and drive_guardian.py line 24): in v5.6.6 it deletes every EX-RAIL task, including the standing safety loops of 7.3 [CS566 EXRAIL2Parser.cpp]. The stop sequence becomes M3 then M17a; the clear sequence becomes M17b. "Off" is confirmed only by the rule in P7. The D-635 speed cap. No route is started by a clock: the lap scheduler on main (comment on ROUTE 101 in myAutomation.ino) is not part of the oval build |
| P12 | Hut 0 `kitt_mega` and `mega_feed` | Hut 0, Pi | TO CHANGE | Remove the BD20 on D24 and the Grove reader; the board in hand still runs the pin-test sketch and must be flashed |
| P13 | KITT LINK | Pi | TO CHANGE | Point position only from the node's CAN report, never from the command station's echo |
| P14 | Node id and commissioning tool | Bench PC | TO WRITE | Write and read back the node id; prove node N is at turnout N, that its DCC-A tap is on CS-MAIN and its DCC-B tap on its own straight |
| P15 | udev rules and interface setup | Pi | TO WRITE | One name per device (main has three names for the command station and no rule) |
| P16 | Stage constants | Command station (P2), Pi (P7) | TO WRITE | One reviewed constant `KITT_STAGE` in the P2 build and one line `stage =` plus the list of fitted nodes in one Pi file `kitt-stage.toml`. Table below. The broker refuses to run if the stage printed by the command station at start (`<* KITT EVT 0 n *>`) differs from its own |

**Stage builds.** These are the builds that go into service, each reviewed; no test runs on a cut-down safety script.

| Stage | Used at steps | Districts the power-on sequence waits for and the guard watches | Nodes listed as fitted | Broker allowlist for speed commands |
|---|---|---|---|---|
| 0 bench | 18 to 22b | none (no node exists on the bench track). Every other rule of 7.3 is active, including Pi-alive, so P6 and P7 must exist before step 19 | none | cab 9999 only (no decoder has it), so the speed table can be shown to empty |
| 1 curves | 23, 24 | 241 | TC-01 to TC-04 | the four locos |
| 2 north | 25, 26 | 241, 242 | all four | the four locos |
| 3 full | 27 to 29 | 241, 242, 243 | all four | the four locos |

All four nodes are fitted before stage 1 (step 23), because under D-567 JQ-5 block B1 holds T1 and T4 and B2 holds T2 and T3: with a node missing its block is occupied for ever. In stages 1 and 2 the booster's track B output is on with its plug out; 243 is simply not in the list.

### 7.2 Latch and sequence numbers (PROPOSED: none is decided, Q12)

| Id | Meaning | Set by | Cleared by |
|---|---|---|---|
| 200 | Pi alive | Pi, every broker pass (100 ms) | expiry loop, every 500 ms |
| 201 | Power wanted and proven | sequence 950, after the districts are proven | every full stop |
| 202 | STOPPED | start-up, and every stop cause | only M17b, a person's "clear stop" |
| 203 | Trip seen | overload handler | restart only |
| 204 | Loop challenge | Pi, once per second | expiry loop, every pass |
| 206 to 209 | Booster only: RailSync present, dropped, boot hold, trip | section 7.4 | section 7.4 |
| 211 to 214, 221 to 224 | T1 to T4 lined closed, lined thrown | Pi | Pi, expiry loop |
| 231 to 236 | B1 to B6 clear | Pi | Pi, expiry loop |
| 241, 242, 243 | CS-MAIN, A1, A2 live | Pi | Pi, expiry loop |
| 244 to 255 | Head shows proceed: TC-01 F, M, S = 244, 245, 246; TC-02 = 247 to 249; TC-03 = 250 to 252; TC-04 = 253 to 255 | Pi, from the node's shown-aspect field | Pi, expiry loop |

Free: 205, 210, 215 to 220, 225 to 230, 237 to 240. Why 200 and up: an unset latch is read as an input pin of the same number [CS566 EXRAIL2.cpp readSensor]; 200 to 255 is inside the 256 flags and above the pin ranges recalled for the board (U-15). The booster's own latches use the same range for the same reason.

Sequences: 911 to 914 close T1 to T4 and 921 to 924 throw them (line only, no loco); 950 power on; 960 full stop; 961 to 966 stop causes; 967 motion stop; routes with a loco 300 to 399, list fixed in the PR that writes them.

### 7.3 P2, the command station script

Rules for whoever writes it:

1. **Never `KILLALL`.** No sequence uses it and the broker never sends it.
2. **Latches are tested only with `IF(id)`, `IFNOT(id)`, `AT(id)` and `ATTIMEOUT(id, ms)` with a positive id.** A negative id never waits: readSensor returns true for a set latch, and for an unset one returns the unconnected pin (false) inverted, which is also true [CS566 EXRAIL2.cpp]. "Wait until a latch clears" is a loop of `IFNOT`, `DELAY(50)`.
3. **No route uses a bare `AT`.** Every wait is an `ATTIMEOUT` of 5 s or less, and after every wait and before every speed command the route tests `IF(202)` and, if set, runs its ending: `FREE` every block it reserved, send Stop to every head it cleared, `DONE`. So within 5 s of any stop no route task is left.
4. **Where power is still present the order is always e-stop, `DELAY(100)`, power off,** so the e-stop packet (4 copies, 22 to 28 ms) reaches the rails first.

Standing parts (all started from `AUTOSTART`, each printing its event line once):

| Part | Text |
|---|---|
| (a) Start | `POWEROFF`, `LATCH(202)`, `ESTOP_PAUSE`, print `<* KITT EVT 0 stage *>`. The board therefore starts STOPPED with power off after every restart, whatever caused it (stop, brown-out, a port open that resets it), and motion needs a person's clear stop and power-on |
| (b) Overload | `ONOVERLOAD(A)` and `ONOVERLOAD(B)`: `LATCH(203)`, then sequence 961 or 962 |
| (c) Expiry loop, every 500 ms | `UNLATCH(204)`. If 200 is set, clear it. Else: `UNLATCH` every id from 211 to 255, and if 201 is set (power is on) start sequence 964. It never ends and never waits on anything |
| (d) District guard, every 100 ms | If 201 is set and any district latch of the stage is not set: start sequence 963 |
| (e) Power on, sequence 950 (M2) | If 203 is set: print "refused, trip" and end. If 202 is set: print "refused, stopped" and end. If 201 is set: end. `SET_POWER(A ON)`. `ATTIMEOUT(241, 3000)`, then 242 and 243 as the stage lists; on any timeout start sequence 965 and end. `LATCH(201)`, print "power on". Latch 201 is set only after the districts are proven, so guard (d) cannot fire during start-up |
| (f) Full stop, sequence 960 | `LATCH(202)`, `ESTOP_PAUSE`, `DELAY(100)`, `POWEROFF`, `UNLATCH(201)`. Sequences 961 (trip A), 962 (trip B), 963 (district lost), 964 (Pi-alive expired), 965 (power-on timeout), 966 (operator stop) each print their code and follow 960 |
| (g) Motion stop, sequence 967 | `LATCH(202)`, `ESTOP_PAUSE`, print. Power stays on. Used by a route's own guard |
| (h) Turnouts | DCC accessories 101 to 104. Line-only sequences 911 to 924: refuse if 202 is set or 201 is not; send the throw; `ATTIMEOUT` 5 s for the lined latch; re-send twice; then print "lined timeout n" and end |
| (i) Aspects | `ASPECT(address, code)`; a route re-sends its proceed aspects every 500 ms while it holds them and sends Stop once when it ends |

`ESTOP_PAUSE` exists in v5.6.6 (`#define ESTOP_PAUSE OPCODE_ESTOPALL,V(1),` [CS566 EXRAILMacros.h, read 2026-12-23]); the parser has `<!P>`, `<!R>` and `<!Q>` for the same lock, `<!Q>` answering `<!PAUSED>` or `<!RESUMED>` [CS566 DCCEXParser.cpp, read 2026-12-23]. While locked, every speed command is replaced by e-stop (reported by the round 1 review from DCC.cpp; confirmed on the bench at step 22).

A route with a loco, in this order:

1. Refuse (print "route refused", end) if 202 is set or 201 is not set.
2. `RESERVE` its blocks.
3. Line every turnout on the path and wait for each lined latch (h).
4. Only now test block-clear with `IF` for each block ahead. Under JQ-5 a throw makes the turnout's own block occupied until it is lined, so testing before the throw would fail the route.
5. Send the proceed aspects, then `ATTIMEOUT(head latch, 2000)` for every head on the path. A head whose node refuses (its far district dead at that node, points not proven, packet lost) never sets its latch and the route ends without moving. This is how D-626 (1) is kept.
6. Test `IF(202)`; then the speed command.
7. While moving, every 50 ms: `IF(202)` ends the route. A lined latch of a turnout the train has not yet left, or the head latch of the next head ahead, found clear: sequence 967. The block-clear latch of the block ahead counts only until it clears once (the train's own entry); after that the route waits for the latch of the block behind to set (the train has left it).
8. Ending: speed 0, Stop to its heads, `FREE` its blocks.

### 7.4 P3, the booster

`ENABLE_WIFI false`; `BOOSTER_INPUT 32`; `MAX_CURRENT 2000`; the P1 watchdog. Tracks A and B always in BOOST mode, never MAIN, never an AUTO mode. Latches 206 RailSync present, 207 dropped, 208 boot hold, 209 trip.

| Part | Text |
|---|---|
| Start | `POWEROFF`, `LATCH(208)`, `DELAY(2000)`, then if 206 is not set `UNLATCH(208)`. So a booster that starts with no RailSync (the normal start) is free after 2 s, and a booster that restarts with RailSync already present (a brown-out into a short, a reset by hand) holds off until RailSync has been seen to go off |
| RailSync on | `LATCH(206)`. If 207 is set, end. Else sequence 970 |
| Sequence 970 | Ten times: `DELAY(50)`; end if 206 is clear; end if 207 is set. Then end if 208 or 209 is set. Then `SET_POWER(A ON)`, `SET_POWER(B ON)` |
| RailSync off | `UNLATCH(206)`, `UNLATCH(208)`, `POWEROFF`, `LATCH(207)`, `DELAY(600)`, `UNLATCH(207)`; if 206 is set, sequence 970 |
| Overload on A or B | `LATCH(209)`, `POWEROFF`. 209 clears only by a restart of the booster (its reset button, D-589 PQ-104 (b), or the TRACK POWER STOP) |

Check of the on rule against a bouncing RailSync (on at 0 ms, off at 100 ms, on at 200 ms): the first sequence 970 ends at its 150 ms poll; the "on" at 200 ms ends at once because 207 is set; the off handler clears 207 at 700 ms and starts 970, which powers on at 1200 ms, 1000 ms after the last "on". Power never comes on with less than 500 ms of continuous RailSync.

The handler fires on the first loop pass after boot if RailSync is present (`static bool oldactive = false;` then `if (oldactive != newactive) RMFT2::railsyncEvent(newactive)` [CS566 CommandStation-EX.ino]); with no RailSync at boot no event fires at all, which is why the start part clears the boot hold itself.

### 7.5 P4, the turnout node

- Loop pass under 5 ms always. In order every pass: DCC-A decode (NmraDcc on `digitalPinToInterrupt(3)`), DCC-B validity, keep-alive pulse, contacts, frog-enable, IR, then one bounded slice of reader work, then CAN.
- DCC-B: a pin-change decoder on A12 that checks preamble, bytes and checksum only, enabled for a 30 ms window every 100 ms to hold the interrupt load down; a district is live if a valid packet arrived in the last 250 ms. A signal that leads into the far district shows proceed only if DCC-B is live.
- Servo move: D8 low, wait, D9 pulse at the present end, D6 on, ramp, contacts prove the far end, D6 off within 2 s whatever happens, wait, D8 high.
- **A throw that is refused (IR not clear, a move under way, accessory rail low) is discarded and reported once on CAN with a fault code. It is never stored or acted on later.**
- Lamps dark at start, then Stop, proceed only while aspects arrive within 1250 ms. The shown aspect of each head goes into M9.
- BD20 loop-back: Timer1 drives D11 and D12 (section 6.3) in turn for 20 ms each second while the block reads clear; the detector must then read occupied, else it is reported unproven.
- CAN: a state frame that has waited more than 100 ms in the MCP2515 is aborted and the newest loaded, so a returning bus shows fresh data at once. Bit timing in section 5.
- Node id in EEPROM at an address above the range NmraDcc uses for its configuration values (set by its `eepromOffset`), checked against the straps at every boot.
- The I2C clock (TC-01) is read with a bus timeout set (`Wire.setWireTimeout` with reset on timeout; behaviour from memory, U-44) and never from the safety path: a stuck clock module must not stall the loop.
- Watchdog on. Whether the KS0002 bootloader restarts cleanly after a watchdog reset is U-44; step 14 tests it, and if it does not, a known bootloader is written by ISP with the fuse.

### 7.6 P7, the broker

Sole owner of `/dev/kitt/csb1`. One loop, period 100 ms, with no timer thread of its own. Each pass, in this order:

1. Read the newest values from P6 and P8, each with its receive stamp.
2. For every latch from 211 to 255 compute "should be set" from the rules below; a latch whose source stamp is older than 250 ms is "not set".
3. Write the changes (`</ LATCH id>`, `</ UNLATCH id>`).
4. Only then, from this same pass, send `</ LATCH 200>`. If P6 or P8 hangs, the stamps age, every latch is cleared within 0.35 s, and Pi-alive goes on telling the truth: the Pi is alive and has cleared everything.
5. Once per second: re-assert every latch; send `</ LATCH 204>`; 600 ms later read `</>` and `<!Q>`. The `</>` reply lists each flag as `flags[id]` with `LATCHED` or `RESERVED` [CS566 EXRAIL2Parser.cpp, read 2026-12-23]; the broker compares it with what it wrote, because no latch or start command is acknowledged. If 204 is still LATCHED the expiry loop is dead: alarm, `<0>`, then the reset of rule 8.

Rules:

6. **District latches.** A district latch is set when at least one fitted node gives a fresh "live" proof and no fitted, fresh node has reported it dead for more than 500 ms. It is cleared at once when no fresh node proves it. A disagreement of more than 500 ms is an alarm naming both nodes. A person may mark one node "out of service" in `kitt-stage.toml` (logged, shown on the screen); its turnout is then unlined and its blocks occupied, and the other nodes carry the district.
7. **"Off confirmed"** (section 8.3) needs every fitted node fresh and reporting both its districts dead.
8. **Silent command station.** No reply to `<s>` for 1.0 s: pulse the reset line of the port (DTR and RTS, which reach the board's reset circuit through the isolator: U-21), wait for the start line, re-check identity. The board restarts STOPPED with power off (7.3 (a)). This is the only automatic cover for a hung main loop (F25).
9. **Port recovery after a stop**, in order: (1) wait for `/dev/kitt/csb1`; (2) if it is absent or dead after 5 s, unbind and rebind that port's USB root hub by its sysfs path; (3) if still absent, the screen tells the person to re-plug the Micro-B lead of isolator 1. Step 19 records which of these is the standing procedure.
10. **Allowlist.** `<s>`, `<!>`, `<!Q>`, `<0>`, `<t>` for the stage's cabs under the D-635 cap, `</>`, `</ LATCH>` and `</ UNLATCH>` for ids 200, 204 and 211 to 255 only, `</ START n>` for 911 to 924, 950 and 966, `</ START cab n>` for 300 to 399, and M17b. **Not on it: `<1>` in any form, `</ KILL ALL>`, `</ PAUSE>`, `</ RESUME>`, latches 201 to 203.**
11. Identity check before the first write (D-545). After any command station restart the broker sets no latch until CAN state is fresh.
12. The broker is started by a person from the desktop, never at boot (section 8.1).

Docs on main TO CHANGE before anyone wires from them: installation.md (BD20s to hut 0 D24 to D29, "four plugs", which blocks A1 and A2 feed), commissioning.md (phase check, first power-on order), products.md ("5 V 5 A accessory supply", "one IR pair per turnout"), the Pi setup text (SSH step, LAN listener example).

### 7.7 Messages

| # | Message | From, to, link | Form | Id | Rate | Receiver's timeout | Status |
|---|---|---|---|---|---|---|---|
| M1 | Loco speed | Pi or EX-RAIL to command station, L1 | `<t cab speed dir>` | cabs 6313, 3176, 645, 688 | on change | 1.0 s confirm | EXISTS |
| M2 | Track power on | Pi to EX-RAIL | `</ START 950>`. `<1 MAIN>` is never sent: it does not pass through EX-RAIL, so no guard would know of it [CS566 DCCEXParser.cpp case '1'] | 950 | on a person's command | Pi waits 4 s for `<* KITT EVT 10 0 *>` | TO WRITE |
| M2b | Track power off | Pi to command station | `</ START 966>`, and `<0>` 150 ms later as a second path | 966 | on command | "off confirmed" per 7.6 rule 7 | TO WRITE |
| M3 | Emergency stop | Pi to command station, then DCC | `<!>` | broadcast | on command | | EXISTS; reach through the booster U-13 |
| M4 | Throw or close | EX-RAIL to node, DCC | basic accessory packet, ON then OFF 100 ms later, 3 copies | 101 to 104 | once per command | none on DCC; EX-RAIL waits for lined | TO WRITE |
| M5 | Aspect | EX-RAIL to node, DCC | extended accessory, 5-bit code, 0 = Stop | 11 to 43 | proceed every 500 ms | node 1250 ms, then Stop | TO WRITE |
| M6 | District live | any valid packet, rails to node | checksum-valid packets | | continuous | 250 ms | TO WRITE |
| M7 | Lined, block clear, district live, head shows proceed | Pi to EX-RAIL | `</ LATCH id>`, `</ UNLATCH id>`; no reply, so read back by `</>` | 211 to 255 (7.2) | on change + each 1 s | none alone; cleared by M8's loop | TO WRITE |
| M8 | Pi alive | Pi to EX-RAIL | `</ LATCH 200>` | 200 | every 100 ms | checked every 500 ms: five periods of margin | TO WRITE |
| M9 | Node state | node to Pi, CAN | 8 bytes, layout below | 0x041 to 0x044 | 100 ms and on change | 250 ms | TO WRITE |
| M10 | RFID read | node to Pi, CAN | 8 bytes. Byte 0: reader index (bits 7, 6), 7-byte-UID flag (bit 5), read counter (bits 4 to 0). Bytes 1 to 7: UID, zero padded for a 4-byte tag. Sent 3 times; the Pi drops a frame whose reader index and counter repeat. No age field | 0x081 to 0x084 | on read | | TO WRITE |
| M11 | Diagnostics | node to Pi | build, node tag, address obeyed, missed packets, worst loop time, watchdog resets | 0x0C1 to 0x0C4 | 1 per second | 3 s | TO WRITE |
| M12 | Node fault | node to Pi | code, sequence. Codes include "throw refused" | 0x001 to 0x004 | on fault | | TO WRITE |
| M13 | RailSync | command station to booster | the waveform | | continuous | 100 ms | EXISTS in firmware |
| M14 | Hut 0 lamp letters and report | Pi and hut 0 | letters G R F B Y O; report each 1000 ms | | | lamp flashes red after 3000 ms | EXISTS |
| M15 | Keep-alive pulse | node loop to its timer | edge on D7 | | every pass | about 100 ms | TO WRITE |
| M16 | Route start | Pi to EX-RAIL | `</ START cab route>` | routes 300 to 399 | on command | Pi waits for an M18 line | TO WRITE |
| M17a | Operator stop | Pi to command station | `<!>`, then M2b | | on command | | TO WRITE |
| M17b | Clear stop | Pi to command station | `<!R>`, `</ UNLATCH 202>`. The broker refuses it unless the last `</>` reply shows no `RESERVED` flag and only the standing tasks, and `<!Q>` then answers `<!RESUMED>`. It is a separate command from power-on and only a person gives it | | on a person's command | | TO WRITE |
| M18 | Event | EX-RAIL to Pi | `<* KITT EVT code arg *>` by `PRINT`. Codes: 0 start (arg stage), 10 power on, 11 trip A, 12 trip B, 13 district lost, 14 Pi-alive expired, 15 power-on timeout, 16 operator stop, 17 motion stop, 20 lined timeout (arg turnout), 21 route refused (arg route), 22 route ended (arg route), 23 power-on refused (arg 202 or 203) | | on event | | TO WRITE |
| M19 | Turnout request for hand driving | Pi Throttle to EX-RAIL | `</ START 91n>` or `</ START 92n>`: a sequence that only lines turnout n (D-228: only EX-RAIL throws) | 911 to 924 | on command | lined latch within 5 s | TO WRITE |

M9 layout (PROPOSED). Byte 0 sequence. Byte 1: boot count (4 bits), moving, fault, keep-alive readback, frog-enable readback. Byte 2: contacts A, B, X, DCC-A live, DCC-B live, accessory rail readback, 2 spare. Byte 3: IR beam 1 to 3, 2 bits each (clear, blocked, failed), BD20 1 and 2 occupied. Byte 4: BD20 1 and 2 loop-back proven, last refused-throw code (2 bits), 4 spare. Bytes 5 and 6: shown aspect of heads F, M, S, 5 bits each. Byte 7 spare. 8 + 8 + 8 + 8 + 8 + 15 + 1 + 8 = 64 bits.

Address check: board 26 port 0 gives (26 - 1) x 4 + 0 + 1 = 101 at both ends; aspect address 11 gives 11 at both ends [D 6]. Loads: aspects for two signals at proceed take 73.4 ms of each 500 ms of rail time (14.7 %); re-sending all 12 would take 88 % [D 7.2]. Serial load of the broker: `</ LATCH 200>` is 15 characters every 100 ms = 150 characters per second; the 1 s re-assert of 45 latches is 45 x 16 = 720 characters; the `</>` reply about 50 lines x 22 = 1100 characters. Total about 2000 characters per second against 11520 at 115200 baud = 17 %. No message goes from the Pi to a node on CAN.

---

## 8. Start-up, normal run, shutdown

### 8.1 Start-up, every session

1. Feeders plugged as the stage allows (A2 out until D-323 is closed). The stop's plug is in the wall; its ON paddle is not yet pressed.
2. Always-on bar on: the Pi boots to its desktop (a Pi 5 starts when power is applied; no KITT service starts by itself), nodes boot (nothing moves, lamps dark, frogs dead), hut 0 boots.
3. Press ON at the TRACK POWER STOP: both boards boot STOPPED with every output off. The command station's display shows power off; the booster's shows it waiting.
4. The person starts the broker from the desktop. Opening the port resets the command station once more (it comes back STOPPED, off), which is harmless and gives a clean start. If the port is absent, the broker follows the recovery order of 7.6 rule 9. The reason this is needed: the isolator tells the Pi a device is present whenever the Pi powers it, so a command station that starts later is not seen as a new connection [C CW-2] (U-21).
5. The broker checks identity and stage; the CAN reader checks listen-only. The broker starts its loop (latch 200 and the loop challenge 204).
6. The person gives "clear stop" (M17b), then "power on" (M2). CS-MAIN comes up; RailSync reaches the booster; after 500 ms of continuous RailSync the booster powers A1 and A2; each node proves CS-MAIN and its far district within 250 ms and reports; the Pi sets 241 and 242; sequence 950 sees them inside its 3 s waits and sets 201. Expected total about 1.2 s.
7. Nodes report point positions from the contacts; the Pi sets lined and block-clear latches. Lamps show Stop until a route sends aspects.

### 8.2 Normal run

- A route follows the eight steps of 7.3: reserve, line and wait for lined, test block-clear, send aspects and wait for the head latches, move. Throw on the rails within 29.5 ms; the node checks IR, moves (about 1 s, U-23), proves, reports; throw to lined about 1.16 s [D 7.7]; aspect to head latch about 0.35 s.
- Hand driving: from the Pi's Throttle only, speed capped by the block's signal (D-635). A turnout is asked for by M19. The boards' Wi-Fi is off, so there is no other throttle.
- Recorded limit: 30 scale mph over RFID readers until the reader slice time is measured [D 7.5].
- Programming: on CS-PROG only, with no train running.
- **A frozen screen with a moving train means: press the TRACK POWER STOP.** (F25.)

### 8.3 Shutdown

1. Stop every loco; power-off command at the Pi (M2b). The Pi reports "off confirmed" only when every fitted node is fresh and reports both its districts dead.
2. Press the TRACK POWER STOP.
3. Shut the Pi down from its desktop. Then the always-on bar.
4. Before cleaning or any mains tool: pull the stop's plug from the wall, the five plugs and each node's track-side plugs (D-436, D-208). Section 9.3 says why.

---

## 9. Stops and every single fault

"All off" = CS-MAIN, CS-PROG, A1 and A2 dead. "STOPPED" = latch 202 set and the e-stop lock on: no speed command has any effect and every route task ends within 5 s, until a person gives "clear stop". Points never move in any stop or fault: a node moves its servo only on a valid throw with IR clear, and the servo has no power between moves (D-579); the Peco spring holds the blades.

One rule replaces the earlier "power stays on" rows: **every full stop ends all off and STOPPED, and the return is always the same three acts by a person: remove the cause, clear stop, power on.** A motion stop (967) leaves power on and is also STOPPED.

### 9.1 Stops

| Stop | Train | Points and frog | Power | Return |
|---|---|---|---|---|
| S1 TRACK POWER STOP pressed | Coasts to a stand as the supplies drain (time U-10); a decoder with a keep-alive runs on for a distance nobody has measured (U-7) | Stay; frog relays keep their state; nodes report both districts dead, signals to Stop | Both boards lose 15 V and die completely (the command station only because its USB lead has no 5 V). All off | Press ON: both boards restart STOPPED with outputs off and empty speed tables. Then 8.1 from step 4 |
| S2 Operator stop at the Pi (M17a) | E-stop packet within about 28 ms; 100 ms later dead rails | Stay | Sequence 966: all off, STOPPED. RailSync stops; booster off within 100 ms plus its loop | Clear stop, power on |
| S3 Pi-alive expiry (Pi or broker stopped) | E-stop within 0.5 to 1.0 s: at most 0.32 m at 60 scale mph [D 7.6] | Stay; every latch from 211 to 255 cleared | Sequence 964: all off, STOPPED. A Pi that restarts by itself changes nothing: only a person's clear stop and power-on bring motion back | Pi and broker back, clear stop, power on |
| S4 Five plugs pulled | n/a | n/a | Rails disconnected from both boards | Plug in |

### 9.2 Single faults

| # | Fault | Train | Points, frog, signals | Power | How it is seen; return |
|---|---|---|---|---|---|
| F1 | Short on CS-MAIN (frog, derailment on a curve) | E-stopped and on dead rails | Stay; signals Stop (nodes lose CS-MAIN) | Driver limits within microseconds; firmware trips in 5 to 100 ms; one re-power of about one loop pass (U-11); the handler sets 203 and runs 961. All off, STOPPED. If the kit supply folds back before the firmware trips, see F37 | Event 11. 203 clears only by a restart (the stop), then clear stop and power on |
| F2 | Short on A1 or A2 | Loco in that district dead at once; others e-stopped about 0.45 s later (node 250 ms, CAN 100 ms, broker 100 ms, guard 100 ms worst case, less on average) | Stay; heads into that straight to Stop at once (node's own DCC-B check) | Booster sets 209 and powers A1 and A2 off together; the Pi clears 242 or 243; guard (d) runs 963. All off, STOPPED | Event 13. Clear the cause; booster reset button or the stop; clear stop; power on |
| F3 | Short on the programming track | none there | n/a | 250 mA trip; handler as F1 | As F1 |
| F4 | RailSync pair open or shorted | As F2 for both straights | As F2 | Booster off within 100 ms; guard runs 963. All off, STOPPED. A shorted pair is limited to 15 / 1800 = 8 mA by the resistor at the strip | Repair, clear stop, power on |
| F5 | Command station's 15 V fails | All stop | Signals Stop | All off (no RailSync) | It restarts STOPPED with outputs off |
| F6 | Booster's 15 V fails | As F2 | As F2 | As F2 | It restarts off; with RailSync still present it holds off (boot hold 208) until the guard has cut CS-MAIN |
| F7 | Mains outage and return | All stop | Nodes reboot: nothing moves, lamps dark then Stop | The magnetic stop drops out and must stay off after mains returns (U-9, steps 11 and 17). Even if it did not, both boards start STOPPED with power off. All off | A person presses ON, then as start-up |
| F8 | Pi loses power or hangs | S3 | S3 | All off, STOPPED | Restart the Pi, then 8.1 from step 4 |
| F9 | USB to the command station lost (isolator 1, lead) | S3 from the command station's side | S3 | All off, STOPPED | Fix; the Pi treats every state as unknown |
| F10 | CAN adapter, isolator 2 or the first Cat5e lost | E-stopped within about 0.45 s | Every stamp ages past 250 ms: the Pi clears 211 to 255 | Guard runs 963: all off, STOPPED | Fix; the reader re-checks listen-only |
| F11a | Cat5e cut between TC-01 and TC-02 | As F10 | TC-01 is alone with the listen-only adapter, gets no acknowledge and repeats one frame, so its sequence does not advance: every node is stale | All off, STOPPED | As F10 |
| F11b | Cat5e cut between TC-02 and TC-03 | As F10 once stage 3 is in use | TC-03 and TC-04 stale: nobody fresh proves A2, so 243 clears | Stage 3: all off, STOPPED. Stages 1 and 2: on; routes through T3 or T4 get a motion stop | As F10 |
| F11c | Cat5e cut between TC-03 and TC-04 | A route through T4 gets a motion stop | TC-04 stale: T4 unlined, B6 and B1 occupied | On (TC-03 still proves A2, three nodes prove CS-MAIN) | Repair, clear stop. In every cut the far terminator is lost; the short bus is expected to go on working with one (UNVERIFIED, seen at step 23) |
| F12 | PSU-A or PSU-B fails, or a 12 V fault in one node pulls its supply into hiccup (two nodes dark) | Routes through those turnouts get a motion stop | Their servos, lamps and frogs lose power together; their blocks count occupied | On: the other pair still proves all three districts and still acknowledges on CAN | **One node's 12 V fault may drop both nodes of the pair.** The 2 A fuse is there for the 18 AWG feed and the regulators, not to separate the two: the supply's hiccup starts at 3.5 A to 5.0 A [B], which is 3.5 / 2 = 1.75 to 5.0 / 2 = 2.5 times the fuse rating, where a fast fuse may take seconds (clearing time not read). Step 14 records which happens |
| F13 | A node Mega hangs or resets | A route through it gets a motion stop within about 0.45 s | Keep-alive times out in about 100 ms: servo, lamps, frog-enable and route relay drop together. A dead frog stalls a loco on it, which is the safe direction | On | Boot counter steps; lined is reported again only from the contacts. Assumes the bootloader restarts after a watchdog reset (U-44); if it does not, the node stays dark, which is also safe |
| F14 | Node logic rail low or lost | As F13 | Supervisor (4.46 to 4.64 V) opens the keep-alive before or at the Mega's 4.3 V brown-out | On | |
| F15 | Node accessory rail lost | As F13 | Contacts unreadable (X low): position UNKNOWN, frog dead, lamps dark | On | Node still reports on CAN |
| F16 | Reader rail lost or a reader hangs | Runs on; identity unknown for that pass | No effect on turnout, frog, lamps or lined (D-409 (3)) | On | Reader FAULT on CAN; recovers at the next node power cycle |
| F17 | Contact wire open, switch stuck, link wire unhooked | Route through that turnout refused; a train already moving toward it gets a motion stop | X low: UNKNOWN, frog dead in hardware | On | Repair, clear stop |
| F18 | Contact wires A and B shorted together | As F17 if the firmware acts | X high both ways; K-RT could take the wrong polarity. The firmware must drop D8 on A and B both high. This one case rests on firmware alone | A wrong-polarity frog is a short when a wheel reaches it: F1 | Bench test before use (U-28) |
| F19 | Servo stalls or the move times out | Route refused | D6 off within 2 s; position UNKNOWN | On | Event 20 after two re-sends. Repair |
| F20 | IR beam blocked or failed | Route refused | No throw: unknown counts as fouled. The refused throw is discarded, not kept (7.5), so the points cannot move later when the beam clears | On | Node fault "throw refused"; event 20. Clear or repair |
| F21 | BD20 lead open or BD20 dead | Block counts occupied | Loop-back test fails, so the node reports the detector unproven (response U-29) | On | Without the loop-back an open lead reads CLEAR: no detector is commissioned before it works (D-378) |
| F22 | DCC tap A open at a node | E-stopped within about 1 s | That node reports CS-MAIN dead while the others report it live: after 500 ms the Pi clears 241 and alarms naming both | Guard runs 963: all off, STOPPED | To find the fault with power on, a person marks that node out of service (7.6 rule 6) |
| F23 | DCC tap B open at a node | As F22 | That node's F head stays at Stop by its own check; after 500 ms the Pi clears 242 or 243 | As F22 | As F22 |
| F24 | Throw or aspect packet lost | Train waits | Lined never set: the sequence re-sends twice, then event 20. A lost aspect: the head falls to Stop after 1250 ms, its head latch clears, and a route that has not yet passed it gets a motion stop | On | |
| F25 | Command station main loop hangs with power on | **Runs on at its last speed.** The DCC waveform comes from the ESP32's RMT unit in loop mode, refilled with idle packets by an interrupt [CS566 DCCRMT.cpp], so the rails stay valid, the nodes report every district live and the booster follows | Normal; proceed aspects are no longer refreshed, so heads fall to Stop after 1250 ms | On. EX-RAIL, the serial port and the expiry loop are all in the hung loop | The broker gets no reply to `<s>` for 1.0 s and pulses the port's reset line (7.6 rule 8): the board restarts STOPPED and off. Second cover: the task watchdog of P1. Third: the person and the stop (8.2). All three are proven at step 19 through the isolator and the no-5 V lead; until then only the stop counts |
| F26 | Booster CPU hangs with power on | Runs on while RailSync is good | Normal | Hardware goes on copying RailSync; no firmware trip on A1 and A2. **DC latch:** if CS-MAIN then goes off while a train straddles a gap, the booster drives the CS-MAIN bus through that train and so feeds its own RailSync input: steady DC on A1 or A2 and on CS-MAIN, with nothing to end it but the stop | Watchdog of P3 (U-14) is the only automatic cover. The nodes see no valid packet and report every district dead, the Pi alarms "districts dead, track not confirmed off"; the person presses the stop |
| F27 | Booster wired out of phase | A short at the first wheel across a gap: F1 or F2 | | Trips | Found by the phase test (step 25 for A1, step 27 for A2) with the district live and no rolling stock, before any train crosses |
| F28 | Loco bridges a gap into a dead district that still holds a short | Carries fault current through its own pickups until the live district trips | | F2 already takes every district down within about 0.45 s | Inherent in any multi-district layout |
| F29 | Command station resets (port opened, brown-out, watchdog) | All stop; speeds and latches are gone | Signals Stop | Starts STOPPED with outputs off; booster off | The Pi sets no latch until CAN state is fresh; a person clears the stop |
| F30 | Hut 0 loses its supply or USB | none | none | none | Lamp flashes red or goes dark; with the supply gone the Mega tries to run from the isolator's 100 mA and may reset repeatedly: nuisance only |
| F31 | A standard lead (5 V connected) fitted on isolator 1 | none at once | none | The command station's logic can stay alive through a stop | Less serious than before, because every stop cause also sets STOPPED in the script; still wrong. The made lead is labelled and checked at every session: with the stop pressed the command station's display must be dark |
| F32 | CAN interface comes back not listen-only, or the adapter's firmware has no listen-only mode | none | none | none | The reader refuses to run unless listen-only is confirmed (U-17, checked on arrival) |
| F33 | K-KA contact welds | none | A hung node then keeps its lamps and frog-enable as they were | On | Residual risk; D29 readback shows the rail live when it should be dead at start-up |
| F34 | K-FE stuck closed or D8 stuck high | | Both relays could change over together on arrival, breaking current on K-RT | On | Bench test with real current (step 22b, U-28) |
| F35 | The stop's contact welds | Stop has no effect | | | Proven at every session's first stop drill; the stop's own plug at the wall and the five plugs are the fall-back |
| F36 | A train or lit car straddles a gap when CS-MAIN goes off | Stopped by e-stop first in every scripted stop | Normal | The booster's output reaches the CS-MAIN bus through the train's pickups, and the RailSync pair is taken from that bus, so the booster's input sees its own output and holds the last level: steady DC, no valid packet. The firmware's "valid packet in 100 ms" rule then ends it: RailSync off handler, `POWEROFF`. Expected length 100 ms plus one loop pass. The same path can lift a dead command station's supply rail through its driver's body diodes; whether the EX-CSB1 output is high-impedance when off was not read (U-40) | Measured at step 21. If the booster holds on longer than 100 ms plus its loop, this is a second reason for Q1 option (b) or (c). With a hung booster CPU: F26 |
| F37 | A kit supply folds back on a dead short before the firmware trips (U-3) | On dead rails | Signals Stop | The board browns out and restarts. Command station: restarts STOPPED and off, no retry. Booster: restarts with RailSync present, so boot hold 208 keeps it off; the guard cuts CS-MAIN within about 0.45 s. One attempt per person's power-on command, never a loop | The broker sees the start line (event 0) with no stop event before it and alarms "restart under load". Tested at step 20 on both boards with a dead short |
| F38 | The EX-RAIL standing loops are dead (a stray `KILL ALL`, a script fault) | Runs on | Normal | On | The loop challenge: latch 204 stays LATCHED past 1 s; the broker alarms, sends `<0>` and resets the board (7.6 step 5). Tested at step 22 |
| F39 | P6 or P8 hangs while the broker runs | E-stopped within about 0.45 s in a moving route, else none | Every latch from 211 to 255 cleared within 0.35 s | Guard runs 963: all off, STOPPED | Tested at step 22 |
| F40 | A wrong plug in a node socket | | | | Cannot seat: section 6.6, tested at step 7 |

### 9.3 Mains on the rails: the fault of 2026-12-15 replayed on this system

On 2026-12-15 a live metal part of a vacuum's wand or brush head touched a rail (D-206); the path was rails, command station, USB, Pi, power bar. The oval has no GFCI (D-451 requires one for the full layout only) and every domain floats. **Floating and isolated protects the equipment. It does not protect a person, and it does not help at all when both mains conductors reach the two rails.**

| Case | What happens | What survives | What does not |
|---|---|---|---|
| (a) One live conductor on one rail, plugs in | No current flows, because nothing on the track side is earthed: no spark, no breaker trip, nothing to see. The whole track, both boards, every loco and both kit supply outputs sit at 120 V to earth | All equipment, if the barriers hold: isolator 2.5 kV [C 3], relay 5 kV coil to contact [E 7], 6N137 and the kit supplies' own insulation (not read). The Pi is safe even if it is earthed through the display | **The next person who touches a rail and an earthed thing (the display frame, a C14-earthed part, a tap) takes the shock.** If a kit supply's negative is in fact earthed, the current goes rail, driver body diode, 0 V, earth and burns the board exactly as before: step 15 is the only thing in the way |
| (b) Live and neutral across the two rails (a powered brush head carries both), plugs in | 120 V rms, 170 V peak, between the rails. No isolator helps: this is differential | The Pi (isolator), the node logic behind the 6N137 barriers, the BD20s (current transformers) | Both DRV8874 outputs see 170 V against a 15 V rail: both boards, probably both kit supplies, every decoder on the track. Each DCC tap: 120 / 1020 = 118 mA through a 6N137 input rated 5 to 15 mA, and 0.118 x 0.118 x 510 = 7.1 W in each 0.5 W resistor. RailSync: 120 / 2800 = 43 mA, 0.043 x 0.043 x 1800 = 3.3 W in the 0.5 W resistor. These burn until the breaker or the tool is removed |
| (b) with the stop's plug, the five plugs and the node track plugs out (D-436, D-208) | The rails connect to nothing | Everything | Nothing. **This is the only cover for case (b)** |
| (c) A live conductor on a node-side part on the table top (a lamp, a switch, an IR or reader lead) | As (a) for that node pair's island, if its 12 V supply floats | All equipment; the CAN barrier (ISO1042) keeps it from the Pi | The person, as (a). If the GST40A's output is bonded to earth (not read at source; a search summary of the Mean Well sheet gives output to earth 0.5 kVAC, which suggests no bond: U-36), fault current flows through the node 0 V and burns that node pair. Step 15 meters it |

What the design does about it: (1) step 15 meters every supply output to earth, not only the kit supplies; (2) section 8.3 step 4 and the O and M text name the full set of plugs; (3) no mains tool is used on or over the table with any plug in; (4) offered to the owner as Q13: a plug-in GFCI on the wall outlet that tools use, which trips on case (a) or (c) the moment current finds a path through a person or an earthed part. It reverses no decision and costs little. It does nothing for case (b).

---

## 10. Build and test order

A step marked BENCH powers a part on a bench supply away from the layout and the Pi: each needs the host's yes in that session (D-215, D-264, D-451). Nothing is powered on the layout before the D-451 conditions are recorded as met. Tools for each step are in section 3.7. Programs that must exist: P14 before step 14; P1, P2, P3, P6, P7, P15 and P16 before step 18; P4 and P5 before step 14 (bench) and step 23 (layout); P8 and P11 before step 24.

### 10.1 Now, no power

| Step | Work | Test that must pass |
|---|---|---|
| 1 | Identify what is in hand: microswitch maker and model, turnout model under each turnout, display cord, shield on hut 0, SSD size, meter | A line in the inventory for each |
| 2 | Track, unpowered: find and fix the B5/B6 shorts (D-323); meter checks on the laid turnouts (D-567 JQ-7) | Rail to rail open in every block with each turnout both ways; red to red open across all 8 gap locations |
| 3 | Lift one turnout. Measure tie-bar throw, the spring's holding force, and for a switch in hand: operating force, the gap at which it releases, contact resistance | Gate for the contacts: with the link unhooked from the servo the spring holds the blade against the switch at both ends; a 0.5 mm feeler reads OPEN; **each contact 0.2 ohm or less measured at 0.25 A** (bench supply in current limit, volts across the contact: 50 mV or less). If any fails, stop: section 12, Q7 |
| 4 | Modify that turnout (frog isolated, closure rails bonded); meter the frog polarity rule of 6.4 | Frog open to both stock rails, blades either way |
| 5 | Draw and make the servo bracket, springy link (omega loop in 0.5 to 0.8 mm steel wire) and switch bracket (item 48a); moved by hand | Step 3's gate again on the finished assembly |
| 6 | The other three turnouts; relay | Step 2 again |
| 7 | Control panel, terminal strips, buses, feeders, BD20s threaded, all plugs made and labelled, everything unplugged. Needs the plug families of 6.6 chosen | Each block's rails reach its own strip only; no continuity between any two district strips. **On one node box, try every plug in every other socket: none may seat** |
| 8 | Mains layout: always-on bar, stop in the second half of the wall duplex, tap, cords; nothing in the wall | The two 15 V supplies are the only loads behind the stop; no bar is fed from another bar |
| 9 | Make the two no-5 V leads (item 17) | Meter, each lead: GND to GND, D+ to D+, D- to D-, shell to shell continuous; 5 V pin to 5 V pin open; no continuity between any two different pins |

### 10.2 Before the command stations arrive, BENCH

| Step | Work | Test |
|---|---|---|
| 10 | One AD002 at 5.0 V from the bench supply, pulses from the bench Mega | Stall current 1.08 A or less; no power-on twitch that carries a blade over centre, with the pulse present first |
| 11 | The stop on a lamp | Lamp stays off after release and after mains is pulled and restored, until ON is pressed. Read the label for a Canadian mark. (Repeated at step 17 with the two 15 V supplies as the load) |
| 12 | Contact and relay circuit of 6.4 at 5 V: relays in their screw sockets, switches on short leads, the fuse and MOSFETs of the design fitted | All five rows; each wire opened; A to B shorted. **4.0 V or more across each relay coil** with the supply set to 4.75 V |
| 13 | One reader and tags (tags due 2026-12-29, readers 2027-01-05), from the bench PC through the 5 V USB-serial adapter | Reads at 21.5 mm through cork, tie and rail with a chassis and a steel weight behind the tag; no cross-read at 150 mm; tag UID length recorded (U-31) |
| 14 | One prototype node and a second CAN node (the bench Mega with MCP2515 and ISO1042), when Megas and parts arrive. First: write the 0xFC fuse by ISP on the bare Mega, before the shield and MCP2515 go on. Then: keep-alive, undervoltage ramp, three readers on their longest leads, CAN between the two nodes with the adapter listening, a forced watchdog reset, a short on one node's 12 V feed with the second node running. **No DCC here: there is no DCC source until the boards arrive (step 22a).** USB rule of 6.3 in force | Worst loop pass under 5 ms with everything running, read from the M11 frame on CAN, not from USB; sequence advances at the Pi and no CAN error counter rises; keep-alive opens before 4.3 V; every reader answers at 115200 after 100 power cycles; the node restarts by itself after the watchdog reset; which of fuse or supply hiccup acts first is recorded (F12) |

### 10.3 After the command stations arrive

| Step | Work | Test |
|---|---|---|
| 15 | **Every mains supply**, unplugged from its load: read the label; meter from the output negative and the output positive to the mains earth pin (where there is one) and to each blade. Both kit supplies, both GST40A12 (barrel sleeve and centre to the C14 earth pin), the hut 0 supply, the Pi supply. Also: CAN adapter bus terminals to its USB shell. Record whether the display cord is 2 or 3 prong | A Canadian mark on each; more than 1 Mohm on every reading; adapter bus to shell open. Else replace that supply before anything else. Each reading goes into the row of step 16 |
| 16 | Record that the D-451 conditions are met (isolators fitted on standoffs under covers, every 0 V floating with the readings of step 15, H6 checks, D-660 audit) | A row in decisions.md |
| 17 | Each board alone: no green plug, no black plug, no USB. Count the plugs in pack E (2 green, 1 black per kit). Apply 15 V through the stop. Read the display. Scan for its Wi-Fi with a phone but do not join. Then the stop test of step 11 again with both 15 V supplies as the load | Which is the booster; version; board revision; RailSync resistor size; all six plugs present (else order the spare of item 1 the same day). Stock command station firmware powers its empty output on by itself and runs an access point [SELL-2]: that is why nothing is plugged in. Stop: both displays stay dark after mains is cut and restored |
| 18 | Back up, then flash the stage 0 builds of P1/P2 and P3 (owner's yes each; bench PC, through an isolator and the "BENCH, NO 5 V" lead, 15 V on) | Display shows the KITT build; no access point on a scan; outputs off after start; event 0 with stage 0 |
| 19 | Command station on a short bench track, Pi and broker in stage 0: stop drill and recovery | Stop pressed: track dead, display dark, and the command station gives no reply to `<s>` within 1.0 s (the port name stays, because the isolator holds its pull-up). ON: the board answers again after the recovery of 7.6 rule 9, and which of its three steps was needed is recorded as the standing procedure; it reports STOPPED, power off, and a speed set for cab 9999 before the stop is gone. Then: hang test (a build with a test command that blocks the loop): the broker's reset pulse restarts the board within 2 s through the isolator; the watchdog does the same with the broker stopped |
| 19a | BENCH: one BD20 on the bench track with the loop-back wire (D-378, U-29): 4-core lead of 1.1 m, D11 through 330 ohm, two turns | Reads occupied with 1 kohm across the rails beyond it (15 / 1000 = 15 mA, above its 8 mA trip); reads clear with the tap loads present and nothing else; V+ current measured; the loop-back makes it read occupied; an open LOGIC lead is caught by the loop-back. Record the frequency that works. **Then order the other three BD20 the same day** |
| 20 | Overload on each output of **both boards**. Resistors: 15 / (1.3 x 3.0) = 3.85 ohm, use 3.9 ohm (15 x 15 / 3.9 = 58 W); 15 / (1.3 x 2.0) = 5.77 ohm, use 5.6 ohm (40 W); 15 / (1.3 x 0.25) = 46 ohm, use 47 ohm (4.8 W) on the programming output. Then 2.5 ohm (15 / 2.5 = 6 A, more than the 5 A supply can give: this tests the supply's own limit, U-3), then a dead short, each for seconds only | Firmware trips in about 0.1 s; at most one brief re-power (length on the analyser, U-11); then off; **the board does not restart**. If it restarts on 2.5 ohm or the dead short: F37 must be seen to hold (no second attempt without a person), and U-3's remedy applies |
| 21 | Booster with RailSync: on, off, on; the bounce of 7.4 (on, off after 100 ms, on after 200 ms) from a switch in the pair; reset with RailSync present; overload on A, on B. Then the back-feed test: a 100 ohm 2 W resistor from booster output A to the CS-MAIN strip on each rail (standing in for a train across a gap), command station powered off | Follows RailSync only after 500 ms continuous and only with latches 208 and 209 clear; never in MAIN mode; after a reset with RailSync present it stays off. Back-feed: the booster powers off within 100 ms plus one loop pass and no steady DC stays on either strip (F36). Record the command station's output voltage while it is off and back-fed (U-40) |
| 22 | Latch tests in stage 0: Pi-alive expiry with the broker stopped; P6 stopped with the broker running, then P8; the loop challenge with the expiry loop removed in a test build; `ESTOP_PAUSE` lock (a speed for cab 9999 is refused while 202 is set); clear stop refused while a `RESERVED` flag is set; an unset latch id from 200 to 255 reads false. Run the broker for one hour and log its longest gap between two `</ LATCH 200>` | Every latch clear and event 14 within 1.0 s; with P6 or P8 stopped every latch clear within 0.35 s; challenge alarm within 2 s; longest gap under 250 ms (half the 500 ms check). If the gap is longer, the periods are changed before any train moves |
| 22a | BENCH: the prototype node on the bench track with the command station as its DCC source: DCC-A decode, DCC-B decoder on a second tap, throws, aspects, shown-aspect field | No missed packet in 10 minutes with the loop under 5 ms; which direction bit reads as thrown, and copies per packet (U-16) |
| 22b | BENCH: frog current-breaking case of 6.4 with real current: the command station's output through K-RT and K-FE on soldered or screwed joints into the 5.6 ohm resistor (2.7 A), D8 forced high, the points moved by hand | K-RT never changes over while current flows; if it does, the contacts show no pitting after 50 moves; else redesign before any node is built (U-28) |
| 23 | Fit all four nodes, each after step 14's tests and with its fuse written; Cat5e chain adapter, TC-01, TC-02, TC-03, TC-04, terminator plug in TC-04's "out". (If fewer are fitted at any time, the terminator goes in the "out" socket of the last fitted node and never fewer than two nodes are on the bus.) P14 proves node N is at turnout N. Flash stage 1. Plug in CS-MAIN only. Power on. Coin test at the far point of B1 and B2. Commission the BD20s of B1 and B2 | All four nodes fresh at the Pi; power-on completes (event 10) with 241 only; coin: event 11, all off, STOPPED; each detector reads occupied with a loco, clear without and with the tap loads present, and passes its loop-back |
| 24 | Throws, lined, frog, signals at all four turnouts with a loco shuttling inside one curve block; the route steps of 7.3 with a line-only sequence | Section 8.2's chain, measured; F heads stay at Stop (A1 and A2 are dead in stage 1), which is the correct result |
| 25 | Flash stage 2. **No rolling stock on the layout.** Plug in A1. Power on. First read AC volts rail to rail in B3: about 15 V proves the district is live. Then the phase test: join the two black rails across one gap through 1 kohm, measure AC volts between the two red rails | Near 0 V. About 30 V means out of phase (a meter across one gap alone reads near zero either way, because the two supplies float). Remedy at this step, with only A1 in use: swap the RailSync pair at J110 |
| 26 | Coin test in B3 and B4; commission the BD20 of B3 (and B4 when its detector has arrived; until then B4 counts occupied and no route uses the bypass); a loco driven slowly across each north gap. E-stop reach: with a loco moving slowly inside B3, send `<!>` alone with track power left on | Coin: event 13, all off, STOPPED. No trip on crossing. The loco stops while the booster's display still shows power on (U-13). Then S2 separately, timed |
| 27 | A2 only after D-323 is recorded closed. Flash stage 3; plug in A2 with no rolling stock; step 25 again in B5; step 26 again for the south | As 25 and 26. **Phase remedy here is different:** if A2 alone is out of phase, swap the A2 pair at TS-A2, not at J110 (J110 flips A1 and A2 together and would put A1 wrong) |
| 28 | Stop latencies of section 9 measured with a moving loco; for each of the four locos, whether a keep-alive is fitted and how far it runs on from 30 scale mph when the stop is pressed (U-7) | Each within its sum; run-on distance recorded, and the decoder's packet time-out CV set where there is one |
| 29 | First lap (B1, B3, B2, B5) | Not before every step above is recorded, D-323 is closed, and four detectors (B1, B2, B3, B5) are commissioned: the lap waits for the fourth BD20 |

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
| A switched bar behind the stop, fed from the always-on bar (this document's first issue) | One power bar fed from another through a corded switch; replaced by the stop in the wall and a two-outlet tap |
| `<1 MAIN>` sent by the Pi | It does not pass through EX-RAIL, which has no power-on event [CS566 EXRAIL2.cpp, DCCEXParser.cpp], so either a guard cuts power at once or no guard exists. Power-on is sequence 950 |
| `</ KILL ALL>` to end routes (main today) | Deletes the standing safety loops as well |
| Readers at 38400 as a fall-back | The PN532 must first answer at 115200 in any case |
| CAN sample point 87.5 % | Works, but differs from the library constants the code will use |
| The 2N7000 as the frog relay coil driver; a 1 ohm contact gate | Coil voltage falls below must-operate in the worst case (6.4) |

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

**Q1 (S, M). Where does the booster's RailSync come from on the test oval?** D-412 says a dedicated command-station output; D-440 uses both outputs; no shield was ordered. (a) From the CS-MAIN terminal strip through 1.8 kohm. (b) Give up the programming output. (c) Buy an EX-MotorShield8874. Advice: (a), on condition that step 21's back-feed test passes: with RailSync taken from the CS-MAIN bus, a train across a gap can feed the booster's own output into its input (F36). If the booster then holds on longer than 100 ms plus its loop, (b) or (c) is needed. It is card Q-183 PQ-111, which waits for the report.

**Q2 (S, M). How is each booster district proven live, and how does a signal refuse to clear into a dead one?** D-581 (b) cannot be met on this oval: with D-440 and D-567 every gap is a district boundary and all four facing signals lead across one (main's own check gives 8 errors). (a) D-581's fallback: a second DCC-presence input on each node for the straight it leads into, which also gives the Pi its proof of A1 and A2 (D-630) and replaces D-440's "CSB1-side reader". (b) The command station's RailSync input watches A1. (c) One district for the whole oval. Advice: (a), as the new card D-581 asks for, with A1 = north straight and A2 = south straight recorded in the same row.

**Q3 (S). What is the TRACK POWER STOP?** (a) A corded magnetic paddle switch on the mains side of the two 15 V supplies, with a USB lead to the command station that has no 5 V wire, and both KITT builds starting with power off. (b) A latching relay with DC contacts in both 15 V leads, same lead and builds. (c) Relays in the track outputs. Advice: (a), with (b) as the fall-back if no unit with a Canadian mark is found. (a) has no status contact, so D-574 PQ-501's stop indication would come from the command station giving no reply to a status request within 1.0 s (the port itself does not drop, because the isolator holds its pull-up whenever the Pi powers it) together with the nodes reporting every district dead: confirm that is acceptable. The named switch is a candidate only (item 3): if its label has no Canadian mark or it fails step 11 or step 17, the plan is (b). This is card Q-181 PAQ-1.

**Q4 (S). Is one brief re-power after a trip acceptable under D-441's "no firmware auto-retry"?** Stock DCC-EX cannot switch retry off; a handler stops it after one re-power of about one loop pass. (a) Accept, once the bench shows its length. (b) A KITT fork with the re-power line removed. Advice: (a) if step 20 measures it in milliseconds, else (b).

**Q5 (S). When are the KITT builds flashed?** D-553 (2) says later, not before the first power-on. The stock command station powers its output on at start, runs a Wi-Fi access point and retries for ever. (a) Record the reading: each board's first power-on is alone with nothing plugged into any output, and both KITT builds are flashed and bench-proven before any feeder or RailSync plug goes in. (b) Flash before the first power-on. Advice: (a); it keeps D-553 as answered.

**Q6. Trip currents.** 3000 mA (command station) and 2000 mA (booster), both outputs of a board sharing one figure. No option needed; recorded with the build PR approvals.

**Q7 (S, spending). Point contacts, only if the step 3 gate fails.** (a) Change the bracket so the switch is pressed by the link's over-travel, not against the spring, and test again. (b) Buy low-force gold-contact switches and commission a new logic-level contact circuit, with the route relay driven by transistors and its own bench proof. Advice: (a) first. Nothing to decide if the gate passes.

**Q8. The lead with no 5 V wire is hand-made.** Q-130 asks for certified products only. (a) Accept this one data lead, made from two breakouts, labelled, metered. (b) Find a stock cable sold as data-only and meter it. Advice: (a); it carries no power by construction.

**Q9 (spending). Approve the corrected order list (D-596).** Not on any order: Pi, M.2 HAT+, microSD card, fall-back cooler, 27 W supply (Q-131: required), 9 V hut 0 supply (Q-132), stop, one power bar and one tap, CAN adapter and breakout (D-400: after a Canadian price is read), 5 Megas and 4 shields, 8 more regulators, 8 G2R-2 relays, relay sockets, timer and supervisor chips, coil MOSFETs, resettable fuses, receivers, tap parts, second GST40A12, cords, fuses and fuse blocks, RJ45 breakouts, adapters, plugs, perfboard and small parts (3.5), node cabling (3.6), tools and test equipment (3.7), USB breakouts, keyboard with touchpad (PQ-118), USB-B lead, micro-HDMI cable, 3 BD20 (the day step 19a passes), wire and strips. Advice: approve in three lots: first the Pi side, the tools and one prototype node set plus the bench CAN node; second the other three node sets, only after step 14 and after every TO SELECT line has a part number; third the BD20s after step 19a.

**Q10 (M). Lamps per node.** (a) 12 signal lamps: a two-head facing signal, a one-head main signal, a one-head short-mast bypass signal, each one-head mast with an A plate (the D-396 count, corrected in the CROR review). (b) 27 lamps, three heads everywhere, 4 drivers, no spare lamp pin. Advice: (a) for the oval. The node pin table already fits it.

**Q11 (M). CAN cable pinout and link spec (JQ-14, JQ-15, waiting for the report).** Advice: S-9.7.1.1 pinout; the frame set, ids, layouts and timeouts of sections 5 and 7.7, including the bit timing and the M9 and M10 byte layouts; heartbeat from node to Pi only; at least two nodes on the bus at all times.

**Q12. Addresses, latch ids and sequence numbers.** Turnouts 101 to 104, signals 11 to 43, latches 200 to 255 and sequences 911 to 967 as section 7.2, CAN ids and frame layouts as sections 5 and 7.7. No decision sets them today. Advice: record them as the oval's numbers in the PR that first uses them.

**Q13 (S, spending, small). A plug-in GFCI on the wall outlet that cleaning and mains tools use near the layout?** D-451 requires a GFCI for the full layout, not the oval, and every domain floats, which protects equipment and not people (section 9.3). (a) Buy one listed plug-in GFCI adapter now and make "tools only from that outlet" part of the cleaning rule. (b) Leave it until the full layout. Advice: (a). It reverses nothing and does not replace pulling the plugs, which stays the only cover against both mains conductors on the rails.

Needs a main docs PR but no owner decision: five plugs (D-436 wording), the phase test, BD20s per D-587, the Pi setup text, the fixed device names.

---

## 13. UNVERIFIED, with the bench test that settles each

| # | Not known | Test | If it fails |
|---|---|---|---|
| U-1 | Which unit, if either, arrives as the booster; shipped version; board revision | Step 17 | Flash; both are flashed anyway |
| U-2 | Kit supply: maker, model, Canadian mark, 2 or 3 prong, floating output (seller page returned HTTP 429 on every try by three readers) | Step 15 | Replace with a marked, floating 15 V supply of 5 A or more |
| U-3 | Kit supply over-current behaviour: does it hold 15 V while the driver limits at 6 to 10 A for the 5 to 100 ms before the firmware trips, or fold back first | Step 20, both boards, 2.5 ohm and a dead short | Lowering MAX_CURRENT does not help (the firmware threshold plays no part before the supply collapses). Either a supply that holds 15 V at 10 A or more for 100 ms, or accept F37: a restart that comes back off and STOPPED, one attempt per person's command, proven at step 20 |
| U-4 | RailSync resistor on the boards as shipped | Step 17; touch test after 10 minutes of RailSync | Keep the 1.8 kohm in any case |
| U-5 | TLP2361 input ratings (datasheet text not extractable) | Read the Toshiba sheet | Raise the external value, keeping 3 mA |
| U-6 | Board logic current at 15 V; thermal resistance | Meter; temperature at step 20 | Lower the trip |
| U-7 | Loco currents; CV29 analog bit; each decoder on steady DC; for each of the four locos whether a keep-alive capacitor is fitted and how far it runs on dead rails from 30 scale mph | Programming track; current reading at the first run; step 28 | Set CV29 and the packet time-out CV; raise the trip inside section 4.2; record the run-on distance as a limit |
| U-8 | Rail resistance; real bus and feeder lengths | Coin tests, steps 23 and 26 | More feeders |
| U-9 | POWERTEC 71755: Canadian mark (the page claims UL only); stays off after release and after a mains cut (the page does not say) | Label; step 11 with a lamp; step 17 with both 15 V supplies as the load | Q3 (b) |
| U-10 | Time from stop to dead rails (supply hold-up) | Step 19, timed | Q3 (b) if it is long enough to matter |
| U-11 | Length of the single re-power before the overload handler acts | Step 20 with a scope or the firmware log | Q4 (b) |
| U-12 | Exact reply text of the new units to `<s>`, `</>`, `<!Q>`; the task lines of `</>`. (v5.6.6 source prints no reply to `<0>`, `<1>`, `</ LATCH>` or `</ START>`; that is why the broker reads back) | Record at step 19, pin in tests | |
| U-13 | Whether an e-stop packet reaches a loco through the booster (the sniffer filters some packets from 5.6.2) | Step 26 | Rely on dead rails for A1 and A2; record it |
| U-14 | Booster RailSync handler at boot with RailSync present: expected yes from source [CS566 CommandStation-EX.ino], confirm. Task watchdog: v5.6.6 starts none on the ESP32 [CS566 DCCTimerESP.cpp]; the call that adds one in the KITT build, and that a watchdog restart leaves every output off | Steps 19 and 21 | F25 and F26 stay with the broker reset and the stop |
| U-15 | What an unset latch id from 200 to 255 reads (on both boards); default expander pin ranges | Step 22 | Move the id range |
| U-16 | Copies per accessory packet (3 or 4); which direction bit a node reads as thrown | Logic analyser at step 22a; per turnout at step 24 | Swap in the node table |
| U-17 | SH-C30G: **whether its firmware (the maker's own candleLight build) offers listen-only**; current behind the isolator (limit about 97 mA); isolation rating; USB id; terminator switch or jumper and its state as shipped; terminal order (the maker page shows two) [SHC30G] | On arrival, before any node is built around it: `ip -details link show` must list LISTEN-ONLY among the supported modes, and `ip link set kittcan0 type can bitrate 125000 listen-only on` must succeed. Then an inline USB meter for an hour, listen-only, bus busy | Listen-only missing: reflash stock candleLight or use D-400's fall-back adapter. Current too high: straight on the Pi, with D-267 and D-400 (3) amended |
| U-18 | ADuM4160 rating; ADuM5000 input current; the 2107 as shipped against its published schematic | Read the Analog Devices sheets; inspect on arrival | |
| U-19 | Cooler, SSD and Pi currents; SSD size against the M.2 HAT+ (2230 or 2242 only) | `vcgencmd pmic_read_adc`, `get_throttled` under load; measure the SSD | Cut USB loads; another SSD |
| U-20 | CH340C supply net (3.3 V, not VBUS) on the boards as shipped; no serial number | Meter, unpowered; `udevadm info` | If on VBUS the no-5 V lead kills the link and Q3 must be reworked |
| U-21 | Whether the Pi re-finds a command station that returns after a stop: by waiting, by a root-hub rebind, or only by a re-plug (a device reset cannot work on a device that never enumerated). Whether the DTR/RTS reset pulse reaches the board through the isolator | Step 19 | The manual re-plug of isolator 1's Micro-B lead becomes the written procedure after every stop; F25 then rests on the watchdog and the stop |
| U-22 | AD002 stall, running and idle current, voltage range, power-on twitch | Step 10 | 2 A accessory regulator |
| U-23 | Servo travel time; relay release time with a flyback diode | Step 12, step 24 | Adjust the waits |
| U-24 | Microswitch in hand: maker, force, differential, contact material; Peco throw and spring force | Step 3 | Q7 |
| U-25 | Pin-change interrupts on A8 to A15 of the Mega (from the Arduino pin list through a search summary; datasheet not opened) | Read the ATmega2560 datasheet before the pin is drawn | Use D13 (D11 and D12 now carry the loop-backs) |
| U-26 | Processor load of two DCC edge streams plus three serial ports; that NmraDcc needs only `micros()` and the Servo library takes Timer5, leaving Timer1 free | Steps 14 and 22a | Shorter DCC-B windows; move the loop-back to Timer3 or Timer4 pins |
| U-27 | CD74HC123E and TL7705ACP: named from the TI product pages [HC123, TL7705]; both PDF sheets were fetched and their text could not be extracted. Not read: the HC123 pulse-width formula and R, C limits; the TL7705A supply range, output current, timing capacitor and hysteresis | Read both sheets on paper; step 14 sets the pulse to 100 ms and ramps the rail | No node board is laid out before this |
| U-28 | The contact circuit of 6.4 as a whole | Step 12 (logic, coil volts), step 22b (breaking real current) | Redesign before any node is built |
| U-29 | BD20 loop-back: frequency and turns needed against 8 mA sensitivity; V+ current | Step 19a | More turns; another Timer1 frequency |
| U-30 | Which clock module was ordered; its address and pull-ups | Read the order line | |
| U-31 | Read distance through cork, tie and rail with metal behind a 25 mm tag; whether the readers are the Elechouse design; tag UID length | Step 13 | Tag mounting or anti-metal tags (D-584 JQ-11) |
| U-32 | Reader time per attempt; HSU reach at 115200; that the PN532 always starts at 115200 (from memory of the NXP manual); reader current | Steps 13 and 14 | Shorter reader leads; keep the 30 scale mph limit |
| U-33 | Isolated straight length (500 mm assumed) | Measure | Fewer or closer readers, with a recorded exception |
| U-34 | OKI efficiency at 12 V and derating in a closed box; R1SX output at light load | Full node current and box temperature at step 14; measure VCC2 before fitting the ISO1042 | Vent or derate |
| U-35 | G2R-1-E normally-closed contact rating; G2R pin pattern; the socket type for each relay; the 70 % must-operate figure (the document's 3.5 V, Omron sheet not re-read) | Omron sheet | The rule that only K-FE makes or breaks frog current already covers the contact rating |
| U-36 | GST40A12: whether -V is bonded to the earth pin (the Mean Well sheet was fetched and its text not extractable; a search summary gives output to earth 0.5 kVAC), and its Canadian mark. Pi supply and hut 0 supply marks; adapter and plug ratings; 20 AWG cable rating (D-566) | Step 15 with a meter; labels and sheets on purchase | A supply whose output is earthed is replaced before anything is powered |
| U-37 | KS0002 current; KS0006 header positions for D14 to D21 and D50 to D53 | Inspect one of each | |
| U-38 | LED parts and resistor values; TSAL6200 forward voltage; beam range, sunlight, crosstalk | Choose and read; bench the beams | |
| U-39 | The office or Canadian rule on a power bar fed from another, and on a cordless tap on a corded switch | Ask the building; read the bar's label | One short listed two-outlet cord in place of the tap |
| U-40 | Whether the EX-CSB1 output is high-impedance when off, and what a dead board does when its track terminals are fed (DRV8874 sleep state on this board not read) | Step 21 back-feed test | Q1 (b) or (c) |
| U-41 | A logic-level MOSFET with 0.5 ohm or less at 4.5 V gate (the Infineon IRLZ44N sheet was fetched; its text could not be extracted) | Read a sheet; step 12 coil volts | Any part that gives 4.0 V at the coil |
| U-42 | Resettable fuse parts: hold and trip current, resistance after a trip, voltage rating (the Bourns MF-R sheet was fetched; its text could not be extracted) | Read a sheet; step 12 | For the contact feed, a 0.75 A part if 0.5 A parts are above 1.2 ohm |
| U-43 | Contents of pack E (2 green plugs, 1 black plug per kit) | Step 17 | Order the spare plug the same day |
| U-44 | KS0002 bootloader after a watchdog reset (some Mega bootloaders loop in reset); the Wire library's timeout call; clearing time of a 2 A fast fuse at 1.75 to 2.5 times its rating (all from memory, not read) | Step 14 | A known bootloader by ISP; the clock read dropped; F12 as written |

---

## 14. Findings answered (round 1)

| Id | Change | Section |
|---|---|---|
| O-power-1 | Mains-on-rails replay with three cases, what survives each, the plain statement that floating protects equipment and not people, pulling the plugs as the only cover for both conductors on the rails, and a plug-in GFCI offered | 9.3, 8.3 step 4, Q13, item 5a |
| O-power-2 | Step 15 meters every mains supply and the CAN adapter bus side; readings recorded at step 16 | 10.3 steps 15, 16; 4.2; 4.7; U-36 |
| O-power-3 | Stop plugs into the wall duplex; switched bar replaced by a two-outlet tap; no bar feeds a bar | 4.1, items 4 and 5, step 8, U-39 |
| O-power-4 | Both boards restart off and STOPPED; the booster holds off when it restarts with RailSync present (boot hold 208), so there is one attempt per person's command; step 20 on both boards with a dead short; U-3's remedy rewritten | 7.3 (a), 7.4, F37, step 20, U-3 |
| O-power-5 | Fault row for a train across a gap when CS-MAIN goes off; DC latch added to F26; back-feed bench test; made a condition of Q1 (a) | F36, F26, step 21, Q1, U-40 |
| O-power-6 | Track-side and node-side plugs in different families, coding keys on the two DCC plugs, a no-seat test | 6.6, step 7, F40 |
| O-power-7 | A resettable fuse on every 5 V feed that leaves the box (six per node) | 4.3, item 46, 6.4, U-42 |
| O-power-8 | Coil-voltage sum redone with both contacts, the fuse, the lead and the lowest rail; coil drivers changed to a low-resistance MOSFET; contact gate 0.2 ohm at 0.25 A; 4.0 V required at the coil | 6.4, item 34a, steps 3 and 12, U-41 |
| O-power-9 | Stated that one node's 12 V fault may drop both nodes of the pair and what the fuse is for; step 14 records which acts first | 4.2, F12, step 14 |
| O-power-10 | Stop marked "part not confirmed"; Q3 (b) named as the plan if label or test fails; mains-cut test repeated with the real load | item 3, 4.1, steps 11 and 17, Q3, U-9 |
| O-power-11 | TS-MAIN is 6-way with two combs; terminal use drawn | 6.1, item 6 |
| O-power-12 | Isolators on standoffs under covers; two empty perfboard rows between track-side and node nets | items 15, 15a; 4.7; 6.4 |
| O-power-13 | UTP leads, shell pins unconnected, reader screens to node 0 V at the node end only | item 53, 4.7, section 5 L11 and L12 |
| O-power-14 | Pi-alive expiry powers off; S3 and P2 agree | 7.3 (c), S3 |
| O-data-1 | USB rule for a node; loop figures from the M11 frame | 6.3, 4.7, step 14 |
| O-data-2 | BD20 lead is 4-core with a 4-pin plug; loop returned to terminal 1 at the BD20 | L13, 6.6, item 63 |
| O-data-3 | Loop-backs moved to D11 and D12 on Timer1; D4 and D5 spare; timer line updated | 6.3, 7.5 |
| O-data-4 | M10 fixed at 8 bytes with a read counter and no age | 7.7 M10, P9 |
| O-data-5 | Step 14 uses two CAN nodes; terminator in the last fitted node; never one node alone | step 14, step 23, section 5, item 25 |
| O-data-6 | Listen-only support added to U-17 and to the arrival check | U-17, item 19, L2, F32 |
| O-data-7 | Port recovery written in order: wait, root-hub rebind, manual re-plug; step 19 records the standing procedure | 7.6 rule 9, 8.1 step 4, step 19, U-21 |
| O-data-8 | The library's timing chosen (75 %), with its registers and arithmetic | section 5 L11 |
| O-data-9 | Arduino interrupt numbers stated | 6.3 rows D2, D3 |
| O-data-10 | GND and twist added to the lead test | step 9, 6.1 |
| O-data-11 | 38400 fall-back removed; pass test at 115200 after 100 power cycles | L12, step 14, U-32 |
| O-data-12 | Node id above the NmraDcc EEPROM range; I2C timeout and clock out of the safety path; watchdog-reset test; ISP programmer listed and the fuse written before the shield | 7.5, 4.3, step 14, item 69, U-44 |
| O-logic-1 | Power-on is EX-RAIL sequence 950; `<1 MAIN>` removed from the allowlist; latch 201 set only after the districts are proven; a separate guard | 7.3 (d), (e); 7.6 rule 10; M2; 7.2 |
| O-logic-2 | `KILL ALL` banned in P2, P7 and P11; loop challenge on latch 204 proves the expiry loop each second | 7.3 rule 1, P11, 7.6 step 5 and rule 10, F38, step 22 |
| O-logic-3 | STOPPED latch 202 with `ESTOP_PAUSE` on every stop cause and at every start; routes end themselves within 5 s; "clear stop" is a separate command by a person, refused while any reservation or route task remains; no clock-started routes | 7.3 (a), (f), (g), rule 3; M17b; 9 intro; S2, S3; P11 |
| O-logic-4 | Power off chosen; Power column corrected in S3, F8 to F11 and the rows that follow from the district rule | 9.1, 9.2 |
| O-logic-5 | District voting rule, "off confirmed" rule, disagreement alarm, out-of-service mark, one stage file | 7.6 rules 6 and 7, F22, F23, P16 |
| O-logic-6 | Named stage builds 0 to 3; all four nodes fitted before any stage with districts | 7.1 P16 and stage table, steps 18 to 27 |
| O-logic-7 | Twelve "head shows proceed" latches 244 to 255; the route waits for them and its guard watches the next head | 7.2, 7.3 route steps 5 and 7, M7, M9, F24 |
| O-logic-8 | Positive ids only; line first, then block-clear, then heads; block-clear counts only until the train's own entry | 7.3 rules 2 and route steps 3, 4, 7 |
| O-logic-9 | M16 route start, M17a and M17b, M18 event lines with a code list, M19 turnout request; latches confirmed by `</>` read-back | 7.7, 7.6 step 5 |
| O-logic-10 | Every value carries its CAN receive stamp; latch 200 sent only from the pass that checked every age; bench test | P6, P8, 7.6 steps 1 to 4, F39, step 22 |
| O-logic-11 | F25 rewritten (DCC continues, trains keep their speed); broker reset after 1.0 s made a requirement; watchdog added to the KITT builds; operator rule | F25, 7.6 rule 8, P1, 8.2, step 19, U-14 |
| O-logic-12 | E-stop, 100 ms, power off in every scripted stop; keep-alive run-on added to U-7 and step 28 | 7.3 rule 4 and (f), S1, S2, U-7, step 28 |
| O-logic-13 | F11 split in three; stale frames aborted after 100 ms; second CAN node on the bench | F11a to F11c, 7.5, step 14 |
| O-logic-14 | Booster on rule rewritten with a polled flag and a "dropped" latch held for 600 ms; worked example | 7.4 |
| O-logic-15 | Start order written as it will happen: bar, stop, then the broker started by a person | 8.1, 7.6 rule 12 |
| O-logic-16 | Watchdog-reset test and ISP bootloader fall-back; U-14 changed to "expected yes"; the booster no longer re-powers by itself after a reset | step 14, U-44, U-14, 7.4 |
| O-logic-17 | Refused throws discarded and reported; Pi-alive margin raised to five periods and the worst gap measured for an hour | 7.5, F20, M8, step 22 |
| O-fit-1 | Stage 0 build for the bench steps; nodes fitted before stage 1; A1 live for stage 2; each step names its stage; programs needed before each step listed | 7.1 stage table, section 10 head, steps 18 to 27 |
| O-fit-2 | Stated plainly that the node is a design with open parts; timer and supervisor named from pages read; small parts, cabling and brackets listed; no node order before the open lines close | section 3 head, 3.3, 3.5, 3.6, 1.3, Q9 |
| O-fit-3 | Phase test done with the district live and proven, no rolling stock; remedy per case | steps 25, 27, F27 |
| O-fit-4 | DCC part of the prototype test moved to step 22a after the boards are flashed; second CAN node; two nodes always | steps 14, 22a, 23 |
| O-fit-5 | Stop drill criterion is "no reply within 1.0 s", not "port lost"; Q3 reworded | step 19, Q3 |
| O-fit-6 | Tools and test equipment listed with the step that needs each; the 2.5 ohm load named as a test of the supply | 3.7, step 20 |
| O-fit-7 | BD20 bench step 19a, order the same day, per-block commissioning, lap waits for the fourth detector | steps 19a, 23, 26, 29; item 10 |
| O-fit-8 | microSD card, fall-back cooler, fall-back display; header rule reworded | items 13a, 13b, 22; 4.7 |
| O-fit-9 | Two leads, plug breakouts listed, full meter test | items 17, 17a; step 9; 6.2; step 18 |
| O-fit-10 | E-stop reach tested on a moving loco with power left on, S2 separately | step 26 |
| O-fit-11 | Contact test split: logic and coil volts at 5 V, breaking real current after the boards arrive | steps 12, 22b |
| O-fit-12 | As O-power-2; display cord recorded | step 15 |
| O-fit-13 | 6-way TS-MAIN with combs, splice parts, eight tap strips, 18 AWG tails | items 6, 6b, 6c, 8a; 6.1 |
| O-fit-14 | CS-MAIN arms run on to both node boxes; 3 m leads for the two long runs; terminator rule and how to make it | 2.3, 6.1, items 8, 53, 54, step 23 |
| O-fit-15 | 8-outlet bar; 2N7000 count redone (24 needed, 30 listed); one spare regulator; two fuse blocks | items 5, 34, 32, 45a |
| O-fit-16 | Pack E marked UNVERIFIED; plugs counted at step 17; spare named | item 1, step 17, U-43 |

## 15. Findings not accepted

None is rejected. Four are answered by a different fix from the one proposed, and one fix could only be answered in part:

| Id | Proposed | Done instead, and why |
|---|---|---|
| O-power-4 | A restart-count flag in P3 that survives a brown-out | EX-RAIL has no storage that survives a restart, so a count cannot be kept. The same result comes from a rule that needs no memory: a booster that finds RailSync present in its first 2 s holds off until RailSync has gone off (7.4), and the command station always starts STOPPED |
| O-logic-14 | A "dropped" latch that the on handler clears at its start, or a poll in ten steps | The first has the same hole (a second "on" clears the latch the first task is about to test) and the second misses a drop shorter than one poll. Both are used together, with the latch cleared only by the off handler 600 ms after the last drop (7.4) |
| O-data-8 | Either set of registers | The library's 75 % timing is taken, so the document and the code cannot disagree |
| O-power-3 | A listed two-way tap or one short listed cord | The tap is taken, but the rule it must meet was not read (U-39) |
| O-power-10, O-fit-2 | Name an alternative stop with a Canadian mark; name sockets, fuses, diode and plugs from sheets | Not done: no such part could be read today (four sheets fetched, none extractable). The lines stay TO SELECT with the requirement each part must meet, Q3 (b) is named as the plan for the stop, and section 3 says the node is not yet buildable |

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
| HC123 | https://www.ti.com/product/CD74HC123 (product page read 2026-12-23: 2 V to 6 V, retriggerable, reset ends the pulse, 5.2 mA, PDIP) |
| TL7705 | https://www.ti.com/product/TL7705A (product page read 2026-12-23: 4.55 V typical, 2 %, active-high and active-low outputs, PDIP-8). 4.55 x 0.98 = 4.46 V, 4.55 x 1.02 = 4.64 V |
| MCPLIB | https://raw.githubusercontent.com/coryjfowler/MCP_CAN_lib/master/mcp_can_dfs.h (constants as quoted by the round 1 review) |
| MEGAPINS, SERVOT | https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/variants/mega/pins_arduino.h ; https://raw.githubusercontent.com/arduino-libraries/Servo/master/src/avr/ServoTimers.h (as quoted by the round 1 review) |
| SHC30G | https://www.deshide.com/product-details_SH-C30G.html (as read by the round 1 review) |
| CS566, read 2026-12-23 for this revision | EXRAILMacros.h (ESTOP_PAUSE, ATTIMEOUT, SET_POWER, ONRAILSYNCON, ONOVERLOAD, PRINT, KILLALL), EXRAIL2Parser.cpp (`</>` reply with LATCHED and RESERVED, START forms, KILL ALL, no reply to LATCH or START), DCCEXParser.cpp (`<!P>`, `<!R>`, `<!Q>`; no reply to power commands), DCCTimerESP.cpp (no watchdog), all under https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/v5.6.6-Prod/ . DCC.cpp, DCCRMT.cpp, EXRAIL2.cpp and CommandStation-EX.ino facts are as quoted by the round 1 review, not re-read |
| PT | https://powertecproducts.com/71755-120v-9a-on-off-magnetic-paddle-switch-with-standard-cords |

Fetched for this revision and not readable (PDF text not extractable): https://www.ti.com/lit/ds/symlink/tl7705a.pdf , https://www.ti.com/lit/ds/symlink/cd74hc123.pdf , the Infineon IRLZ44N sheet, https://www.bourns.com/docs/Product-Datasheets/mfr.pdf . Not fetched again: the Mean Well GST40A sheet, the Omron G2R sheet, the NXP PN532 manual.

Tried again for the first issue and not read: https://dccsc.ca/products/csb1-p (HTTP 429), the Nexperia 74HC123 datasheet (HTTP 403), a Microchip supervisor datasheet (no text extracted), the Arduino SoftwareSerial page (empty; its pin list reached only through a search summary).
