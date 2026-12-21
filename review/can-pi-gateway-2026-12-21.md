# CAN-to-Pi gateway for the turnout nodes (2026-12-21)

Research only. No files changed, nothing bought or powered (D-215). Pages read 2026-12-21 UTC (2026-12-20 Vancouver, UTC-7). Rates: Bank of Canada Valet, observation 2026-12-18, fetched this session: USD/CAD 1.4426, GBP/CAD 1.8441. CAD figures exclude GST, PST, duty and shipping. "(est.)" or "unverified" marks anything not read from a source this session. This note merges three research sections (USB-to-CAN adapters, a KITT-built gateway, LCC-native adapters) after an adversarial check. The last section lists the changes.

## Answer

- **Recommended: DSD TECH SH-C30G**, behind the D-267 USB isolator, in listen-only mode. Its maker states it ships with candleLight (gs_usb) firmware on an STM32F072. The candleLight and kernel sources show that the listen-only setting reaches the bxCAN silent mode. It has its own isolated supply, so it needs no bus power. Weak points: no published isolation rating, and no Canadian seller price was read.
- **Runner-up: Innomaker USB2CAN-Module.** Of the low-cost adapters, it is the only one with a published isolation rating (1.5 kV DC for 1 min) and a price read from the maker (USD 34.99). The maker page does not state the Linux driver (gs_usb) or listen-only support, so both must be confirmed on receipt. It needs a DB9-to-RJ45 adapter.

The LCC-native adapters (RR-CirKits Buffer-USB, SPROG USB-LCC) need power on RJ45 pins 7 and 8, and D-397 keeps 12 V off the Cat pairs. A KITT-built gateway meets every constraint, but it takes 3 to 5 days (est.) to build a part that can be bought.

## Comparison

| Option | Isolation | Linux path | Listen-only | Connector to Cat5e RJ45 | Price CAD | Availability | Fail-safe on gateway loss |
|---|---|---|---|---|---|---|---|
| DSD TECH SH-C30G | Galvanic, isolated DC-DC; no rating published | gs_usb (candleLight, per maker); can0 | Yes, inferred from source (bxCAN silent mode); not tested on this board | 4-pin 5.0 mm terminal block to an RJ45 breakout (est.) | 28.84 to 86.54 from secondary listings (USD 19.99 to 59.99), none current | Best Buy Canada and Newegg listings exist; pages returned 403; stock unread | USB loss removes can0; repeats stop; latches expire (D-249) |
| Innomaker USB2CAN-Module | 1.5 kV DC 1 min, 3 kV DC 1 s (maker) | SocketCAN demos (maker); gs_usb unverified | Unverified | DB9 male to a DB9-to-RJ45 adapter (est.) | 50.48 (USD 34.99 sale, maker page) | Maker page shows "Add to cart"; stock not stated | As above, if gs_usb |
| PEAK PCAN-USB opto IPEH-002022 | Up to 500 V (PEAK) | peak_usb, enabled in Pi OS rpi-6.12.y | In driver; applied only when device_rev > 3 | DB9 (CiA 106) to a DB9-to-RJ45 adapter (est.) | 460 to 854 from secondary listings (USD 319 to 591.90), unverified | Unread (Grid Connect HTTP 429) | As above |
| CANable 2.0 | None stated | slcan as shipped; candlelight optional (canable.io) | Unverified for the 2.0 build | 4-pin screw terminal (CANH, CANL, 5V, GND) | 50.49 (USD 35.00, third-party mirror), unverified | Openlight store HTTP 429 | As above; fails the D-397 "isolated transceiver at every node" wording (est. reading) |
| CANable Pro | 2.5 kV (canable.io) | As CANable | As CANable | Not stated | Not sold | Archived | n/a |
| RR-CirKits LCC Buffer-USB | 2,500 V digital isolation (maker; Vrms or VDC not stated) | GridConnect ASCII on a serial port (est.); no can0 without OpenMRN hub or JMRI | No hardware listen-only; ACKs frames (est.) | Two RJ45 loop-through jacks | 115.34 MSRP (USD 79.95, currency taken as USD); 94.12 at Midwest Model RR (USD 65.24) | Midwest out of stock; BC dealer Caboose Coffee Hobbies, stock unread | Reader stops, repeats stop, latches expire |
| SPROG USB-LCC | "Galvanically isolated", no rating | As Buffer-USB (est.) | As Buffer-USB | RJ45 not stated | 92.21 ex VAT (GBP 50.00); 110.65 inc VAT (GBP 60.00) | In stock (UK); shipping to Canada not read | As Buffer-USB |
| KITT-built (Mega, MCP2515, ISO1042, slcan) | ISO1042, VIOWM 1060 Vrms (TI) | slcan in Pi OS rpi-6.12.y; slcan0 | Firmware refuses all transmits; MCP2515 listen-only available | Two RJ45 jacks on the board | About 64 for parts plus about 51 for the USB isolator (not rechecked) | ISO1042BDWVR 0 in stock at DigiKey.ca, due 2027-02-02 (not rechecked) | Tty hangup unregisters slcan0; repeats stop; latches expire |

