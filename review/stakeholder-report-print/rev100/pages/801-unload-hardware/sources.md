# 801 Unloader and Wall Lift: Hardware, Power and Logic: sources


Corrections numbering used here (file order of F-unload-order.corrections.md): C 1 coverage note; C 2 Rev H power chain (C1 behind J2); C 3 Rev H on order, none in hand; C 4 LA38 withdrawn; C 5 24 V supply not bought; C 6 beam stock not confirmed; C 7 rail heights (2300 planning); C 8 hand in the lifter 1.1 s; C 9 CLOSED hard stop 31.0; C 10 waiver asked again, brake facts; C 11 price list of 27 December; C 12 host's three wall lift conditions; C 13 lead screw alternatives; C 14 J2 and the stop relay; C 15 coordinator wiring for B; C 16 TRAIN OK unpowered.

Keys: `F x.y` = fact sheet rev100/facts/F-unload-order.md section and row; `C n` = corrections file item n (in file order, 1 = coverage note); `282:` = PR 282 head 16cd15d, path under hardware/bdt1/ (opened at that commit with git show); `160:` = PR 160 Rev H README (via the sheet).

## Supply chain (column 1)
| Fact on page | Source |
|---|---|
| Mains outlet, circuit, breaker NOT KNOWN; cord and fuse not known | F 3.1 row "Mains to the 24 V supply"; F 8 item 1 |
| 24 V supply Mean Well LRS-75-24, 75 W, open frame, to buy, status DESIGNED (not bought) | C 5 (riley 27 Dec: "not in hand", price list "24 V 75 W LRS-75-24"); F 2.4 row 24 V supply (open frame) |
| P1 2 x 0.52 mm2 (20 AWG) thin wall, 600 mm | 282:bdt1_electronics_v3/README.md:152; F 3.1 row "24 V supply to terminal strip"; AWG to mm2 from F 3 preamble |
| Terminal strip, 24 V star point, DESIGNED; branch fuse not known | F 2.4 row Terminal strip; F 3.1 ("NOT KNOWN at the strip"); F 8 item 3 |
| A1 2 x 0.52 mm2 (20 AWG), 150 mm to board A J1 | 282:bdt1_electronics_v3/README.md:130 |
| B1 2 x 0.52 mm2 (20 AWG), 140 mm, twisted, to board B J1 | 282:bdt1_electronics_v3/README.md:142 |
| Stop button 2 NC, contact 1 to board A J6, contact 2 to board B J6 | 282:bdt1_electronics_v3/README.md:110-113 |
| LA38 withdrawn; button type set by the stop design; PROPOSED | C 4 (issue 173 comments of 27 Dec) |
| S1 4 x 0.20 mm2 (24 AWG), 1730 mm | 282:bdt1_electronics_v3/README.md:151 |
| Main computer: messages, heartbeat, link not defined | 282:SEQUENCE.md:76-77; F 4.1 row "Link to the Pi"; F 8 item 5 |
| USB-to-serial adapter model not named (BDT link) | F 4.1 row "Link to the Pi" (J5, ISO7742DWR, adapter; no model in any source) |

