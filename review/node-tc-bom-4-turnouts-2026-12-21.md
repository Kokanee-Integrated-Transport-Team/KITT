# Bill of materials: Nano turnout controllers for 4 turnouts

Written 2026-12-20. Research and writing only. Nothing is bought, built or powered (D-215). The owner places the orders (D-403).

Basis: D-395 and D-397 (design), D-387 (one controller per turnout), D-396 (4 three-lamp heads and 4 block lights per turnout), D-327 (floating certified supply, isolators), D-400 (SH-C30G gateway), D-403 (this purchase), and review/nano-node-lamps-i2c-can-2026-12-21.md.

Currency: CAD. Prices exclude GST, PST, duty and shipping. USD converted at 1.4426 CAD per USD (Bank of Canada FXUSDCAD, 2026-12-18).
"Read 2026-12-20" means the price was read on a seller page today. "Unverified" means it was not read today (repo figure, search summary or estimate); the source is named. Limit of this session: 30 tool calls, so several lines are estimates.

## Test oval or full layout

D-403 says Ron's reading is that the 4 turnouts are the test oval's T1 to T4 (main shows T1 to T4, with pairs T1 with T2 and T4 with T3). The owner has not confirmed it, and it changes D-330 ("test oval runs on the Mega as hut 0 first"). The parts list is the same either way: one controller per turnout (D-387), 4 nodes plus the parts for one spare node. Only the cable run lengths, the servo lead lengths and the Cat5e length change, and they are estimates here. The full layout is 11 turnouts (D-396); this list covers 4 of them.

