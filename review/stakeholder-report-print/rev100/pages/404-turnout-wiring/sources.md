# Sources, page 404 Turnout to Hut: Wiring

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, marked do not build). HUT = review/drafts/host-questions-2026-12-25/signal-parts/hut_wires.js.

| Fact on the page | Source |
|---|---|
| Servo Adeept AD002, BOUGHT, not connected | TH-05; DEC D-730 L527, D-732 L529 |
| Integral 3-wire lead, 0.26 m, not cut; conductor size not confirmed | TP-13 ("servo's own lead, 0.26 m (size not confirmed)"); TOS:404 (L15) |
| red = +5 V only during a move (by D6, K-SV); orange = position command D9; brown = 0 V | TL-26 (HUT hut_wires.js:6, 10); TP-13; TP-14 |
| K-SV contact, 1.1 A fuse, accessory rail | TP-13 |
| D9 through 1 kohm, 50 Hz pulse, held low while D6 is off | TL-08 (TOS:466) |
| Node 0 V not switched | TP-14 |
| Own 3-pin plug on a 2.54 mm header | TP-13; TOS:560 |
| Two microswitches, change-over; "Micro Switch 5A / 250V"; 16 in hand, not fitted; BOUGHT | TH-13, TH-14; DEC D-687 L484 |
| 4 x 0.20 mm2 (24 AWG), under 0.3 m | TH-15; TL-27 |
| +5 V contact feed to SW-N common; 0.5 A fuse; accessory rail behind K-KA | TP-18; TOS:499 |
| A = SW-N NO + SW-R NC; D30 through 10 kohm; 10 kohm to 0 V; 1 = normal | TL-14; TOS:500 |
| B = SW-N NC + SW-R NO; D31 through 10 kohm; K-RT coil MOSFET gate; 1 = reverse | TL-15; TOS:501, 504 |
| X = SW-R common; D28; 100 ohm 1 W to 0 V; K-FE, K-RT coils; 1 = proven | TL-12; TH-16; TOS:502 |
| Molex KK 254 class, 2.54 mm, 4 pins, locking ramp | TH-15; TOS:557 |
| Peco SL-E88 or SL-E89, laid; BOUGHT; frog isolation not done | TH-01, TH-02; TH-03 (decided, not done) |
| red = inner stock rail, black = outer | TOS:505 ("red (inner)", "black (outer)") |
| 3 x 0.82 mm2 (18 AWG), under 0.3 m; track power 15 V DCC | TH-25; TL-28; TP-15 |
| Red rail to K-RT NC; black to K-RT NO; K-RT COM to K-FE NO; K-FE COM to frog | TOS:505 |
| Frog red when K-RT off, black when on | TL-16 (TOS:507-513) |
| 3.81 mm pluggable screw terminal, 3 pins | TH-25; TOS:553 |
| IR: TSAL6200 + TSSP4038, 3 beams; DESIGNED draft | TH-27, TH-28 |
| IR lead 24 AWG under 0.3 m; 6 conductors drawn (2 x 3 IDC, 6 pins), 8 needed | TH-32; TC-16 |
| Emitters D10 38 kHz, D25 to D27, 2N7000s; receivers D34 to D36, LOW = beam seen; 0.25 A fuse | TL-09, TL-10, TL-11; TP-23 |
| 12 V feed 0.82 mm2 (18 AWG) pair up to 3 m; 5.08 mm 2-pin plug; 2 A fast fuse at PSU | TH-62; TP-12; TOS:552 |
| DCC tap A, B: 22 AWG twisted pair under 0.5 m; 3.81 mm 2-pin keyed A and B; 2 x 510 ohm and tap fuse at the bus end | TP-29; TH-42; TOS:554 |
| BD20: 4-core 24 AWG up to 1.1 m; JST PH 4 pins; 0 V, LOGIC, V+, loop-back | TP-27; TOS:402 (L13), 555 |
| RFID readers: 4-core shielded 0.3 to 0.8 m; JST XH 4 pins; screen to node 0 V at the node end only | TOS:401 (L12), 556 |
| Lamps: 20-way ribbon; 2 x 10 boxed IDC; fused +5 V and 16 returns | TP-26; TOS:559 |
| CAN: Cat5e UTP patch leads 2 or 3 m; RJ45 in and out; pins 4, 5, 7, 8 connected to nothing | TH-64; TH-46; TOS:220-221, CAN cable pinout paragraph after L17 |
| Plug families differ; BD20 and reader plugs alike, labelled; every plug tried in every other socket on the first finished hut; part numbers TO SELECT | TF-15; TOS:555-563 (table and "Step 7 tries every plug...") |
