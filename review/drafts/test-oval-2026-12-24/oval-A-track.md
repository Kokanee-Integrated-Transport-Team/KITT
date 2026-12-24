> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# Test oval, area A: command stations and track (whole-system fact file)

Written 2026-12-23 (Vancouver) for D-683 and D-685. Paper check only: nothing was bought, wired, flashed or powered (D-215 as amended by D-451). Nothing under KITT-main or KITT-coordination was changed.

**Answer in one paragraph.** The two EX-CSB1 boards, the two 15 V 5 A supplies and the oval's track CAN work together as three districts plus a programming track, but NOT exactly as the decisions are written today. Eleven points need a change (section 9). The four that stop the system as decided: (1) the boards as the seller ships them switch track power on by themselves at start-up, run a Wi-Fi access point and re-power a short by themselves, so no feeder may be plugged in before the KITT builds are flashed on BOTH boards; (2) there is no dedicated command-station output for RailSync (two outputs, both used); (3) a stop that cuts the 15 V does not latch unless the USB lead to the command station has its 5 V wire open; (4) the command station can prove only ONE other district live with packet decoding, not three. Each has a small fix that uses only parts already ordered plus resistors, wire and one stop switch.

## 0. Sources read, and how far each can be trusted

| Key | Source | What was read | Trust |
|---|---|---|---|
| SELL-1 | https://dccsc.ca/products/item-csb1-cp | Product page, read 2026-12-23 (after several HTTP 429 refusals) | Read through a page summariser: wording of the lists is the page's, exact layout not seen |
| SELL-2 | https://dccsc.ca/pages/csb1-software | Seller's shipped configurations, config.h and myAutomation.h text | Same |
| SELL-3 | https://dccsc.ca/pages/csb1-dcc-boosters | Seller's booster wiring guidance | Same |
| SELL-4 | https://dccsc.ca/pages/csb1-power-supplies | Seller's supply page | Same |
| SELL-5 | https://dccsc.ca/products/csb1-p | The 15 V 5 A supply's own page | NOT READ: HTTP 429 on every attempt. Everything about the supply's maker, model, safety mark, plug and earthing is UNVERIFIED |
| KC | https://github.com/DCC-EX/EX-CSB1 commit 1551b3c (2025-02-18), files EX-CSB1.kicad_sch, power.kicad_sch, EX-CSB1.kicad_pcb; title block 'EX-ESP32-CS', RevB, 2024-07-01 | Cloned and parsed by me: part list, values, LCSC numbers, and the net on every pad of the parts named below | Read directly. The revision of the boards that will arrive is UNVERIFIED (the repo also holds a RevC-Proto gerber) |
| CS566 | https://github.com/DCC-EX/CommandStation-EX tag v5.6.6-Prod (289a42e, 2026-09-23) | Cloned and read: MotorDrivers.h, MotorDriver.h, MotorDriver.cpp, TrackManager.cpp, Sniffer.cpp, DCCDecoder.cpp, EXRAIL2.cpp, EXRAILMacros.h, CommandStation-EX.ino, config.example.h, version.h | Read directly. Not run |
| CS567 | same repository, tag v5.6.7-Prod (6635767, 2026-12-22) | File-by-file hash comparison against v5.6.6 | Read directly: MotorDriver.*, TrackManager.*, MotorDrivers.h and EXRAILMacros.h are identical; Sniffer.cpp changes only how two tick limits are computed |
| DRV | TI DRV8874 datasheet SLVSF66A, August 2019, revised December 2019, https://www.ti.com/lit/ds/symlink/drv8874.pdf | Text extracted from the PDF by me: features, electrical characteristics, Table 2, Table 6, sections 7.3.3 and 7.3.4 | Read directly |
| DX-1 | https://dcc-ex.com/ex-commandstation/rtr-manual.html | EX-CSB1 operating manual | Read through a page summariser |
| DX-2 | https://dcc-ex.com/ex-commandstation/rtr-booster.html and https://dcc-ex.com/mkdocs-test/products/ex-commandstation/trackmanager/booster/ (page dated 2026-08-07) | DCC-EX booster script and config lines | Same |
| DX-3 | https://store.dcc-ex.com/products/ex-csb1-express-command-station-booster-with-power-supply | DCC-EX store page | Same |
| JACK | https://www.lcsc.com/product-detail/C381116.html (XKB DC-005-5A-2.0) | Rating as returned by a web search of the LCSC and JLCPCB listings | Search summary only; the maker's datasheet was not read |
| AUD | system-review.md 'Physical connections audit' (2026-12-22), items P-10 to P-14, L-2, L-14, L-22 to L-37, L-92, PA-1, PA-2, PA-23 to PA-27, P5-2, P5-3, P5-5, P5-19, P5-32, P5-108 to P5-111, P5-126, P5-127, P5-143, J-3, J-4, J-7, J-26, J-38 | Read | A starting point. Where I re-read the maker source I say so; where I did not, the row says 'AUD, not re-read' |
| REPO | KITT-main at 53ca07c: CLAUDE.md, docs/om/installation.md, commissioning.md, products.md, hardware/parts/ex-csb1.toml, nce-bd20.toml, optocoupler-6n137.toml, hardware/wiring/test-track.toml, kitt/ex-csb1/myConfig.h, myAutomation.ino (grep), kitt/layouts/oval-4x8/README.md, map.toml, docs/cirkitt-designer.md (wire table) | Read | The repo's own derivations are not maker data |
| DEC | decisions.md rows D-206, D-208, D-214, D-215, D-242, D-249, D-267, D-320, D-323, D-327, D-384, D-387, D-395, D-397, D-400, D-402, D-408, D-409, D-412, D-436, D-440, D-441, D-451, D-539, D-541, D-545, D-553, D-566, D-567, D-579, D-581, D-582, D-587, D-589, D-630, D-635, D-660, D-670, D-683, D-685, D-686, D-687 | Read in full | The latest row wins |

Not read at all, so UNVERIFIED wherever used: the Toshiba TLP2361 datasheet (two copies fetched, text not extractable), the supply's label, any decoder manual, Peco's turnout sheet, a rail resistance figure, NMRA S-9.1.

## 1. What was bought (the two csb1-cp lines)

