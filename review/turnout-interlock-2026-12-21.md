# Turnout interlock and CSB1 booster (2026-12-21)

Research only, nothing flashed or powered (D-215). Part B (CSB1 booster, 8874 board, node boards, homemade wheelsets) is below; it was checked adversarially on 2026-12-21. Part A (turnout interlock, checked adversarially) and the owner's four follow-up sections (written after the check, not checked) follow part B.

# Part B: CSB1 booster and node boards

Research only, 2026-12-20. Nothing is bought, flashed, wired or powered; the power ban (D-215) stands. Web pages and repo text were read as data. USD is converted at 1.4426 CAD per USD (Bank of Canada FXUSDCAD, 2026-12-18, https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json, read 2026-12-20). Prices exclude GST, PST, duty and shipping unless stated.

**Correction after the adversarial check (2026-12-21): the reason given for two CSB1 was wrong, and the minimum order changes from two to one.** DCC-EX only recommends a dedicated booster feed when a booster is used; it does not require one, and TrackManager allows "any or all the tracks" to be DCC MAIN. One CSB1 with A and B both MAIN gives two 5 A districts without a booster, and the 4.6 A worst case fits. Two CSB1 is still a reasonable order for a working spare and a full-time programming track, but it is a choice, not a requirement. See the final section.

## Answer

1. One CSB1 is enough for 100 ft on the figures available. A CSB1 has two 5 A outputs, and TrackManager lets both be MAIN, which gives two 5 A running districts, each within the BD20's 4-turn limit. The cost is that there is no full-time programming track: B is switched to PROG with TrackManager when needed (that turns its power off), or CVs are set by programming on main. DCC-EX recommends, and does not require, that a command station feeding a booster use one output as a dedicated booster feed; that applies only if a booster is added. Worst-case steady load for 6 locos and 30 to 36 cars is about 4.6 A at 16 V on the assumptions in section 1, which is 46% of two districts' 10 A. A second CSB1 (as a booster or spare) gives a full-time programming track and a spare command station; a third adds districts for the 170 ft extension.
2. A CSB1 can run as a booster. It uses the standard EX-CommandStation firmware with a booster configuration (`BOOSTER_INPUT 32` in `config.h` and an EXRAIL script on RailSync), and takes the DCC signal on its RailSync input (J110, "Booster in"). DCC Supply Canada ships a CSB1 configured as a booster at no charge when asked, which avoids an owner flash.
3. The DCC-EX 8874 motor board is not a booster. It has no RailSync input, and DCC-EX lists BOOST mode for ESP32 controllers only. Its use here is two more 5 A outputs (tracks C and D) stacked on a CSB1.
4. Price for one order: Smart Hobby lists the CSB1 at $120.00 (currency not named; Smart Hobby is in Missouri, taken as USD): 1 = $173.11 CAD, 2 = $346.22 CAD, 3 = $519.34 CAD, shipping to Canada not stated. DCC Supply Canada lists the CSB1 Classic at $164.00 CAD but showed it sold out on 2026-12-20.
5. The KEYESTUDIO Mega 2560 R3 (KS0002) with the MEGA Sensor Shield V1 (KS0006) will work as a turnout node electrically and has ample pins. Its weak points are size, current draw, a shield jumper that ties the servo supply to the Mega's 5 V rail by default, and the USB link if it is used. The USB chip on KS0002 is an ATmega16U2; the Amazon listing's chip is not confirmed. Advice: keep the Nano per node and expand it on I2C (MCP23017 for frog relays, PCA9685 for lamps), as D-328 and D-320 already require; use Megas where a node controls several turnouts.
6. Homemade 3.3 kohm SMD wheelsets work with the BD20 at 4 turns at any track voltage from 12 V to 16 V: one axle draws 3.64 to 4.85 mA against a 1.9 mA typical trip, a margin of 1.91:1 to 2.55:1. Materials for the whole fleet are about $26.30 CAD on existing metal insulated wheelsets.

## 1. Is one CSB1 enough?

### Ratings

