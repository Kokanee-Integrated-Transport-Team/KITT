# Test track and stock: every piece of hardware and every connection

Written 2026-12-25 for D-759. Paper only: nothing was powered, bought, flashed or connected (D-215, D-451). No judgement is made here; the gaps are listed in section 4. Prices and sellers are left out on purpose.

**Contents.** Table 1: 70 pieces of hardware. Table 2: 491 connection rows, which stand for 1219 wires or pins once the counts are applied. Table 3: all 141 inventory items and 26 lines of bought, ordered or approved parts. 215 connection rows carry at least one UNVERIFIED figure.

**Three stages (D-723).** Stage 0 is hut 0 alone, stage 1 is the oval with four turnout boxes, stage 2 is a second sheet with a wye. Stage 2 has no wiring drawn anywhere, so it has no rows. "Phase 1" and "full" are the full-size layout (D-733, D-739): turnouts in use 2 and 16, turnouts laid 6 and 16, blocks 5 and 16.

**How to read it**

- Logic figures "out 4.2/0.9, in 3.0/1.5" mean: the output gives at least 4.2 V for high and at most 0.9 V for low; the input needs at least 3.0 V for high and at most 1.5 V for low. All at a 5 V supply unless another is named.
- The columns "a broken wire" and "at reset" are read from the circuit by this check, on paper. They are not test results.
- Exceptions to one row per wire: moulded mains cords, HDMI cables, the flat cable and the slot of the drive are one row each, because they are bought whole. Rows that name two or three equal ground or supply pins say so and count them.
- UNVERIFIED means no figure was found. "Calculated", "estimate" and "memory" are marked as such.

**Source keys.** TT, SYS, INV: test-track.toml, kitt-system.toml, inventory.toml on main. PBAR: docs/pi-temp-bar.md. OV n: test-oval-system.md, section n. OB n: oval-B-node.md, section n. PS: review/part-sheets-item-j. PA, audit: physical-audit-2026-12-22.md. Fable: full-size-connections-fable-2026-12-25.md. D-n: decisions.md. DS-ATM, -BD20, -2N7, -HC123, -TL7705, -6N137, -MCP, -TSAL, -TSSP, -PCA, -CLK, -C30G, -27W: the maker sheets and pages named in Table 1, read for this check.

## 1. Every piece of hardware

"In hand", "ordered", "chosen" and "not chosen" follow finances.md section 4, D-687 and D-737. "Chosen, not ordered" includes parts that are approved to buy with no order on record.