Every option sits behind the D-267 USB isolator on the Pi side.

## Facts common to the SocketCAN options

- Raspberry Pi OS kernel rpi-6.12.y, bcm2712_defconfig (Pi 5): CONFIG_CAN_SLCAN, CONFIG_CAN_GS_USB, CONFIG_CAN_PEAK_USB, CONFIG_CAN_8DEV_USB and CONFIG_CAN_EMS_USB are all `=m` (read). bcm2711_defconfig (Pi 4) was not re-read this session.
- gs_usb (mainline): a device that reports GS_CAN_FEATURE_LISTEN_ONLY gets CAN_CTRLMODE_LISTENONLY. On open, the driver passes the listen-only flag to the device. USB IDs in the table: 1d50:606f (GS USB), 1209:2323 (candleLight), 1cd2:606f, 16d0:10b8, 16d0:0f30, 1209:ca01.
- candleLight_fw: the set-mode request passes the host flags to `can_enable()`, which stores them in `channel->feature`. `can_drv_enable()` then sets CAN_MODE_SILENT when the listen-only flag is set. bxCAN boards report listen-only. The README lists the DSD TECH SH-C30A (STM32F072xB) but not the SH-C30G. It says STM32G431 boards (example: CANable-MKS 2.0) are "not supported by this project yet".
- peak_usb pcan_usb.c: ctrlmode_supported includes LISTENONLY, but `pcan_usb_start()` applies it only when `device_rev > 3`. An older PCAN-USB revision would ignore listen-only without any error. On receipt, check `ip -details link show can0` and run a bus test.
- slcan (mainline and rpi-6.12.y): listen-only is the only control mode it advertises. On open it sends `L\r` when listen-only is set, otherwise `O\r`. The bitrate table includes 125000 (`S4`). It parses `e` (error) and `s` (state) lines.
- systemd-networkd `[CAN]` section: `BitRate=` (systemd 239) and `ListenOnly=` (systemd 246; "the interface neither transmit CAN frames nor send ACK bit"). Whether the KITT Pi uses systemd-networkd or NetworkManager is unverified.
- Listen-only is set by the host, and none of the bought adapters enforces it in hardware. D-228 then depends on the Pi configuration: ListenOnly=yes, a start-up check of `ip -details link show can0`, and no Pi service opening a transmit socket.
- Timestamps (D-358): SocketCAN receive timestamps use the system real-time clock, which is UTC when NTP keeps the Pi clock (est.). Freshness checks use the monotonic clock, so a clock step cannot extend a latch (est.). candleLight's hardware timestamp is a device counter and is not recorded as a time.

## Option sections

### DSD TECH SH-C30G (recommended)

- Maker page:
  - "Galvanic Isolation" with an isolated supply; no voltage rating.
  - STM32F072C8T6; ships with candleLight (gs_usb); USB Type B.
  - 4-pin 5.0 mm terminal: CAN_L, CAN_H, isolated GND, isolated +5 V. The specification list gives CAN_H, CAN_L, GND only.
  - "Built-in 120Ω termination (disable if bus has two)"; the method of disabling it is not stated.
- It is powered from USB through its own isolated converter, so it takes nothing from pins 7 and 8 (D-397).
- Price: no seller page was read. Secondary listings:
  - Amazon.com USD 19.99 (SpecPicks data of 2026-04-23, stale) = CAD 28.84.
  - Newegg USD 43.99 (search snippet) = CAD 63.46.
  - Bigamart USD 59.99 (search snippet) = CAD 86.54.
  - Best Buy Canada product 19688286 and a Newegg.ca listing returned 403.
