> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# Test oval, area C: the Pi side and hut 0 (whole-system fact file)

Written 2026-12-23 (Vancouver) for D-683 and D-685. Desk check only: nothing bought, wired, flashed or powered. Read: main at 53ca07c (CLAUDE.md, docs/om, hardware/wiring, hardware/parts, kitt, firmware/arduino/kitt_mega, services, deploy); decisions.md to D-687; handoff/stakeholder-report-tasks.md; system-review.md (physical audit, item J, P5 items); the review files named in the task; maker pages and documents listed in section 15. A figure marked UNVERIFIED was not read from the maker or measured; what must be checked is given beside it. "Audit" means review/physical-audit-2026-12-22.md, which is a starting point and is corrected here where newer facts differ.

## 1. Verdict for this area

The Pi side and hut 0 **do not yet form a system that works when built exactly as written**. Nothing found is physically impossible to fix, and every fix is small, but eight points stop it as decided today (section 10). In short:

1. The Pi, its supply, a psu_mega, a psu_acc, a USB hub, the CAN gateway, the VBUS-open lead and the BOS-1 adapter are **not on any order** (section 9). Only the four isolators and four Micro USB cables are ordered.
2. The isolator to command station lead must have VBUS open, and no such stock cable is chosen. With a stock cable the isolator's 100 mA feeds the CSB1 logic rail.
3. The Adafruit 2107 holds its host-side pull-up on whenever it is powered (PIN tied to VDD2, read from the maker's schematic). A device that is powered **after** the Pi, or power-cycled later, may never enumerate without a re-plug or a software reset. No start-up order or recovery step is written anywhere.
4. The CAN gateway takes its whole supply from about 97 mA and its draw is not published. It may not run behind a 2107.
5. Six USB devices (four isolators, keyboard, mouse) need four Pi sockets.
6. psu_mega "7 to 12 V" (main) and "7.5 to 9 V" (audit) are both too loose: 7.5 V leaves about 0.1 V to the Mega's USB switch-over point, and 12 V overheats the regulator with the planned loads. 9 V regulated is the one value that works.
7. Main still wires the BD20s to hut 0 (D24 to D29) while D-587 puts them on the turnout Megas. Only 3 BD20s are owned for 6 blocks.
8. The fixed device names of D-545 are not built, and the command station's USB chip has no serial number to key on.

What is sound on paper: every device behind an isolator is a full-speed USB device the 2107 can pass; the Pi's USB current limit holds with the 27 W supply even with all four isolators at full load; no conductor joins two 0 V domains in this area except through an isolator, provided the rules in section 6 are kept.

## 2. Parts table

State: IN HAND, ORDERED, APPROVED (not ordered or order not recorded), NOT CHOSEN.

| # | Part | State | Power input | Data ports used | Source |
|---|---|---|---|---|---|
| C-1 | Raspberry Pi 5 16 GB (PI-01, D-401) | APPROVED; order not recorded (finances.md F-2) | USB-C, 5 V 5 A with PD | 4 USB-A host; micro-HDMI; Wi-Fi client (D-544); 40-pin header unused (D-267) | D-401; https://www.raspberrypi.com/documentation/computers/raspberry-pi.html |
| C-2 | Raspberry Pi 27 W USB-C supply | APPROVED "unless the old supply passes H6" (D-401; Q-131 open) | 100 to 240 V AC, US Type A plug | Output 5.1 V 5.0 A (25.5 W) on a fixed 1.2 m 17 AWG lead | https://www.raspberrypi.com/products/27w-power-supply/ |
| C-3 | M.2 HAT+ (new) with the old NVMe SSD (BIWIN CE430T5D100-512G), after H6 | HAT APPROVED; SSD IN HAND, H6 not done | From the Pi; HAT "up to 3A to connected M.2 devices" | PCIe FFC | https://www.raspberrypi.com/products/m2-hat-plus/ ; inventory.toml item nvme |
| C-4 | Active Cooler (old, after H6) | IN HAND, H6 not done | 5 V from the Pi FAN header; shares the USB limit | 4-pin fan header | https://www.raspberrypi.com/products/active-cooler/ ; Pi documentation (fan shares the USB limit) |
| C-5 | Adafruit 2107 USB isolator, 4 | ORDERED from adafruit.com (D-686, D-687, finances F-12) | Host VBUS; isolated 5 V 100 mA | Upstream Micro-B (maker page: connector changed from Mini to Micro in 2018, SMT port since December 2023), downstream USB-A; speed switch | https://www.adafruit.com/product/2107 ; maker schematic (section 15) |
| C-6 | USB-A to Micro-B cable, 4 (Adafruit 592, about 1 m) | ORDERED | n/a | Pi socket to each isolator | https://www.adafruit.com/product/592 |
| C-7 | Lead, isolator #1 to command station: USB-A to USB-C with VBUS open | NOT CHOSEN (D-686: "not chosen yet") | n/a | D+, D-, GND only | section 10, CW-1 |
| C-8 | Lead, isolator #2 to hut 0 Mega: USB-A to USB-B | IN HAND (old cable, carried the fault path: inspect or replace, inventory cable_usb_mega) | n/a | standard, VBUS connected | inventory.toml |
| C-9 | DSD TECH SH-C30G USB to CAN (D-400) | NOT ORDERED (order list line 23, price unverified) | USB only, through its own isolated DC-DC; current not published | USB Type B (1 m cable supplied); 4-pin 5.0 mm terminal | https://www.deshide.com/product-details_SH-C30G.html |
| C-10 | Hut 0 Arduino Mega 2560 (genuine, USB id 2341:0042) with sensor shield v1.3 | IN HAND; pin test passed 2026-12-16 (PR #146); runs mega_pin_test, not kitt_mega (H4) | Barrel jack X1, 5.5 x 2.1 mm centre positive | USB-B (ATmega16U2), 115200 | hardware/parts/arduino-mega-2560.toml; inventory.toml item mega |
| C-11 | psu_mega (hut 0 Mega supply) | NOT CHOSEN (Q-132 deferred) | 120 V AC | DC to the Mega barrel jack | inventory.toml item psu_mega |
| C-12 | psu_acc (5 V for EPICAC LEDs and the temperature bar board) | NOT CHOSEN | 120 V AC | 5 V; its 0 V joins the Mega 0 V | inventory.toml item psu_acc |
| C-13 | Track-power lamps, 3 LEDs with 220 ohm on D33, D32, D31 | IN HAND (seen working 2026-12-11) | Mega pins | n/a | test-track.toml W009 to W017 |
| C-14 | Pi temperature bar, PCA9685 at 0x43, OE on D5 | NOT BUILT (planned; breakout not chosen) | psu_acc | I2C D20/D21 | inventory.toml item pi_temp_board |
| C-15 | EPICAC lights (about 56 LEDs) and driver | NOT BUILT; driver not chosen (MAX7219 on D50 to D53, or PCA9685 at 0x58 to 0x5B) | psu_acc | SPI or I2C | inventory.toml items epicac_* ; docs/epicac.md |
| C-16 | NCE BD20 block detectors | 3 IN HAND (D-341: "3 owned"); 3 more needed for 6 blocks; purchase waits for the D-378 bench check | none for LOGIC; 5 to 12 V on terminal 4 only for the LED or relay output | terminal 2 LOGIC open collector, terminal 1 GND | NCE BD-20 manual (section 15), read in full |
| C-17 | Grove 125 kHz reader on D17 | IN HAND; to be removed (D-341, D-516) | Mega 5 V | Serial2 | kitt-system.toml |
| C-18 | Keyboard and mouse | IN HAND: Logitech wireless on one Unifying receiver (98 mA), H6 not done; wired set NOT CHOSEN (PQ-118 waits for the report, D-544 (4)) | USB bus power | USB HID | inventory.toml items unifying_rx, keyboard, mouse |
| C-19 | Display, EDID "AVC VTF-6510" | IN HAND; H6 not done; power cord type unknown | own mains cord | HDMI; needs a micro-HDMI to HDMI cable | inventory.toml item display |
| C-20 | USB hub | IN HAND: Genesys 05e3:0610, 4 ports, own supply unknown, H6 not done. New self-powered hub NOT CHOSEN (D-667: waits for the report) | unknown | USB 2.0 | hardware/parts/usb-hub-genesys-0610.toml |
| C-21 | BOS-1 link: isolator #4, then an FTDI or CP2102N class USB to 3.3 V serial adapter (D-545), 3 wires to BOS-1 | isolator ORDERED; adapter NOT CHOSEN; BOS-1 hardware not final (PR #189, D-311) | adapter from isolator VBUS; BOS-1 on its own 5 V supply | TX, RX, GND, 9600 8N1 | audit L-11; D-503, D-520 |
| C-22 | DS3231 clock (Adafruit 3013), 1 | ORDERED (F-12) | n/a here | For node street lamps (D-555), not a hut 0 part as decided | finances.md F-12 |

## 3. The four isolators

Facts read from the maker's schematic file (github.com/adafruit/Adafruit-USB-Isolator-PCB, "Adafruit USB Isolator.sch", parts and nets read 2026-12-23): U1 ADuM4160 (data), U2 ADuM5000 (isolated power); downstream USB-A VBUS is tied **directly** to the ADuM5000 output (net AVCC) with no switch, fuse or diode; U1 PIN is tied to VDD2; switch SW1 sets SPU and SPD together; schematic notes "Limited to 100mA supply" and "Full speed, set SPU/SPD high". The schematic is the older Mini-B revision; the product page says the connector is now Micro-B. The boards as received must be inspected.

| Isolator | Pi side | Device side | Device USB chip and speed | SW1 | VBUS on the device lead | What the device draws from the 100 mA |
|---|---|---|---|---|---|---|
| #1 | Pi socket, USB-A to Micro-B (C-6) | Command station CSB1 J114 USB-C | CH340C, 1a86:7523, full speed | Full | **Open** (CW-1) | 0 mA with VBUS open. Board LED about 3 mA ((5 V - about 2 V) / 1 kohm, R5 and D1 on the schematic) |
| #2 | Pi socket, USB-A to Micro-B | Hut 0 Mega USB-B | ATmega16U2, 2341:0042, full speed | Full | Connected (standard cable) | About 0 mA while the barrel jack holds VIN above the switch-over point (section 5). With psu_mega off: the whole Mega, estimated 75 mA plus one lamp 8.2 to 14.5 mA, against about 97 mA: not workable (SF-3) |
| #3 | Pi socket, USB-A to Micro-B | SH-C30G USB-B | STM32F072C8T6, candleLight gs_usb, full speed | Full | Connected (it is the adapter's only supply) | UNVERIFIED, not published (CW-4) |
| #4 | Hub or Pi socket | FTDI or CP2102N adapter, then 3 wires to BOS-1 | full speed | Full | Connected to the adapter only; the adapter's VCC pin is **not** wired to BOS-1 | Adapter only; UNVERIFIED until the adapter is chosen (class figure about 15 to 25 mA, not read) |

The booster CSB1 has no isolator and no USB lead to the Pi or to any computer on the layout (docs/om/installation.md; audit L-14). The four turnout Megas have no USB lead to the Pi (audit L-16).

Ratings read: ADuM5000 "2500 V rms for 1 minute per UL 1577", 100 mA maximum isolated output, up to 500 mW (Analog Devices data as shown at https://www.radiolocman.com/datasheet/data.html?di=508103 ; analog.com itself did not answer). ADuM4160: described by Analog Devices as the 5 kV version of the ADuM3160 (search result summary only, UNVERIFIED: read the ADuM4160 data sheet, Table of insulation ratings). The weaker part sets the barrier: **2.5 kV rms for 1 minute**, component level. Board creepage is not read. decisions.md D-686 says the isolation rating is not on the shop page; that is still true of the shop page.

Speed: the ADuM4160 "works at a fixed USB transmission speed, either low speed or full speed" and both sides must be set the same (Analog Devices UG-043, section "Speed selection"). A low-speed device (many keyboards and mice) will not work behind an isolator set to full speed, so keyboard and mouse never go behind one.

## 4. Pi power and USB budget

Limits read from the Raspberry Pi documentation: USB peripheral limit "1.6A (600mA if using a 3A power supply)"; recommended supply 5.0 A; typical bare-board active current 800 mA; "The fan connector pulls from the same current limit as USB peripherals"; low-voltage detection below 4.63 V (plus or minus 5 %).

Isolator input current. ADuM5000 efficiency "up to 33%" (search result summary of the Analog Devices data sheet; the data sheet's IDD1 table was not read, UNVERIFIED). At full isolated load: 5 V x 0.100 A = 0.50 W out; 0.50 W / 0.33 = 1.52 W in; 1.52 W / 5 V = **0.30 A** per isolator. Light-load input current is UNVERIFIED (read ADuM5000 data sheet IDD1 at no load, or measure with an inline USB meter).

| Budget | Limit | Load, worst case | Sum | Verdict |
|---|---|---|---|---|
| Pi USB and fan, 27 W supply | 1.60 A | 4 isolators x 0.30 A = 1.20 A; keyboard 0.10 A and mouse 0.10 A (USB low-power ceiling each; the old receiver reports 98 mA) = 0.20 A; Active Cooler UNVERIFIED (product page gives no current; the case fan is "approximately 60 mA") | 1.40 A + cooler | Works if the cooler takes 0.20 A or less. Measure the cooler |
| Same, first power-on (2 isolators) | 1.60 A | 2 x 0.30 = 0.60 A; 0.20 A HID; cooler | 0.80 A + cooler | Works |
| Same with a 3 A supply | 0.60 A | 2 isolators at full load = 0.60 A, before keyboard and fan | over | **Does not work.** The 27 W supply (or a supply the Pi reports as 5 A) is required, not optional |
| Pi input | 5.0 A (5.1 V, 25.5 W) | USB and fan capped at 1.6 A; leaves 5.0 - 1.6 = 3.4 A for the board and the SSD. Board typical 0.8 A; board maximum and SSD draw not read | not summed | UNVERIFIED: read the SSD label or data sheet; run the Pi under load and read `vcgencmd pmic_read_adc` |
| Each 2107 isolated side | 100 mA less about 3 mA LED | see section 3 | n/a | #1 and #2 work; #3 unverified; #4 works with any adapter under about 90 mA |

Placement limit: the 27 W supply's lead is 1.2 m, so the Pi sits within 1.2 m of an outlet or power bar.

SSD fit: the M.2 HAT+ takes M-key 2230 and 2242 only (maker page). The old SSD's size and the old adapter are not recorded (inventory item nvme, "adapter that is not identified"). UNVERIFIED: measure the SSD. How the HAT+ is powered (header 5 V pins or FFC) is not on the product page; D-267 was written for layout wiring, and a Raspberry Pi HAT is not a layout link, but Ron should record that reading (audit PA-53).

## 5. Hut 0: supply, pins, loads

### 5.1 psu_mega voltage (arithmetic)

Facts from hardware/parts/arduino-mega-2560.toml (Arduino schematic MEGA2560_Rev3e, ST LD1117 data sheet): the switch-over comparator compares VIN/2 with 3.3 V, so the board leaves USB power only when the VIN net is above about 6.6 V (derived, threshold not published); the barrel jack reaches VIN through diode D1; LD1117S50 dropout up to 1.1 V at 100 mA; junction to ambient 110 C/W, so (125 - 40) / 110 = 0.77 W at 40 C ambient (repo derivation).

D1's drop is taken as 0.8 V (UNVERIFIED; measure jack to VIN pin on the bench).

| Jack voltage | VIN net (jack - 0.8) | Margin to 6.6 V switch-over | Regulator drop (VIN - 5.0) | Current allowed at 0.77 W | Verdict |
|---|---|---|---|---|---|
| 7.5 V | 6.7 V | 0.1 V | 1.7 V (needs 1.1 V) | 0.77 / 1.7 = 0.45 A | **Not robust**: 0.1 V from joining the isolator's VBUS to the 5 V rail; any adapter sag crosses it |
| 9.0 V | 8.2 V | 1.6 V | 3.2 V | 0.77 / 3.2 = 0.24 A | **Works** |
| 12.0 V | 11.2 V | 4.6 V | 6.2 V | 0.77 / 6.2 = 0.12 A | Works only under 0.12 A; fails with the temperature bar on the Mega's 5 V (0.146 A, below) |

Hut 0 load on the Mega's 5 V regulator: Mega board itself estimated 75 mA (UNVERIFIED, measure); one track-power lamp lit, 8.2 to 14.5 mA (test-track.toml); sum about 0.09 A. Heat at 9 V: 3.2 V x 0.09 A = 0.29 W, against 0.77 W. If the temperature bar board (about 56 mA, docs/epicac.md) were fed from the Mega's 5 V instead of psu_acc: 0.09 + 0.056 = 0.146 A, 3.2 x 0.146 = 0.47 W at 9 V (works), 6.2 x 0.146 = 0.91 W at 12 V (does not).

**Recommended psu_mega: a regulated 9 V DC, 1 A, certified (cUL, CSA or cETL), two-prong (no earth pin) plug-in adapter, 5.5 x 2.1 mm plug, centre positive.** "Regulated" matters: an unregulated 9 V adapter can read 12 V or more at this light load.

### 5.2 psu_acc

5 V regulated, two-prong, certified. Size once the EPICAC driver and LED count are chosen: 56 LEDs x 5 mA (docs/epicac.md plan) = 0.28 A, plus the bar 0.056 A = 0.34 A; docs/epicac.md names a 5 V 2 A supply. Its 0 V joins the Mega 0 V (inventory.toml), so it belongs to the hut 0 domain and **must not also feed anything at a turnout node** (section 6, rule R-3). The item's own title, "5 V driver and servo supply (LED driver boards, servos)", and docs/om/products.md row "5 V, 5 A plug-in accessory supply: servos, relay coils, turnout controller loads" describe one supply for both; that would join hut 0's 0 V to the node 0 V.

### 5.3 Hut 0 pins in use (kitt_mega 2, merged, not flashed)

| Pin | Use | State |
|---|---|---|
| D0, D1 | USB serial to the Pi, 115200 | as built |
| D17 (RX2) | Grove reader | to be removed (D-341) |
| D24 | BD20 LOGIC for B1, internal pull-up | in firmware; contradicts D-587 (CW-7) |
| D25 to D29 | BD20 LOGIC for B2 to B6 | proposed on main only |
| D31, D32, D33 | yellow, red, green track-power lamps through 220 ohm | as built |
| D20, D21, D5 | I2C and OE to the bar's PCA9685 at 0x43 | proposed |
| D50 to D53 or 0x58 to 0x5B, D44 | EPICAC driver options | proposed, owner's choice open |
| D18, D19 | kept free | |

No pin conflict found in what is assigned. I2C addresses held on hut 0's bus per inventory.toml: 0x40, 0x41 (signal boards, superseded by D-320 and D-421), 0x42, 0x43, 0x58 to 0x5B, and the PCA9685 all-call 0x70.

## 6. BD20 detectors: where each one is

| Block | Track | District (D-440, D-567) | Read by, as decided (D-587 PQ-115 (a)) | Read by, on main today | Detector in hand |
|---|---|---|---|---|---|
| B1 | west curve, T1 and T4 | command station main | a turnout Mega, on CAN | hut 0 D24 (firmware) | 1 of the 3 owned (bench test passed 2026-12-16, PR #148) |
| B2 | east curve, T2 and T3 | command station main | a turnout Mega, on CAN | hut 0 D25 (proposed) | from the 3 owned |
| B3 | north main | booster A1 or A2 (split not decided) | a turnout Mega, on CAN | hut 0 D26 (proposed) | from the 3 owned, or none |
| B4 | north bypass | booster A1 or A2 | a turnout Mega, on CAN | hut 0 D27 (proposed) | none |
| B5 | south main | booster A1 or A2 | a turnout Mega, on CAN | hut 0 D28 (proposed) | none |
| B6 | south bypass | booster A1 or A2 | a turnout Mega, on CAN | hut 0 D29 (proposed) | none |

- **On hut 0 as decided: none.** D-587 is later than D-541 (6) and answers it: "BD20 detectors on the turnout Megas, reported on CAN". Item J proposes inputs D32 and D33 on each turnout Mega (2 x 4 = 8 inputs for 6 detectors); which node reads which block is not allocated (D-456 says only "the box nearest its block's feeder").
- B3 to B6 are on the booster's districts, so under D-630 they are not commissioned until the Pi has proof of those districts.
- BD20 facts read from the NCE manual: "requires no direct electrical connection to the track"; LOGIC is open collector with no pull-up, rated 10 mA at 12 V, sensitivity specified with a 10 kohm pull-up to 5 V and 0.47 uF; terminal 4 (5 to 12 V) is needed only for the LED or relay output; one turn trips at 8 mA; at most 4 turns with a 5 A booster. No isolation voltage is given.
- Consequences: an open, unplugged or unpowered LOGIC lead reads CLEAR on any board (main-audit AUD-C1-01); the Mega's internal pull-up is 20 to 50 kohm, not the 10 kohm the sensitivity table assumes, so an external 10 kohm and 0.47 uF are needed (audit L-50).
- Block light 1 hangs on the BD20's terminals 3 and 4, and terminal 1 is the 0 V of both LOGIC and the lamp. So light 1's supply must come from the board that reads that BD20 (inventory.toml item block_light_b1_1). With the BD20s on the nodes, light 1 is a node load, not a hut 0 load.

## 7. 0 V domains and every link that crosses between two

| Domain | What is joined in it | Earthed? |
|---|---|---|
| [E] mains earth | outlet earth, power bar earth | yes |
| [P] Pi | Pi 0 V and USB shells; 27 W supply output; host side of all four isolators; hub and its supply output; keyboard and mouse; HDMI shield and the display's signal ground | Only through the display, if its cord is three-prong (unknown, H6), or through a three-prong hub adapter. The 27 W supply has a two-blade Type A plug (maker page); whether its output is isolated from earth is not stated on the page, UNVERIFIED but implied by the plug |
| [T1] command station track | isolator #1 device side, CSB1 0 V, its 15 V supply negative, its rails | must float (D-327) |
| [T2] booster track | booster 0 V and rails; joined to [T1] whenever a wheel bridges a district gap | must float |
| [H] hut 0 | isolator #2 device side, Mega 0 V, shield, psu_mega negative, psu_acc negative, lamps, bar board, EPICAC | must float (D-327) |
| [G] gateway USB side | isolator #3 device side, SH-C30G USB side | floats |
| [C] CAN island | SH-C30G CAN side ("isolated GND"), Cat5e, ISO1042 bus sides | floats |
| [N] turnout nodes | the four turnout Megas and the 12 V supply | floats |
| [B] BOS-1 | isolator #4 device side, adapter, BOS-1 board and its 5 V supply | should float |

| Link | From | To | Barrier | Rating read | Verdict |
|---|---|---|---|---|---|
| X-1 Pi to command station | [P] | [T1] | 2107 #1 | 2.5 kV rms 1 min (ADuM5000); board creepage not read | Works with the VBUS-open lead |
| X-2 Pi to hut 0 | [P] | [H] | 2107 #2 | same | Works |
| X-3 Pi to gateway | [P] | [G] | 2107 #3 | same | Works if the gateway runs on about 97 mA (CW-4) |
| X-4 gateway internal | [G] | [C] | SH-C30G isolation | none published (maker page: "do not connect to PC GND") | Unrated; second barrier in series with X-3 |
| X-5 Pi to BOS-1 | [P] | [B] | 2107 #4 | same as X-1 | Works; 3-wire lead, adapter VCC pin not connected |
| X-6 HDMI | [P] | display, maybe [E] | none (intended) | n/a | Works. A three-prong display earths [P]; that is acceptable now that every layout link is isolated, and must be recorded |
| X-7 Wi-Fi | [P] | office network | radio | n/a | No conductor |
| X-8 Ethernet, if ever used (D-544 allows it) | [P] | office network | the port's transformer | not read | Use unshielded cable so the shell does not earth the Pi by a second path |
| X-9 hut 0 BD20, only in variant BD-B | [H] | track | BD20 current transformer | none published | Avoided by D-587 |
| X-10 psu_acc shared with node servos | [H] | [N] | none | n/a | **Must not exist** (rule R-3) |
| X-11 stop status contacts into hut 0 (system-review HW-6, only if PQ-501 adopts it) | [H] | the stop's own circuit | a separate contact block | part not chosen | Works only with a contact block electrically apart from the stop contacts |

Rules that keep the table true:

- R-1. No USB, serial or 0 V wire between any two domains except through the listed isolators. No flashing of the booster, a turnout Mega or the command station from the Pi or from an earthed PC without an isolator in the lead.
- R-2. The hut 0 Mega connects to nothing at the track or the nodes: no BD20 (as decided), no signal lamp at a turnout (D-320, D-421), no shared lamp wiring.
- R-3. psu_acc at hut 0 is its own supply. Node servo and lamp power comes from the node 12 V supply and its regulators only.
- R-4. The SH-C30G's fourth terminal ("isolated +5V") stays unconnected; its "isolated GND" goes only to CAN ground on the Cat5e (pins 3 and 6 under the S-9.7.1.1 pinout item J recommends).
- R-5. Two-prong adapters "float" but are not at 0 V to earth: such supplies normally couple a small AC leakage to the output, so a meter on AC volts will show tens of volts from a floating 0 V to earth (general knowledge, not read for these parts). "Confirmed floating" (D-451) should therefore be a resistance test with everything unplugged: more than 1 Mohm from the DC negative to the plug's earth pin (if any) and to each blade. This is a proposed method; docs/om/commissioning.md says the method "is needed and not decided".

## 8. Fixed device names (D-545) and network (D-544, D-553)

| Device | USB identity | Serial number to key on? | Proposed fixed name | Identity check before the first write | On main today |
|---|---|---|---|---|---|
| Command station | CH340C 1a86:7523 | No (widely reported, not read; confirm with `udevadm info` on arrival). Both CSB1 present the same id | `/dev/kitt/csb1`, keyed on the **labelled Pi socket** (udev ID_PATH). An isolator is not a hub, so the path is the Pi socket's | Firmware status reply must show a command station build, not the booster's; refuse otherwise | Three different names: `/dev/ttyUSB0` (CLAUDE.md, prog_reader default), `/dev/kitt/csb1-serial` (dispatch_map default), and a commented example rule keyed on VID and PID only, which cannot tell two CSB1 apart (main-audit AUD-B6-05, AUD-D1-V4). No rule exists |
| Hut 0 Mega | 2341:0042, ATmega16U2 | Yes | `/dev/serial/by-id/usb-Arduino...` through KITT_MEGA_PORT (built, PR #258); D-545's words say "/dev/kitt": either add a `/dev/kitt/mega-hut0` link or record that by-id meets D-545 | Built: mega_feed sends nothing until the READY line names the firmware, apart from one `?` | Built; the by-id name is UNVERIFIED until read on the new Pi (D-623) |
| CAN gateway | gs_usb device (id UNVERIFIED on this board) | UNVERIFIED | A network interface, not a tty: fixed name (for example `kittcan0`) by a systemd .link or udev rule keyed on the USB serial or socket; brought up only with listen-only and 125 kbit/s; start-up check of `ip -details link show` | Not built. No can0, SocketCAN or gs_usb code or configuration on main (system-review.md line 695) | Nothing |
| BOS-1 adapter | FTDI or CP2102N class | Yes (the reason D-545 names that class) | `/dev/kitt/bos1` by serial | Per the written link spec D-545 (2) requires; not written | Nothing |
| Booster, turnout Megas | n/a | n/a | never on the Pi | n/a | n/a |

Opening either serial port resets the board through DTR (CLAUDE.md). That still happens through an isolator.

Network, as decided, and what the build must do:

| Decision | Requirement | State on main |
|---|---|---|
| D-544 (1), (3) | Wi-Fi client only, never an access point; Ethernet allowed | Pi 5 has 802.11ac Wi-Fi. Nothing to wire. Recorded at commissioning |
| D-544 (2) | No SSH server; firewall blocks every incoming connection; outgoing only | docs/DEPLOYMENT_READINESS.md still has an SSH step (main-audit AUD-D2-09) |
| D-553 (3), (4) | No screen sharing; no listener reachable off the Pi | deploy/mosquitto/kitt.conf offers "listener 1883 0.0.0.0" as a commented choice (AUD-B7-08). The services' own sockets are Unix sockets (mega_feed, link_monitor, kitt_mute), which meet the rule |
| D-553 (1) | Radios off on layout boards | Not a Pi item. The Pi's own Bluetooth waits for PQ-118. The owned keyboard uses a Logitech Unifying receiver, which is its own 2.4 GHz radio and is not affected by turning Pi Bluetooth off |
| Commissioning check (proposed) | `ss -tulpn` shows nothing listening except on 127.0.0.1 or ::1; firewall default-deny incoming; the Wi-Fi interface reports client mode | Not written |

## 9. What is needed and is on no order

| Item | Needed for | Decision or card it waits on |
|---|---|---|
| Raspberry Pi 5 16 GB, M.2 HAT+ | everything | D-401 approved; order not recorded (F-2) |
| 27 W supply | USB limit 1.6 A (section 4) | Q-131 open; D-401 "unless the old supply passes H6" |
| Micro-HDMI to HDMI cable | display | none found |
| psu_mega, 9 V 1 A regulated two-prong | hut 0 at all (D-242 forbids Pi power; the isolator cannot supply it) | Q-132 deferred |
| psu_acc 5 V | temperature bar, EPICAC | Q-132; EPICAC driver choice |
| VBUS-open USB-A to USB-C lead | command station link | D-686 open point |
| SH-C30G, RJ45 breakout, 120 ohm terminators | lined, occupancy and district proof reaching the Pi (D-249, D-587, D-630) | D-400 "nothing bought before a Canadian price is read" |
| Self-powered USB hub, 4 ports or more | more than four USB devices | D-667 |
| Wired keyboard and mouse | PQ-118 (a), Ron's advice | D-544 (4) |
| FTDI or CP2102N adapter, 3.3 V | BOS-1 link | BOS-1 design |
| 3 more BD20, 6 x 10 kohm, 6 x 0.47 uF | six detected blocks | D-378 bench check first |

## 10. Cannot work as decided

Each entry: what fails, why, the smallest change, the decision it needs.

**CW-1. The isolator to command station lead.** D-686 leaves it "not chosen". The 2107 ties its USB-A VBUS straight to the ADuM5000 output (schematic). The audit read the CSB1 schematic: VBUS feeds the 3.3 V regulator through diode D204, OR-ed with the board's own 5 V. So with a stock A-to-C cable the ESP32 runs from, or browns out on, 100 mA whenever the CSB1's DC input is off, and the CSB1 logic stays alive through a DC cut (audit L-2, PA-1). Smallest change: a USB 2.0 A-to-C lead with the VBUS conductor open (cut the red wire of a stock cable and insulate it, or a pass-through breakout with the VBUS link left out); GND, D+, D- kept. Pre-check on arrival, unpowered, with a meter: the CH340C's supply pin is on the board's 3.3 V net and not on VBUS (the audit says "appears to be"; UNVERIFIED). If it is on VBUS, an open-VBUS lead kills the link and this entry must be reworked. Decision: a new row closing D-686's open point; a home-made lead also touches Q-130 (certified products only, deferred).

**CW-2. Start-up order and re-enumeration.** The 2107 ties PIN to VDD2. Analog Devices (UG-043): with PIN high "the pull-up on the upstream side ... is applied" and tied to VDD2 it is applied whenever the isolated side has power, which on this board is whenever the Pi powers it. So the Pi sees "a device" on each isolator socket from boot, whether or not the CSB1, Mega, gateway or adapter is powered or even plugged in. If the device is not answering then, enumeration fails; whether Linux tries again without a new connect event is UNVERIFIED (expected: it does not). After a device is power-cycled while the Pi stays up (every time the command station's DC is cut with the VBUS-open lead; every psu_mega interruption), the device forgets its address and the Pi keeps talking to the old one. Smallest change, three parts: (a) written order: layout supplies first (psu_mega, psu_acc, CSB1 DC, BOS-1), Pi last; (b) each port owner, on silence, resets its own USB device (the kernel's USB device reset, or a power cycle of the Pi's USB ports) and re-checks identity before writing; the manual fallback is to unplug and replug the Micro-B cable at the Pi side of that isolator; (c) bench test BT-2 below. Decision: the first power-on procedure that docs/om/commissioning.md says "is needed and not decided"; and the D-441 stop design must say how the Pi link comes back after a stop that removes CSB1 DC.

**CW-3. Six USB devices, four sockets.** Four isolators plus keyboard plus mouse = 6. The first power-on fits exactly (2 isolators, keyboard, mouse = 4). The complete oval needs a hub, and the hub is deferred by D-667. A hub that feeds an isolator must be self-powered: one isolator can draw 0.30 A, three times the 100 mA a bus-powered hub port may give. Smallest change: approve one self-powered USB 2.0 hub (variant U-B below). Decision: the hub line of D-667, taken out of the Boxing Day group.

**CW-4. The CAN gateway behind a 2107.** D-400 (3) puts the SH-C30G behind an isolator; its only supply is then about 97 mA; its draw is not published (maker page), and it contains its own isolated DC-DC converter. It cannot be confirmed on paper. Separately, the gateway is not ordered and main has no CAN reader, so today nothing carries "lined" (D-249), occupancy (D-587) or node district proof to the Pi. Smallest change: buy the gateway now and measure its USB current before relying on it (BT-3). If it draws more than about 90 mA: connect it to a Pi socket directly, on the ground that it has its own galvanic barrier and every node adds an ISO1042 (variant G-B); that needs D-267 ("each behind a USB isolator") and D-400 (3) amended. Decision: D-400 purchase condition; D-267 and D-400 (3) only if BT-3 fails.

**CW-5. psu_mega as written.** Main says "barrel jack or VIN (7 to 12 V) or a regulated 5 V supply on the 5V pin" (Q-132 open); the audit proposes 7.5 to 9 V. By section 5.1: 7.5 V sits 0.1 V above the switch-over point, 12 V allows only 0.12 A, and 5 V on the 5V pin with the USB cable in puts the supply in parallel with the isolator's output (part file line 27). Only a regulated 9 V on the barrel jack works with a standard USB cable. And no psu_mega is bought, so hut 0 cannot be powered at all as decided (D-242). Smallest change: buy the supply of section 5.1. Decision: Q-132, the psu_mega part.

**CW-6. psu_acc described as one supply for hut 0 lamps and node servos.** inventory.toml and docs/om/products.md describe a single 5 V accessory supply for LED boards and servos; its 0 V "joins the Arduino's ground". Used that way it ties hut 0's 0 V to the node 0 V, against docs/om/installation.md ("There is no common ground point"). Smallest change: two entries, psu_acc for hut 0 only, and the node supplies named separately; no hardware change. Decision: a main docs PR; no owner decision beyond Q-132.

**CW-7. Where the BD20s land.** D-587 (SAFETY): on the turnout Megas, on CAN. Main: docs/om/installation.md wires them to the hut 0 shield D24 to D29 and powers "BD20 V+" from hut 0; kitt_mega reads D24; docs/om/products.md says hut 0 "reads the BD20 detectors". Built from main, the oval contradicts D-587; built from D-587, no firmware, pin allocation, gateway or Pi reader exists. Three BD20s are owned for six blocks, and the rest wait for the D-378 bench check. Smallest change: a main docs PR stating D-587, plus a recorded allocation of the six detectors to node inputs; until the nodes report, every block counts as unknown, which is occupied (D-001), so no detector-dependent run. Decision: none new for the end state; if the owner wants the three owned detectors on hut 0 as an interim, that is an amendment to D-587 (variant BD-B, not recommended).

**CW-8. Fixed name for the command station.** D-545 (1) says "keyed on serial number or labelled port". The CH340C offers no serial number (UNVERIFIED), so only the labelled socket works, and main has three different names and no rule (section 8). Built as main stands, the lap and drive fail closed (no such device) and prog_reader opens whatever is `/dev/ttyUSB0`. Smallest change: one udev rule on the socket path, one name used everywhere, the identity check, and labels on the Pi's sockets. Decision: none; a main PR under D-545 (fix group C44 already exists).

**CW-9. The Pi supply.** D-401 allows reuse of the old CanaKit supply if it passes H6. If it negotiates 3 A, the USB limit is 0.60 A and two isolators at full load already reach it (section 4). Smallest change: the 27 W supply is required. Decision: Q-131 (Ron already advises replace).

**CW-10. Main's Pi setup text against D-544 and D-553.** The SSH step and the LAN listener example (section 8). Smallest change: the docs fix already listed in the main audit (AUD-D2-09, AUD-B7-08). Decision: none.

## 11. Open choices, as named variants

**USB sockets**

| Variant | Socket 1 | Socket 2 | Socket 3 | Socket 4 | Needs | Note |
|---|---|---|---|---|---|---|
| U-A first power-on (D-451: two isolators) | 2107 #1, command station | keyboard | 2107 #2, hut 0 Mega | mouse | nothing new | Fits with wired or Unifying input |
| U-B complete oval (**recommended**) | 2107 #1, command station | keyboard | 2107 #3, CAN gateway | self-powered hub: 2107 #2 hut 0, 2107 #4 BOS-1, mouse | one self-powered hub, 4 ports or more | The keyboard gives ON, GO and the stops, and the command station link carries them: both stay directly on the Pi so a hub or hub-supply failure cannot remove a stop. The hub then carries only links whose loss fails safe (lamps, EPICAC, ordering, pointer) |
| U-C no hub | 2107 #1 | keyboard with built-in pointer | 2107 #3 | 2107 #2 | a one-device keyboard and pointer | BOS-1 cannot be attached |

Sockets are labelled and plugs never moved, because the command station's name depends on the socket (section 8).

**Hut 0 supply:** S-A regulated 9 V on the barrel jack, standard USB cable (**recommended**). S-B 12 V: only below 0.12 A. S-C 5 V into the 5V pin with a VBUS-open USB-B lead: one supply could then feed the Mega and the lamps, but whether the ATmega16U2's USB supply pin needs VBUS is UNVERIFIED, and it departs from D-242's separate LED supply.

**Hut 0 USB lead VBUS:** V-A connected (**recommended**, standard cable; relies on S-A keeping the switch-over off). V-B open: makes a psu_mega failure a clean silence instead of a brown-out, but only if the 16U2 check passes.

**Gateway:** G-A behind 2107 #3 as decided (**recommended if BT-3 passes**). G-B direct to the Pi on its own isolation (needs D-267 and D-400 (3) amended). G-C Innomaker USB2CAN fallback (D-400): rated 1.5 kV DC, draw also unpublished, needs a DB9 adapter.

**BD20:** BD-A all six on the turnout Megas (D-587, **recommended**). BD-B the three owned on hut 0 D24 to D26 as an uncommissioned bench aid, with external 10 kohm and 0.47 uF; never trusted for a run; removes rule R-2's clean separation.

**Keyboard:** K-A wired keyboard and mouse (PQ-118 (a), Ron's advice, **recommended**; about $20 to $30 CAD per D-544). K-B the owned Unifying set after H6 (one socket; its radio is independent of Pi Bluetooth).

**Display earth:** E-A accept whatever the display's cord gives and record it (**recommended**; with every layout link isolated, an earthed Pi is no longer on a fault path). E-B insist on a floating Pi: not needed.

## 12. Start-up, shutdown, single faults

Start-up (proposed, see CW-2): 1 power bar on; 2 psu_mega and psu_acc; 3 command station and booster DC with feeders as the first power-on checks require; 4 BOS-1 supply; 5 Pi supply last; 6 on the Pi, each port owner confirms its device name and identity before writing. Shutdown: stop trains and track power from the Pi; shut the Pi down from its desktop; then layout supplies.

| # | Single fault | What happens | Safe? |
|---|---|---|---|
| SF-1 | Pi supply or Pi stops | Isolators lose power; every link silent. The command station keeps running; the D-441 Pi-alive expiry is not built, which is CLAUDE.md's accepted gap for the supervised drive only | Only with a person at the track power cut (CLAUDE.md) |
| SF-2 | Isolator #1 or its lead fails | Same as SF-1 for the command station link | Same |
| SF-3 | psu_mega fails or is switched off with the Pi up | The Mega's switch-over joins USB VBUS to its 5 V rail; about 75 + 8 to 15 mA lands on about 97 mA. The Mega may run, brown out or reset repeatedly | Lamps and bar only (as decided, no BD20 on hut 0): nuisance. With BD-B it is a detector board in brown-out: one more reason against BD-B |
| SF-4 | psu_acc fails | Bar and EPICAC dark | Yes |
| SF-5 | Command station DC cut (stop or fault), VBUS-open lead | CH340C dies; the Pi still sees a device that no longer answers; link needs a reset on return (CW-2) | Track is off; recovery step needed |
| SF-6 | Hub or hub supply fails (U-B) | Hut 0, BOS-1 and mouse links drop; keyboard and command station stay | Yes |
| SF-7 | Gateway or isolator #3 fails | No lined, occupancy or district reports; latches expire (D-400, D-587); trains wait | Yes, once those expiries are built |
| SF-8 | Gateway interface comes back without listen-only | The adapter acknowledges frames and can send, against D-400 (2) | Not safe by itself: the start-up check of section 8 is required |
| SF-9 | A stock (VBUS-connected) cable is fitted to isolator #1 by mistake | CSB1 logic stays alive on 100 mA through a DC cut | Not safe: label the lead; check it at each power-on |
| SF-10 | Isolator SW1 left on low speed | Device does not enumerate | Safe; found at fitting |
| SF-11 | Wi-Fi down | No NTP, no git fetch | Yes |

## 13. Bench tests that prove the rest (none possible before the parts arrive)

| # | Test | Pass | If it fails |
|---|---|---|---|
| BT-1 | On arrival, unpowered: inspect each 2107 (connector, SW1 position, chips U1 and U2 markings); meter the CSB1's CH340C supply pin to its 3.3 V net and to VBUS | Micro-B in, A out; ADuM4160 and ADuM5000; CH340C on 3.3 V | CW-1 reworked |
| BT-2 | Pi up first, then power the device; and power-cycle the device with the Pi up; for each of the Mega and the command station | The link returns by the software reset alone, with identity re-checked | Fixed order plus manual re-plug become the procedure; or a board with PIN under device control |
| BT-3 | SH-C30G behind a 2107 with an inline USB meter on the Pi side and on the device side, listen-only, bus busy | Device side under about 90 mA; no resets over an hour | Variant G-B or G-C |
| BT-4 | psu_mega at 9 V: measure VIN pin, 5 V pin, Mega current, regulator temperature after 30 minutes with lamps on; unplug psu_mega and watch the Mega | VIN above 7.5 V; 5 V within 4.75 to 5.25 V; regulator comfortably touchable; behaviour on loss recorded | Choose V-B or a different supply |
| BT-5 | Pi under load with all isolators and the cooler: `vcgencmd pmic_read_adc`, `vcgencmd get_throttled`, max_current | max_current 5000; no under-voltage flag | Cut USB loads or cooler |
| BT-6 | Floating check, everything unplugged: ohms from each DC negative (psu_mega, psu_acc, CSB1 supplies, BOS-1 supply) to plug blades and earth pin | More than 1 Mohm each | Replace that supply |
| BT-7 | Names: `udevadm info` for each device; replug in another order; reboot | Each fixed name points to the same device every time | Fix the rule |
| BT-8 | `ss -tulpn` and a port scan of the Pi from another machine on the office Wi-Fi | Nothing answers | Remove the listener |

## 14. Unverified, with what must be checked

- ADuM4160 insulation rating and supply currents: read the Analog Devices data sheet (analog.com did not answer on 2026-12-23).
- ADuM5000 input current at no load and at full load: same data sheet; the 0.30 A here is derived from "up to 33%".
- The 2107 as shipped in 2026 (SMT revision): connector, PIN and VBUS wiring as on the published schematic: BT-1.
- CH340C supply net on the CSB1 and absence of a USB serial number: BT-1, BT-7.
- Whether the ATmega16U2 on the Mega needs VBUS on its USB supply pin: read the Arduino schematic MEGA2560_Rev3e (only matters for V-B and S-C).
- D1 drop and the real switch-over threshold on the Mega: BT-4.
- Mega board current, cooler current, SSD current and size, old supply's rating: measure or read labels.
- SH-C30G current, isolation rating, USB id and serial, how its terminator is switched, and its terminal order (the maker page gives two): BT-3 and inspection.
- Linux behaviour on a failed enumeration behind the isolator: BT-2.
- Display cord type; hub's supply; whether the 27 W supply's output is isolated from earth: H6 and BT-6.
- Raspberry Pi OS services that listen by default: BT-8.
- Which Pi socket is on which USB controller (part file: not documented): BT-7 records the paths.

## 15. Sources

Repository (main 53ca07c): CLAUDE.md; docs/om/installation.md, commissioning.md, products.md; hardware/wiring/kitt-system.toml, test-track.toml, inventory.toml; hardware/parts/arduino-mega-2560.toml, raspberry-pi-5.toml, nce-bd20.toml; firmware/arduino/kitt_mega/README.md; services/pi_services/mega_feed.py, dispatch_map.py; deploy/udev/99-kitt-devices.rules, deploy/mosquitto/kitt.conf, deploy/systemd; kitt/layouts/oval-4x8/README.md; docs/epicac.md, docs/pi-temp-bar.md.

Coordination: decisions.md D-203, D-213, D-242, D-249, D-267, D-311, D-320, D-327, D-341, D-378, D-395, D-397, D-400, D-401, D-408, D-409, D-412, D-421, D-429, D-440, D-441, D-451, D-456, D-503, D-520, D-541, D-544, D-545, D-553, D-555, D-567, D-587, D-623, D-630, D-660, D-667, D-670, D-683 to D-687; questions.md Q-130, Q-131, Q-132; finances.md F-2, F-12; handoff/stakeholder-report-tasks.md; system-review.md (physical audit P-1 to P-9, L-1 to L-19, L-50, L-95 to L-98, PA-14, PA-15, PA-43, PA-49, PA-53, PA-56; item J J-6, J-20, G4; HW-1 to HW-7; line 695); review/physical-audit-2026-12-22.md; review/can-pi-gateway-2026-12-21.md; review/test-track-order-list-2026-12-21.md; review/node-tc-bom-4-turnouts-2026-12-21.md; review/issue159-usb-hub-2026-12-20.md; review/main-audit-2026-12-23.md (AUD-B6-05, AUD-B7-08, AUD-C1-01, AUD-D1-V4, AUD-D2-09).

Web, read 2026-12-23:

- https://www.adafruit.com/product/2107 : 100 mA isolated 5 V; low and full speed only; Mini to Micro change in 2018; SMT port December 2023; $34.95 USD; no isolation rating; no chip named.
- https://raw.githubusercontent.com/adafruit/Adafruit-USB-Isolator-PCB/master/Adafruit%20USB%20Isolator.sch : parts U1 ADuM4160, U2 ADuM5000, SW1, R5 1 k, D1; nets VDD2 (U1 VDD2, U1 PIN), AVCC (U2 VISO, downstream USB-A VBUS, U1 VBUS2), SPU and SPD on SW1; text notes.
- Analog Devices UG-043, ADuM4160 evaluation board user guide, Rev. 0 (copy at https://nonprod.docs.rs-online.com/c48f/0900766b80f992fe.pdf ): sections "Speed selection" and "Pull-up control".
- https://www.radiolocman.com/datasheet/data.html?di=508103 : ADuM5000, 2500 V rms 1 minute per UL 1577, 100 mA, up to 500 mW.
- https://www.raspberrypi.com/documentation/computers/raspberry-pi.html : USB limit 1.6 A or 600 mA; 5.0 A recommended; 800 mA typical; fan shares the USB limit; 4.63 V detection; case fan about 60 mA.
- https://www.raspberrypi.com/products/27w-power-supply/ : 5.1 V 5.0 A 25.5 W; 1.2 m 17 AWG; US Type A plug.
- https://www.raspberrypi.com/products/m2-hat-plus/ : 2230 and 2242 M-key; up to 3 A to M.2 devices; fits with the Active Cooler.
- https://www.raspberrypi.com/products/active-cooler/ : 5 V from the four-pin fan header; no current given.
- https://www.deshide.com/product-details_SH-C30G.html : USB Type B, 1 m cable; STM32F072C8T6; candleLight; isolated DC-DC; 4-pin 5.0 mm terminal; built-in 120 ohm; no current, no isolation rating.
- https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199 : NCE BD-20 manual, revised 07/01/02, all 4 pages read.
- https://www.adafruit.com/product/592 : USB-A to Micro-B, about 3 ft, $2.95 USD.

Not reached: analog.com data sheets for the ADuM4160 and ADuM5000 (timed out); the DCC-EX CSB1 page (404 at the address tried). The CSB1 facts used here (J114, CH340C, D204) are the audit's reading of the DCC-EX KiCad files and were not re-read.
