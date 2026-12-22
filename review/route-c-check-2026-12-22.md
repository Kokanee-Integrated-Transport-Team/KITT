# Route c desk check (R-route-c-check)

Written 2026-12-22 by Bassam II for Ron XV, from the owner's note on Q-163 (03:39 UTC): route c "needs to be verified before making a decision". Desk check only: nothing bought, flashed, powered or posted.

Route c (D-249; `review/turnout-mix-gateway-refusal-2026-12-19.md` section 3): an LCC or CBUS adapter on the CSB1, so EX-RAIL hears the turnout nodes' "lined" reports directly and keeps working with the Pi offline.

Sources: DCC-EX CommandStation-EX tag `v5.6.6-Prod` (commit 289a42e, `version.h` says 5.6.6), cloned read-only; KITT `hardware/parts/ex-csb1.toml` on main; `review/phase5-step2-communications-2026-12-22.md`; `decisions.md`. Web: dcc-ex.com EX-RAIL command reference, the dcc-ex.com home page and the DCC-EX GitHub organisation (repository search "LCC"), read 2026-12-22.

## Short answer

Route c is not a product that can be bought today. DCC-EX 5.6.6 has the command station side: a text protocol on any command stream. DCC-EX documents no adapter board, publishes no adapter firmware and lists no price. A working route c would be a KITT-built listener: a small board on the turnout CAN bus that writes DCC-EX `<L n>` lines to a CSB1 serial port. That listener is new hardware and new firmware, and it needs a free CSB1 UART. The free UART conflicts with the EX-MotorShield8874 that P5-127's RailSync options rely on. Its "lined" latches also do not expire on their own, the same gap D-400 found for the Pi.

## 1. What DCC-EX 5.6.6 does

Facts, with file and line at `v5.6.6-Prod`:

1. LCC support arrived in 5.1.15 ("LCC/Adapter support", `version.h:299`). CBUS ACON/ACOF support arrived in 5.2.61 ("Merg CBUS ACON/ACOF/ONACON/ONACOF Adapter interface", `version.h:197`).
2. EX-RAIL macros: `LCC(eventid)`, `LCCX(senderid,eventid)`, `ONLCC(senderid,eventid)`, `ACON`, `ACOF`, `ONACON`, `ONACOF` (`EXRAILMacros.h:187-194`). Using any of them compiles in `FEATURE_LCC`. Without them the whole `<L>` handler is compiled out (`EXRAIL2Parser.cpp:62-63`).
3. The link is DCC-EX's own text protocol, not raw LCC or CBUS frames. The adapter sends `<L>` to introduce itself. The CSB1 then answers one line per `<L>`, giving each event it sends (`<LS x...>`) and each event it listens for (`<LL index x...>`). It ends with `<LR>` ("ready to roll") (`EXRAIL2Parser.cpp:67-140`). Afterwards the adapter reports an arrived event as `<L index>`, and EX-RAIL starts the matching `ONLCC` or `ONACON` handler as a new task (`EXRAIL2Parser.cpp:144-150`). Events EX-RAIL raises go out as `<L x...>` (`EXRAIL2.cpp:1166-1182`).
4. Which port: the adapter's stream becomes `LCCSerial` on whatever stream the `<L>` arrives on (`EXRAIL2Parser.cpp:68`). The code does not name a port. Any command stream the CSB1 reads (USB, a hardware serial with `SERIALn_COMMANDS`, or a WiFi client) can be the adapter's port. The WiFi case is an inference from the code; nothing documents it.
5. Baud: every `SERIALn_COMMANDS` port opens at 115200 (`SerialManager.cpp:55-85`). On an ESP32 (the CSB1), `Serial2` opens on GPIO 16 (RX) and GPIO 17 (TX) (`SerialManager.cpp:75-78`).
6. Only one adapter: `LCCSerial` is a single pointer (`EXRAIL2.h:269`). A second `<L>` on another stream takes it over.
7. The handshake can repeat: after `<LR>` the counters reset "to allow a second pass" (`EXRAIL2Parser.cpp:76-78`), so an adapter that restarts can introduce itself again. Whether the CSB1 tells a restarted adapter anything after the CSB1 itself resets is not in the code read; the adapter would have to notice and send `<L>` again (UNVERIFIED).
8. The replacement CSB1's firmware version is still unknown (H3). Everything above holds only if it runs 5.6.6 or later and is built with an EX-RAIL script that uses the LCC macros.

