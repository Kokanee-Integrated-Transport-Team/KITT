# NCE BD20: build our own or buy 18 more (2026-12-20)

Research only. Prices read on 2026-12-20. Every price below is already in Canadian dollars at its source; no currency was converted.

## Answer

Buy the 18 BD20 units. At the one Canadian seller whose page was read, 18 cost $431.82 CAD before tax and shipping ($23.99 CAD each, read 2026-12-20), and that seller shows 11 in stock, so the order is split. A homemade detector would cost about $162.00 CAD in parts and boards (estimate, see section 3) and about 27 hours of labour, a saving of about $270 CAD on materials. The saving does not justify a new, unproven design on an occupancy input, where D-001 requires that unknown counts as occupied.

Two findings apply to either choice:

1. The BD20 is not fail-safe. Its LOGIC output is open collector and reads CLEAR (high) when the wire is off, the unit is dead or the Nano pin is floating. A homemade detector needs the same fix, and the fix (a loop-back test pulse) can be added to the BD20 as well (section 4).
2. The BD20 cannot detect a 10 kohm axle at DCC track voltage with 4 or fewer turns (section 1). If resistive wheelsets are required, the design target changes (section 5).

## 1. How the BD20 works (NCE documents)

Source: NCE Power Pro BD-20 DCC Block Detector Manual, "Last Revised 07/01/02", 4 pages, https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199 . The PDF is compressed and the fetch tool could not decode it on 2026-12-20. The figures below are taken from the KITT repo's transcription of that manual (origin/main `hardware/parts/nce-bd20.toml`, `docs/block-lights.md`, `docs/cirkitt-designer.md`, read 2026-12-20), which cites manual pages and tables. They were not re-checked against the PDF in this session. NCE's price list dated 9-1-26 lists "524-205 BD20 Current sensing block detector" as still sold (per the same repo file, read by the repo on 2026-12-12; not re-read here).

