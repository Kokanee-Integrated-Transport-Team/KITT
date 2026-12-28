# 805 Unloader and Wall Lift: Failures, Conflicts, Not Known: sources


Corrections numbering used here (file order of F-unload-order.corrections.md): C 1 coverage note; C 2 Rev H power chain (C1 behind J2); C 3 Rev H on order, none in hand; C 4 LA38 withdrawn; C 5 24 V supply not bought; C 6 beam stock not confirmed; C 7 rail heights (2300 planning); C 8 hand in the lifter 1.1 s; C 9 CLOSED hard stop 31.0; C 10 waiver asked again, brake facts; C 11 price list of 27 December; C 12 host's three wall lift conditions; C 13 lead screw alternatives; C 14 J2 and the stop relay; C 15 coordinator wiring for B; C 16 TRAIN OK unpowered.

Keys: `F x.y` fact sheet; `C n` corrections item (file order, 1 = coverage note); `S:` PR 282 SEQUENCE.md at 16cd15d; `ce:` bdt1_catcher_E_screws_slim/README.md; `wl:` wall_lift_v2/README.md.

## Proof at each hand-over (drawing)
| Box | Source |
|---|---|
| Car in place: not designed | S:25; F 2.1 row S1 |
| Plates closed: HOME switches | S:52 |
| Can in gondola: TOP beam | S:54 |
| Plates open: HOME switches | S:55 |
| Unloader clear: not designed | F 4.2 row Unloader clear switch (D-744) |
| Tray empty: beam not chosen | ce:57, ce:108 |

## Failure cases
| Row | Source |
|---|---|
| No can | F 6.1 (S:65) |
| Two cans; cart stops 15 to 20 mm high | F 6.1 (S:66) |
| Can jams or misses cart: CAN LOST, plates HOME, train held | F 6.1 (S:67-68) |
| Power lost mid cycle | F 6.1 (S:69) |
| Train moves in a cycle; train side not designed | F 6.1 (S:70) |
| Top switch lead broken: stall up to about 137 s; fix not defined | F 6.1 (S:72); F 4.2 row Top limit |
| Hand between plates: 48 N for 1.1 s (56 N at full current), held up to 1.5 s, then open | C 8 (pinch:33; the 1.05 s of the sheet is wrong) |
| Hand at the catch tray: entry edge up to 108 N at stall, screws, under the cart; no guard | F 6.1 (ce:58-63) |
| STOP pressed: driver off, plates stay; gondola may creep until T5 passes | F 6.1 rows STOP (bench), STOP (lift bench) |
| Hand on the gondola: 50 N front edge, 96 % of cart moment rating | F 6.1 (README.md:72; wl:189) |
| Can lying on the track: not detected for certain (coordinator finding) | F 6.1 not-covered note (coordinator page, lead) |

## Sources that disagree
| Row | Source |
|---|---|
| Lift STOP with a can aboard | F 7 conflict 6 |
| Stop and J2: host rule; v3 link plug; designer asks if a relay goes there, not answered | F 7 conflict 4; C 14 |
| Safe state on STOP | F 7 conflict 5 |
| Fan voltage | F 7 conflict 9 |
| Lamp colours | F 7 conflict 10 |
| Track to wall at B 193 against about 183 | F 7 conflict 11 |
| Lift motor lead 24 AWG against 22 to 24 AWG screened | F 7 conflict 14 |
| Rail height: model 2400, note 2642, planning about 2300; not re-checked | C 7 (rail heights item) |
| TRAIN CLEAR loop in P3, not in the v3 lead table | F 2.1 row TRAIN CLEAR loop switches |
| TRAIN OK unpowered: designer says it reads not OK; level during reset not verified | C 16 (last item); F 4.1 row TRAIN OK |

## Not known (who finds out)
| Row | Source |
|---|---|
| 24 V supply outlet, breaker, place: host | F 8 item 1 |
| Fuse per branch at the strip: lift designer | F 8 item 3 |
| Station firmware: lift designer | F 8 item 4 |
| Messages and link to the Pi: coordinator | F 8 item 5 |
| Input split, boards A and B: lift designer | F 8 item 6 |
| Car and can-on-car sensors: lift designer | F 8 item 7 |
| Spring that opens the plates: lift designer | F 8 item 8 |
| Brake or accepted alternative: lift designer, host | F 8 item 9 |
| Stop button type and contacts: coordinator, host | C 4 ("to be specified by the stop design (coordinator and host)") |
| TRAIN OK and loop, train side: coordinator | F 8 item 10 |
| Rail cut, unloader-clear switch: coordinator (with the lift designer) | F 8 item 11 |
| Catch under the hand-over: lift designer | F 8 item 12 |
| Hand sensor at the wall lift: lift designer | F 8 item 13 |
| Board B in station or at lift: host | F 8 item 14 |
| Motor labels: lift designer | F 8 item 15 |
| Room heights, studs, services: host | F 8 items 16, 17 |
| Theme and cart shell: host | F 8 item 18 |
| Stop pod place, second pod: host | F 8 item 20 |

## Bullet and foot
| Fact | Source |
|---|---|
| Coordinator proposal: plate-open relays, two wall lift ready relays, rail relays at B, zone node; 24 V worst case 1.6 A unloader, 2.2 A wall lift (estimate); proposed, not decided | C 15 (coordinator wiring item); study/lift-design/lift-and-hatch-design.md:232-245 (chains), 716-724 (24 V table: unloader 1.6, wall lift 2.2) |

## Revision of 27 December
| Fact | Source |
|---|---|
| "Sources That Disagree": column State replaced by Why it matters (host: no table without why it matters); governing source kept in brackets where one governs | F 7 conflicts 4, 5, 6, 9, 10, 11, 14, 25; corrections rail height; host mark p50 |
| Why-it-matters wording is the consequence named in the same source rows (creep until T5, stop removes no power, plates not reopened, J7 is 5 V, lamp colours open, plate fit from track centre, lead to buy, C-beam cut before site measurement, TRAIN CLEAR, TRAIN OK) | F 6.1 rows STOP; F 3.1 rows; corrections rail height |
