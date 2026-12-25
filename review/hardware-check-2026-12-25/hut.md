# Turnout hut: every part, every pin, every connection

Written 08:39 UTC 2026-12-25 (01:39 Vancouver, UTC-7) for D-759, area hut. On paper only: nothing was powered, bought, measured or connected. This file lists; it does not judge. The gaps at the end are for the check that follows.

**In short**

- 60 parts, 70 controller pins and 316 connections, one row for each wire or pin.
- **No hut exists.** In hand or ordered: servos, position switches, block detectors, tag readers, tags and one clock. Everything else is chosen on paper or not chosen.
- **No Mega pin is used twice** in the newest pin plan. The street lamps have no agreed pins (gap 2).
- **Street lamps have no type, supply, fuse or plug** in any file (gap 1).
- Four makers' sheets that earlier files call unreadable are now read: timer, voltage monitor, coil transistor, resettable fuses. They settle some open values and add new questions (gaps 6 and 7).

**What the numbers mean**

- Counts are "Phase 1 / all three phases". Phase 1 = the 2 turnouts in use (6 are laid, D-739); if each laid turnout gets a hut, multiply the Phase 1 hut counts by 3. All three phases = 16 huts and 16 blocks. Spares are not counted.
- Currents are the worst case in normal use, or the trip or stall value where one is named.
- "n/a" = does not apply. UNVERIFIED = no figure in a project file or a maker's sheet that was read. "From memory" is written where it is so.
- Mega levels used in every row: an output gives at least 4.2 V when high and at most 0.9 V when low, at 20 mA; an input needs at least 3.0 V for high and at most 1.5 V for low (S-AVR, at 5.0 V).
- Wire size is mm2 (AWG). Most wires on the hut's own board have no recorded size.

## Sources

| Key | Source | Read? |
|---|---|---|
| O | KITT-coordination/review/drafts/test-oval-2026-12-24/test-oval-system.md, by section | yes |
| B | oval-B-node.md, same folder, by section | yes |
| F | KITT-coordination/review/full-size-connections-fable-2026-12-25.md, table row or H number | yes |
| L | out-2026-12-24/lift-design/lift-and-hatch-design.md, by section | hut parts only |
| D-n | KITT-coordination/decisions.md | rows on the hut |
| Row P or D with a number | KITT-coordination/review/drafts/full-size-phase1-2026-12-24/full-size-phase1-system.md, section 11 | yes |
| File names ending in .html | out-2026-12-24/signal-parts, what the report draws | yes |
| S-AVR | ATmega2560 sheet DS40002211A, p.355 and table 31-6; pins from hardware/parts/arduino-mega-2560.toml | yes |
| S-KS2 | https://docs.keyestudio.com/projects/KS0002/en/latest/docs/KS0002.html | yes; no board current |
| S-KS6 | KS0006 page on docs.keyestudio.com | yes; pin pictures not readable |
| S-HC | https://www.ti.com/lit/ds/symlink/cd74hc123.pdf (SCHS142F) | **yes, new** |
| S-TL | https://www.ti.com/lit/ds/symlink/tl7705a.pdf (SLVS028K) | **yes, new** |
| S-2N | https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf | yes |
| S-IRL | Infineon IRLZ44NPbF sheet, rev. 2.1 | **yes, new** |
| S-MF | https://www.bourns.com/docs/Product-Datasheets/mfr.pdf | **yes, new** |
| S-TSR | Traco TSR 2 sheet | yes |
| S-TSAL | https://www.vishay.com/docs/81010/tsal6200.pdf (rev. 2.4) | yes |
| S-BD | NCE BD-20 manual, https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199 | yes |
| S-G2R | Omron G2R: K13-E1-11A by part file, and a newer catalogue read here | yes |
| S-OKI, S-ISO, S-R1, S-MCP, S-TBD, S-TSS, S-PN, S-GST, S-DS | Maker's sheets as recorded in KITT-coordination/review/part-sheets-item-j/*.toml, with links there | by part file |
| S-6N, S-1N | hardware/parts/optocoupler-6n137.toml and diode-1n4148.toml on main, with links there | by part file |
| S-AF | Adafruit pages for product 3013 and its pinout guide | yes |
| S-AB | https://abracon.com/Resonators/ABL.pdf | in part |
| S-NMRA | NMRA S-9.7.1.1, CAN physical layer, July 2024 | yes |

## Table 1. Parts

| Id | Part, exact type if known | Per hut | Phase 1 / full | Supply | Worst current | Logic level | Status | Datasheet |
|---|---|---|---|---|---|---|---|---|
| | **Controller** | | | | | | | |
| H-P01 | Controller board: Keyestudio KS0002 Mega 2560 R3 (ATmega2560) | 1 | 2 / 16 | 5 V into the 5V pin | 0.10 A (estimate, not published) | 5 V: in high 3.0 V, low 1.5 V; out 4.2 V and 0.9 V at 20 mA | chosen, not ordered. Mega or Nano still open (D-539) | S-KS2, S-AVR: read |
| H-P02 | Sensor shield: Keyestudio KS0006, 100 x 54 mm | 1 | 2 / 16 | 5 V | LEDs 5 mA (estimate); no limit published | passes pins through | chosen, not ordered | S-KS6: read. Header positions only in a picture |
| | **CAN** | | | | | | | |
| H-P03 | CAN controller: Microchip MCP2515-I/P (DIP-18), a bare chip on the hut's board, no ready-made module | 1 | 2 / 16 | 5 V (2.7 to 5.5) | 10 mA | in high 3.5 V, low 2.0 V | chosen, not ordered | S-MCP: read (part file) |
| H-P04 | Crystal 8 MHz, Abracon ABL-8.000MHZ-B2 | 1 | 2 / 16 | n/a | drive level UNVERIFIED | n/a | chosen, not ordered | S-AB: read in part (50 ohm at most). Load capacitance 18 pF from a shop page only |
| H-P05 | Capacitor 22 pF C0G for the crystal | 2 | 4 / 32 | n/a | n/a | n/a | chosen, not ordered | not read |
| H-P06 | CAN transceiver, isolated: TI ISO1042BDWR on a SOIC-16 wide adapter | 1 | 2 / 16 | side 1: 5 V; side 2: 4.5 to 5.5 V, 6 V at most | 3.5 mA; 73.4 mA | in high 3.5 V, low 1.5 V; out 4.6 V and 0.4 V | chip chosen, adapter not chosen | S-ISO: read (part file) |
| H-P07 | Isolated 5 V supply: RECOM R1SX-0505-R on an adapter | 1 | 2 / 16 | 5 V (4.5 to 5.5) | 0.15 A in (estimate); 0.2 A out at most | isolation 500 V AC 1 min, functional grade | chip chosen, adapter not chosen | S-R1: read (part file) |
| H-P08 | Preload resistor 270 ohm 0.25 W | 1 | 2 / 16 | 5 V | 19 mA | n/a | chosen, not ordered | not needed |
| H-P09 | RJ45 socket on a 2.54 mm breakout | 2 | 4 / 32 | bus | under 0.1 A | n/a | not chosen. The listed Wurth 615008144221 does not fit the board | S-NMRA: read; breakout not read |
| H-P10 | CAN end resistor 120 ohm 0.25 W in an RJ45 plug | 1 per chain | 1 / 1 | bus | UNVERIFIED | n/a | to be made | S-NMRA: read |
| | **Keep-alive, voltage monitor, drivers** | | | | | | | |
| H-P11 | Keep-alive timer: TI CD74HC123E (DIP-16), with Rx and Cx | 1 | 2 / 16 | 2 to 6 V | 80 uA; output 25 mA at most | in high 3.15 V, low 1.35 V at 4.5 V; out 3.98 V and 0.26 V at 4 mA | chosen, not ordered. Rx and Cx open | S-HC: read now |
| H-P12 | Voltage monitor: TI TL7705ACP (DIP-8), with capacitors on REF and CT | 1 | 2 / 16 | 3.5 to 18 V | 3 mA | trips at 4.5 to 4.6 V; outputs 16 mA | chosen, not ordered. Capacitors on no list | S-TL: read now |
| H-P13 | Small MOSFET 2N7000: K-KA, K-SV, three beams, carrier | 6 | 12 / 96 | 60 V at most | 0.106 A of 0.2 A | gate threshold 0.8 to 3.0 V; 5.3 ohm at 4.5 V | chosen, not ordered | S-2N: read now |
| H-P14 | Coil MOSFET for K-FE and K-RT: 0.5 ohm or less at 4.5 V gate, 30 V | 2 | 4 / 32 | 5 V | 0.106 A | threshold depends on the part | not chosen. IRLZ44N was fetched earlier: 0.025 ohm at 5 V, threshold 1.0 to 2.0 V | S-IRL: read now |
| H-P15 | Diode 1N4148: 4 at the relay coils, 2 at the opto inputs | 6 | 12 / 96 | 100 V | 0.106 A for a moment; 14 mA | n/a | chosen, not ordered. The board list has 4, item 35 the other 2 | S-1N: read (part file) |
| | **Relays** | | | | | | | |
| H-P16 | Frog relays K-RT, K-FE: Omron G2R-1-E DC5, 16 A | 2 | 4 / 32 | coil 5 V, operates at 3.5 V | coil 0.106 A; contact 2 to 3 A, pulses 6 to 10 A | contact 0.1 A at 5 V or more to stay clean | chosen, not ordered | S-G2R: read (two issues) |
| H-P17 | Keep-alive relay K-KA: Omron G2R-2 DC5, 2 poles, 5 A | 1 | 2 / 16 | coil 5 V | coil 0.106 A; contact 1.5 A | contact 10 mA at 5 V or more | chosen, not ordered | S-G2R: read |
| H-P18 | Servo relay K-SV: Omron G2R-2 DC5 | 1 | 2 / 16 | coil 5 V | coil 0.106 A; contact 1.0 A | as K-KA; the check on D22 is under 0.1 mA | chosen, not ordered | S-G2R: read |
| | **Power** | | | | | | | |
| H-P19 | 5 V regulator: Murata OKI-78SR-5/1.5-W36-C | 3 | 6 / 48 | 7 to 36 V in, 4.8 to 5.2 V out | 1.5 A; limit at 2.5 to 5.0 A | n/a | chosen, not ordered | S-OKI: read (part file). Heat curve not read |
| H-P20 | 2 A regulator instead of OKI no. 2, if the servo needs it | 0 or 1 | UNVERIFIED | 6.5 to 36 V in (TSR 2-2450) | 2 A; the maker asks for a 2.5 A slow fuse | n/a | not chosen. Traco TSR 2-2450 was fetched earlier | S-TSR: read now |
| H-P21 | 12 V supply: MEAN WELL GST40A12-P1J, one per two huts | 0.5 | 1 / 8 | 90 to 264 V AC | 3.34 A out; 1 A in at 115 V; 35 A at switch-on | n/a | chosen, second one approved; no purchase recorded | S-GST: read (part file) |
| H-P22 | C13 mains cord | 0.5 | 1 / 8 | 120 V | 1 A | n/a | not chosen | not read |
| H-P23 | Barrel to screw adapter, 5.5 x 2.1 mm, 3.34 A or more | 0.5 | 1 / 8 | 12 V | 2.68 A | n/a | not chosen | not read |
| H-P24 | 2-way fuse block with 2 A fast fuse, 5 x 20 mm | 0.5, 1 fuse | 1 / 8 blocks, 2 / 16 fuses | 12 V | 1.34 A | n/a | not chosen | not read |
| H-P25 | Reverse-polarity diode: Schottky 3 A 40 V | 1 | 2 / 16 | 12 V | 1.34 A | n/a | not chosen | not read |
| H-P26 | Resettable fuse 1.1 A hold (servo) | 1 | 2 / 16 | 5 V | 1.00 A | n/a | not chosen. MF-R110: 1.10 A at 23 C, 0.91 A at 40 C, trips at 2.2 A, 0.27 ohm at most | S-MF: read now |
| H-P27 | Resettable fuse 0.75 A hold (readers) | 1 | 2 / 16 | 5 V | 0.543 A | n/a | not chosen. MF-R075: 0.61 A at 40 C, trips at 1.5 A, 0.60 ohm | S-MF: read now |
| H-P28 | Resettable fuse 0.5 A hold (contact feed; BD20) | 2 | 4 / 32 | 5 V | 0.262 A; under 0.05 A | contact feed: 1.2 ohm or less after a trip | not chosen. MF-R050: 0.41 A at 40 C, 1.17 ohm at most | S-MF: read now |
| H-P29 | Resettable fuse for the lamps: 0.5 A in the oval list, 0.25 A advised | 1 | 2 / 16 | 5 V | 0.1 A | n/a | not chosen | S-MF: read now |
| H-P30 | Resettable fuse 0.25 A hold (light beams) | 1 | 2 / 16 | 5 V | 35 mA | n/a | not chosen. MF-R025: 0.20 A at 40 C, 3.0 ohm | S-MF: read now |
| | **DCC inputs** | | | | | | | |
| H-P31 | Opto 6N137 (DIP-8), maker not chosen | 2 | 4 / 32 | 5 V (4.5 to 5.5) | 10 mA; LED 13.3 mA | out 0.6 V at 13 mA, open collector | chosen, not ordered | S-6N: read (part file) |
| H-P32 | Resistor 510 ohm 0.5 W, flameproof | 4 | 8 / 64 | 15 V track | 14 mA, 0.10 W | n/a | value chosen, part not | not read |
| H-P33 | Tap fuse, 250 V fast, 32 mA class, 674 ohm or less hot, in a holder | 2 (oval) or 1 (lift design) | 4 / 32 or 2 / 16 | 15 V track | 14 mA | n/a | not chosen | Littelfuse 217: refused (403), not read |
| H-P34 | Tap strip, 6-way screw strip | 2 | 4 / 32 | 15 V track | 14 mA | n/a | not chosen | not read |
| | **Points and detectors** | | | | | | | |
| H-P35 | Servo: Adeept AD002 | 1 | 2 / 16 | UNVERIFIED, used at 5 V | 1.00 A assumed, not published | UNVERIFIED | 8 in hand | maker's page now shows another product: not read |
| H-P36 | Position switch, change-over, "5 A 250 V", maker unknown | 2 | 4 / 32 | 5 V | 0.262 A | 0.16 A at 5 V wanted (another maker) | 16 in hand | none: maker not known |
| H-P37 | Light beam sender: Vishay TSAL6200, 180 ohm | 3 | 6 / 48 | 5 V | 20 mA of 100 | 1.35 V typ. at 100 mA | chosen, not ordered | S-TSAL: read now |
| H-P38 | Light beam receiver: Vishay TSSP4038, 38 kHz | 3 | 6 / 48 | 2.0 to 5.5 V | 0.45 mA at 3.3 V; at 5 V not published | out 0.1 V, 33 kohm pull-up | chosen, not ordered | S-TSS: read (part file) |
| H-P39 | Block detector: NCE BD20, one per block | up to 2 | 5 / 16 (at A and B on the zone nodes) | 5 to 12 V | under 25 mA (not published); lamp output 150 mA | out 0.7 V at 0.5 mA, open collector, 10 mA at most | 4 in hand by the purchase list; 3 more to be bought | S-BD: read now. No board or hole size, no release time |
| H-P40 | Tag reader: PN532 V3 module, serial | up to 3 | 3 / 13 on huts, of 5 / 16 in all (computed) | 3.3 to 5 V | 0.181 A | 5 V serial (maker); stage UNVERIFIED | 15 ordered | S-PN: read (part file). Ordered boards may be copies |
| H-P41 | Tag: 25 mm sticker, 13.56 MHz, S50 1K | per vehicle | UNVERIFIED; 50 ordered | no supply | none | n/a | ordered | not read |
| | **Lights** | | | | | | | |
| H-P42 | Light driver: Toshiba TBD62083APG (DIP-18), no. 1 and 2 | 2 | 4 / 32 | no supply pin; 50 V | 6.3 mA per light of 400 mA | in high 2.5 V, low 0.6 V, pull-down inside | chosen, not ordered | S-TBD: read (part file) |
| H-P43 | Light driver no. 3 for street lamps | 1 | 2 / 16 | as above | UNVERIFIED | as above | not on the hut parts list | S-TBD: read |
| H-P44 | Signal LED 5 mm: 4 red, 4 yellow, 4 green | 12 | 24 / 192 | 5 V through 470 ohm | 6.3 mA | about 2.0, 2.4 and 3.2 V | not chosen; size decided (D-719) | red and yellow example TLHR540: read; green not read |
| H-P45 | Resistor 470 ohm: 12 signal lights, 5 in the block light | 17 | 24 / 192 and 25 / 80 | 5 V | 6.3 mA | n/a | value proposed | not needed |
| H-P46 | Block light LEDs: P and 3 white, 1 and 2 red, 4 yellow | 5 per block | 25 / 80 | 5 V | 6.3 mA | n/a | not chosen | not read |
| H-P47 | Light 5: self-flashing yellow LED, 220 ohm in the hut | 1 per block | 5 / 16 | 5 V always on | 23 mA at most | UNVERIFIED | not chosen | not read |
| H-P48 | Street lamp | 3 | 6 / 48 | UNVERIFIED | UNVERIFIED | n/a | not chosen, no type named | none |
| H-P49 | Clock: Adafruit DS3231 module (product 3013) | 1 | 2 / 16 | 2.3 to 5.5 V | 0.65 mA | in high 3.5 V, low 1.5 V; address 0x68 | 1 ordered | S-DS, S-AF: read |
| H-P50 | Coin cell CR1220 for the clock | 1 | 2 / 16 | 3 V | 3.5 uA | n/a | on no list; not included with the module | S-AF: read |
| H-P51 | Signal masts: 1 entry, 1 main, 1 siding, 3D-printed, with foot boards | 3 | 6 / 48 | 5 V | up to 32 mA | n/a | own design, draft | none |
| H-P52 | Block light fixture, 3D-printed | 1 per block | 5 / 16 | 5 V | 49 mA at most (light 5 at 23) | n/a | own design, draft | none |
| H-P53 | Lamp terminal board | 1 | 2 / 16 | 5 V | 0.1 A | n/a | not designed | none |
| | **Board, plugs, box** | | | | | | | |
| H-P54 | Perfboard: about 100 x 160 mm in the list, two boards in the hut drawing | 1 or 2 | 2 / 16 sets | n/a | n/a | n/a | not chosen | none |
| H-P55 | Chip sockets: 3 x 8, 1 x 16, 2 or 3 x 18 pins; 5V LINK | 1 set | 2 / 16 | n/a | n/a | n/a | not chosen | none |
| H-P56 | Small resistors: 10 kohm x 12, 4.7 kohm x 3, 1 kohm x 3, 330 ohm x 2, 180 ohm x 3; 100 ohm 1 W | 1 set | 2 / 16 | 5 V | 50 mA in the 100 ohm | n/a | values chosen | not needed. Count check: gap 8 |
| H-P57 | Capacitors: 0.47 uF x 2, 0.1 uF x 8, Cx | 1 set | 2 / 16 | 5 V | n/a | n/a | values chosen, Cx open | not needed. Count check: gap 8 |
| H-P58 | Plugs: 16 needed. 12 V 1, frog 1, DCC 2, BD20 2, readers 3, contacts 1, beams 1, lamps 1, servo 1, RJ45 2, street lamps 1 | 16 | 32 / 256 | as each wire | JST XH: 3 A at 22 AWG (project record) | n/a | families named, no part numbers | JST sheets fetched, text not readable |
| H-P59 | Hut box, 48 x 236 x 97 mm, two storeys; servo and switch brackets; steel wire link | 1 | 2 / 16 | n/a | n/a | n/a | own design, draft | none |
| | **Boxes that reuse these parts (other areas of this check)** | | | | | | | |
| H-P60 | Zone nodes at A and B, hatch nodes 1 and 2: hut electronics without servo and frog relays | n/a | 4 / 4 or more | 12 V | 0.56 to 0.6 A at 12 V | as the hut | proposed | see the lift and hatch design |

