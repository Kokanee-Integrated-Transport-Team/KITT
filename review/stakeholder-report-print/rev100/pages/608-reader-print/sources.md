# 608 Tag Reader Cover: Print Bed and Parts: sources

New page for the host marks of 27 December (rev100/host-marks-219.md): p120, p127, p138 "SHOW THE 3DP BED", p145 "YES. DO THIS FOR ANY OF OUR 3DP DAIGRAMS"; p153 and p154 (clouded: broken pictures of the cable route and the cover).

SCAD = sheet/reader_cover.scad, a copy (unchanged) of review/drafts/host-questions-2026-12-25/signal-parts/reader_cover.scad ("DRAFT, nothing printed yet"). The exploded view and the print bed are drawn by sheet/build_cover.py from the SCAD parameters and rendered by sheet/shot.py to sheet/cover.png. RF2 = review/drafts/host-questions-2026-12-25/signal-parts/rfid2.png (reader installation sheet of 25 December, built by build_rfid.py from rfid2_part.html).

| Fact on the page | Source |
|---|---|
| Board 42.7 x 40.4 x 4.0 mm, "maker's guide, UNVERIFIED" | SCAD line 3; fact sheet H34 |
| Gap 0.5 mm, wall 1.6 mm, floor 1.0 mm, lid 1.0 mm, cable notch 8 mm | SCAD lines 4, 5 |
| Tray 46.9 x 44.6 x 5.5 mm | calculated: 42.7 + 2 x 0.5 + 2 x 1.6 = 46.9; 40.4 + 1 + 3.2 = 44.6; floor 1.0 + (4.0 + 0.5) = 5.5 |
| Lid 46.9 x 44.6 mm plate 1.0 mm, 2.6 mm with clip tabs (tab 1.0 x 11 x 1.6 mm, bead 0.9 mm) | SCAD module lid() |
| Closed box 6.5 mm | SCAD line 9 comment (floor + h_in + lid = 6.5 mm) |
| Tray floor down; lid plate down, tabs up | SCAD: tray and lid built from z = 0 upward (print pose) |
| 6 mm between parts | SCAD last line (lid placed out[0] + 6 beside the tray) |
| Plate drawn with 3 sets, 100 x 146 mm | layout choice on this page; 99.8 = 46.9 + 6 + 46.9; 145.8 = 3 x 44.6 + 2 x 6 |
| Plain PETG or PLA; no carbon- or metal-filled filament, no screws: metal weakens the reading | SCAD line 7 comment |
| Measure one board, then change the board line | SCAD line 2 comment |
| 15 readers BOUGHT (ordered) | fact sheet H33 (D-409, D-410, D-687; FIN:26) |
| Printer and bed size not chosen | no source names a printer or bed size |
| Insulation: reader wired straight to the controller with no isolation; cover keeps rails, loose conductors and screws off the board | build_rfid.py ROWS, "Cover" row (rfid sheet of 25 December) |
| Cover puts the antenna 1.5 to 3 mm deeper (estimate) | RF2 foot |
| Bench step: read through cork, tie and rail at 21.5 mm with metal behind the tag | fact sheet S95 (TOS:933, step 13) |
| Pocket 7 mm deep in the shelf, below the cork (proposed); depth not confirmed: detection designer with the track-support designer | RF2 "Why there is cork" card; fact sheet N17 (pocket depth not known, lead) |
| Cable below the shelf: one 8 mm hole, clips, up into the hut; 50 mm from track wires, crossing at right angles; above the shelf only where it cannot be drilled | RF2 comparison table ("Way of the cable", "Track power", "Use it") |
| Repair: cable from below on a step, reader from above with the track lifted | RF2 comparison table ("Repair at 2.3 m") |
| Cable route picture | crop of RF2, "Underneath" panel; its heading (which says "our advice") is cut off |

Not on the page: the clip groove diameter 1.2 mm (SCAD), too small to matter for the print plan.

## Fable check of 27 December

| Change | Source |
|---|---|
| Exploded view: Tray leader now ends on the outer face of the tray wall (front wall, near the left corner), label moved clear of the part to the lower left; Cable notch leader now ends in the notch beside the cable (was on the cable), label moved right | sheet/build_cover.py lb() lines; page-1.png checked |
| Pocket depth: "coordinator with the track-support designer" (was "detection designer ..."): page 607 shows every detection designer item as coordinator; one role name on both pages | facts N17; 607 sources.md role mapping |
