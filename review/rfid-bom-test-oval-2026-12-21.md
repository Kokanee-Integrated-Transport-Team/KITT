# BOM: track RFID readers and tags for the test oval

Bassam, 2026-12-21. Asked by the owner at 03:33 UTC 2026-12-21 (20:33 Vancouver 2026-12-20, UTC-7); revised for Ron X's review and for the owner's decisions of about 03:44 UTC the same night. Research only: nothing bought, nothing powered (D-215, D-264).

Basis: `review/rfid-13mhz-2026-12-20.md` (PN532 V3 reader at 13.56 MHz, 25 mm MIFARE Classic 1K stickers) and D-341 (two readers per block for direction). Owner answers, 2026-12-21: **12 readers, two in every block** of the oval's 6 blocks (`kitt/layouts/oval-4x8/occupancy.toml`), and **tags on the locos and all cars**. The owner also requires everything to work on the full layout over CAN (owner, 03:3x UTC, relayed by Ron X).

Owner decisions, about 03:44 UTC 2026-12-21 (20:44 Vancouver 2026-12-20, UTC-7), verbatim: "RFIDs will go to the turnout megas. for test track we will use 4 megas on CAN. hut0 stays on USB and powers EPICAC. remove Item Anti-metal 25 mm tags for the 4 locos, one 8-pack. we will insulate ourselves." So:

- The 12 readers connect to the 4 turnout Megas of the test oval (one Mega per turnout, on CAN; see `review/node-tc-bom-4-turnouts-2026-12-21.md`, Mega comparison, option (b)). There are no separate reader controllers and no extra CAN nodes, so the reader controller options of the earlier revision (6 Nano nodes, 6 Pico nodes, 1 Mega for all readers) are dropped.
- The hut 0 Mega is not one of the four: it stays on USB to the Pi and powers EPICAC.
- Loco tags are the same plain stickers as the cars, with insulation fitted by the owner under metal chassis. The anti-metal 8 pack is removed.

Tag count: 36 cars (the D-386 wheelset plan) and 6 locos (the fleet note, per Ron X; `kitt/locos/roster.toml` lists 4), so 42 tags plus 10 % spares, 47 tags.

## Order list (CAD, before tax, duty and shipping)

| # | Item | Part | Qty | Unit | Amount | Source and status |
|---|---|---|---|---|---|---|
| 1 | RFID reader, 13.56 MHz, SPI | Generic red PN532 NFC RFID Module V3 (the BOS-1 reader type) | 13 (12 plus 1 spare) | $15.00 CAD | $195.00 CAD | **Estimate, unverified.** Amazon.ca (HTTP 503), Elmwood (429) and RobotShop (403) refused the reads on 2026-12-21; DigiKey.ca does not list the generic board |
| 2 | Loco and car tags, plain | Olimex RFID1356-STI-25MM-MIFARE, 25 mm Classic 1K | 50: covers the 36 cars (D-386) and 6 locos plus spares (47 needed with 10 %) | $1.23 CAD | $61.50 CAD | Olimex, EUR 0.80 at 50+, from the RFID note, read 2026-12-20 |
| 3 | Wiring and connectors (reader leads, headers) | allowance | 1 | $30.00 CAD | $30.00 CAD | Estimate, unverified |
| 4 | 5 V supply for the readers (13 x about 150 mA, about 2 A) | 5 V regulator off the 12 V accessory supply | 1 | $20.00 CAD | $20.00 CAD | Estimate, unverified; reader current not measured. The turnout Mega's own 5 V regulator is not sized to take the readers as well |

Total: **$306.50 CAD**. The Megas, their CAN parts and the gateway are in the turnout BOM and are not counted again.

## Readers on the turnout Megas

The PN532's I2C address is fixed (0x24), so the readers use SPI with one chip select each. Each Mega takes 3 readers on average (12 readers, 4 Megas).

| Item | Mega 2560 pins |
|---|---|
| SPI, shared with the MCP2515 | D50 MISO, D51 MOSI, D52 SCK |
| MCP2515 chip select and interrupt | D53, D2 |
| Reader chip selects | 3 free digital pins, e.g. D22 to D24 |
| Pins in use per Mega | about 30 of 50 digital (27 for the turnout, D-397 lamps included, plus 3 chip selects) |

Points for Ron's review (facts, no advice):

- The RFID note (section 4) kept the readers off the turnout controllers because of D-330's freeze and the D-329 fail-safe timing. The Mega has the pins and the SRAM (8 KB); reader polling then runs in the same loop as the turnout's safety logic.
- The oval's 6 blocks are served from the 4 turnout positions, so readers in blocks away from a turnout are on longer leads. SPI reach on those runs is unverified and needs a bench check.
- SPI is used as the BOS-1 firmware already does. The Mega's 3 spare hardware UARTs could serve 3 readers instead, but that would mean firmware the project does not have yet.

## Bench lot first (RFID note, open point 4)

A bench lot proves read range through cork and ties, two readers 150 mm apart, a loco at about 60 scale mph over the pair, and a plain sticker read through the owner's insulation under a metal chassis: 2 PN532 V3 ($30.00 CAD, estimate) and 10 plain stickers ($15.40 CAD), **$45.40 CAD**. It runs on an owned board on its own bench supply (D-264), off the layout.

## Fitting notes

- Antennas are set flush into the roadbed between the rails; tag to antenna about 12 to 14 mm (RFID note, section 3).
- The two readers of a block sit at least about 150 mm apart, or are polled one at a time, so their fields do not jam each other.
- Firmware polls continuously: a tag is over an antenna for about 70 to 230 ms at road speed.
- Metal close behind a plain sticker detunes its coil. A spacer of a few millimetres between the sticker and a metal chassis improves it; whether it reads at 12 to 14 mm is the bench check above.
- The blue BOS tag's type (SAK byte) is still unconfirmed (RFID note, open point 1). The tags above are ISO 14443A and read with the current `read_uid()` either way.

## Unverified

The PN532 price (line 1), the wiring and supply allowances, the reader current, SPI reach to readers away from their Mega, reader polling time within the turnout Mega's loop, plain-sticker reads through insulation on metal, the loco count (6 from the fleet note against 4 in the roster), shipping (Olimex ships from Bulgaria), lead times, and every price older than 2026-12-21. Exchange rate is the RFID note's (Bank of Canada, 2026-12-18). What EPICAC is was not looked up.
