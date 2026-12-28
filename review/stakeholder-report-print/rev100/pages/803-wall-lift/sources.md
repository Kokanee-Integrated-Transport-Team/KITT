# 803 Wall Lift: Drive, Hold and Drop: sources


Corrections numbering used here (file order of F-unload-order.corrections.md): C 1 coverage note; C 2 Rev H power chain (C1 behind J2); C 3 Rev H on order, none in hand; C 4 LA38 withdrawn; C 5 24 V supply not bought; C 6 beam stock not confirmed; C 7 rail heights (2300 planning); C 8 hand in the lifter 1.1 s; C 9 CLOSED hard stop 31.0; C 10 waiver asked again, brake facts; C 11 price list of 27 December; C 12 host's three wall lift conditions; C 13 lead screw alternatives; C 14 J2 and the stop relay; C 15 coordinator wiring for B; C 16 TRAIN OK unpowered.

Keys: `F x.y` fact sheet; `C n` corrections item; `wl:` = PR 282 head 16cd15d hardware/bdt1/wall_lift_v2/README.md (opened with git show; line numbers of that file).

## Drawing
| Fact | Source |
|---|---|
| Wall lift v2 DESIGNED | wl:3 ("design only") |
| Lock collar, F688ZZ flange up; screw hangs from the top | wl:30; F 2.2 rows Bearings, Lock collar |
| Magnet catch: 8 x 3 disc on the hanger, loose M4 steel screw | wl:81-82; F 2.2 row Magnet catch |
| Top switch is home; trips 3 above the top position | wl:176-177; F 4.2 row Top limit switch |
| Top pads 2 mm rubber; hard stop 6 above the top position | wl:173; wl:233 ("top trip -3 ... pads -6"); gondola_lift_test_kit/README.md:40 ("Pads 6 past each position"), :109. (wl:84 gives 6.5 as the rise of the loose catch screw, which is already lifted 0.5 at the top position) |
| Cart plate 77 mm (77.15) with 4 mini V wheels in the channel; nut block (leader ends on the plate) | F 2.2 row Cart; wl:27, :35 (nut block bolted to the cart plate) |
| T8 screw, 8 mm lead, 1500 long; travel 1350; 8 wall brackets | F 2.2 rows Lead screw, Wall brackets; F 2.2 mechanism |
| Pick-up gondola floor 1061 above the floor (model) | wl:157 |
| Bottom switch over-travel, 3 below the pick-up; pads | wl:177; wl:36 (bottom pad face s 58.85) |
| Catch tray option E fixed to the C-beam | F 2.3; C 12 |
| F688ZZ and coupler 5 to 8 mm in the bottom tower | wl:31; F 2.2 rows Bearings, Coupler |
| NEMA 17, 48 long, shaft up; motor 915 to 963 above the floor, printed cover down to 909 | wl:38 ("motor 915 to 963, printed cover to 909") |
| C-beam 973 to 2473 in the model, rail top 2400 | wl:5 |
| Plate top edge s 1492 (drawn top position) | wl:157 |

## Parts table
| Fact | Source |
|---|---|
| C-beam 40 x 80 x 1500 DESIGNED, to buy, purchase approved | F 2.2 row Rail (D-426) |
| Cart plate with 4 mini V wheels BOUGHT, on hand | F 2.2 row Cart |
| T8 lead screw 8 mm lead 1500 DESIGNED, to buy | F 2.2 row Lead screw |
| Anti-backlash nut block NOT KNOWN; may be on the cart; lead to check | F 2.2 row Nut block; F 8 item 19 |
| NEMA 17 taken as 2.0 A, 0.59 N.m, BOUGHT, label not read | F 2.2 row Motor; F 8 item 15 |
| Limit switches lever type BOUGHT, count not stated | F 2.2 row Limit switches |
| Magnet catch, pads, bearings, coupler DESIGNED to buy; coupler possibly on hand | F 2.2 rows Magnet catch, Hard stops, Bearings, Coupler |

## Holding by state (estimates)
| Fact | Source |
|---|---|
| Run 0.5 A RMS: margin 5.6; 108 N stall on a stop | wl:71 (margin 5.6, stall 108 N) |
| Homing 0.3 A: 65 N stall on the top pads | wl:72 |
| Can aboard, driver on 0.15 A: margin 10 to 13 | wl:73 |
| Top, empty, motor off: magnet 6 to 9 N against 3.33 N, margin 1.8 to 2.7 | wl:85; F 3.1 power-off item 2 |
| Full can, motor off: 3.2 to 4.0 with detent, 0.8 to 1.0 on friction alone | wl:75 |

## Lead screw table
| Fact | Source |
|---|---|
| Self-locking: 2 mm yes; 4 mm at friction 0.20 only; 8 mm no (needs 0.35) | C 13; wl:52 |
| Time for 1350: 180, 90, 45 s | wl:57 |
| 2 mm not recommended; 4 mm fallback; 8 mm designer's choice, 23 December | wl:65; wl:3, :32, :44 ("owner's choice, 2026-12-23": in the designer's files "the owner" is the owner of those files, distinct from the coordinator, see hardware/bdt1/README.md:122; no host decision names the lead, D-426 only approved buying a T8 screw); C 13 |

## Power loss and host conditions
| Fact | Source |
|---|---|
| Upper bound 577 mm/s, 1.4 J, over 1 kN if stopped in 1 mm, not acceptable | wl:98 |
| Test T5 must pass first; not run | wl:100; F 6.1 row Lift power loss |
| Fallbacks: 4 mm lead, or relay shorting the motor windings when the supply drops | wl:100 |
| Fixed tray met by the designer; drop test promised, not run; lifts off by hand to be explained | C 12; D-754 (decisions.md line 551) |
| No brake chosen; Rev H has no brake output; brake motor about $47 USD each (designer) | C 10 |

## Foot
| Fact | Source |
|---|---|
| Driver on at 0.15 A whenever a can is aboard; off only at the top with the gondola empty | wl:77 |
| Rail about 2300 mm planning; whole lift 100 mm lower or travel 1250 mm (42 s); not re-checked | C 7 |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Parts table heading says why it is there: DESIGNED parts are to buy; the lift cannot be built or tested (T5) until bought | host mark p50 (every table says why it matters); statuses as in the Parts table rows above; T5 needs the lift (wl:100) |
| Open for the host: whether host mark p202 (no parts lists until the design is final) also removes this table | host-marks-219.md p202; D-825 item 12 |
| Lead table: DESIGNED tag removed from the status cell (the screw's status is in the Parts table) | layout only |
