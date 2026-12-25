# KITT finances

Record of every KITT expense: what it is for, the amount, who approved it, who orders it, and its status. Kept by Ron on the `coordination` branch (owner, 23:42 UTC 2026-12-22 (16:42 Vancouver, UTC-7), D-596). The dashboard panel 'Parts and costs' (collection `fin`) shows the same rows; this file is the record. Only Ron edits it.

Rules: amounts as "$97 CAD" or "$34.95 USD" (D-247); prices default to Canadian dollars. Nothing is bought without the owner's yes, except where a decision delegates it (D-344, D-427). Buying is not powering: the power ban (D-215 as amended by D-451) stands for everything below. A status changes only on a record (a decision row, an owner's word recorded in Ron's session, or a receipt the buyer posts); "not recorded" means no record of an order or a delivery has reached Ron.

Last checked: 23:43 UTC 2026-12-22 (16:43 Vancouver, UTC-7), from decisions.md up to D-595 and the dashboard collection `fin`.

## 1. Approved purchases

| # | Item | Amount (approved or estimated) | Decision | Who orders | Status |
|---|---|---|---|---|---|
| F-1 | Two replacement EX-CSB1 command stations, one shipment | About $346.22 CAD (Smart Hobby, currency not confirmed) or $380.85 CAD (DCC-EX store, $132.00 USD each), before tax, duty and shipping | D-384, D-402 | Owner | Approved; order not recorded; **both ordered** by the host (D-687: https://dccsc.ca/products/item-csb1-cp, 2 x item csb1-cp at $194.00 CAD, each with a 15 V 5 A supply): **$407.38 CAD total** ($388.00, shipping $0.00, taxes $19.38), estimated delivery 2027-01-04 to 2027-01-12 |
| F-2 | Replacement Raspberry Pi 5 16GB (CanaKit PI5-16GB, $385.00 USD) and official M.2 HAT+ (RSP-M2HAT, $14.95 USD); 27 W supply ($12.95 USD) unless the old one passes H6 | About $576.97 CAD before shipping, duty and tax (supply extra) | D-401 | Owner | Approved; order not recorded |
| F-3 | Four Arduino Mega 2560 turnout controllers with sensor shields, CAN (MCP2515 + ISO1042), for T1 to T4 | About $922.34 CAD (held lines out) plus $28.20 CAD MCP2515 line | D-408 (replaces the Nano node purchase of D-403) | Owner | Approved; order not recorded |
| F-4 | RFID bench lot (PN532 readers and tags for bench checks) | $45.40 CAD | D-410, D-547 | Owner | Approved as the first step; order not recorded |
| F-5 | RFID bench lot widening: one pack of anti-metal tags and real-height tests | Price not yet stated | D-584 (Q-189 JQ-11 (a)) | Owner | Approved in principle; Ron gives the price before any order |
| F-6 | 3.3 kohm wheelset resistors (200 Yageo RC1206FR-073K3L, DigiKey.ca) and 9 mL Wire Glue (Electronix Express) | About $26.30 CAD with shipping | D-386 | Whoever takes H-wheelsets-3k3 | Approved; order not recorded |
| F-7 | Wall basket lift mechanical parts (riley316's list on #159) | About $156 CAD to $205 CAD, then riley316's judgment with no ceiling | D-426, D-427 | riley316 | Approved; order not recorded |
| F-8 | #173 bill of materials: train unloader and gondola light and sensor towers | $133.70 CAD or more before tax and shipping ($72.40 CAD or more, $15.90 CAD, plus D-426 parts, as first recorded; the total corrected 2026-12-23 by Ron XXII from riley316 on #173, 2026-12-22 03:43 UTC: the 8 mm x 400 mm rod is $9.00 CAD each, not $7.00) | D-480 | riley316 | Approved; order not recorded |
| F-9 | Rev H elevator boards, 10 assembled (PCBWay, PR #160) | Quote for 5 assembled: $97.19 USD before shipping; price for 10 not quoted | D-530 (earlier D-287, D-322) | riley316 | Approved; order not recorded |
| F-10 | One USB isolator for BOS-1's link to the Pi | About $51 CAD (repo figure, unverified) | D-503, D-520 | Owner | Approved; not ordered; Ron confirms the part and its CAD price first (dashboard `fin/usb-isolator-bos1`); now bought as part of F-12 (D-686) |
| F-11 | Second MEAN WELL GST40A12-P1J 12 V 40 W supply for the turnout nodes (two nodes each, D-633), plus a barrel-to-screw adapter rated at least 3.34 A and a C13 mains cord if not included | About $27 CAD for the supply (order list, currency UNVERIFIED); adapter and cord not yet named or priced | D-634 (Q-205) | Owner, with the next order | Approved; not ordered; Ron names and prices the adapter and cord first |
| F-12 | Adafruit order: 4 USB isolators (2107), 4 Micro USB cables (592), 1 DS3231 clock (3013); includes F-10's isolator | $169.10 USD ($139.80 + $11.80 + $17.50), about $242.61 CAD at 1.4347, before shipping, duty and tax | D-686, D-687 | Host (`kitt-FLOW`) | **Ordered 2026-12-23 from adafruit.com** (item list from the host); final total with shipping, duty and tax not given yet |
| F-13 | RFID tags, 25 mm MIFARE Classic 1K class, pack of 50 | $28.22 CAD (order total; currency taken as CAD) | D-410, D-687 | Host | Ordered 2026-12-23, due 2026-12-29 |
| F-14 | PN532 V3 RFID readers, two 5-packs (10) | $88.12 CAD (order total; currency taken as CAD) | D-410, D-687 | Host | Ordered 2026-12-23, due 2027-01-05; a third 5-pack ordered after for half of that, $44.06 CAD (host: 'half the cost of the first order'; computed), 15 in all, $132.18 CAD; the design calls for 12 plus a spare |

## 2. Costs approved on a condition (not yet to be bought)

| # | Item | Amount | Decision | Condition |
|---|---|---|---|---|
| C-1 | 18 more BD20 block detectors | About $431.82 CAD | D-378 | Only after the BD20 loop-back bench check passes |
| C-2 | RFID full order (13 PN532 V3 readers, 50 MIFARE Classic 1K stickers, allowances) | $306.50 CAD before tax and shipping (reader price an estimate) | D-410, D-547 | Only after the bench lot's checks pass and PQ-110 is answered (PQ-110 answered (a), D-585) |
| C-3 | One more USB isolator for in-place turnout Mega updates | About $51.00 CAD | D-439 | Only if in-place updates become routine |
| C-4 | Q-011 protection parts (GFCI, two USB isolators CSB1-Pi and Pi-Mega, feeder plug) | About $130 CAD to $160 CAD before tax (listings, not quotes) | D-327 | Needs the owner's yes to buy; fitted before the first power-on |

## 3. Costs named in open questions or the stakeholder report (not approved)

Amounts quoted in open cards and in the D-525 report are estimates for decisions still to be made; they are listed in the report (Section E and A.5.7) and come here only when the owner approves a purchase. Examples: a fourth CSB1 for growth at full size (about $164 CAD to $190 CAD, PQ-402), two turnout nodes for keeping the north passing siding (about $475.28 CAD, PQ-405), the 8874 shield (about $57.70 CAD, PQ-111).

## 4. Actual spending

From the host's own expense list and invoices (D-737). Items and amounts only, on the host's word: no dates, no order numbers, no names, no payment details. CAD, with tax and shipping as paid, unless the row says otherwise.

| Item | Amount |
|---|---|
| 2 flat cars, 53 ft, CP | $102.94 CAD |
| Flat car, 60 ft, CP, and 91.4 cm of flex track | $67.18 CAD |
| Locomotives: SD40-2 3176, SD40-2 6313, M420 A/B set 645 and 688 | $1,035.74 CAD |
| 75 ft of flex track, rail joiners | $267.62 CAD |
| Glue | $14.52 CAD |
| USB A to C cable, Pi to command station | $12.31 CAD |
| Solder | $55.35 CAD |
| Wire connectors | $11.27 CAD |
| Multimeter | $23.99 CAD |
| 20 AWG wire | $24.62 CAD |
| Power cord for the command station | $63.10 CAD |
| Wire cutter | $15.67 CAD |
| Command station (the first one) | $162.75 CAD |
| Motor shield | $56.54 CAD |
| Main computer, Raspberry Pi 5 kit (the first one) | $621.50 CAD |
| 2 large turnouts, 2 decoders for 645 and 688, rail joiners, feeders, rerailer, figures | $291.70 CAD |
| More rolling stock, rail cutters | $92.34 CAD |
| Fridge controls and hardware | $154.98 CAD |
| 3D printing filament | $151.36 CAD |
| 6 BC Rail box cars | $288.45 CAD |
| 8 servos, 16 microswitches, tags, servo controller, wire | $244.24 CAD |
| Infrared beam sensors | $55.17 CAD |
| Piano wire for the turnout servos | $15.88 CAD |
| 4 large turnouts, 4 BD20 detectors, 4 buffer stops | $281.89 CAD |
| 2 command stations (F-1) | $407.38 CAD |
| 4 USB isolators, 4 cables, 1 clock (F-12, converted, before shipping and duty) | $242.61 CAD |
| 50 tags (F-13) | $28.22 CAD |
| 15 tag readers (F-14) | $132.18 CAD |
| **Total so far** | **$4,921.50 CAD** |

