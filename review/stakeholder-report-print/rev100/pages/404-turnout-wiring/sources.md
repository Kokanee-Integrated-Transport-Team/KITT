# Sources, page 404 Turnout to Hut: Wiring

Revised 27 December for the host's mark on sample page 132: "THIS AND THE NEXT PAGE A RE GOOD BUT WANT TO SEE THE DIAGRAM A LOT MORE MORE DETAILED". Now every conductor of the four turnout cables, with colour where a source gives one, plug, pin and every part it meets in the hut. The "other cables" table moved off this page (those cables are drawn on page 402).

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, marked do not build). FHC = review/hardware-check-2026-12-25/hut.md, Table 2 "Connections" (opened and read row by row for this page; the table says the contact, frog and DCC plug pin numbers are its own order, "to be fixed in the drawing"). HUT = review/drafts/host-questions-2026-12-25/signal-parts/hut_wires.js.

| Fact on the page | Source |
|---|---|
| Servo Adeept AD002, BOUGHT, not connected | TH-05 (D-687, D-730, D-732) |
| Servo lead integral, 0.26 m, size not published | TP-13; FHC H-067 ("servo's own lead, 0.26 m, size not published") |
| Servo plug: own 3-pin on a 2.54 mm header; pin order not recorded | TP-13; TOS:560; FHC H-067, H-068 (no pin numbers) |
| red = +5 V only during a move; 1.1 A resettable fuse; K-SV pole 1 work contact; order of K-SV and fuse not decided; K-KA; accessory 5 V | TL-26; TP-13; FHC H-065, H-066 ("Order of relay and fuse is not decided"), H-055, H-056 |
| orange (yellow on one page): pulse; 1 kohm; D9; 50 Hz; held low while D6 is off | TL-26 (HUT: orange); FHC H-069 ("yellow or orange wire ... colour differs between two pages"); TL-08 |
| brown = 0 V, not switched | TL-26; TP-14; FHC H-068 |
| Microswitches, change-over, 16 in hand, BOUGHT | TH-13, TH-14 |
| 4 x 0.20 mm2 (24 AWG), under 0.3 m | TH-15; TL-27 |
| Molex KK 254 class, 2.54 mm, 4 pins, locking ramp | TH-15; TOS 6.6 |
| Contact plug pin 1 +5 V to SW-N common through the 0.5 A resettable fuse, accessory rail behind K-KA | FHC H-071, H-072; TP-18 |
| Pin 2 A = SW-N NO + SW-R NC joined at the switches; 10 kohm to D30; 10 kohm to 0 V; 1 = points at main | FHC H-073, H-074, H-077, H-078; TL-14; TOS 6.4 |
| Pin 3 B = SW-N NC + SW-R NO joined at the switches; 10 kohm to D31; 10 kohm to 0 V; gate of the K-RT coil MOSFET | FHC H-075, H-076, H-079, H-080, H-098; TL-15 |
| Pin 4 X = SW-R common; 100 ohm 1 W to 0 V; 10 kohm to D28; coil pin 1 of K-FE and K-RT; 1 = proven | FHC H-081, H-082, H-083, H-091, H-095; TL-12; TH-16 |
| Contact pin order "proposed" | FHC Table 2 preamble ("this file's own order, to be fixed in the drawing"); FHC H-072 ("Pin order not recorded" in the oval draft) |
| Peco SL-E88 or SL-E89, laid, BOUGHT | TH-01, TH-02 |
| Frog cable 3 x 0.82 mm2 (18 AWG), under 0.3 m; 15 V DCC | TH-25; TL-28; TP-15 |
| Frog plug 3.81 mm pluggable screw terminal, 3 poles; pin order proposed | TH-25; TOS 6.6; FHC H-084 ("Pin order not recorded"), Table 2 preamble |
| Pin 1 red (inner) stock rail to K-RT rest contact (NC), relay pins 2 and 7 | FHC H-084, H-085; TOS 6.4 |
| Pin 2 black (outer) stock rail to K-RT work contact (NO), pins 4 and 5 | FHC H-086, H-087 |
| Pin 3 frog from K-FE common (pins 3, 6); K-FE NO (4, 5) from K-RT common (3, 6) | FHC H-088, H-089, H-090 |
| Coils: X to coil pin 1; pin 8 to a coil MOSFET (part not chosen) to 0 V; K-FE gate D8 with 10 kohm pull-down; K-RT gate wire B; 1N4148 across each coil | FHC H-091 to H-100; TH-22 (MOSFET TO SELECT, U-41); TH-23 |
| No fuse on the frog side; the command station trip is the only protection; 3000 mA in the test-oval draft build, 3.0 or 2.0 A not decided | TP-15 ("Command station trip (MAX_CURRENT 3000 on CS-MAIN)"); TOS:300, 307 (draft build value, not flashed); FHC H-084 ("2.0 or 3.0 A trip"); DEC D-822 L619 (newest: "track trip current not settled (3.0 or 2.0 A stays a decision)"); facts/A-track-power.md C-03, N-05 |
| IR beams TSAL6200 sender, TSSP4038 receiver, 38 kHz, DESIGNED draft | TH-27, TH-28 |
| IR cable 0.20 mm2 (24 AWG), under 0.3 m; 8 conductors; draft plug 2 x 3 IDC 6 pins; 8-pin proposed | TH-32; TC-16 (hut2_part.html "8-pin plug (proposed)"); FHC H-118, H-119 ("Not among the 6 wires of the oval list") |
| IR pin order not set | FHC Table 2 preamble (no beam plug pin numbers) |
| +5 V from the 0.25 A resettable fuse on the logic 5 V rail, to the emitters through 180 ohm and to receiver VS (pin 3); 180 ohm place not recorded | FHC H-117, H-118, H-120, H-122, H-124, H-126 ("Place of the 180 ohm not recorded"); TP-23 |
| 0 V to receiver GND (pin 2) | FHC H-119, H-121, H-123, H-125 |
| Emitter return 1 to 3 to the drain of the beam 2N7000, gates D25, D26, D27; sources to the common 2N7000 | FHC H-126 to H-129, H-131 to H-134, H-136 to H-139; TL-10 |
| Receiver OUT (pin 1) to D34, D35, D36; LOW = beam seen; pull-up only the 33 kohm in the receiver (no external pull-up listed) | FHC H-130, H-135, H-140; TL-11; TH-29; TF-34 |
| Common 2N7000 gate D10, 38 kHz; one beam lit at a time | FHC H-141; TL-09; TL-10 |
| Conductor colours not set (except the servo lead) | No colour in TOS, FHC or HUT for these cables (HUT hut_wires.js colours are drawing colours, not conductor colours) |
| Plug families differ by job, so a plug of one job does not seat in another job's socket; to be tried on the first finished hut (bench step 7, not done); part numbers not selected | TF-15; TOS:563 ("Step 7 tries every plug in every other socket on one finished box: none may seat"; "part numbers are TO SELECT") |
| The two BD20 plugs are alike, the three reader plugs are alike: a swap is found at commissioning; labelled | TOS:555 ("the two are alike: a swap reads the wrong block, caught at commissioning (steps 23, 26); labelled"), TOS:556 (readers "alike: a swap gives the wrong reader id, caught at commissioning; labelled") |
| Broken +5 V, A or X conductor, or broken frog conductor: frog dead | TF-06; FHC H-072 to H-078, H-081 to H-090 ("A broken wire does" column) |
| Broken B conductor: K-RT cannot pick up, so at reverse the frog keeps the main polarity (fed from the red rail) and the next wheel trips the track output; nothing proves K-RT pulled in | FHC H-079 ("K-RT cannot pick up; B reads low"), H-095 ("at siding the frog keeps the main polarity: short when a wheel arrives"), finding 10 (FHC:690); same fault on page 406. Fable check of 27 December: the earlier "never live on the wrong rail" was wrong |