In the purchase record but not used by this hut design: one servo controller, one earlier set of infrared beam sensors (type not recorded) and one motor shield.

## Table 1a. Mega pins 0 to 69

Every pin is an input without pull-up while the Mega is in reset or being programmed. The pull-ups inside (20 to 50 kohm) work only when the program turns them on. Pins A0 to A15 are Arduino numbers 54 to 69.

| No. | Pin | Port / chip pin | Special function | Use in the hut | Direction | Pull-up, timer or bus conflict |
|---|---|---|---|---|---|---|
| 0 | D0 | PE0 / 2 | RXD0, PCINT8 | USB serial, bench flashing only (D-439) | reserved | Tied to the USB chip through 1 kohm. Nothing may be wired here |
| 1 | D1 | PE1 / 3 | TXD0 | USB serial, bench flashing only (D-439) | reserved | As D0 |
| 2 | D2 | PE4 / 6 | INT4, OC3B (Timer3) | MCP2515 INT | in | Timer3 unused. attachInterrupt number 0 |
| 3 | D3 | PE5 / 7 | INT5, OC3C (Timer3) | DCC-A from 6N137 no. 1 | in | 1 kohm external pull-up. attachInterrupt number 1. Timer3 unused |
| 4 | D4 | PG5 / 1 | OC0B (Timer0) | spare. Older files: BD20 self-test 1 | free | Timer0 runs micros() and the DCC decoder: no PWM here. Hatch boxes use D4 as an input |
| 5 | D5 | PE3 / 5 | OC3A (Timer3), AIN1 | spare. Older files: BD20 self-test 2 | free | Hatch boxes use D5 as an input |
| 6 | D6 | PH3 / 15 | OC4A (Timer4) | servo supply: 2N7000 gate, K-SV coil | out | 10 kohm pull-down. Timer4 unused |
| 7 | D7 | PH4 / 16 | OC4B (Timer4) | keep-alive pulse to CD74HC123E | out | No pull-down is listed: the timer input floats while the Mega is in reset |
| 8 | D8 | PH5 / 17 | OC4C (Timer4) | frog enable: coil MOSFET gate, K-FE | out | 10 kohm pull-down |
| 9 | D9 | PH6 / 18 | OC2B (Timer2) | servo signal through 1 kohm | out | Timer2 also makes the 38 kHz on D10: its COM2B bits must stay 0. Pulse comes from the Servo library on Timer5 |
| 10 | D10 | PB4 / 23 | OC2A (Timer2), PCINT4 | 38 kHz carrier, common 2N7000 of the emitters | out | Uses all of Timer2 (tone() may not be used). No gate pull-down listed |
| 11 | D11 | PB5 / 24 | OC1A (Timer1), PCINT5 | BD20 self-test 1 through 330 ohm | out | Timer1, shared only with D12 and D13 |
| 12 | D12 | PB6 / 25 | OC1B (Timer1), PCINT6 | BD20 self-test 2 through 330 ohm | out | Timer1, as D11 |
| 13 | D13 | PB7 / 26 | OC0A (Timer0), OC1C (Timer1), PCINT7 | spare, left unused | free | Drives the board LED and the shield LED; the bootloader blinks it (from memory) |
| 14 | D14 | PJ1 / 64 | TXD3, PCINT10 | reader 3: send | out | Serial3 |
| 15 | D15 | PJ0 / 63 | RXD3, PCINT9 | reader 3: receive | in | Serial3. 4.7 kohm external pull-up |
| 16 | D16 | PH1 / 13 | TXD2 | reader 2: send | out | Serial2 |
| 17 | D17 | PH0 / 12 | RXD2 | reader 2: receive | in | Serial2. 4.7 kohm external pull-up. The program on main uses D17 for an older reader |
| 18 | D18 | PD3 / 46 | TXD1, INT3 | reader 1: send | out | Serial1. No interrupt may be attached (number 5) |
| 19 | D19 | PD2 / 45 | RXD1, INT2 | reader 1: receive | in | Serial1. 4.7 kohm external pull-up. No interrupt may be attached (number 4) |
| 20 | D20 | PD1 / 44 | SDA, INT1 | clock module, data | bus | 10 kohm pull-up on the reference Mega; not confirmed on the KS0002 |
| 21 | D21 | PD0 / 43 | SCL, INT0 | clock module, clock | bus | As D20 |
| 22 | D22 | PA0 / 78 | AD0 | K-SV second pole, relay check (lift design only) | in | Oval table: spare. The connection check offered D22 to D24 for street lamps: see gap 2 |
| 23 | D23 | PA1 / 77 | AD1 | spare | free | None |
| 24 | D24 | PA2 / 76 | AD2 | spare | free | The program on main reads a BD20 here (hut 0 only) |
| 25 | D25 | PA3 / 75 | AD3 | beam 1 enable, 2N7000 gate | out | No gate pull-down listed |
| 26 | D26 | PA4 / 74 | AD4 | beam 2 enable, 2N7000 gate | out | As D25 |
| 27 | D27 | PA5 / 73 | AD5 | beam 3 enable, 2N7000 gate | out | As D25 |
| 28 | D28 | PA6 / 72 | AD6 | contact node X, points proven | in | 10 kohm in series |
| 29 | D29 | PA7 / 71 | AD7 | accessory 5 V present | in | 10 kohm in series |
| 30 | D30 | PC7 / 60 | A15 (address bus) | contact wire A, points at main | in | 10 kohm in series |
| 31 | D31 | PC6 / 59 | A14 (address bus) | contact wire B, points at siding | in | 10 kohm in series. The program on main drives a lamp here (hut 0 only) |
| 32 | D32 | PC5 / 58 | A13 (address bus) | BD20 no. 1 LOGIC | in | 10 kohm external pull-up, 0.47 uF |
| 33 | D33 | PC4 / 57 | A12 (address bus) | BD20 no. 2 LOGIC | in | 10 kohm external pull-up, 0.47 uF |
| 34 | D34 | PC3 / 56 | A11 (address bus) | beam 1 receiver | in | 33 kohm pull-up inside the receiver |
| 35 | D35 | PC2 / 55 | A10 (address bus) | beam 2 receiver | in | As D34 |
| 36 | D36 | PC1 / 54 | A9 (address bus) | beam 3 receiver | in | As D34 |
| 37 | D37 | PC0 / 53 | A8 (address bus) | signal light 1 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 38 | D38 | PD7 / 50 | T0 | signal light 2 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 39 | D39 | PG2 / 70 | ALE | signal light 3 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 40 | D40 | PG1 / 52 | RD | signal light 4 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 41 | D41 | PG0 / 51 | WR | signal light 5 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 42 | D42 | PL7 / 42 | none | signal light 6 of 12, entry signal | out | None. Which colour is on which pin is not recorded |
| 43 | D43 | PL6 / 41 | none | signal light 7 of 12, main signal | out | None. Which colour is on which pin is not recorded |
| 44 | D44 | PL5 / 40 | OC5C (Timer5) | signal light 8 of 12, main signal | out | Timer5 belongs to the Servo library: on and off only, no PWM |
| 45 | D45 | PL4 / 39 | OC5B (Timer5) | signal light 9 of 12, main signal | out | Timer5 belongs to the Servo library: on and off only, no PWM |
| 46 | D46 | PL3 / 38 | OC5A (Timer5) | signal light 10 of 12, siding signal | out | Timer5 belongs to the Servo library: on and off only, no PWM |
| 47 | D47 | PL2 / 37 | T5 | signal light 11 of 12, siding signal | out | None. Which colour is on which pin is not recorded |
| 48 | D48 | PL1 / 36 | ICP5 | signal light 12 of 12, siding signal | out | None. Which colour is on which pin is not recorded |
| 49 | D49 | PL0 / 35 | ICP4 | block light 2 | out | None |
| 50 | D50 | PB3 / 22 | MISO, PCINT3 | MCP2515 SO | in | Also on the 6-pin ISP header, used once for the brown-out fuse before the MCP2515 is fitted |
| 51 | D51 | PB2 / 21 | MOSI, PCINT2 | MCP2515 SI | out | As D50 |
| 52 | D52 | PB1 / 20 | SCK, PCINT1 | MCP2515 SCK | out | As D50 |
| 53 | D53 | PB0 / 19 | SS, PCINT0 | MCP2515 CS | out | 10 kohm pull-up. Must be an output or SPI can drop to slave mode |
| 54 | A0 | PF0 / 97 | ADC0 | block light 3 | out | None |
| 55 | A1 | PF1 / 96 | ADC1 | block light 4 | out | None |
| 56 | A2 | PF2 / 95 | ADC2 | free since D-729. Older files: block light 5 | free | First choice for a second block, not assigned |
| 57 | A3 | PF3 / 94 | ADC3 | street lamp 1 (oval-B-node.md) or spare (oval table) | proposed out | Two files disagree: gap 2 |
| 58 | A4 | PF4 / 93 | ADC4, TCK (JTAG) | street lamp 2 or spare | proposed out | As A3. JTAG must be off in the fuses (Arduino default, from memory) |
| 59 | A5 | PF5 / 92 | ADC5, TMS (JTAG) | street lamp 3 or spare | proposed out | As A4 |
| 60 | A6 | PF6 / 91 | ADC6, TDO (JTAG) | spare | free | As A4 |
| 61 | A7 | PF7 / 90 | ADC7, TDI (JTAG) | spare | free | As A4 |
| 62 | A8 | PK0 / 89 | ADC8, PCINT16 | node id strap 1 | in | Internal pull-up. Shares the pin-change group with A12: mask it |
| 63 | A9 | PK1 / 88 | ADC9, PCINT17 | node id strap 2 | in | As A8 |
| 64 | A10 | PK2 / 87 | ADC10, PCINT18 | node id strap 3 | in | As A8 |
| 65 | A11 | PK3 / 86 | ADC11, PCINT19 | node id strap 4 | in | As A8 |
| 66 | A12 | PK4 / 85 | ADC12, PCINT20 | DCC-B from 6N137 no. 2 | in | 1 kohm external pull-up. Pin-change interrupt confirmed by the part file |
| 67 | A13 | PK5 / 84 | ADC13, PCINT21 | node id strap 5 (proposed, D-746) | proposed in | Internal pull-up, as A8. Not in the oval table |
| 68 | A14 | PK6 / 83 | ADC14, PCINT22 | spare | free | None |
| 69 | A15 | PK7 / 82 | ADC15, PCINT23 | spare | free | None |

**Timers.** Timer0: time and DCC decoder (D4, D13 lose PWM). Timer1: BD20 self-test (D11, D12). Timer2: 38 kHz on D10, shares D9. Timer3 and Timer4: free. Timer5: Servo library (D44 to D46 lose PWM); that the library takes Timer5 first is from the oval document, not read again.

**Interrupts.** D2 and D3 are used. D18 to D21 belong to reader 1 and the clock, so no interrupt pin is free. A12 uses the pin-change group of A8 to A15.

**Count.** Oval table 54 of 68. Without A2 and with three street lamps 56; with the fifth id strap 57; with the K-SV check on D22 58; with a second block 60 (gap 3).

## Table 2. Connections

One row for each wire or pin. A resistor or fuse in the line is named in the row it sits in. The hut's plugs have no pin numbers in any file except where one is given here; the numbers for the contact, frog and DCC plugs are this file's own order, to be fixed in the drawing.

In "Level at both ends", **out** is what the sender guarantees and **in** is what the receiver needs.


### A. 12 V feed (supply in the control enclosure, one per two huts)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-001 | GFCI group, line | GST40A12 inlet C14, L | mains | 120 V AC | 1 A typ. at 115 V (sheet) | n/a | both huts dark | n/a | C13 cord, not chosen | S-GST | 1 / 8 |
| H-002 | GFCI group, neutral | GST40A12 inlet C14, N | mains | 120 V AC | 1 A | n/a | both huts dark | n/a | C13 cord, not chosen | S-GST | 1 / 8 |
| H-003 | Panel earth | GST40A12 inlet C14, PE | ground | 0 V | leakage 0.75 mA at 240 V (sheet) | n/a | supply runs without its earth, not noticed | n/a | C13 cord, not chosen | S-GST | 1 / 8 |
| H-004 | GST40A12 plug P1J, centre (+) | Barrel to screw adapter, + | power | 12 V | 2.68 A for two huts (2 x 1.34) | n/a | both huts dark | live as soon as mains is on | 1.31 (16), supply's own lead, 1 m | S-GST; O 4.2; adapter rating UNVERIFIED | 1 / 8 |
| H-005 | GST40A12 plug P1J, sleeve (-) | Barrel to screw adapter, - | ground | 0 V | 2.68 A | n/a | both huts dark | n/a | 1.31 (16), supply's own lead | S-GST; O 4.2 | 1 / 8 |
| H-006 | Adapter + | 2-way fuse block, common side | power | 12 V | 2.68 A | n/a | both huts dark | live | not recorded | O 3.3 item 45a | 1 / 8 |
| H-007 | Fuse block, 2 A fast fuse | Hut plug J-12V, + pole (5.08 mm screw plug, 2 poles) | power | 12 V | 1.34 A | n/a | hut dark: servo, lamps and frog off, blocks count as occupied | live | 0.82 (18) to 17 m, 1.31 (16) to 27 m, 2.08 (14) to 43 m (8 % rule) | O 4.3, 6.6; F row 12; other lengths in gap 9 | 2 / 16 |
| H-008 | Adapter - | Hut plug J-12V, - pole | ground | 0 V | 1.34 A | n/a | as the + wire | n/a | same pair | O 4.2 | 2 / 16 |
| H-009 | J-12V + | Schottky diode, anode | power | 12 V | 1.34 A | n/a | hut dark | live | board, size not recorded | O 3.3 item 47 (3 A, 40 V, part not chosen) | 2 / 16 |
| H-010 | Schottky diode, cathode | OKI no. 1 (logic), pin 1 VIN | power | about 11.6 V | 0.30 A at 12 V (0.61 A at 5 V, 85 % assumed) | n/a | controller off, keep-alive opens, hut silent | live | board, size not recorded | O 4.3; S-OKI: 7 to 36 V in. Share per regulator computed here | 2 / 16 |
| H-011 | Schottky diode, cathode | OKI no. 2 (accessory), pin 1 VIN | power | about 11.6 V | 0.74 A at 12 V (1.502 A at 5 V) | n/a | servo, lamps, frog and contacts dead; hut still reports | live | board, size not recorded | O 4.3; S-OKI: 7 to 36 V in. Share per regulator computed here | 2 / 16 |
| H-012 | Schottky diode, cathode | OKI no. 3 (readers), pin 1 VIN | power | about 11.6 V | 0.27 A at 12 V (0.543 A at 5 V) | n/a | tag readers off only | live | board, size not recorded | O 4.3; S-OKI: 7 to 36 V in. Share per regulator computed here | 2 / 16 |
| H-013 | J-12V - | OKI no. 1, pin 2 COM | ground | 0 V | as the row above for no. 1 | n/a | that 5 V rail loses its reference; behaviour not recorded | n/a | board, size not recorded | S-OKI | 2 / 16 |
| H-014 | J-12V - | OKI no. 2, pin 2 COM | ground | 0 V | as the row above for no. 2 | n/a | that 5 V rail loses its reference; behaviour not recorded | n/a | board, size not recorded | S-OKI | 2 / 16 |
| H-015 | J-12V - | OKI no. 3, pin 2 COM | ground | 0 V | as the row above for no. 3 | n/a | that 5 V rail loses its reference; behaviour not recorded | n/a | board, size not recorded | S-OKI | 2 / 16 |

