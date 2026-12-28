# 800 Unloader and Wall Lift at B: sources


Corrections numbering used here (file order of F-unload-order.corrections.md): C 1 coverage note; C 2 Rev H power chain (C1 behind J2); C 3 Rev H on order, none in hand; C 4 LA38 withdrawn; C 5 24 V supply not bought; C 6 beam stock not confirmed; C 7 rail heights (2300 planning); C 8 hand in the lifter 1.1 s; C 9 CLOSED hard stop 31.0; C 10 waiver asked again, brake facts; C 11 price list of 27 December; C 12 host's three wall lift conditions; C 13 lead screw alternatives; C 14 J2 and the stop relay; C 15 coordinator wiring for B; C 16 TRAIN OK unpowered.

Keys as in 801/sources.md: `F x.y` fact sheet section, `C n` corrections item (file order, 1 = coverage note), `282:` PR 282 head 16cd15d under hardware/bdt1/ (opened with git show).

## Drawing (section, heights in mm above the floor in the model)
| Fact | Source |
|---|---|
| Rail top 2400 in the model | 282:wall_lift_v2/README.md:5; F 2.2 lift numbers |
| Planning value about 2300; designer drafted two ways to lower the lift; site measurement before the C-beam is cut | C 7 (D-523, issue 173 comment of 27 Dec) |
| C-beam 973 to 2473 | F 2.2 row Rail (282:wall_lift_v2/README.md:5) |
| Track centre 193 from the wall (depth drawn schematic) | 282:pusher_test_p3/README.md:146 via F 7 conflict 11 |
| Rods 96 above the rail; room tower 118 high | 282:pusher_test_p3/README.md:140 |
| Gondola floor at the top 2411 and can centre 2444 | calculated: pick-up floor 1061 and can centre 1094 (282:wall_lift_v2/README.md:157) plus travel 1350 (F 2.2); C 7 confirms the floor 11 mm above the rail top |
| Pick-up gondola floor 1061 | 282:wall_lift_v2/README.md:157 |
| Motor 915 to 963; printed cover | 282:wall_lift_v2/README.md:38 (F 2.2 row Motor) |
| Stop pod centre 1.1 m (estimate), on the wall beside the wall lift | 282:bdt1_electronics_v3/README.md:102; F 2.4 row STOP button |
| Catch tray with two screw pegs | F 2.3 |

## Steps 1 to 6
| Fact | Source |
|---|---|
| Light beam 1 sees the can; car-in-position sensor not designed | 282:SEQUENCE.md:25-26, 50 |
| 8.5 mm at low force, to 29.5 mm at lift force; edges meet can at 11.0; roll-over 27.2 | 282:SEQUENCE.md:52; F 2.1 key numbers |
| Can rolls down the wall plate into the gondola; top beam within 3 s | 282:SEQUENCE.md:54 |
| Plates open to HOME; message to the Pi not defined; rail cut not designed | 282:SEQUENCE.md:55-56; F 4.2 row Unloader clear switch (D-744) |
| 1350 mm at 30 mm/s; last 15 mm two screw pegs roll the can over the lip | 282:SEQUENCE.md:57; F 2.2 |
| Step 6: gondola returns to the top switch and the magnet catch as soon as it is empty; the can waits in the tray; the recipient takes it and the tray beam clears | 282:SEQUENCE.md:58 ("The can waits in the fixed tray. The cart does not wait"), :59 (return "starts as soon as the cart is empty, before step 10 ends"); D-756 item 4 (lift held at the top until the tray reads empty); F 2.2 row Magnet catch |

## Assemblies table
| Fact | Source |
|---|---|
| Unloader: gantry on two 8 mm rods, one NEMA 17, one pinion between two racks, two plates; DESIGNED; motor and switches BOUGHT | F 2.1 (mechanism text and rows Stepper motor, HOME switches) |
| Wall lift: C-beam 40 x 80 x 1500, T8 screw 8 mm lead, cart, gondola, magnet catch; DESIGNED; cart and motor BOUGHT | F 2.2 rows Rail, Lead screw, Cart, Motor, Magnet catch |
| Catch tray option E: slim printed tray on the C-beam, two M5 x 60 screw pegs, light bar; PROPOSED draft; chosen on the designer's side ("owner" in the designer's files is the owner of those files) | F 2.3 heading ("owner's choice 2026-12-26") and rows; 282:README.md:76, :122 |
| Rev H boards A and B BOUGHT (on order); LRS-75-24 DESIGNED (to buy) | C 3; C 5 |
| Station firmware NOT KNOWN, not written; two bench scripts, one mechanism each | F 1.4 row "BDT-1 station firmware" |
| Stop button type and contacts set by the stop design; 4 NC proposed at B | C 4 (ES2a, ES2b with 4 NC each; review/emergency-stop-design-2026-12-25.md:25) |

