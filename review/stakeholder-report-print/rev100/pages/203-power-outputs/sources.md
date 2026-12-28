# Sources: 203-power-outputs (Track Outputs, Feeders and Rail Cuts)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md.

| Fact on the page | Source |
|---|---|
| Plan: T1 NW, T2 NE, T3 SE, T4 SW; B3 north main, B4 north bypass (A1); B5 south main, B6 south bypass (A2); B1 west curve with T1, T4 and B2 east curve with T2, T3 (CS-MAIN); programming track at table centre | OV 2.1 plan (lines 66-81) and 2.2 table (lines 94-101) |
| Programming track 0.3 m (1 ft) | OV 2.2 table (PROG row) |
| Cuts: both rails at each end of B3 to B6 just past each frog on the straight side; 8 locations; each a boundary between CS-MAIN and a booster output; B1 never touches B2 | OV:83 |
| Feeder points: B1 west end, B2 east end of the centre line; B3 to B6 mid-straight | OV 2.2 table |
| CS-MAIN = command station track A; A1 = booster track A; A2 = booster track B, plug out; CS-PROG = command station track B | P-04 to P-07; OV 2.2 |
| A2 plug out until the south-straight shorts are fixed | P-07; D-323 |
| BD20 on the red leg of each block feeder, feeder passed once | H-49; C-11; INS:73-74; OV:402 |
| TS-MAIN: 6-way, two joined screws per position, one wire per screw; pos 1 J101 red / west arm red; 2 east arm red / 1.8 kohm; 3 free; 4 J101 black / west arm black; 5 east arm black / RailSync black; 6 isolated: 1.8 kohm / RailSync red; red comb 1 to 3, black comb 4 and 5 | H-39; OV 6.1 TS-MAIN table (lines ~428-437) |
| Feeder chain: arm 1.31 mm2 (16 AWG); tee = insulated splice for three 16 AWG; feeder 0.52 mm2 (20 AWG) 0.3 m (E) | H-42, H-45, H-47; P-04; OV:148, 151, 153 |
| Tap: bus end, 6-way tap strip; 32 mA fast fuse 5 x 20 mm glass, 250 V AC, red leg; 2 x 510 ohm (one per leg); 0.33 mm2 (22 AWG) twisted pair under 0.5 m; 13.3 to 14.0 mA in service | H-41, H-43, P-09; OV:147, 149, 349, 398 |
| 510 ohm resistors flameproof type | OV 4.6 tap-fuse row ("which is why the resistors are the flameproof type") |
| Tap current calculated from 15 V across 1,020 ohm, without the fuse | OV 4.6 ("(15 - 1.45) / 1020 = 13.3 mA ... These figures are without the fuse") |
| CS-MAIN tail 0.82 mm2 (18 AWG), 0.15 m, only if 16 AWG with ferrule does not enter the plug | H-46; OV:152, 439 |
| CS-MAIN arms 1.31 mm2 (16 AWG) pair, 2 x 2.45 m (E); trip 3000 mA draft | P-04; OV 6.1 bus lengths; OV:307 |
| A1, A2 buses 1.31 mm2 (16 AWG) pair, 1.7 m each (E), mid-straight then west and east; trip 2000 mA draft | P-06, P-07; OV 6.2 (J101 row); OV 6.1 bus lengths |
| Feeder wire BOUGHT (20 AWG wire on the host's expense list); cable rating to be read | corrections (finances.md section 4: "20 AWG wire, $24.62"); H-47; D-566 |
| Programming J103 to TS-PROG to track, 0.52 mm2 (20 AWG) pair 1 m (E), 250 mA idle trip | P-05; OV:422; H-12 |
| Taps and RailSync 0.33 mm2 (22 AWG) twisted, under 0.5 m; tap fuse part not selected | P-08, P-09, H-43 (U-46); OV:149-150 |
| Frog: 0.82 mm2 (18 AWG), from curve-block feeders on the track side of the BD20 to node relay sockets; protected by the track output trip | P-10; INS:114-121; OV:153 |
| Strips, tap strips, resistors, bus wire: DESIGNED (TO BUY) | H-39 to H-46 |
| Phase rule: red = inner rail, black = outer, every block; a swapped pair shorts at each gap | P-28; INS:66-68; OV:85 |
| Short-circuit loop CS-MAIN at 3000 mA: 2.50 ohm or less = 15 V / 6 A; DRV8874 trip 6 A minimum; rail resistance unverified, coin test | P-18; H-06; OV:353 |
| Full size draft: bus 14 AWG pair, 16 AWG tail under 0.3 m into the plug; feeders 20 AWG under 0.3 m every 1.5 m; drop rule 1 V at trip current | H-54, H-55, P-40; FS:452-461; C-15 |
| Eight relay contacts to A and B, at Omron 0.1 ohm limit lose 2.4 V at 3 A, 1.6 V at 2 A | P-41; LH:697-710 |
| Reversing sections proposed: Windermere 11.4 m gap to gap, Port 30.2 m; gaps W-G1 to W-G4, P-G1 to P-G4 (Phase 3); fed by an output in MAIN_AUTO, swaps polarity after an overload | H-65, H-66, H-67, P-39; TD:25-26, 62-84, 279-310 |
| Insulated joiners 16 + spares, in hand or not not known | H-50; OV:155 |
| BD20 count 4 in hand, 3 more bought | H-49; C-12; D-697; D-737 |
| 14 AWG = 2.08 mm2; 16 = 1.31; 18 = 0.82; 20 = 0.52; 22 = 0.33; m to ft conversions | standard conversion |

Not sourced, left as not known: whether the insulated joiners are in hand; rail resistance; frog wire length; tap fuse part.