- Isolation: with no published rating, the D-267 USB isolator is the rated barrier and the adapter is a second, unrated barrier.

### Innomaker USB2CAN-Module (runner-up)

- Maker page:
  - Isolation "1.5K VDC/min, 3K VDC/1s".
  - STM32F0, 48 MHz; Micro USB.
  - D-SUB 9; the page gives no pinout.
  - "120 Ohm resistor selectable jumper".
  - C and Python Socket-CAN demos.
- The page does not state gs_usb, the USB ID or listen-only. The candleLight README does not list this board.
- Price: USD 34.99 sale and USD 39.99 regular (maker page) = CAD 50.48 and 57.69.

### PEAK PCAN-USB opto-decoupled IPEH-002022

- PEAK page:
  - "Galvanic isolation on the CAN connection up to 500 V (only for IPEH-002022)".
  - D-Sub 9: pin 2 CAN_L, pin 7 CAN_H, pins 3 and 6 GND, pins 1 and 9 optional +5 V.
  - Termination by solder jumper.
  - Linux drivers for kernel 2.6 and higher.
  - No price.
- Price, from secondary listings only and all unverified:
  - USD 319.00 in a search snippet from an unreliable listing = CAD 460.19.
  - Newegg USD 549.99 and 591.90 = CAD 793.41 and 853.88.
- Of the bought options it has the best-documented driver path. It costs about 5 to 30 times the SH-C30G listing prices.

### CANable 2.0 and CANable Pro (not recommended)

- canable.io, CANable 2.0:
  - slcan firmware as shipped; candlelight as an alternative ("no FD support").
  - USB-C; 4-pin screw terminal (CANH, CANL, 5V, GND); termination switch.
  - No isolation stated.
  - The MCU is not named. STM32G431 is unverified.
- With no isolation, the CAN island's reference joins the isolated side of the USB isolator. If the gateway counts as a node, that does not meet D-397's "isolated transceiver at every node" (est. reading).
- CANable Pro: 2.5 kV galvanic isolation; listed as archived.

### RR-CirKits LCC Buffer-USB and SPROG USB-LCC

- Buffer-USB (RR-CirKits page):
  - "2,500 Volt Digital isolation between CAN bus LCC and USB port".
  - Dual RJ45 loop-through; USB Type B.
  - Powered from the LCC bus and USB. "Requires a powered LCC bus", with a 10 mA bus load.
  - Prices: MSRP $79.95, $71.96 for 1 to 3, $67.96 for 4 or more. The currency is not named and is taken as USD: CAD 115.34, 103.81 and 98.04.
  - Terminator Pair: $16.50, $14.85 and $14.03 = CAD 23.80, 21.42 and 20.24.
  - Midwest Model RR: USD 65.24, out of stock.
  - Canadian dealers listed: Caboose Coffee Hobbies (Campbell River, BC), The Dispatcher (Calgary, AB), Lark Spur Line and The Credit Valley Railway (ON). Stock and CAD prices unread.
- USB-LCC (SPROG page): "Galvanically isolated"; "takes power from USB and requires power from the LCC network"; GBP 60.00 inc VAT, GBP 50.00 ex VAT; In Stock. RJ45, termination and protocol are not stated.
- Bus power and D-397: S-9.7.1.1 runs pin 7 in parallel through every node, and pin 8 through every node that does not supply power (review section 4).
  - A local power inserter at the gateway end that does not pass pin 8 onward might power only the adapter.
  - Pin 7 would still reach every node. KITT nodes do not join pin 7 to pins 3 and 6.
  - Feasibility is unverified, and it needs an owner decision in any case.
- Host side: JMRI lists both adapters as OpenLCB connections, with no protocol detail. GridConnect frames take the form `:X<8 hex id>N<data>;` (OpenLcbCLib and JMRI documentation, from search results, not fetched). slcan cannot read GridConnect (est.), so the Pi needs OpenMRN `hub`, JMRI or a receive-only serial reader.
- These adapters ACK frames and can transmit (est.), so D-228 depends on Pi software only.
- The OpenLCB CAN frame standard requires LCC nodes to operate correctly with error-free 11-bit frames on the segment (search result, not fetched). That rule does not bar a private 11-bit KITT protocol from an LCC cable. Private 29-bit frames would conflict (est.).

