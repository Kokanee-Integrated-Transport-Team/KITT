# Control and data: every part and every wire

2026-12-25. Paper only: nothing was powered, bought or connected, no port was opened. This is a list, not a verdict. (E) = estimate in the source. UNVERIFIED = no source, or from memory as stated. Everything marked LIFT or STOP is a proposed design.

**54 parts, 403 rows of pins and wires,** 37 of them pins that are left open on purpose. A wire that is the same on several boards is one row with the count.

**Borders of this area.** The node side of the CAN sockets belongs to the hut check. Supplies behind the contactors, stop buttons, safety relays, brakes and the 24 V permission chains of the machines belong to the track power, stop and lift checks; here they appear only where they touch a Rev H socket. Barrier arms (D-758) had no design yet.

**Phase 1** = wellness room loop, lifts at A and B, two hatches, two turnouts in use. **Full** = all three phases.

## Sources

| Key | Source |
|---|---|
| PIF | `hardware/parts/raspberry-pi-5.toml` (project, sources named inside) |
| PIDOC | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html, power part, read 2026-12-25 |
| PSU | https://www.raspberrypi.com/products/27w-power-supply/, read 2026-12-25 |
| M2 | https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html, read |
| COOL | https://www.raspberrypi.com/products/active-cooler/, read |
| ISOL | https://www.adafruit.com/product/2107 (maker's page), read |
| SHC | https://www.deshide.com/product-details_SH-C30G.html (maker's page), read |
| A2167 | https://www.adafruit.com/product/2167 (maker's page), read |
| S3 | https://documentation.espressif.com/esp32-s3_datasheet_en.pdf, v2.2, text read: tables 2-1, 2-2, 2-14, 3-1, 3-5, 5-1, 5-4, 5-5, 5-6 |
| WS | https://www.waveshare.com/wiki/ESP32-S3-Zero, read |
| ISO | https://www.ti.com/lit/ds/symlink/iso7742.pdf, SLLSEP4K, text read |
| AHCT | https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf, SCLS264R, text read |
| LMR | https://www.ti.com/lit/ds/symlink/lmr51430.pdf, SLUSEF4A, text read |
| AO | https://www.aosmd.com/pdfs/datasheet/AO3400A.pdf, text read |
| BTT | https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-2209/, read |
| HC123 | TI SCHS142F (CD74HC123), text read |
| PN3 | reader maker's user guide, version 3, text read |
| MX | MAX1487-MAX491 sheet, by `hardware/parts/max485.toml` |
| HUB, RX | `hardware/parts/usb-hub-genesys-0610.toml`, `logitech-unifying-receiver.toml` |
| NET | Rev H `board.net` of PR #160 at a6d956c, listed net by net today: 55 nets; and `board.py`, `BOM_RevH_full.csv` |
| R160 | `review/pr160-review-2026-12-24.md` |
| FW | PR #189 at 681375a, `firmware/beer_elevator/main.py` |
| B1, B1P, B1R | PR #189, `firmware/bos1/main.py`, `BOS1_PROTOCOL.md`, `hardware/bos1/README.md` |
| AUD | `review/physical-audit-2026-12-22.md`, row number given |
| CHK | `review/full-size-connections-fable-2026-12-25.md` |
| SYS | `full-size-phase1-system.md`, section or row |
| OVAL | `test-oval-system.md`, section, item or U-number |
| LIFT | `lift-design/lift-and-hatch-design.md`, section or wire (the newest joined design; **proposed**, not approved) |
| L2 | `lift-design/part-2-machines.md` |
| STOP | `stop-design/emergency-stop-design.md` (proposed) |
| INV, SYSF, TB | `hardware/wiring/inventory.toml`, `hardware/wiring/kitt-system.toml`, `docs/pi-temp-bar.md` |
| D-n | `decisions.md` |
| H6 | the check of everything that was connected in the fault, not done |

## Table 1. Every piece of hardware

| Id | Part, exact type | Phase 1 | Full | Supply | Worst current | Logic level | Status | Datasheet |
|---|---|---|---|---|---|---|---|---|
| H01 | Main computer: Raspberry Pi 5, 16 GB | 1 | 1 | 5.1 V | 0.8 A typical bare board; 1.6 A more for USB and fan; total not summed (5 A supply) | 3.3 V header (unused), USB | chosen (D-401); no order recorded. The first one was lost in the fault of 2026-12-15 | PIF, PIDOC: read |
| H02 | Pi supply 27 W, 5.1 V 5.0 A, USB-C, fixed 1.2 m lead | 1 | 1 | 100 to 240 V AC | 25.5 W out | n/a | chosen; the old supply (type not recorded) only if it passes H6 | PSU: read. Current in amperes at 120 V, earth pin and marks not on the page |
| H03 | M.2 HAT+ | 1 | 1 | 5 V | up to 3 A to the drive | PCIe 2.0 x1 | chosen (D-401); no order recorded | M2: read. Takes sizes 2230 and 2242 only |
| H04 | NVMe drive 512 GB, BIWIN CE430T5D100-512G (reports as KingSpec NX) | 1 | 1 | 3.3 V, UNVERIFIED | UNVERIFIED | PCIe | in hand, not tested after the fault (H6) | no sheet found in the files; length UNVERIFIED (U-19) |
| H05 | microSD card, 32 GB or more, A2 | 1 | 1 | 3.3 V, UNVERIFIED | UNVERIFIED | n/a | to buy (fall-back) | not chosen |
| H06 | Active Cooler (or the fan of the old case) | 1 | 1 | 5 V | not published | PWM and tach | in hand, not tested after the fault; which fan it is: not recorded | COOL: read, gives no current |
| H07 | KITT LINK screen, reports as AVC VTF-6510 | 1 | 1, more places proposed | 120 V AC | label not read | HDMI | in hand, not tested after the fault; type of cord not recorded | no sheet |
| H08 | Cable micro-HDMI to HDMI | 1 | 1 | 5 V on one pin | small, UNVERIFIED | HDMI | to buy; length not decided | not chosen |
| H09 | USB isolator, Adafruit 2107 (chips ADuM4160 and ADuM5000) | 4 | 4, 5 with the order station on USB | 5 V from the Pi | 0.30 A in (derived), 0.10 A out | USB low or full speed, set by a switch | 4 ordered | ISOL page: read; it gives no isolation figure. Chip sheets: ADuM5000 2.5 kV by OVAL; ADuM4160 not read |
| H10 | Lead USB-A to Micro-B, 1 m | 4 | 4 or 5 | 5 V | 0.30 A | USB | 4 ordered | size and length on no page read |
| H11 | Lead USB-A to USB-C without the 5 V wire, 0.5 m | 2 (one for the bench) | 2 to 3 | none | signal | USB | to make, parts to buy | drawing only (OVAL item 17) |
| H12 | Cover and nylon standoffs for each isolator | 4 sets | 4 or 5 | n/a | n/a | n/a | to buy; the oval counted 3 | n/a |
| H13 | USB hub with its own supply | 1 | 1 | 5 V, UNVERIFIED | not chosen | USB 2.0 | not chosen. Two old hubs in hand (one 05e3:0610, 4 ports, supply unknown), not tested after the fault | HUB: chip not proven, no sheet for the hub |
| H14 | Keyboard with touchpad, wired | 1 | 1, near the pick-up place | 5 V | 0.10 A assumed | USB low speed | to buy (test track list); wired or not is open (PQ-118). Old wireless set and receiver in hand, not tested | RX: receiver 0.098 A; keyboard not chosen |
| H15 | CAN adapter DSD TECH SH-C30G | 1 | 1 | 5 V from isolator 2 | not published | USB full speed; CAN, isolated | chosen (D-400), not ordered | SHC: read. No figure for listen only, 120 ohm switch, isolation or current |
| H16 | RJ45 socket to screw terminals | 1 | 1 | bus | small | CAN | to buy | not chosen |
| H17 | CAN leads Cat5e with RJ45, unshielded | 6 | about 21 | bus | small | CAN | to buy | not chosen |
| H18 | CAN end plug 120 ohm 0.25 W | 1 | 1 | bus | 0.02 A | CAN | to make | n/a |
| H19 | USB to RS-485 adapter at the Pi | 1 | 1 | 5 V from isolator 3 | not chosen; limit 0.10 A | USB; RS-485 | not chosen | none |
| H20 | Station bus lead Cat5e, 3-pole screw plugs 3.5 mm | 4 leads | 6 to 7 or more | 5 V level | 0.04 A | RS-485 | not chosen | none |
| H21 | 120 ohm end resistor for the station bus | 2 | 2 | bus | 0.04 A | RS-485 | on no list | n/a |
| H22 | Isolated RS-485 with own isolated 5 V, on each machine card | 4 | 1 per machine | 5 V both sides | about 1 W for the isolated supply (E) | 5 V to Rev H, RS-485 to the bus | not chosen; MAX485 is a candidate and is not isolated | MX: read by the part file; isolated part: none |
| H23 | 24 V to 5 V converter on each machine card | 4 | 1 per machine | 24 V | not summed | 5 V | on no joined list (only in part 2 of the lift design); not chosen | none |
| H24 | Hut 0: Arduino Mega 2560 with sensor shield v1.3 | 1 | 1 | 9 V | 0.10 A | 5 V | in hand; pin test passed 2026-12-16; H6 applies. Shield maker not confirmed | ATmega2560 figures by AUD P-15; levels at 20 mA from memory |
| H25 | Supply for hut 0: 9 V, 1 A, floating | 1 | 1 | 120 V AC | 0.10 A used | n/a | to buy | not chosen |
| H26 | Lead USB-A to USB-B, 1 m (hut 0) | 1 | 1 | 5 V | near 0 | USB | to buy | not chosen |
| H27 | Track power lamps red, yellow, green with 220 ohm | 3 | 3 | 5 V | 0.015 A each | 5 V | in hand | lamp data not recorded |
| H28 | Temperature light bar: PCA9685 board at 0x43, 10 lamps | 1 | 1 | 5 V | 0.05 A (E) | 5 V I2C | planned; board, lamps and resistors not chosen | PCA9685 chip sheet read by the part file; board not chosen |
| H29 | 5 V supply for the light bar (psu_acc) | 1 | 1 | 120 V AC | 0.05 A used | n/a | not chosen | none |
| H30 | Rev H machine board | 4 (6 if two machines need a second one for inputs) | 14 to 18 for all six lift places (CHK B-48, from an older count); 2 more for hatch motors | 24 V | 1.8 A; fuse 3 A | 3.3 V inside, 5 V to lamps and J5 | 10 ordered (reported 2026-12-24) | board files read; not built or tested |
| H31 | Controller module Waveshare ESP32-S3-Zero (chip ESP32-S3FH4R2) | 4, and 1 in the order station | 1 per Rev H, 1 per order station | 3.7 to 6 V | 0.5 A asked for | 3.3 V, not 5 V tolerant | order station: in hand. For Rev H: not on either parts list of the board, number in hand not recorded | WS and S3 (v2.2): read. Schematic text only partly readable |
| H32 | Motor driver BigTreeTech TMC2209 V1.3 | 4 | 1 per Rev H | 12 to 28 V motor, 3.3 V logic | 2 A peak; cooling above 1.2 A | 3.3 V | chosen; number in hand and the V1.3 mark not confirmed | BTT: read. Chip sheet: not read, the maker's site did not answer in three tries |
| H33 | 5 V converter LMR51430XDDCR with L1 SRP6060FA-6R8M | 4, on Rev H | on Rev H | 4.5 to 36 V, 38 V limit | 3 A out | n/a | ordered with the board | LMR: read. Coil sheet not read |
| H34 | Data isolator ISO7742DWR | 4, on Rev H | on Rev H | 2.25 to 5.5 V each side | about 3 mA a side (typical), no maximum read | 3.3 V and 5 V | ordered with the board | ISO: read (Rev. K) |
| H35 | Buffer SN74AHCT125DR | 4, on Rev H | on Rev H | 4.5 to 5.5 V | 8 mA an output | in 3.3 V, out 5 V | ordered with the board | AHCT: read (Rev. R) |
| H36 | Switch transistor AO3400A | 4, on Rev H | on Rev H | 30 V | 5 mA used | 3.3 V gate | ordered with the board | AO: read |
| H37 | Diodes SS54, SS14, 1N4148WS | 4 each, on Rev H | on Rev H | 40 V; 40 V; 75 V | 5 A; 1 A; 0.15 A | n/a | ordered with the board | not read; ratings from the parts list |
| H38 | Fuse 3 A slow, Littelfuse 0452003.MRL | 4, on Rev H | on Rev H | 125 V (project note) | 3 A | n/a | ordered with the board | not read |
| H39 | Capacitor 470 uF 35 V, screw terminal MKDS 1,5/2-5,08, XH sockets, socket strips 1x9 and 1x8 | 1 set per board | 1 set per board | 35 V; terminal and plugs not read | XH 3 A, 22 AWG at most (AUD) | n/a | to be fitted by hand; in hand or not: not recorded | JST sheet opened, text not extractable; terminal sheet not read |
| H40 | Motor NEMA 17: track lift, fridge barrel, unloader, wall lift | 4 | 1 per machine; 2 more for hatch motors later | 24 V chopped | 1.2 A setting or less; rating not known | n/a | in hand by AUD P-38; model, current, coil pairs not recorded | none |
| H41 | 24 V supply, floating, Class 2, 3.5 to 4.2 A | 4 | 1 per machine | 120 V AC | 2.0, 3.0, 1.6, 2.2 A used | n/a | not chosen | none |
| H42 | Limit and position switches (lever microswitch 5 A 250 V) | 33 contacts on the four machines, 35 with the waiting place (LIFT 3.5); hatches not counted here | 7 to 12 per machine | 3.3, 12 or 24 V | 0.3 to 34 mA | contact | 16 in hand, 4 of them for turnouts; the rest not chosen | type not recorded; least load at 0.3 mA not known (B12) |
| H43 | Beam pair Adafruit 2167 (can on train, can between plates, tray) | 3 | 1 or 2 per station | 3.3 to 5.5 V | 20 mA sender; output sinks 100 mA | open collector | on the machine designer's list; beam sensors bought once, type not recorded | A2167: read |
| H44 | Thermistor 10 k (fridge) | 1 | 1 per fridge | 3.3 V | 0.17 mA | analog | not chosen | none |
| H45 | Ladder resistors 2.2 k, 4.7 k, 10 k, 1 % | 16 sets | 1 set per shared input | 3.3 V | 0.3 mA | analog | on no list | n/a |
| H46 | Lamp strip WS2812 type, 202 lamps in one chain (track lift) | 1 | 1 per track lift | 5 V | 1.2 A by program | 5 V data, needs 3.5 V | type and number in hand not recorded | none; levels from memory |
| H47 | Tower lamps (wall lift) | 1 set | 1 set per wall lift | 5 V | part of 0.4 A at 24 V (E) | 5 V data | not recorded | none |
| H48 | FLOW panel | 1 | 1 | 5 V | 1.1 A (E) | 5 V data | type and state not recorded | none |
| H49 | Converter 24 V to 5 V, 1.5 A or more (FLOW panel) | 1 | 1 | 24 V | 0.3 A in | n/a | not chosen | none |
| H50 | Relay box for the fridge | 1 if wanted | 1 per fridge | 120 V AC switched; 5 V trigger | not chosen | 5 V trigger | not chosen | none |
| H51 | Order station BOS-1, perfboard with 24-lamp ring and PN532 reader | 1 | 1, more allowed for (D-501) | 5 V | 0.5 A (E) | 3.3 V | built and working on the bench; never tested with the Pi | PN3: read; ring: none |
| H52 | Supply for the order station, 5 V 1 A or more | 1 | 1 per station | 120 V AC | 0.5 A (E) | n/a | in hand; model not recorded | none |
| H53 | USB to serial adapter 3.3 V (order station) | 1 | 1, or none on the station bus | 5 V USB | not chosen | 3.3 V only | not chosen; must carry a serial number (D-545) | none |
| H54 | Call card parts at the Pi side: 2 optos, IN USE key switch | 1 set | 1 set | 5 V | 5 mA | 5 V | not chosen | none |

## Table 2. Every connection

Level column: "out" is what the sender guarantees, "in" is what the receiver needs, in volts (H high, L low). Wire column: mm2 (AWG). NC note: "(no connection)" rows are kept so that every pin is accounted for.