| Item | Fact | Source |
|---|---|---|
| Product | 'DCC-EX CSB1 DCC Command Station Classic + Power Supply [item csb1-cp]', $194.00 CAD each on the page read 2026-12-23, shown 'Sold out' then. The order confirmation shows 2 lines, $407.38 CAD in all (D-687) | SELL-1; D-687 |
| In each box | The CSB1 board with OLED display and mounting plate; hardware pack D; hardware pack E; a 15 V 5 A supply and cable ties; DCC-EX software 'installed and configured' | SELL-1 |
| Hardware pack D | 4 x #6 5/8 in wood screws and 1 x #1 square screwdriver bit, to fasten the mounting plate to the layout | SELL-1 |
| Hardware pack E | 2 x green connectors for the track or programming track outputs; 1 x black connector for RailSync; 1 connector puller; 1 screwdriver | SELL-1 |
| What the drop-down changes | A selector named software configuration: 'Command station mode (default)' or 'DCC booster mode (alternate)', 'Supplied configured as selected, at no additional charge'. The seller says a CSB1 used as a booster needs 'software reconfiguration' and any CSB1 can be reconfigured at any time. **Firmware configuration only (config.h and myAutomation.h). The hardware is the same board** | SELL-1, SELL-2, SELL-3 |
| Why the order confirmation shows two identical lines | Consistent with the above: the option is a configuration, not a different item. Which unit (if either) arrives in booster mode is UNVERIFIED until each is powered alone and its display is read (section 8, test T-1) | D-687; SELL-1 |
| Firmware version as shipped | Seller: 'DCCSC loads the current version when shipping'; current on 2026-12-23 is 5.6.7. The seller's booster file header says it was generated for v5.6.6-Prod | SELL-2 |
| The supply | 15 V 5 A, 'or fully compatible 15V6A adaptors depending on product availability'; barrel 5.5 mm x 2.5 or 2.1 mm. Maker, model, safety mark, 2 or 3 prong, floating or earthed output: **UNVERIFIED** (SELL-5 not readable) | SELL-4 |
| Not in the order | No EX-MotorShield8874 (D-687). So each board has exactly two outputs | D-687; KC |

### 1.1 Command-station configuration as the seller ships it

| Setting | As shipped | Why it matters | Source |
|---|---|---|---|
| Wi-Fi | `#define ENABLE_WIFI true`; the board starts its own access point DCCEX_xxxxxx with password PASS_xxxxxx, shown on the OLED | A phone can drive trains and switch power with no Pi (P5-111). D-553 (1) says radios off | SELL-2; DX-1; CS566 WifiESP32.cpp:261-287 |
| Track power at start | The seller's install step is 'Start with power on'; myAutomation.h is `AUTOSTART` / `POWERON` / `DONE` | **The MAIN output goes live by itself a few seconds after the 15 V is applied.** This contradicts DX-1 ('track power will be off by default') and KITT's rule that AUTOSTART never turns power on (kitt/ex-csb1/myAutomation.ino:202-207) | SELL-2; CS566 EXRAIL2.cpp:1120-1122 (POWERON = setMainPower(ON)) |
| Track modes | A = MAIN, B = PROG | As KITT expects | SELL-2; CS566 TrackManager.cpp:115-117 |
| Current limit | No MAX_CURRENT is mentioned: each output trips at 5000 mA | Two 5 A trips on one 5 A supply and one 5 A jack | SELL-2; CS566 MotorDrivers.h:109-111 |
| Short handling | Automatic retry, 40 ms doubling to 10 s, for ever | Against D-441 | CS566 MotorDriver.cpp:496-665 |

### 1.2 Booster configuration as the seller ships it

| Setting | As shipped | Why it matters | Source |
|---|---|---|---|
| config.h additions | `#define WIFI_LED 33` and `#define BOOSTER_INPUT 32` | BOOST mode exists only in a build with BOOSTER_INPUT defined (CS566 TrackManager.cpp:229, :420). A command-station-mode unit cannot be made a booster by a command; it must be re-flashed | SELL-2; CS566 |
| Start | Tracks A and B set to MAIN, power OFF, display 'BOOSTER OFF' | Outputs stay off until RailSync arrives | SELL-2 |
| RailSync arrives | `ONRAILSYNCON`: A and B set to BOOST and powered ON | **Re-powers by itself every time RailSync returns.** Against D-441 on A1 and A2 (P5-110) | SELL-2 |
| RailSync lost | `ONRAILSYNCOFF`: A and B set back to MAIN, power OFF | Meets D-440's 'powers A1 and A2 off on RailSync loss'. But the tracks then sit in MAIN mode: one `<1>` from a phone on the booster's access point makes the booster generate its own DCC, a second authority | SELL-2 |
| Wi-Fi | On: the seller's expected booster display lists 'WiFi: DCCEX_XXXXXX', 'PASS: PASS_XXXXXX', 'IP: 192.168.4.1' | D-553 (1) | SELL-2 |
| Overload | No ONOVERLOAD handler: firmware retries for ever | D-441 | SELL-2; CS566 |

## 2. The EX-CSB1 board (schematic facts)

All rows are from KC, read from the pad nets, unless marked.

