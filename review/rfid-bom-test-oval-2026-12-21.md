# BOM: track RFID readers and tags for the test oval

Bassam, 2026-12-21. Asked by the owner at 03:33 UTC 2026-12-21 (20:33 Vancouver 2026-12-20, UTC-7); revised for Ron X's review the same night. Research only: nothing bought, nothing powered (D-215, D-264).

Basis: `review/rfid-13mhz-2026-12-20.md` (PN532 V3 reader at 13.56 MHz, 25 mm MIFARE Classic 1K stickers, anti-metal stickers under die-cast chassis) and D-341 (two readers per block for direction). Owner answers, 2026-12-21: **12 readers, two in every block** of the oval's 6 blocks (`kitt/layouts/oval-4x8/occupancy.toml`), and **tags on the locos and all cars**. The owner also requires everything to work on the full layout over CAN (owner, 03:3x UTC 2026-12-21, relayed by Ron X).

Tag count: 36 cars (the D-386 wheelset plan, four chips per car for 36 cars) and 6 locos (the fleet note, per Ron X; `kitt/locos/roster.toml` lists 4), so 42 tags plus 10 % spares: 7 loco tags and 40 car tags.

## Order list (CAD, before tax, duty and shipping)

| # | Item | Part | Qty | Unit | Amount | Source and status |
|---|---|---|---|---|---|---|
| 1 | RFID reader, 13.56 MHz, SPI | Generic red PN532 NFC RFID Module V3 (the BOS-1 reader type) | 13 (12 plus 1 spare) | $15.00 CAD | $195.00 CAD | **Estimate, unverified.** Amazon.ca (HTTP 503), Elmwood (429) and RobotShop (403) refused the reads on 2026-12-21; DigiKey.ca does not list the generic board |
| 2 | Loco tags, anti-metal (ferrite backed) | 25 mm round MIFARE Classic 1K anti-metal sticker, 8 pack | 1 pack: 6 locos plus 10 % (7), 1 left over | $14.22 CAD | $14.22 CAD | eBay (YARONGTECH), USD 9.86, from the RFID note, read 2026-12-20 |
| 3 | Car tags, plain | Olimex RFID1356-STI-25MM-MIFARE, 25 mm Classic 1K | 50: covers the 36 cars (D-386) plus spares (40 needed with 10 %) | $1.23 CAD | $61.50 CAD | Olimex, EUR 0.80 at 50+, from the RFID note, read 2026-12-20. 40 at the single-piece price, $1.54 CAD, is $61.60 CAD, so the lot of 50 costs less |
| 4 | Wiring and connectors (reader leads, headers) | allowance | 1 | $30.00 CAD | $30.00 CAD | Estimate, unverified |
| 5 | 5 V supply for the readers (13 x about 150 mA, about 2 A) | 5 V regulator off the 12 V accessory supply | 1 | $20.00 CAD | $20.00 CAD | Estimate, unverified; current per reader not measured |

Subtotal, lines 1 to 5: **$320.72 CAD**.

## Reader bus

The PN532's I2C address is fixed (0x24), so twelve boards cannot share one I2C bus.

| Bus | Parts | Mega 2560 pins | Nano pins | Notes |
|---|---|---|---|---|
| SPI, one chip select per reader (chosen) | none | D50 MISO, D51 MOSI, D52 SCK shared; 12 chip selects, e.g. D22 to D33; MCP2515 CS on D53, INT on D2 | D11 MOSI, D12 MISO, D13 SCK shared; reader chip selects D9 and D8; MCP2515 CS on D10, INT on D3 (as the turnout node) | The firmware the BOS-1 uses already runs the PN532 on SPI. Readers on one SPI bus are polled one at a time, which also keeps a block's two fields from jamming each other |
| UART, one per reader | none | only 3 spare hardware UARTs (Serial1 to 3), so 3 readers | none spare (the USB serial is D0, D1) | Not usable for 12 readers on one board |
| I2C through 2 TCA9548A multiplexers (8 channels each) | 2 x TCA9548A breakout, about $10.00 CAD each, estimate | D20 SDA, D21 SCL | A4 SDA, A5 SCL | $20.00 CAD more. I2C is not for long runs either, so it does not solve option B's reach |

