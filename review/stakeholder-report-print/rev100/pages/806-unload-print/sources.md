# 806 Unloader and Wall Lift: Printed Parts: sources (new page, 27 December)

Host marks: p120, p127, p138 "SHOW THE 3DP BED"; p145 "YES. DO THIS FOR ANY OF OUR 3DP DAIGRAMS" (host-marks-219.md, rules for the whole report).

Keys: `B:` = branch `member/riley316/bdt-1-delivery-terminal` (PR 282 head), path prefix `hardware/bdt1/`, opened with git show on 27 December. `F` = fact sheet F-unload-order.

## Pictures (bed-1.png to bed-4.png, drawn by bed.py in this folder)
| Fact | Source |
|---|---|
| Part meshes | B: pusher_test_p3/stl/*.stl (12 bench parts); B: wall_lift_v2/stl/top_mount.stl, bottom_mount.stl, motor_cover.stl (copies in stl/) |
| Plates 1 to 3: part positions on the 256 x 256 bed, print pose, setting gauge turned 90 degrees | B: bdt1_bench/bench_check.json "layout" (copy in this folder); STL extents match the layout boxes within 0.05 mm (bed.py check output) |
| Wall lift plate: arranged for this page, 12 mm apart; the designer's 3MF has its own layout | B: wall_lift_v2/README.md "Printed parts" (one plate); positions not given in the README |
| Bambu X1 Carbon, 256 x 256 bed, PLA, no supports | B: bdt1_bench/README.md "Files", "Print settings" |

## Captions and table
| Fact | Source |
|---|---|
| Plate 1 169 g, 3 h 53 min; plate 2 300 g, 6 h 45 min; plate 3 212 g, 4 h 28 min; total 13 pieces, 681 g, 15 h 06 min | B: bdt1_bench/README.md "Plates"; F 2.1 row Printed parts |
| Wall lift v2: 110.0 g, 3 h 49 min, grey ASA | B: wall_lift_v2/README.md "Printed parts"; F 2.2 row Printed end mounts |
| Sizes of parts 1 to 12: layout box x, y and high in print pose | B: bdt1_bench/bench_check.json; parts.json (this folder) |
| Sizes of parts 13 to 15 | B: wall_lift_v2/README.md "Printed parts" table (same as the STL extents) |
| Print orientations 1 to 12 | B: bench_check.json field "printed"; bdt1_bench/README.md "Print settings" |
| Print orientations 13 to 15 | B: wall_lift_v2/README.md "Lies on the bed" |
| Pinion module 1.5 | F 2.1 row Pinion |
| Other parts: room tower v3 117 x 217.2 x 84 (STL extents), 185.8 g | F 2.1 row Room tower v3; B: bdt1_electronics_v3/stl/tower_v3.stl |
| Stop pod 48.8 x 48.8 x 60.4, 40.3 g | F 2.4 row STOP pod (elec_v3/README.md:105, :185) |
| Sensor brackets 91 g; size not set | F 2.2 row Sensor brackets |
| Catch tray 205 x 166 x 85, about 171 g, draft, not sliced | F 2.3 row Slim tray |
| Peg test piece about 39 g | F 2.3 row Peg test piece |
| Gondola and hanger on hold | F 2.2 row Gondola and hanger |
| Order station case rev 4, face about 90 x 140 | F 2.5 row Case rev 4 |
| Electronics v3 replaces the bench room tower | F 2.1 row Room tower v3 |
| Status DESIGNED: print files, nothing printed | F 1.4 row BDT-1 |

## Order
New folder: to be added to order.py after 803-wall-lift as ('Beer-Handling Equipment', '806-unload-print', 'Unloader and Wall Lift: Printed Parts'), landscape.

## Revision after the Fable check (27 December): beds of the other print files
Host marks p120, p127, p138, p145: every 3D-printed part gets its print-bed layout.

| Fact | Source |
|---|---|
| Beds bedx-elec-1 to 4, bedx-sens-1 and 2, bedx-bos-1 to 3: drawn by bed2.py from the designer's Bambu Studio projects, each build item at its own transform, plate from Metadata/model_settings.config, moved into its plate (grid 1.2 bed widths apart); every part checked on the 256 x 256 bed (bed2.py output, beds2.json) | 3mf/GLACIER_ELECTRONICS_V3_PRINT_THIS.3mf = PR 282 head 16cd15d hardware/bdt1/bdt1_electronics_v3/; 3mf/SENSOR_BRACKETS_PRINT_THIS_FIXED.3mf = 16cd15d hardware/bdt1/sensor_on_cbeam_print/; 3mf/BOS-1_rev4_PRINT_THIS.3mf = PR 189 c06d8f42 hardware/bos1/housing/rev4/bambu/ |
| Electronics v3, grey PLA: 1 rack 26.1 g, 48 min; 2 deck tray and 2 pegs 22.0 g, 49 min; 3 room tower v3 185.8 g, 4 h 9 min; 4 stop pod 40.3 g, 46 min; total 274.2 g, 6 h 32 min | 282:bdt1_electronics_v3/README.md:180-188 |
| Room tower v3 117 x 217 x 84 | STL extents (bed2.py: 117.0 x 217.2 x 84.0) |
| Stop pod sized for the LA38 (withdrawn) | 282:bdt1_electronics_v3/README.md:105 ("Inside depth 55 (EST for the LA38)"); C 4 |
| Sensor brackets: plate 1 grey ASA, 18 parts, 85 g, 3 h 23 min; plate 2 white PLA, 2 lamps, 6 g, 13 min; total 91 g, 3 h 36 min | 282:sensor_on_cbeam_print/README.md:33-38; part count from the 3MF plate 1 |
| Order station case rev 4: sheet 1 front plate 51 g white, 43 g blue, 206 min; sheet 2 reader carrier 19 g, 24 min; sheet 3 back box, white, 83 g, 94 min | PR 189 c06d8f42 hardware/bos1/housing/rev4/README.md:5-9 |
| Catch tray and peg test piece: not sliced, so no bed layout | 282:bdt1_catcher_E_screws_slim/README.md:3; test_piece/README.md:3, :35 ("Slicing NOT RUN"); masses F 2.3 |
| Gondola and hanger on hold | F 2.2 row Gondola and hanger |
| Removed: table "Other printed parts at B" (its rows are now the captions above); "Why" bullet moved to the lead | |