| Subject | Fact | Consequence for KITT |
|---|---|---|
| Outputs | Two TI DRV8874PWPR: U102 = track A (J101), U101 = track B (J103). No third output without a shield | Three districts need both boards; RailSync has no spare output (9.1) |
| Driver wiring | PMODE = GND (PH/EN mode, DRV Table 2). IMODE = GND: 'Fixed Off-Time' chopping, overcurrent response 'Automatic Retry' (DRV Table 6). VREF = +3V3. IPROPI: 1 k to GND (R111, R110) with 22 k to +3V3 (R108, R106) | The hardware over-current response cannot be latched: IMODE is tied to ground on the board |
| Driver limits | VM 4.5 to 37 V; over-current trip IOCP 6 A min, 10 A typ; deglitch 3 us; retry time 2 ms; UVLO 4.2 to 4.6 V; RDS(on) 200 mohm high side plus low side; current mirror 450 uA/A | DRV |
| Chopping threshold (computed) | IPROPI resistance 1 k parallel 22 k = 957 ohm; offset 3.3 x 1/23 = 0.143 V; ITRIP = (3.3 - 0.143) / (957 x 450e-6) = 3.157 / 0.4307 = **7.3 A** | Above the 6 A minimum over-current trip, so a dead short is ended by the over-current circuit or by 7.3 A chopping, in microseconds, then retried every 2 ms until the firmware cuts power |
| Driver heat (computed, estimate) | P = I^2 x 0.2 ohm x 1.25 (hot, DRV 8.2): 2.25 A gives 1.27 W; 3 A gives 2.25 W; 5 A gives 6.25 W. DRV's design example uses 35 degC/W: 5 A would be a rise of about 219 degC, past the 160 to 175 degC shutdown | **5 A continuous on one output is not thermally credible**; 5 A is a trip level. The board's real thermal resistance is UNVERIFIED |
| Power switch of each output | ESP32 IO25 (A) and IO27 (B) drive nSLEEP, each with 100 k to GND (R104, R109) | With the ESP32 in reset, unpowered or mid-flash, both outputs are off (high impedance). A hung ESP32 with the pin latched high keeps the output on (PA-27) |
| Other pins | A: PH = IO0, EN = IO14, sense IO34, fault IO19. B: PH = IO15, EN = IO2, sense IO35, fault IO23 | Matches CS566 `EXCSB1`: MotorDriver(25, 0, UNUSED_PIN, -14, 34, 2.23, 5000, 19) and (27, 15, UNUSED_PIN, -2, 35, 2.23, 5000, 23) |
| Barrel jack J201 | LCSC C381116 = XKB DC-005-5A-2.0: 5 A, 24 V max, 2.0 mm pin (JACK). Reverse-polarity P-MOSFET Q201 (AO4407C) then net VM. J204 (VM to a shield) not fitted | The whole board, both outputs included, takes its current through one 5 A contact |
| Logic supply | VM to TPS54302 buck: +5V = 0.596 x (1 + 100 k / 13.3 k) = 5.08 V (computed; R202, R203). +5V through D203 and **USB VBUS through D204** (both SS14) join at the input of the AMS1117-3.3 that feeds the ESP32 and the CH340C | **USB alone keeps the logic alive with the 15 V cut** (2.1) |
| USB | J114 USB-C receptacle, 5.1 k on each CC pin, USBLC6 protection, CH340C with VCC (pin 16) and V3 (pin 4) on +3V3, TXD and RXD through 470 ohm to ESP32 UART0, DTR and RTS through Q101 to reset and IO0 | The CH340C is powered from the 3.3 V rail, not straight from VBUS, so a USB lead with its 5 V wire open still enumerates when the 15 V is on (bench test T-4). Opening the port can reset the board |
| USB shell | J114 shell and GND pins on GND = J201 negative = track driver ground | A bare USB lead joins the track domain to whatever it plugs into: the reason for the isolator (D-327) and for 'no USB on the booster' (L-14) |
| RailSync input J110 | Pin 2 'Booster-D' through R115 (1 k, LCSC C106235) to the TLP2361 anode; pin 1 'Booster-C' to the cathode; D106 (SS14) anti-parallel; TLP2361 output to ESP32 IO32, supplied from +3V3 | Opto-isolated. The LED and R115 carry current on both half-cycles (9.7) |
| I2C and OLED | SDA IO21, SCL IO22, 5.1 k pull-ups through JP101 and JP102, 3.3 V; OLED socket J111: GND, +3V3, SCL, SDA | The OLED is a 3.3 V I2C part on the board's own rail |
| Headers | J108 pin 5 = +5V (buck output, live only with the 15 V on), pin 8 'vin_pin' goes nowhere; J113 pins 7 and 8 are the USB UART | Free GPIO on the headers with no shield: IO4, IO5, IO12, IO13, IO16, IO17, IO18, IO26, IO36, IO39 (AUD) |
| Track terminals | Phoenix MC 1,5/2-G-3,5 headers, 3.5 mm; plugs take 16 to 28 AWG (DX-1) | 14 AWG does not fit (9.10). The green plug of pack E is the 'plug-in feeder connector at the CSB1' that D-327 item 3 asks for |

### 2.1 What happens when the 15 V is cut with USB still attached

| Lead between the isolator and J114 | What the schematic gives | Result |
|---|---|---|
| Ordinary USB-A to USB-C lead | VBUS reaches the 3.3 V regulator through D204. The Adafruit 2107 gives at most 100 mA on its isolated side (D-686) | The ESP32 either keeps running with every stored speed, or browns out and resets, depending on its draw. Not predictable on paper. If it keeps running, the outputs resume at the stored speeds the instant VM comes back (DRV UVLO releases by itself). **A stop in the 15 V lead then does not latch** (PA-1, P5-2: confirmed from the schematic) |
| Lead with the 5 V (VBUS) wire open | No path into the board from USB | The logic dies with the 15 V. Every cut is a full restart; what happens next is whatever AUTOSTART says. With the KITT build (AUTOSTART POWEROFF) the track stays off. With the seller's build (AUTOSTART POWERON) the track comes back on by itself, without stored speeds |
| No USB (the booster) | | Dies with its 15 V; on return it waits for RailSync |

## 3. DCC-EX 5.6.6 and 5.6.7 facts (read from the source)

| Subject | Fact | Source |
|---|---|---|
| Trip level | 5000 mA per output in the `EXCSB1` definition; lowered only by `#define MAX_CURRENT` (one value for every output) at build time | CS566 MotorDrivers.h:109-111, MotorDriver.cpp:197-201, config.example.h:62-73 |
| Programming track | 250 mA trip while not reading or writing | CS566 MotorDriver.h:388 |
| Overload sequence | ON to ALERT at once (power stays on). ALERT to OVERLOAD (power off) after 100 ms of over-current alone, 100 ms of fault pin alone, or 5 ms of both. OVERLOAD lasts 40 ms the first time, doubling to 10 s; then the firmware calls the EX-RAIL overload event and **in the same step sets power on again (ALERT)**. 20 ms good returns to ON | CS566 MotorDriver.h:370-384, MotorDriver.cpp:556-665 |
| Can retry be switched off? | **Not by configuration.** The times are constants and there is no option. An `ONOVERLOAD(track)` handler can switch the output off; because the firmware re-powers in the same step that starts the handler, one short re-power (about one pass of the main loop) happens before the handler's power-off | CS566 MotorDriver.cpp:651-665, EXRAIL2.cpp:142-147, :1564-1570 |
| Power at start | Every output starts OFF in the firmware; power comes on only from a command or from EX-RAIL | CS566 TrackManager.cpp:136-141 |
| Booster mode | Needs `BOOSTER_INPUT`. `SET_TRACK(x, BOOST)` routes the RailSync pin through the ESP32's pin matrix straight to the output's PH pin: the waveform is copied in hardware, the CPU only switches power | CS566 TrackManager.cpp:229-237 |
| Phase options | BOOST_INV exists (inverted). BOOST_AUTO and MAIN_AUTO flip the output's polarity on every overload | CS566 MotorDriver.h:41-52, MotorDriver.cpp:580-583 |
| RailSync present or lost | 'Active' means a valid packet ended less than 100 ms ago (packets, not edges). On a change the firmware starts ONRAILSYNCON or ONRAILSYNCOFF. With no ONRAILSYNCOFF handler it powers every BOOST track off (added in 5.6.1) | CS566 Sniffer.cpp:121-150, :235; CommandStation-EX.ino:163-170; EXRAIL2.cpp:1572-1587; version.h |
| Sniffed packets | Decoded packets are acted on only after `<C SNIFFER ON>`; the default is off | CS566 DCCDecoder.cpp:27-28, DCCEXParser.cpp:740-749, CommandStation-EX.ino:56 |
| One sniffer per board | The only packet-decoding input is the one pin named by BOOSTER_INPUT (IO32 on the CSB1) | CS566 CommandStation-EX.ino:133-136 |
| 5.6.7 against 5.6.6 | No change to trips, retry, track modes or the EXCSB1 definition | CS567 |