### CP. Raspberry Pi 5: supply, storage, cooler, screen, network

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CP01 | Wall circuit, line (behind GFCI group G1) | Pi supply, plug blade 1 | power | 120 V AC | 0.25 A (25.5 W out, efficiency assumed 85 %) | n/a | Pi off; trains stopped by the 0.5 to 1.0 s Pi-alive expiry | on whenever G1 is on | supply's own plug | PSU, LIFT 7.4, SYS 8 row 7 |
| CP02 | Wall circuit, neutral | Pi supply, plug blade 2 | power | 120 V AC | 0.25 A | n/a | as CP01 | as CP01 | supply's own plug | PSU (US type A plug; pin count and earth not stated on the page) |
| CP03 | Pi supply, 5.1 V | Pi USB-C, VBUS | power | 5.1 V | 5.0 A limit; load not summed (AUD L-9) | n/a | Pi off | 5.1 V | 1.04 (17), fixed lead 1.2 m | PSU; PIF |
| CP04 | Pi supply, 0 V | Pi USB-C, GND | ground | 0 V | 5.0 A | n/a | Pi off | 0 V | 1.04 (17), fixed lead | PSU |
| CP05 | Pi supply, CC (power contract) | Pi USB-C, CC | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no 5 A contract: USB sockets limited to 0.6 A in all | negotiated at start | fixed lead, UNVERIFIED | PIF (5 A supply gives 1.6 A, else 0.6 A); PIDOC |
| CP06 | Pi J20 pin 1, 5 V | M.2 HAT+ ribbon pin 1 | power | 5 V | 0.5 A per pin, 1 A with pin 2 | n/a | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP07 | Pi J20 pin 2, 5 V | M.2 HAT+ ribbon pin 2 | power | 5 V | 0.5 A | n/a | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP08 | Pi J20 pin 3, GND | M.2 HAT+ ribbon pin 3 | ground | 0 V | return | n/a | other ground pins carry on; margin UNVERIFIED | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP09 | Pi J20 pin 4, CLK_P (Pi out) | M.2 HAT+ ribbon pin 4 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP10 | Pi J20 pin 5, CLK_N (Pi out) | M.2 HAT+ ribbon pin 5 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP11 | Pi J20 pin 6, GND | M.2 HAT+ ribbon pin 6 | ground | 0 V | return | n/a | other ground pins carry on; margin UNVERIFIED | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP12 | Pi J20 pin 7, RX_P (Pi in) | M.2 HAT+ ribbon pin 7 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP13 | Pi J20 pin 8, RX_N (Pi in) | M.2 HAT+ ribbon pin 8 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP14 | Pi J20 pin 9, GND | M.2 HAT+ ribbon pin 9 | ground | 0 V | return | n/a | other ground pins carry on; margin UNVERIFIED | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP15 | Pi J20 pin 10, TX_P (Pi out) | M.2 HAT+ ribbon pin 10 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP16 | Pi J20 pin 11, TX_N (Pi out) | M.2 HAT+ ribbon pin 11 | data | PCIe pair | UNVERIFIED | PCIe 2.0, not in part file | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP17 | Pi J20 pin 12, GND | M.2 HAT+ ribbon pin 12 | ground | 0 V | return | n/a | other ground pins carry on; margin UNVERIFIED | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP18 | Pi J20 pin 13, PWR_EN (Pi out) | M.2 HAT+ ribbon pin 13 | logic | 3.3 V | UNVERIFIED | 3.3 V sideband, thresholds UNVERIFIED | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP19 | Pi J20 pin 14, DET_WAKE (Pi in) | M.2 HAT+ ribbon pin 14 | logic | 3.3 V, high = card present | UNVERIFIED | 3.3 V sideband, thresholds UNVERIFIED | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP20 | Pi J20 pin 15, CLKREQ_N | M.2 HAT+ ribbon pin 15 | logic | 3.3 V | UNVERIFIED | 3.3 V sideband, thresholds UNVERIFIED | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP21 | Pi J20 pin 16, RST_B (Pi out) | M.2 HAT+ ribbon pin 16 | logic | 3.3 V | UNVERIFIED | 3.3 V sideband, thresholds UNVERIFIED | SSD not found: Pi does not start from it | UNVERIFIED | flat ribbon, 0.5 mm pitch, in the HAT+ kit | PIF [PCIE] |
| CP22 | Pi J8 pins 2 and 4 (5 V), through the HAT+ 16 mm stacking header | M.2 HAT+ 5 V | power | 5 V | HAT+ gives the drive up to 3 A; drive's own current UNVERIFIED | n/a | UNVERIFIED | 5 V | header pins | M2; whether the HAT+ takes 5 V here is UNVERIFIED (AUD P-3). The page does not say |
| CP23 | Pi J8, 40 pins | layout wiring | (no connection) | n/a | 0 | n/a | n/a | n/a | none | D-267: nothing of the layout on this header. The HAT+ sits on it |
| CP24 | microSD slot (8 contacts, not in the part file) | microSD card | data | 3.3 V, UNVERIFIED | UNVERIFIED | UNVERIFIED | no start from card | read at start | card contacts | OVAL item 13a; only for install or as fall-back |
| CP25 | Pi FAN pin 1, +5 V, red | cooler, same colour | power | 5 V | not published; inside the shared 1.6 A | n/a | fan off, Pi throttles at 85 degC | fan off until started by the Pi | cooler's own lead, UNVERIFIED | PIF; COOL (no current on the page) |
| CP26 | Pi FAN pin 2, PWM, blue (Pi out) | cooler, same colour | logic | UNVERIFIED | UNVERIFIED | UNVERIFIED | fan speed not controlled | fan off until started by the Pi | cooler's own lead, UNVERIFIED | PIF; COOL (no current on the page) |
| CP27 | Pi FAN pin 3, GND, black | cooler, same colour | ground | 0 V | not published; inside the shared 1.6 A | n/a | fan off | fan off until started by the Pi | cooler's own lead, UNVERIFIED | PIF; COOL (no current on the page) |
| CP28 | Pi FAN pin 4, Tach, yellow (Pi in) | cooler, same colour | logic | UNVERIFIED | UNVERIFIED | UNVERIFIED | Pi does not see a stopped fan | fan off until started by the Pi | cooler's own lead, UNVERIFIED | PIF; COOL (no current on the page) |
| CP29 | Pi HDMI0 (micro-HDMI), Data2+ | KITT LINK screen, HDMI pin 1 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP30 | Pi HDMI0 (micro-HDMI), Data2 shield | KITT LINK screen, HDMI pin 2 | ground | 0 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP31 | Pi HDMI0 (micro-HDMI), Data2- | KITT LINK screen, HDMI pin 3 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP32 | Pi HDMI0 (micro-HDMI), Data1+ | KITT LINK screen, HDMI pin 4 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP33 | Pi HDMI0 (micro-HDMI), Data1 shield | KITT LINK screen, HDMI pin 5 | ground | 0 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP34 | Pi HDMI0 (micro-HDMI), Data1- | KITT LINK screen, HDMI pin 6 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP35 | Pi HDMI0 (micro-HDMI), Data0+ | KITT LINK screen, HDMI pin 7 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP36 | Pi HDMI0 (micro-HDMI), Data0 shield | KITT LINK screen, HDMI pin 8 | ground | 0 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP37 | Pi HDMI0 (micro-HDMI), Data0- | KITT LINK screen, HDMI pin 9 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP38 | Pi HDMI0 (micro-HDMI), Clock+ | KITT LINK screen, HDMI pin 10 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP39 | Pi HDMI0 (micro-HDMI), Clock shield | KITT LINK screen, HDMI pin 11 | ground | 0 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP40 | Pi HDMI0 (micro-HDMI), Clock- | KITT LINK screen, HDMI pin 12 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP41 | Pi HDMI0 (micro-HDMI), CEC | KITT LINK screen, HDMI pin 13 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | none used | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP42 | Pi HDMI0 (micro-HDMI), Utility | KITT LINK screen, HDMI pin 14 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | none used | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP43 | Pi HDMI0 (micro-HDMI), SCL | KITT LINK screen, HDMI pin 15 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP44 | Pi HDMI0 (micro-HDMI), SDA | KITT LINK screen, HDMI pin 16 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP45 | Pi HDMI0 (micro-HDMI), Ground | KITT LINK screen, HDMI pin 17 | ground | 0 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP46 | Pi HDMI0 (micro-HDMI), +5 V | KITT LINK screen, HDMI pin 18 | power | 5 V | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP47 | Pi HDMI0 (micro-HDMI), Hot plug detect | KITT LINK screen, HDMI pin 19 | data | UNVERIFIED | UNVERIFIED | UNVERIFIED | no picture or wrong colours; no train function lost | no picture until the Pi runs | cable not chosen, UNVERIFIED | pin list from memory of the HDMI plug, UNVERIFIED; AUD L-18; a 3-prong screen cord earths the Pi through pin 17 and the shell |
| CP48 | Screen, own mains cord, line | wall circuit | power | 120 V AC | label not read | n/a | screen dark | on | cord not recorded | INV display (cord 2 or 3 prong not recorded) |
| CP49 | Screen, own mains cord, neutral | wall circuit | power | 120 V AC | label not read | n/a | screen dark | on | cord not recorded | INV |
| CP50 | Screen, own mains cord, earth pin (if there is one) | wall earth | ground | 0 V | fault current only | n/a | metal case not earthed | n/a | cord not recorded | INV; AUD P-9 |
| CP51 | Pi Wi-Fi radio | office network | data | radio | inside the Pi | n/a | no alarm messages and no clock sync; trains not affected (SYS: no layout link on radio) | client only, no server | none | D-544, D-553; LIFT 12 B1 |
| CP52 | Pi Ethernet RJ45 | nothing | (no connection) | n/a | 0 | n/a | n/a | n/a | none | D-544 allows it; no data outlet recorded (AUD L-17) |

### CU. USB: isolators, hub, keyboard

Shell = metal shield of the plug. Whether the isolator board joins or isolates the shells was not read.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CU01 | Pi USB socket 1, VBUS | isolator 1, Micro-B, VBUS | power | 5 V | 0.30 A | n/a | command station link lost: full stop in 0.5 to 1.0 s | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU02 | Pi USB socket 1, D- | isolator 1, Micro-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | command station link lost: full stop in 0.5 to 1.0 s | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU03 | Pi USB socket 1, D+ | isolator 1, Micro-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | command station link lost: full stop in 0.5 to 1.0 s | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU04 | Pi USB socket 1, GND | isolator 1, Micro-B, GND | ground | 0 V | 0.30 A | n/a | command station link lost: full stop in 0.5 to 1.0 s | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU05 | Pi USB socket 1, shell | isolator 1, Micro-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU06 | isolator 1, USB-A, D- | command station J114 USB-C, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | full stop in 0.5 to 1.0 s | link comes up only with the 15 V supply on | made lead, 0.5 m, size UNVERIFIED | OVAL item 17, L1; STOP W78 (1 m) |
| CU07 | isolator 1, USB-A, D+ | command station J114 USB-C, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | full stop in 0.5 to 1.0 s | link comes up only with the 15 V supply on | made lead, 0.5 m, size UNVERIFIED | OVAL item 17, L1; STOP W78 (1 m) |
| CU08 | isolator 1, USB-A, GND | command station J114 USB-C, GND | ground | 0 V | signal return | n/a | full stop in 0.5 to 1.0 s | link comes up only with the 15 V supply on | made lead, 0.5 m, size UNVERIFIED | OVAL item 17, L1; STOP W78 (1 m) |
| CU09 | isolator 1, USB-A, shell | command station J114 USB-C, shell | ground | 0 V | none | n/a | less shielding | link comes up only with the 15 V supply on | made lead, 0.5 m, size UNVERIFIED | OVAL item 17, L1; STOP W78 (1 m) |
| CU10 | isolator 1, USB-A, VBUS | nothing: 5 V wire left out on purpose | (no connection) | 5 V at the isolator | 0 | n/a | a normal lead fitted by mistake keeps the board awake after a stop | n/a | wire absent | OVAL item 17; STOP 3.1, ST7 |
| CU11 | Pi USB socket 2, VBUS | isolator 2, Micro-B, VBUS | power | 5 V | 0.30 A | n/a | CAN picture lost: every block stale after 250 ms, full stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU12 | Pi USB socket 2, D- | isolator 2, Micro-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | CAN picture lost: every block stale after 250 ms, full stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU13 | Pi USB socket 2, D+ | isolator 2, Micro-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | CAN picture lost: every block stale after 250 ms, full stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU14 | Pi USB socket 2, GND | isolator 2, Micro-B, GND | ground | 0 V | 0.30 A | n/a | CAN picture lost: every block stale after 250 ms, full stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU15 | Pi USB socket 2, shell | isolator 2, Micro-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A |
| CU16 | isolator 2, USB-A, VBUS | CAN adapter, USB-B, VBUS | power | 5 V | 0.10 A limit; adapter draw not published | n/a | as CU11 | enumerates after the Pi starts | adapter's 1 m lead, size UNVERIFIED | ISOL (100 mA); SHC (current not on the page); OVAL U-17 |
| CU17 | isolator 2, USB-A, D- | CAN adapter, USB-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | as CU11 | enumerates after the Pi starts | adapter's 1 m lead, size UNVERIFIED | ISOL (100 mA); SHC (current not on the page); OVAL U-17 |
| CU18 | isolator 2, USB-A, D+ | CAN adapter, USB-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | as CU11 | enumerates after the Pi starts | adapter's 1 m lead, size UNVERIFIED | ISOL (100 mA); SHC (current not on the page); OVAL U-17 |
| CU19 | isolator 2, USB-A, GND | CAN adapter, USB-B, GND | ground | 0 V | 0.10 A limit; adapter draw not published | n/a | as CU11 | enumerates after the Pi starts | adapter's 1 m lead, size UNVERIFIED | ISOL (100 mA); SHC (current not on the page); OVAL U-17 |
| CU20 | isolator 2, USB-A, shell | CAN adapter, USB-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | adapter's 1 m lead, size UNVERIFIED | ISOL (100 mA); SHC (current not on the page); OVAL U-17 |
| CU21 | Pi USB socket 3, VBUS | isolator 3, Micro-B, VBUS | power | 5 V | 0.30 A | n/a | station bus lost: each machine finishes or stops by itself, no new order | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS 5.4 |
| CU22 | Pi USB socket 3, D- | isolator 3, Micro-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | station bus lost: each machine finishes or stops by itself, no new order | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS 5.4 |
| CU23 | Pi USB socket 3, D+ | isolator 3, Micro-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | station bus lost: each machine finishes or stops by itself, no new order | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS 5.4 |
| CU24 | Pi USB socket 3, GND | isolator 3, Micro-B, GND | ground | 0 V | 0.30 A | n/a | station bus lost: each machine finishes or stops by itself, no new order | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS 5.4 |
| CU25 | Pi USB socket 3, shell | isolator 3, Micro-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS 5.4 |
| CU26 | isolator 3, USB-A, VBUS | RS-485 adapter, USB, VBUS | power | 5 V | 0.10 A limit; adapter not chosen | n/a | as CU21 | enumerates after the Pi starts | not chosen | SYS 5.4; LIFT W28 |
| CU27 | isolator 3, USB-A, D- | RS-485 adapter, USB, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | as CU21 | enumerates after the Pi starts | not chosen | SYS 5.4; LIFT W28 |
| CU28 | isolator 3, USB-A, D+ | RS-485 adapter, USB, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | as CU21 | enumerates after the Pi starts | not chosen | SYS 5.4; LIFT W28 |
| CU29 | isolator 3, USB-A, GND | RS-485 adapter, USB, GND | ground | 0 V | 0.10 A limit; adapter not chosen | n/a | as CU21 | enumerates after the Pi starts | not chosen | SYS 5.4; LIFT W28 |
| CU30 | isolator 3, USB-A, shell | RS-485 adapter, USB, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | not chosen | SYS 5.4; LIFT W28 |
| CU31 | Pi USB socket 4, VBUS | hub, upstream, VBUS | power | 5 V | 0.10 A (declared by the owned hub) | n/a | keyboard and hut 0 lost: no TAKEN, no lamps | enumerates after the Pi starts | not recorded | HUB; SYS 5.4 |
| CU32 | Pi USB socket 4, D- | hub, upstream, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | keyboard and hut 0 lost: no TAKEN, no lamps | enumerates after the Pi starts | not recorded | HUB; SYS 5.4 |
| CU33 | Pi USB socket 4, D+ | hub, upstream, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | keyboard and hut 0 lost: no TAKEN, no lamps | enumerates after the Pi starts | not recorded | HUB; SYS 5.4 |
| CU34 | Pi USB socket 4, GND | hub, upstream, GND | ground | 0 V | 0.10 A (declared by the owned hub) | n/a | keyboard and hut 0 lost: no TAKEN, no lamps | enumerates after the Pi starts | not recorded | HUB; SYS 5.4 |
| CU35 | Pi USB socket 4, shell | hub, upstream, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | not recorded | HUB; SYS 5.4 |
| CU36 | hub supply, plus | hub, DC input plus | power | UNVERIFIED (5 V expected) | not chosen | n/a | hub falls back on the Pi: up to 0.50 A more from the shared 1.6 A | UNVERIFIED | not chosen | CHK row 16; hub "self-powered" not chosen; it must not feed back into the Pi |
| CU37 | hub supply, 0 V | hub, DC input 0 V | ground | 0 V | not chosen | n/a | as CU36 | UNVERIFIED | not chosen | CHK row 16 |
| CU38 | hub, downstream 1, VBUS | keyboard with touchpad, VBUS | power | 5 V | 0.10 A assumed (wireless receiver declares 0.098 A) | n/a | no TAKEN and no commands; trains go on | enumerates after the Pi starts | keyboard's own lead, 3 m at most | OVAL item 21; RX; CHK row 16 |
| CU39 | hub, downstream 1, D- | keyboard with touchpad, D- | data | 3.3 V | signal | USB low speed or full speed; same levels, from memory, UNVERIFIED | no TAKEN and no commands; trains go on | enumerates after the Pi starts | keyboard's own lead, 3 m at most | OVAL item 21; RX; CHK row 16 |
| CU40 | hub, downstream 1, D+ | keyboard with touchpad, D+ | data | 3.3 V | signal | USB low speed or full speed; same levels, from memory, UNVERIFIED | no TAKEN and no commands; trains go on | enumerates after the Pi starts | keyboard's own lead, 3 m at most | OVAL item 21; RX; CHK row 16 |
| CU41 | hub, downstream 1, GND | keyboard with touchpad, GND | ground | 0 V | 0.10 A assumed (wireless receiver declares 0.098 A) | n/a | no TAKEN and no commands; trains go on | enumerates after the Pi starts | keyboard's own lead, 3 m at most | OVAL item 21; RX; CHK row 16 |
| CU42 | hub, downstream 1, shell | keyboard with touchpad, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | keyboard's own lead, 3 m at most | OVAL item 21; RX; CHK row 16 |
| CU43 | hub, downstream 2, VBUS | isolator 4, Micro-B, VBUS | power | 5 V | 0.30 A | n/a | hut 0 lost: K-CALL drops, lamps flash, a stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS D7 |
| CU44 | hub, downstream 2, D- | isolator 4, Micro-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | hut 0 lost: K-CALL drops, lamps flash, a stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS D7 |
| CU45 | hub, downstream 2, D+ | isolator 4, Micro-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | hut 0 lost: K-CALL drops, lamps flash, a stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS D7 |
| CU46 | hub, downstream 2, GND | isolator 4, Micro-B, GND | ground | 0 V | 0.30 A | n/a | hut 0 lost: K-CALL drops, lamps flash, a stop | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS D7 |
| CU47 | hub, downstream 2, shell | isolator 4, Micro-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | 1 m lead ordered, size UNVERIFIED | Isolator draw 0.30 A derived at full load (OVAL 4.4, U-18); AUD says about 0.29 A; SYS D7 |
| CU48 | isolator 4, USB-A, VBUS | hut 0 Mega, USB-B, VBUS | power | 5 V | about 0 with the 9 V supply on; 0.10 A limit if it is off | n/a | as CU43 | enumerates after the Pi starts | 1 m, to buy, size UNVERIFIED | OVAL item 18, 4.5; AUD L-4 |
| CU49 | isolator 4, USB-A, D- | hut 0 Mega, USB-B, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED); opening the port may restart the Mega | as CU43 | enumerates after the Pi starts | 1 m, to buy, size UNVERIFIED | OVAL item 18, 4.5; AUD L-4 |
| CU50 | isolator 4, USB-A, D+ | hut 0 Mega, USB-B, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED); opening the port may restart the Mega | as CU43 | enumerates after the Pi starts | 1 m, to buy, size UNVERIFIED | OVAL item 18, 4.5; AUD L-4 |
| CU51 | isolator 4, USB-A, GND | hut 0 Mega, USB-B, GND | ground | 0 V | about 0 with the 9 V supply on; 0.10 A limit if it is off | n/a | as CU43 | enumerates after the Pi starts | 1 m, to buy, size UNVERIFIED | OVAL item 18, 4.5; AUD L-4 |
| CU52 | isolator 4, USB-A, shell | hut 0 Mega, USB-B, shell | ground | 0 V | none in normal use | n/a | less shielding | enumerates after the Pi starts | 1 m, to buy, size UNVERIFIED | OVAL item 18, 4.5; AUD L-4 |