## Board A
| Fact | Source |
|---|---|
| Rev H, BOUGHT; 10 on order for the project, none in hand | C 3 (10 Rev H on order, none in hand; ordered counts as BOUGHT per F status definitions) |
| J1 -> F1 3 A slow-blow -> D1 reverse diode -> VIN | F 3.1 row "Strip to board A J1"; C 2 (corrected chain) |
| VIN -> U1 buck to 5 V: Zero, fan, sensors | C 2; F 3.1 rows "Board logic", "Fan", "Beam pairs" |
| VIN -> J2 link plug A3 -> VM -> C1 and driver | C 2 (C1 behind J2 on VM); 282:bdt1_electronics_v3/README.md:132 (A3 link plug) |
| ESP32-S3-Zero, BOUGHT | F 2.4 row MCU module (at least 1 on hand) |
| STEP GP6, DIR GP5, EN GP4 (EN active low) | F 4.1 row STEP, DIR, EN |
| UART GP43 to driver, write only | F 4.1 row TMC2209 UART |
| TMC2209 stepper driver, DESIGNED (to buy) | F 2.4 row Motor driver; C 5 ("nothing ordered except Rev H") |
| Vref trimmer sets the highest current | F 3.1 row "Motor current setting" |
| J6 STOP, GP44, closed = run | F 4.1 row STOP |
| J3 MOTOR, A2 4 x 0.33 mm2 (22 AWG), 80 mm | 282:bdt1_electronics_v3/README.md:131 |
| NEMA 17 lifter motor BOUGHT | F 2.1 row Stepper motor |
| J21 IN1 GP13, A5 2 x 0.13 mm2 (26 AWG) 200 mm, HOME room BOUGHT | F 4.1 row HOME room; 282:bdt1_electronics_v3/README.md:134; F 2.1 row HOME switches |
| J22 IN2 GP12, A6 6-core 0.08 mm2 (28 AWG) 580 mm, HOME wall | F 4.1; 282:bdt1_electronics_v3/README.md:135 |
| J23 IN3 GP11, A7 2 x 0.13 mm2, 240 mm, IN room option DESIGNED | F 4.1; 282:bdt1_electronics_v3/README.md:136; F 2.1 row IN switches |
| J25 IN5 GP9 after JP3 cut, A8 in the A6 cable 590 mm, IN wall option | F 4.1; 282:bdt1_electronics_v3/README.md:137 |
| J24 IN4 GP10, emitter J8 pin 1; A9 in A6 cable, A10 2 x 0.13 mm2; Beam 1 BOUGHT | F 4.1 row Beam 1; 282:bdt1_electronics_v3/README.md:138-139; F 2.1 row beam 1 (pairs on hand) |
| J9 LED2 GP3, on = HOME and idle; A11 3 x 0.08 mm2 (28 AWG), 560 mm; train side place NOT KNOWN | F 4.1 row OK / TRAIN OK; 282:bdt1_electronics_v3/README.md:140; F 8 item 10 |
| Unloader-clear switch and rail cut at B not designed | F 4.2 row "Unloader clear switch" (D-744); F 8 item 11 |

## Between the boards
| Fact | Source |
|---|---|
| "At top and empty", 2 wall lift switches to the unloader, not designed | F 4.2 row "At top and empty" (D-744) |

## Board B
| Fact | Source |
|---|---|
| Rev H board B BOUGHT (on order) | C 3 |
| J6 STOP GP44, own pair B6 | F 4.2 row STOP |
| Same power chain and MCU as board A | F 9.2 ("same power chain as board A") |
| J1 24 V from B1 | 282:bdt1_electronics_v3/README.md:142 |
| J2 link plug B9 kept; a cut on STOP not advised without a brake | 282:bdt1_electronics_v3/README.md:115, 119, 150 |
| STEP GP6 (PWM), DIR, EN | F 4.2 row STEP |
| hold 0.15 A while a can is aboard | F 2.2 lift numbers (282:wall_lift_v2/README.md:73); 282:wall_lift_v2/README.md:77 rule |
| J5 via ISO7742 isolator to Pi | F 4.1 row "Link to the Pi" (160:README.md:16, 36) |
| J7 fan 5 V, Q1 on GP9; with JP3 changed the fan runs all the time | F 3.1 row Fan |
| J3 MOTOR, B2 4 x 0.20 mm2 (24 AWG), about 3 m | F 3.1 row Wall lift motor; 282:bdt1_electronics_v3/README.md:143; 282:.../README.md:166 ("about 3 m in total") |
| NEMA 17 wall lift BOUGHT | F 2.2 row Motor |
| J21 IN1 GP13 home; B3 6-core 0.08 mm2 (28 AWG) 500 mm; top limit BOUGHT | F 4.2 row Top limit; 282:bdt1_electronics_v3/README.md:144; F 2.2 row Limit switches |
| J22 IN2 GP12 over-travel; bottom limit BOUGHT | F 4.2 row Bottom limit |
| J24 IN4 GP10, 5 V by JP2; B4 540 mm; top beam NOT KNOWN | F 4.2 row Top beam; 282:bdt1_electronics_v3/README.md:145; C 6 (stock not confirmed) |
| J26 IN6 GP8, 5 V from J9; pick-up beam NOT KNOWN | F 4.2 row Pick-up beam; C 6 |
| J8 LED1 GP7, buffer and 330 ohm; B5 3 x 0.13 mm2 (26 AWG) 550 mm; 2 lamps WS2812 BOUGHT | F 4.2 row Pick-up lamps; F 3.1 row Pick-up lamps; F 2.2 row Pick-up lamps |
| J7 fan, B7 fan lead 130 mm; 40 mm fan DESIGNED; 5 V or 24 V | 282:bdt1_electronics_v3/README.md:148; F 2.4 row Fan; F 7 conflict 9 |
| CART-EMPTY, TRAY beams: inputs not assigned, PROPOSED | F 4.2 row CART-EMPTY; F 2.3 row beams (PROPOSED) |