Quantities below are for 5 node sets (4 nodes plus the spare node's parts for bench checks) unless stated.

## Per node lines

| # | Line | Part number | Qty | Unit | Line | Seller, stock, lead time |
|---|---|---|---|---|---|---|
| 1 | Nano (ATmega328P) | Arduino A000005 | 5 | $38.68 CAD | $193.40 CAD | DigiKey.ca, 4,973 in stock, read 2026-12-20. Lead time unverified. Clone Nanos are cheaper (repo $13.14 CAD, 2026-12-19, unverified) |
| 2 | I/O expander | MCP23017-E/SP | 5 | $2.71 CAD | $13.55 CAD | DigiKey.ca, 9,779 in stock, read 2026-12-20. Lead time unverified |
| 3 | PWM lamp driver board (lamps wired source style so they are dark on reset, OE gated by the keep-alive) | Adafruit 815 (PCA9685) | 5 | $22.45 CAD | $112.25 CAD | PiShop.ca, price from repo 2026-12-19, unverified. Today's read failed. Stock and lead time unverified |
| 4 | Isolated CAN transceiver | ISO1042BDWR (296-51192-1-ND) | 5 | $9.84 CAD | $49.20 CAD | DigiKey.ca, 668 in stock, read 2026-12-20. Lead time unverified. SOIC, needs an adapter or a pad on the board |
| 5 | Isolated DC-DC for the transceiver, 5 V to 5 V, 200 mA | R1SX-0505-R (945-R1SX-0505-RCT-ND) | 5 | $7.35 CAD | $36.75 CAD | DigiKey.ca, 1,389 in stock, read 2026-12-20. SMD. The through-hole Murata MEE1S0505SC ($8.47 CAD) showed 0 in stock, 35 expected 2027-03-24, so it is not used |
| 6 | 5 V regulator, 1.5 A (derated to about 1.2 A, see the review) | OKI-78SR-5/1.5-W36-C (811-2196-5-ND) | 5 | $8.52 CAD | $42.60 CAD | DigiKey.ca, 43,623 in stock, read 2026-12-20. Lead time unverified |
| 7 | Turnout servo | Micro servo (SG90 class) | 5 | $4.15 CAD | $20.75 CAD | Repo figure 2026-12-19, unverified. Two DigiKey.ca searches returned nothing; source it from PiShop.ca or Amazon.ca. Stock and lead time unverified |
| 8 | Frog route relay (DPDT, 5 V coil, switched from the point contacts in hardware) and frog-enable relay (on the keep-alive) | Omron G2R-2 DC5 (39-G2R-2DC5-ND), 5 A contacts | 10 | $10.90 CAD | $109.00 CAD | DigiKey.ca, only 8 in stock, read 2026-12-20. Two short. Lead time unverified |
| 9 | Relay and emitter drivers, lamp-rail switch, keep-alive switching (6 per node) | 2N7000TA (2N7000TACT-ND) | 30 | $0.87 CAD | $26.10 CAD | DigiKey.ca, 65,293 in stock, read 2026-12-20 |
| 10 | Flyback and clamp diodes (1N4148 class and a 1N400x per relay) | est. | lot | $10.00 CAD | $10.00 CAD | Estimate, unverified |
| 11 | End-of-travel contacts, 2 per node (reed switches with a magnet, or microswitches) | Repo candidate, 2 reeds per $3.46 CAD | 5 sets | $3.46 CAD | $17.30 CAD | Repo figure 2026-12-19, unverified |
| 12 | IR emitters, 3 per node | TSAL6200 | 15 | $0.80 CAD | $12.00 CAD | DigiKey.ca, read 2026-12-20. Stock not shown. Lead time unverified |
| 13 | IR receivers, 3 per node (phototransistor or 38 kHz module, set by the foul-check design) | not chosen | 15 | $1.00 CAD | $15.00 CAD | Estimate, unverified. Part to be chosen with the emitter MOSFET drive |
| 14 | Keep-alive circuit parts (retriggerable timer, RC parts, gate) | not chosen (D-395 says the part is settled at the bench) | 5 | $6.00 CAD | $30.00 CAD | Estimate, unverified |
| 15 | Signal LEDs: 4 heads x 3 lamps + 4 block lights = 16 per node, 80 total | 3 mm LEDs, red, yellow, green, white | 80 | $0.30 CAD | $24.00 CAD | Estimate from a $0.30 CAD DigiKey.ca LED listing read 2026-12-20 (SMD 0805), so the 3 mm price is unverified |
| 16 | Lamp resistors, one per lamp, sized per colour at 10 mA from the 5 V source | 1/4 W lot | 5 kits | $8.00 CAD | $40.00 CAD | Estimate, unverified (repo: 3.3 kohm 1206 at $0.0446 CAD each, a different value) |
| 17 | RJ45 jacks for Cat5e CAN, 2 per node (in and out) | Wurth 615008144221 | 10 | $1.78 CAD | $17.80 CAD | DigiKey.ca, 583 in stock, read 2026-12-20 |
| 18 | Terminals, headers, perfboard, standoffs | est. | 5 sets | $12.00 CAD | $60.00 CAD | Estimate, unverified |

## Shared lines

| # | Line | Part number | Qty | Unit | Line | Seller, stock, lead time |
|---|---|---|---|---|---|---|
| 19 | 12 V accessory supply, certified desktop type, floating (D-327) | MEAN WELL GST40A12-P1J, 12 V 40 W | 1 | $26.94 CAD | $26.94 CAD | DigiKey.ca, read 2026-12-20. Currency not labelled on the page, taken as CAD. Approvals not shown on the page; confirm the cUL listing before ordering |
| 20 | 5 V regulators | included in line 6 | | | | |
| 21 | CAN terminators, 120 ohm, 2 at the physical ends (plus spares) | 120 ohm 1/4 W | 4 | $0.25 CAD | $1.00 CAD | Estimate, unverified |
| 22 | Cat5e cable and patch leads (bulk plus 4 leads) | est. | lot | $51.00 CAD | $51.00 CAD | Estimate, unverified. Cat5e is used for the CAN pair only; 12 V goes on its own cable (D-397) |
| 23 | CAN-to-Pi gateway, DSD TECH SH-C30G (listen-only, D-400) | SH-C30G | 1 | $28.84 CAD | $28.84 CAD | Unverified: $19.99 USD (Amazon.com via a search summary dated 2026-04-23) x 1.4426. Best Buy Canada has a listing (page refused, HTTP 403) and Amazon.ca was not read. Stock and lead time unverified |
| 24 | RJ45 breakout for the gateway | screw-terminal RJ45 board | 1 | $8.00 CAD | $8.00 CAD | Estimate, unverified (Amazon.ca) |
| 25 | Pi-side USB isolator (D-327, D-400) | USB isolator board | 1 | $51.00 CAD | $51.00 CAD | Repo figure (system-review.md, "two for about $102 CAD", listings), unverified. DigiKey.ca ADUM3160BRWZ at $18.82 (currency not labelled, 27,340 in stock, read 2026-12-20) is a bare 16-SOIC chip, not a board |
| 26 | CAN controller: MCP2515 plus crystal and load capacitors (5 sets: 5 controllers, 5 crystals, 10 capacitors). Crystal at 8 MHz, the frequency review/nano-node-lamps-i2c-can-2026-12-21.md gives as common for MCP2515 modules (the note marks it unverified); the library clock must match | MCP2515-I/P (MCP2515-I/P-ND) x 5 at $4.35 CAD = $21.75 CAD; Abracon ABL-8.000MHZ-B2 (HC-49/US, 18 pF load) x 5 at $0.51 CAD = $2.55 CAD; Vishay K220J15C0GF53L2 (22 pF C0G, radial) x 10 at $0.39 CAD = $3.90 CAD | 5 sets | $5.64 CAD | $28.20 CAD | DigiKey.ca, read 2026-12-20. Stock: MCP2515-I/P 1,256; crystal 1,710; capacitor 12,720. Prices are the price at 1 (the MCP2515 breaks are 1, 25 and 100; the page text read gave no price at 5 for the crystal or at 10 for the capacitor). The DigiKey part numbers of the crystal and capacitor were not shown on the page text read. The 22 pF capacitor is used as specified; the crystal's 18 pF load capacitance usually calls for about 27 to 33 pF with board stray, so confirm against the crystal datasheet. Lead time unverified |

## Optional

Street lamps: 3 per hut, not ordered now. Huts come after all phases (D-246, D-250). Nothing is priced.

## Lead times (D-404)

No seller lead time or shipping estimate to Vancouver was shown on any page read. Every lead time is therefore "unverified". Stock figures are listed above where read. Earlier repo shipping figure: DigiKey.ca $8.00 CAD under $100 CAD (not confirmed).

## Order list by seller

DigiKey.ca, read today (lines 1, 2, 4, 5, 6, 8, 9, 12, 17, 19, 26): $193.40 + $13.55 + $49.20 + $36.75 + $42.60 + $109.00 + $26.10 + $12.00 + $17.80 + $26.94 + $28.20 = $555.54 CAD. Line 8 is priced for 10 relays; 8 are in stock.

DigiKey.ca, parts not yet read (lines 10, 11, 13, 14, 15, 16, 18, 21), all estimates, unverified: $10.00 + $17.30 + $15.00 + $30.00 + $24.00 + $40.00 + $60.00 + $1.00 = $197.30 CAD.

PiShop.ca (line 3), unverified: $112.25 CAD.

Servos (line 7), PiShop.ca or Amazon.ca, unverified: $20.75 CAD.

Amazon.ca (lines 22, 23, 24, 25), unverified: $51.00 + $28.84 + $8.00 + $51.00 = $138.84 CAD.

Total before tax, duty and shipping: $1,024.68 CAD ($996.48 + $28.20), of which $555.54 CAD was read today and $469.14 CAD is unverified.

Four sellers is more than the one or two wanted. DigiKey.ca can supply lines 7 (if a servo is found), 11 to 16 and 18 once read; that would leave PiShop.ca or Adafruit for line 3 and Amazon.ca for 22 to 25.

## Open points

1. The owner's confirmation that the 4 turnouts are the test oval's T1 to T4 (D-403, D-330).
2. Relay stock: 8 G2R-2 DC5 in stock against 10 needed. Also confirm the 5 A rating against a CSB1 district short: the page shows 5 A contacts and a short at the trip level may exceed that; check the datasheet rating at 5 A and the 6 A to 10 A DRV8874 trip (part B) before ordering.
3. The PCA9685 Adafruit 815 price and stock were not read; its 220 ohm series resistors and OE pull-down need checking against source wiring.
4. Keep-alive parts and IR receiver choice are not settled (D-395 bench checks); lines 13 and 14 are placeholders.
5. The GST40A12-P1J approvals must be confirmed (D-327 requires a certified supply). The 12 V supply is floating; it is not earthed at DC 0 V.
6. The SH-C30G Canadian price: read Amazon.ca or Best Buy Canada before ordering. The Innomaker USB2CAN is the fallback (D-400).
7. Pi-side USB isolator: choose a finished board; the ADUM3160 chip alone is not a board.
8. Through-hole isolated DC-DC alternative if the SMD R1SX is unwanted; MEE1S0505SC is out of stock until 2027-03-24.
9. Bench checks (watchdog, Nano RAM, per-output short trip, overload events, DCC packets) come before installation (D-395).

## Latest-arriving line

Not known. No seller stated a lead time on a page read, so every arrival date is unverified. The likely last line is the SH-C30G (line 23, no Canadian price or stock read, possible import) or the two missing G2R-2 relays (line 8, 8 of 10 in stock). The earliest date for a full 4-node install in hand is therefore the latest ship date among the four sellers after the owner places the orders, plus transit to Vancouver; it cannot be given until each seller's ship estimate is read at checkout.

## Mega + sensor shield comparison (test oval, Bassam, 2026-12-21)

Research and writing only. Nothing is bought, flashed, wired or powered (D-215). The 4 turnouts are the test oval's T1 to T4 (D-405). Owner change 03:08 UTC 2026-12-21: "one mega for each", so one Mega 2560 with a sensor shield per turnout, 4 in service plus one spare set for bench checks, as the Nano BOM has. Prices are CAD before tax, duty and shipping. Sources: the Nano lines above, review/node-tc-bom-review-2026-12-21.md (relay change, SMD adapters, the order list of about $958 CAD), review/turnout-interlock-2026-12-21.md part B (Keyestudio prices, read 2026-12-20, USD at 1.4426) and hardware/wiring/inventory.toml on origin/main. No seller page was read in this session (20-call limit), so every Mega price comes from those notes. Lines not read on a seller page on 2026-12-20 are marked unverified.

### 1. Owned parts and new parts

| Case | Mega + shield sets bought | Cost |
|---|---|---|
| New | 5 (4 turnouts plus 1 spare): 5 x KEYESTUDIO Mega 2560 R3 (KS0002, $35.63 CAD) + 5 x MEGA Sensor Shield V1 (KS0006, $12.12 CAD) = 5 x $47.75 CAD | $238.75 CAD |
| Reuse | 4: the owned hut 0 Mega and shield are one of the four in service; 3 turnout sets plus 1 spare set are bought, 4 x $47.75 CAD | $191.00 CAD |

The Keyestudio prices are Keyestudio direct, USD converted, shipping not shown, Amazon.ca not read: unverified. The reuse saving is one set, $47.75 CAD.

Reuse conditions: the owned Mega (inventory "mega", stage tested 2026-12-16, 67 of 68 pins pass, D13 fails only the pull-up check, runs mega_pin_test, not kitt_mega) and shield (inventory "sensor_shield", v1.3, stage installed; port count and pins not recorded) both need their H6 checks, passed and recorded, and a reflash before use (D-215). The reflash and the firmware port are not priced. Per D-007 and D-203 the owned Mega is the only one and is intended for EPICAC central command eventually; using it on a turnout ties it to the oval until a replacement exists. The owned shield is a v1.3 and the new one a V1 (KS0006): the match is unverified.

### 2. Pin count, per Mega (one turnout each)

| Function | Pins |
|---|---|
| Servo | 1 |
| End-of-travel contacts | 2 |
| IR emitters | 3 |
| IR receivers | 3 |
| Frog-enable relay drive | 1 |
| Keep-alive pulse output | 1 |
| Total digital | 11 |
| Lamp driver inputs (16 lamps, no I2C needed) | 16 |

A Mega has 54 digital pins; D0 and D1 are the USB serial link, so 50 are free after I2C. 11 used leaves 39 spare, and the 16 analog pins are unused. The frog route relay uses no pin (D-397 addition 1) and no MCP23017 is needed. Avoid D13 for a pull-up input on the owned Mega.

Lamps: 16 per turnout (D-396), on 16 plain digital pins (on/off, no PWM). Owner question 2026-12-21: the lamps need PWM only for dimming or fades, so the PCA9685 is dropped on the Mega option (Ron X, 2026-12-21). **2 eight-channel sink drivers per Mega** take the lamp current: 10 for 5 sets. The TI ULN2803A DIP-18 showed no price or stock on DigiKey.ca (read 2026-12-21), so the line uses Toshiba TBD62083APG (DigiKey TBD62083APG-ND, 18-DIP, $4.41 CAD at 1, 5,763 in stock, 20-week factory lead time, read 2026-12-21 from a search page summary; no 10-piece break shown). It is Toshiba's DMOS replacement for the ULN2803A; pin compatibility is from memory and must be checked on the datasheet.

What drops out per Mega: the MCP23017 (11 digital pins used of 50, so no expander) and the Nano. The PCA9685 also drops out: 16 lamps at 10 mA = 160 mA is too close to the ATmega2560's 200 mA package limit (datasheet figure, not re-read here) for direct drive, so the sink drivers take the current and the Mega pins only switch them (27 of 50 digital pins then used). Lost: dimming and fade effects only. Either way D-397 holds: lamps dark on reset, and the lamp rail or the PCA9685 OE cut by the keep-alive.

### 3. D-397 on each Mega

Nothing changes from the Nano node. The frog route relay is gated from the point contacts in hardware. Lamps are dark on reset: the Mega pins float at reset and the driver inputs have internal pull-downs, so every lamp is off (datasheet check). The lamp rail is cut by the node's own keep-alive. The per-node keep-alive stays one per Mega (it also cuts that Mega's servo supply and drops its frog-enable relay). The keep-alive does not depend on the Mega watchdog; older Mega 2560 bootloaders are reported to loop on a watchdog reset (unverified, bench check, part B). Power: the KS0002 input is recommended at 6.5 to 12 V (part B), so the Nano BOM's 5 V regulator (line 6, one per node) is kept; whether it feeds the Mega's 5 V pin or Vin, and whether 1.5 A covers a servo stall plus two relay coils, is not sized (unverified). The KS0006 power jumper is removed so the servo supply does not back-feed the Mega's 5 V rail.