### CC. CAN bus of the huts and nodes

Phase 1 chain: adapter, node A (19), hatch node 17, two turnout huts, hatch node 18, node B (20). About 25 m (E). 125 kbit/s; the Pi only listens. Rows are for each lead; the node side of the socket belongs to the hut check.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CC01 | CAN adapter terminal, CAN_H | RJ45 breakout pin 1 | data | about 1.5 to 3.5 V to bus 0 V, from memory, UNVERIFIED | under 0.08 A (AUD: ISO1042 73.4 mA dominant) | CAN: driver difference 1.5 V or more dominant, about 0 V recessive; receiver 0.9 V dominant, 0.5 V recessive (from memory, UNVERIFIED) | all nodes stale after 250 ms: full stop | listen only, no output; setting must be checked on arrival | not chosen; 0.2 m | SHC gives the order CAN_L, CAN_H, GND, +5 V; AUD P-6 found a second order; read the unit (U-17); OVAL 6.5 |
| CC02 | CAN adapter terminal, CAN_L | RJ45 breakout pin 2 | data | about 1.5 to 3.5 V to bus 0 V, from memory, UNVERIFIED | under 0.08 A (AUD: ISO1042 73.4 mA dominant) | CAN: driver difference 1.5 V or more dominant, about 0 V recessive; receiver 0.9 V dominant, 0.5 V recessive (from memory, UNVERIFIED) | all nodes stale after 250 ms: full stop | listen only, no output; setting must be checked on arrival | not chosen; 0.2 m | SHC gives the order CAN_L, CAN_H, GND, +5 V; AUD P-6 found a second order; read the unit (U-17); OVAL 6.5 |
| CC03 | CAN adapter terminal, isolated GND | RJ45 breakout pin 3 | ground | 0 V of the bus | return | n/a | works or not, UNVERIFIED | listen only, no output; setting must be checked on arrival | not chosen; 0.2 m | SHC gives the order CAN_L, CAN_H, GND, +5 V; AUD P-6 found a second order; read the unit (U-17); OVAL 6.5 |
| CC04 | CAN adapter terminal, isolated GND, second wire | RJ45 breakout pin 6 | ground | 0 V of the bus | return | n/a | works or not, UNVERIFIED | listen only, no output; setting must be checked on arrival | not chosen; 0.2 m | SHC gives the order CAN_L, CAN_H, GND, +5 V; AUD P-6 found a second order; read the unit (U-17); OVAL 6.5 |
| CC05 | CAN adapter terminal, isolated +5 V | nothing | (no connection) | 5 V | 0 | n/a | n/a | live | none | OVAL 4.7: left open |
| CC06 | CAN adapter, built-in 120 ohm | between CAN_H and CAN_L, first end of the bus | data | bus | about 0.02 A | 60 ohm across the finished bus | one end open: reflections, errors possible | must be switched in; how is not on the page | inside the adapter | SHC; OVAL U-17 |
| CC07 | RJ45 pin 1, CAN_H, one box | RJ45 pin 1, next box (6 leads in Phase 1, about 21 in full) | data | as CC01 | under 0.08 A | CAN: driver difference 1.5 V or more dominant, about 0 V recessive; receiver 0.9 V dominant, 0.5 V recessive (from memory, UNVERIFIED) | every node beyond the cut is stale: full stop | recessive | Cat5e, unshielded, 0.20 (24) typical, UNVERIFIED | OVAL 5; LIFT W9 |
| CC08 | RJ45 pin 2, CAN_L, one box | RJ45 pin 2, next box (6 leads in Phase 1, about 21 in full) | data | as CC01 | under 0.08 A | CAN: driver difference 1.5 V or more dominant, about 0 V recessive; receiver 0.9 V dominant, 0.5 V recessive (from memory, UNVERIFIED) | every node beyond the cut is stale: full stop | recessive | Cat5e, unshielded, 0.20 (24) typical, UNVERIFIED | OVAL 5; LIFT W9 |
| CC09 | RJ45 pin 3, CAN_GND, one box | RJ45 pin 3, next box (6 leads in Phase 1, about 21 in full) | ground | 0 V of the bus | return | n/a | second ground wire remains | recessive | Cat5e, unshielded, 0.20 (24) typical, UNVERIFIED | OVAL 5; LIFT W9 |
| CC10 | RJ45 pin 6, CAN_GND (second), one box | RJ45 pin 6, next box (6 leads in Phase 1, about 21 in full) | ground | 0 V of the bus | return | n/a | second ground wire remains | recessive | Cat5e, unshielded, 0.20 (24) typical, UNVERIFIED | OVAL 5; LIFT W9 |
| CC11 | RJ45 pin 4, one box | RJ45 pin 4, next box | (spare, passed through) | none | 0 | n/a | none | none | Cat5e | OVAL 5 (CAN cable pinout); tied to nothing |
| CC12 | RJ45 pin 5, one box | RJ45 pin 5, next box | (spare, passed through) | none | 0 | n/a | none | none | Cat5e | OVAL 5 (CAN cable pinout); tied to nothing |
| CC13 | RJ45 pin 7, one box | RJ45 pin 7, next box | (spare, passed through) | none | 0 | n/a | none | none | Cat5e | OVAL 5 (CAN cable pinout); tied to nothing |
| CC14 | RJ45 pin 8, one box | RJ45 pin 8, next box | (spare, passed through) | none | 0 | n/a | none | none | Cat5e | OVAL 5 (CAN cable pinout); tied to nothing |
| CC15 | Terminator plug pin 1 | 120 ohm, 0.25 W | data | bus | about 0.02 A | 60 ohm across the finished bus | as CC06 | passive | made from a cut lead | OVAL item 54; LIFT W9: at node B |
| CC16 | 120 ohm, 0.25 W | Terminator plug pin 2 | data | bus | about 0.02 A | as CC15 | as CC06 | passive | made from a cut lead | OVAL item 54 |

### CS. Station bus (RS-485) from the Pi to the machine cards

19,200 baud, about 10 m (E). Line order: cards 1, 2, 3, 4; later 5 and 6 (hatch motors) and 7 (order station). Card circuit not chosen, MAX485 is the candidate.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CS01 | RS-485 adapter terminal A | card 1 (track lift), 3-pole screw plug, A | data | 5 V level | UNVERIFIED; adapter not chosen | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | no answer from every machine beyond the cut; unknown after 3 s; machines finish or stop, no new order | no driver on; state between the wires undefined without bias resistors | Cat5e, 0.20 (24) typical, UNVERIFIED | SYS 5.4, D5; LIFT W28; MX |
| CS02 | RS-485 adapter terminal B | card 1 (track lift), 3-pole screw plug, B | data | 5 V level | UNVERIFIED; adapter not chosen | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | no answer from every machine beyond the cut; unknown after 3 s; machines finish or stop, no new order | no driver on; state between the wires undefined without bias resistors | Cat5e, 0.20 (24) typical, UNVERIFIED | SYS 5.4, D5; LIFT W28; MX |
| CS03 | RS-485 adapter terminal reference | card 1 (track lift), 3-pole screw plug, reference | ground | 0 V of the bus | return only | n/a | common mode drifts; errors possible | 0 V | Cat5e, 0.20 (24) typical, UNVERIFIED | SYS 5.4, D5; LIFT W28; MX |
| CS04 | card 1 (track lift), plug A | card 2 (fridge), plug A | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS05 | card 1 (track lift), plug B | card 2 (fridge), plug B | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS06 | card 1 (track lift), plug reference | card 2 (fridge), plug reference | ground | 0 V of the bus | as CS01 | n/a | as CS03 | as CS01 | Cat5e | LIFT W28 |
| CS07 | card 2 (fridge), plug A | card 3 (unloader), plug A | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS08 | card 2 (fridge), plug B | card 3 (unloader), plug B | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS09 | card 2 (fridge), plug reference | card 3 (unloader), plug reference | ground | 0 V of the bus | as CS01 | n/a | as CS03 | as CS01 | Cat5e | LIFT W28 |
| CS10 | card 3 (unloader), plug A | card 4 (wall lift), plug A | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS11 | card 3 (unloader), plug B | card 4 (wall lift), plug B | data | 5 V level | as CS01 | driver difference 1.5 V min into the bus; receiver switches at 0.2 V (MX p.7); driver figure from memory, UNVERIFIED | machines beyond the cut silent | as CS01 | Cat5e | LIFT W28 |
| CS12 | card 3 (unloader), plug reference | card 4 (wall lift), plug reference | ground | 0 V of the bus | as CS01 | n/a | as CS03 | as CS01 | Cat5e | LIFT W28 |
| CS13 | 120 ohm at the adapter | between A and B | data | bus | 0.04 A at 5 V (computed) | n/a | reflections; at 10 m and 19,200 baud likely harmless, UNVERIFIED | passive | not on a parts list | LIFT W28 |
| CS14 | 120 ohm at card 4 | between A and B | data | bus | 0.04 A at 5 V (computed) | n/a | as CS13 | passive | not on a parts list | LIFT W28 |

### CH. Hut 0 (genuine Mega 2560 on the Pi, isolator 4)