## Reader controller as a CAN node

Each reader controller is a CAN node like the turnout nodes: an MCP2515 with its crystal and capacitors, an isolated ISO1042 transceiver with its isolated DC-DC, two RJ45 jacks and SMD adapters, on the same Cat5e daisy chain and SH-C30G gateway as the turnout nodes (the gateway is not counted again). Per node, at Nano BOM prices (lines 26, 4, 5, 17, and the adapters): $5.64 + $9.84 + $7.35 + $3.56 + $3.00 = **$29.39 CAD**. As D-344 sets for riley316's builds: no wireless (so no ESP32, which has a radio), and no power from the Pi; the readers and nodes take power from the layout's 12 V accessory supply. How tag IDs reach the Pi stays with Q-044.

| Option | Controller | CAN parts | Amount | Notes |
|---|---|---|---|---|
| A. One node per block | 6 Nanos at $38.68 CAD (Nano BOM line 1), $232.08 CAD | 6 x $29.39, $176.34 CAD | $408.42 CAD | Two readers per Nano on SPI, short leads. Scales to the full layout one node per block. Nano SRAM (2 KB) with two PN532 plus the MCP2515 driver is tight (unverified) |
| A2. One node per block, if a Nano is too small | 6 Raspberry Pi Pico (RP2040, no radio, 264 KB SRAM) at about $6.00 CAD, $36.00 CAD | 6 x $29.39, $176.34 CAD | $212.34 CAD | Pico price is an estimate from memory, unverified. The Pico is 3.3 V: the PN532 V3 and the MCP2515 run at 3.3 V; check the ISO1042 logic side and the R1SX input at 3.3 V before ordering. Not the Pico W, which has a radio (D-344) |
| B. One node for the oval | 1 Mega 2560 (KEYESTUDIO KS0002), $35.63 CAD | 1 x $29.39 | $65.02 CAD | **Test oval only.** 12 chip selects fit, but SPI to readers spread round a 4x8 table (up to about 3 m) is outside SPI's normal reach; needs a bench check or line buffers (unverified). One fault stops all 12 readers. It does not scale to the full layout |

## Totals

| Case | Amount |
|---|---|
| Lines 1 to 5 with option A (6 Nano CAN nodes) | **$729.14 CAD** |
| Lines 1 to 5 with option A2 (6 Pico CAN nodes) | **$533.06 CAD** |
| Lines 1 to 5 with option B (1 Mega CAN node, test oval only) | **$385.74 CAD** |
| Option B with the I2C multiplexers instead of SPI | $405.74 CAD |

## Bench lot first (RFID note, open point 4)

Before buying for every block, a bench lot proves read range through cork and ties, two readers 150 mm apart, and a loco at about 60 scale mph over the pair: 2 PN532 V3 ($30.00 CAD, estimate), the anti-metal 8 pack ($14.22 CAD) and 10 plain stickers ($15.40 CAD), **$59.62 CAD**. It runs on an owned board on its own bench supply (D-264), off the layout.

## Fitting notes

- Antennas are set flush into the roadbed between the rails; tag to antenna about 12 to 14 mm (RFID note, section 3).
- The two readers of a block sit at least about 150 mm apart, or are polled one at a time, so their fields do not jam each other.
- Firmware polls continuously: a tag is over an antenna for about 70 to 230 ms at road speed.
- Loco tags are anti-metal under a die-cast chassis or weight; plain stickers go under plastic car floors.
- The blue BOS tag's type (SAK byte) is still unconfirmed (RFID note, open point 1). The tags above are ISO 14443A and read with the current `read_uid()` either way.

## Unverified

The PN532 price (line 1), the wiring and supply allowances, the TCA9548A price, the reader current, SPI reach for option B, Nano SRAM for option A, the Pico price and 3.3 V fit for option A2, the loco count (6 from the fleet note against 4 in the roster), shipping (Olimex ships from Bulgaria; eBay seller abroad), lead times, and every price older than 2026-12-21. Exchange rates are the RFID note's (Bank of Canada, 2026-12-18). No advice is given here on option A or B; that is the owner's call with Q-044.