### 4. Run lengths

Each Mega sits at its own turnout, so the servo, contact, IR, lamp and frog leads are short (about 1 m, assumption; the oval plan was not read). The lamp drivers sit beside their Mega, and with no PCA9685 there is no I2C bus. The long run is only the link to the Pi, in section 5. Each node box is larger than the Nano's: the Mega is about 102 x 53 mm before the shield (part B).

### 5. Pi link, three options

(a1) USB, 4 isolators. Each Mega has its own USB link to the Pi through its own D-327 isolator, into a powered USB hub at the Pi. No CAN parts, no SH-C30G. One of the 4 isolators is the Pi-Mega isolator D-327 already plans; all 4 are priced here, so the added cost over D-327 is $153.00 CAD plus the hub if the owner counts that one as bought. The spare set needs no link.

| Item | Qty | Unit | Amount |
|---|---|---|---|
| USB isolator board (Nano BOM line 25 figure, repo, unverified) | 4 | $51.00 CAD | $204.00 CAD |
| Powered USB hub, 4 port (estimate, unverified) | 1 | $30.00 CAD | $30.00 CAD |
| Total | | | $234.00 CAD |

(a2) USB, one isolator and a hub (Ron X, 2026-12-21). One isolator sits between the Pi and one powered USB hub, with the 4 Megas behind the hub. Ron X's reading is that this meets D-327, because the Megas already share 0 V through the floating 12 V accessory supply, so the 4 Megas are one isolated group; it is a quarter of the isolator cost. The hub is powered from the layout side of the isolator, never from the Pi (its 5 V feed and adapter are not priced; unverified). Per the #159 rule as Ron X gives it (not read here), the CSB1 keeps its own isolator and never shares this hub: its 0 V is the track side. The isolator is the Pi-Mega isolator D-327 plans, so the added cost over D-327 is the hub, $30.00 CAD. Not confirmed: that a full-speed-only isolator board (for example an ADUM3160 board) passes a hub and 4 serial devices reliably, and the one-fault behaviour of a shared hub (a hub fault drops all 4 USB links; the Megas' own keep-alives still run).