## 2. The adapter hardware

1. DCC-EX documents no LCC or CBUS adapter. The EX-RAIL command reference lists the LCC and CBUS commands with no transport, board or wiring (read through a fetch summary, so not verbatim: UNVERIFIED wording). The dcc-ex.com home page, hardware lists and the DCC-EX GitHub organisation show no adapter, and a repository search for "LCC" returns 0 repositories.
2. No board, firmware, maintainer, licence, release date or price was found. CAD price: none listed. Dealer and supplier pages were not read.
3. Third-party LCC or CBUS boards that might speak DCC-EX's `<L>` protocol were not searched: UNVERIFIED. Asking DCC-EX (support page or Discord) is the way to settle whether an adapter exists outside the public docs.
4. So a KITT route c means a KITT-built adapter (option B or C below). The protocol in section 1 is small enough for a Mega or Nano sketch: send `<L>`, record the `<LL>` index list, then write `<L index>` per received event.

## 3. Free UART pins on the EX-CSB1

1. The USB-C port is the CH340C to ESP32 UART0 (`ex-csb1.toml` line 21). It is the Pi's link (the CSB1 port owner) and cannot also be the adapter.
2. `Serial2` (GPIO 16 and 17) is the only spare hardware serial that DCC-EX opens with known pins on an ESP32 (section 1 fact 5).
3. With an EX-MotorShield8874 stacked (`EXCSB1_WITH_EX8874`), track D uses GPIO 16 and GPIO 17 (`MotorDrivers.h:114-118`). `Serial2` and the shield then cannot both work. This matches `ex-csb1.toml` line 24: "with a shield fitted no GPIO is free".
4. Without the shield (`EXCSB1`, `MotorDrivers.h:109-111`), GPIO 16 and 17 are not used by the tracks. Whether they reach a header pin a cable can use is on the CSB1 schematic, which `ex-csb1.toml` says KITT has not mapped (UNVERIFIED).
5. `Serial1` on an ESP32 opens with no pins given (`SerialManager.cpp:83-84`). On many ESP32 modules those default pins are the flash pins (inference, UNVERIFIED for the CSB1).
6. Effect on other decisions: P5-127's options for a dedicated RailSync output add the 8874 shield as tracks C and D. Route c on `Serial2` and the 8874 shield exclude each other unless DCC-EX's pins are changed in a custom build.

## 4. What route c asks of the turnout Megas

1. Each turnout Mega has an MCP2515 on KITT's CAN bus (D-408, D-397). No KITT CAN message set exists yet (P5-105).
2. A KITT-built adapter (options B, C) listens to KITT's own frames and translates them to `<L index>`. The Megas need no LCC or CBUS. The message set (P5-105) must then include a "lined" report the adapter can map to an EX-RAIL event, with the freshness rules P5-105 asks for.
3. A third-party LCC or CBUS adapter (option D), if one exists, would need the Megas to speak OpenLCB or MERG CBUS on the bus instead of a KITT message set. That is a large firmware change with no DCC-EX-documented partner.
4. D-400 (Pi gateway listen-only, nodes do not depend on hearing it): a KITT-built adapter can also be listen-only, so the nodes do not depend on it either. It is the second listener that `review/phase5-step2-communications-2026-12-22.md:336` anticipates ("once a listener other than the Pi exists"). CAN listen-only nodes do not acknowledge frames; the bus needs at least one other node that does (fact of CAN, not KITT-checked).
5. D-408 (one Mega per turnout on CAN): unchanged by options B and C.

