# 606 Barrier Arms at the Lifts: sources

BAD = C:review/stakeholder-report-print/study/arms-design/barrier-arms-design.md (third version, 25 December, proposed). BKD = .../backing-design/backing-design.md. Fact sheet = rev100/facts/D-detection.md.

| Fact on the page | Source |
|---|---|
| Pivot 88 mm from the track centre, wall side, 16 mm above the rail; tip 25 mm past the centre | BAD section 6 first line |
| Blade 113 mm (113 x 3 x 1.2) | BAD section 6 printed parts table |
| Bending neck 46 to 61 mm from the pivot | BAD section 6 "Bending neck" |
| Three red lamps at 6, 22, 38 mm from the tip | BAD section 2 table (arm lamps) |
| Shield discs, quarter circle, r 45 mm | BAD section 6 "Shield" |
| Raised 85 degrees | BAD section 2 table (raised angle) |
| "Up" switch closed from 75 degrees (12 V, 42 mA); "down" closed below 3 degrees | BAD section 5 per-arm table; fact sheet H87 |
| Down: 16 mm above the rail | BAD section 2 table (height when down) |
| Train outline 45 x 80 mm | BAD section 6 "Clearance" |
| Tray edges 30 mm from the track centre, 12 mm high | BAD section 6 "Tray"; printed parts table |
| Beam under the blade; 10 mm above the rail; blade covers it | BAD section 5 per-arm table ("Beam across the track under the blade"); BKD section 8 ("Arms design: beams at 10 mm, with a tab on the blade that covers them"); fact sheet H68 |
| Bungalow 34 x 30 x 36 mm, hides the servo; servo Adeept AD002 | BAD section 2 table; section 6 table; fact sheet H86 |
| Servo feed: 12 V node, K-ARM, K-R1 rest, K-R2 rest, two 5 V converters, gates, servos; node fuse 2 A | BAD section 5 circuit and "Power"; fact sheet P13 |
| K-ARM coil from clear line 1 after T1 and SR-3 | BAD section 5 circuit (line 1 branch) |
| Stop button or frozen program drops K-ARM; arm stays where it is | BAD section 5 K-ARM bullet; D-662 (fact sheet C19) |
| Rails live only with both "up" switches closed | BAD section 1 item 6; fact sheet L54 |
| Arm signal: two-head mast, red over red = stop, red over steady yellow = restricting | BAD section 5 per-arm table |
| Node A pins 65 of 65, none spare; node B 63, 2 spare | BAD section 5 pin table text |
| Plan: arms 0.45 m (A), 0.48 m (B) from the can's place | BAD section 3 table; fact sheet H85 |
| Cuts at 1.00 m each side (backing design), not decided | BKD:18; fact sheet C21 |
| Timing at A (45 s lift stop, pulled): 0 raise, 6 to 7 up, 16 RELEASE, rails live 16.5 to 19.5, 52.2 car in place, 52.5 HOLD and arms start down, 88.2 arms rise after S1 and S2 seen open, 97.2 machine clear and RELEASE, 117.8 HOLD arms down in 10 s | BAD section 4.2 table (new timing column); fact sheet S70-S77 |
| 20 s stop decided: arms fully down under 2 s; shortest stop about 19.6 s | BAD section 4.2 last bullet; fact sheet S78; D-811 |
| Four arms A-1, A-2, B-1, B-2 at both ends of the dead rails, Phase 1, decided | D-651; D-758; fact sheet H85 |
| Servo only, stays where it is on a power cut, decided | D-662 |
| Design PROPOSED; 8 servos BOUGHT | fact sheet H86 (D-687) |
| Faults: stuck up FAULT, no beer; half way FAULT after 8 s up or 14 s down; "down" with beam clear = blade missing | BAD section 7; fact sheet F28 |
| "Up" switch stuck closed: not covered by wire; found by the program when that arm is down | BAD section 7; fact sheet F29 |
| Power cut with arms at B down: stay across the main track; loop stands until RESET B | BAD section 7; fact sheet F30 |
| Rest position at B: decided down by default vs design rests up, not settled | fact sheet C17 (D-639; BAD:14, 60) |
| Time limit: decided 60 s up per raise vs design 47 s of live rails | fact sheet C18 (D-656; BAD:214-217) |
| Foot: 6 s up, 10 s down, like a Canadian crossing gate | BAD section 1 item 2 |
| Foot: dead rails remain the barrier; the arm shows it | BAD section 1 item 4 |
| Foot: at most 0.5 N down, 5 N up (decided) | D-758 (cites D-646) |