## 4. The system as it can be built (recommended variant set)

### 4.1 Districts, boards and blocks

| District (name after D-567 JQ-8) | Board and output | Blocks | Trip (MAX_CURRENT, proposed) | Who sees a trip |
|---|---|---|---|---|
| CS-MAIN | Command station, track A (J101) | B1 west curve with T1 and T4; B2 east curve with T2 and T3 (D-567). Also feeds RailSync (variant R-a) | 3000 mA | The command station's own firmware |
| CS-PROG | Command station, track B (J103) | The separate 1 ft programming track; nothing else, no frog feed, no tap (J-7) | 250 mA idle | Command station |
| A1 | Booster, track A (J101) | B3 north main and B4 north bypass (variant D-1) | 2000 mA | The booster only. The command station learns of it through its own RailSync input (variant P-1) |
| A2 | Booster, track B (J103) | B5 south main and B6 south bypass (variant D-1). **Plug left out while the B5/B6 shorts are unfixed (D-323)** | 2000 mA | As A1 |

Every one of the 8 gap locations (16 rail cuts, D-214) is then a boundary between CS-MAIN and a booster district. B1 and B2 never touch each other; A1 and A2 never touch each other.

### 4.2 Supply budget at 15 V 5 A (75 W) per board

| Board | Sum of trips plus logic | Against the 5 A supply and the 5 A jack |
|---|---|---|
| Command station as shipped | 5.00 (MAIN) + 0.25 (PROG idle) + about 0.15 (logic, estimate, UNVERIFIED) = 5.40 A | Over: the supply folds before the firmware trips |
| Command station, MAX_CURRENT 3000 | 3.00 + 0.25 + 0.15 = 3.40 A | 68 % |
| Booster as shipped | 5.00 + 5.00 + 0.15 = 10.15 A | Twice the supply and the jack (PA-2). The seller says the same in words: '5A is not available to each output simultaneously' (SELL-3) |
| Booster, MAX_CURRENT 2000 | 2.00 + 2.00 + 0.15 = 4.15 A | 83 % |
| Booster, MAX_CURRENT 2250 (the audit's figure, DCC-EX's 90 % rule) | 2.25 + 2.25 + 0.15 = 4.65 A | 93 %: works, little margin |

Load to compare: the roster is four locomotives (kitt/locos); their running current was not read from any decoder or motor data (UNVERIFIED). One train occupies one straight at a time, so 2000 mA per straight and 3000 mA for both curves is ample if a sound locomotive draws under 1 A; measure at the first run (T-12).

### 4.3 Wiring list, track side

| # | From | To | Conductor | Notes |
|---|---|---|---|---|
| W-1 | Supply 1 barrel plug | Stop switch pole 1, then command station J201 | The supply's own lead, cut and extended, or a 5.5 x 2.1 mm plug-and-socket pigtail pair rated at least 5 A (rating UNVERIFIED until a part is named), 18 AWG | Variant S-a. Supply 0 V floating (T-2) |
| W-2 | Supply 2 barrel plug | Stop switch pole 2, then booster J201 | As W-1 | The two supplies are never joined to each other |
| W-3 | Command station J101 (green plug) | Terminal strip TS-MAIN, 2 ways | 16 AWG pair, red and black, under 0.3 m | The plug is the feeder disconnect of D-327 item 3 and D-436 |
| W-4 | TS-MAIN | CS-MAIN bus under both curves | 16 AWG pair | One bus pair per district (docs/om/installation.md) |
| W-5 | TS-MAIN | Booster J110 (black plug) through an external 1.8 k 0.25 W resistor in one leg | 22 AWG twisted pair, under 0.5 m | RailSync, variant R-a. Record which colour lands on J110 pin 1 and pin 2 |
| W-6 | Booster J101 | Terminal strip TS-A1, then the A1 bus under the north straight | 16 AWG pair | |
| W-7 | Booster J103 | Terminal strip TS-A2, then the A2 bus under the south straight | 16 AWG pair | Left unplugged until D-323 is closed |
| W-8 | TS-A1 | Command station J110 (black plug) through an external 1.8 k 0.25 W resistor | 22 AWG twisted pair | Variant P-1: the command station's proof that the booster is live |
| W-9 | Command station J103 | Programming track | 20 AWG pair | Nothing else on this output |
| W-10 | Each district bus | Each block: black feeder straight to the outer rail; red feeder once through that block's BD20 hole to the inner rail | 20 AWG (D-566), 0.3 to 0.6 m | One pair per block, at mid-block. A second red feeder on the same block must pass through the same BD20 |
| W-11 | Far end of the CS-MAIN bus, upstream of every BD20 | Each turnout node's DCC tap (6N137, 1 k 1 W) | 22 AWG twisted pair | D-412. All four nodes sit on CS-MAIN (turnout blocks, D-567); no node taps A1 or A2 |
| W-12 | Red and black of the turnout's curve block, track side of the BD20 | Frog relays, then the frog | 18 AWG | D-395, D-397; node area |
| W-13 | Pi USB-A | Adafruit 2107 (Micro USB in, USB-A out), then **a USB-A to USB-C lead with the 5 V wire open**, then command station J114 | | The only USB link to either CSB1. The booster has none in service |