### B. Logic 5 V rail (OKI no. 1), always on

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-016 | OKI no. 1, pin 3 VOUT | Logic 5 V rail | power | 5.0 V (4.8 to 5.2) | 0.61 A of 1.5 A | n/a | controller off, keep-alive opens | live whenever 12 V is on | 0.52 (20) in an older drawing | O 4.3; S-OKI | 2 / 16 |
| H-017 | Logic 5 V rail, 5V LINK (2-pin header and jumper) | Mega 5V pin | power | 5 V | about 0.15 A (Mega and what its pins source) | n/a | controller off, keep-alive opens | live whenever 12 V is on | board, size not recorded | O 6.3; board current is an estimate | 2 / 16 |
| H-018 | Mega GND | OKI no. 1 COM | ground | 0 V | about 0.15 A plus input returns | n/a | logic levels shift; behaviour not recorded | n/a | board, size not recorded | O 6.3. Which GND pin is not recorded | 2 / 16 |
| H-019 | Logic 5 V | MCP2515, pin 18 VDD | power | 5 V (2.7 to 5.5) | 10 mA | n/a | no CAN: hut counts as silent | live whenever 12 V is on | board, size not recorded | S-MCP | 2 / 16 |
| H-020 | MCP2515, pin 9 VSS | Logic 0 V | ground | 0 V | 10 mA | n/a | no CAN | n/a | board, size not recorded | S-MCP | 2 / 16 |
| H-021 | Logic 5 V | ISO1042, pin 1 VCC1 | power | 5 V (2.25 to 5.5) | 3.5 mA | n/a | no CAN | live whenever 12 V is on | board, size not recorded | S-ISO | 2 / 16 |
| H-022 | ISO1042, pin 2 GND1 | Logic 0 V | ground | 0 V | 3.5 mA | n/a | pin 8 still connects | n/a | board, size not recorded | S-ISO | 2 / 16 |
| H-023 | ISO1042, pin 8 GND1 | Logic 0 V | ground | 0 V | 3.5 mA | n/a | pin 2 still connects | n/a | board, size not recorded | S-ISO | 2 / 16 |
| H-024 | Logic 5 V | R1SX-0505, pin 2 +Vin | power | 5 V (4.5 to 5.5) | 0.15 A (estimate; 40 mA with no load) | n/a | bus side dead, no CAN | live whenever 12 V is on | board, size not recorded | S-R1; O 4.3 | 2 / 16 |
| H-025 | R1SX-0505, pin 1 -Vin | Logic 0 V | ground | 0 V | 0.15 A | n/a | no CAN | n/a | board, size not recorded | S-R1 | 2 / 16 |
| H-026 | Logic 5 V | CD74HC123E, pin 16 VCC | power | 5 V (2 to 6) | 80 uA standing, plus 0.02 mA in Rx | n/a | keep-alive cannot pick up | live whenever 12 V is on | board, size not recorded | S-HC, p.3 | 2 / 16 |
| H-027 | CD74HC123E, pin 8 GND | Logic 0 V | ground | 0 V | under 1 mA | n/a | behaviour not recorded | n/a | board, size not recorded | S-HC | 2 / 16 |
| H-028 | Logic 5 V | TL7705ACP, pin 8 VCC | power | 5 V (3.5 to 18) | 3 mA | n/a | outputs undefined below about 2 V: timer reset rests on its pull-up | live whenever 12 V is on | board, size not recorded | S-TL, p.4 to 6, 8 | 2 / 16 |
| H-029 | Logic 5 V | TL7705ACP, pin 7 SENSE | analogue | trips at 4.5 / 4.55 / 4.6 V (25 C), 15 mV hysteresis | not published for this type | n/a | SENSE low: keep-alive held off | n/a | board, size not recorded | S-TL, p.5 | 2 / 16 |
| H-030 | TL7705ACP, pin 4 GND | Logic 0 V | ground | 0 V | 3 mA | n/a | supervisor dead; behaviour not recorded | n/a | board, size not recorded | S-TL | 2 / 16 |
| H-031 | Logic 5 V | 6N137 no. 1, pin 8 VCC | power | 5 V (4.5 to 5.5) | 10 mA (estimate, with pull-up) | n/a | DCC-A reads high: no DCC, dead district | live whenever 12 V is on | board, size not recorded | S-6N; O 4.3 | 2 / 16 |
| H-032 | 6N137 no. 1, pin 5 GND | Logic 0 V | ground | 0 V | 10 mA | n/a | as above | n/a | board, size not recorded | S-6N | 2 / 16 |
| H-033 | 6N137 no. 1, pin 7 VE | Logic 5 V or open | logic | 5 V | under 1 mA | open = enabled (internal pull-up) | none | enabled | not drawn | S-6N. Connection not recorded in any file | 2 / 16 |
| H-034 | Logic 5 V | 6N137 no. 2, pin 8 VCC | power | 5 V (4.5 to 5.5) | 10 mA (estimate, with pull-up) | n/a | DCC-B reads high: no DCC, dead district | live whenever 12 V is on | board, size not recorded | S-6N; O 4.3 | 2 / 16 |
| H-035 | 6N137 no. 2, pin 5 GND | Logic 0 V | ground | 0 V | 10 mA | n/a | as above | n/a | board, size not recorded | S-6N | 2 / 16 |
| H-036 | 6N137 no. 2, pin 7 VE | Logic 5 V or open | logic | 5 V | under 1 mA | open = enabled (internal pull-up) | none | enabled | not drawn | S-6N. Connection not recorded in any file | 2 / 16 |
| H-037 | Logic 5 V | K-KA coil, pin 1 | power | 5 V (3.5 to operate) | 106 mA | n/a | relay drops: servo, lamps, frog off | coil fed, driver off | board, size not recorded | S-G2R; O 4.3 | 2 / 16 |
| H-038 | Logic 5 V | K-SV coil, pin 1 | power | 5 V | 106 mA, during a move | n/a | servo never powered; move times out | coil fed, driver off | board, size not recorded | S-G2R; O 4.3 | 2 / 16 |

### C. Keep-alive, voltage monitor and accessory rail

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-039 | Mega D7 | CD74HC123E, pin 2 (1B, rising edge) | logic | 5 V | 1 uA | out: 4.2 V or more, 0.9 V or less to in: 3.5 V or more, 1.5 V or less (0.7 and 0.3 VCC) | no edges: relay drops after about 0.1 s | floating: no pull-down on any list | board, size not recorded | O 6.3; S-HC. Which trigger input is used is not recorded: UNVERIFIED | 2 / 16 |
| H-040 | CD74HC123E, pin 1 (1A) | Logic 0 V | logic | 0 V | 1 uA | must be low for a rising edge on B | floating input | low | board, size not recorded | S-HC truth table; not drawn in the files | 2 / 16 |
| H-041 | TL7705ACP, active-low output (pin 5) | CD74HC123E, pin 3 (1R) | logic | 5 V | 0.5 mA (10 kohm) | out: 0.4 V or less at 16 mA; in: 1.35 V or less, 3.15 V or more at 4.5 V | pull-up holds R high: no low-voltage cut-off, not noticed | low until the delay ends. A rising edge on R with A low and B high also starts one pulse | board, size not recorded | S-TL p.3 to 5; S-HC p.1, 2. Overbar lost in the text: read pin 5 or 6 on paper | 2 / 16 |
| H-042 | Logic 5 V, 10 kohm | CD74HC123E, pin 3 (1R) | logic | 5 V | 0.5 mA | high | R floats when the supervisor is off | high | board, size not recorded | O 3.3 item 33a | 2 / 16 |
| H-043 | TL7705ACP, pin 1 REF | 0.1 uF to logic 0 V | analogue | 2.53 V | none | n/a | less filtering of supply spikes | n/a | board, size not recorded | S-TL p.8 (needed). Not on the parts list | 2 / 16 |
| H-044 | TL7705ACP, pin 3 CT | Timing capacitor to logic 0 V | analogue | UNVERIFIED | UNVERIFIED | 0.1 uF gives 0.65 to 2.6 ms | shorter reset delay | n/a | board, size not recorded | S-TL p.5. Not on the parts list | 2 / 16 |
| H-045 | TL7705ACP, pin 2 RESIN | Logic 5 V or open | logic | 5 V | 20 uA or less | high = 2 V or more | UNVERIFIED | high | not drawn | S-TL p.4, 5. Connection not recorded | 2 / 16 |
| H-046 | CD74HC123E, pin 15 (1RxCx) | Rx to logic 5 V | analogue | 5 V | UNVERIFIED (value open) | n/a | no time base | n/a | board, size not recorded | S-HC: width = 0.45 x Rx x Cx at 5 V, Rx 5 kohm or more. Values open (U-27) | 2 / 16 |
| H-047 | CD74HC123E, pin 14 (1Cx) | Cx to pin 15 | analogue | 5 V | UNVERIFIED | n/a | pulse far too short: relay chatters or stays off | n/a | board, size not recorded | S-HC. Example computed here: 220 kohm and 1 uF give 99 ms | 2 / 16 |
| H-048 | CD74HC123E, pin 9 (2A, unused half) | Logic 0 V or 5 V | logic | fixed | 1 uA | maker: unused inputs must be tied | floating input | fixed | board, size not recorded | S-HC p.1. Not in the files | 2 / 16 |
| H-049 | CD74HC123E, pin 10 (2B, unused half) | Logic 0 V or 5 V | logic | fixed | 1 uA | maker: unused inputs must be tied | floating input | fixed | board, size not recorded | S-HC p.1. Not in the files | 2 / 16 |
| H-050 | CD74HC123E, pin 11 (2R, unused half) | Logic 0 V or 5 V | logic | fixed | 1 uA | maker: unused inputs must be tied | floating input | fixed | board, size not recorded | S-HC p.1. Not in the files | 2 / 16 |
| H-051 | CD74HC123E, pin 13 (1Q) | 2N7000 gate, K-KA driver | logic | 5 V | under 20 uA | out: 4.4 V or more at 4.5 V supply, 0.1 V or less; gate threshold 0.8 to 3.0 V | relay drops (or gate floats: no pull-down listed) | low | board, size not recorded | S-HC p.3; S-2N p.2 | 2 / 16 |
| H-052 | K-KA coil, pin 8 | 2N7000 drain, K-KA driver | power | 0.56 V when on | 106 mA of 200 mA | 5.3 ohm at most at 4.5 V gate | relay drops | off | board, size not recorded | S-2N p.3; coil keeps 4.44 V (O 6.4) | 2 / 16 |
| H-053 | 2N7000 source, K-KA driver | Logic 0 V | ground | 0 V | 106 mA | n/a | relay drops | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-054 | K-KA coil, pin 8 | 1N4148 to logic 5 V | diode | 5 V | 106 mA for a moment | n/a | voltage spike on the driver, not noticed | n/a | board, size not recorded | O 3.5 item 57 | 2 / 16 |
| H-055 | OKI no. 2, pin 3 VOUT | K-KA, pin 3 (pole 1 common) | power | 5 V | 1.502 A of 1.5 A before new loads | n/a | accessory rail dead: safe state | live | 0.52 (20) in an older drawing | O 4.3; S-G2R: 5 A contact | 2 / 16 |
| H-056 | K-KA, pin 4 (pole 1 work contact) | Accessory 5 V rail | power | 5 V, switched | 1.502 A | n/a | as above | dead: relay open | board, size not recorded | O 4.3 | 2 / 16 |
| H-057 | OKI no. 2, pin 2 COM | Accessory 0 V, joined to logic 0 V | ground | 0 V | 1.502 A | n/a | not recorded | n/a | board, size not recorded | O 4.7 (one 0 V in a hut) | 2 / 16 |
| H-058 | Accessory 5 V rail, 10 kohm | Mega D29 | logic | 5 V | under 0.1 mA (computed) | in: 3.0 V or more, 1.5 V or less | reads dead rail: hut refuses to move | input; rail is dead, so low | board, size not recorded | O 6.3 | 2 / 16 |
| H-059 | Logic 5 V | K-KA, pin 6 (pole 2 common) | power | 5 V | 23 mA | n/a | light 5 never flashes, not noticed | live | board, size not recorded | D-729; pin function S-G2R | 2 / 16 |
| H-060 | K-KA, pin 7 (pole 2 rest contact) | 220 ohm, then lamp plug, light 5 pin | power | 5 V | 23 mA into a short (computed) | n/a | light 5 never flashes, not noticed | live: light 5 flashes at every start | board, size not recorded | D-729; block_part.html | 2 / 16 |

