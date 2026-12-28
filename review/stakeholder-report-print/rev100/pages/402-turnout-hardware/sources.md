# Sources, page 402 Turnout Hut: Hardware, Power and Logic

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, "Do not build, buy or quote from it", line 1). FIN = coordination finances.md. DEC = decisions.md.

| Fact on the page | Source |
|---|---|
| PSU-A MEAN WELL GST40A12-P1J, 12 V 3.34 A; DESIGNED, not bought (approved on the order list; no purchase in the spending record) | TH-60; TOS:217, 302; FIN section 1 F-11 ("Approved; not ordered") and section 4 (no GST40A12 line) |
| Fed from the always-on power bar; wall duplex 15 A, one half to the stop, the other to the bar | TP-01 (TOS:273-286) |
| 2 A fast fuse 5 x 20 at the supply end | TH-48; TP-12 (TOS:302) |
| 0.82 mm2 (18 AWG) pair, up to 3 m | TH-62; TP-12 |
| PSU-A also feeds one more hut (TC-01 with TC-04) | TH-60; TOS:302 |
| CSB1 command station, CS-MAIN trip 3000 mA in the draft build (not flashed); 3.0 or 2.0 A not decided; BOUGHT, two | TP-15 (MAX_CURRENT 3000); TOS:300, 307; DEC D-822 L619 (newest: "track trip current not settled (3.0 or 2.0 A stays a decision)"); facts/A-track-power.md C-03, N-05; FIN F-1 ("both ordered"), section 4 "2 command stations (F-1) $407.38" |
| Same bus feeds the stock rails (frog fed from the turnout's own stock rails, CS-MAIN) | TP-15; TOS:532 |
| 15 V 5 A kit supply with each CSB1; BOUGHT | TOS:300 (Kit supply 15 V 5 A); FIN F-1 ("each with a 15 V 5 A supply") |
| TRACK POWER STOP, part not confirmed; NOT KNOWN | TP-03 (TOS:288, U-9) |
| Stop cuts track power only; hut stays powered | TP-02 (TOS:294); TP-40 |
| Schottky 3 A 40 V, part NOT KNOWN | TH-50 (TOS:208) |
| Three OKI regulators: OKI 1 logic, OKI 2 accessory, OKI 3 readers; Murata OKI-78SR-5/1.5, 5 V 1.5 A; DESIGNED draft, not ordered | TH-37; TP-07, TP-08, TP-09 |
| K-KA keep-alive relay G2R-2 on the accessory rail; coil from D7 through HC123 timer and TL7705A | TH-38, TH-39, TH-40; TP-08; TP-21; TL-06 |
| K-KA opens about 100 ms after D7 pulses stop; servo, contact feed, frog relays and lamps dead together | TL-06; TF-03 (TOS:856); TP-18 |
| DCC taps A and B, fuse, 2 x 510 ohm, 6N137, to D3 and A12; B from the far track output | TH-42; TL-01, TL-02; TOS:398-399 |
| Mega 2560 (Keyestudio KS0002) + KS0006 shield, tag MEGA-NODE-TC-01; DESIGNED, purchase approved, order not recorded | TH-35, TH-36; FIN F-3 ("Approved; order not recorded") |
| 5V LINK from logic rail to Mega 5V pin | TP-25; TOS:315 |
| D7 keep-alive pulse | TL-06 |
| Servo: accessory rail, 1.1 A resettable fuse, K-SV contact (G2R-2), coil from D6; signal D9 | TP-13; TL-05; TL-08; TH-38. Order of K-SV and fuse not recorded (TP-13): drawn fuse first, order not settled |
| Servo Adeept AD002, own 3-wire lead 0.26 m; BOUGHT, fitted, not connected | TH-05; TP-13 (lead 0.26 m, TOS:404); DEC D-730 L527, D-732 L529 |
| Contact feed: accessory rail, 0.5 A resettable fuse, +5 V to SW-N common; wires A, B, X to D30, D31, D28 | TP-18; TL-12, TL-14, TL-15; TOS:495-502 |
| Microswitches SW-N, SW-R ("Micro Switch 5A / 250V", 16 in hand), not fitted; BOUGHT | TH-13; TH-14; DEC D-687 L484 |
| 4 x 0.20 mm2 (24 AWG), Molex KK 254 class 4-pin | TH-15; TL-27 |
| K-FE coil from X, gate D8; K-RT coil from X, gate wire B | TP-16, TP-17; TL-07, TL-15; TOS:502-504 |
| Red rail to K-RT NC, black to K-RT NO, K-RT COM to K-FE NO, K-FE COM to frog | TOS:505 |
| 3 x 0.82 mm2 (18 AWG) | TL-28; TH-25 |
| Peco SL-E88 or SL-E89, laid; BOUGHT | TH-01; TH-02 |
| IR: logic rail, 0.25 A fuse; D10 (38 kHz), D25 to D27 enables, D34 to D36 receiver outputs; TSAL6200 + TSSP4038; DESIGNED draft | TP-23; TL-09, TL-10, TL-11; TH-27, TH-28 |
| 6-pin plug drawn, 8 conductors needed (dashed) | TH-32; TC-16 |
| BD20: logic rail, 0.5 A fuse, D32, D33 inputs (LOW = occupied), D11, D12 loop-back; 4-core 24 AWG to 1.1 m, JST PH | TP-27; TL-17, TL-18; TOS:555 |
| BD20 BOUGHT, 4 in hand | FIN section 4: "4 large turnouts, 4 BD20 detectors, 4 buffer stops" |
| Lamps: accessory rail behind K-KA, 0.5 A fuse; D37 to D48 signal lamps, D49, A0 to A2 block lights; 2 x TBD62083APG; 12 signal + 4 block light; 20-way ribbon, 2 x 10 IDC; DESIGNED draft | TP-26; TL-19, TL-20; TH-47 |
| Readers: OKI 3, 0.75 A fuse; D14 to D19 (Serial 3, 2, 1); 4-core shielded 0.3 to 0.8 m | TP-09; TL-21; TOS:401 (L12) |
| PN532 BOUGHT, 15 ordered, first 10 due 5 January 2027, delivery not recorded (box and foot) | FIN F-14 L26 ("Ordered 2026-12-23, due 2027-01-05; a third 5-pack ordered after ... 15 in all"); DEC D-687 L484; TOS:197 ("ORDERED (15), 10 due 2027-01-05"). Fable check of 27 December: "15 in hand" was wrong |
| CAN: D2 (INT), D50 to D53 (SPI) to MCP2515, ISO1042 powered through R1SX from logic rail; 2 x RJ45, Cat5e UTP, 125 kbit/s; SH-C30G listen-only gateway to Pi | TL-03, TL-04; TH-43, TH-44, TH-45, TH-46; TH-64; TL-34; TL-36 |
| Hut enclosure 48 x 236 x 97 mm, one per turnout; PROPOSED, fit not verified | TH-56; TH-34 |
| Relays Omron G2R (G2R-1-E, G2R-2); DESIGNED draft, not ordered | TH-19, TH-38 |
| Clock DS3231, one, TC-01 only; BOUGHT | TH-55; FIN F-12 |
| Drawn for TC-01; controller pin use the same on all four huts; TC-03 and TC-04 read one BD20 each; clock on TC-01 only | TL section 4.1 heading ("same on all four oval huts"); TOS:455 ("Turnout node Mega (same on all four)": the pin table, not the connected equipment); TOS:89-96 (section 2.2 "BD20 read by"); TOS:471 (D20, D21 "Clock (TC-01 only)"), TOS:710, 716 |
| Legend: power lines are the hut feed or 5 V (12 V in the draft; converter output not known, see the hut supply box) | HM "Cost" p184, p187; DEC D-825 (1) |

## Revision of 27 December (host marks)

HM = rev100/host-marks-219.md (host marks of 27 December on the 219-page sample).

| Change | Source |
|---|---|
| Hut supply: one 24 V main with buck converters in place of separate 12 V supplies; ratings and models NOT KNOWN; draft value (12 V GST40A12 per two huts) kept as the draft | HM "Cost" p184 ("24v MAIN ???? BUCK CONVERTOR"), p187 ("24V MAIN AND BUCK CONVERTOR"); TH-60, TH-62 (draft) |
| "Next hut; R.O.N.A.L.D. via SH-C30G" in place of the Pi | HM p12; TL-36 |
| DCC tap plugs 3.81 mm, coded; reader plug JST XH 4-pin (moved here from the old table on page 404) | TP-29, TOS 6.6 (DCC-A, DCC-B coded keys; readers JST XH class) |
