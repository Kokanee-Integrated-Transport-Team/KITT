# Sources for 711-fridge-open (Fridge: Release, Failures, Not Known)

Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = corrections.

| Fact on the page | Source |
|---|---|
| Can track 24 cans, 9 ramps at 4 degrees, kicker at each turn | sheet 2.4 Can track (I172 2026-12-20 21:53) |
| Barrel 76 mm dia., 144 mm long, one pocket; 95 degrees back (load), 95 degrees forward (release) | sheet 2.4 Release barrel (I172 body) |
| LOAD: pocket up, can drops in; forward: can rolls out through door onto cart; HOME checked | sheet 5.3 steps 2, 3 |
| Outlet door about 11 g, 8 mm foam core, pushed open by the can about 0.26 N | sheet 2.4 Outlet door |
| Ramp 5 degrees; 0.31 to 0.37 m/s at the cart (est.) | sheet 2.4 Outlet ramp |
| Shaft line: 5 mm stainless extension shaft, printed pull-through cartridge, flexible coupling; NEMA 17 0.59 N.m direct, no gears; motor 63 mm out of the back; cam with HOME and LOAD lever switches, warm side | sheet 2.4 Barrel motor, Position switches, Cold box |
| Release cycle steps 1 to 5 (re-home, LOAD, HOME, stalled can, compressor off 3 to 5 min after stop and every start) | sheet 5.3 |
| Torque 1.06 / 0.70 / 0.34 N.m with 3 / 2 / 1 cans; 0.16 N.m leaving HOME with 3 cans (friction 0.3 assumed); against 0.59 holding; est. | Corr item 8 (I172 body) |
| Return stroke 0.92 N.m no friction, about 0.4 with friction; steps lost, switches re-reference | sheet 6.1 Barrel back-drive |
| Outlet door sticks: could stop a can | sheet 6.1 Outlet flap |
| Thermistor shorted or pinched: 0 V, very hot, compressor runs without stopping; open reads very cold | sheet 6.1 Thermistor |
| Relay box off on reset or broken trigger wire (requirement) | sheet 6.1 Fridge relay box |
| Can stalls in the outlet: no next cycle; sensor not chosen | sheet 5.3 step 4; N20 |
| Not known rows | sheet 8 N18, N19, N22, N23, N21, N24, N29, N28 |
| Conflicts: dispenser servo vs NEMA 17 barrel | sheet C18 |
| Cooling: Peltier draft, donor loop accepted by host, small fridge on top later, not chosen | sheet C17; 2.4 Cooling (D-377) |
| Gap about 300 mm then about 248 mm, not measured | sheet C19 |
| Capacity 3-can tester vs 24 cans; open question to the host | sheet C20; N21 |
| Concept and 3-can bench tester designed; nothing printed or tested; parked | sheet 2.4 Whole unit; 3-can bench tester |
| Box about 285 x 246 x 1018 mm high | sheet 2.4 Cold box |

## Revision of 27 December (host marks)

Title now "Fridge: Cold Box, Barrel Drive, Open Items". The release barrel side view and the release-cycle table moved to the new page 712 (host, sample page 59). No unplug warning on the page (host, sample page 60 "NO SHIT").

| Change on the page | Source |
|---|---|
| Cold box outline: 246 wide, 285 deep, 1018 high; 1268 high with the first cooling unit on top; motor 63 mm out of the back (height not stated) | sheet 2.4 Cold box (I172 2026-12-20 21:53 and 22:49) |
| Insulation XPS 25 mm walls and lift side, 50 mm back, top, bottom; PETG liner, 3 mm sheet shell | sheet 2.4 Insulation |
| Loading door clear, two 3 mm acrylic panes, magnetic gasket | sheet 2.4 Loading door |
| Outlet door about 11 g, 8 mm foam core, closes by weight, opened by the can | sheet 2.4 Outlet door |
| Barrel 76 mm dia., 144 mm long on the shaft line | sheet 2.4 Release barrel |
| Torque "why it matters": 2 or 3 cans exceed the holding torque on the return stroke; decides the 3:1 gear stage question and the barrel hold | I172 body, "Known problem" and question 1; sheet 2.4 Barrel hold |
| Tester prints in two plates, about 306 g PLA, 7 h 51 min (Bambu Studio slice); design files on the lift designer's machine, not in the repository | I172 body, "Numbers" and last line |
| Print-bed sheet not drawn: no part list or part sizes in any source read | I172 body last line; host rule "never invent a dimension" |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Torque table relabelled: return stroke, tester, 3 / 2 / 1 cans, no friction 1.06 / 0.70 / 0.34 N.m; leaving HOME, tester, 3 cans, friction 0.3, 0.16 N.m; return stroke, full cold box, worst case, no friction 0.92 N.m; with friction about 0.4 N.m; all est. | I172 body "Known problem" and "Numbers"; I172 comments 2026-12-20 21:53 ("Back stroke torque with a full box: worst case (no friction) 0.92 N.m") and 22:49 ("0.92 N.m against 0.59 N.m holding; about 0.4 with friction") |
| Torque "why it matters" now names the full cold box as well as the tester | same |
| Insulation: 25 mm on the wall side and the lift side (two faces), 50 mm back, top and bottom | I172 comment 2026-12-20 22:49 ("25 mm on the wall and elevator sides ..., 50 mm on the back, top and bottom") |
| Not known table: "Why it matters" column (host, sample page 50). Cooling unit statement required before any build: D-377 as quoted in I172 comments (07:04 UTC 2026-12-21 and later). Barrel hold required before link and live tests: I172 Ron comment (D-540, D-671). Relay box and thermistor pin: compressor switching and the sensor fault check (D-437 in I172). Can size and capacity size the box and the track: I172 body question 3. Box sized to the measured gap: I172 riley316 comment 2026-12-27 ("it will be sized to the measured gap"). Time to deliver a can sets how early the can is ordered: waiting-with-can.md section 9 ("Fridge to AT WAIT takes about 31 s (E), of which 10 s for the fridge are a guess"; CAN at T minus 80 s). 120 V outlet: supply to the cooling unit (sheet 3.1 compressor row) | as listed |
