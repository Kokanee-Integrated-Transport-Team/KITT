# BOM: track RFID readers and tags for the test oval

Bassam, 2026-12-21. Asked by the owner at 03:33 UTC 2026-12-21 (20:33 Vancouver 2026-12-20, UTC-7). Research only: nothing bought, nothing powered (D-215, D-264).

Basis: `review/rfid-13mhz-2026-12-20.md` (PN532 V3 reader at 13.56 MHz, 25 mm MIFARE Classic 1K stickers, anti-metal stickers under die-cast chassis) and D-341 (two readers per block for direction). Owner answers, 2026-12-21: **12 readers, two in every block** of the oval's 6 blocks (`kitt/layouts/oval-4x8/occupancy.toml`), and **tags on the locos and all cars**. No car count was given, so car tags are priced per piece and as a lot of 50.

## Order list (CAD, before tax, duty and shipping)

| # | Item | Part | Qty | Unit | Amount | Source and status |
|---|---|---|---|---|---|---|
| 1 | RFID reader, 13.56 MHz, SPI | Generic red PN532 NFC RFID Module V3 (the BOS-1 reader type) | 13 (12 plus 1 spare) | $15.00 CAD | $195.00 CAD | **Estimate, unverified.** Amazon.ca (HTTP 503), Elmwood (429) and RobotShop (403) refused the reads on 2026-12-21; DigiKey.ca does not list the generic board |
| 2 | Loco tags, anti-metal (ferrite backed) | 25 mm round MIFARE Classic 1K anti-metal sticker, 8 pack | 1 pack (4 locos plus 4 spare) | $14.22 CAD | $14.22 CAD | eBay (YARONGTECH), USD 9.86, from the RFID note, read 2026-12-20 |
| 3 | Car tags, plain | Olimex RFID1356-STI-25MM-MIFARE, 25 mm Classic 1K | 50 | $1.23 CAD | $61.50 CAD | Olimex, EUR 0.80 at 50+, from the RFID note, read 2026-12-20. Covers up to about 45 cars plus spares; $1.54 CAD each below 50 |
| 4 | Wiring and connectors (reader leads, headers, Cat5e offcuts) | allowance | 1 | $30.00 CAD | $30.00 CAD | Estimate, unverified |
| 5 | 5 V supply for the readers (13 x about 150 mA, about 2 A) | 5 V regulator off the 12 V accessory supply | 1 | $20.00 CAD | $20.00 CAD | Estimate, unverified; current per reader not measured |

Subtotal, lines 1 to 5: **$320.72 CAD**.

## Reader controller (choice open)

The readers stay off the turnout controllers (RFID note, section 4; D-330). How tag reads reach the Pi waits on Q-044. Two ways to price it:

| Option | Part | Qty | Amount | Notes |
|---|---|---|---|---|
| A. One controller per block | Nano (Nano BOM line 1 price, $38.68 CAD) | 6 | $232.08 CAD | Two PN532 per Nano, each with its own chip select, fields switched alternately. SPI leads stay short. 2 KB SRAM is tight for two readers plus a link driver (unverified); the RFID note suggests an ESP32 or RP2040 class board, not priced here |
| B. One controller for the oval | Arduino Mega 2560 (KEYESTUDIO KS0002, $35.63 CAD) | 1 | $35.63 CAD | 12 chip selects fit the Mega's pins, but SPI run to readers spread round a 4x8 table (up to about 3 m) is outside SPI's normal reach and needs a bench check or line buffers (unverified). One fault stops all 12 readers |

## Totals

| Case | Amount |
|---|---|
| Lines 1 to 5 with option A (6 Nanos) | **$552.80 CAD** |
| Lines 1 to 5 with option B (1 Mega) | **$356.35 CAD** |

## Bench lot first (RFID note, open point 4)

Before buying for every block, a bench lot proves read range through cork and ties, two readers 150 mm apart, and a loco at about 60 scale mph over the pair: 2 PN532 V3 ($30.00 CAD, estimate), the anti-metal 8 pack ($14.22 CAD) and 10 plain stickers ($15.40 CAD), **$59.62 CAD**. It runs on an owned board on its own bench supply (D-264), off the layout.

## Fitting notes

- Antennas are set flush into the roadbed between the rails; tag to antenna about 12 to 14 mm (RFID note, section 3).
- The two readers of a block sit at least about 150 mm apart, or are switched one at a time, so their fields do not jam each other.
- Firmware polls continuously: a tag is over an antenna for about 70 to 230 ms at road speed.
- Loco tags are anti-metal under a die-cast chassis or weight; plain stickers go under plastic car floors.
- The blue BOS tag's type (SAK byte) is still unconfirmed (RFID note, open point 1). The tags above are ISO 14443A and read with the current `read_uid()` either way.

## Unverified

The PN532 price (line 1), the wiring and supply allowances, the reader current, SPI reach for option B, Nano SRAM for option A, shipping (Olimex ships from Bulgaria; eBay seller abroad), lead times, and every price older than 2026-12-21. Exchange rates are the RFID note's (Bank of Canada, 2026-12-18). No advice is given here on option A or B; that is the owner's call with Q-044.