| Item | Qty | Unit | Amount |
|---|---|---|---|
| USB isolator board (repo, unverified) | 1 | $51.00 CAD | $51.00 CAD |
| Powered USB hub, 4 port (estimate, unverified) | 1 | $30.00 CAD | $30.00 CAD |
| Total | | | $81.00 CAD |

A USB cable run is limited to 5 m per segment (USB 2.0 specification, from memory, unverified); each Mega is within a few metres of the hub on a 4x8 table. Whether an isolator's Mega side needs its own 5 V is not confirmed.

(b) CAN, as in the Nano BOM. Each Mega has an isolated CAN transceiver (ISO1042, line 4) with an isolated DC-DC (R1SX, line 5), and 2 RJ45 jacks (line 17). The nodes are daisy chained over Cat5e: Pi gateway to node 1, node 1 to node 2, and so on, an RJ45 in and an RJ45 out on each node, 120 ohm terminators at the two physical ends only, and 12 V on its own cable (D-397). The SH-C30G gateway (listen-only, D-400), its RJ45 breakout and the gateway-side USB isolator board (lines 21 to 25, plus the SMD adapters) are as in the Nano BOM: $258.59 CAD. A Mega has no on-chip CAN controller; the Nano BOM has no line for a CAN controller or module (unverified whether it is priced elsewhere), so none is added here. Option (b) needs the CAN firmware and the same SH-C30G USB isolator on the Pi side.

