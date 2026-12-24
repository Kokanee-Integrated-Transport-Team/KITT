> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# Test oval, area B: the four turnout nodes (MEGA-NODE-TC-01 to -04)

Written 2026-12-23 (Vancouver) for D-683 and D-685. Paper check only. Nothing was bought, built, powered, edited in a repository or posted (D-215 as amended by D-451).

Scope: one Arduino Mega 2560 with sensor shield per turnout T1 to T4 (D-408, working assumption until the report, D-539), every load and signal of one node, and the four nodes together on their 12 V supplies.

Verdict in one paragraph. The node can be built so that it works, but **not from the drawing and order list as they stand**. Nine items below cannot work as decided or as listed; each has a small change, and none needs a safety decision to be reversed. Seven figures that size the power parts are not published by any maker and must be measured on the bench before the supply parts are ordered. The largest open point outside the node is that D-581 (b) cannot be met on the oval together with D-440 and D-567 (section 9, C-9).

Source keys used in the tables:

| Key | Source |
|---|---|
| DEC | %USERPROFILE%/Ron/KITT-coordination/decisions.md, by D-number |
| SR:n | %USERPROFILE%/Ron/KITT-coordination/system-review.md, line n (item J is lines 1884 to 2616; physical audit parts 1342 to 1362) |
| PS:x | %USERPROFILE%/Ron/KITT-coordination/review/part-sheets-item-j/x.toml (maker datasheets read 2026-12-22, each with its URL inside) |
| BOM, OL | review/node-tc-bom-4-turnouts-2026-12-21.md, review/test-track-order-list-2026-12-21.md |
| TASKS | handoff/stakeholder-report-tasks.md, 'Parts facts' |
| MAIN | %USERPROFILE%/Ron/KITT-main (kitt/layouts/oval-4x8/README.md, hardware/parts/nce-bd20.toml) |
| W1 | https://eu.robotshop.com/products/adeept-ad002-servo-motor-rc-robot-car-8x (read 2026-12-23) |
| W2 | https://docs.keyestudio.com/projects/KS0006/en/latest/docs/Ks0006%20Keyestudio%20MEGA%20Sensor%20Shield%20V1.html (source text read 2026-12-23) |
| W3 | Web search summary 2026-12-23 of Omron SS series sheets (for example https://docs.rs-online.com/8670/0900766b80356235.pdf); the sheet itself was not opened |
| W4 | https://learn.adafruit.com/adafruit-ds3231-precision-rtc-breakout (search summary 2026-12-23) |
| W5 | Web search summary 2026-12-23 of MG90S sheets (for example https://www.tinytronics.nl/product_files/000263_Data_Sheet_of_MG90S_Analog_Servo_Motor.pdf); secondary, not the AD002 |

"UNVERIFIED" means the figure was not read from a maker document or measured; the check needed is given.

---

## 1. Parts of one node

| # | Part | Qty per node | State (TASKS, BOM, OL) | Key figures | Source |
|---|---|---|---|---|---|
| 1 | Mega 2560 R3, Keyestudio KS0002 | 1 | not bought | 5 V logic, 20 mA per pin, 4 UARTs, VIH 0.6 VCC; board current 0.10 A is an estimate | SR:1346, SR:1978 |
| 2 | Mega sensor shield, Keyestudio KS0006 | 1 | not bought | Pass-through G-V-S headers; reset button, power LED and D13 LED; "the voltage of Analog pins (labeled V) is 5V", "the voltage of Digital pins (labeled V) is VCC" from the blue terminal, tied to 5 V by a jumper; no current limit published | W2 |
| 3 | Servo, Adeept AD002 | 1 | 8 in hand | Metal gear, 2.0 kg/cm at 4.8 V, 180 degrees, "compatible with MG90S". Maker page gives no operating range, stall, running or idle current | W1, TASKS |
| 4 | Microswitch "5 A / 250 V" | 2 | 16 in hand | Maker and model not recorded. Omron's reference for its 5 A silver-contact type is a minimum load of 160 mA at 5 VDC, against 1 mA for the gold micro-load type | TASKS, W3 |
| 5 | Frog route relay and frog-enable relay, Omron G2R-1-E DC5 | 2 | not bought | SPDT 16 A at 30 VDC; coil 5 V, 106 mA, 47 ohm; must operate 3.5 V; minimum load 100 mA at 5 VDC | SR:1358, SR:2031, PS:omron-g2r-1-e-dc5 |
| 6 | Keep-alive relay, Omron G2R-2 DC5 | 1 | not on OL (C-2) | DPDT 5 A; coil row 106 mA, 47 ohm; minimum load 10 mA at 5 VDC | PS:omron-g2r-2-dc5 |
| 7 | Servo supply switch (D-579) | 1 | not on any list (C-3) | Variant S1: second G2R-2 DC5 | this file, section 8 |
| 8 | Small-signal MOSFET 2N7000 | 8 | on OL (30 for 5 sets; 40 needed) | 200 mA continuous; RDS(on) 5.3 ohm max at VGS 4.5 V | SR:2031 |
| 9 | Keep-alive timer and undervoltage cut-off | 1 + 1 | not chosen (C-2) | Candidate: 74HC123-class retriggerable monostable plus a 4.4 V class supervisor; no datasheet read | UNVERIFIED |
| 10 | IR emitter TSAL6200 | 3 | on OL | 100 mA DC max; 20 mA planned | SR:1354 |
| 11 | IR receiver TSSP4038 | 3 | D-416 | VS 2.0 to 5.5 V; output active low with 33 kohm internal pull-up; supply current at 5 V not tabulated | PS:vishay-tssp4038 |
| 12 | Lamp driver TBD62083APG | 2 | on OL | 8 sink outputs, no supply pin, internal input pull-down, on at 2.5 V input | SR:2293, PS:toshiba-tbd62083apg |
| 13 | LEDs and resistors: 12 signal lamps, 4 block lights (lights 2 to 5) | 16 | LED part not chosen | 10 mA each planned | DEC D-396, BOM line 15 |
| 14 | PN532 V3 reader | 3 | 15 ordered (12 needed, 3 spare) | HSU default; 5 V; 0.181 A worst (NXP ITVDD max 150 mA plus typical 25 and 6 mA), 0.12 A Elechouse maximum | TASKS, SR:2005, PS:elechouse-pn532-v3 |
| 15 | DCC tap: 6N137, 1 kohm 1 W, 1N4148, 0.1 uF, 1 kohm pull-up | 1 | on no list | LED about 13 mA at 15 V track; VO open collector needs 330 ohm to 4 kohm pull-up | SR:1355, SR:1934 |
| 16 | NCE BD20 (D-587) | 2 at T1 and T2, 1 at T3 and T4 | owned units need their H6 check; count in hand not recorded here | LOGIC open collector, 10 kohm to 5 V and 0.47 uF; 8 mA sensitivity at 1 turn; V+ 5 to 12 V for LED and relay output, 150 mA | MAIN nce-bd20.toml |
| 17 | MCP2515-I/P, 8 MHz crystal, 2 x 22 pF, reset RC | 1 | on OL | VDD 2.7 to 5.5 V, 10 mA max | SR:1348, PS:mcp2515-i-p |
| 18 | ISO1042BDWR on a SOIC adapter | 1 | on OL | VCC2 4.5 to 5.5 V, 6 V absolute; 4.1 mA recessive, 73.4 mA dominant | SR:1349 |
| 19 | RECOM R1SX-0505 with 250 ohm preload | 1 | on OL | 200 mA; output specified only from 10 % load; quiescent input 40 mA max | SR:2153 |
| 20 | RJ45 x 2 on screw breakouts | 2 | Wurth part on OL does not fit perfboard (SR:2147) | S-9.7.1.1 pins 1 CAN_H, 2 CAN_L, 3 and 6 CAN_GND | SR:2147 |
| 21 | Real-time clock module (D-555) | 1 | 1 ordered from Adafruit; model not recorded | If DS3231: 0x68, VCC 2.3 to 5.5 V, 0.3 mA active; Adafruit DS3231 board has 10 kohm pull-ups to Vin and a CR1220 cell | DEC D-687, PS:ds3231-rtc-module, W4 |
| 22 | 5 V buck OKI-78SR-5/1.5-W36-C | 3 | 5 on OL, 15 needed for 5 sets (C-5) | 7 to 36 V in, 1.5 A out, current limit 2.5 / 3.5 / 5.0 A min / typ / max, no reverse protection, 2 A fast fuse recommended | PS:README correction to J-11, SR:2093 |
| 23 | Node id straps on A8 to A11 | 4 links | none | id in EEPROM checked against straps at boot | SR:2066 |

Shared by the four nodes:

| Part | Qty | State | Key figures | Source |
|---|---|---|---|---|
| MEAN WELL GST40A12-P1J | 2 (D-633) | 1 on OL | 12 V 3.34 A 40 W; hiccup at 105 to 150 %; output not connected to earth; plug 5.5 x 2.1 mm centre positive on 1 m of 16 AWG; plug current rating not printed | PS:meanwell-gst40a12-p1j, DEC D-633 |
| C13 mains cord | 2 | on no list | GST inlet is IEC C14 | SR:2237 |
| Fuse 2 A fast with holder | 4 + spares | on no list | Murata's figure per OKI input | SR:2093 |
| Cat5e patch leads, 0.3 m or longer, 2 terminators 120 ohm | 4 leads | estimate on OL | chain: terminator, T1, T2, T3, T4, gateway | SR:2287 |

---

## 2. Pin table for one node (no pin used twice)

68 usable pins: D2 to D53 and A0 to A15. D0 and D1 stay with the USB bridge for bench flashing (D-439). The shield uses no pin for a circuit of its own; it only breaks pins out, and it has an LED on D13 (W2), so D13 is left unused.

| Pin | Direction | Use | Wiring note | Source |
|---|---|---|---|---|
| D0, D1 | reserved | USB bridge, bench flashing only | never wired in the box | DEC D-439 |
| D2 (INT4) | in | MCP2515 INT | | SR:1933 |
| D3 (INT5) | in | DCC from 6N137 VO | 1 kohm pull-up to logic 5 V | SR:1934, DEC D-412 |
| D4 | out | BD20 loop-back 1 (D-378) | 330 ohm in series, wire through the BD20 hole; must toggle | SR:1935 |
| D5 | out | BD20 loop-back 2 | as D4 | SR:1935 |
| D6 | out | Servo supply gate (D-579) | 2N7000 gate, 10 kohm pull-down, drives the servo-gate relay coil | this file, C-3 |
| D7 | out | Keep-alive pulse | to the timer's edge input | SR:1937 |
| D8 | out | Frog-enable | 2N7000 gate, 10 kohm pull-down | SR:1938 |
| D9 (OC2B) | out | Servo signal | 1 kohm in series; held low whenever D6 is off | SR:1939 |
| D10 (OC2A) | out | 38 kHz carrier, Timer2 | COM2B bits left 0 so Timer2 never drives D9 | SR:1940 |
| D11, D12 | spare | | | |
| D13 | not used | shield and board LED | | W2 |
| D14 (TX3), D15 (RX3) | out, in | Reader 3, HSU | 4.7 kohm pull-up on D15 to logic 5 V | DEC D-585, SR:2117 |
| D16 (TX2), D17 (RX2) | out, in | Reader 2, HSU | 4.7 kohm pull-up on D17 | as above |
| D18 (TX1), D19 (RX1) | out, in | Reader 1, HSU | 4.7 kohm pull-up on D19; no interrupt attached to D18 or D19 | as above |
| D20 (SDA), D21 (SCL) | bus | Real-time clock, address 0x68 | the only I2C device; module VCC at 5 V | DEC D-555, PS:ds3231-rtc-module |
| D22 to D24 | spare | | D22 and D23 kept for a software I2C clock if D21 is ever needed as a second DCC input (C-9) | |
| D25, D26, D27 | out | IR beam enables 1 to 3 | one 2N7000 each, stacked on the carrier 2N7000 | DEC D-585 PQ-108 (a) |
| D28 | in | Points proven, node X | 10 kohm in series | this file, section 7 |
| D29 | in | Accessory rail readback (keep-alive readback) | 10 kohm in series | SR:1947 |
| D30 | in | Normal contact made, node A | 10 kohm in series | this file, section 7 |
| D31 | in | Normal contact not made, node B | 10 kohm in series. No longer shared with a relay gate | this file, section 7 |
| D32, D33 | in | BD20 LOGIC 1 and 2 | 10 kohm pull-up to logic 5 V, 0.47 uF | DEC D-587, MAIN nce-bd20.toml |
| D34, D35, D36 | in | TSSP4038 outputs 1 to 3 | receiver VS from logic 5 V by its own wire | SR:1952 |
| D37 to D49 | out | Lamps 1 to 13 to the TBD62083APG inputs | plain on/off; D44 to D46 are not PWM here (Timer5 is the Servo timer) | SR:1953 |
| A0, A1, A2 | out | Lamps 14 to 16 | | SR:1953 |
| A3, A4, A5 | spare | Street lamps 1 to 3 if fitted (third driver, C-7) | | DEC D-555 |
| A6, A7 | spare | | | |
| A8 to A11 | in | Node id straps | internal pull-ups, strap to 0 V | SR:1957 |
| A12 to A15 | spare | | | |
| D50, D51, D52 | bus | SPI to the MCP2515 only | also the ICSP lines used once for the brown-out fuse | SR:1954 |
| D53 | out | MCP2515 CS | 10 kohm pull-up; set as output first in setup() | SR:1955 |
| 5V pin | power in | Logic 5 V from buck 1 through a removable link | never through the shield terminal | SR:1958 |
| VIN, barrel jack | not used | | | |

Count: D2 to D10 is 9; D14 to D21 is 8; D25 to D36 is 12; D37 to D49 is 13; D50 to D53 is 4; A0 to A2 is 3; A8 to A11 is 4. 9 + 8 + 12 + 13 + 4 + 3 + 4 = **53 of 68 used, 15 spare** (D11, D12, D13, D22, D23, D24, A3 to A7, A12 to A15). With street lamps on A3 to A5: 56 used, 12 spare.

Resources used once each: Timer0 (time), Timer2 (carrier on D10), Timer5 (Servo library, UNVERIFIED: ServoTimers.h not re-read, SR:2588), external interrupts INT4 and INT5, Serial1 to Serial3, SPI, I2C. No external interrupt pin is left free: D18 to D21 are the readers' Serial1 and the clock.

Shield rule (W2, SR:2093): **jumper cap removed and the blue terminal left empty**, so every digital-side V pin is dead. Then a servo plugged into a shield header by mistake cannot move, and no logic part can be fed from a rail that is not the logic rail. Every part takes its 5 V by its own wire from the node board. Only S and G pins of the shield headers are used. Which shield header carries D14 to D21 and D50 to D53 is shown only in a picture on the maker page: UNVERIFIED until a shield is in hand.

---

## 3. Which node gets which reader and which BD20

Readers: 12 on the oval, 2 per block at the block ends (D-409, D-456), 3 per box, on HSU (D-585). Tags per D-485; which of -01 and -02 sits at which end is an inventory record, the numbers below are a proposal.

| Node | Turnout | Supply | Serial1 | Serial2 | Serial3 | BD20 on D32 | BD20 on D33 |
|---|---|---|---|---|---|---|---|
| MEGA-NODE-TC-01 | T1 north-west | PSU-A | RFID-B1-01 (west curve, T1 end) | RFID-B3-01 (north main, west end) | RFID-B4-01 (north bypass, west end) | B1 west curve | B3 north main |
| MEGA-NODE-TC-02 | T2 north-east | PSU-B | RFID-B2-01 (east curve, T2 end) | RFID-B3-02 | RFID-B4-02 | B2 east curve | B4 north bypass |
| MEGA-NODE-TC-03 | T3 south-east | PSU-B | RFID-B2-02 (east curve, T3 end) | RFID-B5-02 | RFID-B6-02 | B5 south main | none |
| MEGA-NODE-TC-04 | T4 south-west | PSU-A | RFID-B1-02 (west curve, T4 end) | RFID-B5-01 | RFID-B6-01 | B6 south bypass | none |

Checks on this table:
- 4 nodes x 3 UARTs = 12 reader ports for 12 readers. No spare port: a 13th reader on the oval is not possible without a reader node (SR:2123).
- 6 BD20s on 8 inputs. PSU-A feeds T1 and T4, PSU-B feeds T2 and T3 (D-633, pairing from SR:2398).
- T4's frog is in block B1, whose BD20 is in T1's box, and T3's frog is in B2, whose BD20 is in T2's box. Each needs its red frog feed run between boxes, about 1.1 m straight line (SR:2177). This is track wiring on relay contacts only; it joins no node 0 V.
- Reader lead length, estimate from the plan: box beside the turnout (D-456), turnout 258 mm long (retailer figure, SR:2263), main and bypass readers staggered 150 mm or more (SR:2129): about 0.3 to 0.6 m per lead. The estimated reach of 5 V HSU at 115200 with a 4.7 kohm pull-up is about 1 m (SR:2117, estimate). Reader positions are not drawn: UNVERIFIED.
- Levels: reader powered at 5 V; its 4-pin header is level shifted on the board (maker statement, PS:README point 9); reader TX is open drain at the header, so the 4.7 kohm pull-up to logic 5 V at each Mega RX is required. The 3.3 V SPI pads are not used (SR:2111).
- Baud: the Mega at 16 MHz runs "115200" at 117,647 baud, +2.1 %, inside NXP's host range by 0.06 %; fallback 38400 at +0.16 % (SR:2117). Bench check both directions on one KS0002.
- Fields alternate inside each box (D-409 (1), D-584 JQ-13 (a)); the reader rail is still sized for all three on (firmware fault case).

---

## 4. Supply budget for one node

Three 5 V rails, each from its own OKI-78SR-5/1.5 (1.5 A rated; 1.2 A is the BOM's derating). All currents at 5 V.

### 4.1 Logic rail (buck 1, always on)

| Load | Typical A | Peak A | Basis |
|---|---|---|---|
| Mega KS0002 | 0.100 | 0.100 | estimate, not published (SR:1978) |
| Shield LEDs | 0.005 | 0.005 | estimate |
| MCP2515 | 0.010 | 0.010 | maximum (SR:1979) |
| ISO1042 VCC1 | 0.0035 | 0.0035 | maximum (SR:1980) |
| R1SX input (quiescent 40 mA max, 20 mA preload, 73.4 mA dominant) | 0.080 | 0.150 | estimate, efficiency curve not read (SR:1981) |
| 6N137 and pull-up | 0.020 | 0.020 | estimate (SR:1982) |
| 3 x TSSP4038 | 0.003 | 0.003 | estimate |
| IR emitters, one beam at a time (D-585) | 0.010 | 0.020 | 20 mA at 50 % carrier duty |
| Keep-alive relay coil G2R-2 | 0.106 | 0.106 | PS:omron-g2r-2-dc5 |
| Servo-gate relay coil G2R-2, during a move only | 0 | 0.106 | same row |
| Timer and supervisor | 0.005 | 0.005 | parts not chosen |
| BD20 loop-back while testing, 2 x 5 V / 330 ohm | 0 | 0.030 | computed |
| BD20 V+ for block light 1, 2 x 10 mA (D-320) | 0.020 | 0.020 | estimate |
| Clock | 0.001 | 0.001 | DS3231 0.3 mA active max, rounded up |
| Pull-ups (3 x 5 V / 4.7 kohm and others) | 0.010 | 0.010 | estimate |
| **Logic total** | **0.37** | **0.59** | peak is 39 % of 1.5 A, 49 % of 1.2 A |

### 4.2 Accessory rail (buck 2, through the keep-alive relay contact)

| Load | Between moves A | During a move A | Stall or fault A | Basis |
|---|---|---|---|---|
| Servo AD002 (behind the D6 gate) | 0 | 0.25 | 1.00 | AD002 not published (W1). MG90S secondaries: 0.10 to 0.25 A moving, about 0.7 A stall at 4.8 V, 0.9 A at 6 V (W5). 1.00 A is the allowance |
| Lamps | 0.08 (8 lit) | 0.08 | 0.16 (all 16 lit) | 10 mA each |
| Frog-enable coil G2R-1-E | 0.106 | 0 (D8 low) | 0.106 | SR:1358 |
| Route relay coil G2R-1-E (thrown only) | 0.106 | 0 (contacts open in travel) | 0.106 | SR:1358 |
| Contact wetting resistor, 100 ohm on node X | 0.05 | 0 | 0.05 | 5 V / 100 ohm; section 7 |
| **Accessory total** | **0.34** | **0.33** | **1.42** | stall figure is 95 % of 1.5 A |

The 1.42 A case needs a stalled servo, every lamp lit and both frog coils on together, which the firmware never commands (D8 is low during a move). The servo is powered only during a move (D-579), so a stall lasts at most the move window (propose 2 s, then gate off and report). If the measured AD002 stall is above about 1.08 A (1.5 - 0.16 - 0.106 - 0.106 - 0.05), buck 2 becomes a 2 A part (none read).

### 4.3 Reader rail (buck 3)

| Case | A | Basis |
|---|---|---|
| Fields alternate (as decided) | about 0.25 | SR:2005 |
| All three fields on (firmware fault) | 3 x 0.181 = 0.543 | NXP figures, SR:2005 |

### 4.4 One node at 12 V

Buck efficiency 85 % is assumed, curve not read (SR:2561): UNVERIFIED.

| Case | 5 V current | 5 V power | At 12 V |
|---|---|---|---|
| Typical, between moves | 0.37 + 0.34 + 0.25 = 0.96 A | 4.8 W | 4.8 / 0.85 = 5.6 W, 0.47 A |
| Peak, servo moving | 0.59 + 0.33 + 0.25 = 1.17 A | 5.85 W | 5.85 / 0.85 = 6.9 W, 0.57 A |
| Worst, every fault at once | 0.59 + 1.42 + 0.543 = 2.55 A | 12.8 W | 12.8 / 0.85 = 15.0 W, plus about 0.5 W in the reverse-polarity diode = 15.5 W, 1.29 A |

### 4.5 Two nodes on one GST40A12 (D-633)

| Case | Load | Of 40 W | Of 3.34 A |
|---|---|---|---|
| Typical | 2 x 5.6 = 11.2 W | 28 % | 0.93 A |
| Worst | 2 x 15.5 = 31.0 W | 78 % | 2.58 A |

The worst case is under the 42 W start of the hiccup band (105 % of 40 W). D-633 holds on this budget. Four nodes on one GST40A12 would be 62 W, 155 %: not possible, as item J found.

### 4.6 Protection, connectors and wire

| Item | Value | Check | Source |
|---|---|---|---|
| Node fuse, at the supply end of each feed | 2 A fast blow in a rated holder | worst 1.29 A is 65 % of 2 A; melting I2t against 3 buck inrushes (3 x 0.16 = 0.48 A2s) not read | SR:2012, SR:2243 |
| Reverse-polarity diode at each node's 12 V input | Schottky, 3 A class, part not chosen | about 0.4 V x 1.29 A = 0.5 W | SR:2102 |
| Servo branch | resettable fuse or fuse, about 1.1 A hold, part not chosen | the OKI can deliver 2.5 to 5.0 A into a soft fault; a 26 AWG servo lead and 2.54 mm pins are not rated for that | PS:README J-13 correction |
| Reader rail | fuse or resettable fuse about 0.75 A, part not chosen | same reason | SR:2108 |
| 12 V feed wire | 18 AWG pair, radial from each supply, up to 3 m | 6 m of conductor x 0.021 ohm/m = 0.126 ohm; x 1.29 A = 0.16 V drop | SR:2012 |
| Supply to distribution | land the GST's own 16 AWG lead on a terminal strip, or a barrel jack rated 5 A or more | P1J plug rating not printed | PS:meanwell-gst40a12-p1j |
| Frog feeds and frog wire | 18 AWG | carries 6 to 10 A short pulses until the trip | SR:2069, SR:2180 |
| Servo lead | the servo's own lead plus at most 0.5 m of 22 or 24 AWG extension | 1 m of 26 AWG drops 0.27 V at 1 A | SR:2237 |
| Reader leads | 4-core shielded, latching 4-pin connector at the node | GND, 5 V, TX, RX | SR:2305 |
| Point contact lead | 4-core: +5 V accessory, A, B, X | carries up to 0.26 A | section 7 |
| CAN | Cat5e straight-through, RJ45 in and out, pins 4, 5, 7, 8 passed through and connected to nothing | D-412 keeps 4 and 5 open | SR:2147 |
| Unpluggable connectors (D-439) | a different keyed family or pin count for each of: 12 V in, DCC tap, frog feeds, logic 5 V link, contacts, BD20, readers | so no two can be swapped; part numbers not chosen | SR:2098 |
| Brown-out | Mega extended fuse 0xFC (4.3 V) written by ISP at the bench | D-633 JQ-3 (a) | DEC D-633 |

---

## 5. Signals and levels, link by link

| Link | From | To | Level and current | Works? | Source or reason |
|---|---|---|---|---|---|
| DCC tap | district bus, upstream of every BD20 loop | 6N137 LED through 1 kohm 1 W, 1N4148 antiparallel | about (14.5 - 1.45) / 1000 = 13 mA at a 15 V supply; resistor about 0.18 W | yes; track voltage of the new CSB1 on its 15 V supply UNVERIFIED | SR:1355, TASKS |
| DCC to Mega | 6N137 VO | D3 | open collector, 1 kohm pull-up, 5 mA | yes with the pull-up | SR:1934 |
| CAN controller | MCP2515 | Mega SPI, D53, D2 | 5 V both sides | yes | SR:1912 |
| CAN transceiver | MCP2515 TXCAN, RXCAN | ISO1042 TXD, RXD | 5 V on VCC1 | yes | SR:1912 |
| CAN bus | ISO1042 side 2 | Cat5e | isolated; R1SX output up to 5.75 V at light load against 5.5 V recommended | yes with the 250 ohm preload; measure VCC2 before fitting the ISO1042 | SR:2153 |
| CAN bit timing | 8 MHz, 125 kbit/s | | BRP 1 gives a 0.5 us quantum; 16 quanta per bit (1 + 5 + 8 + 2), sample point 14 / 16 = 87.5 % | computed here; check against the library constants and S-9.7.1.1 on the bench | SR:2587 |
| Readers | PN532 header | Serial1 to Serial3 | section 3 | yes with pull-ups | SR:2117 |
| Clock | module SDA, SCL | D20, D21 | 5 V; Mega 10 kohm pull-ups in parallel with the module's 10 kohm gives 5 kohm | yes if the module runs at 5 V; model UNVERIFIED | PS:ds3231-rtc-module, W4 |
| BD20 | LOGIC, open collector | D32, D33 | 10 kohm pull-up, 0.5 mA | yes | MAIN nce-bd20.toml |
| BD20 self-test | D4, D5 through 330 ohm | wire through the BD20 hole | 15 mA peak against 8 mA sensitivity at one turn; a transformer passes no DC so the pin must toggle; the frequency it needs is not published | UNVERIFIED, bench (use 2 turns for margin) | SR:2602 |
| IR emitters | logic 5 V, resistor, TSAL6200, beam 2N7000 (D25 to D27), carrier 2N7000 (D10) | | 20 mA: (5 - 1.35 - about 0.2) / 0.02 = about 170 ohm, use 180 ohm; TSAL6200 forward voltage 1.35 V is from memory | UNVERIFIED value; bench for range, sunlight and crosstalk (SR:2603) | DEC D-416, D-585 |
| IR receivers | TSSP4038 OUT | D34 to D36 | swings to VS 5 V | yes | SR:1952 |
| Lamps | D37 to D49, A0 to A2 | TBD62083 inputs | on at 2.5 V; off with a floating pin | yes | SR:2293 |
| Lamp current | accessory 5 V, resistor, LED, TBD62083 output | | 10 mA: red or yellow (about 2.0 V) 300 ohm, use 330; green or white (about 3.1 V) 190 ohm, use 180. LED part not chosen | UNVERIFIED until the LED sheet is read | SR:2604 |
| Block light 1 | BD20 terminals 4 (V+) and 3 (RELAY) | LED and resistor | V+ from logic 5 V, 10 mA against 150 mA | yes | MAIN nce-bd20.toml, DEC D-320 |
| Servo | D9 through 1 kohm | AD002 signal | 5 V pulse; D9 low whenever the gate is off | yes; behaviour of the AD002 input with V+ removed UNVERIFIED | SR:2251 |
| Frog | route relay NC from the red detected feed, NO from the black bus, COM to enable NO, enable COM to the frog | | 16 A contacts against 6 to 10 A trip pulses | yes, on a modified Electrofrog only (D-567 JQ-7 (a)); polarity rule to be metered | SR:2180, SR:2257 |

---

## 6. Start-up, shutdown and single faults of one node

| Event | What the hardware does | Result |
|---|---|---|
| 12 V applied | Mega pins float; D6, D8 gates pulled down; timer output low, keep-alive relay open; accessory rail dead | no servo power, lamps dark, frog dead, route relay at normal. Nothing moves (D-204) |
| Firmware starts | pulses D7; keep-alive relay closes; accessory rail live; contacts readable on D28, D30, D31; lamps red; D6 still off | position known before any servo power |
| A commanded move | D8 low; wait; D9 pulse at the present end; D6 on; ramp; contacts prove the far end; D6 off; D9 low; wait; D8 high | servo powered only during the move (D-579); spring holds the blades |
| Mega hangs or resets | D7 edges stop; timer times out; keep-alive relay opens | servo, lamps, frog-enable and route relay all lose power together (D-397 (2)) |
| Logic rail lost or below the supervisor level | timer cleared, keep-alive relay opens; Mega held in reset below 4.3 V (D-633) | same safe state |
| Accessory buck lost | contacts unreadable, X low | UNKNOWN, frog dead, lamps dark; node still reports on CAN |
| Reader buck lost or a reader hangs | UART timeouts only | reader FAULT on CAN; turnout unaffected (D-409 (3)) |
| 12 V lost on one supply | two nodes go silent; ISO1042 releases the bus | their blocks count occupied (D-567 JQ-5 (a), D-587); the other two nodes keep reporting |
| District dead | no DCC edges on D3 | signals red, lined lost (D-412) |
| Contact wire open, or one switch stuck either way | X low (section 7) | UNKNOWN, frog dead |
| Contact wires A and B shorted together | X high in both positions | firmware sees A and B both high, drops D8. This one case rests on firmware, not hardware: bench test |

---

## 7. Point contacts and frog relays: a circuit that can be built with the parts in hand

The drawn circuit puts the reverse contact and a relay gate on one pin (SR:2158) and no latch circuit exists (SR:2601). The microswitches in hand are change-over switches (common, NO, NC), which allows a circuit with no logic chip. Proposal, to be bench-proven:

- SW-N is operated at the normal end, SW-R at the reverse end, both on the tie-bar side of the linkage (D-567 JQ-4 (a)).
- SW-N common to the accessory 5 V. SW-N NO to wire A. SW-N NC to wire B.
- SW-R NC to wire A. SW-R NO to wire B. SW-R common is node X.
- Frog-enable coil from X to a 2N7000 (gate D8) to 0 V. Route relay coil from X to a 2N7000 (gate wire B, 10 kohm pull-down) to 0 V. A flyback diode on each coil. 100 ohm, 1 W from X to 0 V (wetting current, also the pull-down).
- A, B and X each to a Mega input through 10 kohm (D30, D31, D28).

| Blades | A | B | X | Route relay | Frog-enable can close |
|---|---|---|---|---|---|
| At normal only | 1 | 0 | 1 | off (normal polarity) | yes, if D8 is high |
| At reverse only | 0 | 1 | 1 | on (reverse polarity) | yes, if D8 is high |
| In travel, neither | 0 | 1 | 0 | off | no |
| Both operated (fault) | 1 | 0 | 0 | off | no |
| Keep-alive open | 0 | 0 | 0 | off | no |

What this gives: the route relay follows the contacts in hardware (D-397 (1)); the frog can be live only with exactly one contact made, in hardware; the four states are distinct at the Mega; the pin clash is gone. Contact current is 0.05 A always, 0.156 A with the frog enabled at normal and 0.262 A at reverse, so the 5 A switches work near or above the 160 mA reference instead of at the 0.1 to 0.25 mA of a Mega pull-up (W3). Coil voltage: 5 V less 0.106 A x 5.3 ohm = 4.44 V, above the 3.5 V must-operate.

Left to firmware: the route relay must change over only with the enable open (SR:2260), so D8 is low for the whole move and for a wait after X goes high (the wait depends on the release time with a flyback diode, not published: measure, PS:README point 17). With D8 stuck high the two relays would operate together on arrival: bench test this case with a short across the frog.

---

## 8. Open choices as named variants

| Choice | Variant | What it is | Recommendation |
|---|---|---|---|
| Servo supply switch (D-579) | S1 | A second G2R-2 DC5 in the servo V+ wire, coil on the logic rail, 2N7000 on D6 | **S1**: part already in the design with its sheet read; fully disconnects the servo; 10 mA minimum load suits it |
| | S2 | A logic-level P-channel MOSFET high-side switch | Only if relay noise or life is a concern; no part read (UNVERIFIED) |
| Keep-alive timer | K1 | Retriggerable monostable (74HC123 class) on D7 edges, about 100 ms, with a supervisor of about 4.4 V on its clear input; output to a 2N7000 and the G2R-2 coil | **K1**, once both datasheets are read (not read in this session) |
| | K2 | Diode and capacitor charge pump from D7 to the 2N7000 gate | No chip, but no sharp undervoltage cut-off, which D-633 asks for |
| Point contacts | P1 | The 5 A switches in hand, in the section 7 circuit with the 100 ohm wetting resistor | **P1**, with a contact resistance check of each switch before fitting |
| | P2 | Buy gold-contact micro-load switches (1 mA class) | If P1 fails its bench check |
| Bucks per node | B3 | Three OKI: logic, accessory, readers | **B3** (SR:2096): a reader or servo fault cannot pull the logic rail down |
| | B2 | Two OKI: logic plus readers (0.59 + 0.543 = 1.13 A worst of 1.5 A), accessory | Saves 5 bucks; a reader short then resets the Mega |
| Reader recovery | R1 | A hung reader is reported and recovers at the next power cycle | **R1** for the oval |
| | R2 | Reset line from J1 pads to D11, D12, D22 | Needs fine soldering on each reader (SR:2305) |
| Clock on the oval | T1 | Fit the one ordered clock on one node for the bench proof; firmware treats a missing or invalid clock as lamps off | **T1**: the oval has no street lamps (BOM "Optional", D-246) |
| | T2 | Buy three more of the same module, one per node | When street lamps are fitted |
| Shield power jumper | J-off | Jumper removed, terminal empty, digital V pins dead | **J-off** |
| | J-on | Jumper fitted, V pins at logic 5 V for small sensors | A servo plugged in by mistake would be live outside the D-579 gate |
| 38 kHz drive | I1 | Carrier on D10, three enables D25 to D27 (as decided, D-585) | **I1** |
| | I2 | Timer1 outputs D11, D12, D13 each gated by its compare bits, no carrier transistor | Frees 4 pins; changes the decided pin use |
| CAN pinout (JQ-14, waits for the report) | N1 | S-9.7.1.1 with pass-through | **N1** (SR:2511) |
| 12 V supply (decided, D-633) | two GST40A12 | T1 with T4, T2 with T3 | holds on this budget |

---

## 9. Cannot work as decided

Each item: what fails, the smallest change, and the decision it touches.

**C-1. The 5 A microswitches read by a Mega input alone (D-567 JQ-4 (a) with the parts of D-687).** A Mega pull-up of 20 to 50 kohm gives 0.1 to 0.25 mA through the contact. Omron's reference for its 5 A silver-contact switch is 160 mA at 5 VDC; 1 mA is for gold micro-load types (W3; the model in hand is not recorded, so its own figure is UNVERIFIED). A film on the contact would read as an open contact: the safe direction, but the turnout would sometimes never read "lined". Smallest change: the section 7 circuit (the contacts carry the relay coil current and 50 mA of wetting current). Decision: none reversed; a build-drawing detail under D-567 and D-397 (1). Bench: contact resistance of all 16 switches at 50 mA.

**C-2. Keep-alive switching with the parts on the order list (D-395, D-397 (2)).** A 2N7000 (200 mA, N-channel) cannot switch a 1 A servo or the high side of a 5 V lamp rail (SR:2031). No timer part is chosen. Smallest change: one G2R-2 DC5 contact after the accessory buck, coil driven by a 2N7000 from the timer (variant K1). Decision: none; order list and drawing change. D-395 already says the keep-alive part is settled before anything is built.

**C-3. Servo powered only during a move (D-579): no switch and no pin exist.** D-579 itself marks this UNVERIFIED. Smallest change: variant S1 on D6, in series after the keep-alive relay. Decision: none; closes D-579's open check. The AD002's twitch when V+ arrives must be bench-tested with the pulse already present (D-204).

**C-4. D31 used twice (contact sense and route relay gate, SR:2158).** Smallest change: section 7. Decision: none.

**C-5. One 5 V buck per node (BOM line 6, OL).** Worst case 2.55 A against 1.5 A. Smallest change: three bucks per node, 15 for 5 sets (10 more at $8.52 CAD each on the BOM's 2026-12-20 price, $85.20 CAD; not re-read). Decision: a purchase approval only. Remove the OL line "5 V supply for the readers, about 2 A" ($20.00 CAD estimate).

**C-6. One GST40A12 on the order list.** D-633 already decides two; the order list still shows one, plus no C13 cords, fuses or holders. Smallest change: update the list. Decision: the second supply's purchase approval (D-633 follow-up).

**C-7. Street lamps from the node clock (D-555) do not fit the drawn node.** All 16 lamp outputs are used (12 signal lamps plus block lights 2 to 5, D-396), so three street lamps need a third TBD62083APG on A3 to A5 and about 0.06 A more on the accessory rail. Only one clock is bought for four nodes. And the clock cannot be set in place: nodes are flashed on the bench only (D-439), the CAN gateway only listens (D-400 (2)) and no node takes commands from the Pi (D-228). Smallest change: set the clock and the sun-time place over USB at the bench, stored in the clock and in EEPROM (this still meets D-243's "without a code change"); battery-backed; invalid clock means lamps off. A DS3231 drifts about 2 ppm, 2 x 10^-6 x 31.5 x 10^6 s = about 63 s a year (PS:ds3231-rtc-module); other clock chips drift more (UNVERIFIED until the ordered model is known). Decision: none for the oval (variant T1); a card when street lamps are bought.

**C-8. PN532 readers on the SPI pads, or more than three readers on one node.** Already settled by D-585 (HSU). Recorded because the wiring diagram and the order list still show SPI and a central reader supply; both must be redrawn before anyone builds from them. Decision: none.

**C-9. D-581 (b) cannot be met on the oval together with D-440 and D-567 JQ-8 (a).** The oval's only gaps are the 16 at the turnout heels (MAIN README). With the turnout blocks on the command station's main district (D-567) and the booster's A1 and A2 "split at block gaps" (D-440), A1 and A2 can only be the straights, so every head at every turnout leads across a district boundary. A node proves only its own district live (D-412), so a head can show proceed into a dead booster district (SR:764, P5-126). The fallback in D-581, a second DCC input on the node, has no free interrupt pin once the readers take D18 and D19 and the clock takes D20 and D21. Smallest changes, in order of size: (a) for the oval, EX-RAIL and the Pi hold every head at stop into a district whose live proof they do not have, and the report says the node alone cannot do it; (b) move the clock to software I2C on D22 and D23 and give D21 (INT0) to a second 6N137, with a second decoder in firmware (UNVERIFIED: the DCC library is used for one input); (c) feed all six blocks from one district on the oval. Decision: an owner card amending D-581 for the oval, or D-440's split. This crosses into the district area; it is listed here because the node's pins limit the answer.

---

## 10. UNVERIFIED figures that size parts, and the check for each

| Figure | Used value | Check |
|---|---|---|
| AD002 stall, running and idle current, voltage range, start-up twitch | 1.00 A stall, 0.25 A running | Measure one servo at 5.0 V on a bench supply (allowed by D-264): stalled, moving, idle, and V+ applied with and without a pulse |
| Microswitch maker, contact material, operating travel | 160 mA reference from another maker | Read the marking; measure contact resistance at 50 mA; shim test at 0.5 mm blade gap (SR:2168) |
| KS0002 board current, regulator, clock source | 0.10 A | Measure and inspect one board |
| KS0006 header positions for D14 to D21, D50 to D53; terminal and trace rating | none used for power | Inspect one shield |
| OKI efficiency at 12 V in, derating in a closed box | 85 % | Read the curve as numbers; measure box temperature |
| Keep-alive timer and supervisor parts | candidates only | Read both datasheets: supply range, output high level, clear input, trip level, package |
| R1SX input current and output at light load | 0.15 A, 5.75 V | Measure VCC2 with the preload before fitting the ISO1042 |
| Reader current while polling, clone board against the Elechouse schematic | 0.181 A | Measure; probe the first board delivered (due 2027-01-05) |
| HSU reach and baud margin | 1 m, 115200 | Scope at the longest lead; fall back to 38400 |
| BD20 loop-back frequency and turns | 15 mA peak, 1 to 2 turns | Bench with one BD20 |
| TSAL6200 forward voltage, beam range, crosstalk, sunlight | 1.35 V, 180 ohm | Read the sheet; bench the beams with per-beam gating |
| LED parts and resistor values | 330 and 180 ohm | Choose the LEDs and read their sheets |
| Which clock module was ordered | DS3231 assumed | Read the order line; then its address, pull-ups and supply |
| Fuse melting I2t, connector part numbers and ratings, Schottky part, resettable fuse parts | not chosen | Choose and read |
| Relay release time with a flyback diode | 25 ms wait proposed | Measure (PS:README point 17) |
| New CSB1 track voltage on its 15 V supply | about 14.5 V | Measure at commissioning; the 1 kohm tap resistor suits 12 to 16 V |

## 11. Bench order for one prototype node (before any order of the supply parts)

1. Servo and switch measurements above (parts in hand, bench supply only, D-264).
2. Section 7 circuit on a breadboard with two switches and two relays: all five rows of its table, each wire opened, A to B shorted, D8 stuck high.
3. Keep-alive: D7 stopped high and low, logic rail ramped down slowly, relay opens before 4.3 V (SR:2042).
4. One Mega with three readers on HSU and the CAN parts, loop time against the keep-alive period (D-409 (4)).
5. Full node current: typical, moving, stalled, all lamps, all fields; compare with section 4.

Not checked in this file (other areas or later work): the districts and the command stations, the CAN gateway and Pi side, the Electrofrog modification and the M-15 shorts, the node box (size, heat, mounting), ESD protection on long leads, and firmware, none of which exists for this node yet (SR:2614).
