# Sources, page 411 Turnout Hut: Printed Parts

New page for the host's mark on sample page 127, "SHOW THE 3DP BED", and on sample page 145, "YES. DO THIS FOR ANY OF OUR 3DP DAIGRAMS".

Picture: hutprint.png, drawn by build_hutprint.py in this folder with the WebGL code of the signal-part sheets (sheet_template.html and block_part.html, copied from review/drafts/host-questions-2026-12-25/signal-parts; the originals are not changed). Geometry from the hut's 3D model of 25 December: hut_part.html (open view: floor box [0,0,0] to [236,48,2]; long wall [0,46,2] to [236,48,92]; end walls [0,0,2] to [2,46,92]) and tower.js (outside 236 x 48, walls to 92 mm, roof trim 237.6 x 49.6 x 3 mm, slate deck 233 x 45 x 2 mm, two chimneys 14 x 12 x 5 mm; windows, doors and vents in relief up to 1.5 mm), both copied into this folder.

| Fact on the page | Source |
|---|---|
| Hut outside 48 x 236 x 97 mm, two-storey signal tower, beside the single track; PROPOSED, fit not verified | TH-56 (DEC D-736 L533; HUT hut_part.html "Proposed; fit not verified") |
| Floor 236 x 48 x 2 mm | hut_part.html, box [0,0,0]-[236,48,2] |
| Long walls 236 x 90 x 2 mm | hut_part.html, box [0,46,2]-[236,48,92] |
| End wall width not known: 44 mm between two 2 mm long walls, or 46 mm if one long wall laps it; drawn 46 mm in the picture; height 90, thickness 2 | hut_part.html (open view, track-side long wall removed: floor [0,0,0]-[236,48,2], one long wall [0,46,2]-[236,48,92], end walls [0,0,2]-[2,46,92] and [234,0,2]-[236,46,92]); tower.js (closed hut a solid 236 x 48 block, no wall joints); build_hutprint.py:20-26 (both long walls 2 mm, end walls 46 mm). Two long walls of 2 mm plus a 46 mm end wall give 50 mm, against 48 mm outside. Wall joints not designed; settled by the hut designer. Fable check of 27 December |
| Track-side wall: 9 windows, 2 doors, 4 vents in relief; one end wall with 2 windows and vents | tower.js (window, door and vent boxes; relief to y = -1.5 mm) |
| Roof 237.6 x 49.6 x 5 mm overall (trim 3 mm plus deck 2 mm); trim 0.8 mm beyond the walls | tower.js (trim box -0.8 to 236.8, deck to TH_ + 5) |
| Chimneys 14 x 12 x 5 mm, two | tower.js (boxes at x 40 and 150, y 18 to 30, TH_ + 5 to TH_ + 10) |
| 16 plugs below the floor; 10 mm shelf slot too narrow to grip them | TH-57 (HUT hut_part.html) |
| Split into 8 parts, print orientation | PROPOSED on this page (coordinator); not in a source |
| Board supports, controller mount, wall joints: size not set | Not designed (TH-10 lists bracket and box drawings as NOT KNOWN; TN-07) |
| Printer and bed size not known | No printer in finances.md, decisions.md or the fact sheets (searched 27 December) |
| Bed must take 238 mm in one direction, or parts split | Arithmetic from the model sizes above |
| One hut per turnout | TH-34 (DEC D-250, D-387, D-456) |
| Not printed, not tested | Fact sheet overall status ("No turnout hut exists") |