### 6. Lines removed and kept against the Nano BOM

Removed in all options (Nano BOM amounts for 5 sets): line 1, Nano x 5, $193.40 CAD; line 2, MCP23017 x 5 (pins suffice, and the frog route relay no longer goes through it), $13.55 CAD. Subtotal $206.95 CAD.

Removed in options (a1) and (a2) (the CAN parts): lines 4 ($49.20 CAD), 5 ($36.75 CAD), 17 ($17.80 CAD), 21 ($1.00 CAD), 22 ($51.00 CAD), 23 ($28.84 CAD, unverified), 24 ($8.00 CAD), 25 ($51.00 CAD) and the SMD adapters ($15.00 CAD): $258.59 CAD.

Added: the Mega + shield sets (section 1); in (a1) $234.00 CAD and in (a2) $81.00 CAD for isolators and hub (section 5).

Kept unchanged at 5 sets in all options: servos (line 7), G2R-1-E DC5 frog relays (line 8, 10 at $10.12 CAD each, $101.21 CAD), 2N7000 drivers (9), diodes (10), contacts (11), IR emitters and receivers (12, 13), keep-alive (14), LEDs (15), lamp resistors (16), terminals and perfboard (18, may be lower with the shield's G-V-S headers), the 5 V regulators (6), the 12 V supply (19). Swapped in all Mega options: PCA9685 x 5 (line 3, $112.25 CAD) out, TBD62083APG x 10 ($44.10 CAD) in. These total $470.00 CAD (Nano BOM amounts; the unverified ones are as marked in the Nano table).

### 7. D-387 and D-329

One Mega per turnout keeps D-387 (one controller per turnout, close pairs included). The pairs T1 with T2 and T4 with T3 each have two controllers, so D-329 layer 5 (two independent confirmations) is kept, and one Mega fault stops only its own turnout, as with the Nano. No departure from D-387 or D-329 is needed. D-395 approved the fail-safe design for the Nano node; the Mega version uses the same hardware parts (keep-alive, point-contact relay gating, OE cut) and a different board, and D-330 gates turnout-controller development on the owner's approval of the fail-safe design. Choice of board is the owner's call; no advice is given.

### Side-by-side total (CAD, before tax, duty and shipping)

The Nano order list of about $958 CAD leaves out the held IR receivers ($15.00 CAD) and keep-alive parts ($30.00 CAD) and includes about $15 CAD of SMD adapters. The Nano figure with the held lines added is $1,003.69 CAD (from the Nano BOM total $996.48 CAD, less $7.79 CAD for the relay change, plus $15.00 CAD adapters). The Mega rows are built from that figure.

| Option | Held lines left out (as the $958 list) | Held lines included |
|---|---|---|
| Nano BOM, 5 node sets | about $958 CAD | $1,003.69 CAD |
| Mega per turnout, USB (a1) 4 isolators, new, 5 sets | $897.75 CAD | $942.75 CAD |
| Mega per turnout, USB (a1) 4 isolators, reuse, 4 bought | $850.00 CAD | $895.00 CAD |
| Mega per turnout, USB (a2) 1 isolator and hub, new, 5 sets | $744.75 CAD | $789.75 CAD |
| Mega per turnout, USB (a2) 1 isolator and hub, reuse, 4 bought | $697.00 CAD | $742.00 CAD |
| Mega per turnout, CAN (b), new, 5 sets | $922.34 CAD | $967.34 CAD |
| Mega per turnout, CAN (b), reuse, 4 bought | $874.59 CAD | $919.59 CAD |

Build-up (held lines included): (a1) $470.00 + $234.00; (a2) $470.00 + $81.00; (b) $1,003.69 - $206.95 - $112.25 + $44.10; each plus Mega sets $238.75 (new) or $191.00 (reuse). Against the Nano BOM with held lines, new: (a1) is about $61 CAD below, (a2) about $214 CAD below, (b) about $36 CAD below. The (b) rows do not include the MCP2515 line added to the Nano BOM on 2026-12-21; with it, (b) is $28.20 CAD higher. Unverified in every row: the Keyestudio pair, servos, contacts, the TBD62083APG pinout and price at 10, IR receivers, keep-alive, LEDs, resistors, terminals, diodes, SH-C30G, the USB isolator, the hub (an estimate), and the regulator sizing. Shipping and lead times are not known for any line. The reuse rows exclude the H6 check work and the reflash. No advice is given on which option to use.