### D. Servo

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-061 | Mega D6 | 2N7000 gate, K-SV driver, 10 kohm to 0 V | logic | 5 V | 0.5 mA | out: 4.2 V or more, 0.9 V or less to gate threshold 0.8 to 3.0 V | servo never powered; move times out | stays off (floating pin, 10 kohm pull-down) | board, size not recorded | O 6.3; S-2N | 2 / 16 |
| H-062 | K-SV coil, pin 8 | 2N7000 drain, K-SV driver | power | 0.56 V when on | 106 mA | n/a | as above | off | board, size not recorded | O 6.4 | 2 / 16 |
| H-063 | 2N7000 source, K-SV driver | Logic 0 V | ground | 0 V | 106 mA | n/a | as above | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-064 | K-SV coil, pin 8 | 1N4148 to logic 5 V | diode | 5 V | 106 mA for a moment | n/a | spike on the driver | n/a | board, size not recorded | O 3.5 | 2 / 16 |
| H-065 | Accessory 5 V rail | K-SV, pin 3 (pole 1 common) | power | 5 V | 1.00 A (assumed stall) | n/a | servo dead | dead | board, size not recorded | O 4.3 | 2 / 16 |
| H-066 | K-SV, pin 4 (pole 1 work contact) | 1.1 A resettable fuse, then servo plug, V+ | power | 5 V | 1.00 A | n/a | servo dead; position not proven | dead | board, size not recorded | O 4.3. Order of relay and fuse is not decided | 2 / 16 |
| H-067 | Servo plug, V+ (own 3-pin header, 2.54 mm) | AD002, red wire | power | 5 V (range UNVERIFIED) | 1.00 A (assumed), 0.25 A moving (another servo's data) | n/a | servo dead; spring holds the points | dead | servo's own lead, 0.26 m, size not published | O 4.3; colours from the pin test guide on main | 2 / 16 |
| H-068 | Servo plug, 0 V | AD002, brown wire | ground | 0 V | 1.00 A | n/a | servo dead | n/a | servo's own lead | O 6.6 | 2 / 16 |
| H-069 | Mega D9, 1 kohm | Servo plug, signal; AD002, yellow or orange wire | logic | 5 V pulse | 5 mA into a short (computed) | out: 4.2 V or more, 0.9 V or less; servo input level UNVERIFIED | no pulse: servo does not move or drifts, UNVERIFIED | floating; servo has no power | servo's own lead | O 6.3; colour differs between two pages | 2 / 16 |
| H-070 | K-SV, pole 2 (contact not recorded) | Mega D22 | logic | 5 V | under 0.1 mA with the internal pull-up (computed) | in: 3.0 V or more, 1.5 V or less | reads as if the pole were open | input | board, size not recorded | L section 12 A1. Not in the oval table; other side and pull-up not recorded | 2 / 16 |

### E. Position switches (2 change-over microswitches) and their inputs

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-071 | Accessory 5 V rail | 0.5 A resettable fuse, then contact plug, pin 1 (4-pin, 2.54 mm) | power | 5 V | 0.262 A | n/a | A, B and X low: position unknown, frog dead | dead | board, size not recorded | O 4.3, 6.4 | 2 / 16 |
| H-072 | Contact plug, pin 1 (+5 V) | SW-N common | power | 5 V | 0.262 A | n/a | as above | dead | 0.20 (24), under 0.3 m | O 6.4. Pin order not recorded | 2 / 16 |
| H-073 | SW-N work contact | Wire A, joint at the switches | contact | 5 V | 0.156 A | n/a | A low at main: not proven | n/a | 0.20 (24) | O 6.4 | 2 / 16 |
| H-074 | SW-R rest contact | Wire A, joint at the switches | contact | 5 V | 0.156 A | n/a | X low at main: not proven, frog dead | n/a | 0.20 (24) | O 6.4 | 2 / 16 |
| H-075 | SW-N rest contact | Wire B, joint at the switches | contact | 5 V | 0.262 A | n/a | B low at siding: not proven | n/a | 0.20 (24) | O 6.4 | 2 / 16 |
| H-076 | SW-R work contact | Wire B, joint at the switches | contact | 5 V | 0.262 A | n/a | X low at siding: not proven, frog dead | n/a | 0.20 (24) | O 6.4 | 2 / 16 |
| H-077 | Wire A | Contact plug, pin 2 | logic | 5 V | under 1 mA (the load runs through the switch joint) | n/a | A reads low: not proven at main | low | 0.20 (24), under 0.3 m | O 6.4 | 2 / 16 |
| H-078 | Contact plug, pin 2 (A), 10 kohm | Mega D30, with 10 kohm from A to 0 V | logic | 5 V | 0.5 mA | contact 5 V or 0 V; in: 3.0 V or more, 1.5 V or less | reads low: not proven at main | input, low | board, size not recorded | O 6.3, 6.4 | 2 / 16 |
| H-079 | Wire B | Contact plug, pin 3 | logic | 5 V | under 1 mA | n/a | K-RT cannot pick up; B reads low | low | 0.20 (24), under 0.3 m | O 6.4 | 2 / 16 |
| H-080 | Contact plug, pin 3 (B), 10 kohm | Mega D31, with 10 kohm from B to 0 V | logic | 5 V | 0.5 mA | contact 5 V or 0 V; in: 3.0 V or more, 1.5 V or less | reads low: not proven at siding | input, low | board, size not recorded | O 6.3, 6.4 | 2 / 16 |
| H-081 | SW-R common | Wire X to contact plug, pin 4 | contact | 5 V | 0.262 A | n/a | X low: unknown, frog dead | low | 0.20 (24), under 0.3 m | O 6.4 | 2 / 16 |
| H-082 | Contact plug, pin 4 (X) | 100 ohm 1 W to 0 V | load return | 5 V | 50 mA, 0.25 W | n/a | X can float when no coil is on; contacts lose their cleaning current | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-083 | Contact plug, pin 4 (X), 10 kohm | Mega D28 | logic | 5 V | under 0.1 mA | contact 5 V or 0 V; in: 3.0 V or more, 1.5 V or less | reads low: not proven | input, low | board, size not recorded | O 6.3 | 2 / 16 |

### F. Frog feed (track side) and frog relay coils

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-084 | Red (inner) stock rail at the turnout | Frog plug, pin 1 (3.81 mm screw plug, 3 poles) | track | 15 V DCC | 2.0 or 3.0 A trip; 6 to 10 A pulses | n/a | frog dead when set to main | live with the track | 0.82 (18) | O 6.4, 6.6. Pin order not recorded | 2 / 16 |
| H-085 | Frog plug, pin 1 | K-RT rest contact, pins 2 and 7 | track | 15 V DCC | as above; 16 A contact (UL lists the work contact only) | n/a | frog dead when set to main | frog feed cut by K-FE | 0.82 (18), soldered | S-G2R; F H8 | 2 / 16 |
| H-086 | Black (outer) stock rail at the turnout | Frog plug, pin 2 | track | 15 V DCC | 2.0 or 3.0 A trip | n/a | frog dead when set to siding | live with the track | 0.82 (18) | O 6.4 | 2 / 16 |
| H-087 | Frog plug, pin 2 | K-RT work contact, pins 4 and 5 | track | 15 V DCC | as above | n/a | frog dead when set to siding | cut by K-FE | 0.82 (18), soldered | S-G2R | 2 / 16 |
| H-088 | K-RT common, pins 3 and 6 | K-FE work contact, pins 4 and 5 | track | 15 V DCC | as above | n/a | frog dead | open | 0.82 (18), soldered | O 6.4; S-G2R | 2 / 16 |
| H-089 | K-FE common, pins 3 and 6 | Frog plug, pin 3 | track | 15 V DCC | as above | n/a | frog dead | open | 0.82 (18), soldered | O 6.4 | 2 / 16 |
| H-090 | Frog plug, pin 3 | Frog of the turnout | track | 15 V DCC | as above | n/a | frog dead: a loco may stall on it | dead | 0.82 (18) | O 6.4 | 2 / 16 |
| H-091 | Node X | K-FE coil, pin 1 | power | 5 V, 4.28 V at the coil in the worst case | 106 mA | n/a | frog dead | dead | board, size not recorded | O 6.4 | 2 / 16 |
| H-092 | K-FE coil, pin 8 | Coil MOSFET no. 1, drain | power | 0.05 V when on | 106 mA | 0.5 ohm or less at 4.5 V gate | frog dead | off | board, size not recorded | O item 34a (part not chosen) | 2 / 16 |
| H-093 | Coil MOSFET no. 1, source | 0 V | ground | 0 V | 106 mA | n/a | frog dead | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-094 | Mega D8 | Coil MOSFET no. 1, gate, 10 kohm to 0 V | logic | 5 V | 0.5 mA | out: 4.2 V or more, 0.9 V or less; gate threshold UNVERIFIED (a read candidate: 1.0 to 2.0 V) | frog dead | stays off (floating pin, 10 kohm pull-down) | board, size not recorded | O 6.3, 6.4; S-IRL | 2 / 16 |
| H-095 | Node X | K-RT coil, pin 1 | power | 5 V, 4.28 V worst case | 106 mA | n/a | at siding the frog keeps the main polarity: short when a wheel arrives | dead | board, size not recorded | O 6.4 | 2 / 16 |
| H-096 | K-RT coil, pin 8 | Coil MOSFET no. 2, drain | power | 0.05 V when on | 106 mA | 0.5 ohm or less | as the row above | off | board, size not recorded | O 6.4 | 2 / 16 |
| H-097 | Coil MOSFET no. 2, source | 0 V | ground | 0 V | 106 mA | n/a | as above | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-098 | Wire B on the board | Coil MOSFET no. 2, gate | logic | 5 V | under 0.1 mA | contact 5 V or 0 V | as above | low | board, size not recorded | O 6.4. No program in this path | 2 / 16 |
| H-099 | K-FE coil, pin 8 | 1N4148 to node X | diode | 5 V | 106 mA for a moment | n/a | spike on the MOSFET, not noticed | n/a | board, size not recorded | O 6.4 | 2 / 16 |
| H-100 | K-RT coil, pin 8 | 1N4148 to node X | diode | 5 V | 106 mA for a moment | n/a | spike on the MOSFET, not noticed | n/a | board, size not recorded | O 6.4 | 2 / 16 |

### G. DCC inputs (track side, then logic)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-101 | Red bus wire, own district bus, ahead of every BD20 and cut relay | Tap strip no. 1, pin 1, tap fuse (about 32 mA class) | track | 15 V DCC | 14 mA | n/a | no DCC: hut reports a dead district, signals red | live with the track | 0.33 (22) twisted pair, under 0.5 m | O 5 row L9, 3.1 items 6b, 6d | 2 / 16 |
| H-102 | Tap strip no. 1, 510 ohm (red leg) | Plug DCC-A, pin 1 (3.81 mm, coded, 2 poles) | track | 15 V DCC | 14 mA (13.3 forward) | n/a | no DCC: hut reports a dead district, signals red | live | 0.33 (22) | O 4.6. The lift design puts tap 1 parts in the cupboard, 4 to 12 m | 2 / 16 |
| H-103 | Black bus wire | Tap strip no. 1, 510 ohm (black leg), plug DCC-A, pin 2 | track | 15 V DCC | 14 mA | n/a | no DCC: hut reports a dead district, signals red | live | 0.33 (22) | O 4.6. No fuse in this leg | 2 / 16 |
| H-104 | Plug DCC-A, pin 1 | 6N137 no. 1, pin 2 (anode) | track | 1.45 V at the LED | 13.3 mA (5 to 15 allowed) | LED on = output low | no DCC: hut reports a dead district, signals red | follows the track | board, size not recorded | S-6N; O 4.6 | 2 / 16 |
| H-105 | Plug DCC-A, pin 2 | 6N137 no. 1, pin 3 (cathode) | track | n/a | 13.3 mA | n/a | no DCC: hut reports a dead district, signals red | follows the track | board, size not recorded | S-6N | 2 / 16 |
| H-106 | 1N4148 no. 1 | Across 6N137 no. 1, pins 2 and 3, reversed | track | 0.7 V | 14.0 mA of 150 | n/a | 15 V reverse on a 5 V LED: opto can fail | n/a | board, size not recorded | S-6N; S-1N | 2 / 16 |
| H-107 | 6N137 no. 1, pin 6 VO | Mega D3 | logic | 5 V | 5 mA | out: 0.6 V or less at 13 mA, high by pull-up; in: 3.0 V or more, 1.5 V or less | reads high: no DCC: hut reports a dead district, signals red | input, follows the opto | board, size not recorded | S-6N; O 6.3 | 2 / 16 |
| H-108 | Logic 5 V, 1 kohm | Mega D3 | logic | 5 V | 5 mA | high 5 V | pin floats: no valid DCC | high | board, size not recorded | O 6.3; S-6N: 330 ohm to 4 kohm | 2 / 16 |
| H-109 | Red bus wire, next district bus, ahead of every BD20 | Tap strip no. 2, pin 1, tap fuse (about 32 mA class) | track | 15 V DCC | 14 mA | n/a | next district reads dead: entry signal stays red | live with the track | 0.33 (22) twisted pair, under 0.5 m | O 5 row L10, 3.1 items 6b, 6d | 2 / 16 |
| H-110 | Tap strip no. 2, 510 ohm (red leg) | Plug DCC-B, pin 1 (3.81 mm, coded, 2 poles) | track | 15 V DCC | 14 mA (13.3 forward) | n/a | next district reads dead: entry signal stays red | live | 0.33 (22) | O 4.6. The lift design puts tap 1 parts in the cupboard, 4 to 12 m | 2 / 16 |
| H-111 | Black bus wire | Tap strip no. 2, 510 ohm (black leg), plug DCC-B, pin 2 | track | 15 V DCC | 14 mA | n/a | next district reads dead: entry signal stays red | live | 0.33 (22) | O 4.6. No fuse in this leg | 2 / 16 |
| H-112 | Plug DCC-B, pin 1 | 6N137 no. 2, pin 2 (anode) | track | 1.45 V at the LED | 13.3 mA (5 to 15 allowed) | LED on = output low | next district reads dead: entry signal stays red | follows the track | board, size not recorded | S-6N; O 4.6 | 2 / 16 |
| H-113 | Plug DCC-B, pin 2 | 6N137 no. 2, pin 3 (cathode) | track | n/a | 13.3 mA | n/a | next district reads dead: entry signal stays red | follows the track | board, size not recorded | S-6N | 2 / 16 |
| H-114 | 1N4148 no. 2 | Across 6N137 no. 2, pins 2 and 3, reversed | track | 0.7 V | 14.0 mA of 150 | n/a | 15 V reverse on a 5 V LED: opto can fail | n/a | board, size not recorded | S-6N; S-1N | 2 / 16 |
| H-115 | 6N137 no. 2, pin 6 VO | Mega A12 | logic | 5 V | 5 mA | out: 0.6 V or less at 13 mA, high by pull-up; in: 3.0 V or more, 1.5 V or less | reads high: next district reads dead: entry signal stays red | input, follows the opto | board, size not recorded | S-6N; O 6.3 | 2 / 16 |
| H-116 | Logic 5 V, 1 kohm | Mega A12 | logic | 5 V | 5 mA | high 5 V | pin floats: no valid DCC | high | board, size not recorded | O 6.3; S-6N: 330 ohm to 4 kohm | 2 / 16 |

### H. Light beams (3 senders, 3 receivers)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-117 | Logic 5 V, 0.25 A resettable fuse | Beam plug, +5 V | power | 5 V | 35 mA | n/a | all beams read blocked: no move | live whenever 12 V is on | board, size not recorded | O 4.3 | 2 / 16 |
| H-118 | Beam plug, +5 V | Light beam posts, one +5 V wire | power | 5 V | 35 mA | n/a | all beams read blocked | live whenever 12 V is on | 0.20 (24), under 0.3 m | O 5 L16 | 2 / 16 |
| H-119 | Beam plug, 0 V | Light beam posts, one 0 V wire | ground | 0 V | 1.5 mA | n/a | receivers dead: read high, blocked | n/a | 0.20 (24), under 0.3 m | S-TSS. Not among the 6 wires of the oval list | 2 / 16 |
| H-120 | Beam +5 V wire | TSSP4038 no. 1, pin 3 VS | power | 5 V (2.0 to 5.5) | 0.45 mA at 3.3 V | n/a | beam 1 reads blocked or floats | live whenever 12 V is on | 0.20 (24) | S-TSS | 2 / 16 |
| H-121 | Beam 0 V wire | TSSP4038 no. 1, pin 2 GND | ground | 0 V | 0.45 mA | n/a | beam 1 reads blocked | n/a | 0.20 (24) | S-TSS | 2 / 16 |
| H-122 | Beam +5 V wire | TSSP4038 no. 2, pin 3 VS | power | 5 V (2.0 to 5.5) | 0.45 mA at 3.3 V | n/a | beam 2 reads blocked or floats | live whenever 12 V is on | 0.20 (24) | S-TSS | 2 / 16 |
| H-123 | Beam 0 V wire | TSSP4038 no. 2, pin 2 GND | ground | 0 V | 0.45 mA | n/a | beam 2 reads blocked | n/a | 0.20 (24) | S-TSS | 2 / 16 |
| H-124 | Beam +5 V wire | TSSP4038 no. 3, pin 3 VS | power | 5 V (2.0 to 5.5) | 0.45 mA at 3.3 V | n/a | beam 3 reads blocked or floats | live whenever 12 V is on | 0.20 (24) | S-TSS | 2 / 16 |
| H-125 | Beam 0 V wire | TSSP4038 no. 3, pin 2 GND | ground | 0 V | 0.45 mA | n/a | beam 3 reads blocked | n/a | 0.20 (24) | S-TSS | 2 / 16 |
| H-126 | +5 V, 180 ohm, TSAL6200 no. 1 | Beam plug, sender return 1 | load return | 5 V, 1.35 V typ. at the LED (sheet, 100 mA) | 20 mA of 100 | n/a | beam 1 reads blocked: no move | dark | 0.20 (24) | O 5 L16; S-TSAL. Place of the 180 ohm not recorded | 2 / 16 |
| H-127 | Beam plug, sender return 1 | 2N7000 beam 1, drain | load return | under 0.2 V when on | 20 mA | n/a | beam 1 reads blocked | off | board, size not recorded | B 5; O 6.3 | 2 / 16 |
| H-128 | Mega D25 | 2N7000 beam 1, gate | logic | 5 V | under 1 uA | out: 4.2 V or more, 0.9 V or less to gate 0.8 to 3.0 V | beam 1 reads blocked, or gate floats | floating: no pull-down listed | board, size not recorded | O 6.3 | 2 / 16 |
| H-129 | 2N7000 beam 1, source | 2N7000 carrier, drain | load return | under 0.1 V | 20 mA | n/a | beam 1 reads blocked | off | board, size not recorded | B 5 | 2 / 16 |
| H-130 | TSSP4038 no. 1, pin 1 OUT | Beam plug, receiver 1, to Mega D34 | logic | 5 V | 0.15 mA through its own 33 kohm (computed) | out: 0.1 V or less at 0.5 mA, high by 33 kohm; in: 3.0 V or more, 1.5 V or less | input floats: no external pull-up listed | input, high = blocked | 0.20 (24), under 0.3 m | S-TSS; O 6.3 | 2 / 16 |
| H-131 | +5 V, 180 ohm, TSAL6200 no. 2 | Beam plug, sender return 2 | load return | 5 V, 1.35 V typ. at the LED (sheet, 100 mA) | 20 mA of 100 | n/a | beam 2 reads blocked: no move | dark | 0.20 (24) | O 5 L16; S-TSAL. Place of the 180 ohm not recorded | 2 / 16 |
| H-132 | Beam plug, sender return 2 | 2N7000 beam 2, drain | load return | under 0.2 V when on | 20 mA | n/a | beam 2 reads blocked | off | board, size not recorded | B 5; O 6.3 | 2 / 16 |
| H-133 | Mega D26 | 2N7000 beam 2, gate | logic | 5 V | under 1 uA | out: 4.2 V or more, 0.9 V or less to gate 0.8 to 3.0 V | beam 2 reads blocked, or gate floats | floating: no pull-down listed | board, size not recorded | O 6.3 | 2 / 16 |
| H-134 | 2N7000 beam 2, source | 2N7000 carrier, drain | load return | under 0.1 V | 20 mA | n/a | beam 2 reads blocked | off | board, size not recorded | B 5 | 2 / 16 |
| H-135 | TSSP4038 no. 2, pin 1 OUT | Beam plug, receiver 2, to Mega D35 | logic | 5 V | 0.15 mA through its own 33 kohm (computed) | out: 0.1 V or less at 0.5 mA, high by 33 kohm; in: 3.0 V or more, 1.5 V or less | input floats: no external pull-up listed | input, high = blocked | 0.20 (24), under 0.3 m | S-TSS; O 6.3 | 2 / 16 |
| H-136 | +5 V, 180 ohm, TSAL6200 no. 3 | Beam plug, sender return 3 | load return | 5 V, 1.35 V typ. at the LED (sheet, 100 mA) | 20 mA of 100 | n/a | beam 3 reads blocked: no move | dark | 0.20 (24) | O 5 L16; S-TSAL. Place of the 180 ohm not recorded | 2 / 16 |
| H-137 | Beam plug, sender return 3 | 2N7000 beam 3, drain | load return | under 0.2 V when on | 20 mA | n/a | beam 3 reads blocked | off | board, size not recorded | B 5; O 6.3 | 2 / 16 |
| H-138 | Mega D27 | 2N7000 beam 3, gate | logic | 5 V | under 1 uA | out: 4.2 V or more, 0.9 V or less to gate 0.8 to 3.0 V | beam 3 reads blocked, or gate floats | floating: no pull-down listed | board, size not recorded | O 6.3 | 2 / 16 |
| H-139 | 2N7000 beam 3, source | 2N7000 carrier, drain | load return | under 0.1 V | 20 mA | n/a | beam 3 reads blocked | off | board, size not recorded | B 5 | 2 / 16 |
| H-140 | TSSP4038 no. 3, pin 1 OUT | Beam plug, receiver 3, to Mega D36 | logic | 5 V | 0.15 mA through its own 33 kohm (computed) | out: 0.1 V or less at 0.5 mA, high by 33 kohm; in: 3.0 V or more, 1.5 V or less | input floats: no external pull-up listed | input, high = blocked | 0.20 (24), under 0.3 m | S-TSS; O 6.3 | 2 / 16 |
| H-141 | Mega D10 | 2N7000 carrier, gate | logic | 5 V, 38 kHz | under 1 mA | out: 4.2 V or more, 0.9 V or less | all beams read blocked | floating: no pull-down listed | board, size not recorded | O 6.3 | 2 / 16 |
| H-142 | 2N7000 carrier, source | Logic 0 V | ground | 0 V | 20 mA | n/a | all beams read blocked | n/a | board, size not recorded | B 5 | 2 / 16 |

### I. BD20 block detectors (up to two per hut, one per block)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-143 | Logic 5 V, 0.5 A resettable fuse (shared) | BD20 no. 1, terminal 4 (V+) | power | 5 V (5 to 12) | under 25 mA each (not published) | n/a | block light 1 dark; detector still works | live whenever 12 V is on | 0.20 (24), 4-core, to 1.1 m | O 4.3, 5 L13; S-BD | 2 / 16 |
| H-144 | BD20 no. 1, terminal 1 (GND) | Logic 0 V, plug BD20-1 (2.0 mm, 4 pins) | ground | 0 V | under 40 mA with light 1 and self-test | n/a | reads clear without the self-test; self-test finds it | n/a | 0.20 (24) | O 5 L13 | 2 / 16 |
| H-145 | BD20 no. 1, terminal 2 (LOGIC) | Mega D32 | logic | 5 V | 0.5 mA | out: 0.7 V at 0.5 mA, open collector; in: 3.0 V or more, 1.5 V or less | reads clear; self-test fails, so it counts as occupied | input, high = clear | 0.20 (24) | S-BD table 2; O 5 L13 | 2 / 16 |
| H-146 | Logic 5 V, 10 kohm, with 0.47 uF to 0 V | Mega D32 | logic | 5 V | 0.5 mA | high 5 V, 4.7 ms filter | pin floats | high | board, size not recorded | O 6.3, 7.5 | 2 / 16 |
| H-147 | Mega D11, 330 ohm | Plug BD20-1, four turns through the hole, terminal 1 | logic | 0 to 5 V pulses | 15 mA of 20 | out: 4.2 V or more, 0.9 V or less; needs 8 mA-turns, gives 30 | self-test fails: block counts as occupied | floating: no test | 0.20 (24) in the cable, 0.05 (30) turns | O 5 L13. Hole size not published | 2 / 16 |
| H-148 | District bus, one rail | BD20 no. 1 hole, detected bus of block 1 | track | 15 V DCC | 2.0 or 3.0 A trip | n/a | block dead: train stops, block reads clear | live with the track | 1.31 (16) or 2.08 (14) proposed; 0.52 (20) in row P15 | F row 14; S-BD | 2 / 16 |
| H-149 | Logic 5 V, 0.5 A resettable fuse (shared) | BD20 no. 2, terminal 4 (V+) | power | 5 V (5 to 12) | under 25 mA each (not published) | n/a | block light 1 dark; detector still works | live whenever 12 V is on | 0.20 (24), 4-core, to 1.1 m | O 4.3, 5 L13; S-BD | up to 2 / 16 |
| H-150 | BD20 no. 2, terminal 1 (GND) | Logic 0 V, plug BD20-2 (2.0 mm, 4 pins) | ground | 0 V | under 40 mA with light 1 and self-test | n/a | reads clear without the self-test; self-test finds it | n/a | 0.20 (24) | O 5 L13 | up to 2 / 16 |
| H-151 | BD20 no. 2, terminal 2 (LOGIC) | Mega D33 | logic | 5 V | 0.5 mA | out: 0.7 V at 0.5 mA, open collector; in: 3.0 V or more, 1.5 V or less | reads clear; self-test fails, so it counts as occupied | input, high = clear | 0.20 (24) | S-BD table 2; O 5 L13 | up to 2 / 16 |
| H-152 | Logic 5 V, 10 kohm, with 0.47 uF to 0 V | Mega D33 | logic | 5 V | 0.5 mA | high 5 V, 4.7 ms filter | pin floats | high | board, size not recorded | O 6.3, 7.5 | up to 2 / 16 |
| H-153 | Mega D12, 330 ohm | Plug BD20-2, four turns through the hole, terminal 1 | logic | 0 to 5 V pulses | 15 mA of 20 | out: 4.2 V or more, 0.9 V or less; needs 8 mA-turns, gives 30 | self-test fails: block counts as occupied | floating: no test | 0.20 (24) in the cable, 0.05 (30) turns | O 5 L13. Hole size not published | up to 2 / 16 |
| H-154 | District bus, one rail | BD20 no. 2 hole, detected bus of block 2 | track | 15 V DCC | 2.0 or 3.0 A trip | n/a | block dead: train stops, block reads clear | live with the track | 1.31 (16) or 2.08 (14) proposed; 0.52 (20) in row P15 | F row 14; S-BD | up to 2 / 16 |

### J. RFID readers (PN532 V3, serial; up to three per hut, two used at most)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-155 | OKI no. 3, pin 3 VOUT | 0.75 A resettable fuse, reader 5 V | power | 5 V | 0.543 A of 1.5 A (three on) | n/a | all readers of the hut dead; trains not named | live | board, size not recorded | O 4.3 | 2 / 16 |
| H-156 | Reader 5 V, plug R1 (2.5 mm, latched, 4 pins) | Reader 1, VCC | power | 5 V (3.3 to 5) | 0.181 A | n/a | reader dead, reported | live | 0.20 (24) proposed, 1 m | O 5 L12; S-PN; D-742 | 2 / 16 |
| H-157 | Plug R1, 0 V | Reader 1, GND | ground | 0 V | 0.181 A | n/a | reader dead; current may seek the signal wires | n/a | 0.20 (24) proposed | O 5 L12 | 2 / 16 |
| H-158 | Reader 1, TXD (printed SDA) | Mega D19 (Serial1 receive) | data | 5 V, 115,200 | 1.1 mA | out: 5 V TTL (maker), stage UNVERIFIED; in: 3.0 V or more, 1.5 V or less | no reads, reported | input, high by pull-up | 0.20 (24) proposed | S-PN; O 6.3 | 2 / 16 |
| H-159 | Mega D18 (Serial1 send) | Reader 1, RXD (printed SCL) | data | 5 V, 115,200 | UNVERIFIED | out: 4.2 V or more, 0.9 V or less; reader input level UNVERIFIED | no reads, reported | floating | 0.20 (24) proposed | S-PN; O 6.3 | 2 / 16 |
| H-160 | Logic 5 V, 4.7 kohm | Mega D19 | data | 5 V | 1.1 mA | high 5 V | no reads, or noise | high | board, size not recorded | O 6.3 | 2 / 16 |
| H-161 | Reader cable 1, screen | 0 V at the hut end only | ground | 0 V | none | n/a | more noise, not noticed | n/a | screen | O 5 L12. No pin in the 4-pin plug: gap 5 | 2 / 16 |
| H-162 | Reader 5 V, plug R2 (2.5 mm, latched, 4 pins) | Reader 2, VCC | power | 5 V (3.3 to 5) | 0.181 A | n/a | reader dead, reported | live | 0.20 (24) proposed, 1 m | O 5 L12; S-PN; D-742 | as fitted |
| H-163 | Plug R2, 0 V | Reader 2, GND | ground | 0 V | 0.181 A | n/a | reader dead; current may seek the signal wires | n/a | 0.20 (24) proposed | O 5 L12 | as fitted |
| H-164 | Reader 2, TXD (printed SDA) | Mega D17 (Serial2 receive) | data | 5 V, 115,200 | 1.1 mA | out: 5 V TTL (maker), stage UNVERIFIED; in: 3.0 V or more, 1.5 V or less | no reads, reported | input, high by pull-up | 0.20 (24) proposed | S-PN; O 6.3 | as fitted |
| H-165 | Mega D16 (Serial2 send) | Reader 2, RXD (printed SCL) | data | 5 V, 115,200 | UNVERIFIED | out: 4.2 V or more, 0.9 V or less; reader input level UNVERIFIED | no reads, reported | floating | 0.20 (24) proposed | S-PN; O 6.3 | as fitted |
| H-166 | Logic 5 V, 4.7 kohm | Mega D17 | data | 5 V | 1.1 mA | high 5 V | no reads, or noise | high | board, size not recorded | O 6.3 | as fitted |
| H-167 | Reader cable 2, screen | 0 V at the hut end only | ground | 0 V | none | n/a | more noise, not noticed | n/a | screen | O 5 L12. No pin in the 4-pin plug: gap 5 | as fitted |
| H-168 | Reader 5 V, plug R3 (2.5 mm, latched, 4 pins) | Reader 3, VCC | power | 5 V (3.3 to 5) | 0.181 A | n/a | reader dead, reported | live | 0.20 (24) proposed, 1 m | O 5 L12; S-PN; D-742 | as fitted |
| H-169 | Plug R3, 0 V | Reader 3, GND | ground | 0 V | 0.181 A | n/a | reader dead; current may seek the signal wires | n/a | 0.20 (24) proposed | O 5 L12 | as fitted |
| H-170 | Reader 3, TXD (printed SDA) | Mega D15 (Serial3 receive) | data | 5 V, 115,200 | 1.1 mA | out: 5 V TTL (maker), stage UNVERIFIED; in: 3.0 V or more, 1.5 V or less | no reads, reported | input, high by pull-up | 0.20 (24) proposed | S-PN; O 6.3 | as fitted |
| H-171 | Mega D14 (Serial3 send) | Reader 3, RXD (printed SCL) | data | 5 V, 115,200 | UNVERIFIED | out: 4.2 V or more, 0.9 V or less; reader input level UNVERIFIED | no reads, reported | floating | 0.20 (24) proposed | S-PN; O 6.3 | as fitted |
| H-172 | Logic 5 V, 4.7 kohm | Mega D15 | data | 5 V | 1.1 mA | high 5 V | no reads, or noise | high | board, size not recorded | O 6.3 | as fitted |
| H-173 | Reader cable 3, screen | 0 V at the hut end only | ground | 0 V | none | n/a | more noise, not noticed | n/a | screen | O 5 L12. No pin in the 4-pin plug: gap 5 | as fitted |
| H-174 | OKI no. 3, pin 2 COM | 0 V of the hut | ground | 0 V | 0.543 A | n/a | not recorded | n/a | board, size not recorded | O 4.7 | 2 / 16 |

### K. CAN link

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-175 | Mega D53 | MCP2515, pin 16 CS | data | 5 V | under 1 mA | out: 4.2 V or more, 0.9 V or less; in: 3.5 V or more, 2.0 V or less | no CAN: hut counts as silent, full stop on a live route | high by 10 kohm | board, size not recorded | S-MCP; O 6.3 | 2 / 16 |
| H-176 | Logic 5 V, 10 kohm | MCP2515, pin 16 CS | data | 5 V | 0.5 mA | high 5 V | CS floats in reset | high | board, size not recorded | L and B 2 | 2 / 16 |
| H-177 | Mega D52 | MCP2515, pin 13 SCK | data | 5 V | under 1 mA | out: 4.2 V or more, 0.9 V or less; in: 3.5 V or more, 2.0 V or less | no CAN: hut counts as silent, full stop on a live route | floating | board, size not recorded | S-MCP | 2 / 16 |
| H-178 | Mega D51 | MCP2515, pin 14 SI | data | 5 V | under 1 mA | out: 4.2 V or more, 0.9 V or less; in: 3.5 V or more, 2.0 V or less | no CAN: hut counts as silent, full stop on a live route | floating | board, size not recorded | S-MCP | 2 / 16 |
| H-179 | MCP2515, pin 15 SO | Mega D50 | data | 5 V | under 1 mA | out: 4.5 V or more at 0.4 mA, 0.6 V or less at 2.1 mA; in: 3.0 V or more, 1.5 V or less | no CAN: hut counts as silent, full stop on a live route | high impedance while CS is high | board, size not recorded | S-MCP | 2 / 16 |
| H-180 | MCP2515, pin 12 INT | Mega D2 | data | 5 V | under 1 mA | out: 4.3 V or more at 1 mA, 0.6 V or less at 1.6 mA; in: 3.0 V or more, 1.5 V or less | frames sent late or not at all | input, high | board, size not recorded | S-MCP | 2 / 16 |
| H-181 | MCP2515, pin 17 RESET | 10 kohm to 5 V, capacitor to 0 V | logic | 5 V | 0.5 mA | level UNVERIFIED | chip may start wrongly | low for a moment at switch-on | board, size not recorded | S-MCP section 9. The two parts are not on the board list | 2 / 16 |
| H-182 | 8 MHz crystal | MCP2515, pin 8 OSC1, 22 pF to 0 V | analogue | UNVERIFIED | UNVERIFIED | n/a | no CAN: hut counts as silent, full stop on a live route | runs | board, size not recorded | S-MCP; S-AB: 50 ohm at most at 8 MHz | 2 / 16 |
| H-183 | 8 MHz crystal | MCP2515, pin 7 OSC2, 22 pF to 0 V | analogue | UNVERIFIED | UNVERIFIED | n/a | no CAN: hut counts as silent, full stop on a live route | runs | board, size not recorded | S-MCP | 2 / 16 |
| H-184 | MCP2515, pin 1 TXCAN | ISO1042, pin 3 TXD | data | 5 V | 3 mA test | out: 4.3 V or more, 0.6 V or less; in: 3.5 V or more, 1.5 V or less | no CAN: hut counts as silent, full stop on a live route | high (recessive), UNVERIFIED | board, size not recorded | S-MCP; S-ISO | 2 / 16 |
| H-185 | ISO1042, pin 5 RXD | MCP2515, pin 2 RXCAN | data | 5 V | 4 mA test | out: 4.6 V or more, 0.4 V or less; in: 2 V or more, 0.75 V or less | no CAN: hut counts as silent, full stop on a live route | high | board, size not recorded | S-ISO; S-MCP | 2 / 16 |
| H-186 | R1SX-0505, pin 5 +Vout | ISO1042, pin 16 VCC2 | power | 5 V, up to 5.75 V at light load (4.5 to 5.5 wanted, 6 at most) | 73.4 mA of 200 | n/a | no CAN: hut counts as silent, full stop on a live route | live | board, size not recorded | S-R1; S-ISO | 2 / 16 |
| H-187 | ISO1042, pin 16 VCC2 | ISO1042, pin 11 VCC2 | power | 5 V | 73.4 mA | n/a | must be joined outside (maker) | live | board, size not recorded | S-ISO | 2 / 16 |
| H-188 | R1SX-0505, pin 4 -Vout | ISO1042, pin 9 GND2 | ground | 0 V of the bus | 73.4 mA in all | n/a | the other two GND2 pins still connect | n/a | board, size not recorded | S-R1; S-ISO | 2 / 16 |
| H-189 | R1SX-0505, pin 4 -Vout | ISO1042, pin 10 GND2 | ground | 0 V of the bus | 73.4 mA in all | n/a | the other two GND2 pins still connect | n/a | board, size not recorded | S-R1; S-ISO | 2 / 16 |
| H-190 | R1SX-0505, pin 4 -Vout | ISO1042, pin 15 GND2 | ground | 0 V of the bus | 73.4 mA in all | n/a | the other two GND2 pins still connect | n/a | board, size not recorded | S-R1; S-ISO | 2 / 16 |
| H-191 | R1SX-0505, pin 5 | 270 ohm 0.25 W to pin 4 | load return | 5 V | 19 mA, 0.09 W | n/a | supply rises above 5.5 V when the bus is quiet | live | board, size not recorded | O item 41; B says 250 ohm | 2 / 16 |
| H-192 | ISO1042, pin 13 CANH | RJ45 IN, pin 1 | data | CAN, isolated | 73 mA | CAN differential | bus cut here: huts beyond it are silent | quiet | Cat5e, 0.20 (24) from memory | S-ISO; S-NMRA; from the hut before | 2 / 16 |
| H-193 | ISO1042, pin 12 CANL | RJ45 IN, pin 2 | data | CAN, isolated | 73 mA | CAN differential | as pin 1 | quiet | Cat5e | S-ISO; S-NMRA | 2 / 16 |
| H-194 | ISO1042 GND2 | RJ45 IN, pin 3 (CAN_GND) | ground | 0 V of the bus | under 1 mA | n/a | pin 6 still connects | n/a | Cat5e | S-NMRA: pins 3 and 6 joined at each node | 2 / 16 |
| H-195 | ISO1042 GND2 | RJ45 IN, pin 6 (CAN_SHIELD in the standard) | ground | 0 V of the bus | under 1 mA | n/a | pin 3 still connects | n/a | Cat5e | S-NMRA; O calls it CAN_GND | 2 / 16 |
| H-196 | ISO1042, pin 13 CANH | RJ45 OUT, pin 1 | data | CAN, isolated | 73 mA | CAN differential | bus cut here: huts beyond it are silent | quiet | Cat5e, 0.20 (24) from memory | S-ISO; S-NMRA; to the next hut or the 120 ohm plug | 2 / 16 |
| H-197 | ISO1042, pin 12 CANL | RJ45 OUT, pin 2 | data | CAN, isolated | 73 mA | CAN differential | as pin 1 | quiet | Cat5e | S-ISO; S-NMRA | 2 / 16 |
| H-198 | ISO1042 GND2 | RJ45 OUT, pin 3 (CAN_GND) | ground | 0 V of the bus | under 1 mA | n/a | pin 6 still connects | n/a | Cat5e | S-NMRA: pins 3 and 6 joined at each node | 2 / 16 |
| H-199 | ISO1042 GND2 | RJ45 OUT, pin 6 (CAN_SHIELD in the standard) | ground | 0 V of the bus | under 1 mA | n/a | pin 3 still connects | n/a | Cat5e | S-NMRA; O calls it CAN_GND | 2 / 16 |
| H-200 | RJ45 IN, pin 4 | RJ45 OUT, pin 4 | spare | none | none | n/a | none today | n/a | board, size not recorded | S-NMRA: passed through; O 5: joined to nothing else | 2 / 16 |
| H-201 | RJ45 IN, pin 5 | RJ45 OUT, pin 5 | spare | none | none | n/a | none today | n/a | board, size not recorded | S-NMRA: passed through; O 5: joined to nothing else | 2 / 16 |
| H-202 | RJ45 IN, pin 7 | RJ45 OUT, pin 7 | spare | none | none | n/a | none today | n/a | board, size not recorded | S-NMRA: passed through; O 5: joined to nothing else | 2 / 16 |
| H-203 | RJ45 IN, pin 8 | RJ45 OUT, pin 8 | spare | none | none | n/a | none today | n/a | board, size not recorded | S-NMRA: passed through; O 5: joined to nothing else | 2 / 16 |
| H-204 | RJ45 plug at the last hut, pin 1 | 120 ohm 0.25 W, pin 2 | data | CAN | UNVERIFIED | CAN differential | one end open: more bit errors, not noticed at once | n/a | own plug | O item 54 | 1 / 1 |

### L. Turnout signals: 12 lights, two drivers, 20-pin plug, terminal board, three masts

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-205 | Accessory 5 V rail | 0.5 A resettable fuse (0.25 A advised), lamp plug, +5 V pin (one of 20) | power | 5 V, switched | 0.1 A computed; 0.24 A in the oval sum | n/a | all signals and block lights 2 to 4 and P dark | dead | board, size not recorded | O 4.3; wiring_part.html; F row 10 | 2 / 16 |
| H-206 | Lamp plug, +5 V | Lamp terminal board, + | power | 5 V | 0.1 A | n/a | as above | dead | 0.08 (28) ribbon, about 0.5 m | O item 67; wiring_part.html | 2 / 16 |
| H-207 | Terminal board, + | Entry mast foot, + conductor 1 of 4 | power | 5 V | up to 32 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-208 | Terminal board, + | Entry mast foot, + conductor 2 of 4 | power | 5 V | up to 32 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-209 | Terminal board, + | Entry mast foot, + conductor 3 of 4 | power | 5 V | up to 32 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-210 | Terminal board, + | Entry mast foot, + conductor 4 of 4 | power | 5 V | up to 32 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-211 | Entry mast foot, + | Long legs of its 6 lights, one wire up the mast | power | 5 V | up to 32 mA | n/a | whole mast dark | dead | 0.05 (30) | wiring_part.html | 2 / 16 |
| H-212 | Mega D37 | Driver no. 1, input for entry green, main head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | green, main head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-213 | Driver no. 1, output for entry green, main head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 3.8 mA of 400 | on: 3.25 ohm at most | green, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-214 | Terminal board, entry green, main head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 3.8 mA | n/a | green, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-215 | Entry mast foot, resistor for green, main head | LED, short leg | load return | about 2 to 3 V | 3.8 mA | n/a | green, main head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-216 | Mega D38 | Driver no. 1, input for entry yellow, main head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | yellow, main head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-217 | Driver no. 1, output for entry yellow, main head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 5.5 mA of 400 | on: 3.25 ohm at most | yellow, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-218 | Terminal board, entry yellow, main head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 5.5 mA | n/a | yellow, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-219 | Entry mast foot, resistor for yellow, main head | LED, short leg | load return | about 2 to 3 V | 5.5 mA | n/a | yellow, main head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-220 | Mega D39 | Driver no. 1, input for entry red, main head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | red, main head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-221 | Driver no. 1, output for entry red, main head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 6.3 mA of 400 | on: 3.25 ohm at most | red, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-222 | Terminal board, entry red, main head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 6.3 mA | n/a | red, main head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-223 | Entry mast foot, resistor for red, main head | LED, short leg | load return | about 2 to 3 V | 6.3 mA | n/a | red, main head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-224 | Mega D40 | Driver no. 1, input for entry green, siding head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | green, siding head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-225 | Driver no. 1, output for entry green, siding head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 3.8 mA of 400 | on: 3.25 ohm at most | green, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-226 | Terminal board, entry green, siding head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 3.8 mA | n/a | green, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-227 | Entry mast foot, resistor for green, siding head | LED, short leg | load return | about 2 to 3 V | 3.8 mA | n/a | green, siding head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-228 | Mega D41 | Driver no. 1, input for entry yellow, siding head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | yellow, siding head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-229 | Driver no. 1, output for entry yellow, siding head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 5.5 mA of 400 | on: 3.25 ohm at most | yellow, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-230 | Terminal board, entry yellow, siding head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 5.5 mA | n/a | yellow, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-231 | Entry mast foot, resistor for yellow, siding head | LED, short leg | load return | about 2 to 3 V | 5.5 mA | n/a | yellow, siding head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-232 | Mega D42 | Driver no. 1, input for entry red, siding head | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | red, siding head light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-233 | Driver no. 1, output for entry red, siding head | Lamp plug, terminal board, own conductor | load return | 0 V when on | 6.3 mA of 400 | on: 3.25 ohm at most | red, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-234 | Terminal board, entry red, siding head | Entry mast foot, 470 ohm resistor | load return | 0 V when on | 6.3 mA | n/a | red, siding head light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-235 | Entry mast foot, resistor for red, siding head | LED, short leg | load return | about 2 to 3 V | 6.3 mA | n/a | red, siding head light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-236 | Terminal board, + | Main mast foot, + conductor 1 of 2 | power | 5 V | up to 16 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-237 | Terminal board, + | Main mast foot, + conductor 2 of 2 | power | 5 V | up to 16 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-238 | Main mast foot, + | Long legs of its 3 lights, one wire up the mast | power | 5 V | up to 16 mA | n/a | whole mast dark | dead | 0.05 (30) | wiring_part.html | 2 / 16 |
| H-239 | Mega D43 | Driver no. 1, input for main green | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | green light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-240 | Driver no. 1, output for main green | Lamp plug, terminal board, own conductor | load return | 0 V when on | 3.8 mA of 400 | on: 3.25 ohm at most | green light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-241 | Terminal board, main green | Main mast foot, 470 ohm resistor | load return | 0 V when on | 3.8 mA | n/a | green light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-242 | Main mast foot, resistor for green | LED, short leg | load return | about 2 to 3 V | 3.8 mA | n/a | green light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-243 | Mega D44 | Driver no. 1, input for main yellow | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | yellow light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-244 | Driver no. 1, output for main yellow | Lamp plug, terminal board, own conductor | load return | 0 V when on | 5.5 mA of 400 | on: 3.25 ohm at most | yellow light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-245 | Terminal board, main yellow | Main mast foot, 470 ohm resistor | load return | 0 V when on | 5.5 mA | n/a | yellow light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-246 | Main mast foot, resistor for yellow | LED, short leg | load return | about 2 to 3 V | 5.5 mA | n/a | yellow light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-247 | Mega D45 | Driver no. 2, input for main red | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | red light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-248 | Driver no. 2, output for main red | Lamp plug, terminal board, own conductor | load return | 0 V when on | 6.3 mA of 400 | on: 3.25 ohm at most | red light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-249 | Terminal board, main red | Main mast foot, 470 ohm resistor | load return | 0 V when on | 6.3 mA | n/a | red light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-250 | Main mast foot, resistor for red | LED, short leg | load return | about 2 to 3 V | 6.3 mA | n/a | red light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-251 | Terminal board, + | Siding mast foot, + conductor 1 of 2 | power | 5 V | up to 16 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-252 | Terminal board, + | Siding mast foot, + conductor 2 of 2 | power | 5 V | up to 16 mA together | n/a | other + conductors still feed the mast | dead | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-253 | Siding mast foot, + | Long legs of its 3 lights, one wire up the mast | power | 5 V | up to 16 mA | n/a | whole mast dark | dead | 0.05 (30) | wiring_part.html | 2 / 16 |
| H-254 | Mega D46 | Driver no. 2, input for siding green | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | green light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-255 | Driver no. 2, output for siding green | Lamp plug, terminal board, own conductor | load return | 0 V when on | 3.8 mA of 400 | on: 3.25 ohm at most | green light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-256 | Terminal board, siding green | Siding mast foot, 470 ohm resistor | load return | 0 V when on | 3.8 mA | n/a | green light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-257 | Siding mast foot, resistor for green | LED, short leg | load return | about 2 to 3 V | 3.8 mA | n/a | green light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-258 | Mega D47 | Driver no. 2, input for siding yellow | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | yellow light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-259 | Driver no. 2, output for siding yellow | Lamp plug, terminal board, own conductor | load return | 0 V when on | 5.5 mA of 400 | on: 3.25 ohm at most | yellow light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-260 | Terminal board, siding yellow | Siding mast foot, 470 ohm resistor | load return | 0 V when on | 5.5 mA | n/a | yellow light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-261 | Siding mast foot, resistor for yellow | LED, short leg | load return | about 2 to 3 V | 5.5 mA | n/a | yellow light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-262 | Mega D48 | Driver no. 2, input for siding red | logic | 5 V | 0.1 mA at 2.5 V (sheet); at 5 V not published | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | red light dark: signal shows less than ordered | floating: light off | board, size not recorded | O 6.3; S-TBD. Channel and colour order not recorded | 2 / 16 |
| H-263 | Driver no. 2, output for siding red | Lamp plug, terminal board, own conductor | load return | 0 V when on | 6.3 mA of 400 | on: 3.25 ohm at most | red light dark: signal shows less than ordered | off | 0.08 (28) ribbon | S-TBD; wiring_part.html | 2 / 16 |
| H-264 | Terminal board, siding red | Siding mast foot, 470 ohm resistor | load return | 0 V when on | 6.3 mA | n/a | red light dark: signal shows less than ordered | off | 0.08 (28) ribbon | wiring_part.html | 2 / 16 |
| H-265 | Siding mast foot, resistor for red | LED, short leg | load return | about 2 to 3 V | 6.3 mA | n/a | red light dark: signal shows less than ordered | off | 0.05 (30) | wiring_part.html; answers/signals.md 2.3. LED not chosen | 2 / 16 |
| H-266 | Driver no. 1, pin 9 GND | 0 V of the hut | ground | 0 V | under 60 mA | n/a | its 8 lights dark | n/a | board, size not recorded | S-TBD | 2 / 16 |
| H-267 | Driver no. 1, pin 10 COMMON | Lamp +5 V | clamp | 5 V | none with LEDs | n/a | none expected | n/a | board, size not recorded | S-TBD part file: keep at the lamp supply until checked | 2 / 16 |
| H-268 | Driver no. 2, pin 9 GND | 0 V of the hut | ground | 0 V | under 60 mA | n/a | its 8 lights dark | n/a | board, size not recorded | S-TBD | 2 / 16 |
| H-269 | Driver no. 2, pin 10 COMMON | Lamp +5 V | clamp | 5 V | none with LEDs | n/a | none expected | n/a | board, size not recorded | S-TBD part file: keep at the lamp supply until checked | 2 / 16 |

### M. Block lights (one fixture per block: P, 1 to 5)

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-270 | Lamp terminal board, + | Fixture foot, + for P, 2, 3 and 4 | power | 5 V, switched | 19 mA | n/a | P and 2 to 4 dark: P dark means do not trust it | dead | 0.08 (28) ribbon | block_part.html | 5 / 16 |
| H-271 | Fixture foot, + | Long legs of P, 2, 3 and 4 | power | 5 V | 19 mA | n/a | as above | dead | 0.05 (30) | block_part.html | 5 / 16 |
| H-272 | Light P (white), 470 ohm | 0 V of the hut, through the lamp plug | ground | 0 V | 3.8 mA, plus 23 mA of light 5 | n/a | P dark, and light 5 dark if they share the 0 V | dark | 0.08 (28) ribbon, 0.05 (30) mast | block_part.html: one 0 V in the cable | 5 / 16 |
| H-273 | Mega D49 | Driver no. 2, input for block light 2 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | light 2 dark while the block may be occupied | floating: light off | board, size not recorded | O 6.3; block_part.html; S-TBD | 2 / 16 |
| H-274 | Driver no. 2, output for block light 2 | Lamp plug, terminal board, fixture foot, 470 ohm | load return | 0 V when on | 6.3 mA | on: 3.25 ohm at most | light 2 dark while the block may be occupied | off | 0.08 (28) ribbon | block_part.html | 5 / 16 |
| H-275 | Fixture foot, 470 ohm | Light 2 (red), short leg | load return | about 2 to 3 V | 6.3 mA | n/a | light 2 dark while the block may be occupied | off | 0.05 (30) | block_part.html | 5 / 16 |
| H-276 | Mega A0 | Driver no. 2, input for block light 3 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | light 3 dark: plan not shown | floating: light off | board, size not recorded | O 6.3; block_part.html; S-TBD | 2 / 16 |
| H-277 | Driver no. 2, output for block light 3 | Lamp plug, terminal board, fixture foot, 470 ohm | load return | 0 V when on | 3.8 mA | on: 3.25 ohm at most | light 3 dark: plan not shown | off | 0.08 (28) ribbon | block_part.html | 5 / 16 |
| H-278 | Fixture foot, 470 ohm | Light 3 (white), short leg | load return | about 2 to 3 V | 3.8 mA | n/a | light 3 dark: plan not shown | off | 0.05 (30) | block_part.html | 5 / 16 |
| H-279 | Mega A1 | Driver no. 2, input for block light 4 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | light 4 dark: loss of the computer not shown | floating: light off | board, size not recorded | O 6.3; block_part.html; S-TBD | 2 / 16 |
| H-280 | Driver no. 2, output for block light 4 | Lamp plug, terminal board, fixture foot, 470 ohm | load return | 0 V when on | 5.5 mA | on: 3.25 ohm at most | light 4 dark: loss of the computer not shown | off | 0.08 (28) ribbon | block_part.html | 5 / 16 |
| H-281 | Fixture foot, 470 ohm | Light 4 (yellow), short leg | load return | about 2 to 3 V | 5.5 mA | n/a | light 4 dark: loss of the computer not shown | off | 0.05 (30) | block_part.html | 5 / 16 |
| H-282 | Lamp plug, light 5 pin (after 220 ohm in the hut) | Light 5 (yellow, self-flashing), long leg | power | 5 V, always on | 23 mA at most | n/a | light 5 dark: a stopped hut is not shown | flashing | 0.08 (28) ribbon, 0.05 (30) mast | D-729; block_part.html | 5 / 16 |
| H-283 | Light 5, short leg | 0 V of the hut (shared conductor with P) | ground | 0 V | 23 mA at most | n/a | light 5 dark | n/a | 0.05 (30) mast, 0.08 (28) ribbon | block_part.html | 5 / 16 |
| H-284 | BD20, terminal 4 (V+) | Light 1 (red), long leg | power | 5 V | 6.3 mA | n/a | light 1 dark | live | 0.08 (28) pair, 0.05 (30) mast | block_part.html; length not recorded | 5 / 16 |
| H-285 | Light 1, short leg, 470 ohm | BD20, terminal 3 (relay output) | load return | 0 V when occupied | 6.3 mA of 150 | n/a | light 1 dark while occupied | dark | 0.05 (30) mast, 0.08 (28) pair | S-BD; block_part.html. A drawing puts the resistor on this leg | 5 / 16 |
| H-286 | Second block, Mega pin for its light 2 (not assigned) | Driver no. 2, the free output | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | light 2 of the second fixture dark | floating: off | not drawn | block_part.html footer; F H13. Lights 4 share one output | only huts with two blocks |
| H-287 | Second block, Mega pin for its light 3 (not assigned) | Driver no. 3, one free output | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | light 3 of the second fixture dark | floating: off | not drawn | block_part.html footer; F H13. Lights 4 share one output | only huts with two blocks |

### N. Street lamps and clock

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-288 | Mega A3 (or D22 to D24): not decided | Driver no. 3, input for street lamp 1 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | lamp 1 stays dark | floating: lamp off | not drawn | B 2 against F H14: gap 2 | 2 / 16 |
| H-289 | Driver no. 3, output 1 | Street lamp 1, minus | load return | UNVERIFIED | UNVERIFIED (20 mA each assumed in B) | n/a | lamp 1 stays dark | off | not recorded; in the trench | hut_part.html. No plug: gap 5 | 2 / 16 |
| H-290 | Mega A4 (or D22 to D24): not decided | Driver no. 3, input for street lamp 2 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | lamp 2 stays dark | floating: lamp off | not drawn | B 2 against F H14: gap 2 | 2 / 16 |
| H-291 | Driver no. 3, output 2 | Street lamp 2, minus | load return | UNVERIFIED | UNVERIFIED (20 mA each assumed in B) | n/a | lamp 2 stays dark | off | not recorded; in the trench | hut_part.html. No plug: gap 5 | 2 / 16 |
| H-292 | Mega A5 (or D22 to D24): not decided | Driver no. 3, input for street lamp 3 | logic | 5 V | as D37 | out: 4.2 V or more, 0.9 V or less; in: 2.5 V or more, 0.6 V or less, pull-down inside | lamp 3 stays dark | floating: lamp off | not drawn | B 2 against F H14: gap 2 | 2 / 16 |
| H-293 | Driver no. 3, output 3 | Street lamp 3, minus | load return | UNVERIFIED | UNVERIFIED (20 mA each assumed in B) | n/a | lamp 3 stays dark | off | not recorded; in the trench | hut_part.html. No plug: gap 5 | 2 / 16 |
| H-294 | 5 V rail, not decided | Street lamp 1, plus | power | UNVERIFIED | UNVERIFIED | n/a | lamp 1 dark | UNVERIFIED | not recorded | No file names the lamp, rail, fuse or plug | 2 / 16 |
| H-295 | 5 V rail, not decided | Street lamp 2, plus | power | UNVERIFIED | UNVERIFIED | n/a | lamp 2 dark | UNVERIFIED | not recorded | No file names the lamp, rail, fuse or plug | 2 / 16 |
| H-296 | 5 V rail, not decided | Street lamp 3, plus | power | UNVERIFIED | UNVERIFIED | n/a | lamp 3 dark | UNVERIFIED | not recorded | No file names the lamp, rail, fuse or plug | 2 / 16 |
| H-297 | Driver no. 3, pin 9 GND | 0 V of the hut | ground | 0 V | UNVERIFIED | n/a | lamps dark | n/a | not drawn | S-TBD | 2 / 16 |
| H-298 | Logic 5 V | DS3231 module, Vin | power | 5 V (2.3 to 5.5) | 0.65 mA | n/a | clock lost: lamps off | live | board, size not recorded | S-DS; S-AF | 1 ordered / 16 |
| H-299 | DS3231 module, GND | Logic 0 V | ground | 0 V | 0.65 mA | n/a | clock lost | n/a | board, size not recorded | S-DS | 1 ordered / 16 |
| H-300 | DS3231 module, SDA | Mega D20 | data | 5 V, I2C | 1 mA (two 10 kohm pull-ups) | out: 0.4 V or less at 3 mA; in: 3.5 V or more, 1.5 V or less; in: 3.0 V or more, 1.5 V or less | clock not read: lamps off | high by pull-ups | board, size not recorded | S-AF: 10 kohm to Vin; S-DS | 1 ordered / 16 |
| H-301 | Mega D21 | DS3231 module, SCL | data | 5 V, I2C | 1 mA | as SDA | clock not read: lamps off | high by pull-ups | board, size not recorded | S-AF; S-DS | 1 ordered / 16 |
| H-302 | Coin cell CR1220 | DS3231 module, battery holder | power | 3 V | 3.5 uA | n/a | time lost at every switch-off | n/a | holder on the module | S-AF: cell not included. On no list | 1 ordered / 16 |

### O. Node number, shield and program port

| Id | From | To | Kind | Voltage | Worst current | Level at both ends | A broken wire does | At reset | Wire, mm2 (AWG) | Source | Phase 1 / full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-303 | Mega A8, internal pull-up | Strap 1 to 0 V | logic | 5 V | 0.25 mA (20 to 50 kohm) | in: 3.0 V or more, 1.5 V or less | reads another number: checked against the memory at start | input, pull-up off until the program runs | board, size not recorded | O 6.3 | 2 / 16 |
| H-304 | Mega A9, internal pull-up | Strap 2 to 0 V | logic | 5 V | 0.25 mA (20 to 50 kohm) | in: 3.0 V or more, 1.5 V or less | reads another number: checked against the memory at start | input, pull-up off until the program runs | board, size not recorded | O 6.3 | 2 / 16 |
| H-305 | Mega A10, internal pull-up | Strap 3 to 0 V | logic | 5 V | 0.25 mA (20 to 50 kohm) | in: 3.0 V or more, 1.5 V or less | reads another number: checked against the memory at start | input, pull-up off until the program runs | board, size not recorded | O 6.3 | 2 / 16 |
| H-306 | Mega A11, internal pull-up | Strap 4 to 0 V | logic | 5 V | 0.25 mA (20 to 50 kohm) | in: 3.0 V or more, 1.5 V or less | reads another number: checked against the memory at start | input, pull-up off until the program runs | board, size not recorded | O 6.3 | 2 / 16 |
| H-307 | Mega A13, internal pull-up | Strap 5 to 0 V (proposed) | logic | 5 V | 0.25 mA | in: 3.0 V or more, 1.5 V or less | as strap 1 | input | board, size not recorded | D-746; L 7.1. Not in the oval table | 2 / 16 |
| H-308 | Shield KS0006, jumper between VCC and 5 V | Removed | open link | none | none | n/a | if fitted: digital V pins live at 5 V | n/a | jumper cap | O 6.3; S-KS6 | 2 / 16 |
| H-309 | Shield KS0006, blue terminal | Empty | open link | none | none | n/a | none | n/a | none | O item 26 | 2 / 16 |
| H-310 | Bench computer, USB | Mega USB-B, only with the 5V LINK pulled and 12 V off | data | 5 V | 0.5 A fuse on the Mega | n/a | bench only | bootloader | USB lead | O 6.3, D-439 | bench only |
| H-311 | Fuse programmer, pin 1 (order from memory) | Mega ISP header, D50, data out | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |
| H-312 | Fuse programmer, pin 2 (order from memory) | Mega ISP header, 5 V | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |
| H-313 | Fuse programmer, pin 3 (order from memory) | Mega ISP header, D52, clock | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |
| H-314 | Fuse programmer, pin 4 (order from memory) | Mega ISP header, D51, data in | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |
| H-315 | Fuse programmer, pin 5 (order from memory) | Mega ISP header, reset | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |
| H-316 | Fuse programmer, pin 6 (order from memory) | Mega ISP header, 0 V | data | 5 V | UNVERIFIED | n/a | fuse not written: no 4.3 V low-voltage reset | n/a | bench lead | O 4.3; D-633. Before the MCP2515 is fitted | bench only |

### Pins left open

- Mega: VIN, barrel jack, AREF, 3.3 V and RESET headers; the pins marked free in table 1a.
- MCP2515: 3 (clock out), 4, 5, 6 (request inputs, 100 kohm pull-up inside), 10 and 11 (buffer flags). No file says so; taken from the sheet.
- ISO1042: 4, 6, 7 and 14 have no connection inside. R1SX: pin 8 the same. 6N137: pins 1 and 4 the same.
- CD74HC123E: outputs 4, 5 and 12. TL7705ACP: the second reset output.
- DS3231 module: 32K, SQW, RST. PN532: its SPI pads; both mode switches must be OFF for serial (the factory setting, to be checked on each board).
- Drivers: one output of no. 2 with one block; five of no. 3. K-SV pole 2: one contact.

## Gaps

Not judged here. The number is used in the tables above.

1. **Street lamps.** No file gives the lamp type, voltage, current, rail, fuse or plug. The third driver chip is on no parts list. The hut drawing shows four lamps, the text three. They have no connection that can be checked (rows between H-288 and H-296).
2. **Street lamp pins: two files disagree.** oval-B-node.md gives A3 to A5. The first connection check offers D22 to D24. The lift design has since put the K-SV check on D22, so three lamps no longer fit on D22 to D24.
3. **Pin totals differ.** 54 (oval), 56 (first check, one block), 58 (lift design, one block), "58 at most" (hut2_part.html, two blocks). Adding every proposal together gives 60 for a hut with two blocks. The report's hut page does not count the fifth strap or the D22 check.
4. **K-SV second pole.** Only the lift design has it. No file says which contact, what is on its other side, or where the pull-up is. The oval table calls D22 spare.
5. **Wires without a plug or a pin.** Street lamps (4 or more wires). Tag reader cable screen (4-pin plug, all pins used). Light 1 pair, straight to the BD20 screws, length not recorded. Reader end of the reader cable: plug or solder not chosen. The hut drawing shows 15 plugs, 16 are needed.
6. **Keep-alive timer, from the sheet read now.** (a) The timer can start one pulse when its reset pin rises while the trigger input is high, so the end of a low-voltage reset can close K-KA once. (b) D7 has no pull-down on any list and floats while the Mega is in reset. (c) The unused second half must have its inputs tied; no file does so. (d) Width is 0.45 x Rx x Cx; no value is chosen.
7. **Voltage monitor, from the sheet read now.** (a) It trips at 4.5 to 4.6 V at 25 C; the oval says 4.46 to 4.64 V. (b) The Mega's own low-voltage reset lies at 4.1 to 4.5 V, so the two limits touch at 4.5 V. (c) Its outputs are undefined below about 2 V. (d) It needs capacitors on two pins that are on no parts list, and the use of its RESIN pin is not recorded.
8. **Small parts do not add up.** 10 kohm: 12 listed, 13 needed with the MCP2515 reset. The reset capacitor of the MCP2515 is not listed. 0.1 uF: 8 listed, and no file says where they go. Gates of the four light beam transistors and of K-KA have no pull-down listed. No external pull-up is listed for D34 to D36, so a cut receiver wire leaves a floating input unless the program turns on the pull-up inside.
9. **12 V feed: five versions.** 5 supplies for 10 boxes on 16 AWG to 20 m (row P20). 18 AWG to 3 m (oval). 18 AWG to 12 m (lift design). 16 AWG to 27 m (hut2_part.html). 18 AWG to 17 m (first check). Full size needs 8 supplies for 16 huts, 9 with the hatch boxes.
10. **DCC taps: two designs.** Oval: resistors and a fuse at each hut, under 0.5 m, a fuse in both taps. Lift design: tap 1 parts in the cupboard, 4 to 12 m of wire, no fuse on tap 2. Older files: one 1 kohm 1 W resistor at the hut.
11. **Relay sockets.** The oval list still has screw sockets (P2RF). Omron's catalogue says sockets are not made for these relays, as D-735 found. The highest coil voltage is 110 % in the old catalogue and 170 % in the newer one.
12. **K-RT driver.** Table 6.4 of the oval has a 2N7000 for wire B and a coil MOSFET three lines lower. The second is right by its own sum.
13. **Light beam plug.** 6 pins in the oval, 8 wires counted here (rows between H-117 and H-140). The lift design already uses an 8-pin plug.
14. **Light values.** LED size 3 mm (parts list) or 5 mm (D-719). Resistor 330 and 180 ohm, or 470 ohm. Current 15 mA or 4 to 6 mA. Lamp fuse 0.5 A or 0.25 A. The inventory on main still has three white and two red block lights and no light P.
15. **Block light cable.** Light P and light 5 share one 0 V wire in block_part.html, so one break puts out both warning lights.
16. **Block light data.** Lights 3 and 4 need messages from the main computer. No message, address or program exists for them.
17. **Second block on one hut.** The two extra Mega pins, the driver outputs and the plug pins are not assigned.
18. **Block detectors: counts and wires.** In hand 3 (oval) or 4 (purchase list, lift design); 6 "owned or ordered" (full-size draft). Cable 4 wires to 1.1 m (oval), 3 wires to 2 m (row D8), 0.5 m (lift design). Feeder 20 AWG (row P15) or 14 to 16 AWG (first check). The maker gives no hole size, board size or release time. Terminal 4 has to take two wires.
19. **Detector self-test pins.** D11 and D12 (oval) or D4 and D5 (oval-B-node.md, the review pin map).
20. **Tag readers.** Cable to 2 m (row D9) or 1 m (D-724). Number 24, 35 or 16 (D-741). At A, B and D the reader is on "the lift's own controller" (D-741) or on a zone node (D-746). Up to 3 for each hut (oval) or 2 (RFID page).
21. **Clock.** Two files say the ordered type is not recorded; the purchase record says DS3231, product 3013. Its coin cell is not included and is on no list. One is ordered, 16 huts need one. No way to set it in place is recorded.
22. **Accessory 5 V rail.** 1.502 A of 1.5 A before light P, a second block and the street lamps. The servo current in that sum (1.00 A) is a guess, and a 1.1 A fuse holds only 0.91 A at 40 C (MF-R110).
23. **Contact feed fuse.** The 1.2 ohm limit is met by the MF-R050 with 1.17 ohm after a trip. That is a margin of 0.03 ohm.
24. **Servo.** The AD002 sheet cannot be found: the maker's page shows another product. Voltage range, currents and signal level are open. The oval draws the servo under the table; D-730 puts it on top. The order of K-SV and its fuse is not decided. The signal wire is yellow on one page and orange on another.
25. **Position switches.** Maker, force and contact material of the 16 in hand are not known.
26. **CAN.** Bus timing sample point 75 % (oval) or 87.5 % (oval-B-node.md). Preload 270 or 250 ohm. The RJ45 socket on the order list does not fit the board. The isolated supply is 500 V AC, functional grade, beside a transceiver rated 5000 V.
27. **Controller.** The files do not say which GND pin or which shield header each wire uses, or whether the 5V pin can be reached with the shield on.
28. **No hut program exists.** The Mega program on main is for hut 0. It uses D5, D17, D20, D21, D24 and D31 to D33 for other jobs. The inventory on main still describes huts with PCA9685 boards, RS-485 on Serial1 and DCC on D2, where the hut now has the CAN interrupt.

## Not covered

The lifts, hatches, zone nodes, barrier arms, hut 0, track supplies, the command station and the CAN adapter at the main computer belong to other parts of the check.

## Fable check

Written 08:51 UTC 2026-12-25 (01:51 Vancouver, UTC-7). On paper only: nothing was powered, bought, measured or connected. One verdict for each row id of tables 1, 1a and 2. NOT POSSIBLE means: cannot be built as the row is written.

**In short**

- 446 rows checked: 315 OK, 77 CHANGE, 5 NOT POSSIBLE, 49 UNVERIFIED.
- The hut works on paper once the changes are made. No change needs a different controller, and no part in hand or on order was found wrong.
- The pin table is right: all 70 rows agree with the ATmega2560 pin map (from memory of the maker's sheet, not opened again). No pin has two uses in the newest plan, except D22, which two proposals claim.
- Two changes carry a safety function: the keep-alive pulse pin D7 needs a pull-down, and the three light beam inputs need pull-ups.
- The check of the servo relay over its second pole does not prove anything. Read the servo supply instead.

| Table | Rows | OK | CHANGE | NOT POSSIBLE | UNVERIFIED |
|---|---|---|---|---|---|
| Table 1, parts | 60 | 26 | 18 | 1 | 15 |
| Table 1a, pins | 70 | 56 | 14 | 0 | 0 |
| Table 2, connections | 316 | 233 | 45 | 4 | 34 |
| All | 446 | 315 | 77 | 5 | 49 |

### Maker's sheets opened in this check

- Opened and read as text: TI CD74HC123 (pinout, truth table, 0.45 x Rx x Cx, unused inputs, 500 ns edge limit); TI TL7705A (pins, 4.5 / 4.55 / 4.6 V, 15 mV, open-collector outputs, outputs undefined below about 2 V, 1.3 ms at 0.1 uF); Bourns MF-R (hold, trip, resistance and the temperature table for the 0.25, 0.5, 0.75 and 1.1 A types); onsemi 2N7000, through the fetch tool's summary of the sheet (5.3 ohm at 4.5 V and 75 mA, 0.8 to 3 V threshold, 200 mA); Omron G2R (coil 106 mA and 47 ohm, 70 % pull-in, 170 % maximum, 100 mA and 10 mA minimum loads, no sockets for PCB types, hole grid); Murata OKI-78SR (input filter advice); Vishay TSSP40 series (pins, 2.0 to 5.5 V, 0.45 mA); Vishay 6N137 (5 to 15 mA, 330 ohm to 4 kohm, 0.1 uF bypass); NCE BD-20 manual and NMRA S-9.7.1.1 (text copies fetched earlier in this session).
- All values the list takes from these sheets agree with them. The resistance of 0.27 ohm for the 1.1 A fuse and 1.17 ohm for the 0.5 A fuse are right.
- Not opened here, taken from the part files or from memory: ATmega2560, MCP2515, ISO1042, R1SX, TBD62083APG, GST40A12, DS3231 and its module, PN532 board, IRLZ44N, TSAL6200, TSR 2, both Keyestudio boards. Not found at all: servo AD002, position switches, tap fuse, plugs, LEDs.

### Findings, worst first

1. **D7 floats into the keep-alive timer (safety).** While the controller is in reset or being programmed, D7 is an open input wired to a CMOS trigger pin. Noise can retrigger the timer, so K-KA can stay in although the program is stopped, and light P then says the program runs. Servo, frog and lights stay off by their own pull-downs, so nothing moves. Fix: 10 kohm from D7 to 0 V. The same resistor closes gap 6 (a): with the trigger low, the end of a low-voltage reset starts no pulse (truth table, sheet opened). Rows Pin 7, H-039.
2. **The K-SV check on D22 proves nothing (safety).** The G2R-2 has no force-guided contacts: pole 2 can open while pole 1 is welded. The check current is under 0.1 mA, far below the 10 mA the contact needs to stay clean. Fix: read the servo supply itself, behind K-SV and its fuse, as D29 reads the accessory rail. Row H-070.
3. **Light beam inputs have no pull-up (safety).** A cut receiver wire leaves D34 to D36 floating, and a floating input may read low, which means clear. Fix: 10 kohm to 5 V at each input. Rows Pin 34 to Pin 36, H-130, H-135, H-140.
4. **Thin lamp wire behind 0.5 A fuses.** The lamp feed and the pair of light 1 (from the BD20 screw) run on 28 and 30 AWG behind fuses that trip only at 1.0 A. Fix: 0.25 A for the lamps, and the 470 ohm of light 1 at the BD20 end. Rows H-205, H-284.
5. **Coil drivers at the edge.** A 2N7000 at its limit leaves about 4.15 V on K-KA or K-SV with the logic rail at 4.8 V. A hot coil can need about 4.3 V to pull in again (computed here; copper rises 0.4 % per kelvin). The fault is on the safe side: the hut stays dark. Fix: the low-resistance MOSFET for all four coils. The frog coils (4.28 V worst case) need a bench test with a hot relay. Rows H-052, H-062, H-091, H-095.
6. **CAN supply may run high.** By the maker's envelope the isolated 5 V can reach 5.75 V at the planned preload; the transceiver is specified to 5.5 V, with 6 V as its absolute limit. Measure before the chip is fitted, or regulate. Rows H-P07, H-186, H-191.
7. **No capacitor at the 12 V input.** Three switching regulators hang on up to 43 m of wire. The maker asks for 10 to 22 uF at the input in that case. Rows H-010 to H-012.
8. **Accessory rail read-back can float.** With the contact plug out or its fuse open, nothing pulls the dead rail low. Fix: a bleeder. Row H-058.
9. **Servo unknown.** Stall current, voltage range and signal level of the AD002 are not published. The rail sum, the 1.1 A fuse (0.91 A at 40 C) and the choice of regulator all hang on a bench reading. Rows H-P35, H-055, H-065 to H-069.
10. **No proof that K-RT pulled in.** If its coil circuit fails at the siding position, the frog is fed with the main polarity. A wheel then shorts the district and the track power trips: a stop, not a derailment. Not a wiring fault, but no row covers it. Rows H-095, H-096.
11. **Does not fit as written.** Light beam plug: 8 wires, 6 pins. Reader cable screen: no pin. One 100 x 160 mm board in a hut 48 mm wide. Relays: no sockets, and a pin grid the perfboard lacks. Rows H-119, H-161, H-167, H-173, H-P54, H-P16 to H-P18.
12. **Small parts lists are short.** Capacitors for the voltage monitor and the MCP2515 reset, 0.1 uF count, 10 kohm count, a fourth 18-pin socket, the third driver chip, the coin cell, a street lamp plug. Rows H-P43, H-P50, H-P55 to H-P58.
13. **Still open by lack of data.** Street lamps (nothing defined), tap fuse (sheet not read), position switches (maker unknown), reader boards (may be copies), BD20 hole size and test frequency, light 5 LED behind a resistor and a relay contact.

### Rows missing from the list

- Input capacitor at each OKI regulator (10 to 22 uF, 25 V or more), or one bulk capacitor behind the input diode.
- 0.1 uF bypass at each chip: both 6N137 (pins 8 to 5, the maker demands it), MCP2515, ISO1042 on both sides, timer, voltage monitor.
- Pull-down on D7; pull-downs on the gates of D10 and D25 to D27; pull-ups on D34 to D36; bleeder on the accessory rail.
- Servo supply read-back in place of the K-SV pole 2 row.
- Servo extension lead and its plug, if the hut does not stand at the tie bar (D-730).
- Street lamp plug, supply, fuse and wires; the fourth lamp of the drawing.
- Timer pins 6 and 7 (the unused half's timing pins) in the list of pins left open.
- A 0 V conductor of its own for light 5.

### Verdict for each row

Every id of the three tables is in exactly one line below.

**Table 1, parts**

- OK: H-P01, H-P03 to H-P06, H-P10, H-P13, H-P15, H-P21, H-P22, H-P24, H-P25, H-P28, H-P30 to H-P32, H-P34, H-P37, H-P38, H-P41, H-P42, H-P44 to H-P46, H-P51, H-P52.
- NOT POSSIBLE: H-P54. One board of 100 x 160 mm does not fit a hut 48 mm wide and 97 mm tall on two storeys. Use the two smaller boards of the hut drawing and size them from it.
- CHANGE: H-P07, H-P08. On paper the 270 ohm preload does not hold VCC2 inside 4.5 to 5.5 V: the maker's envelope allows +15 % at 10 % load, so 5.75 V at about 22 mA, more with the input at 5.2 V. Measure first, or use a heavier preload or a regulated isolated supply.
- CHANGE: H-P11. Right type (sheet opened). Needs: Rx and Cx chosen (220 kohm and 1 uF give 99 ms), 10 kohm pull-down on the trigger input, the unused half tied, a reset pull-up of 2.2 to 4.7 kohm.
- CHANGE: H-P12. Right type (sheet opened, pin 5 is the active-low output). Needs 0.1 uF on REF, 0.1 uF on CT (1.3 ms) and on VCC, RESIN tied to 5 V: none is on a parts list.
- CHANGE: H-P14. Not chosen. The IRLZ44N meets the need (0.025 ohm at 5 V gate, threshold 1 to 2 V) but is a large TO-220. Buy 4 per hut, not 2: see H-052.
- CHANGE: H-P16. Electrically right (sheet opened: 16 A, 106 mA coil, 100 mA at 5 V minimum load). No socket exists for PCB types, and the pins sit on a 20 / 5 / 5 by 7.5 mm grid with 1.3 mm holes, which a 2.54 mm perfboard does not have: drill, or solder the 18 AWG wires to the pins.
- CHANGE: H-P17. Electrically right (5 A, 10 mA at 5 V minimum load). Same board fit as H-P16.
- CHANGE: H-P18. Electrically right for the servo. Same board fit as H-P16. Its second pole cannot prove the first: see H-070.
- CHANGE: H-P19. Right type. The maker's sheet (opened) asks for 10 to 22 uF low-ESR at the input when the source is long wiring; the hut is fed over 17 to 43 m. Add one per regulator, 25 V or more. Current against temperature not read as numbers.
- CHANGE: H-P27. Good for two readers (0.36 A). With three (0.543 A) it holds 0.61 A at 40 C and 0.54 A at 50 C: no margin. Use 0.9 A hold if a hut gets three, and check the wire again.
- CHANGE: H-P29. Use 0.25 A hold: the 0.5 A type trips at 1.0 A, above what the 30 AWG mast wire may carry. Load is about 0.1 A.
- CHANGE: H-P43. Not on the hut parts list. Add it, with a fourth 18-pin socket.
- CHANGE: H-P49. Right type. One is ordered; Phase 1 has two huts. No way to set it in place.
- CHANGE: H-P50. On no list. Needed, or the time is lost at every switch-off.
- CHANGE: H-P55. 18-pin sockets: 3 are needed (MCP2515 and two drivers), 4 with the street lamp driver; the row says 2 or 3.
- CHANGE: H-P56. Count: 10 kohm 13 without the changes here, up to 22 with them (D7, four beam gates, K-KA gate, three receiver pull-ups, MCP2515 reset); add 2.2 to 4.7 kohm for the timer reset and a bleeder for the accessory rail.
- CHANGE: H-P57. 0.1 uF: 8 listed, at least 11 needed (two 6N137, MCP2515, ISO1042 twice, timer, monitor three times, MCP2515 reset, spare). Add three input capacitors of 10 to 22 uF and Cx.
- CHANGE: H-P58. Light beam plug needs 8 pins, not 6. A street lamp plug and a pin for each reader cable screen are missing. No part numbers. Wire ranges: 24 AWG is the thickest a 2.0 mm crimp takes (from memory); 3.81 mm plugs take 18 AWG, 5.08 mm plugs 14 AWG (from memory).
- UNVERIFIED: H-P02. Shield: header positions exist only as a picture; reach of the 5V pin and the ISP header with the shield on, and the stack depth (about 40 of 44 mm), are not shown.
- UNVERIFIED: H-P09. RJ45 breakout not chosen; pin pitch and shell pins not read.
- UNVERIFIED: H-P20. Needed only if the measured servo stall is above about 0.9 A. Sheet by an earlier fetch, not opened here.
- UNVERIFIED: H-P23. Current rating of the barrel adapter and of the supply's own P1J plug is not published; 2.68 A flows.
- UNVERIFIED: H-P26. Holds 0.91 A at 40 C and 0.85 A at 50 C (sheet opened); the servo stall of 1.00 A is a guess.
- UNVERIFIED: H-P33. Fuse type not chosen and its sheet not read (the maker's site refused): 250 V, 674 ohm or less hot, 2 s or less at the fault current.
- UNVERIFIED: H-P35. No maker's sheet: voltage range, stall current and signal level unknown.
- UNVERIFIED: H-P36. Maker unknown: contact material and resistance not known. The 0.2 ohm gate of the bench step decides.
- UNVERIFIED: H-P39. Electrically right (manual opened: 5 to 12 V, logic 0.7 V at 0.5 mA, 10 mA and 150 mA limits, 8 mA at one turn). Hole and board size are not published: fit of a 16 or 14 AWG feeder plus four turns is not proven.
- UNVERIFIED: H-P40. Ordered boards may be copies: signal levels and current not proven. By part file, not opened here.
- UNVERIFIED: H-P47. Type not chosen. A self-flashing LED behind 220 ohm from 5 V may not start, and its current is near the 10 mA minimum of the K-KA contact.
- UNVERIFIED: H-P48. No lamp type, voltage, current, rail, fuse or plug in any file; three lamps in the text, four in the drawing.
- UNVERIFIED: H-P53. Not designed.
- UNVERIFIED: H-P59. Stack depth, grip on the plugs in the slot and the place of the BD20 boards are not proven.
- UNVERIFIED: H-P60. Belongs to another area of this check; not judged here.

**Table 1a, pins**

- OK: Pin 0 to Pin 6, Pin 8, Pin 9, Pin 11 to Pin 21, Pin 23, Pin 24, Pin 28, Pin 30 to Pin 33, Pin 37 to Pin 56, Pin 60 to Pin 66, Pin 68, Pin 69.
- CHANGE: Pin 7. Add 10 kohm to 0 V. In reset the pin floats into a CMOS trigger input: noise can retrigger the timer and hold K-KA in while the controller is stopped. With the pull-down the end of a low-voltage reset can no longer start a pulse either.
- CHANGE: Pin 10, Pin 25 to Pin 27. Add 10 kohm from gate to 0 V (four gates). Harmless as drawn (a steady light reads as blocked) but the gate floats in reset.
- CHANGE: Pin 22. Two proposals on one pin (K-SV check; street lamps D22 to D24). Keep D22 for the servo supply check, read behind the fuse: see H-070.
- CHANGE: Pin 29. The dead rail is pulled low only through the point switches. With the contact plug out or its fuse open the pin floats. Add a bleeder of about 4.7 kohm from the accessory rail to 0 V.
- CHANGE: Pin 34 to Pin 36. Add 10 kohm to logic 5 V at each input. A cut receiver wire otherwise floats and may read clear, the unsafe side.
- CHANGE: Pin 57 to Pin 59. Decide: street lamps on A3 to A5. D22 to D24 no longer hold three lamps.
- CHANGE: Pin 67. Adopt the fifth strap: four give 15 numbers, the plan has 19 to 20 boxes. Add it to the pin table.

**Table 2, connections**

- OK: H-001 to H-003, H-007 to H-009, H-013 to H-038, H-040, H-051, H-053, H-054, H-057, H-061, H-063, H-064, H-071, H-072, H-077 to H-084, H-086, H-090, H-092 to H-094, H-096 to H-100, H-102 to H-108, H-110 to H-118, H-120 to H-127, H-129, H-131, H-132, H-134, H-136, H-137, H-139, H-142 to H-146, H-149 to H-152, H-155 to H-157, H-160, H-162, H-163, H-166, H-168, H-169, H-172, H-174 to H-180, H-182 to H-185, H-187 to H-190, H-192 to H-204, H-206 to H-281, H-285, H-297 to H-301, H-303 to H-306, H-308 to H-316.
- NOT POSSIBLE: H-119. The 6-pin plug has no pin for this wire: 8 wires are needed. Use a 2 x 4 header.
- NOT POSSIBLE: H-161, H-167, H-173. The 4-pin plug has no pin for the screen. Use a 5-pin plug or a solder tag at the hut end.
- CHANGE: H-006. Wire size not recorded. Up to the supply's 3.5 A limit can flow ahead of the fuses: 1.31 mm2 (16 AWG) or thicker.
- CHANGE: H-010 to H-012. Add 10 to 22 uF low-ESR, 25 V or more, at this input (maker's note on long supply wiring).
- CHANGE: H-039. Add 10 kohm to 0 V. In reset the pin floats into a CMOS trigger input: noise can retrigger the timer and hold K-KA in while the controller is stopped. With the pull-down the end of a low-voltage reset can no longer start a pulse either.
- CHANGE: H-041, H-042. Pull-up to 2.2 to 4.7 kohm: with 10 kohm the rise at the timer input is close to the maker's 500 ns limit. Pin 5 is confirmed as the active-low output.
- CHANGE: H-043, H-044. Needed by the maker's sheet; add the capacitor to the parts list.
- CHANGE: H-045. Tie to logic 5 V; do not leave open.
- CHANGE: H-046, H-047. Values not chosen. 220 kohm and 1 uF (film or ceramic, 10 %) give 99 ms by the maker's formula; Rx must be 5 kohm or more.
- CHANGE: H-048 to H-050. Tie each to 0 V: the maker demands it for an unused half.
- CHANGE: H-052, H-062. A 2N7000 at its limit (5.3 ohm, more when warm) leaves about 4.15 V at the coil with the rail at 4.8 V; a hot coil can need about 4.3 V to pull in again (computed here: 3.5 V plus 0.4 % per kelvin over 60 K). Use the low-resistance coil MOSFET here too.
- CHANGE: H-058. The dead rail is pulled low only through the point switches. With the contact plug out or its fuse open the pin floats. Add a bleeder of about 4.7 kohm from the accessory rail to 0 V.
- CHANGE: H-070. The G2R-2 is not a force-guided relay, so pole 2 does not prove pole 1; the check current is far below the contact's 10 mA minimum; no pull-up is recorded. Read the servo supply itself behind K-SV and the fuse, through 10 kohm with a bleeder, as D29 does.
- CHANGE: H-085, H-087 to H-089. Solder the 18 AWG wire to the relay pins or to a terminal block beside them; no board track in this path; keep 5 mm to other nets.
- CHANGE: H-128, H-133, H-138, H-141. Add 10 kohm from gate to 0 V (four gates). Harmless as drawn (a steady light reads as blocked) but the gate floats in reset.
- CHANGE: H-130, H-135, H-140. Add 10 kohm to logic 5 V at each input. A cut receiver wire otherwise floats and may read clear, the unsafe side.
- CHANGE: H-148, H-154. 20 AWG of row P15 cannot serve a block of about 6 m. Use a detected wire of 16 AWG (14 AWG over about 8 m), after the hole of a detector in hand is measured.
- CHANGE: H-181. The 10 kohm and the capacitor are not on the board list. Add them.
- CHANGE: H-186, H-191. On paper the 270 ohm preload does not hold VCC2 inside 4.5 to 5.5 V: the maker's envelope allows +15 % at 10 % load, so 5.75 V at about 22 mA, more with the input at 5.2 V. Measure first, or use a heavier preload or a regulated isolated supply.
- CHANGE: H-205. Use 0.25 A hold: the 0.5 A type trips at 1.0 A, above what the 30 AWG mast wire may carry. Load is about 0.1 A.
- CHANGE: H-283. Give light 5 its own 0 V conductor, so one break cannot put out both warning lights.
- CHANGE: H-284. This pair of 28 and 30 AWG hangs behind the shared 0.5 A fuse (trips at 1.0 A). Put the 470 ohm at the BD20 screw, not at the light, or use a 0.25 A fuse for the BD20 feed.
- CHANGE: H-286, H-287. Pins, driver outputs and plug pins are not assigned. A2 and one of A6, A7 are free.
- CHANGE: H-288, H-290, H-292. Decide: street lamps on A3 to A5. D22 to D24 no longer hold three lamps.
- CHANGE: H-302. On no list. Needed, or the time is lost at every switch-off.
- CHANGE: H-307. Adopt the fifth strap: four give 15 numbers, the plan has 19 to 20 boxes. Add it to the pin table.
- UNVERIFIED: H-004, H-005. Current rating of the barrel adapter and of the supply's own P1J plug is not published; 2.68 A flows.
- UNVERIFIED: H-055, H-056, H-065. The rail sum rests on a guessed servo stall of 1.00 A. With 470 ohm lights the sum is about 1.37 A of 1.5 A, before street lamps.
- UNVERIFIED: H-059, H-060, H-282. Type not chosen. A self-flashing LED behind 220 ohm from 5 V may not start, and its current is near the 10 mA minimum of the K-KA contact.
- UNVERIFIED: H-066. Order of relay and fuse not decided; fuse holds 0.91 A at 40 C against a guessed 1.00 A.
- UNVERIFIED: H-067, H-068. Servo voltage range and current not published; the 0.26 m lead must reach a plug under the hut floor.
- UNVERIFIED: H-069. Servo input level not published.
- UNVERIFIED: H-073 to H-076. Maker unknown: contact material and resistance not known. The 0.2 ohm gate of the bench step decides.
- UNVERIFIED: H-091, H-095. 4.28 V worst case against a pull-in of about 4.3 V for a hot coil. The bench step must test a hot relay at the lowest rail. No input proves K-RT has pulled in: if it fails, the frog is fed the wrong way and the district trips.
- UNVERIFIED: H-101, H-109. Fuse type not chosen and its sheet not read (the maker's site refused): 250 V, 674 ohm or less hot, 2 s or less at the fault current.
- UNVERIFIED: H-147, H-153. Frequency the detector needs is not published; four turns of 30 AWG beside the feeder are not proven to pass the hole.
- UNVERIFIED: H-158, H-159, H-164, H-165, H-170, H-171. Level at the reader's serial pins is taken from the maker's page for the original board; the ordered boards are not proven.
- UNVERIFIED: H-289, H-291, H-293 to H-296. No lamp type, voltage, current, rail, fuse or plug in any file; three lamps in the text, four in the drawing.

Notes on rows marked OK. H-P13: right for the beams; for the coils see H-052. H-155: judged for two readers; for three see H-P27. H-033, H-036: open is allowed by the maker, tying pin 7 to pin 8 is better. H-143, H-149: 5 V is the lowest value the detector's lamp output accepts. H-200 to H-203: the standard asks for these to be passed through, as listed. H-311 to H-316: the pin order agrees with the usual 6-pin layout (from memory). Signal light rows: which colour is on which pin must still be written down. Pin 11, Pin 12: use Timer1 only as a hardware toggle, because the Servo library also holds the Timer1 interrupt (from memory). Pin 17, Pin 24, Pin 31 to Pin 33: the program on main uses them for other jobs; a new hut program is needed.

### Not checked

- No program: timer use, interrupts and the Servo and DCC libraries are judged from memory of their usual behaviour, not from code.
- The ATmega2560 sheet and both Keyestudio boards were not opened again; the board's own current, its pull-ups on D20 and D21 and the reach of the 5V pin under the shield stand as the list has them.
- MCP2515, ISO1042, R1SX, TBD62083APG, GST40A12, DS3231, PN532, IRLZ44N, TSAL6200 and TSR 2: values taken from the part files, sheets not opened here.
- Heat inside the closed hut, and the regulator's current against temperature: no numbers read.
- Mechanical fit: stack depth, plugs in the slot, BD20 boards, masts, fixtures, servo link. Only the relay hole grid was read.
- Wire lengths: none is measured. The 12 V lengths (17, 27, 43 m) were recomputed from the 8 % rule and agree.
- Mains side beyond the three rows listed, the GFCI groups, the zone and hatch nodes, hut 0, the lifts and the track supplies: other areas.
- That the 12 V output floats from earth: taken from the part file, to be metered.
- Crimp and screw plug wire ranges: from memory, no maker's sheet readable.
