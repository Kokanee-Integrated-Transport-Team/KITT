# Turnout interlock and CSB1 booster (2026-12-21)

Research only, nothing flashed or powered (D-215). Part B (CSB1 booster, 8874 board, node boards, homemade wheelsets) is below; it was checked adversarially on 2026-12-21. Part A (turnout interlock) follows in a later commit and takes part B's node finding as its starting point.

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