- Sensing: a current transformer on the board. One rail's feeder wire passes through the hole (1 to 5 turns). No electrical contact with the track.
- Booster: usable with boosters up to 12 A.
- Trip current (Table 2, 0.7 V output, 10 kohm pull-up to 5 V): 1 turn 8 mA, 2 turns 4 mA, 3 turns 2.5 mA, 4 turns 1.9 mA, 5 turns 1.5 mA.
- Allowed turns by booster (Table 1): 3 A and 4 A, 1 to 5 turns; 5 A, 1 to 4 turns; 10 A, 1 to 2 turns. The EX-CSB1 is rated 5 A per output, so 4 turns at most.
- Output (terminal 2, LOGIC): open collector to ground (terminal 1), pulls low when occupied. Rated 500 uA to 10 mA, 12 V maximum, specified with 10 kohm to 5 V. No pull-up on board.
- Terminal 3: open-collector relay or lamp driver, 150 mA maximum. Terminal 4: 5 to 12 V DC for the onboard LED and the relay driver only.
- Long blocks can false-trigger through rail capacitance; the manual gives a 500 ohm to 10 kohm desensitising resistor.
- A third-party summary (manuals.plus, https://manuals.plus/asin/B01M6CYYIV, read 2026-12-20) says no external supply is needed and gives a 0.01 to 20 A range. This conflicts with the NCE manual on the 12 A limit and is treated as unreliable. DCCWiki (https://dccwiki.com/BD20) returned HTTP 403 and was not read.

Repo history: on 2026-12-09 and 10, B1's BD20 read OCCUPIED with no loco present, even with fewer turns; the cause is not found (`docs/block-lights.md`).

## 2. A homemade design

Track current of a resistive axle. DCC is a bipolar square wave, so the RMS current equals peak voltage divided by resistance. Per NMRA S-9.1 as cited in the repo, HO track voltage is 8.5 to 22 V peak, 15 V nominal.

| Track voltage | Current through a 10 kohm axle |
|---|---|
| 8.5 V | 0.85 mA |
| 12 V | 1.20 mA |
| 15 V | 1.50 mA |
| 22 V | 2.20 mA |

The BD20 needs 1.9 mA at 4 turns and 1.5 mA at 5 turns. A 10 kohm axle at 15 V is therefore at the 5-turn limit and below the 4-turn limit that a 5 A booster allows. The actual CSB1 track voltage is not known to this note (open point 2).

Proposed circuit (a calculation, not a bench result):

1. CT: a ferrite toroid with a high permeability, 200 turns of 0.1 mm magnet wire as the secondary, 5 to 10 turns of the feeder as the primary. At 5 primary turns and 1.5 mA the secondary current is 1.5 mA x 5 / 200 = 37.5 uA. Magnetising inductance must be large against the burden at the DCC half-bit rate (58 us half-bits, about 8.6 kHz); a toroid with an inductance factor of about 3 uH per turn squared gives about 120 mH at 200 turns, which is 6.5 kohm at 8.6 kHz. Check this on the bench; a 0-bit stretched to 100 us or more droops.
2. Not suitable: the 1:100 surface-mount sense transformers found on digikey.ca (Murata 53100C $2.21 CAD each, Pulse PA1005-100NLT $2.77 CAD each, read 2026-12-20). They are specified for 50 kHz to 1 MHz with about 2 mH secondary inductance, which is too low at DCC frequencies.
3. Burden: 10 kohm across the secondary gives 0.375 V peak at 37.5 uA.
4. Detector: precision full-wave rectifier or two small-signal diodes with a gain stage, into an LM393 comparator with a 100 kohm trimpot threshold, a 100 nF and 100 kohm filter to hold the output over the DCC gaps, and 100 mV of hysteresis. LM393 DIP-8 is $0.70 CAD at 1, $0.38 CAD at 100 (digikey.ca, read 2026-12-20).
5. Output: LM393 open collector to the Nano input with `INPUT_PULLUP`, or into the loop-back circuit in section 4.
6. Sensitivity: 5 primary turns detects about 1.5 mA at the BD20's equivalent threshold of about 7.5 mA-turns total; 10 turns reaches about 0.4 mA. False triggering from rail capacitance rises in step, so a 10 kohm axle in a long block is not assured. Any build must be tested against the quarter test and a 10 kohm resistor on a real block.

## 3. Cost

All homemade figures below are estimates for planning, not quotes. Only the LM393 and the SMD transformer prices were read; the other lines are typical hobby quantities and must be priced before ordering.

| Line | Per detector | For 18 |
|---|---|---|
| Toroid, magnet wire, 2 diodes, 6 resistors, 3 capacitors, trimpot, LM393 | $6.00 CAD | $108.00 CAD |
| 2 screw terminals | $1.50 CAD | $27.00 CAD |
| PCB (small order, shipped) | $1.50 CAD | $27.00 CAD |
| Total, estimate, 2026-12-20 | $9.00 CAD | $162.00 CAD |

Labour (estimate): schematic and PCB layout 12 h, bench prototype and validation against the quarter test and a 10 kohm resistor 6 h, winding 18 toroids 3 h, assembly and test of 18 units 6 h. Total about 27 h.

BD20 price, 2026-12-20:

- OVR Trains (Canadian), https://ovrtrains.com/NCE-205-All-Scale-BD20-Block-Detector-Module.html : $23.99 CAD each (market price $27.95 CAD), 11 in stock, no quantity discount shown. For 18: $431.82 CAD before tax and shipping. Only 11 are in stock, so 11 here ($263.89 CAD) plus 7 from a second seller.
- WREKD Canada, https://ca.wrekd.com/products/nce-524-205-bd-20-bd20-dcc-block-detection-detector : search result showed $22.09, pre-order, currency not stated. The page returned HTTP 429 and was not read. Not used in totals.
- Non-Canadian: a US eBay listing at $19.95 plus $3.99 shipping in USD (eBay, per search result, not read). Not converted and not used.
- Not included in any figure: GST, PST, shipping, and the time to place two orders.

Difference: $431.82 CAD (buy) less $162.00 CAD (build) is $269.82 CAD of materials, against about 27 h.

## 4. Reliability and the safety input

- Failure direction. With the BD20, the LOGIC pin is high when the unit is unpowered, the wire is loose or the CT is open, which the Nano reads as CLEAR. The repo's own block-lights design already treats an uncommissioned detector as unknown. A homemade detector has the same weakness and in addition has no field history.
- Fail-safe output design (applies to the BD20 and to a homemade board): add a loop-back test. A Nano output pin sends a short pulse through a resistor and a second wire passed through the CT hole (or a test winding). The detector output must pulse in step. The block is CLEAR only when (a) the loop-back pulse is seen on every test cycle (for example every 200 ms) and (b) no occupancy current is seen between pulses. A missing pulse, a stuck output, a stuck-low output or a wrong period reads OCCUPIED, which is unknown. This proves the CT, the wiring, the comparator and the input pin are alive.
- For the BD20 the pulse level must exceed its trip current: at 1 turn, 8 mA; a 330 ohm resistor from 5 V gives about 15 mA. The BD20 responds to a changing current; whether a DC pulse edge reliably trips it is not known and needs a bench test before relying on it.
- Supply: power terminal 4 from a supply separate from track power (as the repo already specifies); loss of that supply must not change the LOGIC reading.
- Debounce and the occupancy timeout in firmware stay as in the existing sketch; this note does not change them.
- Risk of a homemade unit: component drift, winding variation between 18 hand-wound toroids, no certification, and one maintainer. The BD20 is a manufactured, widely used part, although B1's unexplained false OCCUPIED reading shows it can give a wrong answer. A wrong OCCUPIED is the safe direction; a wrong CLEAR is the hazard.

## 5. Recommendation

1. Buy 18 BD20 units, split between two Canadian sellers because 11 are in stock at the one read. Cost about $431.82 CAD before tax and shipping.
2. Add the loop-back test to every block (including the 3 owned) after the bench test in point 3. It costs one Nano output pin and one resistor per block plus firmware.
3. Bench-test one BD20 with the pulse, and test a 10 kohm resistor across the rails at the track's real voltage.
4. Build one homemade prototype as a learning item (about 8 h, about $9.00 CAD) kept off the safety path until it has run for a full test period beside a BD20.

Reasons: the build saves about $270 CAD but costs about 27 h and adds an unproven safety input. The BD20 is a known quantity on a known supply.

What would change this:

- Resistive wheelsets with 10 kohm axles are required: the BD20 is not suitable at 4 turns (1.9 mA against 1.5 mA at 15 V). Options are lower-value axle resistors (a 3.3 kohm axle draws 4.5 mA at 15 V, within BD20 range at 2 to 3 turns) or a custom detector with more primary turns.
- The B1 false OCCUPIED is traced to the BD20 itself (the cause is not known).
- BD20 stock or price changes materially, or NCE stops selling it.
- The owner values the design experience above the saved labour.

## Open points for the owner

1. Are resistive wheelsets planned, and at what resistance? This decides whether the BD20 is usable.
2. What is the actual track voltage and booster current rating at the CSB1 replacement (repo Q-047)? The turns limit and the 10 kohm axle current depend on it.
3. May the loop-back test wire go through each BD20 hole, and is a Nano pin available per block (pin count under the D-305 and D-320 lamp scope)?
4. Which two Canadian sellers, and who pays tax and shipping?
5. The PDF of the NCE manual could not be decoded here; the sensitivity table comes from the repo transcription. Confirm Table 1 and Table 2 against the printed manual.
6. Component and board prices in section 3 other than the LM393 are estimates and need pricing before ordering.
