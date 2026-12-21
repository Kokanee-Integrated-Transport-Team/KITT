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

## Optional

Street lamps: 3 per hut, not ordered now. Huts come after all phases (D-246, D-250). Nothing is priced.

## Lead times (D-404)

No seller lead time or shipping estimate to Vancouver was shown on any page read. Every lead time is therefore "unverified". Stock figures are listed above where read. Earlier repo shipping figure: DigiKey.ca $8.00 CAD under $100 CAD (not confirmed).

## Order list by seller

DigiKey.ca, read today (lines 1, 2, 4, 5, 6, 8, 9, 12, 17, 19): $193.40 + $13.55 + $49.20 + $36.75 + $42.60 + $109.00 + $26.10 + $12.00 + $17.80 + $26.94 = $527.34 CAD. Line 8 is priced for 10 relays; 8 are in stock.

DigiKey.ca, parts not yet read (lines 10, 11, 13, 14, 15, 16, 18, 21), all estimates, unverified: $10.00 + $17.30 + $15.00 + $30.00 + $24.00 + $40.00 + $60.00 + $1.00 = $197.30 CAD.

PiShop.ca (line 3), unverified: $112.25 CAD.

Servos (line 7), PiShop.ca or Amazon.ca, unverified: $20.75 CAD.

Amazon.ca (lines 22, 23, 24, 25), unverified: $51.00 + $28.84 + $8.00 + $51.00 = $138.84 CAD.

Total before tax, duty and shipping: $996.48 CAD, of which $527.34 CAD was read today and $469.14 CAD is unverified.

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
