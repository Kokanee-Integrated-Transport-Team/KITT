# 505-block-lights: sources

Diagram started from fact sheet section 9.2 and checked against the tables.

| Fact on the page | Source |
|---|---|
| Six lights P, 1, 2, 3, 4, 5; one fixture per block | F058 (BL4); D-729 (decisions.md line 526, opened) |
| P power, lunar white; lit while lamp rail live and program running; switched by K-KA pole 1 | F061, F099, F101; D-731 (decisions.md line 528, opened); D-729 |
| 1 current, red; BD20 senses current; BD20 relay output | F062, F112, F164 |
| 2 sensor, red; same BD20 signal read by the hut; Mega D49 | F063, F168; D-729 |
| 3 logic, white; train plan: a train may be present; Mega A0 | F064, F169 |
| 4 computer lost, yellow flashing; computer silent or track off; Mega A1 | F065, F170 |
| 5 controller lost, yellow self-flashing; hut program stopped; K-KA pole 2 rest | F066, F104 |
| Light centres 25.5, 13.5, 4.5, -4.5, -16.5, -25.5 mm | block_part.html line 20 (`X=[25.5,13.5,4.5,-4.5,-16.5,-25.5]`, opened) |
| Order P to 5 from the aisle not checked | F294 |
| Sign: block, line, mile | F058 |
| 60 mm wide, 5 mm lights, hooded; mast 50 or 75 mm nominal; fourth draft; DESIGNED, not printed | F058, F059 (BLK:56) |
| OKI no. 1 logic 5 V always on | F103 |
| K-KA pole 2: pin 6 common to pin 7 rest; 220 ohm in the hut; to light 5 | F104, F105 (HUT H-059/H-060, opened) |
| BD20 feed fuse 0.5 A, shared with second BD20 feed | F110 (HUT H-143, opened) |
| BD20 feed 4-core 0.20 mm² (24 AWG), to 1.1 m | F111 |
| Controller Mega 2560 (KS0002): DESIGNED | F043 |
| D11 through 330 ohm, four turns through the BD20 hole; 20 ms each second while clear | F166 |
| D32: BD20 terminal 2 LOGIC; 10 kohm pull-up, 0.47 uF; LOW = occupied | F165 |
| TBD62083APG no. 2, 3 outputs for lights 2 to 4; on = sinks to 0 V; pin 9 GND | F100, F146, F088 |
| OKI no. 2 accessory 5 V through K-KA pole 1 and lamp fuse 0.5 A (0.25 A advised, part not known) to lamp +5 V shared with the signals | F096, F097, F052 |
| NCE BD20, one per block; BOUGHT: 4 in hand plus 3 bought | F071 (D-697, decisions.md line 494, opened) |
| Terminal 4 V+, terminal 2 LOGIC, terminal 1 GND; terminal 3 relay output closes to 1 when occupied | F112, F113, F164; HUT H-143 to H-145 (opened) |
| Block feeder through the BD20 hole | HUT H-148 (opened: district bus, one rail, BD20 hole); D-213 (red feeder) |
| Light 1 pair: terminal 4 to light 1, back through 470 ohm to terminal 3 | F112; HUT H-284/H-285 (opened) |
| Fixture mast 9 x 0.05 mm² (30 AWG); 470 ohm in the foot | F068, F067 |
| Light 5 to 0 V; P to 0 V; one ribbon 0 V conductor shared by P and 5; own 0 V advised | F099, F106 (HUT H-272, H-283 and CHANGE note, opened) |
| Ribbon 6 x 0.08 mm² (28 AWG) with one 0 V | F069, F098 |
| Block clear: light 1 may flash once per second (self-test) | F167 |
| Light 1 pair 0.08 mm² (28 AWG) | F070, F114 |
| Program stops: K-KA releases about 0.1 s, P and 2 to 4 dark, light 5 flashes | F218 |
| Power on: light 5 flashes until the program pulses K-KA | F217 |
| No power: all dark, light 1 included | F219 |
| Data path for lights 3 and 4 (DCC at every change and every 10 s; status every 2 s; light 4 after 5 s silence): PROPOSED, not approved | F172, F295 (D-735, decisions.md line 532, opened) |

Not sourced, left as not known: LED models for all six lights (host, coordinator); self-flashing LED type for light 5 (coordinator, bench); lamp fuse part; order of lights seen from the aisle (coordinator).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| Sample p136 "NEED TP EXPLAIN WHAT IS ACTUALLY MAKEING THE LIGHT DO ITS THING": table Lit when / Made to light by / Made to flash by / Dark when, per light | host-marks-219.md |
| P: lamp +5 V via K-KA pole 1; 470 ohm to 0 V; steady; dark when K-KA released or lamp fuse open | F099, F101, F083, F238 |
| 1: BD20 relay terminal 3 closes to 1, fed from terminal 4; 470 ohm; self-test D11 20 ms each second while clear; dark when clear or hut unpowered | F112, F164, F166, F167, F116, F219 |
| 2: D32 low = occupied; D49 high, driver chip (TBD62083APG no. 2) sinks to 0 V; 470 ohm | F165, F168, F100, F146 |
| Patterns of 2 and 3: fast flash = train approaching, short pulse = status unknown: PROPOSED | F173 (BLK:60-61); F295 |
| 3: A0; 4: A1, computer silent 5 s or track off | F169, F170, F172 (D-735, proposed) |
| 5: logic 5 V via K-KA pole 2 rest contact pins 6, 7; 220 ohm in hut; self-flashing LED, type NOT KNOWN; dark when K-KA pulled in or no power | F103, F104, F105, F107, F066, F274 |
| Driver chip input on at 2.5 V; floating input = output off | F120, F121 |
| 3D front view of the fixture: crop of `signal-parts/block.png` (block light sheet, BLK); its own label "power: cool white" covered and replaced with "P: lunar white" | F262: D-731 lunar white governs over BLK "cool white" |
| K-KA releases about 0.1 s after the program stops pulsing it; no power: every light dark | F218, F219 |

## Revision after the Fable check of 27 December

| Change on the page | Source |
|---|---|
| Light 4: "computer silent 5 s" and "computer heard" now "R.O.N.A.L.D. silent 5 s" and "R.O.N.A.L.D. heard" (the status message comes from the main computer software) | F172 (status message every 2 s from the main computer; light 4 after 5 s without one); host mark p12 ("Main computer" struck, "R.O.N.A.L.D." written). Whether the host wants the name in every chapter: not known, host |
