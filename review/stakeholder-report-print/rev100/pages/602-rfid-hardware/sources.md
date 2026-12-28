# 602 Tag Readers: Hardware, Power and Logic: sources

Fact sheet = rev100/facts/D-detection.md (row ids). TOS = C:review/drafts/test-oval-2026-12-24/test-oval-system.md (draft "do not build"). FIN = C:finances.md.

| Fact on the page | Source |
|---|---|
| 120 V receptacle, circuit not known | fact sheet N01 |
| PSU-A GST40A12-P1J 12 V 3.34 A, same supply as the node; DESIGNED (type decided) | fact sheet P08, P03; TOS item 50 |
| 2 A fast-blow 5 x 20 mm; 12 V pair 18 AWG (0.82 mm2) up to 3 m | fact sheet P03, P08 |
| MEGA-NODE-TC-01, KS0002, three hardware serial ports for readers (PROPOSED) | fact sheet H16, H39; TOS section 2.4 |
| Turnout, frog and beam work first, then one bounded slice of reader work, then CAN | fact sheet S10 (TOS:707) |
| Reading never blocks; reader fields switched one at a time | decisions.md D-409 condition (1): "reader polling never blocks: a bounded time slice per loop, fields switched alternately" |
| 12 V in, three 5 V regulators | fact sheet H44 (regulator no. 3 of three); TOS item 32 |
| OKI no. 3, readers 5 V 1.5 A | fact sheet H44, P08 |
| 0.75 A hold resettable fuse, one for all three readers | fact sheet H45, P08 |
| VCC 5 V, 0 V, D18 TX1 to RXD, D19 RX1 from TXD, 4.7 kohm to 5 V on RX | fact sheet L24, L25, H43 |
| Reader lead 4-core shielded 0.3 to 0.8 m; rule 1 m, 2 m only after a bench test; screen to 0 V at node end only | fact sheet H41; D-724 |
| Wire size not known | fact sheet H41, N12 |
| JST XH 4-pin plug at the node | fact sheet H42 |
| PN532 V3, 13.56 MHz, NXP PN532; 15 ordered; 10 due 5 Jan. (BOUGHT) | fact sheet H33; D-687; FIN:26 |
| HSU mode, switch channels 1 and 2 OFF | fact sheet H34 (PN:9-13) |
| RFID-B1-01 curve block B1, T1 end | fact sheet H39; TOS section 2.4 |
| Board 42.7 x 40.4 mm; read range 5 to 7 cm free air (maker) | fact sheet H34 |
| Serial2 D16 TX2, D17 RX2: RFID-B3-01 north main west end; Serial3 D14 TX3, D15 RX3: RFID-B4-01 north bypass west end | fact sheet H39, L24, L25; TOS section 2.4 |
| Nodes TC-02 to TC-04 each with three readers, 12 in all | fact sheet H39; TOS section 2.4 |
| CAN adapter SH-C30G listen-only behind a USB isolator | fact sheet L06; TOS section 1.1 (third isolator) |
| CAN frame M10 | fact sheet L26 |
| Raspberry Pi 5: replacement, order not recorded (NOT KNOWN) | FIN:14 (F-2 "Approved; order not recorded"); main README test-track-sensors (Pi destroyed 15 Dec.) |
| Pi tag parser takes exactly 10 hex digits; must accept 8 and 14 (to write) | fact sheet L22, C29; TOS:583 (P9 "Accept 8 and 14 hex digit UIDs ... TO CHANGE") |
| Grove 125 kHz reader, hut 0 Mega D17 (Serial2), 9600 baud, 5 V from the Mega pin, to be removed | fact sheet H30, L20, P07, C01 |
| Grove bought 9 December, not connected (owner, 11 Dec.) | fact sheet H30 (INV:1318-1333) |
| PN532 replaces it | fact sheet C01 (D-409, D-446) |
| Reference: PN532 V3 at the order station, SPI to an ESP32-S3-Zero, 5 V; works on the perfboard, not tested with the Pi (BUILT, TESTED) | fact sheet H35, L29 |
| UID 4 or 7 bytes; HSU 115200; Mega runs 2.1 % fast; maker range 113,096 to 117,712 baud | fact sheet L24, H34, L26 |
| M10: ids 0x081 to 0x084, 8 bytes, reader index, 7-byte flag, read counter, UID; sent 3 times; Pi drops repeats; no age field | fact sheet L26; TOS:770 |
| First reader of a pair gives direction; 10 s window; a pass against the expected direction halts everything | fact sheet L27, F14 |
| Reader lost: identity unknown for that pass; turnout, frog, lamps unaffected; FAULT on CAN; back at next node power-up | fact sheet F11, L24; TOS:859 (F16) |
| Foot: reader type decided 21 December | D-409 (03:44 UTC 2026-12-21) |
| Foot: 0.181 A per reader, 0.543 A for three (estimates) | fact sheet P08 |
| Foot: maker-guide design and 5 V safety read on arrival | fact sheet N09, C08 |
| Foot: tags 50 stickers 25 mm S50 1K due 29 December | fact sheet H36 |

Not known, left so on the page: reader wire size (N12); Pi replacement order (not recorded).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| PSU-A replaced by 24 V main supply and buck converter (ratings, models, place not known); fuse and 12 V feed: not set | host marks p184, p187; see 601 sources |
| Raspberry Pi 5: "runs R.O.N.A.L.D.; replacement ordered", BOUGHT | host marks p13 "ORDERED", p12 "R.O.N.A.L.D." |

## Fable check of 27 December

| Change | Source |
|---|---|
| Cord label "mains cord: not known" (was "IEC C13 cord"): the C13 cord of TOS item 51 belongs to the removed GST40A12 supply (C14 inlet, item 50); no source gives the cord of the 24 V main supply | TOS items 50, 51; decisions.md D-825 (1) |
