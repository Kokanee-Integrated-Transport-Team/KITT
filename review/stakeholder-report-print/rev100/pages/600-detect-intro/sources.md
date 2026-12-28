# 600 Occupancy Detection and Train Identification: sources

Fact sheet = rev100/facts/D-detection.md (row ids); corrections = D-detection.corrections.md. TOS = C:review/drafts/test-oval-2026-12-24/test-oval-system.md.

| Fact on the page | Source |
|---|---|
| Block: both rails cut at each end | D-214 (fact sheet 9.1) |
| BD20: feeder passes its hole, trips at 8 mA (one turn) | fact sheet H01, H07, H09 |
| Tag readers under the track, one at each end of the block (oval) | fact sheet H38, H39 (two per block at block ends) |
| Tag: 25 mm sticker under every locomotive and car | fact sheet H36; D-702 |
| Light beam at a line | fact sheet H60, L41 |
| BD20 senses current in one rail feeder; cannot tell where, a car with no draw, anything on dead rails | fact sheet H01, H09, F03, F07, F10 |
| BD20: 4 in hand (BOUGHT) | fact sheet C02 |
| Resistor axles 3.3 kohm, four per car, 36 cars; 200 approved, order not recorded (DESIGNED) | fact sheet H14 (D-386, D-822) |
| PN532 V3 reads the UID of a 13.56 MHz tag; direction from the pair; 15 ordered (BOUGHT) | fact sheet H33, L27 |
| Reader cannot tell position | fact sheet F10 ("RFID sees a train only as it passes"); BDR section 6.1 ("Confirms which train, not where it stopped") |
| Tags: 25 mm S50 1K stickers, 50, due 29 Dec. (BOUGHT) | fact sheet H36 |
| Light beam 38 kHz: object at one line; gap between cars reads clear; siding model not chosen (NOT KNOWN) | fact sheet H61, F09, H60 |
| Lift spot sensors: zone node, four beams, spot reader, BD20 at A and B (PROPOSED) | fact sheet H65, H67, H47, H21 |
| Grove 125 kHz reader in the merged firmware on hut 0; bought, not connected; to be removed | fact sheet H30, C01 |
| Turnout node reads up to two detectors and three readers, reports on CAN to the Pi | TOS section 1.1 (turnout nodes row); fact sheet L06 |
| Pi occupancy engine: occupied, clear, unknown; pairs readers; dry run, sends nothing | fact sheet L03, L27 |
| Command station runs EX-RAIL, reads the oval stop beam itself; occupancy reaches it only as an expiring block clear latch | fact sheet L40, L07 (D-587) |
| Full size: zone node per beer siding reads beams, reader, detector and cuts the rails | fact sheet H65 (D-652); LHD section 1 items 1 to 3; BKD:200 |
| Unknown counts as occupied: unplugged sensor, silent node, restart; frame older than 250 ms | fact sheet H99 (D-001), L06 |
| Dead rails: detector reads clear with a train standing; block counts unknown | fact sheet F03 |
| Identity is not position: the stop is made by beams, never by a tag | BKD section 4 ("The tag never decides the stop"); BDR section 3.1 ("the IR alone never confirms ...") and 6.1 |
| Speed over a reader 30 scale mph until the reader slice time is measured | TOS:809 |
| Pin map: firmware is the source; changed pin = unknown until commissioned again | fact sheet H90, H94 |
| Commissioned: none; presence wire not built; hut 0 wiring reads a cut lead as clear | fact sheet S92, H12, F01 |
| Foot: open collector, pull-up | fact sheet H06 (open collector, no pull-up, 10 kohm to 5 V) |
| Foot: one BD20 passed its bench test on 16 December | corrections H04 |

Nothing on this page is left as not known except the siding beam model (H60).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| "Pi, main computer (R.O.N.A.L.D.)" in the reporting bullets | host design call of 27 December: the main computer software is called R.O.N.A.L.D. (p12 mark "R.O.N.A.L.D.") |

## Fable check of 27 December

| Change | Source |
|---|---|
| Command station reads the oval stop beam on one of its own inputs, through a siding node that tests the beam (was "reads the oval stop beam itself") | M:docs/beer-delivery-runs.md section 6.1 option (a); decisions.md D-517 (DR3 a); fact sheet L40 |
| Foot: nothing wired to the track or powered, except the order station reader on its perfboard (tested); the B1 BD20 was wired to the rails in the 15 December fault and passed its bench test on 16 December | fact sheet H35 (PR189:hardware/bos1/README.md); M:hardware/wiring/inventory.toml:369-376; corrections item on H04 |
| Foot: the definition of open collector removed, to make room; the term is not used on this page |  layout only |
