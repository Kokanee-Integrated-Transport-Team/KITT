> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# Test oval, area E: parts, fit and build

Written 2026-12-23 (Vancouver) for Ron, D-683 and D-685. Paper check only: nothing was bought, built, wired, powered, posted or edited in either repository. Basis: KITT-main at 53ca07c, decisions.md to D-687, system-review.md (physical connections audit of 2026-12-22 and item J), the order list and node BOM of 2026-12-21, and the maker pages listed in section 14.

How to read the status words. **Read today** means I read the figure on the maker or seller page named. **Audit** means the 2026-12-22 audit or item J read it from the source it names and I did not re-read it. **UNVERIFIED** means nobody has read it from the maker or measured it; the check it needs is given. Lengths are estimates from the 4 ft x 8 ft table (1.22 m x 2.44 m) and the track plan, not measurements.

## 1. Result in one page

The oval can be built from parts that exist, but not exactly as the order list and drawings stand today. Seven things do not work as decided (section 12). None needs a new kind of hardware; each has a small change.

| # | What does not work as decided | Smallest change | Decision it needs |
|---|---|---|---|
| CW-1 | Booster districts A1 and A2 have no presence proof that can be built: all four turnout Megas tap the command station's main district, and no CSB1 inputs are used | A second DCC presence input on each turnout Mega for the booster district beside it | D-581 fallback (a) as a new card; amends where D-440's detectors sit |
| CW-2 | The 16 microswitches in hand (5 A class) cannot be shown to meet three needs at once: logic-level contact current, a force the Peco spring can hold, and a 0.5 mm blade gap read as open | Buy 10 low-force gold-contact switches (Omron SS-01GL-E class) after a one-hour bench measurement of the ones in hand | Spending approval; D-567 JQ-4 unchanged |
| CW-3 | The TRACK POWER STOP does not latch if the command station's USB lead carries 5 V: the board's logic stays up on the isolator and keeps the stored speeds | USB-A to USB-C lead with the 5 V conductor open between isolator and CSB1; the 4 cables ordered do not fit this link | D-686's open item (lead not chosen) |
| CW-4 | Each CSB1 kit has a 15 V 5 A supply into a 5 A jack, but the booster's two outputs trip at 5 A each (10 A) and the command station's main output alone trips at 5 A | Current limit set in each build: 3500 mA command station, 2000 mA booster | None new; note on D-553 that short tests on stock firmware prove nothing |
| CW-5 | RailSync from a 15 V track output straight into the booster input overloads the input resistor (audit figure, not confirmed on the board bought) | 1.8 kohm 0.5 W resistor in series at the booster's RailSync plug | None; build detail under D-412 and D-589 PQ-111 |
| CW-6 | The turnout node cannot be assembled from the order list: jack does not fit perfboard, two chips are surface-mount, the keep-alive switch cannot carry the servo, one regulator listed where three are needed, one 12 V supply where two are decided | Corrected lines in section 2 | Purchase approvals only (D-596); D-633 already decides the second supply |
| CW-7 | 'Unplug the feeders at every CSB1' leaves the main bus still wired to the booster's RailSync input | Unplug the RailSync plug too: five plugs, not four | None; a docs change under D-436 |

What can be done before the CSB1s arrive: sections 13.1 and 13.2 (identify the parts in hand, all unpowered track and turnout work, the mains layout, the supply checks that need no power).

## 2. Parts list

States: **in hand**, **ordered**, **approved** (decided, order not recorded), **to buy** (needed, no approval recorded), **not chosen** (no model yet). Quantities are for the oval; 'spare' is noted where the lists carry a fifth node set.

### 2.1 Track power, command and isolation