### KITT-built gateway (Mega, MCP2515, ISO1042, slcan firmware)

- Feasible. Build it on a Mega with the 16U2 (ttyACM, CDC class driver) and run slcan at 500000 baud. The firmware answers BEL to every t, T, r and R from the Pi and never transmits them, which enforces D-228 in the gateway.
- Kernel slcan: the 1 s wait in `slcan_transmit_cmd()` ends when the command is written to the tty; it does not wait for a reply from the adapter. Commands sent while the Mega is in its bootloader after a DTR reset are lost without an error. The gateway must therefore configure itself at 125 kbit/s at boot, and the Pi must confirm identity (`N`) and live traffic before use.
- Throughput (recomputed; the original figures are correct):
  - Extended 8-byte frame: 131 bits nominal (954 frames/s), 160 bits with worst-case stuffing (781 frames/s).
  - Standard 8-byte frame: 111 and 135 bits (1126 and 926 frames/s).
  - slcan lines at 8N1: 115200 baud gives 426 extended frames/s (371 with a Z timestamp) and 523 standard; 500000 gives 1851 and 2272; 1000000 gives 3703 and 4545.
  - A saturated extended-frame bus needs 257,580 baud.
  - A steady load of 45 frames/s is 4.7 % of the bus.
  - A 60-frame burst at 115200 leaves about 27 to 28 frames queued, and the last one arrives about 64 ms late.
- Correction to the service deadline: at 500000 baud a blocking 27-character line takes 0.54 ms, which is longer than the shortest extended frame (0.536 ms). Non-blocking serial writes are required at both 500000 and 115200.
- AVR UART at 16 MHz with U2X: 500000 (UBRR 3) and 1000000 (UBRR 1) are exact; 115200 runs at 117,647 (+2.1 %). CH340 receive tolerance is about 2 % (unverified).
- Cost: about CAD 64 in parts plus about CAD 51 for the USB isolator (a listing, not a quote). The DigiKey.ca figures were not re-read. Build and bench test: 3 to 5 days (est.).
- Failure handling to keep for any option:
  - A rolling sequence counter in every node frame, so a stale or replayed "lined" frame is refused.
  - On any reported overrun, the Pi drops all latches at once.

## Wiring to the Cat5e bus (all SocketCAN options)

- S-9.7.1.1 (review section 4): 1 CAN_H, 2 CAN_L, 3 CAN_GND, 6 shield (the node joins 3 and 6); 7 PWR_NEG, 8 PWR_POS.
- DB9 adapters: RJ45 1 to DB9 7, RJ45 2 to DB9 2, RJ45 3 and 6 to DB9 3. Leave RJ45 7 and 8 unconnected (est. parts).
- Terminal-block adapters: a two-jack RJ45 screw-terminal breakout wired in parallel (est.). Pins 1, 2 and 3/6 go to CAN_H, CAN_L and isolated GND. Leave the adapter's isolated +5 V unconnected.
- Termination: adapter terminator off; plug-in end terminators only. Commissioning check: 60 ohm between RJ45 pins 1 and 2 with the bus unpowered.

## Safety checks

- D-228: each option keeps the Pi as a listener only when configured to do so. Bought SocketCAN adapters depend on host listen-only (gs_usb), and the LCC adapters on Pi software. Only the KITT-built gateway refuses transmits in its own firmware.
- D-249: USB loss, an adapter failure or a stopped reader stops the repeats. The Pi then sends `</ UNLATCH id>` at expiry, and trains wait.
- D-249 gap found: if the Pi itself stops, a latch already set on the CSB1 stays set.
  - The lcc section quotes DCC-EX: a sensor latched by a sequence "can only be unlatched by the sequence" (not re-read).
  - D-249 lists "Pi down" as a case where the train waits.
  - The first build therefore does not meet D-249 for a Pi failure until the CSB1 latch has its own expiry (EX-RAIL timeout, est.) or route c exists.
