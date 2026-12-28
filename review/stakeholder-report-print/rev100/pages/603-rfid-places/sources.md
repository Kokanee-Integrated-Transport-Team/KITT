# 603 Tag Readers and Detectors: Where They Sit: sources

Fact sheet = rev100/facts/D-detection.md (row ids); corrections = D-detection.corrections.md. TOS = C:review/drafts/test-oval-2026-12-24/test-oval-system.md.

| Fact on the page | Source |
|---|---|
| Oval: B1 west curve with T1, T4; B2 east curve with T2, T3; B3 north main; B4 north bypass; B5 south main; B6 south bypass | TOS:91-96 (section 2.2) |
| T1 north-west, T2 north-east, T3 south-east, T4 south-west; closed = main, thrown = bypass | TOS section 2.3 |
| Bypass drawn on the inside of the oval | origin/main:docs/test-track-sensors/sensor-layout.svg (siding IR at y 290 and 720 inside the T1 to T4 row at y 173 and 837; "Loading siding" label) |
| Both rails cut at block ends (double gaps) | D-214 (fact sheet 9.1) |
| TC-01 at T1: BD20 B1 (D32), B3 (D33); TC-02: B2 (D32), B4 (D33); TC-03: B5 (D32); TC-04: B6 (D32) | TOS:91-96 |
| Readers per node: TC-01 B1-01, B3-01, B4-01; TC-02 B2-01, B3-02, B4-02; TC-03 B2-02, B5-02, B6-02; TC-04 B1-02, B5-01, B6-01 | fact sheet H39; TOS section 2.4 |
| Main readers 25 and 475 mm from the west gap; bypass 175 and 325 mm; curve readers 150 mm or more past the turnout toe; no two closer than 150 mm; 500 mm isolated straight assumed, not measured; shorter section breaks the 150 mm rule | fact sheet H40; TOS section 2.4 text |
| Siding-end beams IR-NB-W, IR-NB-E, IR-SB-W, IR-SB-E, one near each end of each bypass | fact sheet H60 |
| Loading and delivery both on B4; B6 plain passing siding | fact sheet C25 (D-696) |
| Readers: 15 bought, places proposed | fact sheet H33, H39 |
| BD20: 4 bought for six blocks | fact sheet H01, C02 |
| Section: tag 25 mm sticker under each vehicle | fact sheet H36; D-702 ("all cars get tags") |
| Must read at 21.5 mm through cork, tie and rail (bench pass) | fact sheet S95; TOS:933 (step 13) |
| Reader pocket depth and cover not known | fact sheet N17 |
| Detector of a block in the box nearest its feeder | origin/main:docs/test-track-sensors/README.md, sensor table row BD20 (D-456) |
| Full size: 24 readers in the phase 1 draft (22 at 11 stands, 2 spot readers) PROPOSED | fact sheet H46; C05 |
| Reduced proposal 16, one per block near a turnout, 5, 10, 16 by phase; 15 ordered, 1 more needed; waits for the host | fact sheet H46; corrections (D-741 "15 are ordered, 1 more is needed") |
| Spot reader A and B under the can car, zone node D18, D19; read zone under about 30 mm along the track (bench test) | fact sheet H47, L42 |
| Entry reader at A, zone node A pins D16, D17 | fact sheet H48 (BAD:250, 334) |
| Train detectors full size: one per block on the red feeder (rule DESIGNED); 19 in the phase 1 draft (PROPOSED) | fact sheet H20 |
| BD20 at the lift spots A and B, zone node D32, self-test D11 | fact sheet H21, L47 |
| Reader host at the lifts: lift's own small controller (D-741) or the zone node (D-746, D-652 decided zone node per beer siding); lift board has no free serial port | fact sheet C06; H65 |
| Foot: reader names have no direction meaning | fact sheet H38 (D-485) |
| Foot: first reader of a pair gives the direction | fact sheet L27 |

Nothing on this page is left as not known except the pocket depth and cover (N17).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| Hand-drawn section ("pocket depth and cover not known") replaced by a crop of the tag reader sheet of 25 December: tag (25 mm sticker), reader, cork, rail, cable to the hut. Its own label "cover: next page" is painted over | review/drafts/host-questions-2026-12-25/signal-parts/rfid.png (built by build_rfid.py from rfid_part.html), the sheet behind sample page 148 whose picture failed ("BRUH") |
| "Bench pass: read at 21.5 mm through cork, tie and rail" | fact sheet S95 (TOS:933, bench step 13) |
| Reduced proposal row: "Count follows the final layout: the single-track version (host's sketch of 27 December) is not counted yet" | host marks p149, p17, p24 (blue sketch: single track along the kitchen east and south sides); no source counts readers for it |

## Fable check of 27 December

| Change | Source |
|---|---|
| The flat grey rectangle over the sheet's own label "cover: next page" (visible as a lighter patch under "reader") replaced by a fill blended from the clean rows above (y 641) and below (y 672) the label, and into the clean column at x 253, so the shadow gradient continues; no drawing content changed | review/drafts/host-questions-2026-12-25/signal-parts/rfid.png; page-1.png checked |
