# Sources: 201-power-hardware (Track Power: Hardware, Power and Logic)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md.

| Fact on the page | Source |
|---|---|
| Wall duplex outlet 15 A; first half to always-on bar, second half to the TRACK POWER STOP; breaker size not read | P-01; OV:273-286 |
| Always-on bar: 8 outlets, 15 A, own breaker; feeds Pi supply, hut 0 9 V, PSU-A, PSU-B; PROPOSED (to buy) | H-20; OV:143, 275-282 |
| Pi, hut 0, nodes not cut by the stop | P-20; OV:294 |
| TRACK POWER STOP: POWERTEC 71755 magnetic paddle switch, 120 V 9 A, latching required, part not confirmed; PROPOSED | H-18, H-27; OV:141, 283, 288; D-441 |
| Two-outlet tap, 15 A, PROPOSED | H-19; OV:142 |
| Supplies 1 and 2: 15 V 5 A, in the kit, maker not recorded, BOUGHT | H-15, H-16; D-687; OV:140 |
| Barrel plug into J201, lead uncut, no fuse in the 15 V line | P-02, P-03; OV:300-301 |
| 0 V of both boards float, no wire between them, joined only by wheels at gaps | P-21; OV:358-380 |
| USB isolator 1: Adafruit 2107, BOUGHT | H-25; D-686; D-687 |
| Pi 5 BOUGHT (first unit; replacement approved, not ordered) | finances.md section 4 line "Main computer, Raspberry Pi 5 kit (the first one)"; finances.md F-2 |
| USB 1, DCC-EX text commands, 115200 8N1 | L-01; OV:390 |
| J114 USB-C lead with no 5 V conductor, 0.5 m, DESIGNED | H-26, L-01; OV:390, 424 |
| USB 5 V powers the board logic, hence the no-5 V lead | H-10 (CSB:22); L-35; F-11 (OV:874) |
| USB 3, isolator 3, hut 0 Mega | L-08; OV:392 |
| Hut 0 lamp: D33 green, D32 red (D31 yellow); green = track power proven on, red flashing = anything else | H-53 (TT:17-18, 69-118); L-08 (OV:34, 812) |
| Hut 0 lamp confirmed by eye 2026-12-11, before the fault (status BUILT, TESTED before the fault) | origin/main:hardware/wiring/test-track.toml line 118 |
| Command station DCC-EX EX-CSB1, BOUGHT, arrival estimated 2027-01-04 to 2027-01-12 | H-01; D-687; OV:139 |
| ESP32-WROOM-32E; 2 x TI DRV8874 (U102 track A, U101 track B); 5 A per output | H-04, H-05, H-06; CSB:19-21 |
| Trip in draft build: track A 3000 mA, track B 250 mA idle | P-04, P-05, H-12; OV:307, 664 |
| J201 barrel jack, reverse-polarity FET Q201 | H-09; CSB:46-49 |
| Booster: same board, booster version is a firmware setting; BOUGHT | H-02; D-687; OV:139 |
| Booster trip A and B 2000 mA (draft build) | P-06, P-07; L-20; OV:687 |
| Booster J114: nothing in service | L-09; OV:451 |
| J103 track B to TS-PROG, 0.52 mm2 (20 AWG), 1 m | P-05; OV:422; TT W005-W006 |
| J101 track A to TS-MAIN, 1.31 mm2 (16 AWG) | P-04; OV:421, 428-441 |
| Command station J110 empty | L-10; OV:423 |
| RailSync from TS-MAIN through 1.8 kohm in one leg, 0.33 mm2 (22 AWG) twisted pair under 0.5 m, to booster J110 | P-08, L-02; OV:397, 437, 450 |
| No packet for 100 ms: booster outputs off | L-02, S-15; OV:689 |
| Booster J101 A to TS-A1, 1.31 mm2 (16 AWG); J103 B to TS-A2 | P-06, P-07; OV:441, 448-449 |
| A2 plug left out until the south-straight shorts (B5, B6) are fixed and recorded | P-07; decisions.md D-323 (line 631) |
| Strips TS-MAIN, TS-PROG, TS-A1, TS-A2, DESIGNED | H-39, H-40; OV:145-146 |
| Programming track 0.3 m (1 ft); whether laid: not found in any source (NOT KNOWN) | OV 2.2 table (line ~101); no source states it laid |
| CS-MAIN two arms, 1.31 mm2 (16 AWG), 2.45 m each (E) | P-04; OV 6.1 bus lengths (line ~441) |
| B1 west curve T1, T4; B2 east curve T2, T3; on CS-MAIN; B3, B4 on A1; B5, B6 on A2 | P-04, P-06, P-07; OV 2.2 (lines 94-101) |
| BD20 on the red feeder; 4 in hand, 3 more bought (BOUGHT) | H-49; D-697; D-737; C-12 |
| Rails B1 to B4 laid, not tested; B5, B6 laid, shorts found, not fixed; cuts and insulated joiners not known (host). Bought colour: no source records a test of the rails (fact sheet: BUILT-TESTED needs a source that says it was tested) | decisions.md D-206 (line 76: track laid and connected at the fault), D-323 (line 631: shorts); D-737 (24 m flex track and 6 turnouts in hand); A status words (line 5), H-50 |
| Tap 1: 32 mA fast fuse + 2 x 510 ohm, 0.33 mm2 (22 AWG) twisted pair | P-09, H-43, L-04; OV:349-350, 398 |
| Tap 2 from A1 or A2 bus ends to DCC-B | P-09, L-05; OV:399 |
| Nodes TC-01 to TC-04, Arduino Mega, DESIGNED (Megas approved, order not recorded) | OV 2.3; finances.md F-3; OV:52 |
| DCC-A: 6N137 to D3, accessory commands; DCC-B: second 6N137 to A12, proof only | L-04, L-05; OV:398-399 |
| BD20 LOGIC to D32 or D33, LOW = occupied; 4-core 0.20 mm2 (24 AWG) up to 1.1 m | L-06; OV:402 |
| Nodes powered by PSU-A or PSU-B 12 V | P-11, P-12; OV:279-280 |
| Rail gaps: insulated joiners, in hand or not, not known | H-50; OV:155 |
| Trip current 3.0 or 2.0 A not settled (host decision) | C-03; D-822 |
| Stop design (proposed) cuts the 15 V outputs instead | C-01; ES:42-50, 79-82 |
| 15 V 5 A supply 1, bus lengths marked (E) | OV:300; OV 6.1 |
| AWG to mm2 (16 = 1.31, 20 = 0.52, 22 = 0.33, 24 = 0.20) | standard AWG table (ASTM B258), conversion only |

Not sourced, left as not known on the page: whether the programming track is laid; whether the insulated joiners for the gaps are in hand; breaker size of the wall circuit.

## Revision of 27 December (host marks on the 219-page sample)

| Change on the page | Source |
|---|---|
| Pi 5 box: "R.O.N.A.L.D.", "replacement ordered" | host marks p12 (R.O.N.A.L.D. for the main computer), p13 ("ORDERED") |
| Foot: PSU-A, PSU-B feed the oval nodes; full size uses one 24 V main supply with buck converters | A P-11, P-12; host marks p184, p187 |
| Removed from the foot: insulated joiners note (now on 020-test-table) | A H-50 |

## Revision after the Fable check (27 December)

Rail boxes B1 to B6 changed from BUILT, TESTED to laid, not tested (bought colour), B1/B2 box adds "cuts, joiners: not known (host)"; LOGIC label moved down clear of the box. Foot: "designed, not built" in place of "designed, nothing wired" (the hut 0 lamp wires W009 to W017 are built; test-track.toml on main).