Outputs 5 V: high 4.2 V min, low 0.9 V max at 20 mA; inputs high 3.0 V (0.6 VCC), low 1.5 V (0.3 VCC). AUD P-15 for the inputs; outputs from memory of the chip sheet, UNVERIFIED.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CH01 | 9 V supply, plus | barrel, centre pin (2.1 mm) | power | 9 V | 0.10 A | n/a | the Mega falls back on isolator 4 (0.10 A limit) | 9 V | supply's own lead, UNVERIFIED | OVAL 4.5; LIFT 7.4 |
| CH02 | 9 V supply, minus | barrel, sleeve | ground | 0 V | 0.10 A | n/a | as CH01 | 0 V | supply's own lead | OVAL 4.5; must float |
| CH03 | D33, 220 ohm | green track power lamp, plus | logic | 5 V | 0.015 A (computed for 1.8 V lamp) | out H 4.2 min, L 0.9 max (from memory, UNVERIFIED); lamp | lamp dark | dark | UNVERIFIED | SYSF; OVAL 6.5; kitt_mega.ino:106-108 |
| CH04 | green lamp, minus | GND | ground | 0 V | 0.015 A | n/a | lamp dark | 0 V | UNVERIFIED | SYSF |
| CH05 | D32, 220 ohm | red track power lamp, plus | logic | 5 V | 0.015 A (computed for 1.8 V lamp) | out H 4.2 min, L 0.9 max (from memory, UNVERIFIED); lamp | lamp dark | red flashes until told otherwise | UNVERIFIED | SYSF; OVAL 6.5; kitt_mega.ino:106-108 |
| CH06 | red lamp, minus | GND | ground | 0 V | 0.015 A | n/a | lamp dark | 0 V | UNVERIFIED | SYSF |
| CH07 | D31, 220 ohm | yellow track power lamp, plus | logic | 5 V | 0.015 A (computed for 1.8 V lamp) | out H 4.2 min, L 0.9 max (from memory, UNVERIFIED); lamp | lamp dark | dark | UNVERIFIED | SYSF; OVAL 6.5; kitt_mega.ino:106-108 |
| CH08 | yellow lamp, minus | GND | ground | 0 V | 0.015 A | n/a | lamp dark | 0 V | UNVERIFIED | SYSF |
| CH09 | D20 (SDA) | temperature bar PCA9685, SDA | data | 5 V | UNVERIFIED (10 k pull-ups on both boards) | in H 3.0, L 1.5; PCA9685 in H 0.7 VDD = 3.5, L 0.3 VDD | bar dark after a fault line; no train function | high by pull-up | UNVERIFIED | INV pi_temp_board; TB; kitt_mega.ino:147 |
| CH10 | D21 (SCL) | PCA9685, SCL | data | 5 V | UNVERIFIED | as CH09 | as CH09 | high by pull-up | UNVERIFIED | INV |
| CH11 | D5 | PCA9685, OE (active low) | logic | 5 V | 5 mA with a 1 k pull-up | out H 4.2 min, L 0.9 max (from memory, UNVERIFIED); OE in H 3.5, L 1.5 | bar dark if the board's own pull-down is removed; else it stays lit | high: dark | UNVERIFIED | INV pi_temp_board note; kitt_mega.ino:148 |
| CH12 | 5 V lamp supply (psu_acc, not chosen), plus | PCA9685 VCC and V+ | power | 5 V | about 0.05 A (10 lamps x 4 mA + board, E) | n/a | bar dark | 5 V | UNVERIFIED | INV psu_acc |
| CH13 | 5 V lamp supply, 0 V | PCA9685 GND and hut 0 GND | ground | 0 V | 0.05 A | n/a | bar dark or bus errors | 0 V | UNVERIFIED | INV: ground joined to the Mega |
| CH14 | PCA9685 channel 0, series resistor (470 ohm to 1 k) | bar lamp 1 (blue), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_1 |
| CH15 | PCA9685 channel 1, series resistor (470 ohm to 1 k) | bar lamp 2 (blue), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_2 |
| CH16 | PCA9685 channel 2, series resistor (470 ohm to 1 k) | bar lamp 3 (green), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_3 |
| CH17 | PCA9685 channel 3, series resistor (470 ohm to 1 k) | bar lamp 4 (green), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_4 |
| CH18 | PCA9685 channel 4, series resistor (470 ohm to 1 k) | bar lamp 5 (yellow), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_5 |
| CH19 | PCA9685 channel 5, series resistor (470 ohm to 1 k) | bar lamp 6 (yellow), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_6 |
| CH20 | PCA9685 channel 6, series resistor (470 ohm to 1 k) | bar lamp 7 (yellow), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_7 |
| CH21 | PCA9685 channel 7, series resistor (470 ohm to 1 k) | bar lamp 8 (red), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_8 |
| CH22 | PCA9685 channel 8, series resistor (470 ohm to 1 k) | bar lamp 9 (red), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_9 |
| CH23 | PCA9685 channel 9, series resistor (470 ohm to 1 k) | bar lamp 10 (red), plus | logic | 5 V | 0.004 A | source 5 V; lamp | one lamp dark | dark | UNVERIFIED | INV pi_temp_led_10 |
| CH24 | 10 bar lamps, minus (common) | GND | ground | 0 V | 0.04 A | n/a | whole bar dark | 0 V | UNVERIFIED | INV |
| CH25 | D30 | opto on the call card, pulses | logic | 5 V | 5 mA | out H 4.2 min, L 0.9 max (from memory, UNVERIFIED); opto lamp | K-CALL drops: lamps, sounder, a stop | low: K-CALL dropped | 0.20 (24) | LIFT 3.6, W67 |
| CH26 | A6 | opto on the call card, "K-CALL is in" | logic | 5 V | 0.5 mA | in H 3.0, L 1.5 | "dropped": a stop | input | 0.20 (24) | LIFT 3.6, W67 |
| CH27 | 0 V | call card, hut side of both optos | ground | 0 V | 5 mA | n/a | both signals lost: a stop | 0 V | 0.20 (24) | LIFT W67 |
| CH28 | A7 | IN USE key switch, pole 2 | contact | 5 V | 0.5 mA | in H 3.0, L 1.5 | "off": no run starts | input | 0.20 (24) | LIFT 3.6, W68 |
| CH29 | 0 V | IN USE key switch, pole 2, return | ground | 0 V | 0.5 mA | n/a | as CH28 | 0 V | 0.20 (24) | LIFT W68 |
| CH30 | input pin not assigned | opto across K-S1 coils (master stop state) | logic | 5 V | 0.5 mA | in H 3.0, L 1.5 | shows "stop" | input | 0.20 (24) | STOP 3.5, W77: "hut 0 pins not chosen" |
| CH31 | input pin not assigned | opto across K-T1 coil (track stop state) | logic | 5 V | 0.5 mA | in H 3.0, L 1.5 | shows "stop" | input | 0.20 (24) | STOP 3.5, W77 |
| CH32 | 0 V | both stop optos, return | ground | 0 V | 1 mA | n/a | both show "stop" | 0 V | 0.20 (24) | STOP W77 (3 cores) |
| CH33 | D17 (RX2) | nothing: old 125 kHz reader removed | (no connection) | n/a | 0 | n/a | n/a | input | none | D-341, D-587; the program still reads it (kitt_mega.ino:89-90) |
| CH34 | D24 | nothing: old BD20 input removed | (no connection) | n/a | 0 | n/a | n/a | input | none | D-587; SYSF still draws it |

### RZ. Rev H board: ESP32-S3-Zero, every pin (per board; 4 boards in Phase 1)

Levels at 3.3 V: out H 2.64 min, L 0.33 max; in H 2.48 min, L 0.83 max (S3 table 5-4). All IO pins used here give a low pulse of about 60 us at power-up (S3 table 2-2, GPIO1 to 14). Default drive 20 mA. J10 and J11 are the two 9-pin sockets.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RZ01 | Zero pin 5V, J10.1 | +5V through D2 (SS14) and JP1 | power | about 4.6 V (5 V less D2, computed); allowed 3.7 to 6 V | 0.5 A asked for by the maker; own LDO 0.8 A | n/a | controller dead: motor off, J5 idles high | 4.6 V; joined to USB-C VBUS inside the module | board track | NET ZERO_5V; WS; AUD P-33 |
| RZ02 | Zero pin GND, J10.2 | GND (24 V return) | ground | 0 V | 0.5 A | n/a | controller dead or unstable | 0 V | board track | NET GND |
| RZ03 | Zero pin 3V3, J10.3 | +3V3: U2, U4 side 1, all pull-ups | power | 3.3 V (out of the Zero) | under 0.03 A (computed: pull-ups, U4 about 3 mA; U2 logic UNVERIFIED) | n/a | driver has no logic supply, inputs read low = STOP | 3.3 V | board track | NET +3V3 |
| RZ04 | GP1, J10.4 (UART1 TX) | U4.3 INA | logic | 3.3 V | under 1 mA | out H 2.64 min, L 0.33 max > U4 in H 2.31, L 0.99 | board silent to the main computer | input, pull state none; 60 us low; U4 output follows | board track | NET GP1; S3; ISO |
| RZ05 | GP2, J10.5 (UART1 RX) | U4.5 OUTC | logic | 3.3 V | under 1 mA | U4 out H 3.0, L 0.3 > in H 2.48 min, L 0.83 max | board hears nothing | high (U4 default high) | board track | NET GP2; ISO |
| RZ06 | GP3, J10.6 (LED2). STRAPPING PIN (JTAG source) | U3.5, 10 k to GND (R32) | logic | 3.3 V | 0.33 mA in R32 | out H 2.64 min, L 0.33 max > U3 in H 2.0, L 0.8 | low: brake stays on | low by R32. Strap is ignored unless a fuse in the chip is burnt | board track | NET GP3; S3 tables 3-1, 3-5 |
| RZ07 | GP4, J10.7 (motor enable, low = on) | U2.9 EN, 10 k to 3V3 (R3) | logic | 3.3 V | 0.33 mA in R3 | out H 2.64 min, L 0.33 max > U2 in H 2.31, L 0.99 (0.7 and 0.3 of VIO, from memory, UNVERIFIED) | high: motor off, no hold | high by R3: motor off; low for 60 us at power-up. main.py:128 then sets it low = motor ON at program start | board track | NET GP4; FW |
| RZ08 | GP5, J10.8 (DIR) | U2.16 DIR | logic | 3.3 V | under 1 mA | as RZ07 | wrong direction possible; limit switches are the cover | floating input | board track | NET GP5 |
| RZ09 | GP6, J10.9 (STEP) | U2.15 STEP | logic | 3.3 V, up to 12 kHz | under 1 mA | as RZ07 | motor stands and holds | floating input | board track | NET GP6; FW main.py:80 |
| RZ10 | GP43, J11.1 (UART0 TX) | R4 (1 k), U2.12 PDN_UART | logic | 3.3 V | under 3 mA | as RZ07 | driver settings from the program do not arrive | boot text goes out at every reset; EN is off then | board track | NET GP43, TMC_UART; S3 (pin 49 U0TXD); AUD P-33 |
| RZ11 | GP44, J11.2 (UART0 RX), used as STOP | R7 (1 k) from J6 chain, C10 (100 nF) | logic | 3.1 V run, 0 V stop | 0.66 mA in the chain | in H 2.48 min, L 0.83 max: run 3.08 V with a contact, about 2.90 V with an opto (0.2 V drop assumed) | low = STOP | input; reads the true state | board track | NET GP44; R160 |
| RZ12 | GP13, J11.3 (IN1, ADC2) | R21 (4.7 k), C11 (100 nF) from J21 | analog | 0 to 3.3 V | 0.33 mA | analog reading 0 to 2.9 V (S3 table 5-6); as a plain switch in H 2.48 min, L 0.83 max | reads 3.3 V or floats: "cut wire" = fault | high by R11 | board track | NET GP13, IN1_C; S3 |
| RZ13 | GP12, J11.4 (IN2, ADC2) | R22 (4.7 k), C12 (100 nF) from J22 | analog | 0 to 3.3 V | 0.33 mA | analog reading 0 to 2.9 V (S3 table 5-6); as a plain switch in H 2.48 min, L 0.83 max | reads 3.3 V or floats: "cut wire" = fault | high by R12 | board track | NET GP12, IN2_C; S3 |
| RZ14 | GP11, J11.5 (IN3, ADC2) | R23 (4.7 k), C13 (100 nF) from J23 | analog | 0 to 3.3 V | 0.33 mA | analog reading 0 to 2.9 V (S3 table 5-6); as a plain switch in H 2.48 min, L 0.83 max | reads 3.3 V or floats: "cut wire" = fault | high by R13 | board track | NET GP11, IN3_C; S3 |
| RZ15 | GP10, J11.6 (IN4, ADC1) | R24 (4.7 k), C14 (100 nF) from J24 | analog | 0 to 3.3 V | 0.33 mA | analog reading 0 to 2.9 V (S3 table 5-6); as a plain switch in H 2.48 min, L 0.83 max | reads 3.3 V or floats: "cut wire" = fault | high by R14 | board track | NET GP10, IN4_C; S3 |
| RZ16 | GP9, J11.7 (fan, now alive pulse) | JP3 pad 2; bridged as made to R35, R36, Q1 gate | logic | 3.3 V | 0.33 mA in R36 | out H 2.64, L 0.33 > Q1 threshold 0.65 to 1.45 V; fully on specified at 2.5 V | high by R36: Q1 stays on = steady, not pulsing = motor feed drops | high by R36: Q1 on | board track | NET GP9, FAN_EN, FAN_G; AO |
| RZ17 | GP8, J11.8 (IN6, ADC1) | R26 (4.7 k), C16 (100 nF) from J26 | analog | 0 to 3.3 V | 0.33 mA | as RZ12 | as RZ12 | high by R16 | board track | NET GP8, IN6_C |
| RZ18 | GP7, J11.9 (LED1) | U3.2, 10 k to GND (R31) | logic | 3.3 V | 0.33 mA | out H 2.64 min, L 0.33 max > U3 in H 2.0, L 0.8 | lamps freeze or go dark; fridge box off | low by R31 | board track | NET GP7 |
| RZ19 | GPIO0 (strapping, boot mode), BOOT button on the module | not on J10 or J11 | (no connection) | 3.3 V | 0 | n/a | n/a | weak pull-up: normal start | module | S3 table 3-1; WS |
| RZ20 | GPIO45 (strapping, flash voltage) | not on J10 or J11 | (no connection) | 3.3 V | 0 | n/a | n/a | 0 at reset | module | S3 table 3-1 |
| RZ21 | GPIO46 (strapping, boot mode and boot text) | not on J10 or J11 | (no connection) | 3.3 V | 0 | n/a | n/a | weak pull-down | module | S3 table 3-1 |
| RZ22 | GPIO19 (USB D-) | USB-C socket of the module only | data | 3.3 V | 40 mA drive | USB, bench only | bench programming not possible | high pulses at power-up | module | S3; bench only, never to the Pi (D-333) |
| RZ23 | GPIO20 (USB D+) | USB-C socket of the module only | data | 3.3 V | 40 mA drive | USB, bench only | as RZ22 | high pulses at power-up | module | S3 |
| RZ24 | GPIO21 | lamp on the module | logic | 3.3 V | UNVERIFIED | UNVERIFIED | module lamp dark | floating | module | WS |
| RZ25 | SPICS0 (flash select) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ26 | SPICLK (flash and memory clock) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ27 | SPIQ (data 1) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ28 | SPID (data 0) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ29 | SPIHD (data 3) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ30 | SPIWP (data 2) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ31 | SPICS1 (extra memory select) | flash and extra memory inside the chip package | (no connection) | VDD_SPI | inside the chip | n/a | program does not run | pull-up | module | S3 table 2-14; none is on J10 or J11 |
| RZ32 | GPIO33 to GPIO37 (5 pins) | not brought out | (no connection) | n/a | 0 | n/a | n/a | weak pull-up on 33 | module | WS: "reserved for Octal PSRAM" |
| RZ33 | Pads GPIO14 to GPIO18, 38 to 42 on the module | not in a socket | (no connection) | n/a | 0 | n/a | n/a | floating | module | WS: 24 pins in all, 18 header positions; which pad is which: picture only, UNVERIFIED. Possible spare pins |

### RD. Rev H board: motor driver module U2 (TMC2209 V1.3), every pin

Module in two 8-pin sockets. Allowed motor voltage 12 to 28 V; 2 A peak; cooling needed above 1.2 A (BTT). Marking V1.3 not confirmed on a part.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RD01 | U2.1 GND | GND | ground | 0 V | motor return, 1.0 A | n/a | pin 7 carries on | 0 V | board track | NET; BTT |
| RD02 | U2.2 VIO | +3V3 | power | 3.3 V | UNVERIFIED | n/a | driver off | 3.3 V | board track | NET; BTT |
| RD03 | U2.3 B2 | J3.2 | power | 24 V chopped | 1.2 A | n/a | motor stalls or shakes | no current | board track | NET; BTT |
| RD04 | U2.4 B1 | J3.1 | power | 24 V chopped | 1.2 A | n/a | as RD03 | no current | board track | NET; BTT |
| RD05 | U2.5 A1 | J3.3 | power | 24 V chopped | 1.2 A | n/a | as RD03 | no current | board track | NET; BTT |
| RD06 | U2.6 A2 | J3.4 | power | 24 V chopped | 1.2 A | n/a | as RD03 | no current | board track | NET; BTT |
| RD07 | U2.7 GND | GND | ground | 0 V | motor return, 1.0 A | n/a | pin 1 carries on | 0 V | board track | NET; BTT |
| RD08 | U2.8 VM | J2.2, C1 (470 uF 35 V) | power | about 23.5 V | 1.0 A | n/a | no motor force | 0 V until the card feeds J2 | board track | NET; BTT |
| RD09 | U2.9 EN | GP4, R3 | logic | 3.3 V | under 1 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | see RZ07 | high: off | board track | NET; BTT |
| RD10 | U2.10 MS1 | +3V3 | logic | 3.3 V | under 1 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | other step size: position wrong | high: 1/16 step with MS2 | board track | NET; BTT |
| RD11 | U2.11 MS2 | +3V3 | logic | 3.3 V | under 1 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | as RD10 | high | board track | NET; BTT |
| RD12 | U2.12 PDN_UART | R4, GP43 | logic | 3.3 V | under 3 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | no program settings | high; effect on hold current UNVERIFIED | board track | NET; BTT |
| RD13 | U2.13 PDN_UART with 1 k (UNVERIFIED) | nothing | (no connection) | n/a | 0 | n/a | n/a | n/a | board track | NET; BTT |
| RD14 | U2.14 CLK | GND | logic | 0 V | under 1 mA | low = own clock (board.py:173) | clock pin floats: UNVERIFIED | 0 V | board track | NET; BTT |
| RD15 | U2.15 STEP | GP6 | logic | 3.3 V | under 1 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | see RZ09 | floating | board track | NET; BTT |
| RD16 | U2.16 DIR | GP5 | logic | 3.3 V | under 1 mA | in H 2.31, L 0.99 (from memory, UNVERIFIED) | see RZ08 | floating | board track | NET; BTT |

### RI. Rev H board: data isolator U4 (ISO7742DWR), every pin