## 5. Failure behaviour

1. A `LATCH` flag has no expiry. `LATCH` and `UNLATCH` set and clear a flag (`EXRAIL2.cpp:780-786`), and `IF(id)` reads it as on while set (`EXRAIL2.cpp:462`). Nothing clears it over time.
2. If the adapter or the bus dies, EX-RAIL receives no more `<L index>` lines. It does not notice the silence: nothing in the `<L>` code tracks time. Any "lined" state set by an `ONLCC` handler stays set. This is the same gap D-400 (1) closed for the Pi with "the latch must expire on its own (an EX-RAIL timeout)".
3. EX-RAIL has the timing tools to build an expiry, but no ready-made one: `ATTIMEOUT(vpin,timeout)` with `IFTIMEOUT` waits on a sensor with a limit (`EXRAIL2.cpp:740-756`), and `AFTER` waits for a sensor to stay off (`EXRAIL2.cpp:758-768`). An expiry pattern (each "lined" event restarts a timer, and the latch drops when the timer runs out) would have to be written and bench-tested. Inference: not checked on hardware.
4. Route c therefore does not remove the latch-expiry work. It moves the "lined" source off the Pi, but a dead adapter fails unsafe the same way a dead Pi does, unless the expiry exists.

## Options

| Option | How it works | Pros | Cons | Effect on the rest |
|---|---|---|---|---|
| A. No route c (route a only) | The Pi's CSB1 port owner sets `LATCH` from node reports (D-249 first build), with the D-400 latch expiry | No new hardware; already decided | Pi software is the only "lined" source (P5-104); trains wait whenever the Pi is down | Q-163 (a) keeps runs through turnouts supervised indefinitely |
| B. KITT-built adapter on CSB1 `Serial2` | Nano or Mega with an isolated CAN transceiver, listen-only on the turnout bus, writes `<L index>` to GPIO 16/17 at 115200 | EX-RAIL hears "lined" with the Pi offline; Megas unchanged | New board and firmware to write and test; needs GPIO 16/17 on a header (UNVERIFIED); expiry still needed | Excludes the 8874 shield, so P5-127 needs a RailSync source other than tracks C/D |
| C. KITT-built adapter over WiFi | Same adapter with an ESP32, connecting to the CSB1's WiFi command port and sending `<L>` there | No CSB1 pins used; works with the 8874 shield | WiFi drop-outs on a safety signal; WiFi `<L>` use is an inference from code, not documented | Adds WiFi to the safety path; expiry essential |
| D. Megas speak LCC or CBUS, third-party adapter | Nodes send OpenLCB or CBUS events; an adapter that speaks `<L>` passes them on | Standard buses; other LCC or CBUS gear could join | No DCC-EX-documented adapter found; large Mega firmware change; the P5-105 message set work changes completely | Replaces KITT's own CAN message set |

## Open items

1. Does any LCC or CBUS adapter that speaks DCC-EX's `<L>` protocol exist outside DCC-EX's public docs? Ask DCC-EX (support page or Discord). Not done: posting is outside this check.
2. Are the CSB1's GPIO 16 and 17 on a header a cable can reach without the 8874 shield? Needs the CSB1 schematic (`ex-csb1.toml` S5) or a look at the board.
3. The replacement CSB1's firmware version (H3) and whether it can be rebuilt with an EX-RAIL script that uses the LCC macros.
4. An EX-RAIL latch-expiry pattern, written and bench-tested, is needed for route a and for every route c option.
5. Whether `Serial1` has usable pins on the CSB1: answered in the D-527 section (none free; a custom build would need to assign it).

## Physical check (D-527, added 03:44 UTC)

