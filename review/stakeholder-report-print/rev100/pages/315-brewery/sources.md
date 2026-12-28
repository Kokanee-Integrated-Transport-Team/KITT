# 315 Control Enclosure: Columbia Brewery: sources

New page (rev100, host marks on sample page 120: "PROPOSED TO BE LCOATED ON TOP OF FRIDGE", "Concept only, not approved" struck, "SHOW THE 3DP BED").

FE = branch `feature/control-enclosure`, head e4b7fd5, folder `hardware/3d/control-enclosure/` (concept of 2026-12-12). PAR = FE `params.scad`; CE = FE `control_enclosure.scad`; LP = FE `light_panels.scad`; FT = FE `../common/fan_tower.scad`; CON = FE `concept/index.html`; RM = FE `README.md`. E = rev100/facts/E-load-lift-fridge.md.

Pictures: `brewery.png`, drawn by `build_brewery.py` (copies of the host-question sheet template and block part in this folder; geometry written from PAR, CE, LP, FT). The 3D view is drawn from boxes at the model's sizes; LED colours on the panel are illustrative (EPICAC pattern not a state).

| Fact on the page | Source |
|---|---|
| Proposed on top of the fridge | host mark on sample page 120, 27 December |
| Model drawn for the test table, inside the west curve | RM line 3; CON line 196 |
| Footprint 494 x 287 mm with the annex; roof 230 mm; tower top 287 mm | CON lines 99-100 |
| Fridge cold box about 285 deep x 246 wide x 1018 high; 1268 high with the first cooling unit | E row "Cold box" (lift designer, I172 2026-12-20) |
| "Twice the width": 494 / 246 = 2.0 | arithmetic from the two rows above |
| Walls: W 402.3, D 287.4, H 229.9 (35, 25, 20 m at 1:87); wall 3; west upper band from deck_z (100) to H, so 130 | PAR scale and massing lines; CE `main_walls()` |
| Split at the pilasters | CON line 103 ("every part split to fit; joints sit behind the pilasters"); split lines not in CE: "split not set" |
| West power panel: D - 2 x post = 263.4 by deck_z - 0.4 - floor_t = 95.6, 3 thick; two halves | CE `power_panel()`; CON line 152 |
| Roof lids: x -1.5 to W/2, y -1.5 to D - 78, lid 3 + lip 8 + seams 1.2: 203 x 211 x 12; "each fits the bed" | CE `lid_west()`, `lid_east()`; PAR `rear_strip_d`, `lid_t`, `lid_lip`; CE comment "each fits the bed" |
| Rear strip (W + 3) x 79.5 x 3 | CE `rear_strip()` |
| Tower 114.9 x 114.9, H to TH - lid_t = 54.5 | CE `tower()`; PAR |
| Tower cap (TW + 2) x (TD + 2), lid 3 + lip 8 | CE `tower_cap()` |
| Light panel 114 x 114 inside a 5 mm bezel (124 x 124); plate 3 + bezel 4 = 7; prints face down | CON lines 122, 343; LP `panel_t`, `bezel_h`, `bezel_lap` |
| Retainer plate 2 mm; outline not a parameter | LP `ret_t`; CON line 339 |
| Cooling tower casing 3 x 48 + 8 = 152 long, 40 + 14 = 54 wide, max(18, 22) = 22 high; stacks rim 52, height 18; guards 52 x 1.6 | FT `ft_len`, `ft_wid`, `ft_case_h`, `ft_stack()`, `ft_guard()` with fan 40 (PAR `fan_size`) |
| PC fan grilles (80 + 8) square x 3; filter frame 80 x 80 x 3 | CE `pc_fan_grille()`; PAR `pc_fan` |
| Annex 92 x 172 x 115 | PAR (8, 15, 10 m at 1:87) |
| Downspouts: rear 40 and 230 at 16 x 12, rear 360 and east at 22 x 15; height H - 34 + 24 = 220 | CE downspout section |
| Deck 4 tiles; tile 197.8 x 140.3 x 4 | CE `deck()` (seams at W/2 and D/2); PAR `deck_t`; CON line 138 |
| Base (W + 4) x (D + 4) plus annex | CE `base()` |
| Board sleds, sizes not set | RM "Deck" line; no sled module in CE |
| Bed 220 x 220 mm, 5 mm margin | PAR `bed`, `bed_margin` |
| Print poses other than the panel | coordinator proposal (foot says so) |
| Inside: Pi 5, Mega and shield, command station, two USB hubs, supplies, power bar; power storey to 100 mm, electronics 100 to 230 mm | RM lines 3-4, "Layout"; fact sheet H 2.5 |
| 24 V main supply with buck converters; ratings and models not known | host decision of 27 December (task brief, sample pages 184, 187) |
| Not repeated from the sample: "approximately 40 printed parts" (no source found); "Concept only, not approved" (struck by the host) | |

## Fable check of 27 December

| Change | Source |
|---|---|
| Roof lids: Print "0.9 mm over margin"; foot: 220 - 2 x 5 = 210 mm usable, lid 210.9 mm deep (D - 78 + 1.5); fits the 220 mm bed only without the margin. The model comment "each fits the bed" holds only for the bare bed | origin/feature/control-enclosure hardware/3d/control-enclosure/params.scad:19, 32-33, 43 ("every part must fit inside bed - 2*margin"); control_enclosure.scad:224-232 |
| Bed 4 added: tower 114.9 x 114.9 x 54.5, wall 3, trim band 1.5 out and 4 high, printed trim down (pose proposed) | control_enclosure.scad `tower()` lines 149-155; params.scad |
| Beds 5 to 8 added: one deck tile each, 197.8 x 140.3 x 4 (cable slot and sled holes not drawn) | control_enclosure.scad `deck()` lines 307-319 |
| Bed row redrawn with five cards (beds 1 to 3 unchanged in content, titles shortened) | build_brewery.py in this folder |
| Foot: bed layout not drawn for parts 1, 2, 4, 8, 13, 14, 16, 17: split lines or outlines not designed; coordinator | host-marks-219.md, rules p120, p127, p138, p145 ("SHOW THE 3DP BED", "DO THIS FOR ANY OF OUR 3DP DIAGRAMS") |
