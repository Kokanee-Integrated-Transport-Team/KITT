# Sources, page 403 Turnout Hut: Inside

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = test-oval-system.md draft (marked do not build). HUT = review/drafts/host-questions-2026-12-25/signal-parts/ (hut.png, hut_part.html, build_hut.py).

Pictures: crops of HUT hut.png ("Closed" and "Open: long wall off" panels). Badge numbers 1 to 11 are that sheet's own; its table names them: 1 controller, 2 keep-alive relay and timer, 3 voltage watcher, 4 servo relay, 5 three 5 V supplies, 6 two light drivers, 7 two track signal inputs, 8 message link, 9 six resettable fuses, 10 clock and lamp driver, 11 frog relays (hut.png table; build_hut.py:8-17 = TH-58). The sheet's own "61 mm free" label is covered; the picture's "236 mm", "street lamp" and "trench hides the lamp wires" labels stay (TH-56; DEC D-736 L533: street lamp wires in a concrete cable trench).

| Fact on the page | Source |
|---|---|
| 1 Controller Arduino Mega 2560 (Keyestudio KS0002) + KS0006 shield; DESIGNED, purchase approved | TH-35, TH-36; FIN F-3 |
| One controller per turnout | TH-34 (DEC D-250, D-387, D-456) |
| 2 K-KA Omron G2R-2; TI CD74HC123E, about 100 ms; opens servo, lamp and frog feeds when D7 stops | TH-38, TH-39; TL-06; TF-03 |
| 3 TI TL7705ACP, 4.46 to 4.64 V; opens K-KA before the 4.3 V brown-out | TH-40; TP-35; TF-04 (TOS:857) |
| 4 K-SV Omron G2R-2, coil from D6; servo powered only during a move | TH-38; TL-05; TP-31 (DEC D-579) |
| 5 Murata OKI-78SR-5/1.5, 5 V 1.5 A, three: logic, accessory, readers | TH-37; TP-07 to TP-09 |
| 6 Toshiba TBD62083APG, 8-channel sink, inputs with a resistor to GND (floating = off) | TH-47; TP-34 |
| 7 Two DCC inputs: 6N137, 2 x 510 ohm, tap fuse (part TO SELECT, U-46) | TH-42; TP-29 |
| 8 MCP2515, ISO1042, RECOM R1SX-0505; isolated | TH-43, TH-44, TH-45; TP-28 |
| 9 Six resettable fuses 1.1, 0.75, 0.5 x 3, 0.25 A; parts NOT KNOWN (U-42) | TH-49; TN-12 |
| 10 Adafruit DS3231, one, TC-01 only; BOUGHT. Street-lamp driver not chosen; street lamps no safety role | TH-55; FIN F-12; TN-28; HUT hut.png table row 10 ("Nothing: no safety role") |
| 11 K-RT, K-FE Omron G2R-1-E DC5, SPDT, 16 A | TH-19 |
| Relays do not fit the P2RF screw sockets on the parts list; mounting not designed | TH-24; TC-12; TN-11 (DEC D-735 L532) |
| One 100 x 160 mm perfboard drawn; hardware check: does not fit the hut; split not designed | TH-51; TC-13 (FHC: NOT POSSIBLE in that hut) |
| Plugs: 16 needed, 15 drawn; 10 mm slot too narrow to grip them | TH-57 |
| Hut 48 x 236 x 97 mm, two-storey signal tower, where the second track would be, 61 mm to the next track centre, 32 mm kept clear; proposal, fit not verified | TH-56 (DEC D-736 L533) |

## Revision of 27 December (host marks)

HM = rev100/host-marks-219.md (host marks of 27 December on the 219-page sample).

| Change | Source |
|---|---|
| CAN interface "reports to R.O.N.A.L.D." | HM p12 |
| Slot is in the shelf, not the floor | TH-57; TH-56 ("cables down through a slot in the shelf") |
| Pointer to the new print page 411 | HM p127 ("SHOW THE 3DP BED") |

Revision after the Fable check of 27 December: the open view is cropped down to y = 608 of hut.png so that the sheet's own leader ends at its label "15 plugs below, in a slot of the shelf" (hut.png, read 27 December; hut_part.html label); before, the crop cut the label and left the leader without an end. The view is drawn 484 px wide so the page still fits.
