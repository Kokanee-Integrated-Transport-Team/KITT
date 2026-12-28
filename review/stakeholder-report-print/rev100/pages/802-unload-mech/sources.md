# 802 Unloader: Plates, Fingers and Catch Tray: sources


Corrections numbering used here (file order of F-unload-order.corrections.md): C 1 coverage note; C 2 Rev H power chain (C1 behind J2); C 3 Rev H on order, none in hand; C 4 LA38 withdrawn; C 5 24 V supply not bought; C 6 beam stock not confirmed; C 7 rail heights (2300 planning); C 8 hand in the lifter 1.1 s; C 9 CLOSED hard stop 31.0; C 10 waiver asked again, brake facts; C 11 price list of 27 December; C 12 host's three wall lift conditions; C 13 lead screw alternatives; C 14 J2 and the stop relay; C 15 coordinator wiring for B; C 16 TRAIN OK unpowered.

Keys: `F x.y` fact sheet; `C n` corrections item; `282:` PR 282 head 16cd15d under hardware/bdt1/, opened with git show (p3 = pusher_test_p3/README.md, ce = bdt1_catcher_E_screws_slim/README.md).

## End view (left)
| Fact | Source |
|---|---|
| Unloader DESIGNED, nothing printed | F 1.4; F 2.1 |
| Two 8 mm rods, 96 above the rail; four LM8LUU bushings | 282:p3:15 (F 2.1 mechanism), p3:115, p3:140; F 2.1 row Linear ball bushing |
| Steel collar on each rod, hard stop at 31.0 mm travel | C 9 (CLOSED 29.5, hard stop 31.0 from bench_kit/README.md:73); 282:p3:225 (collar on each rod) |
| Wall rack long, reaches over the track to the pinion; 625ZZ bearing behind each rack | 282:p3:115; F 2.1 row Rack back bearing |
| 8 x 90 pins, two per plate | 282:p3:114; F 2.1 row Plate pins (4 pins) |
| Wall plate edge 21.57, room plate edge 24.57 (3 higher) | 282:p3:123 |
| Can rolls down the wall plate to the wall | 282:p3:116 |
| Wall plate land end -64.2 from the track centre (drawn) | 282:p3:104 |
| Pinion 14 teeth, module 1.5 | F 2.1 row Pinion |
| NEMA 17 under the deck at 82 above the rail | 282:p3:115, p3:140 (tower deck 82) |
| Can top 87.8 when lifted; racks and beams 93 above the rail | 282:p3:116, p3:219 |
| Finger: M3 set screw, tip 0.5 above the car side rail | F 2.1 row Hold-down fingers; 282:p3:117 |
| Room carriage 118, wall carriage 113, wall carriage housings 86 (drawn heights) | 282:p3:140, p3:199 |
| Can diameter and car drawn schematic (no source value used) | foot of the page states it |

## Catch tray (right)
| Fact | Source |
|---|---|
| Option E, PROPOSED (draft) | F 2.3 rows (PROPOSED); 282:ce:3 |
| Can tips over the lip at 13.18; dome nuts at 15.0; 1.8 mm travel left | 282:ce:16 |
| Gondola: two 14 mm holes, new lip; ledge falls 2 deg to the room | 282:ce:24-25; F 2.3 row Gondola change |
| Light bar 144 x 16, 9 pixels | F 2.3 row Light bar (ce:107; lit_sensor_holders_concept/README.md:39) |
| Cradle 2.0 thick, 2 deg ramp, 45 deg stop | 282:ce:44; F 2.3 row Slim tray |
| Tray beam 33.5 above the tray floor | 282:ce:64; F 2.3 row beams |
| Two M5 x 60 pegs, 66 centres; captive nut and jam nut in the strap of the tray | 282:ce:11-14; F 2.3 row Screw pegs |
| Clamp 4 x M5 to the C-beam side; no wall holes | 282:ce:104-106, 110; F 2.3 row Clamp |
| Pinch points: entry edge up to 108 N at stall; screws; under the cart | 282:ce:59-62 |

## Plate travel bar
| Fact | Source |
|---|---|
| End block -2.0, HOME 0, HOME switch opens 1.0, IN switches make 8.5, edges meet 11.0, roll-over 27.2, CLOSED 29.5, script limit 30.5, collar 31.0 | F 2.1 key numbers (bench_kit/README.md:73); 282:SEQUENCE.md:28 (IN at 8.5) |
| Approach 20 mm/s, 12 N stall; lift 20 mm/s, 48 N stall; 56.2 N at full current | F 2.1 key numbers (bench_kit/README.md:74; README.md:97) |
| Open: back 3.0 at 10 mm/s, to HOME at 40 mm/s, driver off | 282:SEQUENCE.md:55 |
| Close 1.48 s, open 0.74 s (estimate) | 282:p3:138 |
| Model values, none measured | F 1.4 row measured values |

## Bullets
| Fact | Source |
|---|---|
| One pinion, two racks, bearing behind each rack keeps it in mesh; HOME switches open within 1.0 mm of each other | 282:p3:115; 282:SEQUENCE.md:52; 282:p3 FMEA row 15 |
| Fingers: car tips only until its side rail meets a set screw; 0.5 mm feeler | 282:p3:117; p3:194 |
| Beam 1 crossed by the carriage pins between 13 and 24 mm; read only at HOME and held closed | 282:p3:107, p3:237 |
| No spring: driver off, 3.7 N at one plate opens it, 3.3 N on a trapped hand (estimate); spring required, not designed | F 3.1 power-off item 1 (pinch:35-36); F 8 item 8 |
| Pegs roll the can over the lip over the last 15 mm; present gondola cannot be used | 282:SEQUENCE.md:57; 282:ce:27 |
| Firmware must refuse descent while the tray beam sees a can; cart driven onto a waiting can: 120 % of its moment rating | 282:ce:57, ce:74; F 6.1 row Cart driven onto a waiting can |
| Checks: 65 rows, 47 pass, 7 fail, 8 not run, 3 information; no guard | 282:ce:68, ce:58 |
| Light bar and beams type not chosen; light bar 0.54 A full white (estimate); supply not designed | 282:ce:108; F 3.1 row Light bar |

## Not sourced, left out
- Can diameter, car deck height and car width: not in any source read; drawn schematic and stated so in the foot.

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Foot: tray option E chosen on the designer's side (was "chosen by the host") | 282:README.md:76 ("The owner chose option E"); 282:bdt1_catcher_E_screws_slim/README.md:5 ("The owner's correction of 2026-12-26"); PR 282 comment 8111699171; in the designer's files "the owner" is the owner of those files, distinct from the coordinator (282:README.md:122); decisions.md has no host decision choosing option E |
| Drawing: travel bar axis drawn under the filled bars, so the two speed labels are no longer struck through | layout only |
| Drawing: "can tips over the lip" label moved to the right column; "gondola" leader starts below its label | layout only |