Counted as a working link only, not as a mains barrier: 0.2 mm on the board (R160, D-695).

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RI01 | U4.1 VCC1 | +3V3 | power | 3.3 V | about 3 mA | n/a | link silent | 3.3 V | board track | NET; ISO |
| RI02 | U4.2 GND1 | GND | ground | 0 V | 3 mA | n/a | pin 8 carries on | 0 V | board track | NET; ISO |
| RI03 | U4.3 INA | GP1 | logic | 3.3 V | 10 uA | in H 2.31, L 0.99 < GP1 2.64, 0.33 | output goes high = idle | follows GP1 | board track | NET; ISO |
| RI04 | U4.4 INB (spare) | GND | logic | 0 V | 10 uA | low | output B unused | low | board track | NET; ISO |
| RI05 | U4.5 OUTC | GP2 | logic | 3.3 V | 2 mA | out H 3.0, L 0.3 | board hears nothing | high | board track | NET; ISO |
| RI06 | U4.6 OUTD (spare) | nothing | (no connection) | n/a | 0 | n/a | n/a | low | board track | NET; ISO |
| RI07 | U4.7 EN1 | +3V3 | logic | 3.3 V | 30 uA | high = on; open = on | stays on | on | board track | NET; ISO |
| RI08 | U4.8 GND1 | GND | ground | 0 V | 3 mA | n/a | pin 2 carries on | 0 V | board track | NET; ISO |
| RI09 | U4.9 GND2 | GND_ISO | ground | 0 V of J5 | 3 mA | n/a | pin 15 carries on | 0 V | board track | NET; ISO |
| RI10 | U4.10 EN2 | VISO | logic | 5 V | 20 uA | high = on | stays on | on | board track | NET; ISO |
| RI11 | U4.11 IND (spare) | GND_ISO | logic | 0 V | 10 uA | low | unused | low | board track | NET; ISO |
| RI12 | U4.12 INC | J5.4, R8 (10 k to VISO) | logic | 5 V | 0.5 mA in R8 | in H 3.5, L 1.5 at 5 V | high by R8 = idle | high | board track | NET; ISO |
| RI13 | U4.13 OUTB (spare) | nothing | (no connection) | n/a | 0 | n/a | n/a | low | board track | NET; ISO |
| RI14 | U4.14 OUTA | J5.3 | logic | 5 V | 4 mA | out H 4.6, L 0.4 at 5 V | card hears nothing | high = idle | board track | NET; ISO |
| RI15 | U4.15 GND2 | GND_ISO | ground | 0 V of J5 | 3 mA | n/a | pin 9 carries on | 0 V | board track | NET; ISO |
| RI16 | U4.16 VCC2 | VISO, C19 | power | 5 V | about 3 mA | n/a | link silent, both ways idle high | 5 V when the card feeds J5.1 | board track | NET; ISO |

### RB. Rev H board: lamp buffer U3 (SN74AHCT125), every pin

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RB01 | U3.1 1OE | GND | logic | 0 V | 1 uA | low = on | UNVERIFIED (input floats) | on | board track | NET; AHCT |
| RB02 | U3.2 1A | GP7, R31 | logic | 3.3 V | 1 uA | in H 2.0, L 0.8 < GP7 2.64, 0.33 | low by R31 on GP7 side | low | board track | NET; AHCT |
| RB03 | U3.3 1Y | R33 (330 ohm), J8.2 | logic | 5 V | 8 mA rated; 15 mA into a short (computed) | out H 3.8 at 8 mA (supply 4.5 V), L 0.44 | lamps dark | low | board track | NET; AHCT |
| RB04 | U3.4 2OE | GND | logic | 0 V | 1 uA | low = on | as RB01 | on | board track | NET; AHCT |
| RB05 | U3.5 2A | GP3, R32 | logic | 3.3 V | 1 uA | as RB02 | low | low | board track | NET; AHCT |
| RB06 | U3.6 2Y | R34 (330 ohm), J9.2 | logic | 5 V | 8 mA rated; 15 mA into a short (computed) | as RB03 | brake stays on | low | board track | NET; AHCT |
| RB07 | U3.7 GND | GND | ground | 0 V | 20 mA | n/a | outputs undefined | 0 V | board track | NET; AHCT |
| RB08 | U3.8 3Y | nothing | (no connection) | n/a | 0 | n/a | n/a | low | board track | NET; AHCT |
| RB09 | U3.9 3A | GND | logic | 0 V | 1 uA | low | unused | low | board track | NET; AHCT |
| RB10 | U3.10 3OE | GND | logic | 0 V | 1 uA | low | unused | on | board track | NET; AHCT |
| RB11 | U3.11 4Y | nothing | (no connection) | n/a | 0 | n/a | n/a | low | board track | NET; AHCT |
| RB12 | U3.12 4A | GND | logic | 0 V | 1 uA | low | unused | low | board track | NET; AHCT |
| RB13 | U3.13 4OE | GND | logic | 0 V | 1 uA | low | unused | on | board track | NET; AHCT |
| RB14 | U3.14 VCC | +5V, C17 | power | 5 V | 20 mA | n/a | both outputs dead: brake on, lamps dark | 5 V | board track | NET; AHCT |

### RP. Rev H board: power path, 5 V converter U1 (LMR51430), fan switch Q1

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RP01 | J1.1 | F1 (3 A slow, SMD) | power | 24 V | 1.8 A | n/a | board dead, motor off | 24 V | board track | NET V24; LIFT W18 |
| RP02 | F1 | D1 (SS54, 5 A 40 V), plus side | power | 24 V | 1.8 A; fuse 3 A | n/a | board dead | 24 V | board track | NET V24F |
| RP03 | D1 | VIN: C2, C3, C4, U1.3, U1.5, J2.1 | power | about 23.5 V | 1.8 A | n/a | board dead | 23.5 V; may overshoot above 38 V when plugged live with J2 open (R160-circuit-2) | board track | NET VIN |
| RP04 | J1.2 | GND | ground | 0 V | 1.8 A | n/a | board dead | 0 V | board track | NET GND |
| RP05 | U1.1 GND | GND | ground | 0 V | 3 A | n/a | no 5 V | 0 V | board track | NET; LMR |
| RP06 | U1.2 SW | L1 (6.8 uH), C5 | power | 0 to 24 V, 500 kHz | 3 A | n/a | no 5 V | switching | board track | NET SW |
| RP07 | U1.3 VIN | VIN | power | 23.5 V (4.5 to 36 V, 38 V limit) | about 0.8 A (computed: 15 W at 85 %) | n/a | no 5 V | 23.5 V | board track | NET; LMR |
| RP08 | U1.4 FB | R1 (100 k), R2 (13.7 k) | analog | 0.6 V | 6 uA | sets 4.98 V | open pin: 5 V may rise to VIN, UNVERIFIED | 0.6 V | board track | NET FB; R160 |
| RP09 | U1.5 EN | VIN | logic | 23.5 V | under 1 uA | on above 1.36 V | no 5 V or on by itself: UNVERIFIED | on | board track | NET; LMR |
| RP10 | U1.6 CB | C5 (100 nF) | power | SW + 5 V | small | n/a | no 5 V | charged | board track | NET CB |
| RP11 | L1 | +5V: C6, C7, R1, D2, J7.1, J8.1, J9.1, U3, JP2 pad 3 | power | 4.98 V | 3 A limit for everything on 5 V | n/a | no 5 V | 4.98 V | board track | NET +5V |
| RP12 | +5V | D2 (SS14), JP1 (bridged), Zero 5V | power | 5 to 4.6 V | 0.5 A; D2 1 A | n/a | controller dead | 4.6 V | board track | NET Z5A, ZERO_5V |
| RP13 | Q1.1 gate | R35 (330 ohm), JP3 pad 1, R36 (10 k to 3V3) | logic | 3.3 V | under 1 mA | threshold 0.65 to 1.45 V | gate floats: UNVERIFIED | high: on | board track | NET FAN_G; AO |
| RP14 | Q1.2 source | GND | ground | 0 V | 5 mA | n/a | no pulses: motor feed drops | 0 V | board track | NET |
| RP15 | Q1.3 drain | J7.2, D3 to +5V | logic | 5 V pulled up on the card | 5 mA (1 k to 5 V) | low about 0 V; high by 1 k | no pulses: motor feed drops | low (on) | board track | NET FAN_N; LIFT W62 |
| RP16 | JP2 (open as made; must be bridged pad 2 to 3) | J24.1 | power | 5 V when bridged | 20 mA | n/a | beam has no supply, reads "clear" | open = no voltage | board track | NET VSENS; LIFT W59 |

### RJ. Rev H connectors to the machine card (repeated on 4 boards: track lift, fridge, unloader, wall lift)

J2, J6, J7 and J21 to J26 are the same 2-pin plug; J3 and J5 are the same 4-pin plug. JST XH: 3 A, 22 AWG at most (AUD L-62, JST).

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RJ01 | J2.1 (VIN) | card: SR-1, K-P, K-RUN, 22 ohm | power | 23.5 V | 1.0 A | n/a | motor off | live while the board has 24 V | 0.33 (22), 0.3 m | LIFT W19, 4.1 |
| RJ02 | card | J2.2 (VM) | power | 23.5 V | 1.0 A; 1.1 A while C1 fills | n/a | motor off | 0 V until RESET and permission | 0.33 (22), 0.3 m | LIFT W19 |
| RJ03 | card 5 V | J5.1 (VISO) | power | 5 V | about 3 mA | n/a | board silent on the bus | UNVERIFIED: source of the card's 5 V not in the joined list | size not stated; 0.3 m | LIFT W29; L2 section 7 |
| RJ04 | card 0 V (machine side) | J5.2 (GND_ISO) | ground | 0 V of the machine | 3 mA | n/a | board silent on the bus | 0 V | as RJ03 | LIFT W29 |
| RJ05 | J5.3 (out) | card isolator input | data | 5 V | under 1 mA | out H 4.6, L 0.4 > isolator in H 3.5, L 1.5 (part not chosen) | board silent on the bus | high = idle | as RJ03 | LIFT W29; ISO |
| RJ06 | card isolator output | J5.4 (in) | data | 5 V | 0.5 mA | out not chosen > in H 3.5, L 1.5; MAX485 direct gives H 3.5 min: no margin | board hears nothing: heartbeat rule must act | high by R8 | as RJ03 | LIFT W29; ISO; AUD P-59 |
| RJ07 | J6.1 (3.3 V through R5, 330 ohm) | card: opto "stop relay is on", collector | logic | 3.3 V | 0.66 mA (10 mA into a short) | see RZ11 | low = STOP | dark opto = STOP | 0.20 (24), 0.3 m | LIFT W61; NET STOP_V |
| RJ08 | card: same opto, emitter | J6.2 (R6 4.7 k to GND, R7) | logic | about 2.9 V | 0.66 mA | see RZ11 | low = STOP | 0 V | 0.20 (24), 0.3 m | LIFT W61; NET STOP_C |
| RJ09 | J7.1 (+5V) | card: 1 k pull-up of the K-RUN timer | power | 5 V | 5 mA listed | n/a | timer input low: motor feed drops | 5 V | 0.20 (24), 0.3 m | LIFT W62 |
| RJ10 | J7.2 (Q1 drain) | card: input of the timer 74HC123 | logic | 5 V | 5 mA | out about 0 V and 5 V > timer in H 3.15, L 1.35 at 4.5 V supply (HC123) | no pulses: motor and brake feed drop | low, steady: feed off | 0.20 (24), 0.3 m | LIFT W62; HC123; NET FAN_N |
| RJ11 | J9.1 (+5V) | nothing (pole left empty) | (no connection) | 5 V | 0 | n/a | n/a | live | none | LIFT W63 |
| RJ12 | J9.2 (LED2 through 330 ohm) | card: brake transistor gate, pull-down (3 machines, not the unloader) | logic | 5 V | 1 mA | out H 3.8, L 0.44 > logic level transistor, not chosen | brake stays on | low: brake on | 0.20 (24), 0.3 m | LIFT W63, 3.3 |
| RJ13 | J9.3 (GND) | card 0 V (3 machines, not the unloader) | ground | 0 V | 1 mA | n/a | brake stays on, UNVERIFIED (second path through W18) | 0 V | 0.20 (24), 0.3 m | LIFT W63 |
| RJ14 | J25.1 (IN5) | nothing: JP3 as made cuts it from the controller | (no connection) | 3.3 V by R15 | 0 | n/a | n/a | high | none | NET IN5_C, IN5_G |
| RJ15 | J25.2 (GND) | nothing | (no connection) | 0 V | 0 | n/a | n/a | 0 V | none | NET |

### MP. 24 V to each machine, motors

Four separate floating supplies, none joined. Supply, stop contacts and fuse ahead of the terminal block belong to the stop and track power check.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| MP01 | 24 V supply fridge, 4 A fuse, plus | terminal block fridge, plus | power | 24 V | 2.0 A | n/a | machine dead; brake grips (unloader: spring opens) | 24 V after RESET M | 1.31 (16), 4 to 8 m | LIFT W17, 7.3 |
| MP02 | 24 V supply fridge, minus | terminal block fridge, 0 V | ground | 0 V | 2.0 A | n/a | as the row above | 0 V | 1.31 (16), 4 to 8 m | LIFT W17 |
| MP03 | 24 V supply track lift, 4 A fuse, plus | terminal block track lift, plus | power | 24 V | 3.0 A | n/a | machine dead; brake grips (unloader: spring opens) | 24 V after RESET M | 1.31 (16), 4 to 8 m | LIFT W17, 7.3 |
| MP04 | 24 V supply track lift, minus | terminal block track lift, 0 V | ground | 0 V | 3.0 A | n/a | as the row above | 0 V | 1.31 (16), 4 to 8 m | LIFT W17 |
| MP05 | 24 V supply unloader, 4 A fuse, plus | terminal block unloader, plus | power | 24 V | 1.6 A | n/a | machine dead; brake grips (unloader: spring opens) | 24 V after RESET M | 1.31 (16), 4 to 8 m | LIFT W17, 7.3 |
| MP06 | 24 V supply unloader, minus | terminal block unloader, 0 V | ground | 0 V | 1.6 A | n/a | as the row above | 0 V | 1.31 (16), 4 to 8 m | LIFT W17 |
| MP07 | 24 V supply wall lift, 4 A fuse, plus | terminal block wall lift, plus | power | 24 V | 2.2 A | n/a | machine dead; brake grips (unloader: spring opens) | 24 V after RESET M | 1.31 (16), 4 to 8 m | LIFT W17, 7.3 |
| MP08 | 24 V supply wall lift, minus | terminal block wall lift, 0 V | ground | 0 V | 2.2 A | n/a | as the row above | 0 V | 1.31 (16), 4 to 8 m | LIFT W17 |
| MP09 | terminal block, plus | J1.1 (repeated on 4 boards) | power | 24 V | 1.8 A | n/a | board dead | 24 V | 1.31 (16), 0.3 m | LIFT W18; J1 is a 1.5 mm2 terminal |
| MP10 | terminal block, 0 V | J1.2 (repeated on 4 boards) | ground | 0 V | 1.8 A | n/a | board dead | 0 V | 1.31 (16), 0.3 m | LIFT W18 |
| MP11 | terminal block, plus, 1 A fuse | machine card, 24 V in (repeated on 4 cards) | power | 24 V | under 1 A | n/a | K-P, K-RUN, SR off: machine stops | 24 V | 0.52 (20), 0.3 m | LIFT W18 |
| MP12 | terminal block, 0 V | machine card, 0 V (repeated on 4 cards) | ground | 0 V | under 1 A | n/a | as MP11 | 0 V | 0.52 (20), 0.3 m | LIFT W18 |
| MP13 | J3.1 (B1) | motor, coil B, first end (4 motors: track lift, fridge barrel, unloader, wall lift) | power | 24 V chopped | 1.2 A setting or less; motor rating not known | n/a | motor stalls or shakes, count of steps lost; step pulses go on | no current | 0.33 (22), 1 to 3 m, each coil twisted | LIFT W21; NET; colours of the motor wires not recorded |
| MP14 | J3.2 (B2) | motor, coil B, second end (4 motors: track lift, fridge barrel, unloader, wall lift) | power | 24 V chopped | 1.2 A setting or less; motor rating not known | n/a | motor stalls or shakes, count of steps lost; step pulses go on | no current | 0.33 (22), 1 to 3 m, each coil twisted | LIFT W21; NET; colours of the motor wires not recorded |
| MP15 | J3.3 (A1) | motor, coil A, first end (4 motors: track lift, fridge barrel, unloader, wall lift) | power | 24 V chopped | 1.2 A setting or less; motor rating not known | n/a | motor stalls or shakes, count of steps lost; step pulses go on | no current | 0.33 (22), 1 to 3 m, each coil twisted | LIFT W21; NET; colours of the motor wires not recorded |
| MP16 | J3.4 (A2) | motor, coil A, second end (4 motors: track lift, fridge barrel, unloader, wall lift) | power | 24 V chopped | 1.2 A setting or less; motor rating not known | n/a | motor stalls or shakes, count of steps lost; step pulses go on | no current | 0.33 (22), 1 to 3 m, each coil twisted | LIFT W21; NET; colours of the motor wires not recorded |

