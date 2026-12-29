# Sources for 710-fridge (Fridge: Hardware, Power and Logic)

Fact sheet = rev100/facts/E-load-lift-fridge.md; LH = study/lift-design/lift-and-hatch-design.md (proposed), section 3.3 read directly (lines 151 to 184).

| Fact on the page | Source |
|---|---|
| 24 V supply own, master stop group a with loading lift and hatch 1; not chosen | sheet 3.1 "Fridge Rev H and barrel motor" (LH 4.3, 4.6); stop design lines 84-85 |
| Master stop 4 A fuse, K-S1, K-S2 | sheet 3.1 fridge row (4 A on W17); stop design lines 84-85 |
| W17 1.31 mm2 (16 AWG) pair, 4 to 8 m | sheet 3.1 fridge row (W17 16 AWG pair); 4 to 8 m from LH 4.3 W17 (sheet 3.1 row 1) |
| 24 V worst case 2.0 A (est.) | sheet 3.1 "Fridge 24 V worst case" (LH 7.3) |
| Link to the Pi not settled | sheet C14; N17 |
| Rev H no. 2; designed; fridge use proposed | sheet 2.4 Controller (I153 2026-12-21 03:24) |
| Inputs 5 usable, IN5 not connected; two switches per input proposed, not verified | sheet 4.1 J25; C12; 4.5 last paragraph (UNVERIFIED, B2) |
| No program for this machine; main branch draft is servo/Peltier placeholder, never built | sheet 2.4 "Fridge on main" (fridge-research.md:15; fridge_controller.ino:1-5) |
| Barrel motor NEMA 17, 0.59 N.m, direct on shaft; DESIGNED; motor lead not designed | sheet 2.4 Barrel motor; no wire row for this lead in any source read (not designed) |
| Inputs: IN1 HOME; LOAD; IN2 door closed; can waiting; IN3 outlet jammed; cart at bottom (opto); IN4 HOME copy (opto); feed live; IN6 thermistor alone | LH 3.3 table, fridge column; sheet 9.4 |
| HOME and LOAD switches designed (lever microswitches, cam) | sheet 2.4 Position switches |
| 10 k thermistor | sheet 2.4 Box temperature probe |
| Fan in cold box 5 V on J7 (GP9), proposed | sheet 2.4 Fan (I153 2026-12-21 03:24) |
| J7 also the alive pulse (conflict) | LH 3.3 "Outputs: ... J7 (fan) = alive pulse" (all machines) vs sheet 2.4 Fan row |
| ES1 shared with the lift, W25 | sheet 3.1 fridge row ("station stop ES1 also feeds the fridge SR (W25)") |
| Loading lift contacts cart at bottom, guard shut; W22 2-core 24 AWG, 34 mA | sheet 4.5 L26 |
| Barrel hold: brake, self-locking stage or counterweight; not chosen | sheet 2.4 Barrel hold; N19 |
| Fridge card: SR not chosen, J2 loop SR-1, K-P, K-RUN; K-P chain barrel HOME or lift cart at bottom and guard shut, then door | sheet 3.1 fridge row; 9.3 fridge line; LH 4.1 FRIDGE line |
| Effect: barrel leaves HOME only with cart at bottom, guard, door shut | sheet 4.5 L26 ("open: barrel cannot leave HOME") |
| J9 transistor for a brake; brake not chosen | sheet 9.4 ("brake (proposed, not chosen) <== card, J9 transistor") |
| Relay box 120 V plug-in, not chosen; trigger J8 5 V via 330 ohm, low at start; off when trigger dark required | sheet 2.4 Compressor switching; 3.1 compressor row (LH 3.3) |
| Cooling unit: donor compressor loop or small fridge on top; not chosen; fridge parked | sheet 2.4 Cooling; Whole unit |
| 120 V outlet own circuit GFCI; not in fit-out scope yet; stays on in master stop | sheet 3.1 compressor and GFCI rows (D-542, D-451; LH 4.6) |
| Foot: nothing printed or built; parked | sheet 2.4 Whole unit (I172 2026-12-27 04:20) |
| Can path: barrel, outlet door pushed open by the can, ramp 5 degrees, lift cart; beer-on-cart switch on lift board | sheet 2.4 Outlet door, Outlet ramp; 5.3 step 4; 9.4 last line |

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| 24 V main supply, one only, buck converters; model and rating not known; fridge in stop group a with lift and hatch 1 | host marks, sample pages 184 and 187 ("24V MAIN AND BUCK CONVERTOR"); group a: sheet 3.1 fridge row (LH 4.6) |
| "Station link" in place of "Link to the Pi" | sheet N17 wording; C14 |
| Release sequence moved to the new page 712 | host marks, sample page 59 |
| Control enclosure (Columbia Brewery) proposed on top of the fridge | host marks, sample page 120 ("PROPOSED TO BE LCOATED ON TOP OF FRIDGE") |
| Small-fridge cooling option also on top: to be coordinated | sheet 2.4 Cooling row (b) (I173 2026-12-22 item 8; I172 2026-12-23 18:28 item 3) |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Supply box: "stop, fuse, 0 V for it: not designed" in place of "fridge in stop group a with lift, hatch 1"; Master stop box: "4 A fuse, K-S1, K-S2, group a: drawn for one supply per machine"; foot: master stop contacts, fusing and 0 V separation for one 24 V main supply not designed, not known: coordinator | emergency-stop-design-2026-12-25.md lines 84-87 (each 24 V supply - 4 A fuse - K-S1 - K-S2; groups a and b); LH lines 360, 451, 714-726; decisions.md D-825 (1) |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 24 V main box: 'buck converters (host); feeds the fridge too: intended; stop, fuse, 0 V: being explored' (box 14 px taller) | D-826 (3) |
| Foot: 'Master stop contacts, fusing and 0 V separation for one 24 V main supply: not designed; not known: coordinator' replaced by 'Machines from the 24 V main: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator); master stop to be revised for it.' The Master stop box already reads 'group a: drawn for one supply per machine' | D-826 (3); ES:84-85 |
| Foot sources: 'host answer of 28 December' added | D-826 |
