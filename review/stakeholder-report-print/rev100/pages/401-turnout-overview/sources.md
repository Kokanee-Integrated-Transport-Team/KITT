# Sources, page 401 Turnout: Parts at the Track

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, marked "Do not build, buy or quote from it"). FIN = finances.md (coordination). DEC = decisions.md.

Picture: crop of review/drafts/host-questions-2026-12-25/signal-parts/overview.png (HUT sheets, the sheet behind sample page 124; DEC D-736 L533 "New sheet overview.png: everything at one turnout. Sizes are a proposal, nothing is built"). Badge numbers 1 to 13 are that sheet's own; the key text was rewritten from the fact sheet. The page calls the picture a proposed arrangement.

| Fact on the page | Source |
|---|---|
| 1 Turnout hut 48 x 236 x 97 mm beside the single track; PROPOSED | TH-56 (DEC D-736 L533) |
| 2 Servo Adeept AD002, glued on, steel wire to the tie bar; BOUGHT, not connected | TH-05; TH-08; DEC D-730 L527, D-732 L529 |
| 3 Two microswitches SW-N, SW-R; BOUGHT, not fitted; bracket not designed | TH-12, TH-13, TH-14; TH-10 (TOS:210 item 48a "Not designed") |
| 4 Three IR beams, TSAL6200 and TSSP4038, 38 kHz; DESIGNED | TH-27, TH-28; DEC D-416 L213; D-403 L200 |
| 5 Frog, Peco Electrofrog, fed through K-RT and K-FE; turnout BOUGHT, laid | TH-01; TH-19; TP-15 |
| 6 Entry signal two heads, 6 lamps; 7 main signal one head, 3 lamps; 8 siding signal one head, 3 lamps; DESIGNED | TL-19 (TOS:479; DEC D-725 L522: entry head 6, main 3, siding 3) |
| 9 Block light; lights 2 to 5 switched by the hut; DESIGNED | TL-20 (TOS:480; DEC D-320); DEC D-735 L532 (block lights designed on paper, being checked) |
| 10 BD20, up to 2 per hut (two inputs); test oval 6 detectors on 4 huts; BOUGHT, 4 in hand | TL-17 (D32, D33: two BD20 inputs); TOS:89-96 (section 2.2 "BD20 read by": TC-01 and TC-02 two each, TC-03 and TC-04 one each), TOS:154 (item 10, qty 6), TOS:710 (TC-03, TC-04 take the curve block's bit on CAN); FIN section 4 "4 large turnouts, 4 BD20 detectors, 4 buffer stops" |
| 11 RFID reader PN532, 3 per hut; BOUGHT, 15 ordered, first 10 due 5 January 2027, delivery not recorded | TP-09; TL-21; FIN F-14 L26 ("Ordered 2026-12-23, due 2027-01-05; a third 5-pack ordered after ... 15 in all"); DEC D-687 L484; TOS:197 ("ORDERED (15), 10 due 2027-01-05") |
| 12 Street lamps: type, supply and driver NOT KNOWN | TN-28 |
| 13 Cable slots in the shelf; cables run below the shelf to the hut; PROPOSED | TH-56 (DEC D-736: "cables go down through a slot in the shelf"); overview_part.html line 31 (three slots at x = -118, 60, 140, along the track, none under the hut) and line 34 (badge 13 at x 66, on the slot at x 60); build_hut.py:25 (sheet key "Cable slots: all other cables run below the shelf") |
| Move chain: EX-RAIL sends the packet once; DCC accessory on the rails; hut checks then moves; servo; two switches prove the end; CAN state frame to the Pi; Pi sets lined latch; EX-RAIL lets the train go | TL-30 (once, never re-sent); TS-01 to TS-12; TL-34; TL-49 (DEC D-249 L680) |
| Test oval today: four Peco turnouts laid T1 to T4, four servos fitted, wires not connected | Overall status paragraph; TH-65; DEC D-730, D-732 |
| Place of the hut against the tie bar is a sketch, not decided | TN-16; DEC D-732 L529 ("The place of the box on the board is Ron's sketch, not decided") |

## Revision of 27 December (host marks)

HM = rev100/host-marks-219.md (host marks of 27 December on the 219-page sample).

| Change | Source |
|---|---|
| Move chain: "to R.O.N.A.L.D.", "R.O.N.A.L.D. sets the lined latch" in place of the Pi | HM p12; design call of 27 December |
| Pointer to the new page Turnout and Frog Polarity (410) | HM p125 |
