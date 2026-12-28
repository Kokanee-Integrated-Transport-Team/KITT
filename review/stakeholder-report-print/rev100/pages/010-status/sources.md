# 010-status: sources

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`. finances = `KITT-coordination/finances.md`.

| Row / fact | Source |
|---|---|
| **Track power** two EX-CSB1 with 15 V 5 A supplies, on order, delivery estimated 2027-01-04 to 01-12 | A H-01, H-02, H-15, H-16; finances F-1 line 13 |
| First command station lost in the fault of 15 December | A H-03 (D-206) |
| Test oval track power draft: terminal strips, 16 AWG buses, trips 3.0 A and 2.0 A | A H-39, H-40, H-45, P-04, P-06 (OV:307) |
| Proposed: full-size outputs; stop relays at supply outputs; reversing sections 11.4 m and 30.2 m | A P-31, P-32 (ES), H-65 (TD:25-26), C-07 |
| Designed by coordinator | A 1.2 (OV = coordinator's test-oval draft); A corrections (ES = stop design) |
| **Turnouts** 6 large turnouts by invoice | B TH-01 (D-737); G G-080 |
| 4 Peco Electrofrog laid on the oval | B TH-01 (D-567), overall status line |
| 8 servos, 4 glued on with steel wire, not connected | B TH-05; B overall status (D-730, D-732) |
| 16 microswitches | B TH-13 |
| 1 clock on order | B TH-55; finances F-12 line 24 |
| Hut electronics draft: Mega 2560, three 5 V regulators, keep-alive, frog relays, 3 IR beams; Megas not ordered | B TH-35, TH-37, TH-38, TH-19, TH-27; finances F-3 ("order not recorded") |
| Hut enclosure 48 x 236 x 97 mm, fit not verified | B TH-56 |
| One Mega per siding (study) | B TC-22; decisions.md D-802 |
| Hut program not written | B TN-31 |
| **Signals** LED kit, quantity not recorded | C F072 |
| No signal part printed or wired | C header ("Nothing here is built... printed, wired") |
| 12 lights per turnout on three masts, CAD draft | C F008, F018-F029 |
| 2 lamp drivers per hut | C F045 |
| Block light fixture, fourth draft | C F058 |
| Proposed: colour order green, yellow, red; 470 ohm resistors; mast cables | C F032, F033, F034, F035 |
| **Detection** 4 BD20 in hand | D H01, C02 (D-737) |
| One tested on B1 on 11 and 16 December, recheck owed (wired during the fault, H6 test owed) | D H04; D corrections (H04) |
| 15 tag readers, 50 tags on order | D H33, H36; finances F-13, F-14 |
| BD20 on the red feeder; loop-back self-test | D H09, H11 (D-378) |
| Proposed: 12 readers on the oval, 16 at full size; zone nodes; spot beams; barrier arms | D H39, H46 (D-741), H65, H66, H67, H85 |
| Lift designer for machine sensors | D H73, N23 |
| **Loading lift** built (designer's statement, no test record) | E 2.1 row "Elevator machine" |
| 10 Rev H boards on order | E 2.3 "Board order"; F corrections (ten on order, PCBWay) |
| Rev H: review findings confirmed by the designer | E 1.2 row R160 ("findings confirmed by riley316 on I153 2026-12-27") |
| Loading lift program for the earlier board (Rev G) | E 1.1 item 3; E C1 |
| Proposed: brake required, not chosen; machine card; station safety relay; rail relays at A | E 2.1 row "Brake"; E 2.2 (machine card, SR, K-R1, K-R2) |
| **Fridge** controls and hardware paid; no fridge bought | finances section 4 line 64 ($154.98); short/pages/30-prices foot |
| Cold box, barrel, NEMA 17: concept, parked until a cooling unit is chosen | E 2.4 rows "Whole unit", "Release barrel", "Barrel motor" |
| Cooling unit not chosen: small complete fridge on top, or donor compressor loop | E 2.4 row "Cooling" (D-377; later plan) |
| **Unloader and wall lift** wall lift cart and motor on hand | lift designer price list, PR #189 comment 8124401935 ("Cart and motor on hand") |
| Rev H boards within the 10 on order | F corrections (2.4) |
| Design files only, nothing printed, built, wired, tested; station program not written | F 1.4 |
| Proposed wiring at B: zone node, relays, rail cut (coordinator) | F corrections (coordinator's proposed wiring for B) |
| **Order station** reader and 24-LED ring work on the perfboard; not tested with the main computer | F 1.4; F 2.5 |
| Serial protocol, card check a placeholder | F 4.4 (2), (3) |
| Board v1 not ordered; case revision 4 not printed | F 1.4 |
| Proposed stop button ES6 | F 2.5 row "Station e-stop ES6" |
| **Wall hatches** nothing built or bought | G G-006 |
| Hatch design revision 10; hatch 2 held until track arrangement chosen | G G-005, G-008, G-283 |
| Proposed: door type A or B; belt drive both ways without spring; light curtains, edges | G G-014, G-015, G-027, G-028 |
| Designed by hatch designer; lift designer for mechanics and motor board; coordinator for wiring | G G-005, G-012; PR 290 author |
| **Track supports** none built | G G-006 (nothing built, bought) |
| Beam hangers, cross rails, 52 anchors in Phase 1; no anchor found meeting load | G G-070, G-071, G-075 |
| Deck widths at hatch 2 per arrangement | G G-073, G-138 |
| **Central control** hut 0 pin test 67 of 68 passed | H 2.2 row "Hut 0 controller" |
| 4 USB isolators on order | H 2.4 (D-687) |
| Screen and storage in hand, recheck owed (H6) | H 2.1 rows "Storage", "Screen" |
| Software on the main branch | H 1.1 item 7; H 9.4 |
| Replacement main computer approved, not ordered | H 2.1 row "Main computer (replacement)" (order not recorded) |
| CAN adapter not ordered | H 2.4 row "CAN gateway" |
| Proposed: control enclosure in or at the wellness room; station bus | H 2.5 row "Phase 1 position" (D-746); H L6 |
| **Emergency stops** none built | H 2.6 ("None is built") |
| Decided: stop at every station, master stop, none through the Pi; latching track stop before first live run | H 2.6 (D-509, D-441) |
| Proposed: 8 safety relay modules, 6 force-guided relays, 10 buttons, parts not chosen | H 2.6 rows "Safety relay modules SR" (8 in all), "Force-guided relays K-S, K-T" (6), "Stop buttons" (10) |
| Status at 27 December | fact sheets dated 2026-12-27 (headers) |
