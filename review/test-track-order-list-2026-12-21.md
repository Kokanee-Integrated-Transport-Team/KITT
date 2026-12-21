# Test track order list: turnout Megas and track RFID, by seller

Bassam, 2026-12-21, for Ron X. Combines D-408 (4 Megas on CAN, one per turnout T1 to T4, all new; hut 0 stays on USB to EPICAC) and D-409 (the 12 track readers on those Megas, plain stickers on locos and cars). Sources: `review/node-tc-bom-4-turnouts-2026-12-21.md` (Nano BOM lines and the Mega comparison, option (b) new, with the TBD62083APG lamp drivers and the MCP2515 line) and `review/rfid-bom-test-oval-2026-12-21.md`. Quantities are 5 sets (4 turnouts plus 1 spare) unless shown. Nothing bought (D-215); purchases are the owner's decision.

CAD, before tax, duty and shipping. "Line" is the Nano BOM line number.

## DigiKey.ca

| Line | Item | Part | Qty | Amount | Status |
|---|---|---|---|---|---|
| 4 | Isolated CAN transceiver | ISO1042BDWR | 5 | $49.20 CAD | Read 2026-12-20 |
| 5 | Isolated DC-DC for the transceiver | R1SX-0505-R | 5 | $36.75 CAD | Read 2026-12-20 |
| 26 | CAN controller set | MCP2515-I/P, 8 MHz crystal, 2 x 22 pF | 5 sets | $28.20 CAD | Read 2026-12-20; check the 22 pF against the crystal datasheet |
| 6 | 5 V regulator, 1.5 A | as Nano BOM | 5 | $42.60 CAD | Read 2026-12-20 |
| 8 | Frog relay, 16 A SPDT | Omron G2R-1-E DC5 | 10 | $101.21 CAD | Read 2026-12-21 |
| 9 | Relay and emitter drivers, lamp-rail and keep-alive switches | 2N7000 class | 30 | $26.10 CAD | Read 2026-12-20 |
| - | Lamp sink drivers, 8 channel (replaces the PCA9685) | Toshiba TBD62083APG | 10 | $44.10 CAD | Read 2026-12-21; pinout match to the ULN2803A to check |
| 12 | IR emitters | as Nano BOM | 15 | $12.00 CAD | Read 2026-12-20 |
| 15 | Signal LEDs, 16 per turnout | as Nano BOM | 80 | $24.00 CAD | Estimate from a DigiKey.ca listing |
| 17 | RJ45 jacks, 2 per node | Wurth 615008144221 | 10 | $17.80 CAD | Read 2026-12-20 |
| 19 | 12 V accessory supply, certified desktop type | as Nano BOM | 1 | $26.94 CAD | Read 2026-12-20 |
| | **DigiKey.ca subtotal** | | | **$408.90 CAD** | |

## KEYESTUDIO (direct)

| Item | Part | Qty | Amount | Status |
|---|---|---|---|---|
| Mega 2560 R3 | KS0002, $35.63 CAD | 5 | $178.15 CAD | Part B note, read 2026-12-20 |
| Mega Sensor Shield V1 | KS0006, $12.12 CAD | 5 | $60.60 CAD | Part B note, read 2026-12-20 |
| **KEYESTUDIO subtotal** | | | **$238.75 CAD** | |

## Olimex

| Item | Part | Qty | Amount | Status |
|---|---|---|---|---|
| Loco and car tags, 25 mm MIFARE Classic 1K | RFID1356-STI-25MM-MIFARE | 50 (36 cars per D-386, 6 locos, 10 % spares) | $61.50 CAD | EUR 0.80 at 50+, read 2026-12-20; ships from Bulgaria |
| **Olimex subtotal** | | | **$61.50 CAD** | |

## Amazon (unverified)

| Line | Item | Qty | Amount | Status |
|---|---|---|---|---|
| 23 | CAN-to-Pi gateway, DSD TECH SH-C30G (listen-only, D-400) | 1 | $28.84 CAD | USD 19.99 from a search summary, unverified |
| 24 | RJ45 breakout for the gateway | 1 | $8.00 CAD | Estimate |
| 25 | Pi-side USB isolator (D-327, D-400) | 1 | $51.00 CAD | Repo figure, unverified |
| | **Amazon subtotal** | | **$87.84 CAD** | |

## Seller not chosen (repo figures and estimates)

| Line | Item | Qty | Amount | Status |
|---|---|---|---|---|
| - | PN532 NFC RFID Module V3 readers | 13 (12 plus 1 spare) | $195.00 CAD | Estimate; Amazon.ca, Elmwood and RobotShop refused the reads |
| - | Reader wiring and connectors | allowance | $30.00 CAD | Estimate |
| - | 5 V supply for the readers, about 2 A | 1 | $20.00 CAD | Estimate |
| 7 | Turnout servos | 5 | $20.75 CAD | Repo figure |
| 11 | End-of-travel contacts | 5 sets | $17.30 CAD | Repo figure |
| 10 | Flyback and clamp diodes | lot | $10.00 CAD | Estimate |
| 13 | IR receivers (held: part not chosen, D-395) | 15 | $15.00 CAD | Estimate |
| 14 | Keep-alive circuit parts (held: D-395 bench checks) | 5 | $30.00 CAD | Estimate |
| 16 | Lamp resistors | 5 kits | $40.00 CAD | Estimate |
| 18 | Terminals, headers, perfboard, standoffs | 5 sets | $60.00 CAD | Estimate |
| 21 | CAN terminators, 120 ohm | 4 | $1.00 CAD | Estimate |
| 22 | Cat5e cable and patch leads | lot | $51.00 CAD | Estimate |
| - | SMD adapters (ISO1042, R1SX) | 5 | $15.00 CAD | Estimate |
| | **Seller not chosen subtotal** | | **$505.05 CAD** | |

## Totals

| Group | Amount |
|---|---|
| DigiKey.ca | $408.90 CAD |
| KEYESTUDIO | $238.75 CAD |
| Olimex | $61.50 CAD |
| Amazon | $87.84 CAD |
| Seller not chosen | $505.05 CAD |
| **Test track total** | **$1,302.04 CAD** |
| of which turnout Megas (D-408) | $995.54 CAD (the comparison's option (b) new, held lines in, $967.34, plus the MCP2515 line, $28.20) |
| of which track RFID (D-409) | $306.50 CAD |
| Held lines (IR receivers, keep-alive), if left out for now | $1,257.04 CAD |
| Read from a seller page | $709.15 CAD (DigiKey.ca, KEYESTUDIO, Olimex) |
| Repo figures or estimates | $592.89 CAD |

Ordering sequence (Ron X correction, 03:5x UTC): the turnout Mega parts are approved (D-403, D-408) and may be ordered now; D-404 sets the build order from each seller's ship date. The RFID full order waits on the owner's Q-120 answer; Ron advises the bench lot ($45.40 CAD, part of the reader and sticker lines) first. The D-409 conditions are design and bench-check requirements for the turnout Mega firmware, met before installation, not before ordering. Each Mega still has its D-395 bench checks before installation, and nothing is powered before D-215 is met. Shipping and lead times are not known for any seller; the TBD62083APG shows a 20-week factory lead time, but 5,763 are in stock at DigiKey.ca, so it ships from stock.