| # | Part | Qty | Exact model | State | Source of the facts |
|---|---|---|---|---|---|
| A1 | Command station and booster | 2 | DCC-EX EX-CSB1, kit csb1-cp ('Classic + Power Supply'), each with board, hardware packs D and E, 1.3 in OLED, carrier plate | ordered, due 2027-01-04 to 2027-01-12 | D-687. Maker: 2 outputs, 'up to 5A', input 12 to 25 V DC, USB-C (https://dcc-ex.com/mkdocs-test/products/ex-csb1/, read today). Seller page https://dccsc.ca/products/item-csb1-cp returned HTTP 429 four times today: contents of packs D and E and what the 'booster version' changes are UNVERIFIED |
| A2 | CSB1 supply | 2 | 15 V 5 A, in the kit; brand and model not known | ordered | D-687. Maker store: '15V, 5Amp (N-0 Scale)', no brand or approval mark given (https://store.dcc-ex.com/products/ex-csb1-express-command-station-booster-with-power-supply, read today). Canadian mark UNVERIFIED: read the label on arrival (section 8) |
| A3 | Track output plugs | 4 + 1 | Pluggable male screw plugs supplied with the CSB1, one per output A and B, plus the RailSync plug | ordered with A1 | 'pluggable male screw terminals accept 16 to 28 AWG' (https://dcc-ex.com/ex-commandstation/rtr-connecting.html, read today). Current rating of the plug UNVERIFIED (Phoenix page refused, HTTP 403; audit names Phoenix MC 1,5/2-G-3,5) |
| A4 | USB isolator | 4 (3 used on the oval) | Adafruit 2107 | ordered | D-686, D-687. Micro USB in, USB-A out, 100 mA on the isolated side, 52 x 30 x 10 mm, no enclosure listed (https://www.adafruit.com/product/2107, read today) |
| A5 | Pi-side USB leads | 4 | USB-A to Micro-B | ordered | D-687. Fits Pi to isolator input only |
| A6 | Isolator to CSB1 lead | 1 | USB-A plug to USB-C plug, USB 2.0, **5 V (VBUS) conductor open** | not chosen; to buy or make | D-686 leaves it open; audit L-2, PA-1. See CW-3 |
| A7 | Isolator to hut 0 Mega lead | 1 | USB-A to USB-B | to buy (the old lead was in the fault: H6 or replace) | Audit L-4 |
| A8 | TRACK POWER STOP | 1 | Variant TPS-A: POWERTEC 71755 magnetic paddle switch, 120 V 9 A, corded | not chosen | Section 9 |
| A9 | Switched bar for the two CSB1 supplies | 1 | 2 or more outlets, 15 A, Canadian mark | to buy | D-242; section 9 |
| A10 | Always-on power bar | 1 | 6 or more outlets, 15 A, own breaker, Canadian mark | to buy | D-242. Loads: Pi, display, hut 0 Mega supply, two 12 V node supplies = 5 plugs |
| A11 | RailSync series resistor | 1 + spare | 1.8 kohm 0.5 W, metal film, in the pair at the booster plug | to buy | Audit L-25, PA-24; CW-5 |
| A12 | Terminal block at each CSB1 | 2 | Screw barrier strip, 4-way or more, 10 A or more, 14 AWG | to buy | Audit L-23: 14 AWG bus does not fit the 16 to 28 AWG plug |
| A13 | Raspberry Pi 5 16 GB, M.2 HAT+, 27 W supply | 1 set | CanaKit PI5-16GB, RSP-M2HAT, Raspberry Pi 27 W USB-C | approved (D-401); order not recorded | D-401. Canadian mark on the 27 W supply UNVERIFIED (audit P-2) |
| A14 | Keyboard and pointer | 1 | Variant HID-A: one wired keyboard with built-in touchpad | not chosen | Section 11. The Pi has 4 USB-A ports (audit P-1); the oval uses 3 for isolators |
| A15 | Micro-HDMI to HDMI cable and display | 1 | not recorded | display in hand (H6 not recorded); cable to buy | Audit L-18 |
| A16 | CAN gateway | 1 | DSD TECH SH-C30G, with its 1 m USB-A to USB-B lead | approved (D-400, D-403); not ordered | USB Type B, 4-pin 5.0 mm terminal, built-in 120 ohm (audit P-6). Current draw not published: must stay under about 95 mA behind the isolator, UNVERIFIED |
| A17 | RJ45 breakout for the gateway | 1 | RJ45 to screw terminals | to buy | Order list line 24 |

### 2.2 Track

| # | Part | Qty | Exact model | State | Source |
|---|---|---|---|---|---|
| B1 | Turnouts | 4 | Peco code 100 Electrofrog: SL-E88 (right) x2 for T1 and T3, SL-E89 (left) x2 for T2 and T4 | in hand and laid; model on the table TO CONFIRM | D-541 (4), D-567 JQ-7; item J J-39 |
| B2 | Plain track | about 7.5 m of main plus two bypasses | Code 100, maker not recorded | in hand, laid | kitt/layouts/oval-4x8/README.md |
| B3 | Insulated joiners | 32 (16 gap positions x 2 rails) + spares | Code 100 insulated joiners | in hand or to buy: not recorded | README 'Insulated gaps (16)'; J-39 |
| B4 | Closure rail bonds and frog wires | 8 bonds, 4 frog wires | 24 AWG flexible bond; 18 AWG frog wire | to buy | J-3; wiringfordcc.com/switches_peco.htm (read today: remove the jumpers shown, bond or feed the closure rails, insulated joiners on the frog rails) |
| B5 | District bus | 3 pairs | 14 AWG stranded, red and black | to buy | Audit P-63 |
| B6 | Feeders | 12 (6 blocks x 2) | 20 AWG, under 300 mm | to buy | D-566 (20 AWG accepted; rating of the cable bought to be read) |
| B7 | Block detectors | 6 | NCE BD20 | 3 in hand; 3 not chosen (build or buy) | D-341; D-587 puts them on the turnout Megas |
| B8 | Programming track | 1 | 1 ft of code 100, isolated | in hand per the README (TO CONFIRM) | README |

### 2.3 Turnout nodes (4 on the oval; the lists carry a fifth set as a spare)

| # | Part | Per node | Oval qty | Exact model | State | Source and note |
|---|---|---|---|---|---|---|
| C1 | Controller | 1 | 4 | Keyestudio KS0002 Mega 2560 R3 | approved (D-403, D-408, working assumption per D-539); not ordered | Order list |
| C2 | Shield | 1 | 4 | Keyestudio KS0006 Mega Sensor Shield V1 | approved; not ordered | Which headers carry D14 to D19 is UNVERIFIED (item J G1) |
| C3 | Servo | 1 | 4 | Adeept AD002 | **in hand (8)** | D-687. Section 5 |
| C4 | Point contacts | 2 | 8 | 'Micro switch 5 A 250 V', maker and model not recorded | **in hand (16)**; see CW-2 | D-687 |
| C5 | Readers | 3 | 12 | PN532 NFC RFID module V3 | **ordered (15)**: 10 due 2027-01-05 | D-687; D-409; D-585 PQ-110 (a) |
| C6 | Tags | n/a | 50 | 25 mm S50 1K stickers, ISO 14443A | **ordered**, due 2026-12-29 | D-687 |
| C7 | Clock | 1 | 4 | model not recorded ('one clock', Adafruit) | 1 ordered; 3 not chosen | D-555, D-687 |
| C8 | CAN controller | 1 | 4 | MCP2515-I/P, ABL-8.000MHZ-B2, 2 x 22 pF | approved; not ordered | Order list line 26 |
| C9 | CAN transceiver | 1 | 4 | TI ISO1042BDWR + SOIC-16 **wide** adapter | chip approved; adapter to buy | CW-6 |
| C10 | Isolated DC-DC | 1 | 4 | RECOM R1SX-0505-R + adapter + 270 ohm 0.25 W preload | chip approved; adapter and preload to buy | Audit L-43: preload about 20 mA; 5 V / 270 ohm = 18.5 mA, 93 mW |
| C11 | 5 V regulators | 3 | 12 | Murata OKI-78SR-5/1.5-W36-C | 5 approved; 10 more to buy ($85.20 CAD, item J G17) | Item J J-11: logic, switched accessory, readers |
| C12 | Frog relays | 2 | 8 | Omron G2R-1-E DC5 | approved (order list: 10) | Section 7 |
| C13 | Keep-alive relay | 1 | 4 | Omron G2R-2 DC5 | to buy (5) | Item J J-1, G9 |
| C14 | Relay sockets | 3 | 12 | not chosen | not chosen | G2R pin pattern against 2.54 mm perfboard UNVERIFIED |
| C15 | Keep-alive timer | 1 | 4 | not chosen | not chosen | Item J G2: no part exists on any list |
| C16 | Route relay latch | 1 | 4 | not designed | not chosen | Item J G3 |
| C17 | DCC tap | 1 (2 with CW-1) | 4 (8) | 6N137, 2 x 510 ohm 0.5 W at the bus end, 1N4148, 1 kohm pull-up | to buy; on no list | Audit L-49 |
| C18 | IR beams | 3 | 12 | Vishay TSSP4038 + TSAL6200, per-beam 2N7000 gate | emitters approved; receivers to buy | D-416, D-585 PQ-108 (a) |
| C19 | Lamp drivers | 2 | 8 | Toshiba TBD62083APG | approved (10) | Order list |
| C20 | Lamps | 16 | 64 | 3 mm LEDs and resistors, part not chosen | not chosen | Item J G6 |
| C21 | RJ45 | 2 | 8 | RJ45 breakout board with 2.54 mm pins or screws (replaces Wurth 615008144221) | to buy | CW-6 |
| C22 | Node 12 V input fuse | 1 | 4 + spares | 2 A fast-blow, 5 x 20 mm, inline holder rated 250 V 5 A or more | to buy | Audit: Murata asks for 2 A fast-blow per OKI input; node worst case 1.22 A = 61 % |
| C23 | 5 V rail protection | 2 | 8 | PTC or fuse: 1.5 A accessory rail, 0.75 A reader rail | not chosen | Item J J-13 |
| C24 | Reverse-polarity diode | 1 | 4 | Schottky, 3 A or more, 40 V or more | not chosen | Item J J-12 |
| C25 | Keyed plugs | 1 set | 4 sets | section 3.3 | not chosen | Item J J-12 |
| C26 | Box | 1 | 4 | section 10 | not chosen | D-456; item J G7 |
| C27 | Servo mount, linkage wire, switch bracket | 1 set | 4 | not designed | not chosen | Item J J-23, J-27 |

### 2.4 Node power, CAN and hut 0

| # | Part | Qty | Exact model | State | Source |
|---|---|---|---|---|---|
| D1 | 12 V node supply | 2 | MEAN WELL GST40A12-P1J, 12 V 3.34 A | 1 approved, second decided (D-633) and needs its purchase record | D-633: two nodes each, 29.4 W of 40 W = 73 % |
| D2 | Mains cord for D1 | 2 | IEC C13 to NEMA 5-15P, Canadian mark | to buy; on no list | Audit P-53: C14 inlet |
| D3 | Barrel socket to screw adapter | 2 | 5.5 x 2.1 mm socket, rated 3.34 A or more | to buy; rating to read | Item J J-35 |
| D4 | 12 V feed wire | 4 pairs | 18 AWG, up to 3 m each | to buy | Item J: 0.15 V drop over 3 m |
| D5 | Cat5e patch leads | 5 | 1 x 1 m, 3 x 2 m, 1 spare | to buy | Section 3.2 |
| D6 | CAN terminator | 1 + spare | 120 ohm 0.25 W in an RJ45 plug, at the last node | to buy | The gateway's built-in 120 ohm is the other end |
| D7 | Hut 0 Mega and sensor shield v1.3 | 1 | Arduino Mega 2560 | in hand; passed the pin test of 2026-12-16 | docs/om/products.md |
| D8 | Hut 0 Mega supply | 1 | 9 V DC, 1 A or more, 5.5 x 2.1 mm centre positive, Canadian mark; model not chosen | not chosen | Audit L-4: barrel jack at 7.5 to 9 V, never the 5V pin |

## 3. Cables and joints, both ends

### 3.1 Mains and DC power

| # | From (connector, gender) | To (connector, gender) | Wire | Length | State |
|---|---|---|---|---|---|
| W1 | Wall outlet NEMA 5-15R | Always-on bar plug 5-15P | bar's own cord | 1.8 m | to buy |
| W2 | Always-on bar 5-15R | TRACK POWER STOP plug 5-15P | switch's own cord, 14 AWG SJT | 1.7 m (5.5 ft, maker) | TPS-A |
| W3 | TRACK POWER STOP socket 5-15R | Switched bar plug 5-15P | 14 AWG SJT | 0.45 m (1.5 ft, maker) | TPS-A |
| W4 | Switched bar 5-15R x2 | 15 V supply mains plug x2 | supply's own cord | as supplied | with A2 |
| W5 | 15 V supply barrel plug 5.5 x 2.1 mm (male sleeve, female pin hole) | CSB1 J201 jack, 2.1 mm pin | supply's own lead, **not cut** | as supplied | with A2 |
| W6 | Always-on bar 5-15R x2 | GST40A12 C14 inlet, through a C13 cord | 18 AWG cord | 1.8 m | D2 |
| W7 | GST40A12 P1J plug 5.5 x 2.1 mm, centre positive | Barrel socket adapter with 2 screws | fixed 1 m 16 AWG lead (audit) | 1 m | D3 |
| W8 | Adapter screws, through a 2 A fuse per node | Node box 12 V plug, 2-pin 5.08 mm | 18 AWG pair | 1 to 3 m | D4, C22 |
| W9 | Always-on bar | Hut 0 Mega barrel jack 5.5 x 2.1 mm | supply's own lead | as supplied | D8 |
| W10 | Always-on bar | Pi USB-C | supply's fixed lead | 1.2 m (audit) | A13 |

### 3.2 Data

| # | From | To | Cable | Length | State |
|---|---|---|---|---|---|
| X1 | Pi USB-A socket | Isolator 1 Micro-B socket | USB-A plug to Micro-B plug | as ordered | ordered (A5) |
| X2 | Isolator 1 USB-A socket | Command station USB-C socket | USB-A plug to USB-C plug, 5 V conductor open | 0.5 m or less | A6, not chosen |
| X3 | Pi USB-A | Isolator 2 Micro-B | as X1 | as ordered | ordered |
| X4 | Isolator 2 USB-A socket | Hut 0 Mega USB-B socket | USB-A plug to USB-B plug | 1 m | A7, to buy |
| X5 | Pi USB-A | Isolator 3 Micro-B | as X1 | as ordered | ordered |
| X6 | Isolator 3 USB-A socket | SH-C30G USB-B socket | USB-A to USB-B, supplied with the gateway (audit) | 1 m | with A16 |
| X7 | SH-C30G 4-pin 5.0 mm screw terminal (CAN_H, CAN_L, GND; isolated +5 V left open) | RJ45 breakout screws | 3 cores of Cat5e | 0.2 m | A17 |
| X8 | Breakout RJ45 socket | Node T1 RJ45 socket 'in' | Cat5e patch, RJ45 plug both ends | 1 m | D5 |
| X9 | T1 'out' | T2 'in' | Cat5e patch | 2 m (north straight) | D5 |
| X10 | T2 'out' | T3 'in' | Cat5e patch | 2 m (east curve, under the table) | D5 |
| X11 | T3 'out' | T4 'in' | Cat5e patch | 2 m (south straight) | D5 |
| X12 | T4 'out' | 120 ohm terminator plug | RJ45 plug | n/a | D6 |
| X13 | Pi USB-A (fourth port) | Keyboard with touchpad | its own USB-A lead | as supplied | A14 |
| X14 | Booster USB-C | nothing in service | n/a | n/a | D-439 pattern, audit L-14: bench PC through an isolator only |

CAN chain total: 0.2 + 1 + 2 + 2 + 2 = 7.2 m, inside the audit's 5 to 7 m estimate within rounding and far inside the 300 m segment limit it cites. Pinout is open (JQ-14, D-584): the patch leads are straight-through, so any of the three written pinouts works physically as long as every breakout uses the same one.

### 3.3 Track and node wiring

| # | From | To | Wire | Length | Note |
|---|---|---|---|---|---|
| Y1 | CSB1 output plug (2-pin pluggable screw, 3.5 mm pitch per the audit) | Terminal block at that CSB1 | 16 AWG pair, ferrules | 0.15 m | One per output: CS-MAIN, CS-PROG, A1, A2. This plug is the D-436 feeder plug |
| Y2 | Terminal block CS-MAIN | Bus for B1 and B2 | 14 AWG pair | about 3 m with both curve drops | D-567 JQ-8 |
| Y3 | Terminal block A1, A2 | Bus for the north and south straights | 14 AWG pair | about 1.5 m each | Which blocks A1 and A2 feed is not decided: variant DIST-A below |
| Y4 | Terminal block CS-PROG | Programming track | 20 AWG pair | about 1 m | |
| Y5 | Terminal block CS-MAIN | Booster RailSync plug (2-pin pluggable), through 1.8 kohm | 22 AWG twisted pair | under 0.5 m | CW-5, CW-7. Record which wire is pin 1 |
| Y6 | Bus (solder tee or splice) | Rail (soldered) | 20 AWG | under 0.3 m | Red feeder once through its block's BD20 hole |
| Y7 | BD20 screws 1 GND, 2 LOGIC, 4 V+ | Node Mega D32 or D33 | 24 AWG 3-core, 3-pin keyed plug at the box | under 1 m; up to about 1.1 m where a BD20 serves the other box of its curve (item J J-25) | 10 kohm pull-up and 0.47 uF at the Mega (audit L-50) |
| Y8 | Bus far end, through 2 x 510 ohm | Node DCC tap plug, 2-pin 3.5 mm | 22 AWG twisted pair | under 0.5 m | 15 V / 1020 ohm = 14.7 mA at most; 0.110 W in each 510 ohm (22 % of 0.5 W) |
| Y9 | BD20 track side (red), black bus | Node frog plug, 3-pin 5.08 mm: red, black, frog | 18 AWG | under 0.5 m, one per pair about 1.1 m | Item J J-25 |
| Y10 | Node frog plug pin 3 | Frog (soldered) | 18 AWG | under 0.3 m | |
| Y11 | Servo lead, JR 3-pin socket | Shield D9 header pins (G, V, S) | servo's own lead; one seller gives 26 cm (search summary, UNVERIFIED) | 0.26 m | V pin fed from the switched accessory rail only |
| Y12 | Microswitch terminals (solder or 2.8 mm tab: UNVERIFIED) | Node contact plug, 4-pin 2.54 mm latched | 24 AWG, 2 pairs | under 0.3 m | Strain relief at the switch bracket |
| Y13 | PN532 4-pin header (2.54 mm pins) | Node reader plug, 4-pin latched: 0 V, 5 V, TX, RX | 4-core shielded, leaving the board at 90 degrees | 0.3 to 0.8 m | Item J J-15, J-46 |
| Y14 | TSSP4038 legs (soldered: OUT, GND, VS) | Node IR plug | 3-core | under 0.3 m | Pin order is not G-V-S: wire map on the drawing |
| Y15 | TSAL6200 legs (soldered) | Node IR plug | 2-core | under 0.3 m | |
| Y16 | Lamp driver outputs | Signal masts and block lights | 30 AWG | about 1 m | Item J G6 |

Keyed plug set per node, chosen so that no two can be swapped (item J J-12): 12 V in = 2-pin 5.08 mm; DCC tap = 2-pin 3.5 mm; frog = 3-pin 5.08 mm; BD20 = 3-pin 3.5 mm; contacts = 4-pin latched 2.54 mm; each reader = 4-pin latched 2.5 mm of a different family from the contacts; CAN = RJ45. Part numbers and ratings are not chosen.

## 4. Mating pairs that do not mate

| # | Pair | Why it does not mate | Fix | Source |
|---|---|---|---|---|
| M1 | Isolator USB-A output to CSB1 USB-C | The 4 leads ordered are USB-A to Micro-B; the CSB1 has USB-C | Lead A6 | Adafruit 2107 page; DCC-EX CSB1 page (both read today) |
| M2 | Isolator USB-A output to Mega USB-B | No A to B lead on any list | Lead A7 | Audit L-4 |
| M3 | 14 AWG bus into a CSB1 output plug | Plug takes 16 to 28 AWG | Pigtail Y1 and block A12 | DCC-EX rtr-connecting (read today) |
| M4 | Wurth 615008144221 RJ45 into perfboard | 1.27 mm staggered pins against a 2.54 mm grid | Breakout C21 | Audit P-20 |
| M5 | ISO1042BDWR into perfboard | 16-pin wide-body surface-mount package | Wide SOIC-16 adapter; a narrow adapter does not fit | Audit P-18 |
| M6 | R1SX-0505-R into perfboard | Surface-mount | Adapter | Node BOM line 5 |
| M7 | GST40A12 to the wall | C14 inlet, no cord on any list | Cord D2 | Audit P-53 |
| M8 | GST40A12 plug to node wiring | Barrel plug to bare wire | Adapter D3 with a read rating | Item J J-35 |
| M9 | Node 5 V into the Mega through the shield's screw terminal | That terminal feeds only the digital-side V pins | 5 V to the Mega's 5V pin by its own wire | Audit L-39 |
| M10 | TSSP4038 straight onto a G-V-S header | Leg order is OUT, GND, VS | Soldered lead with a stated map (Y14) | Audit L-48 |
| M11 | Readers on the CAN chip's SPI pins | Reader output high is 2.7 to 3.4 V against a 3.0 to 3.15 V input threshold | Readers on Serial1 to Serial3 (D-585 PQ-110 (a), decided) | Item J J-14 |
| M12 | A Pi USB lead straight into a turnout Mega | Joins the Pi to the node rail | Bench PC only (D-439, decided) | Audit L-16 |
| M13 | Pi micro-HDMI to an HDMI display lead | Different connector | Cable A15 | Audit L-18 |
| M14 | Fourth and fifth USB devices on the Pi | 4 ports: 3 isolators leave 1 | One keyboard with touchpad (HID-A) or a self-powered hub | Audit P-1, L-5 |

Pairs checked that do mate: the kit supply's plug into the CSB1 jack ('2.1mm x 5.5mm power jack', DCC-EX rtr-connecting, read today; the kit supply's plug size itself is UNVERIFIED until it arrives); the GST40A12 P1J plug (2.1 x 5.5 mm) into a standard barrel socket; the servo's 3-pin plug on a shield header; Cat5e plugs in RJ45 breakouts; code 100 turnouts with code 100 track.

## 5. Servo and point contacts at the Peco turnouts

### 5.1 Figures

| Item | Figure | Status |
|---|---|---|
| AD002 stall torque | 2.0 kg/cm at 4.8 V | Read today: https://www.tindie.com/products/adeept/adeept-8pcs-ad002-mg90s-micro-servo-motor/ (Adeept's own listing) |
| AD002 speed, angle, gears | 0.11 s per 60 degrees at 4.8 V; 180 degrees; metal gears | Same page |
| AD002 body size | 22 x 11 x 27 mm on one seller's listing for the MG90S-compatible version | UNVERIFIED (search summary only; Adeept's own page returned 404). Measure one of the 8 in hand with calipers |
| AD002 stall current, voltage range | not published on any page read | UNVERIFIED. Measure at 5.0 V with the horn held: the design allows 1.0 A |
| Peco spring force at the tie bar | about 1.1 oz (0.31 N) reported by one forum user for a code 83 turnout | UNVERIFIED (search summary of a trains.com forum thread; the page could not be opened). Measure on a lifted turnout |
| Tie bar throw | not found on any page | UNVERIFIED. Measure on a lifted turnout |
| 5 A class lever microswitch | operating force 0.49 N max, release force 0.06 N min, movement differential 0.8 to 1.0 mm max | Read today for the Omron SS-5GL as a reference class: https://omronfs.omron.com/en_US/ecb/products/pdf/en-ss.pdf. The switches in hand are not identified |
| 5 A class pin-plunger microswitch | operating force 1.47 N max, movement differential 0.1 to 0.12 mm max | Same datasheet, SS-5 |
| 5 A class contact | silver; minimum applicable load 5 VDC 160 mA (reference value) | Same datasheet |
| Low-force gold-contact switch | SS-01GL-E: operating force 0.08 N max; SS-01 contacts gold alloy, minimum load 5 VDC 1 mA, rated 0.1 A at 30 VDC | Same datasheet |
| Switch fixing | two 2.35 mm holes at 9.5 mm centres, body 19.8 mm long | Same datasheet (SS family). In-hand part UNVERIFIED |

### 5.2 Arithmetic

- Servo force against the spring. 2.0 kgf.cm = 2.0 x 9.81 x 0.01 = 0.196 N.m. On a 10 mm horn radius that is 0.196 / 0.010 = 19.6 N at stall. Against a spring of about 0.31 N that is about 63 times more than needed. Torque is not the risk. The risk is the opposite: a stalled servo pushing 19.6 N into a plastic tie bar. So the link must be springy (an omega loop in 0.5 to 0.8 mm steel wire) and the end points set so the servo stops just past the spring's snap, which is also what D-579 needs (power only during a move).
- Contact current. The Mega's internal pull-up is 20 to 50 kohm (audit P-15), so 5 V / 20 kohm = 0.25 mA at most. The 5 A class reference figure is 160 mA: 0.25 / 160 = 0.16 % of it. An external 470 ohm pull-up gives 5 / 470 = 10.6 mA (53 mW in the resistor), still 6.6 % of 160 mA. A pull-up that reached 160 mA would be 31 ohm and burn 0.8 W for every closed switch. So a 5 A switch cannot be brought to its reference contact current on a logic input; it can only be proven on the bench or replaced.
- Force on the tie bar. The switch at the end of travel pushes back on the tie bar. A 5 A class lever switch pushes with up to 0.49 N, more than the 0.31 N the Peco spring is reported to give. With the servo unpowered (D-579) the spring alone may not hold the blade shut against the switch.
- Reading a 0.5 mm gap. Item J's commissioning test is that a 0.5 mm shim between blade and stock rail reads OPEN. A lever switch releases only after its lever comes back by its movement differential, up to 0.8 to 1.0 mm, so a 0.5 mm gap can still read CLOSED. A pin-plunger type releases within 0.12 mm but needs up to 1.47 N.
- A switch that meets all three: SS-01GL-E pressed halfway along its lever. Travel at the plunger doubles, so the differential seen by the tie bar halves: 0.8 / 2 = 0.4 mm (under 0.5 mm). Force doubles: 0.08 x 2 = 0.16 N (under 0.31 N, 52 %). Contact current: a 4.7 kohm pull-up gives 5 / 4700 = 1.06 mA against the 1 mA reference.

### 5.3 Fixing

- AD002 under the table on a bracket beside the tie bar slot, horn at 90 degrees to the tie bar at mid-throw, a 0.5 to 0.8 mm steel wire with an omega loop up through a slot to the tie bar hole. Bracket and slot are not designed (C27).
- Both switches on one bracket at the tie bar end, on the tie-bar side of the springy link (D-567 JQ-4), so a broken or unhooked wire leaves both switches unmade and the position reads UNKNOWN. Two M2 screws per switch (2.35 mm holes, reference class).
- Covers over the switches and the lever tips: they sit at the table edge within reach of hands.

## 6. Readers and tags

| Item | Figure | Status |
|---|---|---|
| Reader reading distance | '5~7cm' | Read today: Elechouse PN532 V3 manual, https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf. A maker best case; tag size not stated |
| Reader board | 42.7 x 40.4 x 4 mm; VCC 3.3 to 5 V; I2C and UART shifted to 5 V TTL | Same manual |
| Whether the boards ordered are the Elechouse design | not known ('PN532 V3 kits', two 5-packs) | UNVERIFIED: compare one board with the manual's photo when they arrive |
| Tag | 25 mm sticker, S50 1K, 13.56 MHz | D-687 |

Distance from antenna to tag, reader in a pocket under the cork (item J J-46):

| Layer | mm | Status |
|---|---|---|
| Cork roadbed | 5 | item J's figure; measure |
| Tie | 2 | UNVERIFIED estimate; measure |
| Rail, code 100 | 2.54 | code 100 means 0.100 in |
| Tag above the railhead, loco | 2 to 4 | RFID note's assumption |
| Tag above the railhead, car floor | 8 to 12 | item J J-18 inference from the 25/64 in coupler height |
| **Total, loco** | **11.5 to 13.5** | 5 + 2 + 2.54 + (2 to 4) |
| **Total, car** | **17.5 to 21.5** | 5 + 2 + 2.54 + (8 to 12) |

The worst case, 21.5 mm, is 43 % of the maker's lower figure of 50 mm. That margin is not proof: the maker figure is for a tag in free air, and here two metal rails cross the antenna and a metal chassis or car weight sits behind a 25 mm tag. D-409's insulation stops contact, not detuning (item J J-18). This stays a bench test (step P7 in section 13.2), and D-584 JQ-11 (a) already asks for it.

Fit on the straights. Main and bypass are at 50.8 mm centres and the board is 42.7 mm wide, so two boards side by side leave 50.8 - 42.7 = 8.1 mm. They fit, but item J J-17 asks for 150 mm or more between any two readers. With 258 mm turnouts the isolated section is about 500 mm (README's 22 in less 2 x 29 mm; UNVERIFIED, measure). Positions that give exactly 150 mm everywhere: main readers at 25 mm and 475 mm from the west gap, bypass readers at 175 mm and 325 mm. There is no margin, and the bypass pair is only 150 mm apart for direction. If the measured section is shorter than 500 mm the 150 mm rule cannot be kept on the straights.

Count. 12 readers on 4 Megas is 3 each, which uses every spare serial port (D-585). 15 ordered leaves 3 spares. Each reader needs its own 4-core lead and a pull-up on the Mega RX line (item J J-15).

## 7. Relays against a 5 A district

| Relay | Contact rating | Duty here | Margin | Status |
|---|---|---|---|---|
| Frog route and frog enable: Omron G2R-1-E DC5 | 16 A at 30 VDC resistive, 16 A carry; coil 5 V 106 mA; 5,000 VAC coil to contact | Carries a frog short until the CSB1 trips: 5 A firmware trip; driver hardware limit 6 A minimum, 10 A typical, retried | 16 / 10 = 1.6 on the worst pulse; 16 / 5 = 3.2 on the trip | Audit (Omron G2R datasheet, RS copy). UL and CSA list 16 A for the normally-open contact only: the normally-closed contact's rating is UNVERIFIED and the route relay uses both |
| Keep-alive: Omron G2R-2 DC5 | 5 A | Accessory rail 1.27 A worst | 5 / 1.27 = 3.9 | Item J; coil figure for the G2R-2 row UNVERIFIED |

Rule that keeps the route relay inside its rating whatever the NC figure is: only the enable relay's normally-open contact makes or breaks frog current; the route relay changes over only while the enable is open (item J J-38). The order list has the right frog relay (10 x G2R-1-E); the node BOM line 8 still names the 5 A G2R-2 for the frog and must not be ordered from.

With the kit's 15 V 5 A supply the current available into a short is also capped by the supply, at a level not known (A2).

## 8. Supplies and Canadian marks

A mark counts only when read on the unit's own label: CSA, cUL or cULus, cETL or cETLus, or cTUVus. The requirement comes from Q-012 ('certified plug-in products only', still open) and D-327 (floating, certified).

| Supply | Mark | Floating 0 V | Status |
|---|---|---|---|
| CSB1 kit supply, 15 V 5 A, x2 | not stated on the maker store page; seller page unreadable today | not known | UNVERIFIED. On arrival: read the label; meter DC negative to the mains earth pin, unplugged (open circuit = floating). If no Canadian mark: variant PSU-B |
| MEAN WELL GST40A12-P1J, x2 | UL and CSA 62368-1 per the audit's read of GST40A-SPEC; a distributor listing gives 'UL / CUL / TUV' (search summary) | '-V not tied to FG' per the audit | Audit; I could not extract the datasheet text today. Read the label on arrival |
| Raspberry Pi 27 W | none named in the audit | n/a (the Pi side is earthed through the display if its cord is 3-prong) | UNVERIFIED |
| Hut 0 Mega supply, 9 V | not chosen | must float | not chosen |
| TRACK POWER STOP (TPS-A) | 'Approved according to UL standards'; its cord is marked CSA type SJT | n/a | Read today (POWERTEC page). A Canadian mark on the switch itself is UNVERIFIED |
| Power bars | buy with a mark | n/a | to buy |

## 9. The TRACK POWER STOP as a product

What D-441 asks: latching; fitted and proven on the bench before the first live run; release cannot restore stored speeds. D-574 adds a status contact for KITT LINK, indication only.

| Variant | What it is | Latches | Stored speeds on release | Hand-built parts | Open points |
|---|---|---|---|---|---|
| **TPS-A (recommended)** | A corded magnetic paddle switch on the mains side of the two CSB1 supplies only: POWERTEC 71755, 120 V, 9 A, 14 AWG cords (5.5 ft plug lead, 1.5 ft socket lead), switches both conductors, large red STOP paddle, $35.99 USD before tax (https://powertecproducts.com/71755-120v-9a-on-off-magnetic-paddle-switch-with-standard-cords, read today) | Expected: a magnetic switch stays off until ON is pressed, also after a power cut. The page does not say so in words: UNVERIFIED, prove on the bench | Both CSB1s lose power and reboot with track power off ('track output power will be off by default', DCC-EX rtr-connecting, read today; KITT's AUTOSTART POWEROFF on main). True for the command station only with lead A6 (CW-3) | none | Canadian mark on the unit. Stop is not instant: the supplies' stored energy runs the track for a short time, UNVERIFIED, to be timed (test T9). No status contact: KITT LINK sees the command station drop off USB instead |
| TPS-B | A 22 mm twist-release e-stop button working a 2-pole DC relay in the two 15 V leads, with a separate RESET button and a self-hold contact | Yes, by the self-hold circuit | As TPS-A | A relay box at 15 V; the kit supply leads are cut | Pilot contact blocks are not rated to break 5 A DC themselves (one maker lists a DC-13 Q600 block; search summary, UNVERIFIED), so the relay is required. Cutting the leads alters a certified supply. More parts to get wrong |
| TPS-C | The rocker switch on the switched bar | Yes | As TPS-A | none | Not a stop a hand can hit in a hurry. Not recommended |

Load on TPS-A: two 75 W supplies, 150 W / 120 V = 1.25 A before losses, against 9 A: 14 %.

What stays on when the STOP is hit: the Pi, the display, hut 0 and the two 12 V node supplies. The nodes then see no DCC and go to their dead-district state (D-412). Whether the STOP should also drop the 12 V supplies is item J's open point G13; on TPS-A it is a matter of which bar they are plugged into.

## 10. Enclosures, fusing and strain relief

### 10.1 Enclosures

| Box | Contents | Requirement | State |
|---|---|---|---|
| Node box x4 | Mega and shield, one perfboard (CAN, opto, timer, latch, drivers), 3 regulators, 3 relays, fuse and PTCs, plugs | Non-metallic, lid removable without tools being near the track, about 200 x 120 x 75 mm inside (estimate: the Mega's size is from memory, UNVERIFIED; lay the real parts out on paper first), vented: about 4.5 W inside at worst (below) | not chosen |
| Isolator covers x3 | One Adafruit 2107 each, 52 x 30 x 10 mm | Insulating cover or standoffs; no metal part may bridge the two halves of the board | not chosen |
| CSB1 x2 | Board on the supplied plastic carrier plate | Terminal block A12 beside it; plugs reachable for D-436 | supplied |
| Reader pockets x12 | One PN532 each | Covered (the chip is rated 2 kV ESD, item J J-46); lead leaves at 90 degrees | not designed |
| Switch covers x4 | Two microswitches and the linkage | Finger guard | not designed |

Heat inside a node box at worst case, from item J's budget: regulator loss 14.2 - 12.1 = 2.1 W; three relay coils 3 x 0.53 = 1.6 W; Mega about 0.1 A x 5 V = 0.5 W; isolated DC-DC loss about 0.3 W (estimate). Total about 4.5 W. Typical is about a third of that.

### 10.2 Fusing

| Branch | Protection | Rating | Load | Status |
|---|---|---|---|---|
| Mains | Power bar breaker | 15 A | under 3 A in all | to buy |
| CSB1 DC input | The kit supply's own limit; the CSB1's reverse-polarity FET | 5 A supply, 5 A jack | CW-4 | no added fuse: the kit lead stays uncut |
| Each district bus and its feeders | CSB1 output trip | 3500 mA (command station) and 2000 mA (booster) once set; 5000 mA as shipped | 14 AWG bus; 20 AWG feeders accepted by D-566 | rating of the 20 AWG cable bought to be read (D-566) |
| Each node 12 V feed | 2 A fast-blow at the supply end of its pair | 2 A | 1.22 A worst = 61 % | C22. May not blow before the 40 W supply folds back (item J J-13): bench test |
| Node accessory 5 V rail | PTC or fuse | 1.5 A | 1.27 A worst | C23, not chosen |
| Node reader 5 V rail | PTC or fuse | 0.75 A | 0.54 A worst | C23, not chosen |
| DCC tap pair | 2 x 510 ohm at the bus end | 14.7 mA | n/a | C17 |
| RailSync pair | 1.8 kohm at the booster plug, 1 kohm on the board | 4.8 mA | n/a | A11 |
| Frog feed | CSB1 output trip through 18 AWG and the relays | as the district | section 7 | |

### 10.3 Strain relief

- Every lead that leaves a node box passes a clamp or a tie-down inside the box before it reaches its plug.
- The bus is clipped under the table every 300 mm; feeders are soldered to the rail and tied within 50 mm of the joint.
- The red feeder is tied either side of its BD20 so the detector does not hang on it.
- Servo and switch leads are tied to the servo bracket; the springy link is the only moving wire.
- Reader leads are tied under the table directly below the pocket.
- Barrel plugs (CSB1, Mega, 12 V adapters) get a tie-down within 100 mm: a barrel plug has no latch.
- The five D-436 plugs (CW-7) are labelled and left with slack so they can be pulled without tools.

## 11. Open choices as named variants

| Choice | Variants | Recommendation | Why |
|---|---|---|---|
| Track power stop | TPS-A mains paddle switch; TPS-B DC relay box; TPS-C bar switch | **TPS-A** | A certified plug-in product with no hand-built power wiring; fall back to TPS-B only if no unit with a Canadian mark is found |
| Isolator to CSB1 lead | USB-A1: a bought USB-A to USB-C 2.0 cable with its red conductor cut and sleeved; USB-A2: a USB-A breakout pair with the 5 V link left out | **USB-A2** if a breakout is at hand, else USB-A1 | Either works; the breakout can be inspected and reversed |
| Point contacts | PC-A the 5 A switches in hand; PC-B Omron SS-01GL-E class, 10 pieces | **PC-B**, unless the bench measurement in P3 shows the switches in hand pass all three tests | CW-2 |
| Districts for the straights | DIST-A: A1 = north straight (B3, B4), A2 = south straight (B5, B6); DIST-B: A1 = both mains, A2 = both bypasses | **DIST-A** | Each booster district then lies beside two nodes (T1, T2 and T4, T3), which CW-1 needs; the south straight (barred by D-323) can stay unplugged on its own |
| Feeder plug position | FP-1: the CSB1's own output plug, RailSync teed on the track side, RailSync plug pulled too; FP-2: an extra 2-pole plug downstream of the tee | **FP-1** | No extra connector in the 5 A path |
| Keyboard | HID-A wired keyboard with touchpad, one port; HID-B self-powered hub | **HID-A** | Four Pi ports are enough; no hub to check for back-feed. A radio receiver conflicts with the wired-keyboard question (PQ-118) |
| CSB1 supply if the kit unit has no Canadian mark | PSU-A keep the kit unit; PSU-B a 15 V desktop supply with a 2.1 mm plug and a mark, 4 A or more | PSU-A if marked, else **PSU-B** | Model for PSU-B not chosen: datasheet to read before any order |
| Hut 0 Mega supply | 9 V, 1 A or more, barrel plug, marked | 9 V | Audit L-4 |
| Node box | not chosen | Non-metallic, vented, section 10.1 | |

## 12. Cannot work as decided

### CW-1 Booster districts have no presence proof that can be built

- Decided: three districts, each with its own presence detector (D-440); a district without fresh proof marks all its blocks occupied (D-395); each turnout controller taps its own district's bus (D-412); the turnout blocks B1 and B2 are on the command station's main district (D-567 JQ-8); no CSB1 inputs are used (D-587); no signal head leads across a district boundary (D-581 (b)).
- Why it cannot work: all four turnout Megas sit in B1 or B2, so all four tap the same district. Nothing taps A1 or A2. The 'CSB1-side reader' of D-440 has no 5 V supply on the CSB1 (audit L-33) and is ruled out by D-587. So the Pi can never have proof of A1 or A2, which D-630 already notes ('until the Pi sees the booster districts'). And on this oval every straight block begins at a district boundary, so every head that leads into a straight leads across one: D-581 (b) cannot be met by moving gaps.
- Smallest change: one more opto input on each turnout Mega, tapping the booster district beside it (T1 and T2 tap A1, T4 and T3 tap A2 under DIST-A). Parts per node: one 6N137, two 510 ohm 0.5 W, one 1N4148, one pull-up, one 2-pin plug: 4 sets. Pin: A12 to A15 are free (item J pin map) and carry pin-change interrupts on the ATmega2560 (from memory of the datasheet, UNVERIFIED; D20 and D21 are the free true interrupt pins but D-555's clock wants them). Each booster district then has two independent proofs.
- Decision needed: D-581's own fallback (a), 'a second DCC-presence input on that node, comes back as a new card'. It also settles where D-440's detectors are and which blocks A1 and A2 feed.
- This is a power and logic matter found while counting parts; the areas that own those should confirm it.

### CW-2 The microswitches in hand against the Peco spring, the 0.5 mm test and logic current

- Decided: microswitches on the tie-bar side (D-567 JQ-4); keep the Peco spring and power the servo only during a move (D-579); 8 of the 16 switches in hand are used (D-687).
- Why it cannot be shown to work: section 5.2. On reference-class figures a 5 A lever switch pushes back harder (0.49 N) than the spring is reported to hold (0.31 N), releases too late to see a 0.5 mm gap (0.8 to 1.0 mm), and needs 160 mA where a logic input gives 0.25 to 10.6 mA. The in-hand part may be better or worse: its maker and model are not recorded.
- Smallest change: measure the switches in hand (P3). If they fail any of the three, buy 10 Omron SS-01GL-E or the same class (gold contacts, 0.08 N, 1 mA) and press each halfway along its lever. Price not read.
- Decision needed: a purchase approval. D-567 and D-579 stand. The 16 switches in hand stay useful where a servo or motor holds against them.

### CW-3 The stop does not latch through a powered USB lead

- Decided: latching TRACK POWER STOP, release cannot restore stored speeds (D-441); USB isolator between Pi and command station (D-327); 4 isolators and 4 Micro-USB cables ordered (D-687).
- Why: the isolator puts 5 V, 100 mA on its output (Adafruit page, read today). On the CSB1 that 5 V reaches the logic supply through a diode (audit L-2, from the maker's KiCad files), so with the DC input cut the processor can stay up, or half up, and keep its speed table. When DC returns it would send the old speeds. The audit calls this PA-1.
- Smallest change: lead A6 with the 5 V conductor open. Then every stop reboots the command station, which starts with track power off. Test T8 proves it: with DC off, the OLED is dark and the Pi loses the serial port.
- Decision needed: D-686 already lists the lead as not chosen; choosing USB-A1 or USB-A2 closes it.
- Also to note: stock firmware retries after an overload (audit PAQ-1 (b)), and D-553 defers the KITT build. D-441's 'no firmware auto-retry' is therefore not met at the first power-on; it must be met before the first live run.

### CW-4 15 V 5 A supply and jack against the as-shipped trip currents

- Decided: two csb1-cp kits with 15 V 5 A supplies (D-687); the booster runs two districts (D-440).
- Sum, as shipped: booster 5.0 + 5.0 = 10.0 A of trip current plus logic, from a 5 A supply through a 5 A jack (audit, LCSC C381116). Command station 5.0 + 0.25 (programming) + about 0.2 (logic) = 5.45 A. In a short the supply reaches its limit before or with the CSB1's trip, and what the supply then does (fold back, hiccup and retry) is not known.
- Smallest change: `MAX_CURRENT` in each build. Command station 3500 mA: 3.5 + 0.25 + 0.2 = 3.95 A = 79 % of 5 A. Booster 2000 mA: 2 x 2.0 + 0.2 = 4.2 A = 84 %. Both figures are mine, chosen for about 80 %; the audit's ceiling for the booster was 2250 mA (94 %).
- Decision needed: none new. A note on D-553: a short test on stock firmware does not prove the trip, so the coin test of commissioning step 6 counts only after the KITT builds are flashed.

### CW-5 RailSync input resistor

- Decided: the booster takes RailSync from the command station (D-412, D-440); source PAQ-2 (b), the main output's terminal, is Ron's advice for the oval (D-589 PQ-111 waits for the report).
- Why: the audit read the maker's board files as a 1 kohm resistor of 62.5 mW in series with the opto input. At 15 V: (15 - 1.5) / 1000 = 13.5 mA and 0.0135 x 0.0135 x 1000 = 0.18 W, about 2.9 times the resistor's rating, and above the opto's 10 mA limit. The maker's instructions say to connect a main output directly (https://dcc-ex.com/ex-commandstation/rtr-booster.html, read today), so either the audit's reading or the board is wrong: UNVERIFIED until the resistor on the board bought is looked at.
- Smallest change: 1.8 kohm in series. (15 - 1.5) / 2800 = 4.8 mA; 0.0048 x 0.0048 x 1000 = 23 mW on the board resistor (37 %); 41 mW in the added one. It costs nothing if the audit was wrong.
- Decision needed: none.

### CW-6 The node as listed cannot be assembled

| Line as listed | Problem | Corrected line |
|---|---|---|
| Wurth 615008144221 RJ45 x10 | does not fit perfboard (M4) | RJ45 breakout x10 |
| ISO1042BDWR, R1SX-0505-R | surface-mount (M5, M6) | add adapters x5 each, preload resistor |
| 2N7000 as the keep-alive switch | 200 mA part against a servo of about 1 A (item J J-1) | G2R-2 DC5 relay x5 |
| OKI-78SR x5 | one per node; three needed (item J J-11) | 15 in all: 10 more, $85.20 CAD |
| GST40A12 x1 | 58.7 W worst case against 40 W (item J J-10) | x2 (D-633), plus two C13 cords and two rated adapters |
| 5 V supply for the readers, 2 A, central | joins the boxes' 0 V a second way (audit L-58) | drop it; reader regulator per node |
| End-of-travel contacts 'reeds or microswitches' | reeds are ruled out (D-567) | CW-2 |
| Turnout servos x5, SG90 class | 8 AD002 in hand | drop the line |
| PN532 x13, tags from Olimex | 15 readers and 50 tags already ordered (D-687) | drop both lines |
| Keep-alive timer, route latch, DCC tap, fuses, plugs, boxes, mounts | on no list or not chosen | section 2.3 C14 to C27 |
| docs/om/products.md: '5 V, 5 A plug-in accessory supply' and 'IR foul sensors (one pair per turnout)' | superseded by D-633 (12 V supplies) and D-585 (three beams per turnout) | a docs PR |

Decision needed: purchase approvals only (D-596). No design decision changes.

### CW-7 Four plugs do not clear the rails

- Decided: the feeders are unplugged at every EX-CSB1 before cleaning or any mains tool (D-436); installation.md says 'Unplug all four outputs' feeders, at both units'.
- Why: RailSync is a pair from the main district to the booster's input. Under FP-1 it is teed on the track side of the main output's plug, so with four plugs out the main bus is still wired to the booster board through its opto input.
- Smallest change: pull the RailSync plug as well. Five labelled plugs.
- Decision needed: none; maintenance.md and installation.md wording, by a PR the host approves.
- Also still on the rails with all five plugs out: the four (or eight) DCC taps and the frog feeds into the node boxes, and the BD20s around the feeders. They are isolated by optos, relay contacts and the BD20 transformer (whose isolation is not rated, audit P-25). 'Everything unplugged for vacuuming' (D-208) therefore includes each node's DCC tap, frog and BD20 plugs.

## 13. Build order, with a test after each step

A test marked (meter) uses a multimeter on unpowered parts. A step marked BENCH powers a part on a bench supply away from the layout and the Pi: under D-215 as amended by D-451, and on the pattern of D-616, each such power-on needs the host's yes in the session; I have assumed nothing.

### 13.1 Before the CSB1s arrive: no power at all

| Step | Work | Test after it |
|---|---|---|
| P1 | Identify what is in hand: the shield on hut 0 and its markings; the microswitch maker and model; one AD002 measured with calipers; the turnout model stamped under each laid turnout; the Pi display's cord (2 or 3 prong) | A photo and a line in the inventory for each. Closes item J G1 for the shield in hand |
| P2 | Track, unpowered (D-567 JQ-7, D-323): find the B5/B6 shorts | (meter) Rail to rail open in every block with T1 to T4 each way; red rail to red rail open across all 16 gap positions; each feeder to the right rail |
| P3 | One turnout lifted to the bench: measure tie bar throw; measure the spring's hold force with a small weight or gauge; measure a switch in hand for force and for the gap at which it releases; check its contact resistance | Three numbers written down against section 5. Decides PC-A or PC-B |
| P4 | Modify the lifted turnout: frog isolated, closure rails bonded (J-3, wiringfordcc.com) | (meter) Frog open to both stock rails with the blades each way; each closure rail continuous to its stock rail |
| P5 | Servo bracket, springy link and switch bracket on that turnout, moved by hand | Linkage unhooked from the servo: the spring holds the blade shut against the switch at each end; a 0.5 mm shim reads OPEN (meter on the switch); wire unhooked reads neither switch made |
| P6 | Repeat P4 and P5 on the other three; relay turnouts | P2's tests again |
| P7 | Bus, feeders, BD20s threaded, terminal blocks, the five plugs made and labelled, all left unplugged | (meter) Each block's rails to its own plug only; no continuity between any two district plugs; red through the BD20 hole |
| P8 | Mains layout: bars, TPS, cords; nothing plugged into the wall | Every plug has an outlet; the two CSB1 supplies are the only loads behind the TPS |
| P9 | Reader pockets cut and positions marked (section 6) | Measured spacing 150 mm or more between every pair; section length written down |
| P10 | 12 V supplies on arrival | Label read for a Canadian mark; (meter) output negative to the mains earth pin open |

### 13.2 Before the CSB1s arrive: bench power, each with the host's yes

| Step | Work | Test after it |
|---|---|---|
| B1 BENCH | One AD002 on 5.0 V: stall current, travel, behaviour at power-on | Stall current at or under 1.0 A; the power-on twitch does not carry the blade over centre |
| B2 BENCH | TPS unit alone on a lamp: STOP, release, mains pulled and restored | Lamp stays off after release and after mains returns until ON is pressed |
| B3 BENCH | One reader on a bench PC through a USB-serial adapter (readers due 2027-01-05, tags 2026-12-29): tag through cork, tie and rail at 11.5, 17.5 and 21.5 mm; with a chassis and with a steel weight behind the tag; two readers at 50.8 mm and at 150 mm | Reads at 21.5 mm with metal behind, or the tag mounting changes; no cross-read at 150 mm |
| B4 BENCH | CAN gateway current behind an isolator on a bench PC | Under 95 mA in listen-only mode |
| B5 BENCH | Node electronics, when the Megas are ordered and arrive: the D-395 bench checks and item J's list (G16) | Per that plan; not in this area |

### 13.3 After the CSB1s arrive

| Step | Work | Test after it |
|---|---|---|
| T1 | Unpack: read both supply labels; find what 'booster version' means (firmware, label, RailSync plug) | Canadian mark found or PSU-B ordered; (meter) each supply's negative to earth pin open |
| T2 | Look at the booster's RailSync input resistor | Its size and value settle CW-5 |
| T3 | Pi replaced and running; isolators in covers; leads X1 to X6 fitted, A6 with 5 V open | (meter) No continuity between any CSB1 0 V, the Mega 0 V and the Pi 0 V |
| T4 | Ron's record that the D-451 conditions are met (H6 checks, D-660 audit) | Row in decisions.md. Nothing below happens before it |
| T5 | Command station first power-on, no rail plugged in (D-553 note), through the TPS | OLED on; track power off by default; its Wi-Fi access point seen or not by a phone scan and recorded |
| T6 | Pi sees the command station through the isolator | Fixed device name appears (D-545); status read only |
| T7 | Short bench track on CS-MAIN; track power on by hand | Track voltage read; a coin trips it (valid only after `MAX_CURRENT` is set, CW-4) |
| T8 | TPS drill on the bench track | STOP: track dead, OLED dark, Pi loses the port. Release, ON: track stays off until commanded |
| T9 | Time from STOP to a stopped loco | Written down; compared with the supervised-drive gap |
| T10 | Booster: RailSync through 1.8 kohm; booster build flashed (needs the host's yes and a saved backup) | 'BOOSTER A B ON' with RailSync, 'BOOSTER OFF' within about 100 ms of pulling the RailSync plug; coin test on A1 and A2; D-589 PQ-104 hold-off check |
| T11 | Plug in the oval's districts one at a time, south straight last and only after D-323 is cleared | Coin test at the far end of every block; BD20 reads a resistor wheelset |
| T12 | Nodes fitted one at a time after their bench checks | Not in this area |

## 14. What is still UNVERIFIED, and the check each needs

| Item | Check |
|---|---|
| What the csb1-cp kit holds (packs D and E), the supply's brand, plug and mark, and what the 'booster version' is | Read https://dccsc.ca/products/item-csb1-cp (HTTP 429 today) or ask the seller; then T1 |
| CSB1 output plug current rating | Phoenix datasheet for the plug supplied |
| AD002 size, stall current, voltage range | P1, B1 |
| Peco tie bar throw and spring force | P3 |
| Microswitch in hand: maker, force, differential, contact material | P1, P3 |
| Whether the PN532 boards are the Elechouse design | Compare on arrival |
| Read distance through track with metal behind a 25 mm tag | B3 |
| Isolated straight length with 258 mm turnouts | P9 |
| G2R-1-E normally-closed contact rating; G2R pin pattern on perfboard | Omron datasheet, contact ratings table and PCB layout |
| GST40A12 marks | Label, P10 |
| POWERTEC 71755: Canadian mark; stays off after release | Label; B2 |
| Supply hold-up after a mains-side stop | T9 |
| Booster RailSync resistor on the board bought | T2 |
| SH-C30G current | B4 |
| ATmega2560 pin-change interrupts on A12 to A15 | Microchip datasheet, before CW-1's pin is drawn |
| Mega footprint and node box size | Paper layout with the real parts |

## 15. Sources read today

- https://www.adafruit.com/product/2107 : Micro USB and USB-A, 100 mA isolated, 52 x 30 x 10 mm, $34.95 USD, 16 in stock.
- https://dcc-ex.com/mkdocs-test/products/ex-csb1/ : 12 to 25 V DC with polarity protection, up to 5 A, USB-C.
- https://dcc-ex.com/ex-commandstation/rtr-connecting.html : 2.1 x 5.5 mm jack, 12 to 25 V, outputs A (MAIN) and B (PROG) on pluggable screw plugs for 16 to 28 AWG, track power off at power-up, Wi-Fi access point by default.
- https://dcc-ex.com/ex-commandstation/rtr-booster.html and https://dcc-ex.com/mkdocs-test/products/ex-commandstation/trackmanager/booster/ : booster needs `BOOSTER_INPUT 32` and the AUTOSTART, ONRAILSYNCON, ONRAILSYNCOFF blocks; a dedicated command station output is recommended; no separate booster product.
- https://store.dcc-ex.com/products/ex-csb1-express-command-station-booster-with-power-supply : board, carrier plate, 1.3 in OLED, 12 V or 15 V 5 A supply; no brand or approval given.
- https://www.tindie.com/products/adeept/adeept-8pcs-ad002-mg90s-micro-servo-motor/ : AD002 torque, speed, angle, gears.
- https://omronfs.omron.com/en_US/ecb/products/pdf/en-ss.pdf : SS-family forces, travel, contact materials, minimum loads, mounting holes (text extracted from the PDF by script; the table columns for lever overtravel and differential did not separate cleanly, so ranges are given).
- https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf : 5 to 7 cm, 42.7 x 40.4 x 4 mm, 3.3 to 5 V (text extracted by script).
- https://powertecproducts.com/71755-120v-9a-on-off-magnetic-paddle-switch-with-standard-cords : 120 V, 9 A, cords, UL statement, price.
- https://wiringfordcc.com/switches_peco.htm : Electrofrog jumpers, bonds, insulated joiners.

Not readable today: https://dccsc.ca/products/item-csb1-cp (HTTP 429, four tries), https://www.adeept.com/ad002_p0022.html (404), the Phoenix Contact plug page (403), the MEAN WELL GST40A datasheet (no text extracted), the trains.com forum thread on the Peco spring (host not found). Figures that rest on a search summary only are marked so where they appear.
