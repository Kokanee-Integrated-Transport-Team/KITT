# Sources for 703-lift-rails (Rails at A and the Lift Lock)

Fact sheet = rev100/facts/E-load-lift-fridge.md. LH = study/lift-design/lift-and-hatch-design.md (proposed), read directly at section 4.1 (lines 218 to 284).

| Fact on the page | Source |
|---|---|
| Rails at A, 15 V DCC, both rails: K4a, K4b, K-R1, K-R2 working contacts in series | sheet 3.1 "Rails of section A"; 9.3; LH 4.1 RAILS line |
| Coil K-R1: 12 V, 0.25 A fuse, T1 (D37), SR-3, S-CLR1 (bottom) parallel S-WAIT, K-H pole 1 | sheet 4.5 L1; LH 4.1 NODE ("at A, S-WAIT lies parallel to S-CLR1") |
| Coil K-R2: T2 (D38), SR-4, S-CLR2 (Z2, closed below), K-H pole 2 | sheet 4.5 L2; LH 4.1 |
| K-P chain: K-R1 rest, K-R2 rest (RD), then Z1, Z2 or CS or HOME A, guard, K-RUN work 3, K-P coil | sheet 4.5 L9 to L12; LH 4.1 "A" and "[K-P]" lines |
| Motor and brake: SR-1/SR-2, K-P, K-RUN | sheet 3.1 Elevator motor, Brake; LH 4.1 MOTOR, BRAKE |
| Each line its own photorelay, stop pole, cart switch, K-H pole; either relay cuts both rails | sheet 4.5 L1, L2; 3.1 Rails ("both rails") |
| Force-guided contacts: welded working contact keeps RD open, no motor feed also downward | sheet 4.5 L9 ("welded K-R: RD stays open, machine locked, also on the way down"); LH 4.1 "Price: a welded K-R also stops the way down"; G7SA is Omron's force-guided relay type (product fact) |
| K-H closes only on RELEASE with S1, S2 lit, both relays at rest, no FAULT, opening beam clear; RESET never closes it | sheet 4.5 L6; LH 4.1 K-H table |
| Table: tap 2 dark within 250 ms after HOLD | sheet 5.2 step 6 |
| Table: CS on after tag, beams, 0.5 s still | sheet 5.2 steps 5, 7 to 9 |
| Table: CS removed 0.3 s at the top; K-P drops, brake holds | sheet 5.2 step 12a |
| Table: back at S-WAIT, live only after DONE and RELEASE; lift asleep | sheet 5.2 steps 13 to 15; LH 3.3 (track lift sleeps at S-WAIT) |
| Program orders up while rails live: rest contacts open, no K-P supply | sheet 4.5 L9; LH 4.1 RD paragraph |
| Rails live with cart up: S-WAIT, S-CLR2 open, coils cannot pull in | sheet 4.5 L1, L2 |
| Cart leaves S-WAIT: K-R1 drops | sheet 4.5 L1 (open: K-R1 drops) |
| Welded K-R1/K-R2: other relay cuts, lift locked also downward | sheet 6.1 (LH 6; WC 8) |
| Node frozen or 12 V lost: K-KA drops, T1, T2, CS lose supply | sheet 4.5 L6; 6.1 "Zone node frozen" |
| Not by wire: CS is node program decision; stay dead rests on node program | sheet 6.2 item 7; LH 4.1 |
| PROPOSED, coordinator's paper design | sheet 1.2 LH row |
| Host decision one relay driven by cart-at-bottom switch; design changes it | sheet C16 (D-506; LH 10) |
| G7SA-2A2B 12 V 30 mA or G7SA-3A3B 12 V 41.7 mA: not settled | sheet 2.2 K-R1/K-R2; C15 |
| Wires: 14 AWG loop bus, 16 AWG to relays, feeders 20 AWG, clear lines 24 AWG (W10a, W10b), K-P chain 24 AWG (W11) | sheet 3.1 Rails row (W1 to W3, feeders); 4.5 L1, L8 |
| Trip 2.0 or 3.0 A not settled | sheet 3.1 Rails row; N27 (D-822) |

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| 12 V coil supply from a buck converter on the 24 V main, rating not known | host marks, sample pages 184 and 187 ("24V MAIN AND BUCK CONVERTOR"); task decision list of 27 December |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| K4a, K4b labelled "both hatches" (was "hatch 1 relays"); foot: hatch relays for both hatches, either hatch not proven open drops both | LH line 292 ("K4a coil: hatch 1's 24 V - SR1-1 - SR2-1 - coil"; SR1, SR2 = safety relays of hatch 1 and hatch 2, LH lines 421, 426), line 303 ("Leaving OPEN drops the safety relay, then K4a and K4b"); sheet 3.1 "K4a, K4b (hatches)" |
| Foot: "host decisions of 21 to 27 December" (was 24 and 25) | decisions.md D-506 (track cut-out, 18:52 Vancouver 2026-12-21), D-822 (trip current not settled, 26 December), D-825 (24 V main with buck converters, 17:00 Vancouver 2026-12-27) |
