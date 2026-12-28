# 508-signal-print: sources

New page (host marks p138 "SHOW THE 3DP BED", p145 "YES. DO THIS FOR ANY OF OUR 3DP DAIGRAMS").

How the pictures were made: `turnout_signal_masts.scad` (MASTS) and `block_lights.scad` (BL4) copied into this folder from `review/drafts/host-questions-2026-12-25/signal-parts/`; each print part exported with OpenSCAD (`openscad -D part="..."`) to `stl/`; `build_print.py` moves each part to its layout point on the bed and draws both beds with the WebGL code of `sheet_template.html` (copied here); Edge renders `print.html` to `print.png`; `page.py` crops it. `sizes.json`: the STL bounding boxes.

| Fact on the page | Source |
|---|---|
| 16 parts per turnout on 150 x 110 mm | F028 (CH60:13); the bed layout itself drawn for this page |
| Parts and counts: housing2 x1, housing1 x2, cover2 x1, cover1 x2, mast_high x2, mast_low x1, foot x3, base x3, a_plate x1 | F018 to F026; MASTS header "Parts: housing1 housing2 cover1 cover2 mast_high mast_low foot base a_plate" |
| Sizes in print pose (8.6 x 51.9 x 12.4, 8.6 x 26.8 x 12.4, 8.6 x 51.9 x 2.1, 4 x 4 x 52.5 / 22.5, 16 x 38 x 6, 16 x 22 x 15, 8.6 x 8.6 x 4.2 mm) | STL bounding boxes, `sizes.json` (exported here from MASTS) |
| Print poses: housings rotated 90 degrees about x (open back down, hoods up); foot upside down; masts upright with a 5 mm brim; A plate face down; base and covers flat | MASTS lines 93 to 101 (part export transforms) and header "Print the masts with a 5 mm brim" |
| Block light print parts: head, cover, sign, case; mast_low (test table) or mast_high (shelf at 2.3 m) and base from MASTS | BL4 header line "Print: head, cover, sign, case. From turnout_signal_masts.scad: mast_low (test table) or mast_high (shelf at 2.3 m), base"; F058, F059 |
| Block light sizes 60 x 17.5 x 12.4, 60 x 12 x 2.1, 38 x 9.4 x 1.2, 18.2 x 24 x 15 mm | STL bounding boxes, `sizes.json` (exported here from BL4) |
| Head "open back on the bed, lights up"; case upside down | BL4 part export lines |
| 120 x 70 mm block light bed | layout drawn for this page (all six parts inside it) |
| LEDs 5 mm, model NOT KNOWN; CAD uses a common size, measure one first | F030, F031 |
| Both drafts DESIGNED, not printed, not test-fitted | F018 to F027, F058 |
| Number of block light fixtures not decided | F292 |

## Revision after the Fable check of 27 December

| Change on the page | Source |
|---|---|
| Bed sizes in inches to 0.01 in, as every other size on the page: 150 x 110 mm = 5.91 x 4.33 in; 120 x 70 mm = 4.72 x 2.76 in (were rounded to 6 x 4 and 5 x 3 in) | arithmetic (mm / 25.4); build_print.py lines 31 and 35 (bed sizes) |