## Rules table
| Fact | Source |
|---|---|
| Spring opens the plates; no spring; waiver asked again (request) | F 3.1 power-off item 1 (D-540, D-754); C 10 |
| Brake or three conditions; tray fixed (designer), drop test not run, third condition to be explained; no brake output on Rev H | D-754 (decisions.md line 551); C 10; C 12 |
| Each station stop removes its motor power directly, not through the Pi; firmware input only; stop design proposes relay contact in J2 | D-509 (decisions.md line 306); F 7 conflict 4; C 14 |
| Safe state plates open, can lowered; bench script driver off, no opening move | D-511 (decisions.md line 308); F 7 conflict 5 |
| Plates let go only onto a gondola proven at the top and empty; switches not designed | D-744 (decisions.md line 541); F 4.2 |
| Train release when unloader proven clear and rails live; TAKEN typed at the Pi only closes the order; switch and rail cut not designed | D-744; F 4.4 item 7 |
| Full tray: wall lift's own board holds the lift at the top; firmware not written; tray beam not chosen | D-756 (decisions.md line 553); F 5.1 rule line; 282:bdt1_catcher_E_screws_slim/README.md:57 |

## Foot
| Fact | Source |
|---|---|
| Nothing printed, built, wired or tested; nothing measured | F 1.4 rows BDT-1 and measured values |
| Rev H: one ESP32-S3-Zero and one TMC2209 | F 2.4 rows MCU module, Motor driver |

## Revision of 27 December (host mark on sample page 166, "BUILD IT")
| Fact | Source |
|---|---|
| KITT LINK shows B as "not built yet"; order for B accepted and held | host mark p166; F 4.4 item 4 (places file ELEV-UNLOAD-01 `exists = false`; link_order_places.py:16) |
| Step 1: price list $234.60 (CAD) = 41.00 + 164.04 + 19.75 + 9.81, before tax and shipping, plus about 170 g filament; brakes, guards, floor frames not designed, no price | corrections, "MISSING: Designer's price list of 2026-12-27" (PR 189 comment 8124401935); sum calculated |
| Step 1: 10 Rev H boards on order, none in hand | corrections, Rev H boards (issue 153 comment 8111804375) |
| Step 1: 24 V supply not bought | corrections, 24 V supply (issue 173 comment 8110654576) |
| Step 2: bench set 13 pieces, 681 g, 15 h 06 min; no motor runs before the emergency stop is finished | F 2.1 row Printed parts; F 7 conflict 7 (D-756 newer) |
| Step 3: spring, brake or the three conditions, drop test T5 | F 3.1 power-off holding; corrections D-754 conditions; F 8 items 8, 9 |
| Step 4: button and contacts from the stop design; relay contact in J2 | corrections, STOP button and J2 (issue 173; emergency-stop-design) PROPOSED |
| Step 5: station firmware, board to Pi messages, tap intake, rail cut and unloader-clear switch | F 8 items 4, 5, 11, 21 |
| Step 6: rail planning height about 2300 mm; site measurement before the C-beam is cut; wall studs | corrections, rail height (D-523); F 8 items 16, 17 |
| Foot: one 24 V main supply with buck converters; rating and model not known yet | host decision of 27 December (host marks p184, p187) |
| Removed: Assemblies table (statuses are on 801 and 803); rule row "Full tray" (on 802 and 804 step 10); TAKEN clause of train release (on 811) | |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Step 6 reordered: return first, then the can is taken (was "recipient takes the can; the gondola returns") | 282:SEQUENCE.md:58-59; D-756 item 4 |
| Marker 4 moved to the plates at the car (step 4: plates open); only marker 5 on the descent arrows | 282:SEQUENCE.md:55 (step 7, plates open) and :57 (step 9, cart lowers) |
| Foot: "Parts total (CAD)" | host mark p185 "(CAD)"; PR 189 comment 8124401935 (all four amounts in CAD) |