### Boards and computers

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H01 | Raspberry Pi 5, 16 GB (replacement) | 1 | 1 | 1 | 5.1 V USB-C | 5 A supply; its sockets and fan share 1.6 A | 3.3 V, not 5 V tolerant | chosen, no order recorded | hardware/parts/raspberry-pi-5.toml; read by the project earlier (part file or sheet), not reopened |
| H02 | M.2 HAT+ for the Pi | 1 | 1 | 1 | from the Pi | up to 3 A to the drive | n/a | chosen, no order recorded | not read (maker page quoted by the audit) |
| H03 | NVMe drive from the first Pi, 512 GB | 1 | 1 | 1 | 3.3 V | UNVERIFIED | n/a | in hand, was in the fault, not checked | not read |
| H04 | Active Cooler or old fan | 1 | 1 | 1 | 5 V | not published | PWM and tach 3.3 V | old one in hand, unchecked; new one not ordered | not read |
| H05 | First Raspberry Pi 5 kit | 0 | 0 | 0 | 5 V | n/a | n/a | dead (2026-12-15) | n/a |
| H06 | DCC-EX EX-CSB1, command station and booster | 2 | 2 | 3 or 4 (not decided) | 15 V DC in the kit; jack 24 V, board 10 or 12 to 25 V | 5 A per output, 5 A jack for both; KITT trips 3.0 A and 2 x 2.0 A | 3.3 V | ordered, due 2027-01-04 to 2027-01-12 | hardware/parts/ex-csb1.toml; read by the project earlier (part file or sheet), not reopened. Driver DRV8874 (https://www.ti.com/lit/ds/symlink/drv8874.pdf): read for this check, 4.5 to 37 V |
| H07 | First EX-CSB1 | 0 | 0 | 0 | 12 V | n/a | n/a | dead | n/a |
| H08 | DCC-EX EX-MotorShield8874 | 0 | 0 | 0 or 1 (open, reverser) | 9 to 25 V on its page, 10 to 24 V advised | 5 A per output | 3.3 or 5 V | in hand by the expense list; the inventory still says planned | https://dcc-ex.com/reference/hardware/motorboards/ex-motor-shield-8874.html; read for this check |
| H09 | Hut 0: Arduino Mega 2560 Rev3 | 1 | 1 | 1 | 7 to 12 V at the jack, 5 V logic | 0.075 A (estimate) plus lamps | 5 V: out 4.2/0.9 at 20 mA, in 3.0/1.5 | in hand; 67 of 68 pins pass, D13 fails the pull-up test | hardware/parts/arduino-mega-2560.toml; ATmega sheet (https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/ATmega640-1280-1281-2560-2561-Datasheet-DS40002211A.pdf): read for this check |
| H10 | Hut 0 shield: Mega Sensor Shield v1.3 | 1 | 1 | 1 | 5 V | none published | passes through | in hand; not identified | none; not read |
| H11 | Node controller: Keyestudio KS0002 Mega 2560 R3 | 4 + 1 bench | 2 turnout boxes, plus 2 hatch and 2 zone boxes | 16, plus 2 and 2 | 5 V into the 5V pin (jack 7 to 12 V not used) | 0.10 A (estimate, not published) | as the Mega | chosen, not ordered; Mega or Nano still waits for the report (D-539) | https://wiki.keyestudio.com/Ks0002_keyestudio_Mega_2560_R3_Development_Board; read for this check (its text differs on 6 or 7 V as lowest input) |
| H12 | Node shield: Keyestudio KS0006 | 4 | 2 | 16 | 5 V | none published | passes through | chosen, not ordered | not read for this check (maker page answered 429 and 404); earlier reading in oval-B-node.md |
| H13 | Lift control board Rev H | 0 | 6 to 9 | 7 or more | 24 V | 3 A board fuse | 3.3 V | 10 approved, no order recorded; other area | pr160-review-2026-12-24.md |
| H14 | Pololu Mini Maestro 12 | 0 | 0 | 0 | 5 to 16 V | UNVERIFIED | 5 V | in hand, spare | hardware/parts/pololu-mini-maestro-12.toml; read by the project earlier (part file or sheet), not reopened |

### Supplies, stop and mains

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H15 | 15 V 5 A supply in each EX-CSB1 kit (maker unknown) | 2 | 2 | as command stations | 120 V AC in, 15 V DC out | 5 A | n/a | ordered | none known; not read (floating output, mark and 15 V at overload UNVERIFIED) |
| H16 | Old 12 V command station supply | 0 | 0 | 0 | 12 V | not recorded | n/a | in hand, unchecked | none; not read |
| H17 | Raspberry Pi 27 W supply | 1 | 1 | 1 | 5.1 V | 5.0 A | n/a | chosen unless the old one passes; no order recorded | https://www.raspberrypi.com/products/27w-power-supply/; read for this check |
| H18 | Old Pi supply | 0 or 1 | 0 or 1 | 0 or 1 | 5 V | not recorded | n/a | in hand, unchecked | none; not read |
| H19 | Hut 0 supply, 9 V 1 A regulated, 5.5 x 2.1 mm | 1 | 1 | 1 | 9 V | 0.09 A needed | n/a | not chosen (Q-132) | none; not read |
| H20 | 5 V accessory supply (lamp bar, EPICAC) | 1 if the bar is built | 1 | 1 | 5 V | 56 mA for the bar; EPICAC not counted | n/a | not chosen | none; not read |
| H21 | MEAN WELL GST40A12-P1J | 2 | 1 per two boxes | 9 plus one per zone box | 90 to 264 V AC in, 12 V out | 3.34 A; hiccup at 105 to 150 %; 35 A at switch-on | n/a | chosen (two); no order recorded | review/part-sheets-item-j/meanwell-gst40a12-p1j.toml; read by the project earlier (part file or sheet), not reopened |
| H22 | TRACK POWER STOP (POWERTEC 71755 is the candidate) | 1 | 1 | 1 | 120 V AC | 1.25 A of 9 A | n/a | not chosen | not read for this check; page read in the oval definition, no Canadian mark seen |
| H23 | Always-on bar (8 outlets), two-outlet tap | 1 + 1 | panel instead | panel instead | 120 V AC | 2.2 A of 15 A | n/a | not chosen | none; not read |
| H24 | Old power bar | 0 | 0 | 0 | 120 V AC | not recorded | n/a | in hand, unchecked | none; not read |

### USB, CAN and screens

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H25 | USB isolator Adafruit 2107 (ADuM4160 with ADuM5000) | 3 used, 1 spare | 4 or more | 4 or more | 5 V | 100 mA out; about 0.30 A from the Pi (derived) | USB low or full speed, one switch | 4 ordered | chip sheets at analog.com did not answer; not read. Search text of the ADuM4160 sheet gives 5000 V rms for 1 minute; the board power part is taken as 2500 V rms by the oval file: UNVERIFIED |
| H26 | USB-A to Micro-B lead, 1 m | 3 used | 3 or more | 3 or more | 5 V | as isolator | USB 2.0 | 4 ordered | none needed |
| H27 | USB-A to USB-C lead with no 5 V conductor | 2 | 2 | 2 | none carried | small | USB 2.0 | not chosen (to be made) | none |
| H28 | USB-A to USB-C cable in hand (normal) | 0 | 0 | 0 | 5 V | UNVERIFIED | USB | in hand | none; not read |
| H29 | CAN adapter DSD TECH SH-C30G | 1 | 1 | 1 | 5 V USB | not published | isolated CAN | chosen, not ordered | https://www.deshide.com/product-details_SH-C30G.html; read for this check: no listen-only statement, no current, no isolation rating, terminal order given two ways |
| H30 | Wired keyboard with touchpad | 1 | 1 | 1 | 5 V | 0.10 A (estimate) | USB | not chosen | none |
| H31 | Wireless keyboard, mouse, Unifying receiver | 0 | 0 | 0 | 5 V | 98 mA declared | USB | in hand, unchecked | hardware/parts/logitech-unifying-receiver.toml; read by the project earlier (part file or sheet), not reopened |
| H32 | USB hub 1 (Genesys, 4 ports) and hub 2 (unknown) | 0 | 0 | a powered hub is needed, these are not shown to be | 5 V | 100 mA declared | USB 2.0 | in hand, unchecked | hardware/parts/usb-hub-genesys-0610.toml; read by the project earlier (part file or sheet), not reopened; hub 2 none |
| H33 | Display and its HDMI cable | 1 | 1 | 1 | own mains cord | not read | HDMI | display in hand, unchecked; new cable not ordered | none; not read |

### Turnout box: parts (count per box in brackets)

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H34 | Servo Adeept AD002 (1) | 4 | 2 | 16 | 4.8 V is the only figure given | stall current not published; 1.00 A allowed | 5 V pulse assumed | 8 in hand | https://www.adeept.com/ad002-servo-motorx4_p0275.html; read for this check: torque and speed only |
| H35 | Microswitch, change-over, 5 A 250 V, maker unknown (2) | 8 | 4 | 32 | 5 V in use | 0.262 A | contact; least reliable load not known | 16 in hand | none; not read |
| H36 | Relay Omron G2R-1-E DC5 (frog) (2) | 8 | 4 | 32 | 5 V coil, works from 3.5 V | coil 0.106 A; contact 16 A; least load 100 mA at 5 V | n/a | chosen, not ordered (10) | review/part-sheets-item-j/omron-g2r-1-e-dc5.toml; read by the project earlier (part file or sheet), not reopened (older copy) |
| H37 | Relay Omron G2R-2 DC5 (keep-alive, servo supply) (2) | 8 | 4 | 32 | 5 V coil | coil 0.106 A; contact 5 A; least load 10 mA at 5 V | n/a | chosen, on no order list | review/part-sheets-item-j/omron-g2r-2-dc5.toml; read by the project earlier (part file or sheet), not reopened |
| H38 | 5 V regulator Murata OKI-78SR-5/1.5-W36-C (3) | 12 + 1 | 6 | 48 | 7 to 36 V in | 1.5 A out; limits at 2.5 to 5.0 A | n/a | 5 chosen and approved, 13 needed | review/part-sheets-item-j/oki-78sr-5-1-5.toml; read by the project earlier (part file or sheet), not reopened |
| H39 | Timer TI CD74HC123E (1) | 4 + 1 | 2 | 16 | 2 to 6 V | 4 mA out | in 3.15/1.35 at 4.5 V; out 3.84/0.33 | chosen, not ordered | https://www.ti.com/lit/ds/symlink/cd74hc123.pdf (SCHS142F); read for this check |
| H40 | Voltage watcher TI TL7705ACP (1) | 4 + 1 | 2 | 16 | 3.5 to 18 V | 16 mA sink, 3 mA own | open collector, low <= 0.4 V | chosen, not ordered | https://www.ti.com/lit/ds/symlink/tl7705a.pdf (SLVS028K); read for this check |
| H41 | MOSFET 2N7000 (6) | 24 + 6 | 12 | 96 | 60 V | 200 mA; sure of 75 mA only at a 4.5 V gate; 5.3 ohm there | gate threshold 0.8 to 3.0 V | 30 on the order list, not ordered | Microchip DS20005695A; read for this check |
| H42 | Coil MOSFET, 0.5 ohm or less at 4.5 V (2) | 8 + 2 | 4 | 32 | 30 V or more | 0.106 A | logic-level gate | not chosen | none; not read |
| H43 | Optocoupler 6N137 (DCC sense) (2) | 8 | 4 | 32 | 4.5 to 5.5 V | LED 5 to 15 mA; 7 mA own | open collector, low <= 0.6 V at 13 mA | chosen, on no order list | hardware/parts/optocoupler-6n137.toml; https://www.vishay.com/docs/84732/6n137.pdf (Rev. 2.2): read for this check |
| H44 | Resistors 510 ohm 0.5 W flameproof (tap) (4) | 16 | 8 | 64 | track | 14 mA; 4.5 W each for up to 2 s in a mains fault | n/a | not chosen | none; not read |
| H45 | Tap fuse, 32 mA class, 250 V, with holder (2) | 8 + 8 | 4 | 32 | 250 V AC | 14 mA in service | n/a | not chosen | maker sheet refused earlier; not read |
| H46 | Diode 1N4148 (taps and relay coils) (6) | 24 | 12 | 96 | 100 V | 0.15 A | n/a | chosen, loose estimate on the order list | hardware/parts/diode-1n4148.toml; read by the project earlier (part file or sheet), not reopened |
| H47 | IR sender Vishay TSAL6200 (3) | 12 | 6 | 48 | 1.35 V, 1.6 V at most (100 mA) | 20 mA of 100 mA | n/a | chosen, 15 on the order list | https://www.vishay.com/docs/81010/tsal6200.pdf (Rev. 2.4); read for this check |
| H48 | IR receiver Vishay TSSP4038 (3) | 12 | 6 | 48 | 2.0 to 5.5 V | 5 mA limit | active low, <= 0.1 V at 0.5 mA, 33 kohm up | chosen; order list says part not chosen | https://www.vishay.com/docs/82458/tssp40.pdf (Rev. 2.4, 23-May-2025); read for this check |
| H49 | Tag reader PN532 V3 (oval 3 a box; full size 1 a block) | 12 | 5 | 16 | 3.3 to 5 V | 0.181 A worst (0.12 A in the maker guide) | 5 V TTL claimed at the 4-pin header, no figures | 15 ordered | review/part-sheets-item-j/elechouse-pn532-v3.toml; read by the project earlier (part file or sheet), not reopened. Chip sheet (https://www.nxp.com/docs/en/nxp/data-sheets/PN532_C1.pdf): read for this check, levels follow its own supply. That the ordered boards are the maker design is UNVERIFIED |
| H50 | Tags, 25 mm, MIFARE Classic 1K class | up to 50 | 2 per vehicle proposed | about 90 | none | none | 13.56 MHz | 50 ordered, 2026-12-29 | none; UID length not known |
| H51 | CAN controller MCP2515-I/P, 8 MHz crystal, 2 x 22 pF (1) | 4 + 1 | 2 | 16 | 2.7 to 5.5 V | 10 mA | SPI in 3.5/2.0; RXCAN in 2.0/0.75 | chosen, not ordered | review/part-sheets-item-j/mcp2515-i-p.toml; Microchip DS20001801K: read for this check; crystal sheet not read |
| H52 | CAN transceiver TI ISO1042BDWR on an adapter (1) | 4 + 1 | 2 | 16 | 5 V both sides | 73 mA | TXD in 3.5/1.5; RXD out 4.6/0.4 | chosen, not ordered | review/part-sheets-item-j/ti-iso1042-dw.toml; read by the project earlier (part file or sheet), not reopened |
| H53 | Isolated converter RECOM R1SX-0505-R, 270 ohm load (1) | 4 + 1 | 2 | 16 | 4.5 to 5.5 V | 200 mA out | n/a | chosen, not ordered | review/part-sheets-item-j/recom-r1sx-0505.toml; read by the project earlier (part file or sheet), not reopened |
| H54 | RJ45 breakout, 2.54 mm pins (2) | 8 + 2 | 4 | 32 | n/a | 73 mA | n/a | not chosen (the listed Wurth jack does not fit the board) | none; not read |
| H55 | Lamp driver Toshiba TBD62083APG (2) | 8 + 2 | 4 | 32 | 50 V outputs | 400 mA per output | in 2.5/0.6 V | chosen, not ordered (10) | review/part-sheets-item-j/toshiba-tbd62083apg.toml; read by the project earlier (part file or sheet), not reopened |
| H56 | Signal LEDs with one resistor each (12) | 48 | 24 | 192 | about 2 to 3 V | 15 mA design, about 6 mA at 470 ohm | n/a | not chosen | none; not read |
| H57 | Block light fixture: 6 lights, one self-flashing | 6 | 5 | 16 | 5 V | 23 mA for light 5, 4 to 10 mA others | n/a | not chosen | none; not read |
| H58 | Resettable fuses 1.1, 0.75, 0.5 (three), 0.25 A (6) | 24 + 6 | 12 | 96 | 16 V or more | as named | n/a | not chosen | maker sheet not readable earlier; not read |
| H59 | Input fuse 2 A fast, and Schottky 3 A 40 V (1) | 4 | 2 | 16 | 12 V | 1.34 A | n/a | not chosen | none; not read |
| H60 | Plug set, board, brackets, box (1) | 4 | 2 | 16 | n/a | n/a | n/a | not chosen, brackets and box not designed | none; not read |
| H61 | Clock module DS3231 (Adafruit 3013) | 1 | 2 | 16 | 2.3 to 5.5 V | under 1 mA | I2C, 10 kohm pull-ups to Vin | 1 ordered | https://learn.adafruit.com/adafruit-ds3231-precision-rtc-breakout/pinouts; read for this check (address not on that page; 0x68 in review/part-sheets-item-j/ds3231-rtc-module.toml) |
| H62 | Street lamps, 3 per box, third lamp driver | not in the oval scope | 6 | 48 | UNVERIFIED | UNVERIFIED | UNVERIFIED | not chosen | none; not read |

### Track and trains

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H63 | Block detector NCE BD20 | 6 | 5, plus dead sections | 16 or more, plus dead sections | terminal 4: 5 to 12 V | 10 mA on LOGIC, 150 mA on the relay output | open collector, low <= 0.7 V | 3, 4 or 6 in hand or bought: files disagree | https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199 (07/01/02); read for this check |
| H64 | Peco large turnouts (SL-E88 / SL-E89, to be read on each) | 4 | 2 in use, 6 laid | 16 | track | 16 A frog contacts ahead of it | n/a | 6 bought, 4 of them on the oval | peco-uk.com pages through a search only: 258 or 259 mm, 1524 mm radius, 12 degrees; wiring sheet not read |
| H65 | Flex track, code 100 | laid | about 16 m in use | about 94 m | track | trip 3.0 or 2.0 A | n/a | 23.8 m bought in all | none |
| H66 | Locomotives 6313, 3176, 645, 688 | 4 | 3 (6313, 645, 688) | 4 or more | track | not measured; LokPilot 5: 1.5 A motor, 2.0 A total | DCC | in hand | LokPilot 5 manual (esu.eu, 8th edition 2023): read for this check, runs on DC as well, no voltage range found; Tsunami2 and LokSound sheets not read |
| H67 | Wire 16, 18, 22, 24 AWG, strips, splices | see oval 3.1, 3.6 | UNVERIFIED | UNVERIFIED | n/a | n/a | n/a | 20 AWG in hand (length not recorded); the rest not ordered | none |

### Hut 0 lights

| id | part | oval | Phase 1 | full | supply voltage | worst current | logic level | status | datasheet |
|---|---|---|---|---|---|---|---|---|---|
| H68 | Lamp LEDs green, red, yellow, 220 ohm each | 3 | 3 | 3 | 5 V | 8.2 to 14.5 mA (assumed forward voltage) | n/a | in hand, worked before the fault | kit sheet not read |
| H69 | PCA9685 board (temperature bar, 0x43) | 1 | 1 | 1 | 2.3 to 5.5 V | 10 mA source, 25 mA sink per output | in 3.5/1.5; out 4.0 V at 10 mA | not chosen | https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf; read for this check; board model unknown |
| H70 | Bar LEDs (10) and 470 ohm to 1 kohm resistors | 10 | 10 | 10 | 5 V | 56 mA in all | n/a | LEDs from the kit in hand (colours and size not recorded) | none; not read |

## 2. Every connection

### A. The test track as it stands (last known wiring; nothing powered, D-215, D-451)

The first command station and Pi are dead. Rows marked "not wired now" are drawn in the wiring file but the inventory says the part is off. Every W row is `placeholder` in test-track.toml: gauge, colour and length not recorded.

| id | count | from | to | kind | voltage | worst current | logic level (out, in) | a broken wire | at reset or start | wire mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01 | 1 | first command station (dead) J101-1 | main track, rail 1 | track | 12 V supply then; about 12 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.0 A firmware trip (track A), 0.25 A (track B) | n/a | that track is dead; trains stop | power ban; the board of this row is dead | not recorded | TT W001; SYS trip_a |
| A02 | 1 | first command station (dead) J101-2 | main track, rail 2 | track | 12 V supply then; about 12 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.0 A firmware trip (track A), 0.25 A (track B) | n/a | that track is dead; trains stop | power ban; the board of this row is dead | not recorded | TT W002; SYS trip_a |
| A03 | 1 | first command station (dead) J103-1 | programming track, rail 1 | track | 12 V supply then; about 12 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.0 A firmware trip (track A), 0.25 A (track B) | n/a | that track is dead; trains stop | power ban; the board of this row is dead | not recorded | TT W005; SYS trip_a |
| A04 | 1 | first command station (dead) J103-2 | programming track, rail 2 | track | 12 V supply then; about 12 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.0 A firmware trip (track A), 0.25 A (track B) | n/a | that track is dead; trains stop | power ban; the board of this row is dead | not recorded | TT W006; SYS trip_a |
| A05 | 1 | main track rail 2 (bus) | BD20 B1, sense hole in | track | about 12 V DCC | 5.0 A | n/a | block B1 dead | not wired now | not recorded | TT W003; INV bd20_b1 |
| A06 | 1 | BD20 B1, sense hole out | block B1, gapped rail | track | about 12 V DCC | 5.0 A | n/a | block B1 dead | not wired now | not recorded | TT W004; INV bd20_b1 |
| A07 | 1 | BD20 B1 terminal 2 LOGIC | hut 0 Mega D24 | logic | 5 V | 0.25 mA (internal pull-up 20 to 50 kohm) | out open collector, low <= 0.7; in 3.0/1.5 | reads CLEAR, the unsafe side: no presence wire | input with pull-up: CLEAR; not wired now | not recorded | TT W007; DS-BD20; DS-ATM |
| A08 | 1 | BD20 B1 terminal 1 GND | hut 0 Mega GND1 (which GND pin is not recorded) | ground | 0 V | 0.25 mA | n/a | reads CLEAR, the unsafe side | not wired now | not recorded | TT W008 |
| A09 | 1 | hut 0 Mega D33 | resistor 220 ohm, green, end 1 | logic | 5 V | 14.5 mA (range 8.2 to 14.5) | out 4.2/0.9 (20 mA); no threshold, it is a lamp | green light dark | floats, dark | not recorded | TT W009; firmware pin map |
| A10 | 1 | resistor 220 ohm, green, end 2 | green LED anode | logic | 5 V less the resistor drop | 14.5 mA | n/a | green light dark | dark | not recorded | TT W010 |
| A11 | 1 | green LED cathode | hut 0 Mega GND3 (which GND pin is not recorded) | ground | 0 V | 14.5 mA | n/a | green light dark | dark | not recorded | TT W011 |
| A12 | 1 | hut 0 Mega D32 | resistor 220 ohm, red, end 1 | logic | 5 V | 14.5 mA (range 8.2 to 14.5) | out 4.2/0.9 (20 mA); no threshold, it is a lamp | red light dark | floats, dark | not recorded | TT W012; firmware pin map |
| A13 | 1 | resistor 220 ohm, red, end 2 | red LED anode | logic | 5 V less the resistor drop | 14.5 mA | n/a | red light dark | dark | not recorded | TT W013 |
| A14 | 1 | red LED cathode | hut 0 Mega GND3 (which GND pin is not recorded) | ground | 0 V | 14.5 mA | n/a | red light dark | dark | not recorded | TT W014 |
| A15 | 1 | hut 0 Mega D31 | resistor 220 ohm, yellow, end 1 | logic | 5 V | 14.5 mA (range 8.2 to 14.5) | out 4.2/0.9 (20 mA); no threshold, it is a lamp | yellow light dark | floats, dark | not recorded | TT W015; firmware pin map |
| A16 | 1 | resistor 220 ohm, yellow, end 2 | yellow LED anode | logic | 5 V less the resistor drop | 14.5 mA | n/a | yellow light dark | dark | not recorded | TT W016 |
| A17 | 1 | yellow LED cathode | hut 0 Mega GND3 (which GND pin is not recorded) | ground | 0 V | 14.5 mA | n/a | yellow light dark | dark | not recorded | TT W017 |
| A18 | 1 | first Pi (dead) USB-A VBUS | hut 0 Mega USB-B VBUS | power | 5 V | 500 mA (Mega fuse F1) | n/a | link lost; the Mega also lost its supply | port off | UNVERIFIED | SYS pi to mega; INV cable_usb_mega; levels from memory of the USB standard |
| A19 | 1 | first Pi (dead) USB-A D- | hut 0 Mega USB-B D- | data | 3.3 V | small | USB full speed | link lost | port off | UNVERIFIED | SYS pi to mega; INV cable_usb_mega; levels from memory of the USB standard |
| A20 | 1 | first Pi (dead) USB-A D+ | hut 0 Mega USB-B D+ | data | 3.3 V | small | USB full speed | link lost | port off | UNVERIFIED | SYS pi to mega; INV cable_usb_mega; levels from memory of the USB standard |
| A21 | 1 | first Pi (dead) USB-A GND | hut 0 Mega USB-B GND | ground | 0 V | as VBUS | n/a | link lost; the Mega also lost its supply | port off | UNVERIFIED | SYS pi to mega; INV cable_usb_mega; levels from memory of the USB standard |
| A22 | 1 | first Pi (dead) USB-A shell | hut 0 Mega USB-B shell | ground | 0 V | none in service | n/a | no change | port off | UNVERIFIED | SYS pi to mega; INV cable_usb_mega; levels from memory of the USB standard |
| A23 | 1 | first Pi (dead) USB-A VBUS | first command station (dead) USB-C VBUS | power | 5 V | not recorded | n/a | link lost | port off | UNVERIFIED | SYS pi to csb1; INV cable_usb_csb1; levels from memory of the USB standard |
| A24 | 1 | first Pi (dead) USB-A D- | first command station (dead) USB-C D- | data | 3.3 V | small | USB full speed | link lost | port off | UNVERIFIED | SYS pi to csb1; INV cable_usb_csb1; levels from memory of the USB standard |
| A25 | 1 | first Pi (dead) USB-A D+ | first command station (dead) USB-C D+ | data | 3.3 V | small | USB full speed | link lost | port off | UNVERIFIED | SYS pi to csb1; INV cable_usb_csb1; levels from memory of the USB standard |
| A26 | 1 | first Pi (dead) USB-A GND | first command station (dead) USB-C GND | ground | 0 V | as VBUS | n/a | link lost | port off | UNVERIFIED | SYS pi to csb1; INV cable_usb_csb1; levels from memory of the USB standard |
| A27 | 1 | first Pi (dead) USB-A shell | first command station (dead) USB-C shell | ground | 0 V | none in service | n/a | no change | port off | UNVERIFIED | SYS pi to csb1; INV cable_usb_csb1; levels from memory of the USB standard |
| A28 | 1 | first Pi (dead) USB-A VBUS | USB hub 1 upstream VBUS | power | 5 V | 100 mA declared for the hub, plus what hangs on it | n/a | hub and receiver lost | port off | UNVERIFIED | INV usb_hub_1; hub part file |
| A29 | 1 | first Pi (dead) USB-A D- | USB hub 1 upstream D- | data | 3.3 V | small | USB high speed | hub and receiver lost | port off | UNVERIFIED | INV usb_hub_1; hub part file |
| A30 | 1 | first Pi (dead) USB-A D+ | USB hub 1 upstream D+ | data | 3.3 V | small | USB high speed | hub and receiver lost | port off | UNVERIFIED | INV usb_hub_1; hub part file |
| A31 | 1 | first Pi (dead) USB-A GND | USB hub 1 upstream GND | ground | 0 V | as VBUS | n/a | hub and receiver lost | port off | UNVERIFIED | INV usb_hub_1; hub part file |
| A32 | 1 | USB hub 1 port 1 VBUS | Unifying receiver VBUS | power | 5 V | 98 mA declared | n/a | keyboard and mouse lost | port off | plugs straight in | receiver part file |
| A33 | 1 | USB hub 1 port 1 D- | Unifying receiver D- | data | 3.3 V | small | USB full speed | keyboard and mouse lost | port off | plugs straight in | receiver part file |
| A34 | 1 | USB hub 1 port 1 D+ | Unifying receiver D+ | data | 3.3 V | small | USB full speed | keyboard and mouse lost | port off | plugs straight in | receiver part file |
| A35 | 1 | USB hub 1 port 1 GND | Unifying receiver GND | ground | 0 V | as VBUS | n/a | keyboard and mouse lost | port off | plugs straight in | receiver part file |
| A36 | 1 | Grove 125 kHz reader yellow TX | hut 0 Mega D17 (RX2), or D19 on the bench sketch | data | 5 V, output level not published | small | out UNVERIFIED; in 3.0/1.5 | no tag read | not connected (to be removed, D-341) | Grove lead, size UNVERIFIED | TT header note; INV rfid_1 |
| A37 | 1 | Grove 125 kHz reader white RX | hut 0 Mega nothing | data | UNVERIFIED | small | n/a | no tag read | not connected (to be removed, D-341) | Grove lead, size UNVERIFIED | grove part file |
| A38 | 1 | Grove 125 kHz reader red VCC | hut 0 Mega 5 V | power | 4.75 to 5.25 V | not published | n/a | no tag read | not connected (to be removed, D-341) | Grove lead, size UNVERIFIED | grove part file |
| A39 | 1 | Grove 125 kHz reader black GND | hut 0 Mega GND | ground | 0 V | not published | n/a | no tag read | not connected (to be removed, D-341) | Grove lead, size UNVERIFIED | grove part file |
| A40 | 1 | old Pi supply + (USB-C) | first Pi (dead) USB-C VBUS | power | 5.1 V | 5 A detected | n/a | Pi dead | needs checks before reuse | UNVERIFIED | Pi part file; INV psu_pi |
| A41 | 1 | old Pi supply 0 V | first Pi (dead) USB-C GND | ground | 0 V | 5 A | n/a | Pi dead | needs checks before reuse | UNVERIFIED | INV psu_pi |
| A42 | 1 | old 12 V supply + (barrel centre) | first command station (dead) J201-1 | power | 12 V DC | rating not recorded | n/a | track dead | needs checks before reuse | UNVERIFIED | SYS psu_csb1; INV psu_csb1 |
| A43 | 1 | old 12 V supply 0 V (sleeve) | first command station (dead) J201-2 | ground | 0 V | rating not recorded | n/a | track dead | needs checks before reuse | UNVERIFIED | SYS psu_csb1 |
| A44 | 1 | first Pi (dead) micro-HDMI (moulded cable, 19 contacts, one row) | display HDMI | data | 5 V on one contact, rest UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture; with a 3-prong display cord the shell is the earth path of the 2026-12-15 fault | off | moulded cable | INV cable_hdmi |

### B. Stage 0: hut 0 with its lamp and the Pi temperature bar (planned next on hut 0)

Lamp wires are A09 to A17. The bar is on main (kitt_mega 2, not flashed). The oval definition leaves the bar out of its scope, main keeps it.

| id | count | from | to | kind | voltage | worst current | logic level (out, in) | a broken wire | at reset or start | wire mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B01 | 1 | hut 0 supply + (5.5 x 2.1 mm plug, centre) | hut 0 Mega barrel jack centre | power | 9 V DC proposed (Mega takes 7 to 12 V) | 0.09 A | n/a | Mega off, or it falls back on the isolator 5 V (100 mA) | off until plugged in | supply lead | OV 4.2, 4.5; PA-43 |
| B02 | 1 | hut 0 supply 0 V (sleeve) | hut 0 Mega barrel jack sleeve | ground | 0 V | 0.09 A | n/a | as B01 | off until plugged in | supply lead | OV 4.2 |
| B03 | 1 | 5 V feed for the bar board (from the 5 V accessory supply), ribbon pin 1 | face board VCC | power | 5 V | 56 mA for ten lights | n/a | bar dark | n/a | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B04 | 1 | hut 0 Mega D20 SDA, ribbon pin 2 | PCA9685 SDA | data | 5 V | 3 mA at most | bus low <= 0.4 V at 3 mA; PCA9685 in 3.5/1.5; Mega in 3.5/1.5 (I2C) | bar goes dark after a fault line (OE released) | pins float: OE pulled high, bar dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B05 | 1 | hut 0 Mega GND, ribbon pin 3 | face board GND | ground | 0 V | part of 56 mA | n/a | second ground on pin 5 carries it | n/a | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B06 | 1 | hut 0 Mega D21 SCL, ribbon pin 4 | PCA9685 SCL | data | 5 V | 3 mA at most | bus low <= 0.4 V at 3 mA; PCA9685 in 3.5/1.5; Mega in 3.5/1.5 (I2C) | as SDA | pins float: OE pulled high, bar dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B07 | 1 | hut 0 Mega GND, ribbon pin 5 | face board GND | ground | 0 V | part of 56 mA | n/a | ground on pin 3 carries it | n/a | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B08 | 1 | hut 0 Mega D5, ribbon pin 6 | PCA9685 OE | logic | 5 V | 5 mA into a 1 kohm pull-up | out 4.2/0.9 (20 mA); OE in 3.5/1.5 | pull-up at the board wins: dark | pins float: OE pulled high, bar dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B09 | 1 | hut 0 Mega D33 (after or before its 220 ohm: not recorded), ribbon pin 7 | lamp green on the face | logic | 5 V | 14.5 mA | out 4.2/0.9 (20 mA) | green dark | dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B10 | 1 | hut 0 Mega D32, ribbon pin 8 | lamp red on the face | logic | 5 V | 14.5 mA | out 4.2/0.9 (20 mA) | red dark | dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B11 | 1 | hut 0 Mega D31, ribbon pin 9 | lamp yellow on the face | logic | 5 V | 14.5 mA | out 4.2/0.9 (20 mA) | yellow dark | dark | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B12 | 1 | spare, ribbon pin 10 | spare | n/a | n/a | n/a | n/a | none | n/a | 2 x 5 ribbon, AWG not recorded | PBAR; DS-PCA; DS-ATM |
| B13 | 1 | face board VCC | OE pull-up, about 1 kohm, to PCA9685 OE | logic | 5 V | 5 mA against the board pull-down of 10 kohm | gives 4.5 V; OE in 3.5/1.5 | OE pulled low by the board: bar stays on with its last picture | high = dark | on the board | PBAR; hardware-reference.md |
| B14 | 1 | PCA9685 (0x43) CH0 | resistor 1, 470 ohm to 1 kohm | logic | 5 V | 4 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 1 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_1 |
| B15 | 1 | resistor 1 | bar LED 1 (blue) anode | logic | 5 V less the resistor drop | 4 mA at 470 ohm (10 mA source limit) | n/a | light 1 dark | dark | UNVERIFIED | PBAR |
| B16 | 1 | bar LED 1 cathode | face board GND | ground | 0 V | 4 mA at 470 ohm (10 mA source limit) | n/a | light 1 dark | dark | UNVERIFIED | PBAR |
| B17 | 1 | PCA9685 (0x43) CH1 | resistor 2, 470 ohm to 1 kohm | logic | 5 V | 4 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 2 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_2 |
| B18 | 1 | resistor 2 | bar LED 2 (blue) anode | logic | 5 V less the resistor drop | 4 mA at 470 ohm (10 mA source limit) | n/a | light 2 dark | dark | UNVERIFIED | PBAR |
| B19 | 1 | bar LED 2 cathode | face board GND | ground | 0 V | 4 mA at 470 ohm (10 mA source limit) | n/a | light 2 dark | dark | UNVERIFIED | PBAR |
| B20 | 1 | PCA9685 (0x43) CH2 | resistor 3, 470 ohm to 1 kohm | logic | 5 V | 6 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 3 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_3 |
| B21 | 1 | resistor 3 | bar LED 3 (green) anode | logic | 5 V less the resistor drop | 6 mA at 470 ohm (10 mA source limit) | n/a | light 3 dark | dark | UNVERIFIED | PBAR |
| B22 | 1 | bar LED 3 cathode | face board GND | ground | 0 V | 6 mA at 470 ohm (10 mA source limit) | n/a | light 3 dark | dark | UNVERIFIED | PBAR |
| B23 | 1 | PCA9685 (0x43) CH3 | resistor 4, 470 ohm to 1 kohm | logic | 5 V | 6 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 4 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_4 |
| B24 | 1 | resistor 4 | bar LED 4 (green) anode | logic | 5 V less the resistor drop | 6 mA at 470 ohm (10 mA source limit) | n/a | light 4 dark | dark | UNVERIFIED | PBAR |
| B25 | 1 | bar LED 4 cathode | face board GND | ground | 0 V | 6 mA at 470 ohm (10 mA source limit) | n/a | light 4 dark | dark | UNVERIFIED | PBAR |
| B26 | 1 | PCA9685 (0x43) CH4 | resistor 5, 470 ohm to 1 kohm | logic | 5 V | 6.2 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 5 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_5 |
| B27 | 1 | resistor 5 | bar LED 5 (yellow) anode | logic | 5 V less the resistor drop | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 5 dark | dark | UNVERIFIED | PBAR |
| B28 | 1 | bar LED 5 cathode | face board GND | ground | 0 V | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 5 dark | dark | UNVERIFIED | PBAR |
| B29 | 1 | PCA9685 (0x43) CH5 | resistor 6, 470 ohm to 1 kohm | logic | 5 V | 6.2 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 6 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_6 |
| B30 | 1 | resistor 6 | bar LED 6 (yellow) anode | logic | 5 V less the resistor drop | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 6 dark | dark | UNVERIFIED | PBAR |
| B31 | 1 | bar LED 6 cathode | face board GND | ground | 0 V | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 6 dark | dark | UNVERIFIED | PBAR |
| B32 | 1 | PCA9685 (0x43) CH6 | resistor 7, 470 ohm to 1 kohm | logic | 5 V | 6.2 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 7 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_7 |
| B33 | 1 | resistor 7 | bar LED 7 (yellow) anode | logic | 5 V less the resistor drop | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 7 dark | dark | UNVERIFIED | PBAR |
| B34 | 1 | bar LED 7 cathode | face board GND | ground | 0 V | 6.2 mA at 470 ohm (10 mA source limit) | n/a | light 7 dark | dark | UNVERIFIED | PBAR |
| B35 | 1 | PCA9685 (0x43) CH7 | resistor 8, 470 ohm to 1 kohm | logic | 5 V | 6.4 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 8 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_8 |
| B36 | 1 | resistor 8 | bar LED 8 (red) anode | logic | 5 V less the resistor drop | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 8 dark | dark | UNVERIFIED | PBAR |
| B37 | 1 | bar LED 8 cathode | face board GND | ground | 0 V | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 8 dark | dark | UNVERIFIED | PBAR |
| B38 | 1 | PCA9685 (0x43) CH8 | resistor 9, 470 ohm to 1 kohm | logic | 5 V | 6.4 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 9 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_9 |
| B39 | 1 | resistor 9 | bar LED 9 (red) anode | logic | 5 V less the resistor drop | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 9 dark | dark | UNVERIFIED | PBAR |
| B40 | 1 | bar LED 9 cathode | face board GND | ground | 0 V | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 9 dark | dark | UNVERIFIED | PBAR |
| B41 | 1 | PCA9685 (0x43) CH9 | resistor 10, 470 ohm to 1 kohm | logic | 5 V | 6.4 mA at 470 ohm (10 mA source limit) | out >= 4.0 V at 10 mA, VDD 4.5 V; lamp load | light 10 dark | output low, dark | UNVERIFIED | PBAR; DS-PCA; INV pi_temp_led_10 |
| B42 | 1 | resistor 10 | bar LED 10 (red) anode | logic | 5 V less the resistor drop | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 10 dark | dark | UNVERIFIED | PBAR |
| B43 | 1 | bar LED 10 cathode | face board GND | ground | 0 V | 6.4 mA at 470 ohm (10 mA source limit) | n/a | light 10 dark | dark | UNVERIFIED | PBAR |

### C. Stage 1: the oval as designed, shared part (command station, booster, Pi, supplies, CAN)

Two EX-CSB1 (ordered). Mains cords and moulded cables are one row each: they are bought whole.

| id | count | from | to | kind | voltage | worst current | logic level (out, in) | a broken wire | at reset or start | wire mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 1 | wall outlet, half 1 (moulded cord) | always-on bar, 8 outlets | power | 120 V AC | 0.95 A (calculated from 114.5 W; display and bench PC not counted) | n/a | Pi, hut 0 and nodes off; trains: see OV 9.2 | live | cord; 14 AWG or as listed, not read | OV 4.1 |
| C002 | 1 | wall outlet, half 2 (moulded cord) | TRACK POWER STOP (part not confirmed) | power | 120 V AC | 1.25 A of 9 A | n/a | track dead | off until ON is pressed (to be proven) | 2.08 (14), maker page | OV 4.1, item 3 |
| C003 | 1 | TRACK POWER STOP, its one socket | two-outlet tap | power | 120 V AC | 1.25 A | n/a | track dead | off | plugs in | OV 4.1, item 4 |
| C004 | 1 | always-on bar | Pi 27 W supply (cord or plug-top) | power | 120 V AC | 0.25 A at 25.5 W | n/a | Pi 27 W supply off | live | moulded | OV 4.1 |
| C005 | 1 | always-on bar | display (cord or plug-top) | power | 120 V AC | label not read | n/a | display off | live | moulded | OV 4.1 |
| C006 | 1 | always-on bar | hut 0 9 V supply (cord or plug-top) | power | 120 V AC | 0.1 A at 9 W | n/a | hut 0 9 V supply off | live | moulded | OV 4.1 |
| C007 | 2 | always-on bar | PSU-A, PSU-B C14 inlet (C13 cord, on no order) | power | 120 V AC | 1.0 A each at 115 V full load; 35 A for an instant at switch-on | n/a | two nodes off, their blocks count occupied | live | cord | PS gst40a12; OV 4.1 |
| C008 | 2 | two-outlet tap | 15 V kit supplies 1 and 2 | power | 120 V AC | 0.63 A each at 75 W | n/a | that board off, its districts dead | off with the stop | supply part unknown | OV 4.1 |
| C009 | 1 | kit supply 1 + (barrel centre; polarity to be read) | command station J201-1 | power | 15 V DC (jack 24 V, 5 A) | 3.40 A of 5 A | n/a | command station off, its districts dead | track outputs off until commanded (KITT build, not written) | supply lead, uncut | OV 4.2, 6.1, 6.2; CSB1 part file |
| C010 | 1 | kit supply 1 0 V (sleeve) | command station J201-2 | ground | 0 V, must float | 3.40 A of 5 A | n/a | command station off, its districts dead | as above | supply lead, uncut | OV 4.2 |
| C011 | 1 | kit supply 2 + (barrel centre; polarity to be read) | booster J201-1 | power | 15 V DC (jack 24 V, 5 A) | 4.15 A of 5 A | n/a | booster off, its districts dead | track outputs off until commanded (KITT build, not written) | supply lead, uncut | OV 4.2, 6.1, 6.2; CSB1 part file |
| C012 | 1 | kit supply 2 0 V (sleeve) | booster J201-2 | ground | 0 V, must float | 4.15 A of 5 A | n/a | booster off, its districts dead | as above | supply lead, uncut | OV 4.2 |
| C013 | 1 | command station J101-1 (green plug), red | TS-MAIN pos. 1 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A trip; 6 A or more peak | n/a | CS-MAIN dead: curves and turnouts, RailSync lost, booster off | off | 1.31 (16), tail 0.82 (18) if it will not enter the plug | OV 6.1; plug takes 16 to 28 AWG |
| C014 | 1 | command station J101-2, black | TS-MAIN pos. 4 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | as red | off | 1.31 (16) | OV 6.1 |
| C015 | 1 | TS-MAIN pos. 1, red | CS-MAIN west arm red | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | west curve and its two DCC-A taps dead | off | 1.31 (16), 2.45 m | OV 6.1 |
| C016 | 1 | TS-MAIN pos. 4, black | CS-MAIN west arm black | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | west curve and its two DCC-A taps dead | off | 1.31 (16), 2.45 m | OV 6.1 |
| C017 | 1 | TS-MAIN pos. 2, red | CS-MAIN east arm red | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | east curve and its two DCC-A taps dead | off | 1.31 (16), 2.45 m | OV 6.1 |
| C018 | 1 | TS-MAIN pos. 5, black | CS-MAIN east arm black | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | east curve and its two DCC-A taps dead | off | 1.31 (16), 2.45 m | OV 6.1 |
| C019 | 1 | TS-MAIN pos. 2, red | RailSync resistor 1.8 kohm, end 1 | logic | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.2 mA | n/a | booster loses RailSync and switches A1 and A2 off after 100 ms | off | resistor lead | OV 4.6, 6.1 |
| C020 | 1 | RailSync resistor, end 2 (TS-MAIN pos. 6) | booster J110, one pin (which: record it) | logic | 15 V less the resistor | 5.2 mA | TLP2361 input current; sheet not read (404) | A1 and A2 off after 100 ms | off | 0.33 (22) twisted, under 0.5 m | OV 6.1, 6.2, U-5 |
| C021 | 1 | TS-MAIN pos. 5, black | booster J110, other pin | logic | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 5.2 mA | as above | A1 and A2 off after 100 ms | off | 0.33 (22) twisted | OV 6.1 |
| C022 | 1 | command station J103-1 | TS-PROG red | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 0.25 A trip | n/a | programming track dead | off | 0.52 (20) | OV 6.1 |
| C023 | 1 | command station J103-2 | TS-PROG black | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 0.25 A | n/a | programming track dead | off | 0.52 (20) | OV 6.1 |
| C024 | 1 | TS-PROG red | programming track, one rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 0.25 A | n/a | programming track dead | off | 0.52 (20) | OV 6.1 |
| C025 | 1 | TS-PROG black | programming track, other rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 0.25 A | n/a | programming track dead | off | 0.52 (20) | OV 6.1 |
| C026 | 1 | booster J101-1 (green plug), red | TS-A1 red | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A trip | n/a | district A1 dead | off without RailSync | 1.31 (16) | OV 6.2 |
| C027 | 1 | booster J101-2 (green plug), black | TS-A1 black | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A trip | n/a | district A1 dead | off without RailSync | 1.31 (16) | OV 6.2 |
| C028 | 1 | TS-A1 red | A1 bus red, tee at mid-straight | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | district A1 dead | off | 1.31 (16), 1.7 m | OV 6.1, 6.2 |
| C029 | 1 | TS-A1 black | A1 bus black, tee at mid-straight | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | district A1 dead | off | 1.31 (16), 1.7 m | OV 6.1, 6.2 |
| C030 | 1 | booster J103-1 (green plug), red | TS-A2 red | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A trip | n/a | district A2 dead | off without RailSync; plug stays out until the B5/B6 shorts are fixed (D-323) | 1.31 (16) | OV 6.2 |
| C031 | 1 | booster J103-2 (green plug), black | TS-A2 black | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A trip | n/a | district A2 dead | off without RailSync; plug stays out until the B5/B6 shorts are fixed (D-323) | 1.31 (16) | OV 6.2 |
| C032 | 1 | TS-A2 red | A2 bus red, tee at mid-straight | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | district A2 dead | off | 1.31 (16), 1.7 m | OV 6.1, 6.2 |
| C033 | 1 | TS-A2 black | A2 bus black, tee at mid-straight | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | district A2 dead | off | 1.31 (16), 1.7 m | OV 6.1, 6.2 |
| C034 | 1 | CS-MAIN west arm bus red | block B1 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | B1 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 in hand |
| C035 | 1 | CS-MAIN west arm bus black | block B1 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | B1 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C036 | 1 | CS-MAIN east arm bus red | block B2 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | B2 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 in hand |
| C037 | 1 | CS-MAIN east arm bus black | block B2 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 3.0 A | n/a | B2 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C038 | 1 | A1 bus red | block B3 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B3 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 in hand |
| C039 | 1 | A1 bus black | block B3 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B3 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C040 | 1 | A1 bus red | block B4 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B4 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 in hand or to buy: counts disagree |
| C041 | 1 | A1 bus black | block B4 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B4 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C042 | 1 | A2 bus red | block B5 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B5 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 to buy |
| C043 | 1 | A2 bus black | block B5 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B5 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C044 | 1 | A2 bus red | block B6 red (inner) rail, once through the hole of its BD20 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B6 dead; the detector reads clear, so the node must judge by the district and self-test | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2, 5 L13; D-213; BD20 to buy |
| C045 | 1 | A2 bus black | block B6 black (outer) rail | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 2.0 A | n/a | B6 dead; detector reads clear | off | 0.52 (20), 0.3 to 0.6 m | OV 2.2; installation.md |
| C046 | 8 | Peco turnout, point blade | its stock rail (closure rail bond) | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | loco current, up to the trip | n/a | blade may lose power; loco stalls | n/a | 0.20 (24) | OV item 12; D-567 |
| C047 | 8 | bus red at the box (strip pos. 1) | tap fuse, end 1 (part TO SELECT) | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 14 mA in service; 94 to 118 mA with 120 V on the rails | n/a | that DCC proof is lost: node reports the district dead | dead with the track | 0.33 (22) twisted, under 0.5 m | OV item 6b, 4.6, 5 L9, L10; four DCC-A, four DCC-B |
| C048 | 8 | tap fuse, end 2 (pos. 2) | resistor 510 ohm no. 1 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 14 mA in service; 94 to 118 mA with 120 V on the rails | n/a | as above | dead with the track | 0.33 (22) twisted, under 0.5 m | OV item 6b, 4.6, 5 L9, L10; four DCC-A, four DCC-B |
| C049 | 8 | resistor no. 1 (pos. 3) | node DCC plug pin 1 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 14 mA in service; 94 to 118 mA with 120 V on the rails | n/a | as above | dead with the track | 0.33 (22) twisted, under 0.5 m | OV item 6b, 4.6, 5 L9, L10; four DCC-A, four DCC-B |
| C050 | 8 | bus black (pos. 4) | resistor 510 ohm no. 2 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 14 mA in service; 94 to 118 mA with 120 V on the rails | n/a | as above | dead with the track | 0.33 (22) twisted, under 0.5 m | OV item 6b, 4.6, 5 L9, L10; four DCC-A, four DCC-B |
| C051 | 8 | resistor no. 2 (pos. 5) | node DCC plug pin 2 | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | 14 mA in service; 94 to 118 mA with 120 V on the rails | n/a | as above | dead with the track | 0.33 (22) twisted, under 0.5 m | OV item 6b, 4.6, 5 L9, L10; four DCC-A, four DCC-B |
| C052 | 3 | Pi USB-A socket 1, 2 or 3, VBUS | isolator 1, 2 or 3 (Adafruit 2107), Micro-B VBUS | power | 5 V | 0.30 A derived at full isolated load (three: 0.90 A of the 1.6 A limit) | n/a | that link lost; trains stop by the Pi-alive rule on link 1 | Pi port rules | moulded lead, 1 m (ordered) | OV 4.4, 5 L1 to L3 |
| C053 | 3 | Pi USB-A socket 1, 2 or 3, D- | isolator 1, 2 or 3 (Adafruit 2107), Micro-B D- | data | 3.3 V | small | USB full speed, switch on FULL | that link lost; trains stop by the Pi-alive rule on link 1 | Pi port rules | moulded lead, 1 m (ordered) | OV 4.4, 5 L1 to L3 |
| C054 | 3 | Pi USB-A socket 1, 2 or 3, D+ | isolator 1, 2 or 3 (Adafruit 2107), Micro-B D+ | data | 3.3 V | small | USB full speed, switch on FULL | that link lost; trains stop by the Pi-alive rule on link 1 | Pi port rules | moulded lead, 1 m (ordered) | OV 4.4, 5 L1 to L3 |
| C055 | 3 | Pi USB-A socket 1, 2 or 3, GND | isolator 1, 2 or 3 (Adafruit 2107), Micro-B GND | ground | 0 V | 0.30 A derived at full isolated load (three: 0.90 A of the 1.6 A limit) | n/a | that link lost; trains stop by the Pi-alive rule on link 1 | Pi port rules | moulded lead, 1 m (ordered) | OV 4.4, 5 L1 to L3 |
| C056 | 3 | Pi USB-A socket 1, 2 or 3, shell | isolator 1, 2 or 3 (Adafruit 2107), Micro-B shell | ground | 0 V | none in service | n/a | no change | Pi port rules | moulded lead, 1 m (ordered) | OV 4.4, 5 L1 to L3 |
| C057 | 1 | isolator 1 USB-A VBUS | nothing: conductor absent on purpose | power | 5 V isolated, 100 mA | 0 | n/a | intended state; a normal A to C lead here keeps the board alive after a stop | n/a | lead to be made | OV item 17; D-686; the A to C cable in hand is a normal one |
| C058 | 1 | isolator 1 USB-A D- | command station J114 USB-C D- | data | 3.3 V | small | USB full speed, CH340C | link 1 lost, trains stop | board keeps running | lead to be made, 0.5 m | OV item 17, 6.1 |
| C059 | 1 | isolator 1 USB-A D+ | command station J114 USB-C D+ | data | 3.3 V | small | USB full speed, CH340C | link 1 lost, trains stop | board keeps running | lead to be made, 0.5 m | OV item 17, 6.1 |
| C060 | 1 | isolator 1 USB-A GND | command station J114 USB-C GND | ground | 0 V | small | n/a | link 1 lost, trains stop | board keeps running | lead to be made, 0.5 m | OV item 17, 6.1 |
| C061 | 1 | isolator 1 USB-A shell | command station J114 USB-C shell | ground | 0 V | small | n/a | no change | board keeps running | lead to be made, 0.5 m | OV item 17, 6.1 |
| C062 | 1 | isolator 2 USB-A VBUS | CAN adapter SH-C30G USB-B VBUS | power | 5 V | not published; limit 97 mA | n/a | Pi hears no node: all blocks occupied, stop | listen-only must be set at each start | moulded, 1 m, comes with it | OV 5 L2, U-17; DS-C30G |
| C063 | 1 | isolator 2 USB-A D- | CAN adapter SH-C30G USB-B D- | data | 3.3 V | small | USB full speed | Pi hears no node: all blocks occupied, stop | listen-only must be set at each start | moulded, 1 m, comes with it | OV 5 L2, U-17; DS-C30G |
| C064 | 1 | isolator 2 USB-A D+ | CAN adapter SH-C30G USB-B D+ | data | 3.3 V | small | USB full speed | Pi hears no node: all blocks occupied, stop | listen-only must be set at each start | moulded, 1 m, comes with it | OV 5 L2, U-17; DS-C30G |
| C065 | 1 | isolator 2 USB-A GND | CAN adapter SH-C30G USB-B GND | ground | 0 V | not published; limit 97 mA | n/a | Pi hears no node: all blocks occupied, stop | listen-only must be set at each start | moulded, 1 m, comes with it | OV 5 L2, U-17; DS-C30G |
| C066 | 1 | isolator 2 USB-A shell | CAN adapter SH-C30G USB-B shell | ground | 0 V | none in service | n/a | no change | listen-only must be set at each start | moulded, 1 m, comes with it | OV 5 L2, U-17; DS-C30G |
| C067 | 1 | isolator 3 USB-A VBUS | hut 0 Mega USB-B VBUS | power | 5 V | near 0 while the 9 V supply is on; up to 100 mA limit if it fails | n/a | lamp shows red flashing after 3 s | Mega resets when the port opens | new A to B lead, 1 m, to buy | OV 5 L3, item 18; PA-43 |
| C068 | 1 | isolator 3 USB-A D- | hut 0 Mega USB-B D- | data | 3.3 V | small | USB full speed | lamp shows red flashing after 3 s | Mega resets when the port opens | new A to B lead, 1 m, to buy | OV 5 L3, item 18; PA-43 |
| C069 | 1 | isolator 3 USB-A D+ | hut 0 Mega USB-B D+ | data | 3.3 V | small | USB full speed | lamp shows red flashing after 3 s | Mega resets when the port opens | new A to B lead, 1 m, to buy | OV 5 L3, item 18; PA-43 |
| C070 | 1 | isolator 3 USB-A GND | hut 0 Mega USB-B GND | ground | 0 V | near 0 while the 9 V supply is on; up to 100 mA limit if it fails | n/a | lamp shows red flashing after 3 s | Mega resets when the port opens | new A to B lead, 1 m, to buy | OV 5 L3, item 18; PA-43 |
| C071 | 1 | isolator 3 USB-A shell | hut 0 Mega USB-B shell | ground | 0 V | none in service | n/a | no change | Mega resets when the port opens | new A to B lead, 1 m, to buy | OV 5 L3, item 18; PA-43 |
| C072 | 1 | Pi USB-A socket 4 VBUS | wired keyboard VBUS | power | 5 V | 0.10 A (estimate) | n/a | no keyboard | port on | fixed lead | OV item 21, 4.4 |
| C073 | 1 | Pi USB-A socket 4 D- | wired keyboard D- | data | 3.3 V | small | USB low speed | no keyboard | port on | fixed lead | OV item 21, 4.4 |
| C074 | 1 | Pi USB-A socket 4 D+ | wired keyboard D+ | data | 3.3 V | small | USB low speed | no keyboard | port on | fixed lead | OV item 21, 4.4 |
| C075 | 1 | Pi USB-A socket 4 GND | wired keyboard GND | ground | 0 V | 0.10 A (estimate) | n/a | no keyboard | port on | fixed lead | OV item 21, 4.4 |
| C076 | 1 | Pi supply + (fixed USB-C lead) | Pi USB-C VBUS | power | 5.1 V | 5.0 A | n/a | Pi off, trains stop | Pi starts | 1.04 (17), 1.2 m | DS-27W |
| C077 | 1 | Pi supply 0 V | Pi USB-C GND | ground | 0 V | 5.0 A | n/a | Pi off, trains stop | Pi starts | 1.04 (17) | DS-27W |
| C078 | 1 | Pi supply CC (power negotiation) | Pi USB-C CC | data | UNVERIFIED | small | UNVERIFIED | Pi limits its USB sockets to 0.6 A | 5 A profile asked at start | fixed lead | OV 4.4; pin name from memory |
| C079 | 1 | Pi FAN connector FAN_5V | Active Cooler, same contact | power | 5 V | not published; shares the 1.6 A of the USB sockets | n/a | fan stops or runs unseen; Pi slows itself at 80 C | fan off | cooler lead | Pi part file; OV 4.4 |
| C080 | 1 | Pi FAN connector FAN_PWM | Active Cooler, same contact | logic | 3.3 V | small | UNVERIFIED | fan stops or runs unseen; Pi slows itself at 80 C | fan off | cooler lead | Pi part file; OV 4.4 |
| C081 | 1 | Pi FAN connector FAN_GND | Active Cooler, same contact | ground | 0 V | not published; shares the 1.6 A of the USB sockets | n/a | fan stops or runs unseen; Pi slows itself at 80 C | fan off | cooler lead | Pi part file; OV 4.4 |
| C082 | 1 | Pi FAN connector FAN_TACH | Active Cooler, same contact | logic | 3.3 V | small | UNVERIFIED | fan stops or runs unseen; Pi slows itself at 80 C | fan off | cooler lead | Pi part file; OV 4.4 |
| C083 | 1 | Pi PCIe connector J20 (flat cable, 16 contacts, one row) | M.2 HAT+ | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no SSD, Pi does not start from it | n/a | flat cable, supplied | D-401; HAT sheet not read |
| C084 | 1 | M.2 HAT+ slot (one row) | NVMe SSD from the first Pi | data | 3.3 V | up to 3 A offered by the HAT; SSD draw not read | UNVERIFIED | Pi does not start | n/a | slot | audit P-3; drive length against 2230/2242 not measured |
| C085 | 1 | Pi micro-HDMI (moulded cable, one row) | display HDMI | data | 5 V on one contact, rest UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture | n/a | moulded, to buy | OV item 22, 4.7 |
| C086 | 2 | command station and booster J111 GND | their OLED display, same contact | ground | 0 V | not published | n/a | display dark; no effect on trains | n/a | plugs in | OV 6.1; CSB1 part file |
| C087 | 2 | command station and booster J111 V+ | their OLED display, same contact | power | 3.3 V | not published | n/a | display dark; no effect on trains | n/a | plugs in | OV 6.1; CSB1 part file |
| C088 | 2 | command station and booster J111 SCL | their OLED display, same contact | data | 3.3 V | not published | 3.3 V I2C both sides | display dark; no effect on trains | n/a | plugs in | OV 6.1; CSB1 part file |
| C089 | 2 | command station and booster J111 SDA | their OLED display, same contact | data | 3.3 V | not published | 3.3 V I2C both sides | display dark; no effect on trains | n/a | plugs in | OV 6.1; CSB1 part file |
| C090 | 1 | CAN adapter terminal CAN_H (order printed two ways on the maker page) | breakout screw 1 | data | CAN, 2 to 3.5 V nominal (memory) | under 75 mA | ISO 11898 levels, sheet of the adapter gives none | all nodes lost to the Pi: full stop | silent (listen-only) | 0.2 m, size not chosen | OV 6.5, 5 L11; DS-C30G |
| C091 | 1 | CAN adapter terminal CAN_L (order printed two ways on the maker page) | breakout screw 2 | data | CAN | under 75 mA | ISO 11898 levels, sheet of the adapter gives none | all nodes lost: full stop | silent (listen-only) | 0.2 m, size not chosen | OV 6.5, 5 L11; DS-C30G |
| C092 | 1 | CAN adapter terminal isolated GND (order printed two ways on the maker page) | breakout screws 3 and 6 | ground | 0 V of the bus | 0 | n/a | link may work or fail: errors | silent (listen-only) | 0.2 m, size not chosen | OV 6.5, 5 L11; DS-C30G |
| C093 | 1 | CAN adapter terminal isolated +5 V (order printed two ways on the maker page) | nothing, left open | power | 5 V | 0 | n/a | intended state | silent (listen-only) | 0.2 m, size not chosen | OV 6.5, 5 L11; DS-C30G |
| C094 | 1 | CAN adapter 120 ohm (switching method not published) | CAN_H to CAN_L at the first end | data | CAN | 25 mA at 3 V (calculated) | n/a | reflections; bus may fail | as shipped: unknown | inside | OV 5; U-17 |
| C095 | 4 | Cat5e lead pin 1 CAN_H (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 1 | data | CAN | 73 mA for a dominant bit | ISO1042 bus side | nodes beyond the break lost: their blocks occupied, stop | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C096 | 4 | Cat5e lead pin 2 CAN_L (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 2 | data | CAN | 73 mA for a dominant bit | ISO1042 bus side | as pin 1 | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C097 | 4 | Cat5e lead pin 3 CAN_GND (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 3 | ground | 0 V or none | 0 | n/a | pin 6 still carries it | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C098 | 4 | Cat5e lead pin 6 CAN_GND (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 6 | ground | 0 V or none | 0 | n/a | pin 3 still carries it | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C099 | 4 | Cat5e lead pin 4 passed through, joined to nothing (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 4 | data | 0 V or none | 0 | n/a | none | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C100 | 4 | Cat5e lead pin 5 passed through, joined to nothing (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 5 | data | 0 V or none | 0 | n/a | none | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C101 | 4 | Cat5e lead pin 7 passed through, joined to nothing (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 7 | data | 0 V or none | 0 | n/a | none | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C102 | 4 | Cat5e lead pin 8 passed through, joined to nothing (RJ45): adapter to TC-01, TC-01 to 02, 02 to 03, 03 to 04 | next RJ45 pin 8 | data | 0 V or none | 0 | n/a | none | recessive | 0.20 (24), from memory of Cat5e | OV 5 L11, item 53 |
| C103 | 1 | terminator plug pin 1 (TC-04 "out") | 120 ohm, 0.25 W | data | CAN | 25 mA at 3 V (calculated) | n/a | reflections; bus may fail | n/a | plug, to be made | OV item 54 |
| C104 | 1 | terminator plug pin 2 | 120 ohm, other end | data | CAN | 25 mA | n/a | as above | n/a | plug | OV item 54 |
| C105 | 2 | PSU-A, PSU-B + (P1J plug centre) | barrel to screw adapter + | power | 12 V | 2.68 A of 3.34 A (two nodes at 1.34 A) | n/a | two nodes off | on when plugged in | 1.31 (16), 1 m, supply lead | PS gst40a12; OV 4.2; plug rating not printed |
| C106 | 2 | PSU-A, PSU-B 0 V (sleeve) | adapter 0 V | ground | 0 V, must float | 2.68 A | n/a | two nodes off | on | 1.31 (16) | PS gst40a12 |
| C107 | 2 | adapter + | 2-way fuse block, feed | power | 12 V | 2.68 A | n/a | two nodes off | on | size not chosen | OV item 45a, 52 |
| C108 | 4 | fuse block, 2 A fast fuse out | node 12 V plug pin 1 (5.08 mm) | power | 12 V | 1.34 A (67 % of the fuse) | n/a | node off: its blocks occupied, points held by the spring, frog dead | on | 0.82 (18), up to 3 m | OV 4.2, 4.3 |
| C109 | 4 | adapter 0 V | node 12 V plug pin 2 | ground | 0 V | 1.34 A | n/a | node off, as above | on | 0.82 (18), up to 3 m | OV 4.2 |

### D. Stage 1: inside and around one turnout node (count 4 unless noted)

One row stands for the same wire in each of the four boxes TC-01 to TC-04. The board is not laid out, so wires on the board have no size. H/L figures: out = lowest high / highest low, in = needed high / allowed low, in volts at 5 V.

| id | count | from | to | kind | voltage | worst current | logic level (out, in) | a broken wire | at reset or start | wire mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D001 | 4 | 12 V plug pin 1 | reverse-polarity diode anode (Schottky 3 A, TO SELECT) | power | 12 V | 1.34 A | n/a | node off | on | on the node board, size not chosen | OV item 47 |
| D002 | 4 | diode cathode | OKI-78SR no. 1 (logic) pin 1 VIN | power | about 11.6 V (7 to 36 V allowed) | up to 0.73 A at full load | n/a | logic rail off | on | on the node board, size not chosen | OV 4.3; PS oki |
| D003 | 4 | OKI no. 1 pin 2 COMMON | node 0 V | ground | 0 V | 0.61 A | n/a | logic rail wrong or off | on | on the node board, size not chosen | PS oki |
| D004 | 4 | diode cathode | OKI-78SR no. 2 (accessory) pin 1 VIN | power | about 11.6 V (7 to 36 V allowed) | up to 0.73 A at full load | n/a | accessory rail off | on | on the node board, size not chosen | OV 4.3; PS oki |
| D005 | 4 | OKI no. 2 pin 2 COMMON | node 0 V | ground | 0 V | 1.396 A stalled servo, 1.502 A if both coils | n/a | accessory rail wrong or off | on | on the node board, size not chosen | PS oki |
| D006 | 4 | diode cathode | OKI-78SR no. 3 (readers) pin 1 VIN | power | about 11.6 V (7 to 36 V allowed) | up to 0.73 A at full load | n/a | readers rail off | on | on the node board, size not chosen | OV 4.3; PS oki |
| D007 | 4 | OKI no. 3 pin 2 COMMON | node 0 V | ground | 0 V | 0.543 A | n/a | readers rail wrong or off | on | on the node board, size not chosen | PS oki |
| D008 | 4 | OKI no. 1 pin 3 VOUT | 5V LINK pin 1 | power | 5 V | 0.61 A of 1.5 A | n/a | whole node dead: blocks occupied | on | on the node board, size not chosen | OV 4.3 |
| D009 | 4 | 5V LINK pin 2 (jumper) | Mega 5V pin | power | 5 V | 0.10 A (estimate) for the Mega | n/a | Mega dead; keep-alive opens, frog dead, lamps dark | on | on the node board, size not chosen | OV 6.3 USB rule |
| D010 | 4 | Mega GND | node 0 V | ground | 0 V | 0.10 A plus pin currents | n/a | Mega dead or erratic | on | on the node board, size not chosen | OV 6.3 |
| D011 | 4 | OKI no. 2 pin 3 VOUT | K-KA pole 1 common (G2R-2) | power | 5 V | 1.396 A of 5 A contact | n/a | servo, lamps and frog dead | open | on the node board, size not chosen | OV 4.3; PS g2r-2 |
| D012 | 4 | K-KA pole 1 normally open | accessory rail | power | 5 V | 1.396 A | n/a | as above | open: rail dead at reset | on the node board, size not chosen | OV 4.3 |
| D013 | 4 | accessory rail | Mega D29 through 10 kohm | logic | 5 V | 0.5 mA at most | rail 5 V; in 3.0/1.5 | reads low or floats: node reports the rail lost | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3 |
| D014 | 4 | accessory rail through 1.1 A resettable fuse (TO SELECT) | K-SV pole 1 common | power | 5 V | 1.00 A (gate for the stalled servo) | n/a | points do not move, not proven | rail dead | on the node board, size not chosen | OV 4.3 |
| D015 | 4 | K-SV pole 1 normally open | servo V+ (3-pin plug) | power | 5 V | 1.00 A; AD002 stall not published | n/a | points do not move, spring holds them | open | servo lead, size not read | OV 4.3, 6.6; AD002 page |
| D016 | 4 | servo 0 V | node 0 V | ground | 0 V | 1.00 A | n/a | points do not move | n/a | servo lead | OV 6.6 |
| D017 | 4 | Mega D9 through 1 kohm | servo signal | logic | 5 V pulse | 5 mA at most | out 4.2/0.9 (20 mA); servo threshold not published | points do not move | floats; servo has no supply | servo lead, 0.26 m | OV 6.3, L15 |
| D018 | 4 | logic 5 V | K-KA coil + (106 mA, 47 ohm) | power | 5 V | 0.106 A | n/a | accessory rail off, frog dead (safe side) | coil off | on the node board, size not chosen | OV 6.4; PS g2r-2 |
| D019 | 4 | K-KA coil - | 2N7000 drain (keep-alive) | power | 5 V | 0.106 A; sheet promises 75 mA at a 4.5 V gate, 5.3 ohm | coil gets about 4.44 V, needs 3.5 V | accessory rail off | off | on the node board, size not chosen | OV 6.4; DS-2N7 |
| D020 | 4 | CD74HC123 output Q | keep-alive 2N7000 gate | logic | 5 V | small | out >= 3.84 at 4 mA (4.5 V supply); gate threshold 0.8 to 3.0 V | needs a pull-down at the gate or the relay can stay in: not on the parts drawing | low | on the node board, size not chosen | DS-HC123; DS-2N7; OV item 33 |
| D021 | 4 | Mega D7 | CD74HC123 trigger input (A or B: not drawn) | logic | 5 V pulse | small | out 4.2/0.9 (20 mA); in 3.15/1.35 at 4.5 V | relay drops after 0.1 s: rail off, frog dead | floats, no pulses: relay out | on the node board, size not chosen | OV 6.3; DS-HC123 |
| D022 | 4 | logic 5 V | CD74HC123 timing R, then RxCx pin | analog | 5 V | 0.05 mA at 100 kohm | n/a | no pulse or a wrong length | n/a | on the node board, size not chosen | DS-HC123: width = 0.45 x R x C, R at least 5 kohm; 100 kohm and 2.2 uF would give 99 ms (calculated) |
| D023 | 4 | CD74HC123 Cx pin | timing capacitor | analog | 5 V | small | n/a | pulse near zero: relay out | n/a | on the node board, size not chosen | DS-HC123 |
| D024 | 4 | logic 5 V | CD74HC123 VCC | power | 5 V (2 to 6 V) | 0.16 mA | n/a | relay out | on | on the node board, size not chosen | DS-HC123 |
| D025 | 4 | CD74HC123 GND and unused half (A, B, R tied) | node 0 V | ground | 0 V | small | n/a | timer erratic | n/a | on the node board, size not chosen | DS-HC123 says unused inputs must be tied |
| D026 | 4 | logic 5 V | TL7705A SENSE and VCC | power | 5 V (VCC 3.5 to 18 V) | 3 mA | n/a | reset held low: relay out | on | on the node board, size not chosen | DS-TL7705: threshold 4.5 / 4.55 / 4.6 V at 25 C, 15 mV hysteresis |
| D027 | 4 | TL7705A active-low output (open collector) | CD74HC123 reset pin, 10 kohm pull-up | logic | 5 V | 0.5 mA of 16 mA | low <= 0.4; in 3.15/1.35 at 4.5 V | cut-off no longer works, unseen: the pull-up keeps the timer enabled | low until the supply is good, then after its delay | on the node board, size not chosen | DS-TL7705: delay = 13 000 x C; OV item 33a |
| D028 | 4 | TL7705A CT pin | timing capacitor (value open) | analog | UNVERIFIED | small | n/a | shorter delay | n/a | on the node board, size not chosen | DS-TL7705 |
| D029 | 4 | TL7705A GND | node 0 V | ground | 0 V | 3 mA | n/a | cut-off dead | n/a | on the node board, size not chosen | DS-TL7705 |
| D030 | 4 | logic 5 V | K-SV coil + | power | 5 V | 0.106 A during a move | n/a | points do not move | off | on the node board, size not chosen | OV 4.3 |
| D031 | 4 | K-SV coil - | 2N7000 drain (servo supply) | power | 5 V | 0.106 A; sheet promises 75 mA at a 4.5 V gate | coil about 4.44 V, needs 3.5 V | points do not move | off | on the node board, size not chosen | OV 6.4; DS-2N7 |
| D032 | 4 | Mega D6, 10 kohm pull-down | 2N7000 gate (servo supply) | logic | 5 V | 0.5 mA | out 4.2/0.9 (20 mA); gate threshold 0.8 to 3.0 V | points do not move | pull-down: servo off | on the node board, size not chosen | OV 6.3; DS-2N7 |
| D033 | 4 | four relay coils | 1N4148 across each (4 per box, 16 in all) | power | 5 V | 0.106 A for an instant | n/a | voltage spike on the driver at switch-off | n/a | on the node board, size not chosen | OV item 57 |
| D034 | 4 | accessory rail through 0.5 A fuse (1.2 ohm or less), contact plug pin +5 V | SW-N common | power | 5 V | 0.262 A | n/a | points never proven, frog dead | rail dead | 0.20 (24), under 0.3 m | OV 6.4 |
| D035 | 4 | SW-N normally open | wire A (contact plug) | contact | 5 V | 0.156 A (frog on, normal) | 5 V less the fuse; in 3.0/1.5 | normal position never proven | low | 0.20 (24) | OV 6.4 |
| D036 | 4 | SW-R normally closed | wire A | contact | 5 V | 0.156 A | n/a | normal position never proven | low | 0.20 (24) | OV 6.4 |
| D037 | 4 | SW-N normally closed | wire B (contact plug) | contact | 5 V | 0.262 A | as wire A | reverse never proven, frog relay stays on red | low | 0.20 (24) | OV 6.4 |
| D038 | 4 | SW-R normally open | wire B | contact | 5 V | 0.262 A | n/a | reverse never proven | low | 0.20 (24) | OV 6.4 |
| D039 | 4 | SW-R common | wire X (contact plug): points proven | contact | 5 V | 0.262 A | n/a | never proven, both frog coils off | low | 0.20 (24) | OV 6.4 |
| D040 | 4 | wire A, 10 kohm to 0 V | Mega D30 through 10 kohm | logic | 5 V | 0.5 mA | >= 4.28 V; in 3.0/1.5 | node sees no normal position | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.4 |
| D041 | 4 | wire B, 10 kohm to 0 V | Mega D31 through 10 kohm | logic | 5 V | 0.5 mA | as above; in 3.0/1.5 | node sees no reverse position | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.4 |
| D042 | 4 | wire X | Mega D28 through 10 kohm | logic | 5 V | 0.5 mA | as above; in 3.0/1.5 | never lined | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.4 |
| D043 | 4 | wire X | 100 ohm 1 W to 0 V (contact wetting) | power | 5 V | 0.05 A | n/a | contact current too low when the frog is off: contact may film over | rail dead | on the node board, size not chosen | OV 6.4 |
| D044 | 4 | wire X | K-RT coil + (G2R-1-E) | power | 4.28 to 4.53 V | 0.106 A | n/a | frog stays on red: short at reverse if enabled | off | on the node board, size not chosen | OV 6.4; must operate at 3.5 V |
| D045 | 4 | wire X | K-FE coil + | power | 4.28 to 4.53 V | 0.106 A | n/a | frog dead | off | on the node board, size not chosen | OV 6.4 |
| D046 | 4 | K-RT coil - | coil MOSFET drain (0.5 ohm or less at 4.5 V, TO SELECT) | power | 5 V | 0.106 A | n/a | as K-RT coil + | off | on the node board, size not chosen | OV item 34a |
| D047 | 4 | K-FE coil - | coil MOSFET drain | power | 5 V | 0.106 A | n/a | frog dead | off | on the node board, size not chosen | OV item 34a |
| D048 | 4 | wire B | K-RT MOSFET gate | logic | 5 V | small | about 4.3 V; needs full turn-on at that level | frog stays on red | 10 kohm to 0 V: off | on the node board, size not chosen | OV 6.4 |
| D049 | 4 | Mega D8, 10 kohm pull-down | K-FE MOSFET gate | logic | 5 V | 0.5 mA | out 4.2/0.9 (20 mA); part not chosen | frog dead | pull-down: frog dead | on the node board, size not chosen | OV 6.3 |
| D050 | 4 | red (inner) stock rail at the turnout, after the BD20 | K-RT normally closed (frog plug pin) | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | loco current; 3.0 A trip, 6 A or more peak, 16 A contact | n/a | frog dead at normal | relay at rest | 0.82 (18) | OV 6.4; PS g2r-1-e |
| D051 | 4 | black (outer) stock rail | K-RT normally open (frog plug pin) | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | as above | n/a | frog dead at reverse | relay at rest | 0.82 (18) | OV 6.4 |
| D052 | 4 | K-RT common | K-FE normally open | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | as above | n/a | frog dead | open | 0.82 (18) | OV 6.4 |
| D053 | 4 | K-FE common (frog plug pin) | frog | track | about 15 V bipolar DCC (taken as the supply voltage, UNVERIFIED) | as above; smallest reliable load of this contact 100 mA at 5 V | n/a | frog dead, short loco may stall | open: frog dead | 0.82 (18) | OV 6.4; PS g2r-1-e |
| D054 | 4 | DCC-A plug pin 1 | 6N137 no. 1 pin 2 (LED anode) | track | 1.4 V across the LED (1.7 V at most) | 13.3 mA (5 to 15 mA wanted) | turn-on 5 mA at most | commands and CS-MAIN proof lost: district counts dead | n/a | on the node board, size not chosen | OV 6.3, L9; DS-6N137 |
| D055 | 4 | DCC-A plug pin 2 | 6N137 pin 3 (LED cathode) | track | 0 V side of the LED | 13.3 mA | n/a | as above | n/a | on the node board, size not chosen | DS-6N137 |
| D056 | 4 | 6N137 pins 2 and 3 | 1N4148, reversed | track | 0.7 V | 14 mA | n/a | LED sees more than its 5 V reverse limit and fails: proof lost | n/a | on the node board, size not chosen | DS-6N137; diode part file |
| D057 | 4 | 6N137 pin 6 VO, 1 kohm pull-up | Mega D3 | logic | 5 V | 5 mA | low <= 0.6 at 13 mA, high by the 1 kohm; in 3.0/1.5 | steady high: commands and CS-MAIN proof lost | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-6N137; DS-ATM (A12 is PCINT20) |
| D058 | 4 | logic 5 V | 6N137 pin 8 VCC, 0.1 uF to pin 5; pin 7 enable open | power | 5 V (4.5 to 5.5 V) | 7 mA | n/a | output high: proof lost | on | on the node board, size not chosen | DS-6N137 |
| D059 | 4 | 6N137 pin 5 GND | node 0 V | ground | 0 V | 12 mA | n/a | proof lost | n/a | on the node board, size not chosen | DS-6N137 |
| D060 | 4 | DCC-B plug pin 1 | 6N137 no. 2 pin 2 (LED anode) | track | 1.4 V across the LED (1.7 V at most) | 13.3 mA (5 to 15 mA wanted) | turn-on 5 mA at most | second district proof lost: district counts dead | n/a | on the node board, size not chosen | OV 6.3, L9; DS-6N137 |
| D061 | 4 | DCC-B plug pin 2 | 6N137 pin 3 (LED cathode) | track | 0 V side of the LED | 13.3 mA | n/a | as above | n/a | on the node board, size not chosen | DS-6N137 |
| D062 | 4 | 6N137 pins 2 and 3 | 1N4148, reversed | track | 0.7 V | 14 mA | n/a | LED sees more than its 5 V reverse limit and fails: proof lost | n/a | on the node board, size not chosen | DS-6N137; diode part file |
| D063 | 4 | 6N137 pin 6 VO, 1 kohm pull-up | Mega A12 | logic | 5 V | 5 mA | low <= 0.6 at 13 mA, high by the 1 kohm; in 3.0/1.5 | steady high: second district proof lost | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-6N137; DS-ATM (A12 is PCINT20) |
| D064 | 4 | logic 5 V | 6N137 pin 8 VCC, 0.1 uF to pin 5; pin 7 enable open | power | 5 V (4.5 to 5.5 V) | 7 mA | n/a | output high: proof lost | on | on the node board, size not chosen | DS-6N137 |
| D065 | 4 | 6N137 pin 5 GND | node 0 V | ground | 0 V | 12 mA | n/a | proof lost | n/a | on the node board, size not chosen | DS-6N137 |
| D066 | 4 | Mega D51 | MCP2515 pin 14 SI | data | 5 V | small | out 4.2/0.9 (20 mA); in 3.5/2.0 | no CAN: node silent, blocks occupied | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-MCP; DS-ATM |
| D067 | 4 | MCP2515 pin 15 SO | Mega D50 | data | 5 V | small | out 4.5/0.6 at 5 V; in 3.0/1.5 | as above | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-MCP; DS-ATM |
| D068 | 4 | Mega D52 | MCP2515 pin 13 SCK | data | 5 V | small | out 4.2/0.9 (20 mA); in 3.5/2.0 | as above | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-MCP; DS-ATM |
| D069 | 4 | Mega D53, 10 kohm pull-up | MCP2515 pin 16 CS | logic | 5 V | small | out 4.2/0.9 (20 mA); in 3.5/2.0 | as above | CS pulled high, bus idle | on the node board, size not chosen | OV 6.3; DS-MCP; DS-ATM |
| D070 | 4 | MCP2515 pin 12 INT | Mega D2 | logic | 5 V | small | out 4.3/0.6 at 5 V; in 3.0/1.5 | received frames missed or late | Mega pin floats (input) until the program sets it | on the node board, size not chosen | OV 6.3; DS-MCP; DS-ATM |
| D071 | 4 | logic 5 V | MCP2515 pin 18 VDD | power | 5 V | 10 mA | n/a | node silent | on | on the node board, size not chosen | DS-MCP |
| D072 | 4 | MCP2515 pin 9 VSS | node 0 V | ground | 0 V | 10 mA | n/a | node silent | n/a | on the node board, size not chosen | DS-MCP |
| D073 | 4 | logic 5 V through 1 to 10 kohm, capacitor to 0 V | MCP2515 pin 17 RESET | logic | 5 V | 0.5 mA | in 4.25/0.75 | chip may stay in reset: node silent | low for at least 2 us, then high | on the node board, size not chosen | DS-MCP; audit P-17; parts on no list |
| D074 | 4 | MCP2515 pin 8 OSC1 | 8 MHz crystal and 22 pF to 0 V | analog | 5 V | small | OSC1 in 4.25/1.5 | node silent | n/a | on the node board, size not chosen | DS-MCP; crystal wants 18 pF, 2 x 22 pF gives about 11 pF plus stray |
| D075 | 4 | MCP2515 pin 7 OSC2 | 8 MHz crystal and 22 pF to 0 V | analog | 5 V | small | n/a | node silent | n/a | on the node board, size not chosen | DS-MCP; crystal wants 18 pF, 2 x 22 pF gives about 11 pF plus stray |
| D076 | 4 | MCP2515 pin 1 TXCAN | ISO1042 pin 3 TXD | data | 5 V | 3 mA | out 4.3/0.6; in 3.5/1.5 | node silent | recessive | on the node board, size not chosen | DS-MCP; PS iso1042 |
| D077 | 4 | ISO1042 pin 5 RXD | MCP2515 pin 2 RXCAN | data | 5 V | 4 mA | out 4.6/0.4; in 2.0/0.75 | node silent or bus errors | high | on the node board, size not chosen | PS iso1042; DS-MCP |
| D078 | 4 | logic 5 V | ISO1042 pin 1 VCC1 | power | 5 V | 3.5 mA | n/a | node silent | on | on the node board, size not chosen | PS iso1042 |
| D079 | 8 | ISO1042 pins 2 and 8 GND1 | node 0 V | ground | 0 V | 3.5 mA | n/a | node silent if both open | n/a | on the node board, size not chosen | PS iso1042 |
| D080 | 4 | logic 5 V | R1SX-0505 +VIN | power | 5 V | about 0.15 A peak, 40 mA idle | n/a | node silent | on | on the node board, size not chosen | OB 4.1; PS r1sx |
| D081 | 4 | R1SX -VIN | node 0 V | ground | 0 V | 0.15 A | n/a | node silent | n/a | on the node board, size not chosen | PS r1sx |
| D082 | 8 | R1SX +VOUT, 270 ohm across it | ISO1042 pins 11 and 16 VCC2 | power | 5 V, up to 5.75 V at 10 % load (5.5 V recommended, 6 V maximum) | 73 mA dominant, 4 mA idle | n/a | node silent | on | on the node board, size not chosen | PS r1sx; PS iso1042 |
| D083 | 12 | R1SX -VOUT | ISO1042 pins 9, 10, 15 GND2 | ground | bus 0 V | 73 mA | n/a | node silent if all open | n/a | on the node board, size not chosen | PS iso1042 |
| D084 | 4 | ISO1042 pin 13 CANH | RJ45 in and out, pin 1 | data | CAN | 73 mA | bus levels, sheet | node silent | recessive | on the node board, size not chosen | OV 5; PS iso1042 |
| D085 | 4 | ISO1042 pin 12 CANL | RJ45 in and out, pin 2 | data | CAN | 73 mA | bus levels, sheet | node silent | recessive | on the node board, size not chosen | OV 5 |
| D086 | 4 | bus 0 V | RJ45 in and out, pins 3 and 6 | ground | 0 V of the bus | small | n/a | bus errors possible | n/a | on the node board, size not chosen | OV 5 |
| D087 | 4 | OKI no. 3 through 0.75 A fuse (one for three readers) | reader 1 VCC | power | 5 V (3.3 to 5 V) | 0.181 A | n/a | that reader silent: no position proof there | on | 0.20 (24) shielded, 0.3 to 0.8 m | OV L12; PS pn532; rfid2 page |
| D088 | 4 | node 0 V | reader 1 GND | ground | 0 V | 0.181 A | n/a | reader silent | on | 0.20 (24) | OV L12 |
| D089 | 4 | Mega D18 (TX) | reader 1 SCL/RXD | data | 5 V, 115200 | small | out 4.2/0.9 (20 mA); reader in: 5 V TTL claimed, no figure | reader silent | Mega pin floats (input) until the program sets it | 0.20 (24) | OV 6.3; PS pn532 |
| D090 | 4 | reader 1 SDA/TXD, 4.7 kohm pull-up at the node | Mega D19 (RX) | data | 5 V | 1.1 mA | out: no figure from the maker; in 3.0/1.5 | reader silent | pulled high | 0.20 (24) | OV 6.3; PS pn532 |
| D091 | 4 | reader 1 cable screen | node 0 V, node end only | ground | 0 V | none | n/a | more noise on the data line | n/a | screen | OV L12 |
| D092 | 4 | OKI no. 3 through 0.75 A fuse (one for three readers) | reader 2 VCC | power | 5 V (3.3 to 5 V) | 0.181 A | n/a | that reader silent: no position proof there | on | 0.20 (24) shielded, 0.3 to 0.8 m | OV L12; PS pn532; rfid2 page |
| D093 | 4 | node 0 V | reader 2 GND | ground | 0 V | 0.181 A | n/a | reader silent | on | 0.20 (24) | OV L12 |
| D094 | 4 | Mega D16 (TX) | reader 2 SCL/RXD | data | 5 V, 115200 | small | out 4.2/0.9 (20 mA); reader in: 5 V TTL claimed, no figure | reader silent | Mega pin floats (input) until the program sets it | 0.20 (24) | OV 6.3; PS pn532 |
| D095 | 4 | reader 2 SDA/TXD, 4.7 kohm pull-up at the node | Mega D17 (RX) | data | 5 V | 1.1 mA | out: no figure from the maker; in 3.0/1.5 | reader silent | pulled high | 0.20 (24) | OV 6.3; PS pn532 |
| D096 | 4 | reader 2 cable screen | node 0 V, node end only | ground | 0 V | none | n/a | more noise on the data line | n/a | screen | OV L12 |
| D097 | 4 | OKI no. 3 through 0.75 A fuse (one for three readers) | reader 3 VCC | power | 5 V (3.3 to 5 V) | 0.181 A | n/a | that reader silent: no position proof there | on | 0.20 (24) shielded, 0.3 to 0.8 m | OV L12; PS pn532; rfid2 page |
| D098 | 4 | node 0 V | reader 3 GND | ground | 0 V | 0.181 A | n/a | reader silent | on | 0.20 (24) | OV L12 |
| D099 | 4 | Mega D14 (TX) | reader 3 SCL/RXD | data | 5 V, 115200 | small | out 4.2/0.9 (20 mA); reader in: 5 V TTL claimed, no figure | reader silent | Mega pin floats (input) until the program sets it | 0.20 (24) | OV 6.3; PS pn532 |
| D100 | 4 | reader 3 SDA/TXD, 4.7 kohm pull-up at the node | Mega D15 (RX) | data | 5 V | 1.1 mA | out: no figure from the maker; in 3.0/1.5 | reader silent | pulled high | 0.20 (24) | OV 6.3; PS pn532 |
| D101 | 4 | reader 3 cable screen | node 0 V, node end only | ground | 0 V | none | n/a | more noise on the data line | n/a | screen | OV L12 |
| D102 | 4 | logic 5 V through 0.5 A fuse (one for both) | BD20 no. 1 terminal 4 V+ (B1, B2, B5, B6) | power | 5 V (5 to 12 V) | under 0.05 A for both, not published | n/a | block light 1 dark; effect on LOGIC not stated by the maker | on | 0.20 (24), up to 1.1 m | OV L13; DS-BD20 |
| D103 | 4 | BD20 no. 1 terminal 1 GND | node 0 V | ground | 0 V | 15 mA (self-test return) plus light 1 | n/a | reads clear; the self-test then fails and the block counts occupied | n/a | 0.20 (24) | OV L13 |
| D104 | 4 | BD20 no. 1 terminal 2 LOGIC, 10 kohm pull-up and 0.47 uF at the node | Mega D32 | logic | 5 V | 0.5 mA of 10 mA | low <= 0.7; in 3.0/1.5 | reads clear; the self-test catches it | Mega pin floats (input) until the program sets it with pull-up: clear | 0.20 (24) | OV 6.3, L13; DS-BD20 |
| D105 | 4 | Mega D11 through 330 ohm | four turns through BD20 no. 1, back to its terminal 1 | logic | 5 V square wave | 15 mA (7.5 mA alternating x 4 turns; trip 8 mA typical) | out 4.2/0.9 (20 mA); load, no threshold | self-test fails: block counts occupied | Mega pin floats (input) until the program sets it | 0.20 (24) lead, turns 0.05 (30) | OV L13; D-378; hole size not published |
| D106 | 4 | BD20 no. 1 terminal 4 | block light 1 anode, through its resistor | power | 5 V | 4 to 10 mA | n/a | light 1 dark | dark | 0.08 (28) ribbon | D-320; block_part.html |
| D107 | 4 | block light 1 cathode | BD20 no. 1 terminal 3 (150 mA) | logic | 5 V | 4 to 10 mA | open collector; level not published | light 1 dark | dark | 0.08 (28) | DS-BD20; block_part.html |
| D108 | 2 | logic 5 V through 0.5 A fuse (one for both) | BD20 no. 2 terminal 4 V+ (B3, B4) | power | 5 V (5 to 12 V) | under 0.05 A for both, not published | n/a | block light 1 dark; effect on LOGIC not stated by the maker | on | 0.20 (24), up to 1.1 m | OV L13; DS-BD20 |
| D109 | 2 | BD20 no. 2 terminal 1 GND | node 0 V | ground | 0 V | 15 mA (self-test return) plus light 1 | n/a | reads clear; the self-test then fails and the block counts occupied | n/a | 0.20 (24) | OV L13 |
| D110 | 2 | BD20 no. 2 terminal 2 LOGIC, 10 kohm pull-up and 0.47 uF at the node | Mega D33 | logic | 5 V | 0.5 mA of 10 mA | low <= 0.7; in 3.0/1.5 | reads clear; the self-test catches it | Mega pin floats (input) until the program sets it with pull-up: clear | 0.20 (24) | OV 6.3, L13; DS-BD20 |
| D111 | 2 | Mega D12 through 330 ohm | four turns through BD20 no. 2, back to its terminal 1 | logic | 5 V square wave | 15 mA (7.5 mA alternating x 4 turns; trip 8 mA typical) | out 4.2/0.9 (20 mA); load, no threshold | self-test fails: block counts occupied | Mega pin floats (input) until the program sets it | 0.20 (24) lead, turns 0.05 (30) | OV L13; D-378; hole size not published |
| D112 | 2 | BD20 no. 2 terminal 4 | block light 1 anode, through its resistor | power | 5 V | 4 to 10 mA | n/a | light 1 dark | dark | 0.08 (28) ribbon | D-320; block_part.html |
| D113 | 2 | block light 1 cathode | BD20 no. 2 terminal 3 (150 mA) | logic | 5 V | 4 to 10 mA | open collector; level not published | light 1 dark | dark | 0.08 (28) | DS-BD20; block_part.html |
| D114 | 4 | logic 5 V through 0.25 A fuse (one for all), 180 ohm | TSAL6200 no. 1 anode | power | 5 V | 20 mA (limit 100 mA) | LED 1.35 V typical, 1.6 V at most, at 100 mA | beam dark: counts fouled, no throw | off | 0.20 (24), under 0.3 m | OV L16; DS-TSAL |
| D115 | 4 | TSAL6200 no. 1 cathode | beam 2N7000 no. 1 drain | power | 5 V | 20 mA of 75 mA | n/a | as above | off | 0.20 (24) | OV L16; DS-2N7 |
| D116 | 4 | Mega D25 | beam 2N7000 no. 1 gate | logic | 5 V | small | out 4.2/0.9 (20 mA); gate threshold 0.8 to 3.0 V | as above | floats: no pull-down drawn, all beams could pass the carrier; carrier is off too | on the node board, size not chosen | OV 6.3; DS-2N7 |
| D117 | 4 | logic 5 V (same fuse) | TSSP4038 no. 1 pin 3 VS | power | 5 V (2.0 to 5.5 V) | 5 mA limit, 0.45 mA at 3.3 V | n/a | output low or dead: must read fouled | on | 0.20 (24) | DS-TSSP |
| D118 | 4 | node 0 V | TSSP4038 no. 1 pin 2 GND | ground | 0 V | small | n/a | as above | n/a | 0.20 (24) | DS-TSSP |
| D119 | 4 | TSSP4038 no. 1 pin 1 OUT (33 kohm inside) | Mega D34 | logic | 5 V | 0.15 mA | low <= 0.1 at 0.5 mA, high by 33 kohm; in 3.0/1.5 | input floats without a pull-up: can read either way; program must see the burst answer | Mega pin floats (input) until the program sets it | 0.20 (24) | DS-TSSP; OV L16 |
| D120 | 4 | logic 5 V through 0.25 A fuse (one for all), 180 ohm | TSAL6200 no. 2 anode | power | 5 V | 20 mA (limit 100 mA) | LED 1.35 V typical, 1.6 V at most, at 100 mA | beam dark: counts fouled, no throw | off | 0.20 (24), under 0.3 m | OV L16; DS-TSAL |
| D121 | 4 | TSAL6200 no. 2 cathode | beam 2N7000 no. 2 drain | power | 5 V | 20 mA of 75 mA | n/a | as above | off | 0.20 (24) | OV L16; DS-2N7 |
| D122 | 4 | Mega D26 | beam 2N7000 no. 2 gate | logic | 5 V | small | out 4.2/0.9 (20 mA); gate threshold 0.8 to 3.0 V | as above | floats: no pull-down drawn, all beams could pass the carrier; carrier is off too | on the node board, size not chosen | OV 6.3; DS-2N7 |
| D123 | 4 | logic 5 V (same fuse) | TSSP4038 no. 2 pin 3 VS | power | 5 V (2.0 to 5.5 V) | 5 mA limit, 0.45 mA at 3.3 V | n/a | output low or dead: must read fouled | on | 0.20 (24) | DS-TSSP |
| D124 | 4 | node 0 V | TSSP4038 no. 2 pin 2 GND | ground | 0 V | small | n/a | as above | n/a | 0.20 (24) | DS-TSSP |
| D125 | 4 | TSSP4038 no. 2 pin 1 OUT (33 kohm inside) | Mega D35 | logic | 5 V | 0.15 mA | low <= 0.1 at 0.5 mA, high by 33 kohm; in 3.0/1.5 | input floats without a pull-up: can read either way; program must see the burst answer | Mega pin floats (input) until the program sets it | 0.20 (24) | DS-TSSP; OV L16 |
| D126 | 4 | logic 5 V through 0.25 A fuse (one for all), 180 ohm | TSAL6200 no. 3 anode | power | 5 V | 20 mA (limit 100 mA) | LED 1.35 V typical, 1.6 V at most, at 100 mA | beam dark: counts fouled, no throw | off | 0.20 (24), under 0.3 m | OV L16; DS-TSAL |
| D127 | 4 | TSAL6200 no. 3 cathode | beam 2N7000 no. 3 drain | power | 5 V | 20 mA of 75 mA | n/a | as above | off | 0.20 (24) | OV L16; DS-2N7 |
| D128 | 4 | Mega D27 | beam 2N7000 no. 3 gate | logic | 5 V | small | out 4.2/0.9 (20 mA); gate threshold 0.8 to 3.0 V | as above | floats: no pull-down drawn, all beams could pass the carrier; carrier is off too | on the node board, size not chosen | OV 6.3; DS-2N7 |
| D129 | 4 | logic 5 V (same fuse) | TSSP4038 no. 3 pin 3 VS | power | 5 V (2.0 to 5.5 V) | 5 mA limit, 0.45 mA at 3.3 V | n/a | output low or dead: must read fouled | on | 0.20 (24) | DS-TSSP |
| D130 | 4 | node 0 V | TSSP4038 no. 3 pin 2 GND | ground | 0 V | small | n/a | as above | n/a | 0.20 (24) | DS-TSSP |
| D131 | 4 | TSSP4038 no. 3 pin 1 OUT (33 kohm inside) | Mega D36 | logic | 5 V | 0.15 mA | low <= 0.1 at 0.5 mA, high by 33 kohm; in 3.0/1.5 | input floats without a pull-up: can read either way; program must see the burst answer | Mega pin floats (input) until the program sets it | 0.20 (24) | DS-TSSP; OV L16 |
| D132 | 12 | beam 2N7000 source (three) | carrier 2N7000 drain | power | 5 V | 20 mA, one beam at a time | n/a | that beam dark: fouled, no throw | off | on the node board, size not chosen | OV 6.3; OB 5 |
| D133 | 4 | carrier 2N7000 source | node 0 V | ground | 0 V | 20 mA | n/a | all beams dark: no throw | n/a | on the node board, size not chosen | OB 5 |
| D134 | 8 | 2N7000 sources (keep-alive, servo supply) | node 0 V | ground | 0 V | 0.106 A | n/a | that relay stays out | n/a | on the node board, size not chosen | OV 6.4 |
| D135 | 8 | coil MOSFET sources (K-RT, K-FE) | node 0 V | ground | 0 V | 0.106 A | n/a | that relay stays out; K-RT out at reverse is stopped by nothing in the contact logic | n/a | on the node board, size not chosen | OV 6.4 |
| D136 | 4 | Mega D10, 38 kHz | carrier 2N7000 gate | logic | 5 V | small | out 4.2/0.9 (20 mA); gate threshold 0.8 to 3.0 V | no beam works: all fouled, no throw | floats, no carrier | on the node board, size not chosen | OV 6.3 |
| D137 | 4 | Mega D37 | TBD62083APG chip 1, input for signal light entry 1 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D138 | 4 | Mega D38 | TBD62083APG chip 1, input for signal light entry 2 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D139 | 4 | Mega D39 | TBD62083APG chip 1, input for signal light entry 3 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D140 | 4 | Mega D40 | TBD62083APG chip 1, input for signal light entry 4 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D141 | 4 | Mega D41 | TBD62083APG chip 1, input for signal light entry 5 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D142 | 4 | Mega D42 | TBD62083APG chip 1, input for signal light entry 6 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D143 | 4 | Mega D43 | TBD62083APG chip 1, input for signal light main 1 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D144 | 4 | Mega D44 | TBD62083APG chip 1, input for signal light main 2 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D145 | 4 | Mega D45 | TBD62083APG chip 2, input for signal light main 3 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D146 | 4 | Mega D46 | TBD62083APG chip 2, input for signal light siding 1 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D147 | 4 | Mega D47 | TBD62083APG chip 2, input for signal light siding 2 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D148 | 4 | Mega D48 | TBD62083APG chip 2, input for signal light siding 3 (input number not recorded) | logic | 5 V | 0.1 mA at 2.5 V | out 4.2/0.9 (20 mA); in 2.5/0.6 | that light dark; at red this is a dark signal | input pulled down inside: dark | on the node board, size not chosen | OV 6.3; PS tbd62083 |
| D149 | 4 | Mega D49 | TBD62083APG chip 2, input for block light 2 | logic | 5 V | 0.1 mA | out 4.2/0.9 (20 mA); in 2.5/0.6 | block light 2 dark | dark | on the node board, size not chosen | OV 6.3; D-729; PS tbd62083 |
| D150 | 4 | Mega A0 | TBD62083APG chip 2, input for block light 3 | logic | 5 V | 0.1 mA | out 4.2/0.9 (20 mA); in 2.5/0.6 | block light 3 dark | dark | on the node board, size not chosen | OV 6.3; D-729; PS tbd62083 |
| D151 | 4 | Mega A1 | TBD62083APG chip 2, input for block light 4 | logic | 5 V | 0.1 mA | out 4.2/0.9 (20 mA); in 2.5/0.6 | block light 4 dark | dark | on the node board, size not chosen | OV 6.3; D-729; PS tbd62083 |
| D152 | 4 | Mega A2 (free since D-729; light 5 in the oval table) | nothing | logic | n/a | n/a | n/a | none | Mega pin floats (input) until the program sets it | n/a | OV 6.3 against D-729 |
| D153 | 8 | TBD62083APG pin 9 GND (two chips) | node 0 V | ground | 0 V | up to 0.12 A each | n/a | eight lights dark | n/a | on the node board, size not chosen | PS tbd62083 |
| D154 | 4 | accessory rail through lamp fuse (0.5 A planned, 0.25 A advised) | 20-pin light plug, +5 V | power | 5 V | 0.24 A at 15 mA each; about 0.1 A at 470 ohm | n/a | all lights dark | rail dead: dark | 0.08 (28) ribbon | OV 4.3; wiring_part.html |
| D155 | 4 | TBD62083APG output for entry 1 (from D37), light plug position not recorded | terminal board, then mast resistor and LED of entry 1 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D156 | 4 | TBD62083APG output for entry 2 (from D38), light plug position not recorded | terminal board, then mast resistor and LED of entry 2 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D157 | 4 | TBD62083APG output for entry 3 (from D39), light plug position not recorded | terminal board, then mast resistor and LED of entry 3 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D158 | 4 | TBD62083APG output for entry 4 (from D40), light plug position not recorded | terminal board, then mast resistor and LED of entry 4 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D159 | 4 | TBD62083APG output for entry 5 (from D41), light plug position not recorded | terminal board, then mast resistor and LED of entry 5 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D160 | 4 | TBD62083APG output for entry 6 (from D42), light plug position not recorded | terminal board, then mast resistor and LED of entry 6 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D161 | 4 | TBD62083APG output for main 1 (from D43), light plug position not recorded | terminal board, then mast resistor and LED of main 1 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D162 | 4 | TBD62083APG output for main 2 (from D44), light plug position not recorded | terminal board, then mast resistor and LED of main 2 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D163 | 4 | TBD62083APG output for main 3 (from D45), light plug position not recorded | terminal board, then mast resistor and LED of main 3 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D164 | 4 | TBD62083APG output for siding 1 (from D46), light plug position not recorded | terminal board, then mast resistor and LED of siding 1 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D165 | 4 | TBD62083APG output for siding 2 (from D47), light plug position not recorded | terminal board, then mast resistor and LED of siding 2 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D166 | 4 | TBD62083APG output for siding 3 (from D48), light plug position not recorded | terminal board, then mast resistor and LED of siding 3 | logic | 5 V | 6 mA at 470 ohm; 15 mA design; 400 mA limit | sinks through 3.25 ohm or less | that light dark | off | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; PS tbd62083 |
| D167 | 4 | TBD62083APG output for block light 2 | block light 2 cathode through its resistor | logic | 5 V | 4 to 6 mA | sinks through 3.25 ohm or less | block light 2 dark | off | 0.08 (28), fixture 0.05 (30) | block_part.html; D-729 |
| D168 | 4 | TBD62083APG output for block light 3 | block light 3 cathode through its resistor | logic | 5 V | 4 to 6 mA | sinks through 3.25 ohm or less | block light 3 dark | off | 0.08 (28), fixture 0.05 (30) | block_part.html; D-729 |
| D169 | 4 | TBD62083APG output for block light 4 | block light 4 cathode through its resistor | logic | 5 V | 4 to 6 mA | sinks through 3.25 ohm or less | block light 4 dark | off | 0.08 (28), fixture 0.05 (30) | block_part.html; D-729 |
| D170 | 4 | terminal board +5 V | entry mast LEDs, common | power | 5 V | 90 mA at 15 mA each, 36 mA at 6 mA | n/a | entry mast dark | dark | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; block_part.html; the ribbon has 4 +5 V conductors for it |
| D171 | 4 | terminal board +5 V | main mast LEDs, common | power | 5 V | 45 mA, 18 mA | n/a | main mast dark | dark | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; block_part.html; ribbon 2 |
| D172 | 4 | terminal board +5 V | siding mast LEDs, common | power | 5 V | 45 mA, 18 mA | n/a | siding mast dark | dark | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; block_part.html; ribbon 2 |
| D173 | 4 | terminal board +5 V | block lights 2 to 4, common | power | 5 V | 45 mA, 18 mA | n/a | block lights 2 to 4, common dark | dark | 0.08 (28) ribbon, mast 0.05 (30) | wiring_part.html; block_part.html;  |
| D174 | 4 | light supply +5 V | block light P anode, through its resistor | power | 5 V | 6 mA | n/a | P dark: indications not to be trusted | dark until the relay is in | 0.08 (28), fixture 0.05 (30) | D-729, D-731 |
| D175 | 4 | block light P cathode | node 0 V (a conductor the 20-pin plug list does not have) | ground | 0 V | 6 mA | n/a | P dark | dark | 0.08 (28) | block_part.html; OV 6.6 |
| D176 | 4 | always-on logic 5 V | K-KA pole 2 common | power | 5 V | 23 mA at most (220 ohm) | n/a | light 5 never flashes, unseen | closed at rest: light 5 flashes | on the node board, size not chosen | D-729 |
| D177 | 4 | K-KA pole 2 normally closed, 220 ohm in the box | block light 5 anode (self-flashing LED, part not chosen) | power | 5 V | 23 mA at most | n/a | light 5 never flashes, unseen | flashes at each start | 0.08 (28), fixture 0.05 (30) | D-729; block_part.html; pole minimum 10 mA at 5 V (PS g2r-2) |
| D178 | 4 | block light 5 cathode | node 0 V | ground | 0 V | 23 mA | n/a | as above | as above | 0.08 (28) | block_part.html |
| D179 | 4 | Mega A8, internal pull-up | id strap 0, to 0 V or open | logic | 5 V | 0.25 mA | strap 0 V; in 3.0/1.5 | wrong id: caught against the stored id at start | input, pull-up set by program | on the node board, size not chosen | OV 6.3 |
| D180 | 4 | Mega A9, internal pull-up | id strap 1, to 0 V or open | logic | 5 V | 0.25 mA | strap 0 V; in 3.0/1.5 | wrong id: caught against the stored id at start | input, pull-up set by program | on the node board, size not chosen | OV 6.3 |
| D181 | 4 | Mega A10, internal pull-up | id strap 2, to 0 V or open | logic | 5 V | 0.25 mA | strap 0 V; in 3.0/1.5 | wrong id: caught against the stored id at start | input, pull-up set by program | on the node board, size not chosen | OV 6.3 |
| D182 | 4 | Mega A11, internal pull-up | id strap 3, to 0 V or open | logic | 5 V | 0.25 mA | strap 0 V; in 3.0/1.5 | wrong id: caught against the stored id at start | input, pull-up set by program | on the node board, size not chosen | OV 6.3 |
| D183 | 1 | Mega D20 SDA (TC-01 only) | clock module SDA | data | 5 V | 1 mA (two 10 kohm pull-ups) | low <= 0.4; in 3.5/1.5 both ends | street lamp time lost | bus high | on the node board, size not chosen | OV L17; DS-CLK; PS ds3231 |
| D184 | 1 | Mega D21 SCL (TC-01 only) | clock module SCL | data | 5 V | 1 mA | as SDA | street lamp time lost | bus high | on the node board, size not chosen | OV L17 |
| D185 | 1 | logic 5 V (TC-01 only) | clock module Vin | power | 5 V (2.3 to 5.5 V) | under 1 mA | n/a | battery keeps the time, no reading | on | on the node board, size not chosen | DS-CLK |
| D186 | 1 | clock module GND | node 0 V | ground | 0 V | under 1 mA | n/a | no reading | n/a | on the node board, size not chosen | DS-CLK |
| D187 | 4 | Mega A3 (pin named only in the older study; not in the oval pin table) | third TBD62083APG, street lamp 1 (chip on no list) | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); in 2.5/0.6 | lamp dark | dark | UNVERIFIED | OB C-7, 2; D-555; hut2_part.html |
| D188 | 4 | third TBD62083APG output 1 | street lamp 1 (type, voltage, current and plug not recorded) | logic | UNVERIFIED | UNVERIFIED | UNVERIFIED | lamp dark | dark | UNVERIFIED | D-555; Fable H14 |
| D189 | 4 | Mega A4 (pin named only in the older study; not in the oval pin table) | third TBD62083APG, street lamp 2 (chip on no list) | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); in 2.5/0.6 | lamp dark | dark | UNVERIFIED | OB C-7, 2; D-555; hut2_part.html |
| D190 | 4 | third TBD62083APG output 2 | street lamp 2 (type, voltage, current and plug not recorded) | logic | UNVERIFIED | UNVERIFIED | UNVERIFIED | lamp dark | dark | UNVERIFIED | D-555; Fable H14 |
| D191 | 4 | Mega A5 (pin named only in the older study; not in the oval pin table) | third TBD62083APG, street lamp 3 (chip on no list) | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); in 2.5/0.6 | lamp dark | dark | UNVERIFIED | OB C-7, 2; D-555; hut2_part.html |
| D192 | 4 | third TBD62083APG output 3 | street lamp 3 (type, voltage, current and plug not recorded) | logic | UNVERIFIED | UNVERIFIED | UNVERIFIED | lamp dark | dark | UNVERIFIED | D-555; Fable H14 |

### E. Pins the inventory still assigns, one row per pin

Not in the next design of the test track unless the row says so. The oval design moves turnouts, detectors, readers, signals and the bus to the four node boxes (D-408, D-409, D-587), so these hut 0 rows are out of date there. Huts H1 to H6 are the same row with the count. Lift pins belong to the older track-lift paper (held); the lift design of 2026-12-25 replaces that machine.

| id | count | from | to | kind | voltage | worst current | logic level (out, in) | a broken wire | at reset or start | wire mm2 (AWG) | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E001 | 1 | hut 0 Mega D20 (i2c-sda) | pca9685_led1 SDA | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lamps hold the last picture unless OE is pulled up at the board | floats (input) | UNVERIFIED | INV pca9685_led1: dropped: lamps on node pins through TBD62083 (D-408) |
| E002 | 1 | hut 0 Mega D21 (i2c-scl) | pca9685_led1 SCL | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lamps hold the last picture unless OE is pulled up at the board | floats (input) | UNVERIFIED | INV pca9685_led1: dropped: lamps on node pins through TBD62083 (D-408) |
| E003 | 1 | hut 0 Mega D20 (i2c-sda) | pca9685_led2 SDA | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lamps hold the last picture unless OE is pulled up at the board | floats (input) | UNVERIFIED | INV pca9685_led2: dropped: lamps on node pins through TBD62083 (D-408) |
| E004 | 1 | hut 0 Mega D21 (i2c-scl) | pca9685_led2 SCL | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lamps hold the last picture unless OE is pulled up at the board | floats (input) | UNVERIFIED | INV pca9685_led2: dropped: lamps on node pins through TBD62083 (D-408) |
| E005 | 1 | hut 0 Mega D25 (digital-in) | det_b2 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | reads CLEAR, unsafe: no presence wire | floats (input) | UNVERIFIED | INV det_b2: moved to node D32/D33 (D-587) |
| E006 | 1 | hut 0 Mega D26 (digital-in) | det_b3 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | reads CLEAR, unsafe: no presence wire | floats (input) | UNVERIFIED | INV det_b3: moved to node D32/D33 (D-587) |
| E007 | 1 | hut 0 Mega D27 (digital-in) | det_b4 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | reads CLEAR, unsafe: no presence wire | floats (input) | UNVERIFIED | INV det_b4: moved to node D32/D33 (D-587) |
| E008 | 1 | hut 0 Mega D28 (digital-in) | det_b5 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | reads CLEAR, unsafe: no presence wire | floats (input) | UNVERIFIED | INV det_b5: moved to node D32/D33 (D-587) |
| E009 | 1 | hut 0 Mega D29 (digital-in) | det_b6 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | reads CLEAR, unsafe: no presence wire | floats (input) | UNVERIFIED | INV det_b6: moved to node D32/D33 (D-587) |
| E010 | 2 | hut Mega (H1 up) D2 (interrupt) | dcc_in_hn OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | no DCC: district unknown | floats (input) | UNVERIFIED | INV dcc_in_hn: moved to node D3 (D-408) |
| E011 | 2 | hut Mega (H1 up) D20 (i2c-sda) | pca9685_servo_hn SDA | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_hn: dropped: servo on node D9 (D-408) |
| E012 | 2 | hut Mega (H1 up) D21 (i2c-scl) | pca9685_servo_hn SCL | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_hn: dropped: servo on node D9 (D-408) |
| E013 | 2 | hut Mega (H1 up) D46 (digital-out) | pca9685_servo_hn OE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_hn: dropped: servo on node D9 (D-408) |
| E014 | 1 | lift Mega D18 (serial-tx) | rs485_lift DI | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_lift: superseded for the nodes by CAN (D-408); station bus still open |
| E015 | 1 | lift Mega D19 (serial-rx) | rs485_lift RO | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | node silent | floats (input) | UNVERIFIED | INV rs485_lift: superseded for the nodes by CAN (D-408); station bus still open |
| E016 | 1 | lift Mega D22 (digital-out) | rs485_lift DE_RE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_lift: superseded for the nodes by CAN (D-408); station bus still open |
| E017 | 1 | lift Mega A0 (digital-in) | dip_lift SW1 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E018 | 1 | lift Mega A1 (digital-in) | dip_lift SW2 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E019 | 1 | lift Mega A2 (digital-in) | dip_lift SW3 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E020 | 1 | lift Mega A3 (digital-in) | dip_lift SW4 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E021 | 1 | lift Mega A4 (digital-in) | dip_lift SW5 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E022 | 1 | lift Mega A5 (digital-in) | dip_lift SW6 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_lift: superseded: id straps on node A8 to A11 |
| E023 | 1 | lift Mega D3 (digital-out) | lift_stepper STEP | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E024 | 1 | lift Mega D4 (digital-out) | lift_stepper DIR | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E025 | 1 | lift Mega D5 (digital-out) | lift_stepper EN | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E026 | 1 | lift Mega D6 (digital-in) | lift_stepper DIAG | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E027 | 1 | lift Mega D16 (serial-tx) | lift_stepper PDN_UART | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E028 | 1 | lift Mega D17 (serial-rx) | lift_stepper PDN_UART | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_stepper: held paper of the old track lift |
| E029 | 1 | lift Mega D7 (digital-out) | lift_locks IN1 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_locks: held paper of the old track lift |
| E030 | 1 | lift Mega D8 (digital-out) | lift_locks IN2 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_locks: held paper of the old track lift |
| E031 | 1 | lift Mega D9 (digital-out) | lift_relays IN1 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_relays: held paper of the old track lift |
| E032 | 1 | lift Mega D10 (digital-out) | lift_relays IN2 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_relays: held paper of the old track lift |
| E033 | 1 | lift Mega D11 (digital-out) | lift_relays IN3 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_relays: held paper of the old track lift |
| E034 | 1 | lift Mega D12 (digital-out) | lift_relays IN4 | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_relays: held paper of the old track lift |
| E035 | 1 | lift Mega D24 (digital-in) | lift_lock_switches SW1 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_lock_switches: held paper of the old track lift |
| E036 | 1 | lift Mega D25 (digital-in) | lift_lock_switches SW2 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_lock_switches: held paper of the old track lift |
| E037 | 1 | lift Mega D26 (digital-in) | lift_limit_up SW | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_limit_up: held paper of the old track lift |
| E038 | 1 | lift Mega D27 (digital-in) | lift_limit_down SW | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_limit_down: held paper of the old track lift |
| E039 | 1 | lift Mega D28 (digital-in) | lift_estop_sense SENSE | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_estop_sense: held paper of the old track lift |
| E040 | 1 | lift Mega D29 (digital-in) | lift_dcc_sense OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_dcc_sense: held paper of the old track lift |
| E041 | 1 | lift Mega D30 (digital-in) | lift_dcc_sense OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_dcc_sense: held paper of the old track lift |
| E042 | 1 | lift Mega D31 (digital-in) | lift_dcc_sense OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_dcc_sense: held paper of the old track lift |
| E043 | 1 | lift Mega D34 (digital-in) | lift_dcc_sense OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_dcc_sense: held paper of the old track lift |
| E044 | 1 | lift Mega D32 (digital-in) | lift_joint_beam OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_joint_beam: held paper of the old track lift |
| E045 | 1 | lift Mega D33 (digital-in) | lift_joint_beam OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_joint_beam: held paper of the old track lift |
| E046 | 1 | lift Mega D36 (digital-in) | lift_deck_occupancy OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_deck_occupancy: held paper of the old track lift |
| E047 | 1 | lift Mega D37 (digital-in) | lift_buttons SW1 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_buttons: held paper of the old track lift |
| E048 | 1 | lift Mega D38 (digital-in) | lift_buttons SW2 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_buttons: held paper of the old track lift |
| E049 | 1 | lift Mega D39 (digital-in) | lift_buttons SW3 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | see the lift design | floats (input) | UNVERIFIED | INV lift_buttons: held paper of the old track lift |
| E050 | 1 | lift Mega D40 (digital-out) | lift_status_leds A | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_status_leds: held paper of the old track lift |
| E051 | 1 | lift Mega D41 (digital-out) | lift_status_leds A | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_status_leds: held paper of the old track lift |
| E052 | 1 | lift Mega D44 (pwm) | lift_beer_row GATE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | see the lift design | floats (input) | UNVERIFIED | INV lift_beer_row: held paper of the old track lift |
| E053 | 6 | hut Mega (H1 up) A0 (digital-in) | dip_hn SW1 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E054 | 6 | hut Mega (H1 up) A1 (digital-in) | dip_hn SW2 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E055 | 6 | hut Mega (H1 up) A2 (digital-in) | dip_hn SW3 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E056 | 6 | hut Mega (H1 up) A3 (digital-in) | dip_hn SW4 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E057 | 6 | hut Mega (H1 up) A4 (digital-in) | dip_hn SW5 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E058 | 6 | hut Mega (H1 up) A5 (digital-in) | dip_hn SW6 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_hn: superseded: id straps on node A8 to A11 |
| E059 | 6 | hut Mega (H1 up) D18 (serial-tx) | rs485_hn DI | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_hn: superseded for the nodes by CAN (D-408); station bus still open |
| E060 | 6 | hut Mega (H1 up) D19 (serial-rx) | rs485_hn RO | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | node silent | floats (input) | UNVERIFIED | INV rs485_hn: superseded for the nodes by CAN (D-408); station bus still open |
| E061 | 6 | hut Mega (H1 up) D22 (digital-out) | rs485_hn DE_RE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_hn: superseded for the nodes by CAN (D-408); station bus still open |
| E062 | 1 | hut 0 Mega D15 (serial-rx) | rfid_2 TX | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | no tag read | floats (input) | UNVERIFIED | INV rfid_2: superseded by PN532 on the nodes (D-409) |
| E063 | 1 | hut 0 Mega D34 (digital-in) | ir_t1 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_t1: moved to node D25 to D27, D34 to D36 (D-416) |
| E064 | 1 | hut 0 Mega D2 (interrupt) | dcc_in_t1 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | no DCC: district unknown | floats (input) | UNVERIFIED | INV dcc_in_t1: moved to node D3 (D-408) |
| E065 | 1 | hut 0 Mega D23 (digital-out) | ir_t1_emitter GATE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_t1_emitter: moved to node D25 to D27, D34 to D36 (D-416) |
| E066 | 1 | hut 0 Mega D20 (i2c-sda) | pca9685_servo_h0 SDA | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_h0: dropped: servo on node D9 (D-408) |
| E067 | 1 | hut 0 Mega D21 (i2c-scl) | pca9685_servo_h0 SCL | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_h0: dropped: servo on node D9 (D-408) |
| E068 | 1 | hut 0 Mega D46 (digital-out) | pca9685_servo_h0 OE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | servo gets no pulse; OE needs its pull-up at the board | floats (input) | UNVERIFIED | INV pca9685_servo_h0: dropped: servo on node D9 (D-408) |
| E069 | 1 | hut 0 Mega A0 (digital-in) | dip_h0 SW1 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E070 | 1 | hut 0 Mega A1 (digital-in) | dip_h0 SW2 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E071 | 1 | hut 0 Mega A2 (digital-in) | dip_h0 SW3 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E072 | 1 | hut 0 Mega A3 (digital-in) | dip_h0 SW4 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E073 | 1 | hut 0 Mega A4 (digital-in) | dip_h0 SW5 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E074 | 1 | hut 0 Mega A5 (digital-in) | dip_h0 SW6 | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | a 1 reads as 1, wrong address possible | floats (input) | UNVERIFIED | INV dip_h0: superseded: id straps on node A8 to A11 |
| E075 | 1 | hut 0 Mega D18 (serial-tx) | rs485_h0 DI | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_h0: superseded for the nodes by CAN (D-408); station bus still open |
| E076 | 1 | hut 0 Mega D19 (serial-rx) | rs485_h0 RO | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | node silent | floats (input) | UNVERIFIED | INV rs485_h0: superseded for the nodes by CAN (D-408); station bus still open |
| E077 | 1 | hut 0 Mega D22 (digital-out) | rs485_h0 DE_RE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | node silent | floats (input) | UNVERIFIED | INV rs485_h0: superseded for the nodes by CAN (D-408); station bus still open |
| E078 | 1 | hut 0 Mega D35 (digital-in) | ir_t2 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_t2: moved to node D25 to D27, D34 to D36 (D-416) |
| E079 | 1 | hut 0 Mega D36 (digital-in) | ir_t3 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_t3: moved to node D25 to D27, D34 to D36 (D-416) |
| E080 | 1 | hut 0 Mega D37 (digital-in) | ir_t4 OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_t4: moved to node D25 to D27, D34 to D36 (D-416) |
| E081 | 1 | hut 0 Mega D38 (digital-in) | ir_nb_w OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_nb_w: moved to node D25 to D27, D34 to D36 (D-416) |
| E082 | 1 | hut 0 Mega D39 (digital-in) | ir_nb_e OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_nb_e: moved to node D25 to D27, D34 to D36 (D-416) |
| E083 | 1 | hut 0 Mega D40 (digital-in) | ir_sb_w OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_sb_w: moved to node D25 to D27, D34 to D36 (D-416) |
| E084 | 1 | hut 0 Mega D41 (digital-in) | ir_sb_e OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | depends on the sensor, not chosen here | floats (input) | UNVERIFIED | INV ir_sb_e: moved to node D25 to D27, D34 to D36 (D-416) |
| E085 | 1 | command station VPIN40 (vpin) | spot_loop_exit OUT | logic | 3.3 V | UNVERIFIED | CSB1 input 3.3 V, not set up | reads as no train | input | UNVERIFIED | INV spot_loop_exit: never set up on the command station; replaced by readers and detectors |
| E086 | 1 | command station VPIN41 (vpin) | spot_staging_exit OUT | logic | 3.3 V | UNVERIFIED | CSB1 input 3.3 V, not set up | reads as no train | input | UNVERIFIED | INV spot_staging_exit: never set up on the command station; replaced by readers and detectors |
| E087 | 1 | command station VPIN42 (vpin) | spot_delivery_exit OUT | logic | 3.3 V | UNVERIFIED | CSB1 input 3.3 V, not set up | reads as no train | input | UNVERIFIED | INV spot_delivery_exit: never set up on the command station; replaced by readers and detectors |
| E088 | 1 | hut 0 Mega D42 (digital-in) | loadcell DOUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | not known | floats (input) | UNVERIFIED | INV loadcell: sensor not chosen; the fridge is planned on a Rev H board |
| E089 | 1 | hut 0 Mega D43 (digital-out) | loadcell PD_SCK | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | not known | floats (input) | UNVERIFIED | INV loadcell: sensor not chosen; the fridge is planned on a Rev H board |
| E090 | 1 | hut 0 Mega D47 (digital-in) | fridge_door OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | not known | floats (input) | UNVERIFIED | INV fridge_door: sensor not chosen; the fridge is planned on a Rev H board |
| E091 | 1 | hut 0 Mega D48 (digital-in) | fridge_dispense OUT | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | not known | floats (input) | UNVERIFIED | INV fridge_dispense: sensor not chosen; the fridge is planned on a Rev H board |
| E092 | 1 | hut 0 Mega A10 (digital-in) | elevator_limit_top SW | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | open contact reads STOP (rule D-265) | floats (input) | UNVERIFIED | INV elevator_limit_top: moved to the lift boards (Rev H), not on hut 0 |
| E093 | 1 | hut 0 Mega A11 (digital-in) | elevator_limit_bottom SW | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | open contact reads STOP (rule D-265) | floats (input) | UNVERIFIED | INV elevator_limit_bottom: moved to the lift boards (Rev H), not on hut 0 |
| E094 | 1 | hut 0 Mega A12 (digital-in) | elevator_estop_in SW | logic | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | open contact reads STOP (rule D-265) | floats (input) | UNVERIFIED | INV elevator_estop_in: moved to the lift boards (Rev H), not on hut 0 |
| E095 | 1 | PCA9685 0x43 CH10 (pwm-channel) | pi_temp_led_11 A | logic | 5 V | UNVERIFIED | out 4.0 V at 10 mA | none | output low | UNVERIFIED | INV pi_temp_led_11: spare, not fitted |
| E096 | 1 | PCA9685 0x43 CH11 (pwm-channel) | pi_temp_led_12 A | logic | 5 V | UNVERIFIED | out 4.0 V at 10 mA | none | output low | UNVERIFIED | INV pi_temp_led_12: spare, not fitted |
| E097 | 1 | hut 0 Mega D50 (spi-miso) | epicac_max7219 MISO | data | 5 V | UNVERIFIED | other end UNVERIFIED; in 3.0/1.5 | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_max7219: open choice, two drivers drawn side by side |
| E098 | 1 | hut 0 Mega D51 (spi-mosi) | epicac_max7219 DIN | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_max7219: open choice, two drivers drawn side by side |
| E099 | 1 | hut 0 Mega D52 (spi-sck) | epicac_max7219 CLK | data | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_max7219: open choice, two drivers drawn side by side |
| E100 | 1 | hut 0 Mega D53 (spi-ss) | epicac_max7219 LOAD | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_max7219: open choice, two drivers drawn side by side |
| E101 | 1 | hut 0 Mega D20 (i2c-sda) | epicac_pca9685 SDA | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_pca9685: open choice, two drivers drawn side by side |
| E102 | 1 | hut 0 Mega D21 (i2c-scl) | epicac_pca9685 SCL | data | 5 V | UNVERIFIED | I2C, in 3.5/1.5 | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_pca9685: open choice, two drivers drawn side by side |
| E103 | 1 | hut 0 Mega D44 (pwm) | epicac_beer_row_driver GATE | logic | 5 V | UNVERIFIED | out 4.2/0.9 (20 mA); other end UNVERIFIED | lights hold or go dark, driver not chosen | floats (input) | UNVERIFIED | INV epicac_beer_row_driver: open choice, two drivers drawn side by side |

## 3. The stock: which connection uses it, and does it fit

### 3.1 Every inventory item

| inventory id | what | connection | voltage, current, level, connector, quantity | use |
|---|---|---|---|---|
| pi, csb1 | first Pi 5 and first command station | A01 to A04, A18 to A31, A40 to A44 | dead | no use |
| pi_2 | replacement Pi 5 | C rows of the Pi | four sockets are enough for the oval: three isolators and the keyboard; the full layout needs a powered hub | used, 1 |
| csb1_2 | replacement command station, two ordered | C rows of J101, J103, J110, J114, J201 | 15 V and 5 A fit only with the KITT trips (3.0 A, 2 x 2.0 A); as shipped 5 A per output through a 5 A jack | used, 2 |
| mega | hut 0 Mega | A07 to A22, A36 to A39, B01 to B11, C isolator 3 | fits its lamps and the bar; D13 is not to be used as an input with pull-up | used, 1 |
| sensor_shield | Mega Sensor Shield v1.3 | lamp and bar leads, ports not recorded | not identified; no Grove socket seen | used, 1, UNVERIFIED |
| maestro | Mini Maestro 12 (the "servo controller") | none | would give servo pulses with no foul check of its own | no use, spare or bench |
| motor_shield | EX-MotorShield8874 | none on the oval | logic 3.3 or 5 V fits; takes every free header of the board; its own supply | no use in the oval or in Phase 1; one of the options for the swapping track of Phase 2 |
| pca9685_led1, pca9685_led2 | lamp drivers for block signals | E rows D20, D21 | superseded by the TBD62083APG | no use |
| esp32_nodes | ESP32 boards for lift, fridge, elevator | none; draft programs only | 3.3 V pins; no wiring drawn | no use: the machines use the Rev H board |
| psu_pi | old Pi supply | A40, A41 | rating not read; 5 A needed, 3 A gives the sockets only 0.6 A | only if it passes the checks |
| psu_csb1 | old 12 V supply | A42, A43 | the new boards come with 15 V; rating unknown | no use |
| psu_mega | hut 0 supply | B01, B02 | 9 V fits; 12 V overheats the regulator above 0.12 A; 7.5 V leaves 0.1 V | needed, not bought |
| psu_acc | 5 V accessory supply | B03 (bar board) | nodes make their own 5 V, so only hut 0 lights need it | open |
| estop | emergency stop | C TRACK POWER STOP | candidate has no Canadian mark on its page | needed, not chosen |
| lamp_green, lamp_red, lamp_yellow | track-power lamp | A09 to A17, B09 to B11 | 220 ohm at 5 V: under the 20 mA pin limit | used; yellow is wired but never lit by the oval rules |
| bd20_b1 | BD20 of B1 | C feeder B1, D BD20 no. 1 | fits 5 V; hole size against one 20 AWG and four turns of 30 AWG not known | used, moves from hut 0 to TC-01 |
| det_b2, det_b3, det_b4, det_b5, det_b6 | BD20 for B2 to B6 | C feeders, D BD20 rows | as above; pins D25 to D29 of hut 0 are out of date | used, on the nodes |
| layout_detectors | detectors of the full layout, no count | other areas | 16 blocks plus dead sections against 3 to 7 pieces | count out of date |
| hut_h1, hut_h2, hut_h3, hut_h4, hut_h5, hut_h6 | six-hut plan, one Mega for each block | E rows | replaced by one box per turnout (D-387, D-408, D-736) | no use as written |
| dcc_in_h1, dcc_in_h2, dcc_in_t1 | DCC input circuits | D rows DCC-A, DCC-B | 6N137, two per box; the inventory has one per hut and no DCC-B | needed, 8 on the oval, on no order list |
| pca9685_servo_h1, pca9685_servo_h2, pca9685_servo_h0 | servo boards at 0x42 | E rows | replaced by D9 of each node | no use |
| lift_board, psu_lift, rs485_lift, dip_lift, lift_stepper, lift_locks, lift_relays, lift_lock_switches, lift_limit_up, lift_limit_down, lift_estop_sense, lift_dcc_sense, lift_joint_beam, lift_deck_occupancy, lift_buttons, lift_status_leds, lift_beer_row | old track lift with its own Mega (17 items) | E rows, board lift | see the lift design of 2026-12-25; relays that switch track power from this board conflict with D-001 | held, not in the test track |
| enclosure_mega | small Mega in the enclosure | none | not chosen | open; no pin assigned |
| dip_h1, dip_h2, dip_h3, dip_h4, dip_h5, dip_h6, dip_h0 | address switches, six ways, A0 to A5 | E rows | on the nodes A0 and A1 drive block lights and A8 to A11 are the id straps | no use |
| psu_huts | six hut supplies | none | replaced by GST40A12, one per two boxes | no use as written |
| rs485_h1, rs485_h2, rs485_h3, rs485_h4, rs485_h5, rs485_h6, rs485_h0, rs485_pi | RS-485 parts | E rows D18, D19, D22 | on the nodes D18 and D19 are reader 1; the nodes use CAN | no use on the nodes; a station bus is planned elsewhere |
| cat5e_hut_bus | Cat5e cable | C Cat5e rows | fits CAN: unshielded, straight, 10.2 m on the oval | needed, not bought |
| rfid_1 | Grove 125 kHz reader | A36 to A39 | 5 V; cannot read the 13.56 MHz tags ordered | no use, to be removed (D-341) |
| rfid_2, rfid_3, rfid_4_8 | more 125 kHz readers | E row D15 | replaced by 12 PN532 | no use |
| rfid_tags | tags | no wire | 50 of 25 mm ordered; read distance with metal behind not tested | used, 1 or 2 per vehicle |
| ir_t1, ir_t2, ir_t3, ir_t4, ir_nb_w, ir_nb_e, ir_sb_w, ir_sb_e, ir_t1_emitter | light beams on hut 0 | D rows IR | replaced by three beams per box on the nodes | no use as written; 12 beams needed |
| spot_loop_exit, spot_staging_exit, spot_delivery_exit | spot sensors on VPIN 40 to 42 | E rows | never set up; the numbers are given in a sketch that is commented out | no use |
| loadcell, fridge_door, fridge_dispense, fridge_stock, fridge_temp, fridge_servo, fridge_relays | can and fridge sensors on hut 0 | E rows D42, D43, D47, D48 | none chosen; the fridge is planned on a Rev H board | no use on hut 0 |
| elevator_limit_top, elevator_limit_bottom, elevator_estop_in, elevator_drive | elevator inputs on hut 0 | E rows A10 to A12 | elevator is on a Rev H board; the node uses A12 for DCC-B (another board, no clash) | no use on hut 0 |
| turnout_motors | turnout servos | D servo rows | Adeept AD002, 8 in hand: 4 on the oval, 2 in Phase 1, 16 in full; stall current not published | used; 8 short in full |
| turnout_position | point switches | D contact rows | 16 in hand: 8 on the oval, 4 in Phase 1, 32 in full; force and least load not measured | used; 16 short in full |
| signal_heads | 12 block signals, red and green | none | replaced by three signals per turnout, 12 lights | no use as written |
| pi_temp_board | temperature bar board | B03 to B13 | PCA9685 inputs need 3.5 V, Mega gives 4.2 V: fits; OE needs about 1 kohm up at the board | planned on hut 0, board not chosen |
| pi_temp_led_1 to pi_temp_led_12 | temperature bar lights | B14 to B43 | 4 to 6.4 mA of 10 mA; two positions are spares | 10 used, 2 spare |
| block_light_b1_1, block_lights_1_b2_b6 | block light 1 | D rows BD20 terminals 3 and 4 | 4 to 10 mA of 150 mA; colour now red, the inventory says white | used, 6 |
| block_lights_2_b1_b6, block_lights_3_b1_b6, block_lights_4_b1_b6, block_lights_5_b1_b6 | block lights 2 to 5 | D rows D49, A0, A1 and K-KA pole 2 | fits; colours in the inventory are out of date (D-731); light P is not in the inventory | used, 24 lights; 6 lights P missing |
| block_lights_white_leds | owner's LED kit | lamps, bar, block lights | size, colours, forward voltage and resistors not recorded; signals need 5 mm red, yellow, green | UNVERIFIED |
| epicac_lights, epicac_max7219, epicac_pca9685, epicac_beer_row_driver | EPICAC lights and two drivers | E rows D50 to D53, D20, D21, D44 | one of the two drivers falls away; the current of 56 lights is on no supply list | open; not in the oval scope |
| usb_hub_1, usb_hub_2 | USB hubs | A28 to A31 | 4 ports; own supply unknown | no use on the oval |
| unifying_rx, keyboard, mouse | wireless keyboard and mouse | A32 to A35 | 98 mA fits; the oval definition asks for one wired keyboard | no use as designed; a proposal would keep them |
| display | display | C HDMI row | a 3-prong cord earths the Pi | used after its check |
| nvme | NVMe drive | C M.2 row | length against the HAT (2230 or 2242) not measured | used after its check |
| pi_fan | old Pi fan | C FAN rows | 4-pin connector; model unknown | used after its check |
| power_bar | old power bar | none | rating unknown; the oval needs 8 spaced outlets | no use as designed |
| cable_usb_csb1 | old USB lead to the command station | A23 to A27 | carries 5 V and was in the fault path | no use |
| cable_usb_mega | old USB lead to the Mega | A18 to A22 | was in the fault path; a new one is planned | no use |
| cable_usb_hub | USB lead to the hub | A28 to A31 | with the hub | no use |
| cable_hdmi | old HDMI cable | A44 | was in the fault path; its Pi end is not recorded | no use as designed |

### 3.2 Bought, ordered and approved parts

| part | state | connection | voltage, current, level, connector, quantity | use |
|---|---|---|---|---|
| 3 flat cars (53 ft two, 60 ft one), 6 box cars, more cars | bought | track | cars draw no current: no detector sees them without resistor wheelsets, which are not bought | used |
| Locomotives 6313, 3176, 645 with 688 | bought | track rows | 2.0 A and 3.0 A trips fit one or two locos by estimate; no current measured. 645 and 688 were sold without decoders, two LokPilot 5 were bought for them | used |
| 2 decoders LokPilot 5 | bought | inside 645 and 688 | 1.5 A motor; also runs on plain DC, so the DC setting must be off | used |
| Flex track, 23.8 m in two purchases; rail joiners; feeders; 4 buffer stops; rerailer | bought | track rows | rail code not confirmed on the table; part is laid on the oval; about 16 m needed in use in Phase 1 | used |
| 6 large turnouts in two purchases | bought | D frog rows | 4 on the oval, so 2 free; Phase 1 lays 6, uses 2; frog type to be read under each | used |
| 4 BD20 in one purchase | bought | C, D BD20 rows | oval needs 6, Phase 1 5 plus dead sections | used, short |
| 3 more BD20 (D-697) | approved, no order recorded | C, D BD20 rows | with 4 in hand this makes 7, with 3 it makes 6 | used |
| Infrared beam sensors, type not recorded | bought | none on the track | the foul beams must be 38 kHz and read fouled on a broken wire (D-416); an Adafruit 2167 type reads clear on a cut wire. Read the label | no use at the turnouts unless shown to be the 38 kHz kind |
| 8 servos, 16 switches, tags, servo controller, wire | bought | D rows | tags of that purchase: type not recorded (the blue tags or 125 kHz) | servos and switches used |
| Piano wire | bought | servo to tie bar | diameter not recorded | used |
| 20 AWG wire | bought | C feeders | fits feeders at 2 and 3 A trips; too thin for the bus; length and insulation rating not recorded | used |
| Wire connectors | bought | C bus joints | rating for three 16 AWG not recorded | UNVERIFIED |
| USB A to C cable | bought | none | carries 5 V: must not join isolator 1 to the command station | no use there; bench only behind the no-5 V lead rule |
| Power cord for the command station | bought | not recorded | may be the old 12 V supply or a cord; read the label | UNVERIFIED |
| Motor shield | bought | none | see motor_shield above | no use now |
| Fridge controls and hardware | bought | not on the test track | contents not recorded | other area |
| Solder, glue, wire cutter, rail cutters, multimeter, printing filament, figures | bought | none | multimeter: needs AC volts, 20 Mohm and 10 A ranges (oval item 68), not recorded | tools and scenery |
| 2 EX-CSB1 with 15 V 5 A supplies | ordered | C rows | see Table 1 | used |
| 4 USB isolators and 4 USB-A to Micro-B leads | ordered | C isolator rows | 3 on the oval; the fourth is the spare or for the order station | used |
| 1 clock DS3231 | ordered | D clock rows | 5 V fits; one for four boxes and 16 later. The oval scope has no street lamps | used in TC-01 |
| 50 tags, 25 mm | ordered | no wire | see rfid_tags | used |
| 15 PN532 readers | ordered | D reader rows | 12 on the oval, 3 spare; full layout 16, so 1 short | used |
| 4 Megas with shields and CAN parts | approved, no order recorded | D rows | list has 5 sets | needed |
| 200 resistors 3.3 kohm for wheelsets, wire glue | approved, no order recorded | no wire | at 15 V: 4.5 mA and 68 mW each (calculated); under the 8 mA of one BD20, so two axles per car | needed |
| 10 Rev H boards; unloader and wall lift parts | approved, no order recorded | not on the test track | other area | other area |
| 2 GST40A12, adapter, cord | approved, no order recorded | C PSU rows | two adapters and two cords are needed, one of each is named | needed |

### 3.3 Parts a design needs that are on no list, or only as a money allowance

Checked against finances.md, the order list of 2026-12-21 and the inventory. Quantities are for the oval.

| part | quantity | needed for |
|---|---|---|
| G2R-2 DC5 relay | 2 a box, 8 | keep-alive and servo supply |
| 6N137 with 510 ohm flameproof, 1N4148, 1 kohm, 0.1 uF | 2 a box, 8 | DCC proof |
| Tap fuse and holder, 6-way tap strips | 8 | C, D tap rows |
| CD74HC123E and TL7705ACP with R and C | 1 a box, 4 plus 1 | keep-alive; the list has a money allowance only |
| Coil MOSFET | 2 a box, 8 plus 2 | frog relay coils |
| 8 more OKI-78SR | 13 against 5 | three rails a box |
| Resettable fuses, six a box | 24 plus 6 | every 5 V feed |
| 2 A fuses, holders, 2-way fuse blocks, Schottky diode | 4, 2, 4 | 12 V feed |
| C13 cords and barrel adapters | 2 and 2 | GST40A12; one of each is approved but not named |
| MCP2515 reset resistor and capacitor | 1 a box | reset pin |
| 270 ohm load of the R1SX | 1 a box | bus supply |
| RJ45 breakouts | 8 plus 2 | the jack on the list does not fit the board |
| TRACK POWER STOP, two-outlet tap, always-on bar | 1 each | mains |
| Hut 0 supply 9 V | 1 | hut 0 |
| No-5 V USB leads and their breakouts | 2 | command station, bench |
| A to B lead, 1 m | 1 | hut 0 |
| Wired keyboard, HDMI lead, microSD card | 1 each | Pi |
| Terminal strips, 16 AWG bus wire, 18, 22, 24 AWG cable, bus splices | oval 3.1 and 3.6 | track and node wiring |
| RailSync resistor 1.8 kohm | 1 plus 1 | C rows |
| Self-flashing LED and the 220 ohm resistor of light 5 | 6 | block light 5 |
| Light P with resistor and its 0 V conductor | 6 | block light P |
| 5 mm signal LEDs in three colours | 48 | the list has 3 mm, 80 pieces, as an estimate |
| Light terminal board, 20-pin and other plug families, ribbon 28 AWG, 30 AWG wire | 1 set a box | lights |
| Street lamps and third lamp driver | 3 lamps a box | drawn beside the hut |
| Reader covers, masts, block light housings (printed) | as drawn | print files exist, not on a list |
| Bent steel wire link, switch bracket, box | 1 set a box | not designed |
| PCA9685 board, 2 x 5 ribbon, 1 kohm OE pull-up | 1 | temperature bar |
| Isolator standoffs and covers | 3 sets | isolators |
| AVR programmer, 5 V USB-serial adapter, bench supply, load resistors, logic analyser | 1 set | bench steps 10 to 28 |

## 4. Gaps, not judged

### 4.1 Pins and contacts with two uses

- No pin is assigned twice on the node pin table of the oval, and none in the inventory, except the shared I2C bus.
- Hut 0 D20 and D21: five items share the bus (0x40, 0x41, 0x42, 0x43, 0x58 to 0x5B). The addresses differ. With 10 kohm pull-ups on every board the total falls to about 1.67 kohm at the limit of 3 mA (inventory note). The D-408 design leaves only 0x43 and perhaps EPICAC there.
- Hut 0 D31, D32, D33: drawn once to a loose lamp (W009 to W017) and once to ribbon pins 7 to 9 of the enclosure face. On which side of the ribbon the 220 ohm resistors sit is not recorded.
- Hut 0 D24 and node TC-01 D32 both claim the BD20 of block B1; det_b2 to det_b6 likewise claim D25 to D29 of hut 0 and D32 or D33 of the nodes.
- Hut 0 D17 and D19: the wiring file and kitt_mega say D17 for the Grove reader, the bench sketch says D19. The reader is to be removed.
- Hut 0 D50 to D53 with D44, against D20 and D21: two EPICAC drivers are drawn side by side and only one will be built.
- Node A2: block light 5 in the oval pin table, free in D-729.
- Node street lamps: A3 to A5 in oval-B-node.md, D22 to D24 suggested in the Fable check, no pins in the oval definition.
- K-KA pole 2 is now used by light 5 (D-729) and is not in the oval parts text.
- BD20 terminal 4 has two wires at the detector: V+ from the node and the anode of light 1.

### 4.2 Wires without a plug, or with a plug that does not fit

- Light beam plug: 6 contacts listed (2 x 3), three beams need 8 wires. Table 2 has 5 V, 0 V, three senders and three receivers.
- Block light P: its 0 V conductor is not in the 20-pin light plug list, which has +5 V and 16 returns only.
- Block light 5: its own pair from K-KA pole 2 is in no plug list.
- Block light 1: its pair to the BD20 screw terminals has no plug and no cable name.
- Street lamps: no plug, pins, lamp type or current.
- Clock on TC-01: "on the node board", no plug or socket named.
- Frog relays: the listed screw sockets do not take the chosen relays; the relays are now to be soldered, and no wire landing is drawn.
- Green, black and tap plugs: the contents of the plug pack of each command station are not confirmed.
- CAN: the RJ45 jack on the order list does not fit 2.54 mm board; the CAN adapter gives its terminal order two ways.
- Presence wire of the BD20 plug: required for hut 0, no pin assigned. On the nodes the self-test through the hole takes its place.
- Hut 0 lamp and bar leads: which shield port each uses is not recorded, and whether the shield has 3-pin ports for them is not known.
- Stage 2 (second sheet with a wye): no wiring at all.

### 4.3 Files that disagree

| about | one file says | another says |
|---|---|---|
| BD20 in hand | 3 (D-341, oval item 10, order state of 2026-12-23) | 4 bought (D-737, finances section 4); 6 in the full-size draft (D-697 counts 3 more); inventory lists 1 |
| Hut 0 Mega power | from the Pi over USB, status known (kitt-system.toml) | own supply, USB for data only (D-242) |
| BD20 of B1 | status known (kitt-system.toml) | not wired now (inventory) |
| Command station supply | 12 V (kitt-system.toml, parts.csv) | 15 V 5 A in the kit (D-687) |
| Track trip | 5.0 A (kitt-system.toml) | 3.0 A and 2 x 2.0 A in the KITT builds, not written (oval 4.2) |
| Command station input | 10 to 25 V and 12 to 25 V (ex-csb1.toml) | jack rated 24 V, 5 A (audit PA-2) |
| RailSync input | not used by KITT (ex-csb1.toml) | used on the booster (D-440) |
| Stop | in one 12 V lead (kitt-system.toml) | on the mains side of both supplies (oval 4.1) |
| Detectors | hut 0 D24 to D29 (inventory, installation.md) | nodes D32, D33 (D-587, oval 6.3) |
| Self-test pins | D4, D5, two turns (oval-B-node.md) | D11, D12, four turns (oval 6.3, L13) |
| Readers | SPI, 3 chip selects, one central 5 V supply (reader and order lists of 2026-12-21) | serial ports, own regulator in each box (D-585, oval 6.3) |
| Servo and point switches | SG90 class, reeds (order list); not chosen (inventory) | Adeept AD002 and 16 microswitches in hand (D-687) |
| 5 V regulators | 5 (order list) | 13 (oval item 32) |
| 12 V supplies | 1 (order list) | 2 (D-633) |
| Motor shield | planned, not known whether bought (inventory) | bought (finances section 4) |
| Clock | model not recorded (oval U-30) | DS3231, Adafruit 3013 (finances F-12) |
| Signal LEDs | 3 mm (oval item 44, order list) | 5 mm (D-719) |
| Light current and resistor | 15 mA each, 0.24 A (oval 4.3); 10 mA, 330 and 180 ohm (oval-B-node.md) | 470 ohm, about 0.1 A (D-735, signal page) |
| Light fuse | 0.5 A (oval 4.3) | 0.25 A advised (signal pages, Fable check) |
| Block light colours and count | five lights, three white and two red (inventory, block-lights.md) | six lights: P and 3 white, 1 and 2 red, 4 and 5 yellow (D-729, D-731) |
| Driver of block lights 2 to 5 | PCA9685 at 0x46 with OE on D4 (block-lights.md) | TBD62083APG on node pins (D-408, oval 6.3) |
| Servo room | stall 0.9 A leaves room (hut page) | 1.00 A (oval 4.3) |
| Servo place | under the table (servo page) | on top of the board (D-730) |
| Frog relays | in screw sockets (oval item 31, 6.4) | soldered, no socket fits (D-735) |
| Beam plug | 6 contacts (oval 6.6) | 8 needed (hut page) |
| CAN sample point | 75 % (oval L11) | 87.5 % (oval-B-node.md) |
| Keep-alive threshold | 4.46 to 4.64 V (oval item 33a, from the product page) | 4.5 to 4.6 V at 25 C (maker sheet SLVS028K) |
| Hut 0 bar | built on hut 0 (main, pi-temp-bar.md) | outside the oval system (oval 1.1) |
| Shield | v1.3 in hand (inventory) | KS0006 "V1" to buy; whether they are the same is not known |
| Lowest input of the KS0002 | 7 V | 6 V, both on the same maker page |
| Turnout length | 258 mm (SL-E89 page) | 259 mm (SL-E88 page) |
| Motor shield input | 9 to 25 V (maker page read today) | 9 to 30 V (audit P-12) |

### 4.4 Figures that touch or pass a limit, for the judges

- 2N7000 on the K-KA and K-SV coils: 0.106 A, where the maker promises 0.075 A at a 4.5 V gate (5.3 ohm there).
- Accessory rail: 1.502 A of 1.5 A with a 1.00 A servo and both frog coils, before light P, a second block or street lamps. The servo current is not published.
- Voltage watcher and Mega brown-out: the watcher acts between 4.5 and 4.6 V at 25 C, the Mega level (fuse 0xFC) lies between 4.1 and 4.5 V. The two ranges meet at 4.5 V.
- CAN bus supply: up to 5.75 V from the converter at light load against 5.5 V recommended and 6 V maximum.
- Lamp driver input: off is sure at 0.6 V or less, while the Mega promises only 0.9 V, at 20 mA. The low level at 0.1 mA is not tabulated.
- Crystal: wants 18 pF; two 22 pF capacitors give about 11 pF plus stray.
- Keep-alive relay gate and the three beam enable gates: no pull-down is drawn. The timer reset wire has a pull-up, so a break there leaves the undervoltage cut-off dead and unseen.
- BD20: the 8 mA trip is "typical" in the maker manual; hole size and the effect of terminal 4 on LOGIC are not stated. A broken LOGIC or GND wire reads clear.
- Reader boards: the maker claims 5 V levels but gives no threshold; whether the ordered boards are that design is not known.
- Isolators: three draw about 0.90 A from the Pi (derived), of 1.6 A shared with the fan.

### 4.5 Open figures settled by a maker sheet today

- A12 on the Mega can take the second DCC signal: it is PCINT20 (oval U-25).
- Timer: pulse = 0.45 x R x C at 5 V, R at least 5 kohm; unused half must be tied (part of oval U-27).
- Voltage watcher: 3.5 to 18 V, 16 mA, open collector, delay = 13 000 x C (part of oval U-27).
- TSAL6200: 1.35 V typical, 1.6 V at most, at 100 mA (part of oval U-38).
- LokPilot 5: 1.5 A motor, 2.0 A in all, and it runs on plain DC, which bears on oval U-7.

### 4.6 Not read, or read without the figure needed

Adeept AD002 (no stall current or voltage range), the microswitches (no maker), ADuM4160 and ADuM5000 (site did not answer), TLP2361 (404), SH-C30G (no current, isolation rating or listen-only statement), KS0006 (429 and 404), the 15 V kit supply, the Peco wiring sheet, the 8 MHz crystal, tap and resettable fuses, LEDs, coil MOSFET, plugs, Tsunami2 and LokSound. Sheets marked "read by the project earlier" were not opened again.

## Fable check

Checked 2026-12-25 for D-759, on paper only: nothing was powered, bought, flashed or connected, and no seller, price or stock was looked up. Every row of Tables 1 and 2 and of sections 3.1 to 3.3 has one verdict: 669 row ids. The rows of section 3 had no ids, so they are numbered here in the order of their tables (S1, S2, S3).

**Counts.** OK 273, CHANGE 190, NOT POSSIBLE 4, UNVERIFIED 202; together 669. OK means the row holds on paper against the sources and, where one is named below, the maker's sheet. It is not a test result.

**Does the test track work on paper as drawn: no.** The oval is close: its faults are small parts and missing pull-downs, one relay type that fits nothing, and one plug list. Phase 1 has no connection rows at all in this list, so its fit can be judged for the parts only.

### Maker sheets really opened for this check

Text taken from the maker's own file and read: NCE BD20 manual (07/01/02), TI TL7705A (SLVS028K), TI CD74HC123 (SCHS142F), TI ISO1042, RECOM R1SX (rev. 7/2023), Omron G2R, MEAN WELL GST40A, Vishay TSSP4038 (rev. 2.4), Vishay 6N137, Microchip 2N7000 (DS20005695A), Murata OKI-78SR (W36, C07), Toshiba TBD62083A (2026-05-13).

Tried and not reached: ADuM4160 and ADuM5000 (no answer, two tries). Not tried, so still as the list says: ATmega2560, MCP2515, PCA9685, PN532, DRV8874, TSAL6200, the Pi and command station pages, KS0002, KS0006, AD002, SH-C30G, TLP2361, DS3231, LokPilot 5, and every fuse, LED, plug and cable.

### Findings, worst first

1. **Frog and keep-alive relays fit nothing (H36, H37, D050 to D053).** The maker's drawing puts the pins on 3.5, 7.5 and 20 mm centres in 1.3 mm holes, and the sheet says there are no sockets for these types. They go neither into the 2.54 mm perfboard nor into the listed screw sockets. Fix: the plug-in version of each relay with its own screw socket, or a made board. H37 is also on no order list.
2. **An open block feeder gives a dead block that reads clear with a train in it (C034 to C045).** The self-test proves the detector, the taps prove the bus, nothing proves the feeder. No fault row of the oval was found for it. Fix: two feeders through the hole where they fit, and a block stays occupied until the train is proven in the next.
3. **The keep-alive timer can close its relay by itself (H39, D021).** The 123 type starts a pulse when its reset is released while A is low and B is high, and D7 floats while the Mega is in reset. Fix: trigger on B, A to 0 V, 10 kohm from D7 to 0 V, or the 423 type.
4. **The CAN isolation is weaker than the list says (H53, D080 to D082).** The converter is a surface-mount part with 1 kV DC for one second and functional insulation only, beside a bus chip rated 5000 V. It is not regulated: 5.5 to 5.75 V at idle against 5.5 V recommended for the chip. Fix: the /H type, a heavier load or a regulated type, measured on the bench set.
5. **The 2N7000 is used beyond what its maker promises (H41, D019, D031).** 75 mA at a 4.5 V gate against a 106 mA coil. Fix: the coil MOSFET for all four coils, specified at a 2.5 V gate, because wire B gives the K-RT gate only about 4.3 V (H42, D048).
6. **Six gates and one reset wire are unsafe on a break or in reset (D020, D027, D116, D122, D128, D136).** Fix: 10 kohm to 0 V on each gate, and the pull-up and pull-down of D027 placed so that a break holds the timer in reset.
7. **The voltage watcher needs two parts that have no row (H40, D026).** 0.1 uF on REF, and the second reset input tied off.
8. **Two plugs cannot carry their wires (H60, D114, D120, D126, D154, D175).** Beam plug: 6 contacts for 8 wires. Light plug: no 0 V for light P, no pair for light 5.
9. **Accessory rail at 1.502 A of 1.5 A (D005, D011, D012, H38).** Before light P, a second block and street lamps, and with a servo whose stall current nobody has published.
10. **Resistor wheelsets have no margin (S2-24).** Two axles of 3.3 kohm draw 8.5 to 9 mA against a typical 8 mA. The manual allows two turns of the feeder up to 10 A and gives 4 mA then.
11. **Quantities for Phase 1.** Megas 4 approved for 6 boxes (H11); regulators 5 for 3 a box (H38); isolators 4 for 5 or more (H25); a powered hub (H32); clocks 1 for one per node (H61); turnouts 6 owned while 4 lie on the oval and Phase 1 lays 6 (S2-05); cords and adapters 1 for 2 (C007).
12. **Hut 0.** Each lamp pin is drawn to two lamps (B09 to B11), and the source of the bar's 5 V is not decided (B03, H20).
13. **Old wiring that must not come back (A05 to A08, A18 to A31, A36 to A39),** and 55 inventory pin rows that are superseded but still on main (E001 to E013, E053 to E094).

### Rows that are missing from the list

- **A ground-fault device.** Required for the full-size layout, so for Phase 1 (D-451); an option for the oval (oval item 5a). It is on no row.
- **Phase 1 wiring.** Table 2 stops at the oval. There is no row for a hatch node (its two extra inputs on D4 and D5), a zone node (reader, beams, barrier arms of D-758), a hut with two blocks, the 14 AWG bus, the four laid but unused turnouts (locked points, frog feed, a signal that stays red), or the station link. The Phase 1 draft itself predates D-733 and D-739, so the detector count of Phase 1 cannot be derived.
- **Section 3.2.** The first Pi kit and the first command station (both bought, both dead) are in 3.1 but not among the bought lines; so what survives of the kit (supply, fan, cable) is tied to no purchase. The approved replacement Pi, M.2 HAT+ and 27 W supply and the approved pack of anti-metal tags are not listed. The four conditional lines of the finance record (more detectors, more readers, one more isolator, the protection parts) are not shown.
- **Pins of chips.** TL7705A pins 1, 2 and 6; the common pin 10 of both lamp drivers (keep it at the light supply); the second trigger input of the timer; the 0.1 uF capacitors of oval item 60.
- **A fifth id strap on A13.** Four straps give 15 ids; Phase 1 has 6 nodes and fits, the full layout has 20.
- **Parts of the oval list with no row and not in 3.3:** insulated rail joiners (item 11), perfboard and IC sockets (55, 56), an adapter board for the bus chip, the screw breakout of the CAN adapter (20) beside the node breakouts, the USB current meter, spring balance and feeler gauge, the reed relay and the clip-lead resistors of the bench steps (74 to 80).

### One verdict per row

Ranges stand for every id in them. A reason is given for all but OK.

**Table 1, hardware (70).** OK 24, CHANGE 12, NOT POSSIBLE 3, UNVERIFIED 31.

- OK: H01, H05, H07, H08, H09, H14, H16, H17, H24, H26, H28, H30, H31, H43, H46, H47, H48, H51, H52, H55, H59, H68, H70, H21.
- H02: UNVERIFIED. Maker sheet not read; takes 2230 and 2242 drives only and the drive length is not measured.
- H03: UNVERIFIED. Was in the fault of 2026-12-15, not checked; length and current not read.
- H04: UNVERIFIED. Current not published; it shares the 1.6 A of the USB sockets; the old fan is unchecked.
- H06: UNVERIFIED. The 3.0 A and 2 x 2.0 A trips are not written or flashed; as shipped two outputs can ask 10 A of a 5 A supply and jack; which board is the booster version is not on the order. Quantity fits: 2 boards give the 3 districts and the programming track of the oval and of Phase 1.
- H10: UNVERIFIED. Board not identified; its ports and pins are not recorded.
- H11: CHANGE. Quantity: Phase 1 needs 6 boxes (2 turnout, 2 hatch, 2 zone) and a bench set, 4 are approved; a clone board, its regulator and brown-out fuse are to be read at the bench; Mega or Nano is still open (D-539).
- H12: UNVERIFIED. Maker page not reached; height of Mega, shield and plugs in the hut not measured.
- H13: UNVERIFIED. Other area, not checked here.
- H15: UNVERIFIED. Maker unknown: plug polarity, floating output and behaviour at overload are not known; 4.15 A of 5 A on the booster is 83 % of supply and jack.
- H18: UNVERIFIED. Rating not read, was in the fault; a 3 A supply leaves the sockets 0.6 A, too little for two isolators.
- H19: UNVERIFIED. Not chosen; must be regulated 9 V, two-prong with a floating output, 5.5 x 2.1 mm centre positive.
- H20: CHANGE. Undecided and on no list. The bar needs 56 mA: from the Mega 5V pin the regulator holds 0.146 A x 3.2 V = 0.47 W of 0.77 W at 9 V (calculated). A separate supply joins its 0 V to hut 0, so it must float too, and it leaves the bar board unpowered while the Mega drives its inputs.
- H22: UNVERIFIED. Part not confirmed: no Canadian mark seen; must stay off after a mains cut, to be proven.
- H23: UNVERIFIED. Not chosen; the tap on the socket of the stop is to be checked against the listing rule. A ground-fault device is on no row: see missing rows.
- H25: CHANGE. Quantity: 4 ordered cover the oval (3 and a spare); Phase 1 adds the station link and a rated isolator for the machine boards (D-695), so at least 5. Rating still unverified: the chip sheets did not answer again today (two tries).
- H27: UNVERIFIED. To be made; whether the USB chip of the command station answers with no 5 V on the lead is a bench test; many USB-C plug breakouts bring out power only.
- H29: UNVERIFIED. No current figure (limit 100 mA behind the isolator), no isolation rating, no listen-only statement, terminal order given two ways.
- H32: CHANGE. Phase 1 has 5 or more USB devices on 4 sockets: a self-powered hub proven not to feed back into the Pi is needed, and the Phase 1 column says 0; the two hubs in hand are not shown to be that.
- H33: UNVERIFIED. Display unchecked, label not read; a 3-prong cord earths the Pi side, which the isolators allow.
- H34: UNVERIFIED. No stall current and only 4.8 V given; the rail is 5 V and the 1.00 A room rests on a guess; 8 in hand cover the oval (4) and Phase 1 turnouts (2), the barrier arms of D-758 are not counted.
- H35: UNVERIFIED. Maker unknown: least reliable load, force and travel not known; 0.05 to 0.26 A at 5 V is the load.
- H36, H37: NOT POSSIBLE. Maker sheet opened: the pins stand on 3.5, 7.5 and 20 mm centres in 1.3 mm holes, so the relays fit neither a 2.54 mm perfboard nor the listed screw sockets (the sheet says no sockets for these types). Choose the plug-in version of each relay with its screw socket (10 A is enough behind a 3 A trip; read its coil and least load first), or a made board. Coil 106 mA, 47 ohm, must operate at 70 % and least load 100 mA (single pole) and 10 mA (two pole) at 5 V are confirmed. H37 is on no order list.
- H38: CHANGE. Quantity: 5 approved, 13 for the oval, 3 per box in Phase 1. Sheet opened: 7 to 36 V, 1.5 A, limit 2.5 / 3.5 / 5.0 A, no reverse protection, 2 A fast fuse advised. The accessory rail stands at 1.502 A of 1.5 A on paper (see D005).
- H39: CHANGE. Sheet opened: the 123 type also starts a pulse when its reset goes from low to high while A is low and B is high (the 423 type does not). Trigger on B, tie A to 0 V and pull D7 down, or use the 423, so that the release of the voltage watcher cannot close the keep-alive relay by itself.
- H40: CHANGE. Sheet opened: 3.5 to 18 V, threshold 4.5 to 4.6 V at 25 C only, 0 to 70 C part. It needs 0.1 uF on REF and its second reset input tied off; neither has a row or a part.
- H41: CHANGE. Sheet opened: 75 mA is all the maker promises at a 4.5 V gate. Fine for the 20 mA beams, not for the 106 mA coils of K-KA and K-SV: use the coil MOSFET there too.
- H42: CHANGE. Not chosen. The K-RT gate is wire B, about 4.3 V after fuse and contact, below the 4.5 V of the wanted figure: ask for 0.5 ohm or less at a 2.5 V gate, and use the same part for all four coils (4 a box).
- H44: UNVERIFIED. Not chosen: voltage rating and fusible type to be read; 4.5 W for 2 s in a mains fault.
- H45: UNVERIFIED. Not chosen: 250 V, hot resistance 674 ohm or less and opening in 2 s must be read from its sheet; the taps are not safe against mains until then.
- H49: UNVERIFIED. 5 V on the 4-pin header is the maker's claim without figures; whether the 15 boards are that design is not known; the chip itself is a 3.3 V part.
- H50: UNVERIFIED. UID length and reading distance over metal not known.
- H53: CHANGE. Sheet opened: a surface-mount part, 1 kV DC for 1 s, insulation grade functional only (the /H type: 3 kV DC), not regulated: +10 % typical and +15 % at most at 10 % load, so 5.5 to 5.75 V at the bus chip against 5.5 V recommended. Take the /H type, load it harder or regulate it, and plan its footprint.
- H54: UNVERIFIED. Not chosen; must fit a 2.54 mm board, shell pin open.
- H56: CHANGE. 5 mm is decided (D-719), the order list has 3 mm; resistor 470 ohm (D-735).
- H57: UNVERIFIED. Fixture and self-flashing LED not chosen.
- H58: UNVERIFIED. Not chosen: hold current, resistance after a trip and voltage to be read.
- H60: NOT POSSIBLE. As listed it cannot be built: the beam plug has 6 contacts for 8 wires, the 20-pin light plug has no 0 V for light P and no pair for light 5, and the perfboard takes neither the relay pins nor the surface-mount converter and bus chip without adapters; box and brackets are not designed.
- H61: CHANGE. Quantity: one clock per node is decided (D-555), 1 is ordered; the oval needs 1.
- H62: UNVERIFIED. Lamp type, voltage, current, plug and driver not designed.
- H63: UNVERIFIED. Manual opened: no supply needed for LOGIC, 10 mA at 12 V, good to 12 A with one turn, hole size not given, 8 mA is typical. Count: 4 bought and 3 approved make 7 for the 6 of the oval; the Phase 1 count is not derivable (see missing rows).
- H64: UNVERIFIED. Frog type to be read under each; 6 owned, 4 on the oval, Phase 1 lays 6.
- H65: UNVERIFIED. Rail code not confirmed; 23.8 m bought against the oval plus about 16 m: lengths are estimates.
- H66: UNVERIFIED. No current measured; decoder sheets of two types not read.
- H67: UNVERIFIED. Sizes chosen, lengths and ratings not; only 20 AWG is in hand.
- H69: UNVERIFIED. Board not chosen: the pull-down on OE decides the pull-up value.

**A, as it stands (44).** OK 13, CHANGE 22, NOT POSSIBLE 0, UNVERIFIED 9.

- OK: A09 to A17, A32 to A35.
- A01 to A04: UNVERIFIED. Record of the dead board; which rail, gauge and length are not recorded.
- A05 to A08: CHANGE. Not to be re-made: a broken LOGIC or 0 V wire reads clear; the detector moves to TC-01 with the self-test (D-587).
- A18 to A31: CHANGE. Not to be re-made: no isolator and 5 V carried (D-451, D-686); replaced by C052 to C071.
- A36 to A39: CHANGE. To be removed (D-341): it cannot read the 13.56 MHz tags.
- A40 to A43: UNVERIFIED. Old supplies, rating not read, in the fault path; the new boards run on their own 15 V kits.
- A44: UNVERIFIED. Old cable from the fault path; its Pi end is not recorded.

**B, stage 0 (43).** OK 39, CHANGE 4, NOT POSSIBLE 0, UNVERIFIED 0.

- OK: B01, B02, B04 to B08, B12 to B43.
- B03: CHANGE. Source of the 5 V not decided (see H20); the bar document says the board's 5 V on ribbon pin 1.
- B09 to B11: CHANGE. Each pin is drawn to two lamps (the loose lamp and the face): keep one, 29 mA would pass the 20 mA the maker tests at; record on which side of the ribbon the 220 ohm sits.

**C, stage 1 shared (109).** OK 53, CHANGE 19, NOT POSSIBLE 0, UNVERIFIED 37.

- OK: C001, C004, C015 to C018, C022 to C025, C028, C029, C032, C033, C046, C053 to C057, C063, C064, C066 to C078, C086 to C089, C095 to C104, C105, C106, C108, C109.
- C002, C003: UNVERIFIED. Stop part not confirmed.
- C005: UNVERIFIED. Label not read.
- C006: UNVERIFIED. Supply not chosen.
- C007: CHANGE. Two C13 cords and two adapters are needed, one of each is approved and none is named. Sheet opened: C14 inlet, 35 A inrush, 0.75 mA leakage at 240 V.
- C008 to C012: UNVERIFIED. Kit supply unknown: polarity, floating 0 V, overload behaviour; meter it before the first plug-in.
- C013, C014, C026, C027, C030, C031: CHANGE. The green plug: the maker suggests 18 to 22 AWG, 16 AWG with a ferrule may not enter. Plan the 0.15 m 18 AWG tail as the rule and read the plug's range on the part.
- C019 to C021: UNVERIFIED. Input part sheet not read (404); which pin of J110 is not recorded; the pair is taken from the main bus, so a train across a gap can feed the booster's own output back (oval F36).
- C034 to C045: CHANGE. A block with an open feeder is dead and reads clear with a train standing in it. The self-test proves the detector and the taps prove the bus, neither proves the feeder, and no fault row of the oval names this case (keyword search only). Give each block two feeders through the hole where it fits, and keep a block occupied until the train is proven in the next. Hole size against one 20 AWG and four 30 AWG turns is not published.
- C047 to C051: UNVERIFIED. Tap fuse and resistors not chosen; the current of 8 to 14 mA and the cover against mains depend on the fuse.
- C052: UNVERIFIED. 0.30 A each is derived, not from a sheet.
- C058 to C061: UNVERIFIED. Lead to be made; enumeration with no 5 V in the lead is a bench test.
- C062, C065: UNVERIFIED. Adapter current not published against 100 mA.
- C079 to C082: UNVERIFIED. Cooler current not published; old fan unchecked.
- C083, C084: UNVERIFIED. Sheet not read; drive length not measured.
- C085: UNVERIFIED. Display unchecked.
- C090 to C093: UNVERIFIED. Terminal order printed two ways: read it on the unit.
- C094: UNVERIFIED. How the 120 ohm is switched is not published: with power off the bus must measure 60 ohm; fit a 120 ohm on breakout screws 1 and 2 if it reads 120.
- C107: UNVERIFIED. Adapter and fuse block not chosen: 3.34 A or more.

**D, one turnout node (192).** OK 117, CHANGE 26, NOT POSSIBLE 1, UNVERIFIED 48.

- OK: D002 to D004, D006 to D010, D013, D016, D018, D022 to D025, D029, D030, D032, D033, D040 to D045, D049, D054 to D072, D074 to D079, D083, D088, D091, D093, D096, D098, D101, D102 to D104, D106 to D110, D112, D113, D115, D121, D127, D117 to D119, D123 to D125, D129 to D131, D132 to D135, D137 to D153, D167 to D174, D179 to D186.
- D001: UNVERIFIED. Diode not chosen.
- D005: CHANGE. Accessory rail: 1.502 A of 1.5 A on paper with 15 mA lamps and a guessed 1.00 A servo; light P, a second block and street lamps come on top. Redo the sum at 470 ohm (about 1.36 A), measure the blocked servo, take a 2 A regulator if it is over 0.9 A.
- D011, D012: CHANGE. Same rail sum as D005; the relay does not fit the board (H37).
- D014, D015: UNVERIFIED. Fuse not chosen; servo stall not published.
- D017: UNVERIFIED. Servo input threshold not published.
- D019: CHANGE. 0.106 A through a part promised for 0.075 A at a 4.5 V gate: use the coil MOSFET.
- D020: CHANGE. Add 10 kohm from gate to 0 V: with the Q wire open the gate keeps its charge and the relay can stay in.
- D021: CHANGE. D7 floats while the Mega is in reset and a floating input may trigger; and the 123 type fires once when its reset is released if A is low and B high. Trigger on B, A to 0 V, 10 kohm from D7 to 0 V.
- D026: CHANGE. Sheet: 0.1 uF on REF (pin 1) and the second reset input (pin 2) tied off; no row, no part. Threshold 4.5 to 4.6 V meets the Mega's 4.1 to 4.5 V at 4.5 V: safe both ways, since a Mega in reset stops the pulses and the relay opens within 0.1 s.
- D027: CHANGE. A break leaves the cut-off dead and unseen. Put the 10 kohm pull-up at the watcher and 100 kohm to 0 V at the timer pin: a break then holds the timer in reset (4.55 V high level, calculated).
- D028: UNVERIFIED. Capacitor value open; delay = 13 000 x C confirmed on the sheet.
- D031: CHANGE. As D019.
- D034: UNVERIFIED. Fuse not chosen: 1.2 ohm or less after a trip is needed for the coil voltage.
- D035 to D039: UNVERIFIED. Switch maker unknown: least load, force and travel; 0.05 A is kept flowing by the 100 ohm.
- D046, D047: UNVERIFIED. Coil MOSFET not chosen (H42).
- D048: CHANGE. The gate sits on a wire that leaves the box and reaches about 4.3 V only: a part rated at a 2.5 V gate, with a series resistor and a clamp at the gate.
- D050 to D053: CHANGE. Relay pins do not fit the board or the sockets (H36): no landing for the 18 AWG frog wires is drawn; a hand-wired board track must not carry the 3 A trip current.
- D073: CHANGE. The reset resistor and capacitor are on no list.
- D080, D081: CHANGE. Surface-mount part with functional insulation of 1 kV DC only (H53).
- D082: CHANGE. Up to 5.75 V at idle against 5.5 V recommended (6 V absolute); 270 ohm is only 9 % load. A heavier load, a regulated converter, or measure it on the bench set first.
- D084 to D086: UNVERIFIED. Breakout not chosen.
- D087, D092, D097: UNVERIFIED. Fuse not chosen; reader current from a part file.
- D089, D090, D094, D095, D099, D100: UNVERIFIED. 5 V levels are a claim without figures and the boards may be clones: measure the idle level of both lines before a Mega is joined.
- D105: UNVERIFIED. Hole size and working frequency are bench items (step 19a).
- D111: UNVERIFIED. As D105.
- D114, D120, D126: CHANGE. Three beams need 8 wires and the plug has 6: a 2 x 4 header and an 8-wire lead.
- D116, D122, D128: CHANGE. Add 10 kohm from each gate to 0 V: the gates float while the Mega is in reset.
- D136: CHANGE. Add 10 kohm from the carrier gate to 0 V.
- D154: CHANGE. Fuse 0.25 A for about 0.1 A of load on 28 AWG, not 0.5 A; the plug needs a 0 V conductor.
- D155 to D166: UNVERIFIED. Plug positions and driver inputs not recorded; LEDs not chosen.
- D175: NOT POSSIBLE. The 20-pin plug has +5 V and 16 returns and no 0 V: this wire has nowhere to go until the plug list changes.
- D176 to D178: UNVERIFIED. LED not chosen; the pole wants 10 mA at 5 V (sheet) and a flashing LED draws less on average; the pair is in no plug list.
- D187 to D192: UNVERIFIED. Nothing designed: lamp, current, plug, pins and a third driver on no list.

**E, pins of the inventory (103).** OK 2, CHANGE 55, NOT POSSIBLE 0, UNVERIFIED 46.

- OK: E095, E096.
- E001 to E013: CHANGE. Superseded, still in the inventory on main: retire the items so nobody wires them; E005 to E009 read clear on a broken wire.
- E014 to E052: UNVERIFIED. Held paper of the old track lift, other area: not checked.
- E053 to E094: CHANGE. Superseded or moved (nodes, Rev H boards): retire in the inventory; E085 to E087 were never set up.
- E097 to E103: UNVERIFIED. Driver not chosen, two drawn side by side; current of 56 lights on no supply.

**3.1 inventory rows, numbered S1-01 to S1-53 in the order of the table.** OK 17, CHANGE 19, NOT POSSIBLE 0, UNVERIFIED 17.

- OK: S1-01, S1-02, S1-04, S1-06, S1-07, S1-09, S1-11, S1-15, S1-27, S1-39, S1-40, S1-45, S1-49, S1-50, S1-51, S1-52, S1-53.
- S1-03: UNVERIFIED. As H06.
- S1-05: UNVERIFIED. As H10.
- S1-08, S1-19, S1-21, S1-24, S1-25, S1-26, S1-29, S1-32, S1-37: CHANGE. No use: retire in the inventory.
- S1-10: UNVERIFIED. As H18.
- S1-12: UNVERIFIED. As H19.
- S1-13: CHANGE. As H20.
- S1-14: UNVERIFIED. As H22.
- S1-16: UNVERIFIED. Hole size.
- S1-17, S1-18: CHANGE. Inventory out of date: pins D25 to D29, one detector listed where 4 are bought and 3 approved.
- S1-20: CHANGE. 8 needed on the oval, on no order list.
- S1-22: UNVERIFIED. Other area, not checked.
- S1-23: UNVERIFIED. Open, no pin assigned.
- S1-28: CHANGE. Remove (D-341).
- S1-30: UNVERIFIED. As H50.
- S1-31: CHANGE. Inventory out of date; 12 beams of the 38 kHz kind needed.
- S1-33, S1-34: CHANGE. The inventory still puts them on hut 0; they belong to the machine boards.
- S1-35: UNVERIFIED. As H34.
- S1-36: UNVERIFIED. As H35.
- S1-38: UNVERIFIED. As H69.
- S1-41: CHANGE. Light P is not in the inventory; colours out of date (D-731).
- S1-42: UNVERIFIED. Size, colours and forward voltage not recorded.
- S1-43: UNVERIFIED. Driver not chosen.
- S1-44: CHANGE. As H32.
- S1-46: UNVERIFIED. As H33.
- S1-47: UNVERIFIED. As H03.
- S1-48: UNVERIFIED. As H04.

**3.2 bought, ordered, approved, S2-01 to S2-26 in the order of the table.** OK 7, CHANGE 7, NOT POSSIBLE 0, UNVERIFIED 12.

- OK: S2-01, S2-03, S2-06, S2-11, S2-13, S2-15, S2-22.
- S2-02: UNVERIFIED. No current measured.
- S2-04: UNVERIFIED. As H65.
- S2-05: CHANGE. 6 owned: the oval holds 4 and Phase 1 lays 6, so 4 are missing while the oval stays.
- S2-07: UNVERIFIED. No order recorded.
- S2-08: CHANGE. No use at the turnouts unless the label shows the 38 kHz kind (D-416).
- S2-09: UNVERIFIED. Tag type and wire not recorded.
- S2-10: UNVERIFIED. Diameter not recorded.
- S2-12: UNVERIFIED. Rating for three 16 AWG not recorded.
- S2-14: UNVERIFIED. What it is, is not recorded.
- S2-16: UNVERIFIED. Other area.
- S2-17: UNVERIFIED. Multimeter ranges not recorded.
- S2-18: UNVERIFIED. As H06, H15.
- S2-19: CHANGE. As H25.
- S2-20: CHANGE. As H61.
- S2-21: UNVERIFIED. As H50.
- S2-23: CHANGE. As H11; the set also lacks an adapter for the bus chip, and the converter is surface-mount.
- S2-24: CHANGE. 3.3 kohm draws 4.2 to 4.5 mA an axle; two axles give 8.5 to 9 mA against a typical 8 mA with one turn: no margin. The manual allows two turns to 10 A and gives 4 mA then: pass the feeder twice, or use a lower value.
- S2-25: UNVERIFIED. Other area.
- S2-26: CHANGE. As C007.

**3.3 on no list, S3-01 to S3-29 in the order of the table.** OK 1, CHANGE 26, NOT POSSIBLE 0, UNVERIFIED 2.

- OK: S3-25.
- S3-01: CHANGE. Confirmed missing; choose the type that fits a socket (H37).
- S3-02 to S3-23: CHANGE. Confirmed: needed and on no order list.
- S3-24: UNVERIFIED. Not designed, so no part can be named.
- S3-26: UNVERIFIED. Not designed.
- S3-27 to S3-29: CHANGE. Confirmed: needed and on no order list.

### Not checked

- No part was seen, measured or powered. Every length, current and temperature is a figure from a file.
- Wire sizes on the node board, the hut and box fit, bend radii and heat inside the box: no layout exists.
- The firmware of the nodes, the command station script and the Pi programs: only the hut 0 pin map was read against the sketch on main (it matches rows A07 to A17, B04 to B08 and A36).
- The lift, hatch, stop and arm designs and the Rev H board (H13, E014 to E052, S1-22, S2-16, S2-25): other areas.
- The sheets listed above as not reached or not tried, and all parts not yet chosen: stop, power bars, hut 0 supply, fuses, plugs, LEDs, coil MOSFET, breakouts, cables.
- The open-feeder finding rests on a keyword search of the oval's fault table and logic, not on a full reading of its section 7.
- The inventory was compared by id and by pin: all 141 items and all 170 pin entries are in the list. The notes inside each inventory item were not read one by one.
- The alternative relay, converter and MOSFET types named as fixes were not looked up: each needs its own sheet read before it is chosen.