- DCC-EX product page: "Dual DCC/PWM DC outputs with up to 5A capacity", expandable to 4 outputs; a "Railsync DCC input" enables booster or sniffer modes (https://dcc-ex.com/mkdocs-test/products/ex-csb1/, read 2026-12-20).
- Smart Hobby: "5A peak per track output", TI DRV8874 drivers, supply 9 to 30 V DC, 10 to 24 V recommended (https://smarthobbyllc.com/product/csb1/, read 2026-12-20).
- Repo (`hardware/parts/ex-csb1.toml`, origin/main): DRV8874 overcurrent trip 6 A minimum, 10 A typical (TI datasheet); KITT's old CSB1 tripped at 4,998 mA in the lap logs (`docs/full-size-layout.md`). Track voltage equals supply voltage.
- BD20 (both review notes): a 5 A booster allows 1 to 4 turns, 1.9 mA typical trip at 4 turns. Above 5 A the BD20 is limited to 2 turns (4 mA). Checked 2026-12-21 against the NCE BD20 manual as hosted on yumpu.com: Table 2 reads 8, 4, 2.5, 1.9 and 1.5 mA for 1 to 5 turns (typical, 5 V supply, 10 kohm pull-up, 0.7 V output). Table 1's column alignment was lost in the text copy; that 4 turns is allowed at 5 A and 3 turns is not allowed at 10 A is consistent with it but is not confirmed cell by cell. Every CSB1 output is rated 5 A, so every district keeps 4 turns.

### Load figures

The two notes give no measured locomotive current. The resistive-wheelsets note states that loco running and sound current is not included and must be read from the replacement command station's current display. No roster loco has a measured draw on main. The planning figures below are therefore published rules of thumb, read only as search summaries because the pages returned HTTP 403 (trains.com forum threads and NCE "What System Do I need", https://ncedcc.zendesk.com/hc/en-us/articles/217929823-What-System-Do-I-need, 2026-12-20): about 0.2 A non-sound, 0.4 A sound, 0.6 A QSI sound, or 0.5 A per running HO loco; about 0.02 A measured for a sound decoder idling; a cold QSI start of about 1.5 A for about 0.5 s. No lit-car figure was found; 30 mA per LED-lit car is an assumption.

Resistive axles (I = V / R, from the wheelset note): 144 axles of 3.3 kohm (36 cars, four per car) draw 0.52 A at 12 V and 0.70 A at 16 V. This is the heaviest fit in either note.

### Arithmetic at 16 V

| Case | Locos | Lit cars | Axles | Total |
|---|---|---|---|---|
| Worst steady: 6 locos running at 0.5 A, 30 lit cars at 30 mA, 144 x 3.3 kohm | 3.00 A | 0.90 A | 0.70 A | 4.60 A |
| Typical: 4 running at 0.4 A, 2 idle at 0.05 A, 10 lit cars | 1.70 A | 0.30 A | 0.70 A | 2.70 A |
| Power-up after a trip: 6 sound locos starting at 1.5 A each | 9.0 A for about 0.5 s | | | |

Every figure in this table is an assumption from rules of thumb, not a measurement. At 0.6 A per loco (the QSI sound figure) the worst steady case is 5.20 A, still 52% of two districts. Against one 5 A output, the worst steady case leaves 0.40 A (8%), and the power-up surge exceeds it. Against two 5 A districts (two CSB1: command station plus one booster), the worst case is 46% of 10 A, about 2.3 A per district if spread evenly, and the surge is 4.5 A per district, which is under the rating. Against four districts (three CSB1) the worst case is 23% of 20 A. A real district takes whatever locos stand in it, so the split depends on the track plan (not received, `docs/full-size-layout.md`).

### What one CSB1 gives

DCC-EX booster page, re-read 2026-12-21: "it is recommended that you use one of the outputs as the dedicated output to the EX-CSB1 Booster", and a short on a block fed from that output makes the booster cut all its outputs (https://dcc-ex.com/mkdocs-test/products/ex-commandstation/trackmanager/booster/, page dated 2026-08-07). The earlier text quoted this as a rule ("use one output as a dedicated feed"); the page words it as a recommendation, and it applies only when a booster is fed. With no booster, both outputs are free: TrackManager says "None, any or all the tracks can be DCC MAIN" and "None or ONE track may be DCC PROG at any given time" (https://dcc-ex.com/mkdocs-test/reference/trackmanager/trackmanager/, page dated 2026-08-02). One CSB1 can therefore run A and B as two MAIN districts. A programming track is then had only by switching B to PROG, which turns that output's power off.

A single CSB1 with both outputs MAIN could draw up to 10 A from one barrel-jack supply at full rating, though the 4.6 A worst case would not. The jack's current rating is not published in the sources read (unverified); DCC-EX asks for a supply of at least 2 A, 4 A or more suggested (`ex-csb1.toml`, S2). The supply must be sized for the expected total. Two CSB1 with two supplies avoid that question. Input voltage: the DCC-EX product page says 12 to 25 V DC; Smart Hobby says 9 to 30 V, 10 to 24 V recommended.

## 2. How boosters work with DCC-EX

Sources: DCC-EX booster page (above); DCC-EX RTR booster page (https://dcc-ex.com/ex-commandstation/rtr-booster.html, no date, footer 2020-2025, read 2026-12-20); TrackManager (https://dcc-ex.com/trackmanager/index.html, read 2026-12-20); DCC-EX store CSB1 page (https://store.dcc-ex.com/products/EX-CSB1-Express-Command-Station-Booster-No-Power-Supply-p680699340, read 2026-12-20); DCC Supply Canada CSB1 page (https://dccsc.ca/products/csb1-c, read 2026-12-20).

- One command station. All commands, throttles, EXRAIL and accessory packets come from the one CSB1 (D-001). A booster only amplifies the DCC signal it is given. DCC-EX does not state "one command station only" in words; it follows from the booster taking its signal from a command station's MAIN output.
- Signal. Connect a MAIN output of the command station to the booster's RailSync connector. On the CSB1 this is J110, a 2-pin 3.5 mm pluggable terminal marked "Booster in" (`ex-csb1.toml`, S5, S6). The booster then powers its A and B outputs, and C and D if an 8874 board is stacked. The CSB1 "can take input from any DCC Command Station".
- Firmware. No separate booster firmware. The booster runs EX-CommandStation with `#define BOOSTER_INPUT 32` (and `#define WIFI_LED 33`) in `config.h`, and an EXRAIL script in `myAutomation.h` using AUTOSTART, ONRAILSYNCON and ONRAILSYNCOFF that sets the outputs to BOOST and powers them. Modes: BOOST, BOOST_INV (inverted), BOOST_AUTO (booster plus auto-reverser). TrackManager lists BOOST as "ESP32 microcontrollers only" (the older page, https://dcc-ex.com/trackmanager/index.html; the newer mkdocs reference page dated 2026-08-02 does not list BOOST at all, and the booster page lists BOOST, BOOST_INV and BOOST_AUTO with no platform note). No minimum firmware version is stated.
- The DCC-EX store says the CSB1 "automatically configures as a booster when Railsync is detected"; the booster page makes that depend on the EXRAIL script. Treat the script as required.
- DCC Supply Canada: the software "can be set to command station mode (default) or DCC booster mode (alternate), supplied as selected at no extra charge". A RailSync connector is in the box.
- Common return against isolated districts. TrackManager warns against a common ground rail: use "only dual insulated tracks", that is, gap both rails at every district boundary. This matches `docs/full-size-layout.md` and D-214. Neither DCC-EX page says how the command station and booster commons relate. Under D-327 both CSB1 supplies are floating, so the only link between them is the RailSync pair. Whether the CSB1's RailSync input is opto-isolated is not stated on the pages read (open point 1). Mark Gurries advises opto-isolated boosters, a separate supply for each, and a #1156 bulb in series with each booster common where commons are joined (https://sites.google.com/site/markgurries/dcc-welcome-page/advanced-topics/boosters/10amp-booster-ho, read 2026-12-20).
- Short handling per district. Each CSB1 output has its own DRV8874 and its own current sense. A short on a booster output trips that booster. A short on the command station's RailSync feed output trips every booster fed from it, which is why it feeds no track. DCC-EX documents do not state in words that a short on one output cuts only that output; this needs a bench check before power-on (open point 2). Changing a track's mode turns its power off.
- Phase. Booster outputs follow the RailSync signal. A loco or a lit car bridging a gap between two districts is a short unless both sides are in phase; wire every district with the same rail to the same terminal, and use BOOST_INV only to correct a known inversion.

### Flashing a stock CSB1 as a booster (owner action, described only)

1. Ask the seller to ship it configured as a booster (DCC Supply Canada offers this). If not:
2. On a PC, build EX-CommandStation for the ESP32 with EX-Installer or the Arduino IDE, with the two `config.h` lines and the booster EXRAIL script above.
3. Connect the CSB1's USB-C to the PC with no track wired and no barrel supply. USB powers the board but not the track outputs (DCC-EX RTR manual, as cited in `ex-csb1.toml`). The CH340C handles auto-boot; there is no BOOT button.
4. Upload, then label the board "BOOSTER". The same board can be re-flashed as a command station if the command station fails, which makes the booster a working spare.

Whether a bench flash over USB counts as a power-on under D-215 is the owner's call.

## 3. DCC-EX 8874 motor board as a booster

Source: https://smarthobbyllc.com/product/dcc-ex-8874-motor-board/ (read 2026-12-20).

- $40.00 (currency not named), $57.70 CAD at the rate above. Stock not stated.
- 5 A per channel, two channels. Fits Mega 2560, Uno R3, ESP32 R3, Due, Nucleo, and stacks on the CSB1 headers as channels C and D (no trace cutting).
- No booster mode and no RailSync input are mentioned. TrackManager restricts BOOST to ESP32 controllers, so on a Mega it cannot be a booster. On an ESP32 R3 board it might run BOOST, but it has no RailSync input, and that build is not documented.
- Stacked on the command-station CSB1 it adds two 5 A MAIN districts (C and D) without a second CSB1. With a shield fitted, no CSB1 GPIO is free (`ex-csb1.toml`). How the shield takes power on the CSB1 (from the CSB1's own supply or its own terminal) is not stated on the page read (open point 3). On one CSB1 supply it adds load to that supply.
- Repo: `hardware/wiring/inventory.toml` (origin/main) lists `motor_shield` as stage "planned" with "Whether it is bought, and what it is for, is not recorded". The brief says it is owned; the repo should be updated.

Conclusion: the 8874 is a way to add districts C and D to a CSB1, not a booster.

## 4. Turnout control across districts

Commands start in EXRAIL on the command station and reach each turnout controller as DCC accessory packets on the rails (D-001, D-228). Signal aspects arrive the same way (D-320).

1. Frog polarity on a district gap. The frog relay switches with the points (D-328) and is fed from the rails around the turnout. Keep each turnout, its frog and its guard rails wholly inside one district, with the district gaps beyond the frog rail ends. Feed the frog relay from that district's bus. A turnout that straddles a gap puts two boosters onto one frog, and a wheel bridging the gap is a short unless both districts are in phase.
2. A district short while a turnout moves. The servo and node run from the 12 V accessory bus, not track power, so a district short does not stop the move. The node then loses the DCC signal from its rail tap. Throws and aspects stop arriving, so its signals go red, and the lined confirmation expires.
3. The hazard. A BD20 senses current. When a district trips, every BD20 in it reads CLEAR, with trains standing there. The command station must treat every block in a dead district as occupied (D-001: unknown counts as occupied). The command station knows its own outputs; it does not know when a booster CSB1 trips, unless the booster reports it. EXRAIL has overload events in recent firmware (not verified on the pages read). A booster report path needs a link: USB to the Pi under D-267 adds an isolator (D-327).
4. A design option for part A: take every node's DCC input from the command station's dedicated RailSync feed (output A) as an accessory DCC bus with no track on it. Commands and aspects then survive track shorts. A fault on that bus stops everything, which is the safe direction.

Fit with q033-failsafe's 8 layers (D-329) and D-330:

| Layer | Across districts |
|---|---|
| 1 Lined = sensed, fresh, positive | A dead district stops the repeats; the confirmation expires. No change |
| 2 Uncommanded movement reported | No change; node power is not track power |
| 3 Heartbeat and watchdog | CAN heartbeat is independent of districts. No change |
| 4 Keep-alive cuts servo and lamps | No change |
| 5 Pairs need both confirmations | A crossover across a district gap: both turnouts must be in one district (point 1) |
| 6 Signals default to stop | Loss of DCC on a dead district turns them red. Works in the right direction |
| 7 Command station only authority | Kept; a booster adds no authority |
| 8 Bench tests | Add: trip one district (command station output and booster output) with a train standing on it and a turnout moving; check its blocks read occupied, its signals red, its turnouts not lined |

New item for the fail-safe design (D-330's gate): "district power lost = all its blocks occupied", on both command-station and booster districts.

## 5. What the replacement CSB1 must have

From D-327 (option A), D-322 and D-333, and D-267:

1. Floating supply: the CSB1 DC 0 V not earthed. Use a certified plug-in supply with a two-wire DC output (Q-012). The booster gets its own supply.
2. A plug-in feeder connector: the CSB1's track terminals J101 and J103 are pluggable Phoenix 3.5 mm terminals (`ex-csb1.toml`), so the feeders can be unplugged before cleaning. J110 (RailSync) is also pluggable.
3. USB to the Pi only through a USB isolator, on the CSB1's USB-C (on-board CH340C, full speed). D-322 and D-333 set the rule for the Rev H board: its only layout link to the Pi is J5 (ISO7742DWR, then a USB-to-serial adapter), with its own supply and USB used for data only. The CSB1 equivalent is: its own supply, data-only USB through the isolator, nothing on the Pi header (D-267). The isolator must pass USB full speed (12 Mbit/s) for the CH340C; check the chosen part.
4. The booster CSB1 needs no USB link for operation. If its trip state is to be reported (section 4, point 3), that link needs a second isolator.
5. Rating 5 A per output or less (BD20 4 turns). The CSB1 meets this.
6. Firmware that sends DCC signal packets for D-320 (open in D-320, check with H3).
7. Board revision: check the printed revision (the repo's files are RevB).

## 6. Price, lead time and shipping

| Seller | Unit price | 1 | 2 | 3 | Stock and shipping |
|---|---|---|---|---|---|
| Smart Hobby (https://smarthobbyllc.com/product/csb1/) | $120.00, currency not named, taken as USD | $173.11 CAD | $346.22 CAD | $519.34 CAD | Stock not stated; no power supply; OLED and sled included. Shipping to Canada, lead time and duty not stated; contact jack@smarthobbyllc.com. Listed by DCC-EX as serving US and Canada |
| DCC-EX store (store URL above) | $132.00 USD | $190.42 CAD | $380.85 CAD | $571.27 CAD | 88 in stock, maximum 5 per order; tariff note says prices may change; Canada shipping not stated |
| DCC Supply Canada, CSB1 Classic (https://dccsc.ca/products/csb1-c) | $164.00 CAD | $164.00 CAD | $328.00 CAD | $492.00 CAD | Sold out on 2026-12-20. Free shipping at $130 CAD or more, Canada Post, dispatched by the next business day (https://dccsc.ca/policies/shipping-policy). Ships booster-configured on request. One-year warranty |

Smart Hobby's 15 V supply is $25.00 (currency not named), $36.07 CAD each, not checked against Q-012. DCC Supply Canada's bundle with a supply ($194.00 CAD) and enclosed version ($209.00 CAD) returned HTTP 429; their stock is not known. Lead time from a US seller is not published; with a 19:00 UTC order deadline today, DCC Supply Canada is not available, so the order goes to Smart Hobby or the DCC-EX store. The DCC-EX store page also names Narrow Gauge Model Railway Supply Canada as a Canadian source; its price and stock were not checked (unverified).

## 7. Node boards

### The two Keyestudio parts

Amazon (https://www.amazon.ca/dp/B08V4RCRS2 and https://www.amazon.ca/dp/B0169YXYEY) returned HTTP 503 twice on 2026-12-20. Keyestudio's own pages were used:

- Mega 2560 R3, KS0002 (https://docs.keyestudio.com/projects/KS0002/en/latest/docs/KS0002.html and https://keyestudio.com/products/1pcs-keyestudio-mega-2560-r3-development-board-1pcs-usb-cablemanual, read 2026-12-20): ATmega2560; USB-serial is an ATmega16U2; 54 digital I/O (15 PWM), 16 analog, 4 UARTs, I2C on D20/D21; input 6.5 to 12 V recommended (7.5 or 9 V suggested), regulator may overheat above 12 V; 3.3 V pin 50 mA; USB polyfuse 500 mA. $24.70 USD, $35.63 CAD, 131 in stock. The Amazon listing's model number and USB chip are not confirmed: Keyestudio also sells Mega boards with a CP2102 (KS0498, KS0499) and a CH340 (KS0502). Check the chip on the board on receipt.
- MEGA Sensor Shield V1, KS0006 (https://wiki.keyestudio.com/Ks0006_MEGA_Sensor_Shield_V1, last edited 2021-08-04, and https://www.keyestudio.com/products/keyestudio-mega-sensor-shield-v1-for-arduino-mega, read 2026-12-20): every digital and analog pin on a 3-pin G-V-S header; serial, SPI, ICSP, URF01 and APC220 headers; no I2C header named. A blue terminal block takes external power. With the jumper on (the default) the terminal voltage is tied to the shield's 5 V. With the jumper off, the digital-side V pins take the terminal voltage and the analog-side V pins stay at 5 V. No voltage or current limits are published. $8.40 USD, $12.12 CAD, 100 in stock.

### Fit with the decisions

- D-330: a node per turnout, test oval first on hut 0 (the existing Mega). The Mega works as a node and is the same family as hut 0, so the PR #121 rules port directly.
- D-328: servo turnouts with MCP23017 frog relays. The Mega has I2C on D20/D21 for the MCP23017. MCP23017 pins drive about 25 mA (Microchip datasheet, not re-read this session), so a relay coil needs a transistor or ULN2803-type driver. The Mega has enough pins to drive relays directly through a driver, without the MCP23017.
- D-320: block lights through one PCA9685 per controller on I2C. Fits.
- D-267: USB only to the Pi. Nodes report on CAN (D-207); USB is for bench programming, and for hut 0. Every USB link to the Pi needs a USB isolator (D-327).
- D-329 layer 4 (keep-alive cuts servo power): the shield's terminal feeds every digital V pin, so the keep-alive switch goes between the servo supply and the terminal, with the jumper removed. With the jumper on, a 6 V servo supply would back-feed the Mega's 5 V rail. Remove the jumper and tape it.

### Pin and power budget per node (one turnout)

| Function | Pins | Nano (ATmega328P) | Mega |
|---|---|---|---|
| DCC opto input (interrupt) | 1 | D2 | D2 or D3 |
| CAN on SPI (MCP2515-type), with interrupt | 5 | D10 to D13, D3 | D50 to D53, D18 |
| Servo PWM | 1 | D9 | D9 |
| IR foul pair | 2 | 2 | 2 |
| Point-position switch, both ends | 2 | 2 | 2 |
| Keep-alive pulse | 1 | 1 | 1 |
| PCA9685 output enable | 1 | 1 | 1 |
| I2C (PCA9685 and MCP23017) | 2 | A4, A5 | D20, D21 |
| Total used | 15 | 15 of 18 usable (D0/D1 left for serial, A6/A7 analog only) | 15 of 70 |

Power, estimates (no source read this session): the board's own draw is tens of mA for a Nano and more for a Mega; a hobby micro servo draws several hundred mA at stall; a frog relay coil typically 30 to 70 mA; a PCA9685 lamp output up to 25 mA sink. The servo and relays take a separate 5 to 6 V supply from the 12 V accessory bus, never the board's regulator or USB (500 mA polyfuse).

### The USB chip and the link

KS0002's 16U2 enumerates as a USB CDC serial device (`/dev/ttyACM*` on the Pi). A CH340 enumerates as `/dev/ttyUSB*` with ID 1a86:7523 and no serial number, so several CH340 boards are told apart only by USB port path. A 16U2 may report a serial number; on a clone it is not guaranteed unique (check with `lsusb -v` at the bench). Both chips reset the board when the port opens (DTR), so a Pi opening the port restarts the node: D-204's "nothing moves at power-up" covers that reset. Both are full-speed USB and need an isolator that passes 12 Mbit/s.

### Cost per node (CAD)

| Item | Mega node | Note |
|---|---|---|
| KS0002 Mega | $35.63 CAD | Keyestudio direct, USD converted; Amazon price not read |
| KS0006 shield | $12.12 CAD | Same |
| USB isolator, if USB-linked | about $51 CAD | `system-review.md` line 41: two for about $102 CAD (listings, not quotes) |
| Total, CAN node (no USB link) | $47.75 CAD | Plus CAN module, PCA9685, MCP23017, relay driver, keep-alive (not priced) |
| Total, USB-linked node (hut 0) | about $98.75 CAD | |

Keyestudio shipping to Canada is not shown. A Nano price was not read this session, so a Nano node is not priced here.

### Q-105: "what if the nano's are revised to mega. can the nano be expanded"

A Nano revised to a Mega changes:

1. Size: the Mega is about 102 x 53 mm against about 45 x 18 mm for a Nano; with the shield it is taller. The node box beside each turnout grows.
2. Pins: 70 against 18 usable. One Mega can run several turnouts, a whole siding or crossover, which is close to the hut design of PR #121 (type 1), not a node per turnout.
3. Draw and cost: higher per node. At one turnout per node most pins are unused.
4. Fail-safe: one Mega per several turnouts means one failure darkens several turnouts at once. D-329 still makes that fail to stop, but a crossover pair on one Mega loses the independence of layer 5 (two controllers, two confirmations).
5. Firmware: the same AVR family and NmraDcc library, so code ports unchanged except pin numbers. A Mega has Serial1 to Serial3, which removes the Nano's Serial0 bus concern if Q-044 chooses RS-485.

Expanding the Nano instead, on I2C:

- MCP23017: 16 I/O per chip, addresses 0x20 to 0x27 (8 per bus), about 25 mA per pin. D-328 already names it for the frog relays. One per node leaves 14 spare I/O for the position switch, IR, or a second turnout.
- PCA9685: 16 PWM channels, 0x40 to 0x7F by six address pins, with 0x70 the all-call address by default (avoid it). It can drive servos as well as lamps. D-320 already puts one on each controller for lamps; its spare channels can drive the servo.
- The node's I2C bus stays on the board, so bus length and address limits do not bind at one or two chips per node.
- Limits: the Nano's 2 KB RAM with NmraDcc, a CAN library and the two I2C drivers needs checking on the bench; I2C adds a failure point (a hung bus must trip the watchdog, layer 3).

Advice: keep the Nano per turnout and expand it on I2C, because D-328 and D-320 already put an MCP23017 and a PCA9685 on each node, the pin count fits with 3 spare, and one controller per turnout keeps layer 5's independent confirmations. Use a Mega (KS0002 or the existing one) for hut 0 and wherever one controller serves a ladder or yard throat by the owner's choice. The final choice stays with part A and the owner.

Order quantity with the CSB1: the Megas come from Amazon or Keyestudio, not Smart Hobby, so they cannot ship with the CSB1. If the owner wants bench boards now: 2 KS0002 and 2 KS0006 (one for the fail-safe bench tests of D-330, one spare), $95.50 CAD before shipping. No node boards are needed until the fail-safe design is approved (D-330 gate).

## 8. Homemade 3.3 kohm wheelsets (Q-103)

Owner's words: "provide price for Homemade 3.3 kohm SMD wheelsets. will this work with the BD20".

Which need it: the 30 cars (or all cars, if the existing ones are counted, 36 in the wheelset note). The 6 locos do not; they are detected by decoder load and each must be proved detected when stopped with no functions on (wheelset note, step 8). A dummy loco would need them.

### Will it trip the BD20

The BD20 at 4 turns (allowed on a 5 A CSB1 output) trips at 1.9 mA typical (NCE manual Table 2, as transcribed in the repo; both notes). Track voltage is not measured: the old supply is recorded as 12 V, and DCC-EX recommends 14 to 16 V for HO.

| Track voltage | One 3.3 kohm axle | Margin | Two axles per truck | Margin | Heat per axle |
|---|---|---|---|---|---|
| 12 V | 3.64 mA | 1.91:1 | 7.27 mA | 3.83:1 | 44 mW |
| 14 V | 4.24 mA | 2.23:1 | 8.48 mA | 4.47:1 | 59 mW |
| 15 V | 4.55 mA | 2.39:1 | 9.09 mA | 4.78:1 | 68 mW |
| 16 V | 4.85 mA | 2.55:1 | 9.70 mA | 5.10:1 | 78 mW |
| 22 V (NMRA ceiling) | 6.67 mA | 3.51:1 | | | 147 mW |

Yes, it works at 4 turns: at 14 V and above one axle per truck meets the 2:1 working margin; at 12 V it is 1.91:1. A 1206 chip is rated 0.25 W, so 78 mW at 16 V is 31% of rating and 147 mW at 22 V is 59%. Several axles per car help in two ways: the tail truck alone in a block is detected by its own axles (the case that sets the fit), and with both axles of a truck fitted one open resistor still leaves the truck detected at 1.91:1 to 2.55:1. Four per car is therefore the fit; two per car (one per truck) only if the bench test passes 6.6 kohm.

Limits on this answer: Table 2 values are typical, and the HUB Division test found the input the BD20 drives can cut sensitivity far more than the manual says. The bench threshold test with LOGIC wired to the node input as in service is still required (wheelset note, step 3). A booster above 5 A would limit the BD20 to 2 turns (4 mA), where one 3.3 kohm axle fails at 12 V (0.91:1).

### Price (prices read 2026-12-20, from the wheelset note)

| Item | Price |
|---|---|
| Yageo RC1206FR-073K3L, 3.3 kohm 1% 0.25 W 1206, DigiKey.ca | $0.0446 CAD each at 100; 200 for $8.92 CAD |
| Wire Glue, 9 mL | $6.50 USD, $9.38 CAD (search listing only, not confirmed) |
| DigiKey.ca shipping under $100 CAD | $8.00 CAD (not confirmed) |
| Gel CA | not priced |
| Total materials, existing metal insulated wheelsets | $26.30 CAD plus CA |
| Intermountain 40070 33 in metal wheelsets, 12 per pack, if needed | $20.99 CAD per pack (OVR Trains, out of stock); 12 packs for 144 axles = $251.88 CAD |

| Basis | Axles | Chip cost | Materials per car (shared) |
|---|---|---|---|
| Per axle | 1 | $0.0446 CAD | |
| Per car, four axles | 4 | $0.18 CAD | |
| 30 cars, four per car | 120 | $5.35 CAD | $0.88 CAD ($26.30 / 30) |
| 36 cars, four per car | 144 | $6.42 CAD | $0.73 CAD ($26.30 / 36) |

200 chips cover 144 axles with spares for losses. Labour estimate 5 to 10 minutes per axle for a first build: 12 to 24 hours for 144 axles. The joint is the weak point: meter every axle after an overnight cure and overcoat with CA.

The wheelset note's recommendation is factory JB 5.1 kohm at four per car ($693.70 CAD for 36 cars), with homemade 3.3 kohm as the fallback. The homemade materials are cheap enough to buy now for the bench threshold test and a trial train; the fleet choice should follow that test.

## Open points

1. Is the CSB1 RailSync input (J110) opto-isolated? It decides how the two floating supplies relate (D-327). Check the schematic (`ex-csb1.toml`, S5) or ask Smart Hobby.
2. Does a short on one CSB1 output trip only that output? Not stated in DCC-EX's documents; bench check before power-on.
3. How the 8874 board takes power when stacked on a CSB1, and whether the brief's "owned" is right (repo says planned).
4. Smart Hobby's currency, stock, shipping cost, carrier, lead time and duty to Canada. Email before ordering if time allows.
5. Measured running, idle and sound current of each roster loco, and whether any cars are lit and how. The sizing uses rules of thumb read from search summaries only.
6. The track plan and district boundaries: no turnout may straddle a district gap.
7. How the command station learns that a booster district has tripped, so its blocks are marked occupied (section 4).
8. The USB chip and model on the Amazon Mega listing; Amazon prices were not read.
9. Whether the replacement firmware sends DCC signal packets (D-320).
10. Bench check that Nano RAM fits NmraDcc, CAN and two I2C drivers.

## Purchase decision

How many CSB1 to order today? Minimum: one ($173.11 CAD from Smart Hobby at $120.00, currency taken as USD), run with A and B both MAIN as two 5 A districts; the 4.6 A assumed worst case fits, and B is switched to PROG when a programming track is needed. Advice: two ($346.22 CAD, plus shipping and duty not yet known), one as the command station and one as a booster or spare. Reasons for the second: a full-time programming track (with a booster, the command station keeps A as the booster feed, as DCC-EX recommends, and B as PROG), a second supply instead of up to 10 A on one barrel jack, and a spare that can be re-flashed as the command station if the command station fails. The earlier reason, that DCC-EX requires output A to feed RailSync alone, was wrong: it is a recommendation that applies only when a booster is used. A third ($519.34 CAD for three) adds two more districts for the 170 ft extension or a dedicated spare; it is not required by the figures available. DCC Supply Canada would be first choice but is sold out.

Node boards, separate line: no order is needed before the D-330 fail-safe design is approved. If bench boards are wanted now, 2 KEYESTUDIO Mega 2560 R3 (KS0002) and 2 MEGA Sensor Shield V1 (KS0006), $95.50 CAD before shipping; the advice remains a Nano per turnout expanded on I2C.

Wheelset materials, separate line: 200 Yageo 3.3 kohm 1206 chips ($8.92 CAD) and one 9 mL Wire Glue ($9.38 CAD), about $26.30 CAD with shipping, for the bench threshold test and a trial train.

## Adversarial check (2026-12-21)

Pages re-read 2026-12-21: DCC-EX booster page (dated 2026-08-07), DCC-EX TrackManager reference (dated 2026-08-02) and the older TrackManager page, DCC-EX CSB1 product page, DCC-EX store CSB1 page, Smart Hobby CSB1 and 8874 pages, DCC Supply Canada CSB1 Classic page, Bank of Canada Valet FXUSDCAD, Keyestudio KS0002 docs and KS0006 wiki, NCE BD20 manual (yumpu.com copy; the NCE help page returned HTTP 403).

Changed:

1. One CSB1 is not "not enough". DCC-EX recommends a dedicated booster feed and does not require it; with no booster, both outputs can be MAIN. Minimum order changes from two to one. Two stays the advice, for different reasons (programming track, second supply, spare). Answer 1, section 1 and the purchase decision rewritten.
2. Load table marked as assumptions throughout; added the 0.6 A per loco case (5.20 A, 52% of two districts).
3. BOOST "ESP32 only" is on the older TrackManager page only; the newer pages do not restrict or do not list it. Noted.
4. KS0002 recommended input corrected to 6.5 to 12 V (7.5 or 9 V suggested).
5. CSB1 input voltage: DCC-EX says 12 to 25 V, Smart Hobby 9 to 30 V. Noted.
6. Narrow Gauge Model Railway Supply Canada added as an unchecked Canadian source.

Confirmed as written: BOOSTER_INPUT 32 and WIFI_LED 33 lines and the ONRAILSYNCON/ONRAILSYNCOFF script; the DCC-EX store's "automatically configures itself as a booster" wording and its conflict with the booster page; DCC Supply Canada's "Supplied configured as selected, at no additional charge", $164.00 CAD, sold out; DCC-EX store $132.00 USD, 88 in stock, 5 per order; Smart Hobby $120.00 with only "$" shown, stock and Canada shipping not stated; 8874 at $40.00, 5 A per channel, no RailSync or booster mode described; Bank of Canada 1.4426 for 2026-12-18; every CAD conversion and sum in the note; KS0002 ATmega16U2, 50 mA 3.3 V pin, 500 mA polyfuse; KS0006 jumper on by default tying the terminal to the shield's 5 V, no I2C header; BD20 Table 2 (1.9 mA at 4 turns, 4 mA at 2 turns); the wheelset current, ratio, heat and cost arithmetic.

Still unconfirmed:

1. Whether the CSB1 RailSync input is opto-isolated. No page read states it.
2. BD20 Table 1 cell by cell (the text copy lost its columns).
3. How a booster trip reaches the command station. No DCC-EX page read describes any report path, and RailSync is a signal input to the booster, so the section 4 hazard stands: treat it as unknown to the command station until a report link is designed. EXRAIL overload events remain not verified.
4. Barrel-jack current rating on the CSB1; Smart Hobby currency, stock and shipping to Canada; Amazon listings; Wire Glue and DigiKey shipping prices; the 1206 0.25 W rating (taken from the part name, datasheet not re-read).
5. The 8874 page says its buck converter powers the board under it from its own barrel jack; how that behaves stacked on a CSB1 with the CSB1's own supply is still open point 3.

# Part A: turnout interlock

Research only, 2026-12-20 (Vancouver). Nothing is bought, flashed, wired or powered; the power ban (D-215) stands. Web pages and repo text were read as data. Repo files were read from `origin/main` and `origin/coordination` after a fetch on 2026-12-20. Prices exclude GST, PST, duty and shipping. Every price below was read in CAD except the Keyestudio Mega and shield, which part B converted from USD at 1.4426 CAD per USD (Bank of Canada FXUSDCAD for 2026-12-18, read 2026-12-20). Part B is `review/turnout-interlock-2026-12-21.md`; its finding (Nano per turnout, expanded on I2C) is the starting point here.

## Answer

1. The Atlas 70000047 Interlock Control Module is a signal-aspect board, not an interlock in the KITT sense. It reads one turnout's position and sets signals on Atlas Universal Signal Control Boards (USCB, 70000046). It does not drive the turnout, does not refuse a throw, has no IR foul input, does not speak DCC or CAN, and in two of its three wiring modes (twin-coil and stall motor) it is wired to the switch machine's drive leads (Atlas manual Figure 2), so it reports what the machine was driven to do, not where the points are; the manual does not say this in words, it is read from the wiring. One turnout in Atlas's own example uses 1 ICM and 4 USCB: $157.95 CAD in boards alone (USCB price unverified, see 7.1). Do not buy it. Its function (position in, aspects out) is a few lines of firmware on the controller KITT already plans, which also meets D-204, D-249 and D-329.
2. Recommended design: the turnout controller (NODE-TC) decodes the throw and the aspects as DCC packets from the CSB1 (D-001, D-228, D-320), checks the IR foul sensor, drives the servo, proves the points with two end-of-travel contacts on the throwbar, switches the frog from the proven position, and reports on CAN. EX-RAIL on the CSB1 keeps the route logic. A short siding pair may share one controller (owner's item 2); the wye gets one controller per turnout.
3. Node board: the Mega works and is covered first in section 2. The Nano plus MCP23017 and PCA9685 remains the advice for a single turnout (part B) and, under the owner's item 2, for a short siding pair, because it is smaller, cheaper ($94.15 to $126.49 CAD per single-turnout node against $126.05 CAD for a Mega node, low figures for the Mega) and keeps one failure to one turnout. A Mega is the better fit for a ladder or a hut that serves three or more turnouts.
4. New SAFETY item: "district power lost means all its blocks are occupied". A tripped district makes every BD20 in it read clear. The command station must have positive, fresh proof that each district is live, and treat a district without that proof as dead. Recommended means: a DCC-presence detector at the far end of each district bus, read by the command station on an MCP23017 on the CSB1's I2C, and reported to the Pi. A trip line from a booster is a second, cheaper signal but cannot see a failed supply or a cut bus. Current sensing on a booster feed cannot tell a tripped district from an empty one and is not recommended as the primary means.
5. Layout facts on `main` do not match the owner's list. `main` shows the test oval only: 4 turnouts (T1 to T4), 2 interlocked pairs (routes 11 to 14 set T1 with T2 and T4 with T3), no wye. The owner's 11 turnouts, 4 pairs and a wye are planning figures for the full layout, which has no track plan in the repo. 11 = 4 pairs (8) + 3 is consistent with a wye built from three turnouts; it is also consistent with one Y turnout plus two plain turnouts. Open point 1.
6. Cost for the owner's 11 turnouts, built: $826.17 CAD (low) to $1,076.55 CAD (typical) for 4 pair controllers and 3 single wye controllers, all parts listed in section 7. With Megas: $880.93 CAD (low). Adding 2 more pairs (6 pairs, owner's item 4): $271.86 CAD (low). Atlas boards alone for 11 turnouts: $1,737.45 CAD, before cables, signals, servos, sensors and a DCC decoder.

## Layout facts checked against main

| Source on `origin/main` | What it shows |
|---|---|
| `kitt/layouts/oval-4x8/README.md` | Oval, 6 blocks, turnouts T1 to T4; "Turnouts belong to the curve blocks": gaps just past each frog on the straight side |
| `kitt/layouts/oval-4x8/myAutomation.ino` lines 35 to 38, 44 to 59 | Four `VIRTUAL_TURNOUT` placeholders; ROUTE 11 to 14 set each straight's pair together |
| `kitt/layouts/oval-4x8/block_signals.toml` lines 11 to 43 | Same four turnouts, trunk facing the curve |
| `kitt/layouts/oval-4x8/occupancy.toml` lines 9, 87, 93 to 111 | `[[foul_ir]]` IR-T1 to IR-T4, placeholders; reversing sections "none on the oval; supported for reversing loops and wyes" |
| `hardware/wiring/kitt-system.toml` line 183 to 190 | "Turnout motors T1-T4", VIRTUAL_TURNOUT, drive not chosen |
| `hardware/wiring/inventory.toml` hut1 to hut6 | Hut H1 decodes T1 and T4 (proposal); huts 3 to 6 "no turnouts" |
| `docs/full-size-layout.md` lines 60 to 72 | Full layout: track plan not received; "Reversing loops and wyes, if the track plan has any, each need an auto-reverser" |

Count on `main`: 4 turnouts, 2 pairs, 0 wyes. Nothing on `main` or `coordination` records 11 turnouts except the owner's list (`handoff/owner-work-list-2026-12-20.md` line 56, D-341).

Turnout model: the owner's list (line 28) names Peco SL-E88 #5.5 code 100 ElectroFrog, no Insulfrog, and says to follow BD-FLOW's frog strategy. BD-FLOW's PR #147 (`docs/om/installation.md`, "Turnouts and frog relays") names Peco SL-E89 Electrofrog, cuts Peco's blade-to-frog link, and feeds the frog through one SPDT relay set by EX-RAIL `ONTHROW`/`ONCLOSE` after a 100 ms delay. That relay follows the command and a timer, not the points; D-328 requires the frog to switch with the points. Section 4 changes this.

## 1. Interlock strategies and how each proves the points moved

### 1.1 Atlas 70000047 Interlock Control Module (manufacturer's facts)

Sources: OVR Trains listing (https://www.ovrtrains.com/N-Scale/Accessories-c-41/Atlas-70000047-Interlock-Control-Module.html, read 2026-12-20): $37.99 CAD, 11 in stock. Atlas, "Atlas All Scales Signal System Interlock Control Module Installation Manual", 2021 (https://download.atlasrr.com/pdf/ICMSignalManual.pdf, read 2026-12-20):

- Purpose: "route-based signaling" for the All Scales Signal System, "interfacing between a turnout and Atlas Universal Signal Control Boards to report the turnout position and set the proper aspects of all affected signals" (p. 2).
- "not a stand-alone product": it needs a turnout, USCBs (70 000 046), signals and Atlas interconnect cables (p. 3).
- One turnout per ICM. Power 6 to 22 V AC or DC on TS1 (p. 5). TS2 drives panel LEDs for main and diverging (p. 5).
- Position input TS3, three modes (pp. 7 and 8): twin-coil motors and stall motors such as Tortoise, which the manual says "provide connections and electrical feedback" read as the thrown direction (Figure 2 wires TS3 to the motor drive leads), and "contact closure" from a spare contact set on the switch machine, a ground throw or an Atlas Snap Relay.
- Jacks J1/J2 go to the USCBs of the blocks before and after; J1M/J1D to the facing-point signals; J2M/J2D to the trailing-point signals (p. 6). The single-turnout example uses 1 ICM, 4 USCB, interconnect cables and 3 signal masts (4 heads), per Figure 4 (cable count not re-counted in the check); block detection enters the USCBs from "detection device used with layout design" (p. 13).
- USCB price: $29.99 CAD at OVR Trains, out of stock (https://ovrtrains.com/Atlas-Model-Railroad-Co.-70000046-Universal-Signal-Control-Board-All-Scales-Signal-System.html, search summary read 2026-12-20). Unverified: the page returned HTTP 403 to the check on 2026-12-21, so every Atlas total below that uses it is unverified.

Assessment against KITT's rules:

1. Proof of movement. Twin-coil and stall-motor modes are wired to the motor drive (Figure 2), so they report what the machine was driven to do, not where the points are. Contact-closure mode proves the machine reached an end, not that the blades followed (a broken linkage still reports). With a servo there is no Atlas mode at all except contact closure, which needs the same end switches the KITT design already has.
2. No refusal. It never blocks a throw. D-204's IR check before any throw has no place in it.
3. No fail-safe on its own failure. Loss of ICM power is not stated to force signals to stop; a stuck input shows a stale aspect. It fails D-329 layers 1, 3 and 4 as supplied.
4. Second authority. Aspects come from the Atlas boards, not from EX-RAIL. That conflicts with D-320 (aspects as DCC signal packets from the CSB1) and D-001.
5. Use for KITT: as a reference for which heads show what at a turnout (pp. 11 to 13), which matches CROR practice for a simple siding. Not as hardware.

Can it be made ourselves (owner's item 4)? Yes. The ICM's logic is: read the position, read occupancy, set heads. The NODE-TC already reads the position, receives aspects and drives a PCA9685. The difference is that KITT's aspects come from EX-RAIL and the node only forces red; it does not compute aspects. Expansion to 6 pairs is one more pair controller per pair (section 7).

### 1.2 Alternatives

| # | Strategy | Who decides the route | Who refuses a throw | How the points are proved | Fit |
|---|---|---|---|---|---|
| A | Atlas ICM + USCB | Atlas boards (signals only) | Nobody | Command or machine contacts | Fails D-204, D-320, D-329; not recommended |
| B | Commercial DCC accessory decoder with feedback (stall motor with contacts, or a decoder with feedback inputs) | EX-RAIL | Nobody at the decoder; no foul input on any decoder named in the repo (`review/q033-turnout-controller-2026-12-19.md` 5.3) | Machine contacts, reported over a bus KITT does not use | Needs a second controller for IR and reports; not recommended |
| C | Relay-logic interlocking (point contacts wired in series into signal and frog feeds) | Wiring | Hardware, partly | Contacts on the throwbar | Vital-style and simple for one pair; becomes a large wiring job at 11 turnouts and cannot report to the Pi. Use only for the frog (section 4) |
| D | Servo board on the CSB1's own I2C (PR #147 test oval) | EX-RAIL | None; `SERVO_TURNOUT` drives every servo at full speed on boot (`review/q033-open-facts-2026-12-19.md`) | None | Fails D-204; test oval only, not recommended |
| E | NODE-TC per turnout or per pair, DCC in, CAN out (D-207, D-330) | EX-RAIL on the CSB1 | The node, before any throw (IR, unknown = fouled) | Two end-of-travel contacts on the throwbar, read by the node | Recommended |
| F | Hut Mega per block or per group (PR #121, hut 0) | EX-RAIL | The hut | Same as E | Allowed; D-330 runs hut 0 first on the test oval |

E and F are the same design on different boards. Section 2 compares the boards.

### 1.3 Proving the points moved (all designs E and F)

1. Two contacts per turnout, one at each end of throwbar travel (closed end, thrown end), mounted on the throwbar or the point stretcher, not on the servo horn. A slipping linkage then shows as UNKNOWN. Candidate parts priced in the repo: 2 reed switches with a magnet on the throwbar ($3.46 CAD) or 2 microswitches ($4.34 CAD) (`review/q033-open-facts-2026-12-19.md`).
2. States: exactly one contact made = CLOSED or THROWN; neither = MOVING or UNKNOWN; both = FAULT. A broken wire reads neither, which is UNKNOWN. Each contact pulls an input low through the switch, with a second "presence" path as in PR #121 lines 219 to 236 so an unplugged harness is detected.
3. Move timing: the throw must reach the far contact within a fixed time (servo travel plus margin, set on the bench). Late or never = UNKNOWN, signals red, report.
4. Lined = sensed, fresh and positive (D-249, layer 1): the node repeats the sensed state at a fixed rate; a missed repeat clears it on the Pi and, where EX-RAIL has a path, on the CSB1.
5. The frog is set from the sensed position, not the command (section 4).

## 2. Node controller

Pin and parts counts here are for the turnout functions: DCC opto input, CAN (MCP2515 on SPI with an isolated transceiver), servo, IR pair, two position contacts with presence, keep-alive pulse, lamp driver output enable, two frog relays (route relay and frog-enable relay, section 4), and up to 16 lamps.

### 2.1 Mega per node, per pair, or per hut (covered first, as asked)

Board: KEYESTUDIO Mega 2560 R3 (KS0002) with MEGA Sensor Shield V1 (KS0006), $47.75 CAD for the pair (part B, Keyestudio direct, USD converted at 1.4426, shipping not shown).

- Pins. 70 usable. One turnout uses about 15 (part B table). A Mega can run 4 turnouts with direct inputs and outputs and still have spare pins; no MCP23017 is needed. Frog relays need a driver (ULN2803 type, MCP23017 or Mega pins both deliver about 25 mA, too little for a relay coil). Lamps: 15 PWM pins; one PCA9685 per 16 lamps is still simpler for 12 lamps per turnout.
- Serial. Serial1 to Serial3 free, which removes the Nano's Serial0 issue if Q-044 picks RS-485.
- Power. Recommended input 6.5 to 12 V (KS0002 docs, part B). From the 12 V accessory bus that is at the upper limit; feed 9 V or 5 V from a separate regulator. Remove the KS0006 power jumper so the servo supply does not back-feed the Mega's 5 V rail (part B section 7).
- Watchdog (layer 3). Older Mega 2560 bootloaders are widely reported to loop on a watchdog reset; this was not read in a source this session (unverified). Bench check on the actual board: enable an 8 s watchdog, hang the sketch, and see that it restarts once. The external keep-alive circuit (layer 4) does not depend on this.
- Per node (one turnout): the turnout keeps its own controller; layer 5 independence is kept. Cost $126.05 CAD (low), section 7. Size about 102 x 53 mm before the shield; the node box grows.
- Per pair: one Mega runs both turnouts of a siding. Both turnouts are lost together on a failure; this is the safe direction (both UNKNOWN, all signals at stop), and the owner allowed one controller per short siding pair. $83.92 CAD per turnout (low).
- Per hut (3 or 4 turnouts, a ladder or a yard throat): $62.85 CAD per turnout (low, 4 turnouts), longer servo, IR and lamp leads, one failure darkens the whole throat. This is PR #121's hut design; D-330 uses it for hut 0 on the test oval.
- Firmware: AVR, NmraDcc, same as the Nano; only pin numbers differ. 8 KB RAM gives room for 4 turnouts' state machines, CAN and lamp tables.

### 2.2 Nano per node, expanded on I2C (BD-FLOW's design, D-328, D-320)

Board: ATmega328P Nano class, $13.14 CAD (Cytron Maker Nano, RobotShop CA) to $19.95 CAD (Nano Every, PiShop) (`review/q033-open-facts-2026-12-19.md`).

- Pins. 18 usable; one turnout uses 15 (part B). The MCP23017 ($2.71 CAD, DigiKey.ca MCP23017-E/SP, 9,779 in stock, 25 mA per pin, read 2026-12-20) adds 16 I/O: the two frog relays (through a driver), position contacts and presence lines, and the IR inputs if needed. The PCA9685 (Adafruit 815, $22.45 CAD, PiShop, from the repo) drives up to 16 lamps.
- A pair on one Nano: the second turnout's servo, IR, contacts and relays move to the MCP23017 and a PCA9685 channel (servo on PCA9685 channel 15). Lamps for two turnouts (24) need a second PCA9685 at another address. Fits; RAM is the limit to check (2 KB with NmraDcc, a CAN library and two I2C drivers, part B open point 10).
- I2C adds a failure point. A hung I2C bus must stop the keep-alive pulse (firmware checks every transaction; a failed write stops the pulse), so lamps go dark and the servo loses power.
- Watchdog: the classic Nano's old bootloader is widely reported to have the same watchdog loop (unverified this session); the Nano Every and Optiboot-based boards do not. Bench check as for the Mega.
- Size about 45 x 18 mm; the node fits beside the turnout.

### 2.3 Where they differ

| Item | Mega | Nano + I2C |
|---|---|---|
| Turnouts per board | 1 to 4 without expanders | 1, or a pair with one MCP23017 and two PCA9685 |
| Expanders needed | PCA9685 for lamps only | MCP23017 and PCA9685 on every node |
| Failure scope | All turnouts on the board | One turnout, or one pair |
| Layer 5 (two confirmations from two controllers) | Lost for any pair on one board | Kept for single nodes; lost for a shared pair, as for the Mega |
| Supply | 6.5 to 12 V, more draw | 5 V from the node regulator |
| Size | Large | Small |
| Cost per turnout, low | $126.05 single, $83.92 pair, $62.85 at 4 | $94.15 single, $67.97 pair |
| RS-485 (if Q-044 chose it) | Serial1 | Not on a classic Nano; a Nano Every has Serial1 |
| Firmware | Same code, pin map differs | Same code, plus MCP23017 driver |

Advice: part B's Nano plus I2C per turnout, extended to short siding pairs only because the owner's item 2 asks for it (part B advised one controller per turnout to keep layer 5's independence; see open point 11); Mega for a ladder or yard throat of three or more turnouts and for hut 0. The safety design (section 4) is the same on both boards.

## 3. Signal lights (D-320)

- The block lights next to a turnout (lights 2 to 5 of `docs/block-lights.md`) and the turnout's signal heads run on that turnout's controller through one PCA9685. Light 1 stays on the BD20.
- Aspects come from EX-RAIL on the CSB1 as DCC signal packets. The EX-RAIL command reference lists `DCC_SIGNAL( id, addr, sub_addr )` and `DCCX_SIGNAL( Address, redAspect, amberAspect, greenAspect )` (https://dcc-ex.com/exrail/exrail-command-reference.html, read 2026-12-20). The firmware version that will run on the replacement CSB1 is not yet fixed, so D-320's open check stands (H3).
- The controller forces red, regardless of the received aspect, when: its turnout is not lined for that head's route (sensed position, layer 1); no fresh aspect has arrived within the repeat period; its own IR reads FOULED or UNKNOWN for heads that lead over the points; the district-live flag for its district is false (section 5). This is the Atlas ICM's function, done as a local override that can only lower an aspect.
- Lamp count per turnout, using Atlas's single-turnout arrangement (facing-point two-head mast, one head on each trailing route): 4 heads. At three lamps per head that is 12 lamps; with the 4 block lights, 16, which is one full PCA9685. A pair needs two PCA9685. If heads use single searchlight-style LEDs, the count falls.
- Power-up: PCA9685 outputs off (output enable pulled high), all dark, then red until a fresh aspect arrives (D-320). Dark is read as stop.

## 4. Recommended design per turnout type

### 4.1 Common to every type

- Command path: EX-RAIL > CSB1 > DCC accessory packet > node opto > NmraDcc > checks > servo (D-001, D-228).
- Checks before a throw: IR CLEAR for the settle time (unknown = fouled, D-204); turnout not locked by a route the node has been told is set (from the aspect it has: a non-red aspect over the points means the route is in use); keep-alive running.
- Servo power and lamp output enable both pass through the keep-alive circuit (layer 4).
- Frog: two relays per turnout. The route relay (SPDT) selects the rail polarity for closed or thrown, set from the sensed position. The frog-enable relay (SPST, normally open) connects the frog only while the node sees a proven position and the keep-alive runs. Its coil is fed from the keep-alive output, so a dead node leaves the frog dead. An Electrofrog with a dead frog stalls a short loco briefly; it does not short. This replaces BD-FLOW's timed relay and meets D-328. Relay contacts must be rated for the district's short-circuit current until the CSB1 trips; the Omron G5V-1 in the repo is rated 1 A against a 5 A district (`review/q033-open-facts-2026-12-19.md` note 4), so a larger contact rating is needed (open point 6).
- Frog feed: taken from the turnout's own block feeders on the track side of its BD20 (BD-FLOW, PR #147), so a loco on the frog is detected. The turnout, its frog, its guard rails and its frog feed are inside one block and one district; district gaps sit beyond the frog rail ends (part B section 4).
- Reports on CAN: position state, IR state, refusals, heartbeat, district-live as seen on the node's own rail tap.

### 4.2 Fail-safe layers (q033-failsafe, D-329)

| Layer | Hardware | Node firmware | CSB1 and Pi side |
|---|---|---|---|
| 1 Lined = sensed, fresh, positive | Two throwbar contacts with presence path | State machine CLOSED / THROWN / MOVING / UNKNOWN / FAULT; repeat lined at a fixed rate; move timeout | Pi latch expires on a missed repeat (`</ UNLATCH id>`), route not granted without it (D-249). CSB1-side refusal path still open (#121 Q3) |
| 2 Uncommanded movement | Same contacts | Edge on a contact with no throw in progress = UNKNOWN, report at once, force red, drop frog-enable | Pi clears lined at once |
| 3 Heartbeat and watchdog | CAN transceiver; AVR hardware watchdog | Heartbeat every period; watchdog fed only from the main loop after every I2C and CAN check passes; after a reset: nothing moves, lamps dark then red, boot lock | Pi marks a silent node's turnout UNKNOWN and its signals at stop |
| 4 Dead controller cannot drive | Keep-alive: retriggerable monostable or charge pump on one pin, driving a MOSFET in the servo supply, the PCA9685 OE line and the frog-enable relay coil. Parts not priced (open point 7) | Pulse only from the main loop, only while healthy | None |
| 5 Pairs need both confirmations | Two contact sets, one per turnout, even on a shared pair controller | Report each turnout separately; never report a pair as one | EX-RAIL route needs both lined; for a shared controller the independence is lost and both fail together (stop) |
| 6 Signals default to stop | PCA9685 OE pull-up | Red without a fresh aspect, without lined, with IR not clear, or with district-live false | EX-RAIL sends aspects as DCC signal packets |
| 7 CSB1 only authority | No path from node to motion | Node can refuse or stop a lamp; never throws on its own | Block occupancy from BD20 on the CSB1 side |
| 8 Bench tests | Bench rig, no track power | Test hooks | Add: trip a district with a train on it and a turnout moving (part B); pull the district-live wire; hold the node in reset; unplug each contact; block the IR |

### 4.3 Plain turnout (single, for example a spur)

One NODE-TC (Nano + MCP23017 + PCA9685). Heads: facing-point two-head mast, trailing single heads as the track needs. All layers as in 4.2. Low cost $94.15 CAD.

### 4.4 Siding pair (short passing siding, both ends)

Owner's item 2: one controller for both turnouts. One Nano with one MCP23017 and two PCA9685, or one Mega.
- Each turnout keeps its own contacts, IR, servo, frog relays and keep-alive output; one keep-alive circuit may serve both because a dead controller must stop both anyway.
- EX-RAIL routes set both ends together, as ROUTE 11 to 14 do on the test oval. A route is granted only with both lined, fresh.
- If the siding is long enough that its two turnouts are far apart, lead lengths decide: use two single nodes. Where "short" ends is a lead-length question for the owner (open point 3).
- Both turnouts and the siding sit in one district.
- Cost: $135.93 CAD low, $67.97 CAD per turnout.

### 4.5 Ladder (yard throat, three or more turnouts in series)

Not in the owner's count, covered as asked. One Mega per ladder, or one Nano per turnout. The route through a ladder is a chain: EX-RAIL grants it only with every turnout in the chain lined. A trailing-point move through a ladder needs every turnout on the path proven, not only the one being thrown. With one Mega per ladder, a failure stops the whole throat. Keep the ladder within one district. Cost with a Mega for 4 turnouts: $251.39 CAD low.

### 4.6 Wye coordinated with BD-FLOW's frogs

Reading taken: three turnouts forming a wye (A at the junction on the main, B and C at the two leg ends meeting the tail), which with 4 pairs makes 11.

- A wye reverses a train, so one section must be a reversing section fed through an auto-reverser (`docs/full-size-layout.md` lines 71 to 72; `occupancy.toml` supports `reversing_sections`). Recommended: make the tail track the reversing section, gapped in both rails beyond the frog rail ends of the tail turnout, and long enough for the longest train that will use it. All three turnouts and their frogs then stay in the normal section, and each frog relay is fed from that section's feeders.
- Do not put a frog in the reversing section unless its feed comes from the auto-reverser output; an auto-reverser flips the section, and a frog fed from outside it would short at the flip.
- The auto-reverser model is not chosen. DCC-EX's current TrackManager reference lists MAIN, PROG, OFF, DC and DCX only (https://dcc-ex.com/mkdocs-test/reference/trackmanager/trackmanager/, dated 2026-08-02, read 2026-12-20); the booster page names BOOST_AUTO (part B). Whether a CSB1 output can act as the auto-reverser for the tail is open (open point 4). A commercial auto-reverser is the fallback; not priced.
- BD20 for the tail: on the auto-reverser output, so it reads current in either polarity.
- One controller per wye turnout (three Nano nodes), because the three turnouts are far apart and the wye's routes are independent: a train on leg B to C uses B and C, not A. Routes: main via A to leg B or C; B to C through the tail with the auto-reverser. EX-RAIL grants a route through the tail only with both B and C lined and the tail clear.
- The whole wye, the tail and its auto-reverser in one district.
- Cost: 3 x $94.15 = $282.45 CAD low, plus the auto-reverser.
- If the owner means a single Y turnout (one symmetrical turnout): it is a plain turnout (4.3) with no reversing section, and the count becomes 4 pairs + 1 Y + 2 others.

## 5. SAFETY: district power lost means all its blocks are occupied

### 5.1 The hazard

A BD20 senses current. When a district loses power, through a trip, a supply failure or a cut feeder bus, every BD20 in it reads CLEAR with trains standing there (part B section 4). D-001 says unknown counts as occupied, so a dead district must make its blocks occupied. This applies to command-station districts (CSB1 outputs A and B, and C and D if the 8874 board is stacked) and to booster districts.

### 5.2 What the command station knows today

- Its own outputs: TrackManager monitors overloads per track, and EX-RAIL has `ONOVERLOAD( track )` and `AFTEROVERLOAD( track )` (EX-RAIL command reference, read 2026-12-20). The CSB1 can react to its own trips. Whether one output trips alone is still a bench check (part B open point 2).
- A booster's outputs: nothing. RailSync is a signal into the booster, with no return path (part B). Whether `ONOVERLOAD` fires on a CSB1 running as a booster is not documented (unverified).
- A failed supply or a cut bus: not visible to any overload handler.

The command station therefore must assume a booster district may be dead whenever it lacks a live signal from it. The rule: a district counts as live only on positive, fresh proof. No proof = dead = every block in it occupied, every signal into it at stop, every turnout in it not lined.

### 5.3 Options

| Option | How | Sees | Misses | Cost |
|---|---|---|---|---|
| 1 DCC-presence detector per district (recommended) | An optocoupler across the district rails at the far end of the district bus, as the node's DCC input (6N137 with 1N4148 and a series resistor); its output is high only while DCC is present. Read by the CSB1 on an MCP23017 on its I2C (Qwiic J105 or header J106, 3.3 V, `hardware/parts/ex-csb1.toml` line 23) as an EX-RAIL sensor | Any loss: trip, supply, feeder cut, booster firmware stop | Nothing on the district bus; it does not prove each block's feeder | $1.68 to $3.92 CAD per district for the opto (repo prices) plus one $2.71 CAD MCP23017 for up to 16 districts; cable to the CSB1 |
| 2 Trip line from the booster | Booster EX-RAIL keeps an output active while its outputs are powered (`ONOVERLOAD`, `AFTEROVERLOAD` from the EX-RAIL command reference; `ONRAILSYNCON` from the DCC-EX booster page via part B, not found in the command reference list read in the check); the line drives an opto into the CSB1 input. Active = live, so a broken wire reads dead | Booster trip, booster reset or crash | Supply loss downstream, cut bus; depends on booster firmware behaviour not yet verified | One opto and wire per booster |
| 3 Current sensing on the district feed | A current sensor on the booster output | Load current | Cannot tell a tripped district from an empty one; zero current is normal with no trains | Not recommended as primary |
| 4 RailSync accessory bus | Part B's idea: the CSB1's output A drives a DCC bus with no track, wired to every node's DCC input and to every booster's RailSync input | Keeps commands and aspects reaching nodes when a track district trips, so nodes keep control of their signals | Takes one CSB1 output off track duty; with one CSB1 only B is left for track (one district); a short on the bus stops every node and booster (safe direction, all red) | One output and a bus cable; current limiting per node drop |

Recommendation: option 1 on every district, with option 4 when a booster is added. When the nodes no longer take DCC from their own rails (option 4), each node keeps a second opto on its own rails as a district-live input, reports it on CAN, and forces its signals red when it goes false. That gives two independent detections of a dead district: the CSB1's (option 1, works with the Pi offline) and the node's (via CAN to the Pi). Option 2 is a cheap addition, not a replacement.

### 5.4 Where the rule is enforced

- EX-RAIL on the CSB1: every route and every block-entry check includes `IF(district_live)`; on the sensor going false, the handler stops trains in and towards that district. EX-RAIL must stay safe with the Pi offline (`CLAUDE.md` line 15). Sensor vpin numbering on the CSB1's MCP23017 is to be set; EX-RAIL's default HAL devices may already claim addresses (`HAL_IGNORE_DEFAULTS` exists in the reference).
- Pi: `occupancy.py` maps every block of a dead district to occupied; the Link Monitor shows the district dead.
- Node: forces red on district-live false.
- Each turnout and its frog inside one district (part B point 1), so a district loss never leaves half a turnout powered.
- Bench test (layer 8): trip each district type (CSB1 output, booster output) with a train standing in it and a turnout moving; pull the presence wire; kill the booster supply. Check: blocks occupied on the CSB1 and the Pi, signals red, turnouts not lined.

## 6. IR foul check (G-turnout-clearance)

`G-turnout-clearance` (`family/G-turnout-clearance.md`, assigned to joe-braun-FLOW on 2026-12-21 00:32 UTC per `bassam/log.md` line 134) owns the IR foul sensor: type, model, placement, states (CLEAR, FOULED, UNKNOWN), settle time, car-gap rule, boot state, wiring so a broken wire never reads CLEAR, the Pi mapping onto `[[foul_ir]]`, and the bench procedure. The dashboard card was not read; this note uses the task file only. Nothing here chooses the sensor.

Where the IR check enters the interlock:

1. At the node, before any throw: IR CLEAR for the settle time, else refuse and report `TOREFUSED`. Unknown = fouled (D-204). This covers EX-RAIL, throttle and raw `<a>` paths because the check sits next to the servo.
2. During a move: if the IR turns FOULED or UNKNOWN mid-move, the behaviour (stop, complete, reverse) is G-turnout-clearance's open question (#121 Q4). This note requires only that the turnout reports UNKNOWN until both contacts settle and the signals stay red.
3. In the signal override (section 3): IR not clear forces red on heads leading over the points.
4. In route release: the route over a turnout is released only when the tail is clear (PR #121 section 6, car-gap rule), which G-turnout-clearance defines.
5. Hardware: one IR input pair per turnout on the node (part B pin table, 2 pins), or on the MCP23017 for the second turnout of a pair.

The IR check proves the points are clear of cars. It does not prove the points moved; that is the throwbar contacts (section 1.3). Both are needed.

## 7. Build vs buy

### 7.1 Prices used (CAD, read on the dates shown)

| Item | Price | Source |
|---|---|---|
| Atlas 70000047 ICM | $37.99 | OVR Trains, 2026-12-20, 11 in stock |
| Atlas 70000046 USCB | $29.99 (unverified) | OVR Trains, 2026-12-20 (search summary), out of stock; page refused the check (HTTP 403) |
| Nano class | $13.14 low, $19.95 typical | `review/q033-open-facts-2026-12-19.md` |
| KS0002 Mega + KS0006 shield | $47.75 | Part B, USD at 1.4426 (BoC 2026-12-18) |
| MCP2515 + crystal | $4.86 | q033-open-facts |
| Isolated CAN transceiver | $9.34 low, $16.80 typical (both TI parts 0 in stock on 2026-12-19) | q033-open-facts |
| DCC opto input | $1.68 low, $3.92 typical | q033-open-facts |
| Regulator | $5.99 low, $8.52 typical | q033-open-facts |
| Terminals, board, passives | $14.65 low, $21.95 typical | q033-open-facts |
| MCP23017-E/SP | $2.71 | DigiKey.ca, 2026-12-20 |
| PCA9685 board (Adafruit 815) | $22.45 | PiShop via q033-open-facts |
| Per turnout: servo, IR, 2 contacts, 2 relays | $19.33 low, $25.33 typical | q033-open-facts (servo, IR, contacts, relay at $4.15 each) |

Not priced: keep-alive parts, relay drivers, relays with an adequate contact rating, signal heads and LEDs, the auto-reverser, the 12 V accessory supply, cables, mounting, CAN gateway.

### 7.2 Costs

| Configuration | Low | Typical |
|---|---|---|
| Nano node, one turnout (fixed $74.82 low, $101.16 typical, plus one turnout) | $94.15 | $126.49 |
| Nano pair controller (fixed + 2 turnouts + second PCA9685) | $135.93 ($67.97 per turnout) | $174.27 ($87.14 per turnout) |
| Mega node, one turnout (fixed $106.72 low) | $126.05 | not computed |
| Mega pair | $167.83 ($83.92 per turnout) | not computed |
| Mega hut, 4 turnouts, 4 PCA9685 | $251.39 ($62.85 per turnout) | not computed |
| Owner's 11: 4 Nano pairs + 3 Nano wye nodes | $826.17 | $1,076.55 |
| Owner's 11: 4 Mega pairs + 1 Mega for the wye (3 PCA9685) | $880.93 | not computed |
| Expansion to 6 pairs: 2 more Nano pairs | $271.86 | $348.54 |
| District-live detection, per district | $1.68 to $3.92 plus a shared $2.71 MCP23017 | |
| Atlas, 11 turnouts: 11 ICM + 44 USCB | $1,737.45 (USCB price unverified) | Plus cables, signals, and all turnout drive, IR, position and DCC hardware, which Atlas does not include |

Build is cheaper and is the only option that meets D-204, D-320 and D-329. Buying the Atlas boards adds a second signal authority and leaves every KITT safety rule still to be built.

### 7.3 What to buy now

Nothing. D-330 gates turnout-controller development on the owner's approval of the fail-safe design. Part B's optional bench boards (2 KS0002 and 2 KS0006, $95.50 CAD) cover a Mega bench test; for the Nano path, 2 Nano-class boards, 2 MCP23017 and 2 PCA9685 would be the bench set ($76.60 CAD low: 2 x $13.14 + 2 x $2.71 + 2 x $22.45), when the gate opens.

## Open points for the owner

1. Track plan: confirm 11 turnouts as 4 interlocked pairs plus a three-turnout wye, or 4 pairs, one Y turnout and two others. `main` shows only the test oval (4 turnouts, 2 pairs, no wye).
2. Approve the frog change from BD-FLOW's timed relay to a route relay set from the sensed position plus a frog-enable relay fed by the keep-alive (dead frog when the node is dead). This affects BD-FLOW's PR #147. Also confirm the turnout model: SL-E88 (owner's list) or SL-E89 (PR #147).
3. Where a siding stops being "short" enough for one controller: set a lead-length limit (servo, IR and contact leads) or a distance between the two turnouts.
4. Auto-reverser for the wye tail: a CSB1 output (BOOST_AUTO named only on the booster page, unverified) or a commercial unit. Not priced.
5. District-live detection: approve option 1 (DCC-presence detector per district, read by the CSB1 on an MCP23017) as the SAFETY rule's means, and option 4 (RailSync accessory bus) when a booster is added. Option 4 with a single CSB1 leaves one track district; this ties to Q-110 (how many CSB1).
6. Frog relay contact rating against a 5 A district short; the repo's G5V-1 is rated 1 A.
7. Keep-alive circuit part selection and price (monostable or charge pump, MOSFET), for both boards.
8. Bench checks before any build: watchdog reset on the actual Mega and Nano bootloaders; Nano RAM with NmraDcc, CAN and two I2C drivers; whether `ONOVERLOAD` fires on a booster CSB1; whether one CSB1 output trips alone; `DCC_SIGNAL` or `DCCX_SIGNAL` in the replacement CSB1's firmware version (D-320, H3).
9. Mega or Nano: the owner's choice remains open. Advice: Nano plus I2C for singles and pairs, Mega for ladders and hut 0.
10. Mid-move foul behaviour and the IR model stay with G-turnout-clearance (joe-braun-FLOW).
11. Shared pair controller against D-329 layer 5: the q033 note asks for both confirmations on a pair; one controller still reports two separate contact sets, but part B notes the two confirmations are then no longer from independent controllers. Confirm that the owner's item 2 (one Nano for a short siding pair) accepts this, before a pair controller is designed.

## Adversarial check (2026-12-21)

Checked:

1. Atlas 70000047 against the Atlas manual (download.atlasrr.com/pdf/ICMSignalManual.pdf, 16 pages, 2021, text extracted) and the OVR Trains page. Confirmed: signal-aspect purpose and the quoted wording (p. 2), "not a stand-alone product" (p. 3), 6 to 22 V AC or DC on TS1 (p. 5), three TS3 modes (pp. 7 and 8), jacks (p. 6), example with 4 USCB and block detection entering the USCBs (p. 13). Nothing in the manual drives the turnout, refuses a throw, takes IR, or mentions DCC; no statement on loss of power. OVR Trains: $37.99 CAD, 11 in stock, re-read 2026-12-21.
2. EX-RAIL command reference (dcc-ex.com, re-read 2026-12-21): `ONOVERLOAD( track )` and `AFTEROVERLOAD( track )` exist, per track, for an overload occurring and clearing. `DCC_SIGNAL`, `DCCX_SIGNAL` and `HAL_IGNORE_DEFAULTS` (disables the default MCP23017 and PCA9685 HAL devices) exist. CSB1 I2C on Qwiic J105 and J106 at 3.3 V confirmed at `hardware/parts/ex-csb1.toml` line 23.
3. District rule: positive, fresh proof as the only proof of a live district; current sensing cannot tell a tripped district from an empty one (zero current is the normal empty reading). Consistent with part B section 4 points 3 and 4.
4. Fail-safe table: all 8 layers of `review/q033-failsafe-2026-12-20.md` are mapped; D-204's IR rule (unknown = fouled, before any throw) is kept at the node. The frog-enable relay and the district-live override add to the layers; nothing removes one.
5. Layout on `origin/main`: only `kitt/layouts/oval-4x8`, four `VIRTUAL_TURNOUT`s (lines 35 to 38), ROUTE 11 to 14, wyes mentioned only as supported in `occupancy.toml`. The 11 turnouts, 4 pairs and wye are the owner's list (`handoff/owner-work-list-2026-12-20.md` line 56). Confirmed.
6. Cost arithmetic: every total in 7.2, the $157.95 CAD single-turnout Atlas set and the $76.60 and $95.50 CAD bench sets recomputed; all correct. Rate 1.4426 CAD per USD, Bank of Canada FXUSDCAD 2026-12-18, matches part B.
7. Part B consistency on boards and districts.

Changed:

1. The "reads the command, not the points" claim now says it is read from Atlas's wiring diagram (Figure 2), not stated by Atlas.
2. USCB $29.99 CAD and the Atlas totals that use it marked unverified (OVR Trains page returned HTTP 403).
3. `ONRAILSYNCON` attributed to the booster page via part B; it was not in the command reference list read.
4. Board advice: part B advised a Nano per turnout; the pair controller is now stated as the owner's item 2, not as part B's advice. Open point 11 added for the owner to accept the loss of controller independence on a shared pair under D-329 layer 5.

Still unconfirmed: USCB price and stock; Atlas interconnect cable count; whether `ONOVERLOAD` fires on a booster CSB1; whether `ONRAILSYNCON` exists in the firmware that will run; Mega and Nano watchdog bootloader behaviour; repo-sourced part prices from `review/q033-open-facts-2026-12-19.md` (not re-read); BD-FLOW PR #147 frog relay description (not re-read).

## Owner follow-up sections (Q-110 reply, 2026-12-21; checked separately on 2026-12-21)

# Part A: answers to the owner's follow-up (Q-110 reply, 2026-12-21 01:16 UTC)

Owner's words: "explain the nano on I2C. are we considering the turnouts and frog component, signal lights, block detection lights, and the street lamp lights. will some turnouts close together be able to power two turnouts. what does interlocking look like?"

Short answers: yes, all five loads are counted below, and one Nano node runs them for one turnout or for two close turnouts. Power and lamp figures are estimates, not measurements. Prices and parts follow `part-a-interlock.md`. Research only; nothing is bought, flashed or powered (D-215).

## 1. The Nano on I2C, explained

A Nano has 18 usable pins after the two serial pins. One turnout with CAN, DCC input, servo, IR and the safety circuits uses most of them, and the lamps alone need more. I2C solves this with two wires.

- **I2C** is a two-wire bus on the Nano's A4 (SDA, data) and A5 (SCL, clock), plus 5 V and ground. Several small chips share those two wires. Each chip has an address, and the Nano talks to one address at a time. The bus stays on the node's own board, a few centimetres long.
- **MCP23017** (Microchip, $2.71 CAD at DigiKey.ca, read 2026-12-20): 16 extra digital pins, each set as an input or an output, about 25 mA per pin. Address 0x20 to 0x27, set by three address pins, so up to 8 on one bus. It can raise an interrupt line to the Nano when an input changes, so a moved point contact is seen at once. Used here for the point contacts, the frog relays and the street lamp switch.
- **PCA9685** (Adafruit 815 board, $22.45 CAD at PiShop, from the repo): 16 PWM channels. Each channel can dim an LED (sinks up to 25 mA) or drive a servo. Address 0x40 up to 0x7F, set by six address pins; avoid 0x70, which is the chip's all-call address by default. An output-enable (OE) pin turns every channel off at once; the node uses it as the safety cut for lamps. Used here for the signal heads and the block detection lights.
- D-328 already names the MCP23017 for frog relays and D-320 already names one PCA9685 per controller for lamps. "Expanding the Nano" adds no new part type. Two points are not yet approved: a pair node needs a second PCA9685, which D-320's rule of one PCA9685 per controller does not cover, and D-330's gate requires the owner to approve the fail-safe design before further turnout-controller development.

Nano pins in the recommended node (pair node shown; a single-turnout node leaves the "B" pins unused):

| Nano pin | Job |
|---|---|
| D0, D1 | Serial, left free for programming |
| D2 | DCC input from the optocoupler (interrupt), for throws and signal aspects |
| D3 | CAN controller interrupt |
| D4 | MCP23017 interrupt (a point contact changed) |
| D5 | IR foul receiver, turnout A |
| D6 | Keep-alive pulse (stops when the program stops; cuts servo power, lamps and frogs) |
| D7 | PCA9685 output enable (lamps off when high) |
| D8 | Servo, turnout B |
| D9 | Servo, turnout A |
| D10 to D13 | SPI to the CAN controller (chip select, data out, data in, clock) |
| A0 | District-live input (DCC present on this turnout's rails) |
| A1 | IR foul receiver, turnout B |
| A2 | IR emitters on and off (lets the node test that a blocked beam reads blocked) |
| A3 | Spare |
| A4, A5 | I2C to the MCP23017 and the PCA9685 boards |
| A6, A7 | Analog only; spare |

Single-turnout node: 15 pins used, 3 spare. Pair node: 17 used, 1 spare. The servos stay on Nano pins, not the PCA9685, because servos need 50 Hz and LEDs dimmed at 50 Hz can flicker visibly.

## 2. What one node drives

Assumptions (layout facts not on `main`; see open points):

1. Signal heads at each turnout: 4 heads of 3 lamps (a two-head mast at the facing points and one head on each trailing route, as in Atlas's single-turnout example), so 12 lamps per turnout.
2. Block detection lights: lights 2 to 5 of `docs/block-lights.md`, 4 per turnout, on the turnout's controller (D-320); light 1 stays on the BD20.
3. Street lamps: 3 warm-white lamps per hut, switched together. D-243 and D-250 allow street lamps on any hut and give every controller its own hut. The count of 3 is from Mom's 2026-12-13 dashboard note (`history/mom-dashboard-2026-12-13.md` line 119), not an owner decision. On or off only, so they use one MCP23017 pin and a transistor, not PCA9685 channels.
4. Each LED lamp draws 10 mA; each street lamp 20 mA; each frog relay coil 70 mA (top of part B's 30 to 70 mA range); a micro servo up to 0.7 A at stall; one IR foul pair 0.05 A; the Nano, CAN controller, transceiver, DCC opto and expander chips together 0.20 A. All estimates; none measured.

### Single turnout

| Load | Nano pins | MCP23017 pins | PCA9685 channels | 5 V current (worst) | Servo supply |
|---|---|---|---|---|---|
| Servo | 1 (D9) | | | | 0.7 A stall |
| Point contacts (closed, thrown, presence) | | 3 inputs | | negligible | |
| Frog relays (route relay, frog-enable relay) | | 2 outputs, through a transistor each | | 0.14 A | |
| IR foul sensor | 2 (receiver, emitter switch) | | | 0.05 A | |
| Signal heads, 4 x 3 lamps | | | 12 | 0.12 A | |
| Block detection lights, 4 | | | 4 | 0.04 A | |
| Street lamps, 3 | | 1 output, through a transistor | | 0.06 A | |
| Board, CAN (5), DCC input, MCP23017 interrupt, district-live input, keep-alive, PCA9685 output enable, I2C (2) | 12 | | | 0.20 A | |
| **Total** | **15 of 18** | **6 of 16** | **16 of 16 (one PCA9685)** | **0.61 A** | **0.7 A, size 1 A** |

### Pair (two close turnouts on one node)

| Item | Count |
|---|---|
| Nano pins | 17 of 18 (adds servo B and IR B receiver) |
| MCP23017 pins | 11 of 16 (6 per turnout less the shared street lamp output: 3 + 3 contacts, 2 + 2 relays, 1 lamp group) |
| PCA9685 channels | 32 on two boards, addresses 0x40 and 0x41 (12 signal lamps + 4 block lights per turnout) |
| 5 V current, worst | 0.20 A board + 0.10 A two IR + 0.24 A signal lamps + 0.08 A block lights + 0.28 A four relays + 0.06 A street lamps = 0.96 A |
| Servo supply | 1.4 A if both servos stall together; the firmware moves one servo at a time, but a firmware fault could drive both, so size 1.5 A (estimate) |

Supply: two regulators per node from the 12 V accessory bus, one for 5 V logic and lamps (the 1.5 A part in the repo, Murata OKI-78SR-5/1.5, $8.52 CAD) and one for the servos, switched by the keep-alive. At the 12 V bus a pair node draws roughly 1.2 A at peak (estimate, about 90% regulator efficiency). Worst case "all lamps lit" does not occur in service: a head shows one lamp at a time, so normal signal lamp current is about a third of the figure above (0.04 A single, 0.08 A pair). Block lights and street lamps can all be lit at once, so their figures stand.

If the real layout has more heads or lamps than assumed, the fix is one more PCA9685 ($22.45 CAD) per 16 lamps, or two-lamp heads where CROR allows.

## 3. Two close turnouts on one node

Yes, two close turnouts can share one node. The owner allowed this for short sidings (work list item 2), and Ron's earlier Q-033 answer said "a crossover pair may share one controller after a bench test" (`handoff/ron.md` line 27, recording `elaborations/Q-033`, 2026-12-20 06:45). Pins and channels are in section 2: 17 Nano pins, 11 MCP23017 pins, two PCA9685.

How D-329 layer 5 ("a route through a pair needs both confirmations") applies:

1. Each turnout keeps its own point contacts, IR sensor, servo, frog relays and its own lined report. The node never reports "pair lined" as one message.
2. EX-RAIL grants a route through the pair only with both turnouts lined, sensed and fresh.
3. What is lost: with two controllers, one controller failing leaves the other turnout's report independent. With one controller, a failure takes both turnouts down together. That direction is safe: both go UNKNOWN, all their signals go to stop and the frogs go dead (keep-alive). The remaining risk is a controller that runs but reports wrongly for both turnouts at once; the separate contacts per turnout and the bench test below are the guard against it.
4. Frogs: each frog-enable relay follows its own turnout's contacts, so a half-set pair cannot feed a frog from the wrong rail (D-328).

The bench test before a pair node is used: hold the node in reset; unplug each contact of each turnout in turn; jam one servo so it cannot reach its end; block each IR beam; stop the keep-alive. In every case the route must be refused, both turnouts shown not lined, signals red and frogs dead.

Limit: "close" should be set as a lead length (servo, IR and contact leads from the node hut to the farther turnout). Turnouts farther apart get one node each (open point 3).

## 4. What interlocking looks like

Who decides what:

- **Command station (CSB1, EX-RAIL):** the only authority (D-001). It has the route logic, sends throws and aspects as DCC packets, and grants or refuses a route.
- **Node (one per turnout or per close pair):** moves the points only on a DCC command, refuses a throw when the IR is not clear, reports the sensed position, and forces its signals to stop. It never starts a train or sets a route.
- **BD20 detectors:** block occupancy, on the command station side.
- **Pi:** supervises; keeps the lined latch with expiry (D-249); never moves anything.

Sequence for one route through a turnout:

```
1. Route requested (EX-RAIL automation, a throttle, or the Pi asking the CSB1)
        |
2. CSB1 checks: blocks on the route clear (BD20), every district on the route live,
   no other route set over these turnouts
        |  any check fails -> route refused, signals stay at stop
        v
3. CSB1 sends the throw as a DCC accessory packet
        |
4. Node checks its IR foul sensor (G-turnout-clearance): CLEAR for the settle time?
   And no non-red aspect it shows leads over these points (route in use, part A 4.1)?
        |  FOULED, UNKNOWN or route in use -> throw refused, report TOREFUSED, signals stay at stop
        v
5. Node moves the servo; points travel
        |
6. Node reads the throwbar contacts: exactly one end made, within the time allowed?
        |  neither, both, or late -> UNKNOWN, report, signals stay at stop, frog dead
        v
7. Node sets the frog from the sensed position, then reports "lined" and repeats it
        |
8. The Pi sets the turnout's latch on the CSB1 (</ LATCH id>) and clears it when a repeat
   is missed (</ UNLATCH id>, D-249); EX-RAIL counts the turnout lined only while the latch is set
        |
9. With every turnout on the route latched (both turnouts of a pair, D-329 layer 5) and the
   blocks still clear, the CSB1 sends the proceed aspect as a DCC signal packet (D-320)
        |  any turnout not latched -> no proceed aspect, signals stay at stop
        |
10. Node shows the aspect only if: its points are lined for that head, the aspect is fresh,
    its IR is clear, and its district is live. Otherwise red.
        |
11. Train moves under the signal. The route is released when the train's tail is clear
    (BD20 and IR, car-gap rule in G-turnout-clearance).
```

At any time, without waiting for a request:

- Points move without a command, a contact wire breaks, or a lined report stops arriving: the turnout becomes UNKNOWN and its signals go to stop.
- The node hangs: the keep-alive stops, servo power and every lamp go off and the frog goes dead. A dark signal is read as stop.
- A district loses power (a trip, a supply failure or a cut bus): every block in it counts as occupied, its signals go to stop and its turnouts are not lined. The CSB1 learns this from the district-live detector (`part-a-interlock.md` section 5), because the BD20s in a dead district read clear.
- After any power-up: nothing moves, lamps start dark then red, and each turnout starts from its sensed position.

Still open: the DCC path gives EX-RAIL no direct report of a node's refusal. The Pi's latch is the first build; a CSB1-side bridge (LCC or CBUS) is the later upgrade (`review/q033-failsafe-2026-12-20.md`, #121 Q3).

## Open points for the owner

1. Signal heads per turnout: 4 heads of 3 lamps is assumed. Confirm from the full-layout plan and the CROR scope (PR #129, Q-055).
2. Street lamps per hut: 3 is assumed from Mom's note, not a decision. Confirm the count, and whether the sun-time switching (D-243) reaches the node from the Pi over CAN or from EX-RAIL as a DCC accessory packet.
3. The lead length or distance that makes two turnouts "close" enough for one node.
4. Measured servo, relay and lamp currents on the bench, to replace the estimates in section 2.
5. A pair node uses two PCA9685; D-320's design rule names one per controller. Confirm two are acceptable on a pair node.
6. Accepting a shared pair controller against D-329 layer 5 (part A open point 11), and approving the NODE-TC fail-safe design for the D-330 gate, both stand as before.

### Check of the owner sections (2026-12-21)

Checked separately against part A's pin table (part B section 7), part A's fail-safe table (4.2) and D-320, D-329 and D-330 on `origin/coordination`.

- Pins: 15 of 18 Nano pins (single) and 17 of 18 (pair), 6 and 11 MCP23017 pins, 16 and 32 PCA9685 channels all recount correctly from the pin list and the loads. The "board" row label now names all 12 pins it counts (it left out the MCP23017 interrupt and the PCA9685 output enable). Part A 2.2 put the pair's second servo on PCA9685 channel 15; these sections put it on D8, with the reason given, and the counts follow the D8 layout.
- Current: 0.61 A and 0.96 A recompute correctly. The 0.05 A IR and 0.20 A board figures were used without being stated; they are now listed as estimates in assumption 4. The pair servo supply is now sized at 1.5 A, since a firmware fault could stall both servos. The "a third of the figure" note now applies to signal lamps only.
- Sequence: matches layers 1 to 7 and D-001, D-249, D-320 and D-329. Changed: step 4 now includes the route-in-use check from part A 4.1; step 8 now states the CSB1 counts a turnout lined through the Pi's latch (D-249), which matches the "still open" note; step 9 now requires every turnout on the route, both of a pair, to be latched before a proceed aspect.
- Approval: section 1 said the node was "the design already approved in principle". Changed to state that the second PCA9685 on a pair node is outside D-320's rule and that D-330's gate still requires owner approval. Open point 5 added.
- Assumptions: the 4 three-lamp heads, 4 block lights and 3 street lamps are marked as assumptions; all current figures are marked as estimates.