Ron XV asked, under D-527 (physical possibility first), for the adapter's connector and power, the CSB1's real free UART pins and logic level, and whether the adapter can connect with the shield fitted. Source added: DCC-EX `EX-CSB1` KiCad files, commit 1551b3c (2025-02-18, title block "EX-ESP32-CS RevB 2024-07-01"), `EX-CSB1.kicad_pcb`, pads of U103 (the ESP32-WROOM-32E) and their net names.

1. **Adapter connector and power: none to confirm.** DCC-EX documents no adapter (section 2), so there is no datasheet for a connector, a supply or a logic level. A KITT-built adapter (options B, C) would set them itself; nothing is chosen yet.
2. **Which header pins Serial2 lands on.** In the PCB file, U103 pad 27 is net `/d11` and pad 28 is net `/a5`. In the ESP32-WROOM-32E pin table, pad 27 is IO16 and pad 28 is IO17. The same table puts IO21 on pad 33 and IO22 on pad 36, and the PCB has `/sda` and `/scl` there, which matches `ex-csb1.toml` (SDA = IO21, SCL = IO22). So Serial2 RX (IO16) is the Uno-header pin D11, and Serial2 TX (IO17) is the Uno-header pin A5. Confirmed from the Espressif ESP32-WROOM-32E datasheet v2.1 (2026-08-05), Table 3 Pin Definitions: pin 27 is IO16, pin 28 is IO17 ("GPIO17, HS1_DATA5, U2TXD"), pin 33 IO21, pin 34 RXD0, pin 35 TXD0, pin 36 IO22.
3. **Logic level: 3.3 V.** The module runs from `+3V3` (U103 pad 2). A 5 V adapter such as a Mega or a 5 V Nano would need a level shifter on its TX line into IO16. Datasheet v2.1 gives VIH from 0.75 x VDD to VDD + 0.3 V (Table 15, DC Characteristics, 3.3 V, 25 °C), and Table 13 limits VDD33 to 3.6 V. At VDD = 3.3 V the highest allowed input is 3.6 V, so a 5 V TX line into IO16 is outside the rating. The datasheet does not call the pins 5 V tolerant. A ground wire between the adapter and the CSB1 is needed for a UART link.
4. **With the EX-MotorShield8874 fitted: no.** DCC-EX's `EXCSB1_WITH_EX8874` uses IO16 as track D's signal pin and IO17 as track D's fault pin (`MotorDrivers.h:114-118`). Those are the same nets, D11 and A5, that Serial2 needs. With the shield stacked, the adapter cannot use Serial2. `ex-csb1.toml` already says no GPIO is free with a shield fitted.
5. **Without the shield: yes, physically.** D11 and A5 are pins on the Uno-shaped headers (J107, J108, J112, J113), and no other DCC-EX CSB1 function uses IO16 or IO17. From the PCB file: D11 is J107 pin 7 (1x10 socket) and A5 is J112 pin 6 (1x6 socket), both 2.54 mm vertical female sockets. The only other footprint on either net is a board graphic; no resistor or other part loads them. J108 (1x8 socket) has +3V3 (pins 2 and 4), +5V (pin 5) and GND (pins 6 and 7), so the adapter could take its ground there; whether it may also take power there (current budget) was not read: UNVERIFIED.
6. **Other UARTs.** U103 pads 17 to 22 (the flash pins) are unconnected on the CSB1, and pads 34 and 35 are the USB link. No other UART pins are free. Serial1 has no usable pins on the CSB1 without a custom build that assigns it to free GPIO, and with the shield there is none (section 3 item 5, now answered for the board, still UNVERIFIED for a custom pin map).
7. **End to end for option B (without the shield):** turnout Mega (MCP2515, 5 V) to CAN bus to adapter (isolated CAN transceiver, listen-only) to adapter MCU to a level shifter to CSB1 header D11 (IO16, RX) and A5 (IO17, TX), with a ground wire. Every part except the CSB1 nets in items 2 and 5 is unchosen, so this chain is not yet checkable end to end under D-527.