## Foot
| Fact | Source |
|---|---|
| Switches normally open to ground; 10 k pull-up to 3.3 V; wire off reads not made | F 4.1 preamble (282:pusher_test_p3/README.md:221; 160:README.md:22) |
| STOP closed to run, firmware input only, removes no power; logic stays on; J2 linked | F 4.1 row STOP; F 3.1 row Board logic; 282:bdt1_electronics_v3/README.md:115 |
| Leads to the wall lift end at junctions JS and JM; runs down the C-beam not sized | 282:bdt1_electronics_v3/README.md:92, 126 |

## Not sourced, shown as not known
- Mains circuit, breaker, cord fuse (host); branch fuse at the strip (lift designer); BDT USB-to-serial adapter model (lift designer); train-side destination of TRAIN OK (coordinator); top and pick-up beam stock (lift designer).

## Revision of 27 December
| Fact | Source |
|---|---|
| 24 V supply: one 24 V main with buck converters (host); rating and model not known; tag NOT KNOWN | host decision of 27 December (host marks p184, p187) |
| Designer's list names a Mean Well LRS-75-24, 75 W, not bought | corrections, 24 V supply (issue 173 comment 8110654576) |
| Foot shortened; same facts as before | |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Stop box replaced: stop buttons at B, type and contacts set by the stop design; proposed two buttons (ES2a, ES2b), 4 NC each, in series, to a stop relay per board (SR unloader, SR wall lift) | C 4 and C 14; review/emergency-stop-design-2026-12-25.md:25 (table row ES2a, ES2b), :101-105 (station loops) |
| Designer's single 2 NC button (contact 1 to J6 of A, contact 2 to J6 of B) withdrawn: "a placeholder in the render, not a choice" | C 4 (issue 173 comments 8110654576, 8111475567, 27 Dec); 282:bdt1_electronics_v3/README.md:101, 110 (the withdrawn arrangement) |
| Board A J2: stop relay contact in the motor feed (VM, driver) | emergency-stop-design:105 ("SR contact 1 motor feed, J2 of Rev H"), :202 ("J2 is the stop"); C 2 (VM behind J2) |
| Board B J2: stop relay contact 1 (proposed); designer: a cut on STOP not advised without a brake | emergency-stop-design:105; 282:bdt1_electronics_v3/README.md:115, 119 |
| J6 only informs the program (opto from the stop relay) | emergency-stop-design:138, :196, :202 |
| Removed: "J2 link plug A3" and "J2 link plug B9: kept" (superseded by the stop design; designer asked for confirmation, not answered) | C 14 |
| "Main computer (Pi)" renamed "R.O.N.A.L.D. (on the Pi)" | host mark p12 (host-marks-219.md, System overview) |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 24 V supply box: 'one main, bucks (host); machines too: intended' (was 'one 24 V main with buck converters (host)') | D-826 (3) |
| Foot: '24 V main: rating, model not known; machine feeds: being explored (coordinator). Designer's list: Mean Well LRS-75-24 (75 W, not bought).' Sources shortened to fit three lines: 'lift designer's files (26 December) and statements (27 December) ... host, 27 and 28 December' | D-826 (3); designer's price list of 27 December |