Not wired, on purpose: no wire between the two boards' 0 V or supplies; no USB to the booster; nothing from either board to the Pi's header (D-267); no I2C from the command station to any other board (docs/om/installation.md).

### 4.4 Numbers for the wiring

| Check | Arithmetic | Result |
|---|---|---|
| Bus resistance, 16 AWG, 4 m each way (length assumed, the enclosure position is not decided) | 2 x 4 m x 13.2 mohm/m | 0.106 ohm |
| Feeder, 20 AWG, 0.6 m each way | 2 x 0.6 x 33.3 mohm/m | 0.040 ohm |
| Driver | DRV 200 mohm, x 1.25 hot | 0.25 ohm |
| Loop without rail | 0.106 + 0.040 + 0.25 | 0.40 ohm |
| Rail allowed for 'short current at least twice the trip' (docs/cirkitt-designer.md:547) at 3000 mA | 15 V / 6 A = 2.50 ohm; 2.50 - 0.40 | 2.1 ohm left for rail, joints and the coin |
| Same at 2000 mA | 15 V / 4 A = 3.75 ohm; 3.75 - 0.40 | 3.35 ohm left |
| Rail in the longest block | A curve block is about pi x 22 in = 69 in (1.76 m) plus two turnouts of about 9 in: about 2.2 m. Fed at mid-block, the farthest point is about 1.1 m away, 2.2 m of rail in the loop. Rail resistance per metre: UNVERIFIED (not read) | Passes unless the rail and joints exceed about 0.95 ohm per metre, which is far above any figure quoted for nickel-silver rail. To be proven by the coin test |
| 16 AWG at 5 A | Wire resistances from docs/cirkitt-designer.md:242-243 | 16 AWG carries a 3 A trip with wide margin; the repo's own ampacity row for 16 AWG is marked UNVERIFIED there |
| 20 AWG feeder at a 3 A or 2 A trip | D-566 accepted 20 AWG at a 5 A trip with a WARN | Easier at the lower trips proposed here |
| District tap, 6N137 with 1 k at 15 V | (15 - 1.5) / 1000 = 13.5 mA; 0.0135^2 x 1000 = 0.18 W | Inside the repo's 6N137 figures (5 to 15 mA Vishay, 1 W resistor); 6N137 data from the repo part file, not re-read |
| RailSync input as built, at 15 V | LED half-cycle (15 - 1.6) / 1000 = 13.4 mA, 0.18 W in R115; other half-cycle through D106 (15 - 0.4) / 1000 = 14.6 mA, 0.21 W; average about 0.20 W | R115 is an 0402 part rated 62.5 mW (AUD, not re-read): about 3 times its rating. DX-1 says '5V and 26V at the input will work', which this arithmetic does not support for the RevB part |
| RailSync input with 1.8 k added | 13.4 / 2.8 = 4.8 mA and 14.6 / 2.8 = 5.2 mA; external resistor 0.045 W, R115 0.025 W | 40 % of R115's rating; about 3 times the TLP2361's 1.6 mA threshold (search summary of the Toshiba page; datasheet not read) |
| Bulk capacitance against a dead short | 3 x 100 uF on VM (KC). 10 A for 3 us drops 10 x 3e-6 / 300e-6 = 0.1 V | The driver's own trip acts before the supply notices a dead short |
| BD20 turns | 5 A booster: 1 to 4 turns; 1 turn trips at 8 mA (repo nce-bd20.toml, NCE manual) | 1 turn |

### 4.5 Gaps, reversing, frogs

| Question | Answer | Basis |
|---|---|---|
| Gaps | 16 cuts at 8 locations, both rails, already in the plan (oval README). No new gap is needed for D-440 under variant D-1: the district boundaries are the block boundaries | README; D-214 |
| Wye or reversing section on this oval | **None.** Each bypass leaves and rejoins its own straight in the same direction, so no rail ever meets the opposite rail. No auto-reverser, and the AUTO track modes must not be used: BOOST_AUTO or MAIN_AUTO flips a district's polarity on any overload, which would put it out of phase with both neighbours | README track plan; CS566 MotorDriver.cpp:580-583. D-395's 'the wye tail is the reversing section' and D-554 concern the full layout only |
| Red and black | Red inner rail, black outer rail on every block including the bypasses (docs/om/installation.md). With three districts this rule is also the phase rule: red of every district must be the same DCC phase | |
| Frog feeds | From the turnout's own curve block, track side of the BD20, so in CS-MAIN; never from CS-PROG | D-567; J-7 |
| Electrofrog modification | Needed before the relay-fed frog works (J-3); meter checks with the track unpowered, then lift and modify (D-567 JQ-7). Peco's sheet not read: UNVERIFIED | Node and track build areas |
| B5/B6 shorts (D-323) | Not fixed. The audit's hypothesis is that both B5 and B6 have red and black swapped (J-26). Under variant D-1 both blocks are district A2: its plug stays out, so no power can reach the south straight whatever the software does, and the meter checks of commissioning step 4 run on A2 alone | D-323; J-26 |
| A locomotive straddling a boundary with one district dead | Its wheels carry the live district into the dead one. If the dead district still holds the short, the fault current flows through the locomotive's own pickup wiring until the live district trips | Inherent in any multi-district layout; the reason every trip should take all districts down (D-440 'after a trip every district latches off') |

## 5. Open choices as named variants

### 5.1 RailSync source (PQ-111, Q-183: waits for the report, D-539, D-589)

| Variant | How | For | Against | Needs |
|---|---|---|---|---|
| **R-a (recommended for the oval)** | RailSync pair taken from TS-MAIN, the same terminals that feed CS-MAIN | No part to buy. A CS-MAIN short or a `<0>` drops RailSync, so A1 and A2 go off too: every fault fails toward stop | D-412's 'dedicated output' is not met. Each retry on CS-MAIN cycles the booster unless the KITT builds latch | Amend D-412 for the test oval |
| R-b | Command station A feeds RailSync only; command station B becomes CS-MAIN as a MAIN track; no programming output while running | Matches the seller's guidance ('Track A OUT ... connected exclusively to the RailSync inputs', SELL-3) and D-412 | No programming track on the two boards; a CS-MAIN short no longer drops the booster, so the 'all districts off' behaviour must come from EX-RAIL | Amend D-440 |
| R-c | Buy an EX-MotorShield8874 as output C for RailSync | Meets D-412 and D-440 together | A purchase, a third floating supply, every free header pin used (PA-25) | Purchase approval |
| R-d | Two districts: the whole oval on the booster's A1 and A2; command station A to RailSync only, B = PROG | D-412 met; the command station never carries traction current | The command station sees no trip at all; changes D-440 and D-567 | Amend D-440 and D-567 |