### MI. Limit switches, beams and other inputs of the four boards

Two switches on one input: 2.2 k in series, 4.7 k across contact a, 10 k across contact b, 1 %. Volts at the input: shorted 0, both closed 0.60, a open 1.35, b open 1.81, both open 2.07, cut wire 3.3 (recomputed here: the same). Smallest step 0.26 V. The three ladder resistors sit at the switch nearest the board; between a and b runs one more pair (two wires).

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| MI01 | Track lift J21.1 (IN1), 2.2 k at the switch | contact a: bottom | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI02 | Track lift contact a: bottom, second side | contact b: zone switch Z1 (card opto) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI03 | Track lift contact b: zone switch Z1 (card opto), second side | J21.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI04 | Track lift J22.1 (IN2), 2.2 k at the switch | contact a: can on cart | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI05 | Track lift contact a: can on cart, second side | contact b: guard, second contact | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI06 | Track lift contact b: guard, second contact, second side | J22.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI07 | Track lift J23.1 (IN3), 2.2 k at the switch | contact a: top | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI08 | Track lift contact a: top, second side | contact b: zone switch Z2, board contact | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI09 | Track lift contact b: zone switch Z2, board contact, second side | J23.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2.5 m | LIFT 3.3, W53 |
| MI10 | Track lift J26.1 (IN6), 2.2 k at the switch | contact a: feed live (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI11 | Track lift contact a: feed live (card opto), second side | contact b: permission (K-P rest contact) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI12 | Track lift contact b: permission (K-P rest contact), second side | J26.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI13 | Fridge J21.1 (IN1), 2.2 k at the switch | contact a: barrel HOME, second contact | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI14 | Fridge contact a: barrel HOME, second contact, second side | contact b: LOAD | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI15 | Fridge contact b: LOAD, second side | J21.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI16 | Fridge J22.1 (IN2), 2.2 k at the switch | contact a: door closed, second contact | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI17 | Fridge contact a: door closed, second contact, second side | contact b: can waiting | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI18 | Fridge contact b: can waiting, second side | J22.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI19 | Fridge J23.1 (IN3), 2.2 k at the switch | contact a: outlet jammed | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI20 | Fridge contact a: outlet jammed, second side | contact b: track lift cart at bottom (card opto) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI21 | Fridge contact b: track lift cart at bottom (card opto), second side | J23.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2 m | LIFT 3.3, W52 |
| MI22 | Fridge J24.2 (IN4), 2.2 k at the switch | contact a: HOME copy (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W58; on J24 the signal is pole 2, GND pole 3, pole 1 stays empty |
| MI23 | Fridge contact a: HOME copy (card opto), second side | contact b: feed live (card opto) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W58; on J24 the signal is pole 2, GND pole 3, pole 1 stays empty |
| MI24 | Fridge contact b: feed live (card opto), second side | J24.3 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W58; on J24 the signal is pole 2, GND pole 3, pole 1 stays empty |
| MI25 | Unloader J21.1 (IN1), 2.2 k at the switch | contact a: left plate open (K-C1 rest contact) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W55 |
| MI26 | Unloader contact a: left plate open (K-C1 rest contact), second side | contact b: right plate open (K-C2 rest contact) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W55 |
| MI27 | Unloader contact b: right plate open (K-C2 rest contact), second side | J21.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W55 |
| MI28 | Unloader J22.1 (IN2), 2.2 k at the switch | contact a: left plate in | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI29 | Unloader contact a: left plate in, second side | contact b: right plate in | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI30 | Unloader contact b: right plate in, second side | J22.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI31 | Unloader J23.1 (IN3), 2.2 k at the switch | contact a: closed end | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI32 | Unloader contact a: closed end, second side | contact b: REL, second contact | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI33 | Unloader contact b: REL, second contact, second side | J23.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 3 m | LIFT 3.3, W54 |
| MI34 | Unloader J26.1 (IN6), 2.2 k at the switch | contact a: feed live (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI35 | Unloader contact a: feed live (card opto), second side | contact b: permission (K-P rest contact) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI36 | Unloader contact b: permission (K-P rest contact), second side | J26.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI37 | Wall lift J21.1 (IN1), 2.2 k at the switch | contact a: bottom | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 2 m | LIFT 3.3, W56 |
| MI38 | Wall lift contact a: bottom, second side | contact b: top (card opto behind top A) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 2 m | LIFT 3.3, W56 |
| MI39 | Wall lift contact b: top (card opto behind top A), second side | J21.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 2 m | LIFT 3.3, W56 |
| MI40 | Wall lift J22.1 (IN2), 2.2 k at the switch | contact a: empty by lever (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W56 |
| MI41 | Wall lift contact a: empty by lever (card opto), second side | contact b: empty by beam (card opto) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W56 |
| MI42 | Wall lift contact b: empty by beam (card opto), second side | J22.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W56 |
| MI43 | Wall lift J23.1 (IN3), 2.2 k at the switch | contact a: hand clear (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m; 2 m | LIFT 3.3, W56 |
| MI44 | Wall lift contact a: hand clear (card opto), second side | contact b: tray sensor (transistor to 0 V) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m; 2 m | LIFT 3.3, W56 |
| MI45 | Wall lift contact b: tray sensor (transistor to 0 V), second side | J23.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m; 2 m | LIFT 3.3, W56 |
| MI46 | Wall lift J26.1 (IN6), 2.2 k at the switch | contact a: feed live (card opto) | analog | 3.3 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire: 3.3 V = fault | 3.3 V by 10 k until read | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI47 | Wall lift contact a: feed live (card opto), second side | contact b: permission (K-P rest contact) | analog | under 2.1 V | 0.3 mA | analog 0.60 to 2.07 V, inside 0 to 2.9 V; cut wire 3.3 V reads as full scale | cut wire = fault | as above | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI48 | Wall lift contact b: permission (K-P rest contact), second side | J26.2 (GND) | ground | 0 V | 0.3 mA | n/a | cut wire = fault | 0 V | 0.20 (24), 0.3 m | LIFT 3.3, W57 |
| MI49 | Wall lift J24.2 (IN4) | guard, second contact | contact | 3.3 V | 0.33 mA | in H 2.48 min, L 0.83 max: closed 0 V, open 3.3 V | reads "guard open" | high by R14 | 0.20 (24), 2 m | LIFT 3.3, W58 |
| MI50 | Wall lift guard, second contact | J24.3 (GND) | ground | 0 V | 0.33 mA | n/a | reads "guard open" | 0 V | 0.20 (24), 2 m | LIFT W58 |
| MI51 | Fridge J26.1 (IN6) | thermistor 10 k | analog | 3.3 V; 1.65 V at 25 degC (computed) | 0.17 mA | analog; inside 0 to 2.9 V down to about -15 degC (E) | 3.3 V: reads very cold; must be taken as a fault | high by R16 | 0.20 (24), 2 m | LIFT W57; AUD L-75 |
| MI52 | Fridge thermistor | J26.2 (GND) | ground | 0 V | 0.17 mA | n/a | as the row above | 0 V | 0.20 (24), 2 m | LIFT W57 |
| MI53 | Track lift J24.1 (5 V through JP2) | beam 2167 "can on train", receiver red | power | 5 V | 20 mA or less; receiver share UNVERIFIED | n/a | beam reads "clear": the train is released only on "broken beam seen", so no false release | nothing until JP2 is bridged | 0.20 (24), 2.5 m | LIFT W59; A2167 |
| MI54 | Track lift J24.2 (IN4) | beam "can on train", receiver white (open collector) | logic | 3.3 V by 10 k | 0.33 mA; can sink 100 mA | out L near 0 V (figure not on the page), H 3.3 V > in H 2.48 min, L 0.83 max | reads "clear": the train is released only on "broken beam seen", so no false release | high = clear | 0.20 (24), 2.5 m | LIFT W59; A2167 |
| MI55 | Track lift J24.3 (GND) | beam "can on train", receiver black | ground | 0 V | 20 mA | n/a | as the rows above | 0 V | 0.20 (24), 2.5 m | LIFT W59; colour black from a picture caption |
| MI56 | Track lift card 5 V | beam "can on train", sender plus | power | 5 V | 20 mA | n/a | beam reads "broken" all the time: found at rest | UNVERIFIED: card 5 V source | 0.20 (24), 2.5 m | LIFT W59; A2167 (20 mA at 5 V) |
| MI57 | Track lift card 0 V | beam "can on train", sender minus | ground | 0 V | 20 mA | n/a | as the row above | 0 V | 0.20 (24), 2.5 m | LIFT W59 |
| MI58 | Unloader J24.1 (5 V through JP2) | beam 2167 "can between plates", receiver red | power | 5 V | 20 mA or less; receiver share UNVERIFIED | n/a | beam reads "clear": reads "no can" | nothing until JP2 is bridged | 0.20 (24), 2.5 m | LIFT W59; A2167 |
| MI59 | Unloader J24.2 (IN4) | beam "can between plates", receiver white (open collector) | logic | 3.3 V by 10 k | 0.33 mA; can sink 100 mA | out L near 0 V (figure not on the page), H 3.3 V > in H 2.48 min, L 0.83 max | reads "clear": reads "no can" | high = clear | 0.20 (24), 2.5 m | LIFT W59; A2167 |
| MI60 | Unloader J24.3 (GND) | beam "can between plates", receiver black | ground | 0 V | 20 mA | n/a | as the rows above | 0 V | 0.20 (24), 2.5 m | LIFT W59; colour black from a picture caption |
| MI61 | Unloader card 5 V | beam "can between plates", sender plus | power | 5 V | 20 mA | n/a | beam reads "broken" all the time: found at rest | UNVERIFIED: card 5 V source | 0.20 (24), 2.5 m | LIFT W59; A2167 (20 mA at 5 V) |
| MI62 | Unloader card 0 V | beam "can between plates", sender minus | ground | 0 V | 20 mA | n/a | as the row above | 0 V | 0.20 (24), 2.5 m | LIFT W59 |
| MI63 | Wall lift card 5 V | tray sensor 2167, receiver red | power | 5 V | 20 mA or less | n/a | reads "empty" by mistake: accepted only if the last can broke the beam | 5 V | 0.20 (24), 2 m | LIFT W60, 3.3; A2167 |
| MI64 | Wall lift card 0 V | tray sensor, receiver black | ground | 0 V | 20 mA | n/a | as above | 0 V | 0.20 (24), 2 m | LIFT W60, 3.3; A2167 |
| MI65 | Wall lift card 5 V | tray sensor, sender plus | power | 5 V | 20 mA | n/a | reads "not empty": lift waits | 5 V | 0.20 (24), 2 m | LIFT W60, 3.3; A2167 |
| MI66 | Wall lift card 0 V | tray sensor, sender minus | ground | 0 V | 20 mA | n/a | reads "not empty": lift waits | 0 V | 0.20 (24), 2 m | LIFT W60, 3.3; A2167 |

### ML. Lamp strips, FLOW panel, relay box (socket J8)

Lamp data: WS2812 type, high needs 0.7 of the lamp supply = 3.5 V at 5 V (from memory, UNVERIFIED). Track lift strip: 202 lamps in one chain; the program holds the current at 1.2 A (main.py:86).

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| ML01 | Track lift J8.1 (+5V) | lamp strip, +5 V | power | 5 V | 1.2 A by program; 0.2 A idle; 12 A if all full (computed 202 x 60 mA) | n/a | lamps dark | 5 V | 0.33 (22) | LIFT W64; FW main.py:62-89 |
| ML02 | Track lift J8.2 (330 ohm) | lamp strip, data in | data | 5 V | under 1 mA | out H 3.8 at 8 mA > in H 3.5, L 1.5 | lamps freeze or dark | low | 0.33 (22) | LIFT W64; AHCT |
| ML03 | Track lift J8.3 (GND) | lamp strip, 0 V | ground | 0 V | 1.2 A | n/a | lamps dark or wrong; current may find the data wire | 0 V | 0.33 (22) | LIFT W64 |
| ML04 | lamp strip, data out (last lamp) | FLOW panel, data in | data | 5 V | under 1 mA | lamp out against panel in: panel type not recorded, UNVERIFIED | panel dark | low | 0.20 (24) | LIFT W64, 3.3 |
| ML05 | lamp strip, 0 V | FLOW panel, 0 V (data reference) | ground | 0 V | data return; see gap list | n/a | panel flickers | 0 V | 0.20 (24) | LIFT W64 |
| ML06 | terminal block track lift, 1 A fuse, plus | FLOW panel converter, 24 V in | power | 24 V | 0.3 A | n/a | panel dark | 24 V | 0.52 (20), 1 m | LIFT W39 |
| ML07 | terminal block track lift, 0 V | FLOW panel converter, 0 V in | ground | 0 V | 0.3 A | n/a | panel dark | 0 V | 0.52 (20), 1 m | LIFT W39 |
| ML08 | FLOW panel converter, 5 V out | FLOW panel, +5 V | power | 5 V | 1.1 A (E); converter 1.5 A or more | n/a | panel dark | 5 V | 0.82 (18), short | LIFT W39 |
| ML09 | FLOW panel converter, 0 V out | FLOW panel, 0 V | ground | 0 V | 1.1 A | n/a | return would go through the thin data 0 V (ML05) | 0 V | 0.82 (18), short | LIFT W39 |
| ML10 | Wall lift J8.1 (+5V) | tower lamps, +5 V | power | 5 V | 0.4 A with the board, on the 24 V sum (E); lamp count not recorded | n/a | lamps dark | 5 V | 0.33 (22) | LIFT W64, 7.3 |
| ML11 | Wall lift J8.2 (330 ohm) | tower lamps, data in | data | 5 V | under 1 mA | as ML02 | lamps dark | low | 0.33 (22) | LIFT W64 |
| ML12 | Wall lift J8.3 (GND) | tower lamps, 0 V | ground | 0 V | as ML10 | n/a | lamps dark | 0 V | 0.33 (22) | LIFT W64 |
| ML13 | Fridge J8.1 (+5V) | nothing (box takes data and 0 V only) | (no connection) | 5 V | 0 | n/a | n/a | live | none | LIFT W64 |
| ML14 | Fridge J8.2 (330 ohm) | relay box, trigger | logic | 5 V | up to 15 mA (computed) | out H 3.8 at 8 mA > box not chosen | box off: fridge warms | low: box off | 0.20 (24), 1 to 3 m | LIFT 3.3, W64 |
| ML15 | Fridge J8.3 (GND) | relay box, 0 V | ground | 0 V | 15 mA | n/a | box off | 0 V | 0.20 (24) | LIFT W64 |
| ML16 | Unloader J8.1 (+5V) | nothing | (no connection) | 5 V | 0 | n/a | n/a | live | none | L2 section 3 |
| ML17 | Unloader J8.2 | nothing | (no connection) | 5 V logic | 0 | n/a | n/a | low | none | L2 section 3 |
| ML18 | Unloader J8.3 (GND) | nothing | (no connection) | 0 V | 0 | n/a | n/a | 0 V | none | L2 section 3 |
| ML19 | Unloader J9.2 (LED2) | nothing (free) | (no connection) | 5 V logic | 0 | n/a | n/a | low | none | LIFT 3.3 |
| ML20 | Unloader J9.3 (GND) | nothing (free) | (no connection) | 0 V | 0 | n/a | n/a | 0 V | none | LIFT 3.3 |

### CB. Order station BOS-1 (perfboard, built; not yet tested with the Pi)

Same controller module as Rev H. Own 5 V supply. Its link to the Pi has no socket and no isolator in the Phase 1 plan: see gaps.

| Id | From | To | Kind | Voltage | Worst current | Levels at both ends | Broken wire | At reset or start | Wire | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| CB01 | Wall outlet | 5 V supply of the station (line and neutral, plug-in) | power | 120 V AC | 0.05 A (computed from 0.5 A at 5 V) | n/a | station dark | on | own plug; model not recorded | AUD L-79 |
| CB02 | 5 V supply, plus | perfboard 5V IN | power | 5 V | 0.5 A (E); supply 1 A or more | n/a | station dark | 5 V | soldered, size not recorded | AUD L-79, P-41 |
| CB03 | 5 V supply, minus | perfboard GND | ground | 0 V | 0.5 A | n/a | station dark | 0 V | soldered, size not recorded | AUD L-79 |
| CB04 | 5 V, D2 | Zero pin 5V | power | about 4.6 V | 0.1 A (E) | n/a | station dark | 4.6 V | perfboard wire | AUD P-41 |
| CB05 | GND | Zero pin GND | ground | 0 V | 0.1 A | n/a | station dark | 0 V | perfboard wire | AUD P-41 |
| CB06 | 5 V | reader PN532, VCC | power | 5 V | 0.10 A (E); hut figure 0.181 A peak | n/a | "READER FAULT", ring dim red | 5 V | 6-wire lead, size not recorded | B1R; OVAL 4.3 |
| CB07 | GND | reader, GND | ground | 0 V | 0.10 A | n/a | as CB06 | 0 V | 6-wire lead | B1R |
| CB08 | GP1 (SCK) | reader, SCK | data | 3.3 V, 1 MHz | under 1 mA | out H 2.64 min, L 0.33 max > reader 3.3 V input, 100 ohm in series (PN3); thresholds UNVERIFIED | as CB06 | 60 us low, then input | 6-wire lead | B1; PN3 |
| CB09 | reader, MISO | GP2 | data | 3.3 V | under 1 mA | 3.3 V output > in H 2.48 min, L 0.83 max | as CB06 | input | 6-wire lead | B1; PN3 |
| CB10 | GP4 (MOSI) | reader, MOSI | data | 3.3 V | under 1 mA | as CB08 | as CB06 | floating input | 6-wire lead | B1; PN3 |
| CB11 | GP5 (SS) | reader, SS | logic | 3.3 V | under 1 mA | as CB08 | as CB06 | floating input | 6-wire lead | B1; PN3 |
| CB12 | GP6, 220 or 330 ohm | lamp ring (24 lamps), data in | data | 3.3 V | under 1 mA | out H 2.64 min > in H 0.7 x 4.2 = 2.94 V: not guaranteed (lamp figure from memory, UNVERIFIED); works on the bench | ring freezes or dark | floating input | perfboard wire | B1; AUD P-42 |
| CB13 | 5 V, D1 | lamp ring, +5 V | power | about 4.2 V | 0.30 A by program | n/a | ring dark | 4.2 V | perfboard wire | AUD P-42 |
| CB14 | GND | lamp ring, 0 V | ground | 0 V | 0.30 A | n/a | ring dark | 0 V | perfboard wire | AUD P-42 |
| CB15 | GP7 (UART1 TX) | serial adapter, RXD | data | 3.3 V, 9600 baud | under 1 mA | out H 2.64 min, L 0.33 max > adapter 3.3 V input (not chosen) | taps do not arrive; red flashes after 4 s | input: adapter sees a floating wire | size not recorded, 5 m at most | B1P |
| CB16 | serial adapter, TXD | GP8 (UART1 RX) | data | 3.3 V | under 1 mA | adapter must be 3.3 V > in H 2.48 min, L 0.83 max; a 5 V adapter would exceed the pin (limit 3.6 V) | offline pulse after 3.5 s, taps ignored | input | size not recorded | B1P |
| CB17 | GND | serial adapter, GND | ground | 0 V | signal return | n/a | link dead or errors | 0 V | size not recorded | B1P |
| CB18 | serial adapter, 5 V or 3.3 V pin | nothing | (no connection) | 5 or 3.3 V | 0 | n/a | n/a | live | none | B1P: must stay open |
| CB19 | isolator 5 (none left), USB-A, VBUS | serial adapter, USB, VBUS | power | 5 V | 0.10 A limit; adapter not chosen | n/a | no orders from the station; KITT LINK orders go on | enumerates after the Pi starts | not chosen | D-503; AUD L-11 |
| CB20 | isolator 5 (none left), USB-A, D- | serial adapter, USB, D- | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | no orders from the station; KITT LINK orders go on | enumerates after the Pi starts | not chosen | D-503; AUD L-11 |
| CB21 | isolator 5 (none left), USB-A, D+ | serial adapter, USB, D+ | data | 3.3 V | signal | out H 2.8, L 0.3; in H 2.0, L 0.8 (USB full speed, from memory, UNVERIFIED) | no orders from the station; KITT LINK orders go on | enumerates after the Pi starts | not chosen | D-503; AUD L-11 |
| CB22 | isolator 5 (none left), USB-A, GND | serial adapter, USB, GND | ground | 0 V | 0.10 A | n/a | no orders from the station; KITT LINK orders go on | enumerates after the Pi starts | not chosen | D-503; AUD L-11 |
| CB23 | isolator 5 (none left), USB-A, shell | serial adapter, USB, shell | ground | 0 V | 0.10 A | n/a | no orders from the station; KITT LINK orders go on | enumerates after the Pi starts | not chosen | D-503; AUD L-11 |

## Table 3. Gaps

### Parts used in a design that are on no list, or have no type

| # | Gap |
|---|---|
| G1 | **Machine card, 5 V.** Part 2 of the lift design gives each card its own 24 V to 5 V converter. The joined design has no such part and no wire for it; its only converter is the one for the FLOW panel. J5.1, the 74HC123, the beam senders and the tray sensor all need this 5 V. If it came from J7.1, that lead is listed at 5 mA only. |
| G2 | **Station bus.** No type for the Pi adapter or the isolated part on the cards. The two 120 ohm resistors and any bias resistors are on no list. With both ends terminated and nobody sending, the state between A and B is not defined; MAX485 is fail-safe for open inputs only. |
| G3 | **Order station.** Its USB adapter is not chosen, it needs a fifth isolator (4 ordered, all 4 in use at full size), and it has no socket in the Phase 1 USB plan. The other way, address 7 on the station bus, needs a 3.3 V bus part, a plug and a program change; none exists. |
| G4 | **Hub.** Self-powered hub and its supply are in no parts list with a type, and the supply is in no mains tree. |
| G5 | **Rev H parts list.** The controller module is on neither parts list of the board. The number of controller and driver modules in hand is not recorded; the V1.3 mark is not confirmed. |
| G6 | **Ladder resistors** for the shared inputs (16 sets, 48 resistors) are on no list. |
| G7 | **Lamp strip, tower lamps, FLOW panel:** no type, no sheet, no count except 202 lamps; the panel's number of lamps is not recorded, yet it extends the chain the program must know. |
| G8 | **Drive.** The HAT+ takes 2230 and 2242 only. The length of the drive in hand is not recorded. |
| G9 | **Isolator covers and standoffs:** the oval counted 3 sets, Phase 1 uses 4 isolators. |
| G10 | **5 V supply of the light bar** (psu_acc) is not chosen and is in no Phase 1 mains or GFCI list. |

### Pins, sockets and names used twice, or needed and not assigned

| # | Gap |
|---|---|
| G11 | **GP9** has three uses on paper: fan output (as made), input IN5 (after a jumper change), alive pulse (lift design). J25 is dead while GP9 drives J7. A fan can no longer be fitted. |
| G12 | **GP3 / J9** has three uses on paper: brake (lift design), FLOW panel (AUD P-43), shaft lamp strips (`main.py`:87). GP3 is also a strapping pin; harmless unless a fuse in the chip is burnt. |
| G13 | **GP43** sends the driver settings and also the chip's boot text at every reset. The motor is off then (EN high). |
| G14 | **GP44** is the UART0 input and the STOP input. |
| G15 | **All 18 socket pins of the controller are taken.** Pads for GPIO14 to 18 and 38 to 42 exist on the module but reach no socket. |
| G16 | **Hut 0:** the stop design needs two status inputs and names no pins. The call card takes D30, A6, A7. D17 and D24 are out of the wiring but the program and the system drawing still use them. |
| G17 | **Pi socket 4** carries the hub; the older port plan (AUD) gave that hub 7 or more devices and put hut 0 on its own socket. |
| G18 | **Isolator 4** has two owners: the order station (D-686) and hut 0 (SYS D7). |
| G19 | **Wire numbers W70 and W71** each name two different wires: lamp leads of the call card in the lift design; master buttons and loop supply in the stop design. |

### Wires without a plug, or with a plug that fits elsewhere

| # | Gap |
|---|---|
| G20 | Lift design W67 and W68 end at hut 0 on screw terminals. The Mega and its shield have pin headers; no terminal board is listed. |
| G21 | FLOW panel ("own plug"), lamp strips ("own plugs"), motors ("own plug or T"): no connector named. |
| G22 | Order station: no plug named for the 3-wire lead, the 5 V leads or the 6-wire reader lead. |
| G23 | Card side of J5 (W29): screw terminal, wire size not given. J5 and J3 are the same plug: a swap puts motor voltage on the data link. |
| G24 | J2, J6, J7, J21, J22, J23, J25, J26 are one plug. Any closed switch in J2 bypasses the stop. |
| G25 | Hub supply, light bar and lamps of hut 0: no connector and no wire size recorded. |
| G26 | The data 0 V to the FLOW panel (0.20 mm2, 24 AWG) lies in parallel with the panel's own 0 V. If the thick 0 V breaks, 1.1 A returns through the thin wire and J8.3. No fuse sees it. |

### Files that disagree

| # | Gap |
|---|---|
| G27 | **J5 pin table.** `PI_PROTOCOL.md` and `main.py` (PR #189): 1 GND, 2 TX, 3 RX, 4 STOP, wired to the Pi header. Rev H as ordered: 1 supply, 2 GND, 3 out, 4 in, never to the header (D-267). A lead made from the old table feeds the isolator backwards. |
| G28 | **What links to the Pi.** Rev H README, table row 1, and `board.py` line 6: USB-C. README further down, and D-333: J5 only. |
| G29 | **Speed.** Program 115,200 baud; station bus 19,200; order station 9,600. |
| G30 | **Input lists.** `main.py`: IN1 bottom, IN2 can on cart, IN3 top, IN4 can on train, IN6 reset, each a plain switch. Lift design: two switches per input, no reset. Part 2 and the joined design also differ (waiting place, Z1, "cart at bottom"). |
| G31 | **Pull-ups.** `main.py` switches the controller's own pull-ups on. The two-switch input needs them off, or every level moves up. |
| G32 | **Motor at start.** `main.py`:128 sets the driver on at program start. Lift and stop designs: off until RESET and an order. |
| G33 | **J24 on the track lift and unloader.** The input table shows the beam as contact b of a shared input; the wire list (W59) shows a plain 3-wire beam. No file says whether the three ladder resistors are fitted there; the program needs one answer. |
| G34 | **5 V converter.** `main.py`:85 says 3.2 A; maker: 3 A. |
| G35 | **Motor current.** "1.2 A or less" does not say RMS or peak. The module maker gives 2 A peak for V1.3 and a trimmer rule where RMS is peak divided by 1.41. Motor rating unknown. |
| G36 | **Settings by data line.** The program never writes to the driver, so the trimmer sets the current. Lift test B31 needs a lower current by program. |
| G37 | **Number of Rev H in Phase 1.** First check 6 to 9 (hatches included); lift design 4, fallback 6 (hatches have magnets, no motor). |
| G38 | **Pi USB plan.** AUD: isolators to command station, CAN, hut 0, and four J5 adapters on a hub. SYS and lift design: command station, CAN, station bus, hub with keyboard and hut 0. The second is newer. |
| G39 | **Station bus plug.** Older bus plan (PR #122, by AUD L-113): RJ45. SYS and lift design: 3-pole screw plug. |
| G40 | **Terminal order of the CAN adapter.** The maker's page read today gives CAN_L, CAN_H, GND, +5 V. AUD and OVAL record a second order on the same page. |
| G41 | **Isolator chip.** Older records: ADuM3160. Maker's schematic by AUD: ADuM4160 with ADuM5000. |
| G42 | **Keyboard.** Wired (OVAL item 21), wireless receiver in hand (CHK row 16), lead 5 m (SYS D7) against 3 m for low speed USB (CHK). |
| G43 | **Lead without 5 V.** OVAL 0.5 m, stop design W78 1 m. |
| G44 | **System drawing in the repo.** `kitt-system.toml` still shows the Pi feeding the Mega over USB, a 12 V command station supply, no isolator, no CAN adapter, no station bus, no Rev H. |
| G45 | **Station bus addresses.** 7 is the order station in SYS; the lift design lists 1 to 6 only. |
| G46 | **Stops.** ES6 at the order station is in the stop design; the lift design has no ES6. |

### Not read or not known

| # | Gap |
|---|---|
| G47 | TMC2209 chip sheet: input levels, highest motor voltage, behaviour of PDN_UART and of the chip without motor voltage. Module maker's page has none of these. |
| G48 | Lamp data (WS2812 type): input level and current per lamp. From memory only. |
| G49 | USB, HDMI, CAN and RS-485 driver levels: from memory of the standards. |
| G50 | CAN adapter: draw behind a 0.10 A isolator, listen only, 120 ohm switch, isolation. |
| G51 | Pi total current with the old drive; cooler current; whether the HAT+ takes 5 V from the header. |
| G52 | Screen: 2 or 3 prong cord. With 3 prongs the Pi's 0 V is earthed through the HDMI shield. |
| G53 | JST XH and Phoenix terminal sheets: figures taken from AUD, not read today. |
| G54 | Wire sizes in all bought USB, HDMI and network leads. |
| G55 | Shared inputs on GP11 to GP13 (second converter of the chip), with the motor running: lift test B2. |

## Fable check

2026-12-25, on paper only: nothing powered, bought, flashed or connected, no port opened. One verdict for each row id of tables 1 and 2. OK = works as listed. CHANGE = works only with the change named. NOT POSSIBLE = cannot work as listed. UNVERIFIED = cannot be decided from the sources or a maker's sheet. A verdict on a wire of one lead is given once, on the row where the cause sits; the other wires of that lead are OK.

**Counts.** 457 ids checked (54 parts, 403 connections). OK 344 (parts 24, connections 320). CHANGE 51 (14, 37). NOT POSSIBLE 5 (0, 5). UNVERIFIED 57 (16, 41).

**Limits of this check, plainly.** The Rev H board files (net list, board script, parts list) and the program of PR #189 are not in the local copy, so every NET and FW row was checked against the list itself, the board review R160 and the chip sheets, not against the files. OK on such a row means: the pin exists, can do the job, and levels and currents fit, if the net is as listed.

### Sheets opened today, and not

| Sheet | Result |
|---|---|
| ISO7742 (chip maker, SLLSEP4) | opened, text read: input high 0.7 of the supply; output high supply less 0.4 V at 4 mA (5 V) and less 0.3 V at 2 mA (3.3 V); output high when the input side is dead (type without F). The list is right |
| Driver module manual, V1.2 (module maker) | opened, text read: pin order of both rows as in table RD; 4.75 to 28 V; 2 A RMS, 2.8 A peak; trimmer as shipped 1.2 V = 0.9 A. It is the V1.2 manual; none found for V1.3 |
| M.2 HAT+ page (maker) | opened: 2230 and 2242; up to 3 A; fits with the maker's cooler; silent on where its 5 V comes from |
| Controller module page (maker) | opened: lamp on GPIO21; regulator 0.8 A; 3.7 to 6 V on the 5V pin; TX GPIO43, RX GPIO44; GPIO33 to 37 not brought out. Pin order of the two rows is in a picture only; whether the 5V pin is joined to the USB feed is not stated |
| TMC2209 chip sheet | not reachable: the chip maker's site gave no answer in 3 tries, the older address forwards to it |
| ADuM4160 | not reachable today (same site). Cached text of an earlier fetch read: full speed and low speed only |
| Fuse 0452003 | not reachable (the maker's site refused) |
| JST XH | file opened, text not readable (font) |
| ESP32-S3 v2.2, LMR51430, one maker's small switch sheet | not fetched again; cached text of an earlier fetch searched for single figures only |
| SN74AHCT125, AO3400A, SS54, SS14, 1N4148WS, coil L1, screw terminal, PCA9685, beam pair, PN532 guide, MAX485, lamp strips, CAN adapter, hub, keyboard, supplies | not opened by me |

### Verdicts

**Parts H01 to H54.** OK: H01 to H03, H05, H08, H10, H16 to H18, H20, H24 to H28, H33 to H38, H43 to H44, H49.
- H02 OK, note: needed, not optional: with a weaker supply the USB sockets get 0.6 A in all and three isolators take 0.9 A.
- H24 OK, note: A6 and A7 work as digital pins on this board.
- H37 OK, note: ratings from memory, sheets not opened.
- H38 OK, note: sheet not reachable (maker's site refused). Inrush of C1 through 22 ohm is far below what a 3 A slow fuse takes (computed).
- H04 UNVERIFIED: length not recorded; the HAT+ takes 2230 and 2242 only (maker's page, opened). Not tested since the fault.
- H06 UNVERIFIED: which fan is not recorded. The maker's cooler fits under the HAT+ (maker's page, opened); a fan from the old case may not. Current not published.
- H07 UNVERIFIED: cord with 2 or 3 pins not recorded: it decides whether the 0 V of the Pi is earthed (CP45).
- H09 CHANGE: 5 needed if the order station stays on USB, 4 ordered. Output limit 0.10 A: the draw of the CAN adapter and of the RS-485 adapter must be measured before use. ADuM4160 sheet not reachable today.
- H11 UNVERIFIED: works only if the USB chip of the command station is fed from the board and not from the lead; the part file says 3.3 V but not from which rail. Length 0.5 m or 1 m not settled.
- H12 CHANGE: 4 sets, not 3. Nylon only.
- H13 CHANGE: must be a hub with its own supply, type chosen, that cannot feed back into the Pi. A hub fed from the Pi may give 0.10 A a socket; isolator 4 takes 0.30 A. The old hub declares 0.10 A and its supply is unknown.
- H14 CHANGE: a low speed keyboard lead ends at 3 m; the place needs 4 to 5 m (SYS 5.4). Use a full speed hub near the keyboard on a 5 m lead, or the wireless set, and choose the type.
- H15 UNVERIFIED: listen only, draw behind a 0.10 A isolator, 120 ohm switch and terminal order are on no maker's page. With one node alone and the Pi only listening nobody confirms frames: a bench stage needs two nodes.
- H19 UNVERIFIED: not chosen. It drives two 120 ohm ends (60 ohm) and bias: 25 to 40 mA while sending plus its chip, behind a 0.10 A isolator. Must be measured.
- H21 CHANGE: add to a list, with two bias resistors at one point (about 560 to 680 ohm to 5 V and to 0 V of the bus), or use receivers that read an idle line as high.
- H22 UNVERIFIED: not chosen. It must switch direction by itself (J5 has no direction pin), give at least 4.0 V high into J5.4, and read an idle line as high. MAX485 alone does none of the three.
- H23 CHANGE: needed and missing in the joined design (G1). Without it J5.1, the timer, the beam senders and the tray sensor have no 5 V.
- H29 CHANGE: not chosen and in no mains list. The bar needs 0.05 A: the 5 V pin of hut 0 can give it (0.6 W in its regulator at 9 V, computed), then no extra supply.
- H30 CHANGE: usable only with the known changes: socket holes of U2 are 0.8 mm (H39); back print of the pin names is mirrored; JP2 bridged on two boards; nylon standoffs (copper 0.2 mm from the holes); J5 only behind a rated isolator (D-695); no stop in hardware on the board, the card does it. Quantity 10 covers 4 to 6.
- H31 CHANGE: add to the parts list: 4 and spares. All 18 socket pins are taken. The USB-C socket is bench only: the 5 V pin is joined to the USB feed with no diode (audit), so a powered board feeds a computer plugged into it.
- H32 UNVERIFIED: chip sheet not reachable (chip maker's site gave no answer in 3 tries). Module maker's manual for V1.2 opened: 4.75 to 28 V, 2 A RMS, default 0.9 A. At 24 V the margin is 4 V before any energy from a falling load (RD08). V1.3 mark and number in hand not confirmed. Heat sink needed above 1.2 A.
- H39 CHANGE: the two 1x8 sockets must have tails under 0.7 mm across or they do not enter the 0.8 mm holes: measure before buying. Connector sheet opened, text not readable.
- H40 UNVERIFIED: model, rated current and coil pairs not recorded; the trimmer of the driver cannot be set without them.
- H41 UNVERIFIED: not chosen. Its voltage with no load must stay under about 25 V because the driver module ends at 28 V.
- H42 CHANGE: two faults. Count: 16 in hand, 4 for turnouts, 33 to 43 needed. Type: a 5 A contact of silver needs about 160 mA at 5 V to stay clean; even a gold contact is given for 1 mA (one maker's sheet, cached text). The board inputs give 0.3 mA at 3.3 V. Use low level contacts and test (B12).
- H45 CHANGE: values leave no margin in the worst case (see MI04). On no list.
- H46 UNVERIFIED: type not recorded. 202 lamps can ask for 12 A; only the program holds 1.2 A.
- H47 UNVERIFIED: type and count not recorded.
- H48 UNVERIFIED: type, count and state not recorded.
- H50 UNVERIFIED: not chosen. The trigger must switch at 3.8 V and under 8 mA through 330 ohm. Its mains side has no rows here.
- H51 CHANGE: lamp ring data: 2.64 V sent against 2.94 V needed, not guaranteed; add a 5 V buffer stage or accept it after a test over temperature. Link to the Pi: see CB19.
- H52 UNVERIFIED: model not recorded.
- H53 CHANGE: needs a fifth isolator and a type with 3.3 V levels and a serial number; none exists (CB19).
- H54 UNVERIFIED: not chosen.

**CP.** OK: CP01 to CP21, CP23 to CP24, CP29 to CP44, CP46 to CP49, CP51 to CP52.
- CP23 OK, note: the HAT+ uses this header for its own supply and identity pins; nothing of the layout.
- CP22 UNVERIFIED: the maker's page (opened today) does not say whether the HAT+ takes its 5 V from the header or the ribbon.
- CP25 to CP28 UNVERIFIED: which fan is not recorded; current not published.
- CP45 UNVERIFIED: earths the 0 V of the Pi if the screen has a 3-pin cord; not recorded.
- CP50 UNVERIFIED: cord not recorded.

**CU.** OK: CU01 to CU05, CU10 to CU15, CU17 to CU18, CU20 to CU25, CU31 to CU35, CU39 to CU52.
- CU31 OK, note: 0.10 A holds only for a hub with its own supply (CU36).
- CU48 OK, note: if the 9 V supply fails, hut 0 asks for more than 0.10 A and sags: treat as a lost hut, not as a fallback.
- CU06 to CU09 UNVERIFIED: see H11. The switch of isolator 1 must stand on full speed.
- CU16, CU19 UNVERIFIED: draw of the CAN adapter against the 0.10 A limit: not published, measure.
- CU26 to CU30 UNVERIFIED: adapter not chosen; see H19.
- CU36 to CU37 CHANGE: the hub supply must exist and be chosen (H13).
- CU38 CHANGE: lead length, see H14.

**CC.** OK: CC03 to CC05, CC07 to CC16.
- CC07 OK, note: pins 1 and 2 are one twisted pair, 3 and 6 another, in a standard lead: good.
- CC01 to CC02 UNVERIFIED: terminal order has two versions; read it on the unit.
- CC06 UNVERIFIED: how the 120 ohm is switched in is on no page.

**CS.** OK: CS04 to CS12.
- CS01 to CS03 UNVERIFIED: adapter not chosen (H19).
- CS13 to CS14 CHANGE: ends without bias leave the idle line undefined: stray characters. Add bias or fail-safe receivers (H21). Resistors on no list.

**CH.** OK: CH01 to CH11, CH13 to CH29, CH32 to CH34.
- CH33 OK, note: the program holds the pin high inside (kitt_mega.ino:505).
- CH12 CHANGE: see H29.
- CH30 to CH31 CHANGE: no pin assigned. Assign two free digital pins and enter them in the pin map (which pins are free was not checked by me). No terminal board for these wires is listed (G20).

**RZ.** OK: RZ01 to RZ05, RZ08 to RZ09, RZ11, RZ15, RZ17 to RZ33.
- RZ01 OK, note: see H31 for the USB-C socket.
- RZ11 OK, note: level computed again: 3.08 V with a contact, 0.37 V worst when open with the pin's own pull-up. The program must not use this pin as its console input.
- RZ06 CHANGE: one pin, three uses on paper (brake, panel, shaft lamps). Where the brake is fitted the program must not send lamp data on it.
- RZ07 CHANGE: the program switches the driver on at start (main.py:128, by the list); it must stay off until RESET and an order. The 60 us low pulse at power-up is harmless.
- RZ10 UNVERIFIED: boot text of the chip goes into the driver's data pin at every reset, and the idle high level may switch off the lower holding current (more heat). Needs the chip sheet (not reachable).
- RZ12 to RZ14 UNVERIFIED: second converter of the chip: works only with the radio off; test B2. The pins exist and are analog inputs.
- RZ16 CHANGE: three uses on paper; settle it as alive pulse. The pulse must be made in the main loop of the program, never by a timer or PWM unit of the chip, or a hung program keeps the motor feed in. At reset the output is steady: safe.

**RD.** OK: RD01 to RD07, RD09 to RD11, RD13 to RD16.
- RD03 OK, note: module pin order checked against the module maker's manual (V1.2).
- RD08 UNVERIFIED: module limit 28 V (maker's manual, opened). D1 blocks current back to the supply, so a falling or pushed load charges C1 (35 V) with nothing to limit it; chip limit not read. Measure before a loaded run.
- RD12 UNVERIFIED: as RZ10.

**RI.** OK: RI01 to RI16.

**RB.** OK: RB01 to RB14.

**RP.** OK: RP01 to RP02, RP04 to RP10, RP12 to RP15.
- RP03 CHANGE: never plug 24 V in live with J2 open (peak above the 38 V limit of U1 possible). Switch the supply on at its mains side, J2 closed by the card.
- RP11 UNVERIFIED: 3 A is the chip limit, not what this board can carry for long. My estimate: 1.8 A (lamps 1.2 A and controller) gives about 1 W in a very small chip, 55 to 90 degC above the room; plan with 2 A. Not measured; thermal figure from memory.
- RP16 CHANGE: bridge JP2 pad 2 to 3 on the track lift and unloader boards only, before the beam is plugged in.

**RJ.** OK: RJ02, RJ04 to RJ05, RJ07 to RJ15.
- RJ07 OK, note: the opto must not keep more than 0.4 V at 0.66 mA.
- RJ12 OK, note: transistor with a threshold under 2 V; not chosen.
- RJ01 CHANGE: J2 is the same 2-pin plug as J6, J7 and the inputs: a switch lead in J2 joins the motor feed past the stop. Key it or use another colour and a cover.
- RJ03 CHANGE: the card has no 5 V source in the joined design (H23).
- RJ06 CHANGE: the card part must give at least 4.0 V high; the input needs 3.5 V and MAX485 guarantees 3.5 V: no margin (thresholds confirmed in the isolator sheet, opened today).

**MP.** OK: MP01 to MP12.
- MP13 to MP16 UNVERIFIED: motor type, coil pairs and wire colours not recorded. A motor lead pulled while the driver is on can destroy the driver.

**MI.** OK: MI02 to MI03, MI05 to MI06, MI08 to MI09, MI11 to MI12, MI14 to MI15, MI17 to MI18, MI20 to MI21, MI23 to MI24, MI26 to MI27, MI29 to MI30, MI32 to MI33, MI35 to MI36, MI38 to MI39, MI41 to MI42, MI44 to MI45, MI47 to MI55, MI57 to MI60, MI62, MI64, MI66.
- MI51 OK, note: the program must treat under 0.1 V (short) and above 2.9 V (cut) as faults.
- MI53 OK, note: needs RP16.
- MI01, MI19, MI37 CHANGE: as MI04. The opto sits in place b, which is the right place: the levels move up by 0.1 to 0.15 V, the steps stay.
- MI04 CHANGE: two switches on one input: the smallest step is 0.26 V; converter error (about 0.05 V), 3.3 V rail (2 %) and resistors add to about 0.13 V each way at the upper levels (my sum, estimate), so the worst case has no margin. Teach the five levels on each board at commissioning, or one switch per input. Contacts: low level type (H42).
- MI07, MI13, MI16, MI25, MI28, MI31 CHANGE: as MI04.
- MI10 CHANGE: as MI04, and worse: an opto is not a plain contact, it keeps 0.1 to 0.2 V. As contact a (not at 0 V) it lifts "a closed, b open" from 1.81 V to 1.86 to 1.90 V against 2.07 V for both open: step 0.17 to 0.21 V (computed). Put the opto in place b; where both are optos, teach the levels with the optos in place or use a second input.
- MI22, MI40 CHANGE: as MI10: both are optos, a swap does not help.
- MI34, MI46 CHANGE: as MI10: swap, K-P contact as a, opto as b.
- MI43 CHANGE: as MI10: opto as a, sensor transistor as b; a swap is not possible (the sensor can only be b).
- MI56, MI61, MI63, MI65 CHANGE: the 5 V of the card has no source (H23).

**ML.** OK: ML01 to ML03, ML05 to ML09, ML13, ML16 to ML20.
- ML01 OK, note: a lamp fault pulls down the 5 V of the controller too; the board restarts, motor off.
- ML05 OK, note: 1.1 A through this wire after a break of the thick 0 V is within what the wire and the plug carry.
- ML04 UNVERIFIED: panel type not recorded; it is fed from another 5 V than the strip.
- ML10 to ML12 UNVERIFIED: lamp type and count not recorded.
- ML14 to ML15 UNVERIFIED: box not chosen (H50).

**CB.** OK: CB01 to CB11, CB13 to CB18.
- CB12 CHANGE: see H51.
- CB19 to CB23 NOT POSSIBLE: there is no fifth isolator (4 ordered, 4 in use), no adapter is chosen and the Pi has no free socket except on the hub. Without an isolator this link would join the 0 V of the station to the Pi, which D-267 and D-451 forbid. Buy one more, or move the station to address 7 of the station bus (needs a bus part and a program change).

### Rows that are missing from the list

| # | Missing |
|---|---|
| M1 | **Clock module.** One was ordered with the isolators (D-687). It has no part row, no wires and no place. On the Pi it would sit on the 40-pin header, where D-267 allows nothing of the layout. The Pi has its own clock with a battery socket. |
| M2 | **Station bus, inside each card.** No rows for bus A and B to the transceiver, its direction control, its isolated supply, or the bias resistors. J5 carries send and receive only. |
| M3 | **Driver module, top side.** The trimmer sets the motor current (the program never writes to the driver, G36): no row, no value, no motor rating. Fault output and index output unused: no rows. Heat sink: no part row. |
| M4 | **Rev H fixing.** Four holes with ground copper 0.2 mm from the edge and the unfused 24 V pad of F1 about 4.2 to 4.8 mm from one hole (R160): nylon standoffs and screws are on no list. |
| M5 | **Hub sockets 3 and 4** and the supply socket of the hub: no rows. The order station's adapter would need one. |
| M6 | **Pi, other sockets.** Second screen socket, two camera and display sockets, battery socket, power button pads, service serial socket, PoE pins: not listed as open, although the list says every pin is accounted for. Whether the Pi supply has an earth pin is not stated, so no row says whether the 0 V of the Pi is earthed. |
| M7 | **Hut 0.** D0 and D1 (the serial link to the Pi through the board's own USB chip) have no row. No terminal board for the call card and stop wires (G20). |
| M8 | **Fridge relay box, mains side** (120 V in and out): no rows in this list; to be confirmed in the track power check. |
| M9 | **Brake leads and the 22 ohm filling resistor** on the card are named in rows RJ01, RJ02 and RJ12 but have no rows of their own here; they belong to the lift check. |

### Not checked

- Rev H board files and the programs of PR #189 (not in the local copy): no net, pin number or program line was read by me.
- The physical audit, the stop design, parts 1, 3 and 4 of the lift design: not opened. Lift design: section 3.3 to 3.6 and the wire rows only. System file: section 5.4 only. Oval file: section 4.4, items 13a to 19 and the CAN pin order only.
- The report drawings (`signal-parts`, `build_*.py`) and `hardware/wiring/*.toml`: not opened; no check that the drawings match this list.
- Table 3 (gaps G1 to G55): used, not checked one by one.
- USB, HDMI, CAN and RS-485 levels: standards from memory. HDMI pin order agrees with my memory, no sheet.
- Lengths, voltage drop on board tracks, heat of the driver and of the 5 V converter: estimates only, nothing measured.
- The node side of the CAN sockets, supplies behind contactors, stop circuits, brakes: other checks.