- D-267: every option reaches the Pi through USB only, each behind a USB isolator. Nothing on GPIO, no CAN HAT.
- D-327 and D-397: the isolated adapters (SH-C30G, Innomaker, PEAK, Buffer-USB, USB-LCC, KITT-built) add a barrier between the CAN island and the Pi in addition to the USB isolator. The CANable 2.0 does not. None of the bought adapters publishes a rating in the ISO1042 class (VIOWM 1060 Vrms).
- Listen-only and ACK: a listen-only gateway sends no ACK and no error frames, so every node frame needs another active node to ACK it. With two or more nodes powered, that condition is met. A single node on the bench with only the gateway gets an ACK error on every frame and retransmits without end (est.; ISO 11898-1 not read).
- Heartbeat conflict: review section 4 (failure table, "Cable cut") and open point 4 have the nodes act on a gateway heartbeat at the highest priority. A listen-only gateway cannot send one.

## Owner decision

1. Gateway type:
   - SH-C30G behind the USB isolator in listen-only mode, with the Innomaker as the fallback. Nothing is bought before D-215 is met and a Canadian price is read.
   - Or a KITT-built gateway.
2. Heartbeat rule:
   - (a) The gateway sends one fixed, rate-limited heartbeat frame. It is then not listen-only, but the frame is not a command under D-228 (est.).
   - (b) The nodes do not depend on a gateway heartbeat, and fail safe through latch expiry only.

## Open points

1. Gateway heartbeat or strict listen-only (nano-node open point 4).
2. CSB1 latch expiry when the Pi stops (the D-249 gap above): an EX-RAIL timeout or route c.
3. SH-C30G: Canadian price and stock (Amazon.ca, Best Buy Canada), the isolation rating from DSD TECH, and how its terminator is disabled.
4. Innomaker: USB ID, gs_usb binding and listen-only, tested on receipt.
5. CAN island reference: floating or bled at the gateway (nano-node open point 3). With an isolated adapter, the adapter's isolated GND is the gateway-side CAN_GND.
6. Whether the Pi uses systemd-networkd, so `ListenOnly=yes` can be set persistently.
7. bcm2711_defconfig (Pi 4) CAN options, if the Pi is a Pi 4.
8. Checks on receipt, before connecting to the bus:
   - `lsusb` shows a gs_usb ID.
   - `ip -details link show can0` reports LISTEN-ONLY at 125000.
   - The terminator is off.
   - Continuity is open between the USB shell and the CAN GND.

## Adversarial check