Left as not known: whether the unpowered servo holds the arm (bench T1, lift designer, N27) is not stated on the page; nothing else.

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

The page was redrawn from a 3D sheet built in this folder: `sheet/build_arms.py` (from study/signal-parts/arms_part.html of 25 December, copied as `sheet/arms_part_orig.html`; template, block_part.html, can.js and tower.js copied from drafts/host-questions-2026-12-25/signal-parts), rendered by `sheet/shot.py` to `sheet/arms.png`.

| Change | Source |
|---|---|
| Whole scene mirrored across the siding: arm, signal, lamps, sign and equipment hut on the aisle side; main track on the wall side | host mark p91 "THIS STUFF NEEDS TO BE ON THE EDGE SIDE SO PEOPLE CAN SEE IT. REVISE."; page says "as read from the host's mark of 27 December; to be confirmed" |
| Signal drawn from boxes (base, 3 mm mast, two-head housing, red over red); the original STL masts are not on disk | BAD section 5 (standard two-head mast, red over red = stop) |
| Opened equipment hut: servo AD002, hub 20 dia. x 12 mm with switch cams and stops, soft spring 6 to 17 mN m, UP switch closed from 75 degrees, DOWN switch closed below 3 degrees, servo plug 3-pin 0.33 mm2 (22 AWG), switch cables 0.20 mm2 (24 AWG), lamp wires enamelled 0.1 mm (38 AWG), cables to the zone node up to 1 m | host mark p91 "SHOW INSIDE THIS"; BAD section 5 (per-arm table, wire table), section 6 (printed parts table, force table) |
| Servo drawn 27 x 22 x 11 mm, marked not verified | drafts/test-oval-2026-12-24/oval-E-build.md:199 (22 x 11 x 27 mm on one seller listing, UNVERIFIED) |
| Arrangement inside the hut, switch type and the fit of servo and hub in 34 x 30 x 36 mm: not designed / not checked (said in the foot) | BAD section 6 gives only the hut size and part list |
| Bullets: rails live only with both UP switches and machine clear; servo power via K-ARM and K-R rest contacts; timing (rise 20 s ahead, up in 6 to 7 s, down in 10 s, up again 9 s before the machine is clear, 20 s stop: under 2 s down); faults; not settled items | as the first draft rows (BAD sections 1, 4.2, 5, 7; fact sheet S70-S78, F28-F30, C17, C18); "9 s before" = 97.2 - 88.2 s (BAD 4.2) |
| "At A this puts the beer siding on the aisle side of the main track" | consequence of the mirrored drawing; BAD section 6: tip reaches 25 mm past the centre toward the next track at 61 mm centres |
| Removed: the 2D end view, the K-ARM ladder and the plan at A; their numbers moved to the foot (0.45 m and 0.48 m, blade 113 mm, pivot 88 mm, 16 mm, 85 degrees, 0.5 N and 5 N) | as the first draft rows above |

## Fable check of 27 December

| Change | Source |
|---|---|
| Clear lines referred to by page title "(page Dead Rails and Run-On at A and B)" instead of "(previous page)": in the report order 606 comes before 604 and 605 | rev100/order.py lines 39 to 41 |
| Sentence "At A this puts the beer siding on the aisle side of the main track" removed (no source places the siding); now "Side of the main track for the siding at A: not known yet; host to confirm" | BAD section 6 first line (pivot on the wall side); host-marks-219.md p91 |
| Key 15 now "Main track, 61 mm (2.4 in) centres; side as drawn, TBC" (was "wall side") | as above |
| Callout 11 leader now ends on the beam post under the blade (scene point 3.4, 36, 12 in the unmirrored frame), no longer on the lower signal head | BAD section 5 per-arm table (beam under the blade); posts drawn at (3.4, 36) and (-3.4, -36) in arms_part_orig.html |
| Callout 2 bubble moved off the sign face, below right, leader to the sign edge | drawing fix only |
| Bullet font 12.4 to 12.2 px so the longer wording fits above the foot | layout only |

Not done here: print bed and parts list of the eight printed arm parts (host marks p120, p127, p138, p145; BAD section 6 printed parts table). No room on this page; a new page needs a folder and an order.py entry, and the report is at its 100-page limit.