### 5.2 Which blocks are A1 and A2 (docs/om/installation.md: 'needed and not decided')

| Variant | Split | For | Against |
|---|---|---|---|
| **D-1 (recommended)** | A1 = north straight (B3, B4); A2 = south straight (B5, B6) | One short bus under each straight; D-323 is enforced by one unplugged connector; a fault names a place | None found |
| D-2 | A1 = both mains (B3, B5); A2 = both bypasses (B4, B6) | A lap on the mains needs only A1 | Each bus crosses the table; the south straight ban cannot be enforced by a plug |

### 5.3 How the command station knows the booster's districts are live (D-440, D-589 PQ-116, P5-32, P5-108)

| Variant | How | For | Against |
|---|---|---|---|
| **P-1 (recommended)** | The command station's own J110, unused in command-station mode, is wired to TS-A1 through 1.8 k. Its build defines BOOSTER_INPUT 32 but sets no track to BOOST. The firmware's sniffer then tells EX-RAIL, with packet decoding and through the board's own optocoupler, when A1 stops carrying valid DCC: `ONRAILSYNCOFF` does ESTOPALL and POWEROFF. The booster script always switches A and B together | No new electronics. Meets 'valid decoded packets' (PQ-116 (a)). Gives D-441's 'locos to speed 0' for a booster trip and takes every district down. A printed line on the serial port gives the Pi its proof (D-630) | Proves A1 directly and A2 only by the script's pairing; a broken A2 output stage alone is not seen. A use of the sniffer that DCC-EX does not document: bench test T-7 |
| P-2 | As P-1, but J110 is wired from TS-A1 red to TS-A2 black. Both outputs share the booster's supply and phase, so LED current flows only when BOTH drivers are on (an off DRV8874 is high impedance) | One input proves both booster outputs | Unusual wiring; reasoning from the schematic only; bench test before any reliance |
| P-3 (D-440 as written) | A 6N137 per district into command-station GPIO | Uses D-440's parts | **Cannot give 'valid decoded packets': EX-RAIL reads a level, the firmware has one sniffer input.** Needs custom firmware. The 6N137 needs 4.5 to 5.5 V: J108 pin 5 supplies it only while the 15 V is on |
| P-4 | A second DCC presence input on a turnout node for the district beside it (D-581's fallback (a)), reported on CAN | Also settles 9.3 | Depends on the Pi; node pins and firmware; a new card under D-581 |

### 5.4 TRACK POWER STOP for both boards (D-441, PAQ-1, Q-181: waits for the report)

| Variant | How | For | Against |
|---|---|---|---|
| **S-a (recommended for the oval)** | One latching push-to-stop, twist-to-release switch with two normally-closed poles, one in the + lead of each board's 15 V (W-1, W-2), plus a third contact for an indication only (D-574). The command station's USB lead has its 5 V wire open. Both KITT builds start with power off | One hand stops all three districts and the programming track. Release restarts both boards into 'power off'; nothing is remembered. No mains wiring | The contact's DC rating at 15 V 5 A must be read from the part's datasheet (UNVERIFIED until a part is named). The command station drops off USB at every stop, so the Pi sees a link loss (intended, D-001) |
| S-b | A switched, certified power bar feeding only the two 15 V supplies | No DC wiring at all | A rocker switch is not a stop control; the supplies' own capacitors delay the cut (time UNVERIFIED) |
| S-c | Relay contacts in the track outputs | The boards stay up | Release returns DCC with every stored speed: against D-441 |

### 5.5 Trip settings

| Variant | Command station | Booster | Note |
|---|---|---|---|
| **T-a (recommended)** | MAX_CURRENT 3000 | MAX_CURRENT 2000 | 68 % and 83 % of each supply |
| T-b | 4000 | 2250 | 88 % and 93 %; the audit's booster figure |
| T-c (as shipped) | 5000 | 5000 | Does not fit the supplies (9.6) |

### 5.6 No automatic retry (D-441)

| Variant | How | Result |
|---|---|---|
| **N-a (recommended)** | Stock 5.6.6 or 5.6.7 with `ONOVERLOAD(A)` and `ONOVERLOAD(B)` handlers that power the outputs off (and, on the command station, ESTOPALL first) | The sequence is: up to 100 ms on, 40 ms off, one re-power of about one main-loop pass, then off until a person's command. One brief retry, not none |
| N-b | A KITT fork of CommandStation-EX that removes the re-power line | No retry at all; a fork to maintain against every DCC-EX release |

## 6. Whole-system walk-through (recommended variants, KITT builds flashed)

| Event | What each part does | Ends |
|---|---|---|
| 15 V applied to both boards (stop released) | Both ESP32 start. Command station: AUTOSTART POWEROFF, all outputs off. Booster: tracks set to BOOST, power off, waits | Everything dead until a person's power-on command at the command station |
| Power-on command for MAIN | CS-MAIN live; RailSync reaches the booster; within 100 ms of valid packets the booster's ONRAILSYNCON powers A1 and A2 unless its trip flag is set; the command station's sniffer sees A1 live and sets its 'booster live' flag | Three districts live. If the flag is not set within a set time, the command station powers off |
| Short on CS-MAIN (a frog, a derailment on a curve) | Driver trips in microseconds and retries every 2 ms; firmware goes OVERLOAD within 5 to 100 ms; handler: ESTOPALL, POWEROFF. RailSync stops; the booster's ONRAILSYNCOFF powers A1 and A2 off | All off, latched, locos at speed 0 in the command station's table |
| Short on A1 or A2 | Booster driver and firmware as above; booster handler sets its trip flag and powers A and B off. The command station's sniffer loses A1: ESTOPALL, POWEROFF | All off. Restore: a person clears the cause, presses the booster's reset button (D-589 PQ-104 (b)), then gives the power-on command at the command station |
| RailSync pair breaks | Booster powers off (handler, or the 5.6.1 safety net); the command station loses A1 and powers off | All off |
| Booster's 15 V fails | A1 and A2 dead; command station sees A1 lost: ESTOPALL, POWEROFF | All off |
| Command station's 15 V fails, USB lead with 5 V open | Its logic dies; no RailSync; booster powers off | All off; on return it starts with power off |
| TRACK POWER STOP pressed | Both 15 V feeds open: both boards dead, all rails dead within the drain time of 300 uF | Released: both restart with power off; no stored speed survives |
| Pi stops | Not this area: the D-441 Pi-alive expiry in EX-RAIL (D-670). The track side adds nothing and removes nothing | |
| Booster ESP32 hangs with power on | The pin matrix keeps copying RailSync to A1 and A2; the trip logic is dead, only the driver's own 6 to 10 A trip remains (PA-27) | Not covered by firmware. The stop switch is the cover; a bench check of the booster's watchdog is T-9 |
| Command station ESP32 hangs with power on | Its outputs hold their last state; a steady level reaches RailSync; the booster's sniffer sees no valid packet for 100 ms and powers A1 and A2 off. CS-MAIN may sit at a steady DC level (P5-5) | Stop switch; decoders must have analog mode off (CV29 bit 2, D-438) |
| Locomotive crosses a boundary in phase | The two bridges are briefly in parallel through the wheels. The booster's edge lags the command station's by the optocoupler and driver delays (DRV propagation delay 400 ns), far shorter than the 3 us over-current deglitch | No trip expected; to be seen on the bench (T-10) |

## 7. First power-on order this area requires

1. Each board alone on the bench: no green plug, no black plug, no USB. Apply its 15 V, read the OLED: version, 'BOOSTER OFF' (booster mode) or not, Wi-Fi name. This is the only way to tell the two units apart (T-1). The command-station unit will show power ON on its unconnected MAIN output; a phone must not be joined to its access point.
2. Before that, with the supply unplugged from the board: meter from the barrel sleeve to the mains earth pin and to each blade (T-2).
3. Save each board's firmware, then flash the KITT builds: owner's yes in that session and a backup first (CLAUDE.md). The 15 V must be on during flashing if the USB lead has its 5 V wire open; with the ESP32 in its loader both outputs are off (nSLEEP pulled down). Flash through an isolator, never bare from an earthed computer (L-14, L-37).
4. Only then plug in feeders, one district at a time, CS-MAIN first; A2 stays unplugged (D-323).

Under D-553 (2) step 3 comes 'later'. Section 9.4 says why no feeder can be plugged in before it.

## 8. Bench tests that prove the rest (none can be done before January)

| # | Test | Pass | If it fails |
|---|---|---|---|
| T-1 | Power each board alone, nothing connected; read the display | One shows the booster screen | Both in command-station mode: one must be flashed as the booster before any RailSync wiring |
| T-2 | Supply floating: unplugged from the board, resistance from barrel sleeve and from centre pin to the plug's earth pin (if it has one) | Open circuit (megohms) on both; a recognised Canadian mark (CSA, cUL, cETL) on the label | D-327 item 2 cannot be met with that supply: replace it with a certified supply whose output is floating, 15 V, at least 5 A, 5.5 x 2.1 mm |
| T-3 | Board revision and R115: read the revision printed on each board; find R115 by J110 | RevB or a later revision whose RailSync resistor is known | Keep the external 1.8 k in any case |
| T-4 | USB lead with 5 V open: the command station enumerates and talks with its 15 V on, and disappears when the 15 V is cut | Both | Without it, variant S-a does not latch: use a second pole to break VBUS, or accept S-b with a measured decay time |
| T-5 | Stop and release with the KITT build, a speed set beforehand | Track stays off after release; the loco table is empty | D-441 not met |
| T-6 | Booster KITT script: RailSync on, off, on; reset with RailSync present; overload on A, on B | Power follows RailSync only while the trip flag is clear; after an overload both outputs stay off until reset; the track never sits in MAIN mode | Rewrite the script; no live run (D-440) |
| T-7 | Variant P-1: command station with BOOSTER_INPUT defined and J110 on A1 | ONRAILSYNCON and ONRAILSYNCOFF fire on the command station; no effect on its own tracks; no speed is ever changed by the sniffer (`<C SNIFFER>` left off) | Fall back to P-4 or a custom build |
| T-8 | Coin test at the farthest point of each district, on the board that feeds it | Trip within about 0.1 s, one brief re-power, then off until a person's command; every other district also goes off | Check MAX_CURRENT, the handlers, the feeder path |
| T-9 | Soft short: a power resistor across the bus sized for about 1.3 times the trip, then for about 6 A (2.5 ohm, 100 W for a few seconds) | The firmware trips in about 100 ms both times and the board does not restart | If the supply collapses first and the board restarts, lower MAX_CURRENT or change the supply: the 5 to 10 A band is where a 5 A supply, not the firmware, decides |
| T-10 | Phase check at each boundary: join the two outer rails across the gap through a 1 k resistor, then measure AC volts between the two inner rails | Near 0 V. About 30 V means out of phase: swap the two wires at the booster's J110, or use BOOST_INV | No train crosses that gap |
| T-11 | R115 and external resistor temperature after 10 minutes of RailSync | Cool to the touch | Raise the external value (keep at least 3 mA) |
| T-12 | Running current of each locomotive, from the command station's current reading | Under half the district trip | Raise the trip within section 4.2's limits |
| T-13 | Isolator load: current on the isolator's 5 V with the chosen lead | Zero with the 5 V wire open | |

## 9. Cannot work as decided

Each item: what was decided, why it cannot work, the smallest change, and the decision that change needs.

### 9.1 No dedicated command-station output for RailSync (D-412 against D-440)

D-412: 'The booster takes its RailSync feed from a dedicated command-station output.' D-440 uses both command-station outputs (main district and programming track). A CSB1 has two drivers (KC), and no shield was ordered (D-687). The seller's own wiring uses track A for RailSync only (SELL-3). **Smallest change:** variant R-a, RailSync from the CS-MAIN terminal strip; a CS-MAIN fault then drops all three districts, which fails toward stop. **Decision needed:** an amendment to D-412 for the test oval (card Q-183 PQ-111, held for the report under D-539 and D-589).

### 9.2 Three CSB1-side presence detectors with packet proof (D-440 against D-589 PQ-116 (a))

D-440: each district has '6N137, 1 kohm 1 W, CSB1-side reader'. D-589 PQ-116 (a): a district is live 'only on valid decoded DCC packets'. The firmware decodes packets on one pin only, IO32, the board's own RailSync input (CS566); EX-RAIL sees any other pin as a level. Three packet-proving readers on the command station are not possible with stock firmware. **Smallest change:** variant P-1: the command station's J110 watches A1, the booster switches A and B together, the command station's own district needs no reader (it is its own output), and the node taps (D-412) cover the far end of CS-MAIN. **Decision needed:** amend the detector sentence of D-440; record the use of BOOSTER_INPUT on the command station. D-587's 'no CSB1 inputs are used' was about occupancy and 'lined' and is not changed.

### 9.3 No signal head across a district boundary (D-581 (b)) on this oval

D-581 (b): 'place the district gaps so no signal head leads across a district boundary'. With D-440 and D-567 every block boundary on the oval is a district boundary (4.1), and the plan puts a lamp at each block entrance (README: 12 lamps). No placement of gaps satisfies (b) with more than one running district. **Smallest change:** take D-581's own fallback (a), a second presence input on the node for the district its head leads into (variant P-4), or accept that on the oval the head's district proof comes from the command station (P-1) through the aspect packets. **Decision needed:** the new card D-581 itself calls for. This belongs to the signals and node areas; reported here because the cause is the district plan.

### 9.4 'KITT configuration flashed later' (D-553 (2)) with rails connected

As shipped the command station powers its MAIN output on at start, runs an open access point and retries shorts for ever (1.1); the booster re-powers on RailSync and also runs an access point (1.2). D-553 (1) (radios off), D-441 (latch, no retry) and the rule that AUTOSTART never powers the track cannot hold on that firmware. **Smallest change:** the first power-on of each board is alone, with no plug in any output (section 7); the KITT builds are flashed on both boards before the first feeder is plugged in. **Decision needed:** amend D-553 (2) from 'flashed later' to 'flashed before any output is connected'; each flash needs the owner's yes and a backup.

### 9.5 A stop in the 15 V lead does not latch with an ordinary USB lead (D-441)

USB VBUS feeds the logic through D204 (KC). With the 15 V cut the command station may keep every stored speed and resume when the 15 V returns (2.1). **Smallest change:** a USB-A to USB-C lead with the 5 V wire open between the isolator and the command station, one two-pole stop that opens both boards' 15 V, and AUTOSTART POWEROFF in both builds (variant S-a). **Decision needed:** PAQ-1 (card Q-181, held for the report): option (a).

### 9.6 Two 5 A trips on one 5 A supply and one 5 A jack

The booster's two outputs and the command station's MAIN plus logic exceed 5 A before the firmware acts (4.2); the supply folds first, the board may restart, and no overload event is raised. **Smallest change:** MAX_CURRENT 3000 (command station) and 2000 (booster) in the KITT builds. **Decision needed:** none beyond the approval of the two build PRs; it should be recorded with P5-19.

### 9.7 RailSync input at 15 V

About 0.20 W in a 62.5 mW resistor on the RevB design (4.4), on the booster and, under P-1, on the command station. DCC-EX states the input works from 5 to 26 V (DX-1); the shipped part is UNVERIFIED. **Smallest change:** 1.8 k 0.25 W in series at each J110 (two resistors). **Decision needed:** none; a BOM line.

### 9.8 Booster districts cannot meet D-441 by themselves

A booster has no path back to the command station. 'EX-RAIL sets its locos to speed 0' cannot happen for an A1 or A2 trip, and the shipped script re-powers by itself (1.2, P5-110). **Smallest change:** the KITT booster script (trip flag, A and B together, never MAIN mode, Wi-Fi off) plus P-1 so the command station stops every loco and powers off. **Decision needed:** approval of the booster build PR; D-589 PQ-104 (b) stands (restore at the booster's reset button).

### 9.9 The phase check as written cannot show anything

review/dcc-feed-to-nodes-2026-12-21.md rule 6 and P5-143: 'measure AC volts across each command-station-to-booster gap (close to 0 V)'. The two boards have separate floating supplies, so a meter across one gap has no return path and reads near zero whether the phase is right or wrong. **Smallest change:** test T-10 (join one rail pair through 1 k, measure the other). **Decision needed:** none; a docs PR for docs/om/commissioning.md.

### 9.10 14 AWG bus into the track plugs

The plugs take 16 AWG at most (DX-1; ex-csb1.toml). **Smallest change:** 16 AWG bus on the oval, or a 16 AWG pigtail to a terminal strip (W-3, W-6, W-7). **Decision needed:** none.

### 9.11 Floating, certified supplies are not yet shown

D-327 item 2 and D-451 require each supply's 0 V floating; Q-012 asks for certified plug-in products. Nothing read says the supplied 15 V 5 A units are either (SELL-5 unreadable; a 75 W desktop supply is often a 3-prong type, and some join DC negative to the earth pin: a general caution, not a reading of this unit). **Smallest change:** test T-2 on receipt, before anything else. **Decision needed:** only if T-2 fails: a purchase.

## 10. Still unverified (each with the check)

| Item | Check |
|---|---|
| Supply maker, model, safety mark, earthing, over-current behaviour (fold-back or hiccup) | Read the label; T-2; T-9 |
| Which unit is in booster mode; shipped version (5.6.6 or 5.6.7) | T-1 |
| Board revision; R115 part; barrel sleeve fit | T-3 |
| TLP2361 input ratings | Read the Toshiba datasheet as text |
| Logic current of the board at 15 V, Wi-Fi off | Measure |
| Rail resistance, real bus and feeder lengths, enclosure position | Measure on the table; T-8 |
| Locomotive currents; CV29 analog bit; behaviour of each decoder on steady DC | Decoder data and programming track (D-438) |
| Stop switch contact rating at 15 V DC 5 A; barrel pigtail rating; USB lead with 5 V open (bought or modified) | Name the parts and read their datasheets |
| Use of BOOSTER_INPUT on the command station (P-1); P-2's cross tap | T-7 |
| Board thermal resistance, so the continuous current each output can hold | T-12 with a temperature reading |
| The single re-power pulse before an ONOVERLOAD handler acts: its length | Scope or the firmware log at T-8 |