| Item | Was | Now | Source |
|---|---|---|---|
| CANable 2.0 connector | Screw terminal CAN_H, CAN_L, GND | 4-pin screw terminal CANH, CANL, 5V, GND | canable.io |
| CANable 2.0 firmware | gs_usb unverified, may need Openlight's own build | canable.io offers candlelight as alternative firmware ("no FD support"); listen-only in that build unverified | canable.io |
| CANable 2.0 MCU | STM32G431 | Not named on canable.io; G431 unverified. The candleLight README's G431 example is the CANable-MKS 2.0 | canable.io; candleLight_fw README |
| CANable 2.0 and D-397 | Meets D-327 through the USB isolator | Does not meet the D-397 "isolated transceiver at every node" wording if the gateway counts as a node (est.) | KITT decision D-397 |
| candleLight listen-only | Inferred from bxcan.c | Chain confirmed: set-mode request to `can_enable()` stores host flags in `channel->feature`; `can_drv_enable()` sets CAN_MODE_SILENT | candleLight_fw usbd_gs_can.c, can_common.c, bxcan.c |
| gs_usb ID table | 1d50:606f and 1209:2323 named | Six IDs listed | torvalds/linux gs_usb.c |
| SH-C30G price | About CAD 29 to 63 | CAD 28.84 to 86.54 from secondary listings only; the USD 19.99 figure is from April 2026 data; no seller page read | Search results (SpecPicks, Newegg, Bigamart); bestbuy.ca and newegg.ca HTTP 403 |
| SH-C30G terminal order | CAN_L, CAN_H, GND, +5 V | Maker page gives that order and also "CAN_H, CAN_L, GND" in its specification list; confirm on receipt | deshide.com |
| Innomaker termination | Jumper | Confirmed ("selectable jumper"); stock not stated; regular price USD 39.99 = CAD 57.69 added | inno-maker.com |
| PEAK IPEH-002022 price | About CAD 460 | CAD 460 to 854 (USD 319 to 591.90), all secondary and unverified | Search results (Newegg, retailer snippet); gridconnect.com HTTP 429 |
| PEAK Linux statement | In mainline from 3.4 (PEAK Linux page) | Product page says drivers for kernel 2.6 and higher; the 3.4 statement was not re-read | peak-system.com PCAN-USB page |
| slcan kernel support on Pi OS | e and s parsing and bitrate support unverified for the Pi kernel | Present in rpi-6.12.y slcan-core.c, with listen-only (`L`) | raspberrypi/linux rpi-6.12.y |
| slcan command timeout | Waits up to 1 s for the adapter; a timeout fails the open | The 1 s wait ends when the command is written to the tty; no adapter reply is awaited, so commands lost in the bootloader fail silently | torvalds/linux slcan-core.c |
| DIY service deadline | Non-blocking writes required at 115200; 0.54 ms per line at 500000 | Non-blocking writes required at 500000 too (0.54 ms exceeds the 0.536 ms shortest frame) | Computed |
| DIY burst queue | 28 frames | 27 to 28 frames (60 minus 426 x 0.0768 = 27.3) | Computed |
| systemd ListenOnly | est. | `ListenOnly=` exists (systemd 246); `BitRate=` (239) | freedesktop.org systemd.network |
| Buffer-USB terminator pair | Two price tiers | Third tier $14.03 for 4 or more = CAD 20.24 | rr-cirkits.com |
| Buffer-USB Canadian dealer | Caboose Coffee Hobbies (BC) | Confirmed: Campbell River, BC; stock unread | rr-cirkits.com dealer page |
| Private 11-bit frames on an LCC cable | Must never share a cable (est.) | OpenLCB requires LCC nodes to tolerate error-free 11-bit frames; 29-bit private frames would conflict (est.) | Search result on OpenLCB CAN frame transfer standard |
| D-249 coverage | Pi failure listed as out of scope | Pi failure is a D-249 case ("Pi down" means the train waits); the CSB1 latch needs its own expiry | KITT decision D-249 |
| Isolation class | Isolated adapters give two barriers | Neither low-cost adapter publishes a rating in the ISO1042 class | ti.com ISO1042; maker pages |
| Rates | 1.4426 and 1.8441 | Confirmed, 2026-12-18 observations | Bank of Canada Valet |
| Unchanged after recheck | Kernel config options (bcm2712), pcan_usb device_rev > 3, SPROG USB-LCC price, stock and power, Buffer-USB isolation, power and prices, Midwest USD 65.24 out of stock, ISO1042 VIOWM 1060 Vrms, all CAN bit-time and serial-rate arithmetic, every USD and GBP conversion | | Sources above |

Not rechecked this session: DigiKey.ca prices, the ADuM3160 rating, B0505S isolation, MCP2515 datasheet text, OpenMRN hub usage, DCC-EX LCC hooks, the bcm2711 defconfig and the CH340 figures.

Sources fetched this session:
- Bank of Canada Valet: FXUSDCAD and FXGBPCAD.
- Maker and seller pages: deshide.com/product-details_SH-C30G.html, inno-maker.com/product/usb-can/, canable.io, peak-system.com PCAN-USB page, sprog-dcc.co.uk/usb-lcc, rr-cirkits.com (description and dealer pages), midwestmodelrr.com/rrclcc-buffer-usb, ti.com/product/ISO1042.
- Firmware and kernel sources: github.com/candle-usb/candleLight_fw (README, src/can/bxcan.c, src/usbd_gs_can.c, src/can_common.c); torvalds/linux (gs_usb.c, peak_usb/pcan_usb.c, slcan/slcan-core.c); raspberrypi/linux rpi-6.12.y (bcm2712_defconfig, slcan-core.c).
- Other documentation: freedesktop.org systemd.network; jmri.org OpenLCB Connections page.
- Search results only, not fetched: SH-C30G and IPEH-002022 listings, and the GridConnect and OpenLCB frame format.
- KITT notes read: decisions.md, review/nano-node-lamps-i2c-can-2026-12-21.md and review/turnout-interlock-2026-12-21.md.

The merged note, checked with the Flow text gate (result: CLEAN), is also saved at C:\Users\matt\AppData\Local\Temp\claude\s\306567943786\scratchpad\can-pi-gateway-2026-12-21.md. Nothing was written to the repository.
