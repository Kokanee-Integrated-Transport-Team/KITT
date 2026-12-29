# Sources for 701-lift-hardware (Loading Lift: Hardware, Power and Logic)

Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = corrections file. AWG to mm2 is the standard conversion (14 = 2.08, 16 = 1.31, 18 = 0.82, 20 = 0.52, 22 = 0.33, 24 = 0.20).

| Fact on the page | Source |
|---|---|
| 120 V outlet, GFCI group G3, PROPOSED | sheet 3.3 item 14 (LH 7.4) |
| 24 V supply one per machine, 3.5 to 4.2 A floating (coordinator) or LRS-75-24 75 W (lift designer); not chosen | sheet 2.2 "24 V supply"; Corr item 4 (PR 189 comment 8124401935; LH:106, 723) |
| Master stop: 4 A fuse, K-S1, K-S2 | sheet 3.1 row 1 (LH 4.3 W17, 4.6); stop design lines 84-85 |
| W17 1.31 mm2 (16 AWG) pair, 4 to 8 m | sheet 3.1 row 1 (LH 4.3 W17) |
| Terminal block: 100 uF 50 V and clamp below 38 V, plus to minus | sheet 2.2 "100 uF 50 V and clamp"; review/emergency-stop-design-2026-12-25.md line 89 |
| FLOW panel 18 LEDs, own 24/5 V converter 1.5 A or more, W39 20 AWG 24 V side, 18 AWG 5 V side, 1 A fuse, about 1.1 A (est.); DESIGNED | sheet 2.1 FLOW panel; 3.1 "FLOW panel" (LH 2, 3.3, 4.3 W39); 2.2 converter |
| W18 0.52 mm2 (20 AWG), 1 A fuses to card | sheet 3.1 "Machine card relays" (LH 4.3 W18) |
| W18 1.31 mm2 (16 AWG) to J1 | sheet 3.1 row 1 (LH 4.3 W18) |
| Main computer (Pi): NOT KNOWN | rev100/facts/H-control-safety-software.md line 77 (replacement approved, order not recorded) |
| Rated USB isolator; USB-serial adapter FTDI or CP2102N class; not chosen | sheet 4.6 D-545, D-695; 9.1 |
| Dashed: J5 to card then RS-485 station bus; not settled | sheet 4.5 L19; C14; N17 (D-756 (5)) |
| Rev H 100 x 40 mm; DESIGNED; 10 ordered, not received | sheet 2.3 header (README:11); "Board order" |
| F1 3 A slow, D1, 5 V buck U1 (3 A), ESP32-S3-Zero, TMC2209 U2, ISO7742 U4 on J5 | sheet 2.3 rows F1, D1, U1, module, U2, U4 |
| Inputs 10 k pull-up, 4.7 k, 100 nF | sheet 4.1 J21 row (board.py:183-198) |
| J5 UART 115200 8N1 text lines; in GO, STOP, RESET; out STATE, BEER, LOADED, DONE, HB once a second | sheet 4.2 "Pi UART"; 4.3 (PI_PROTOCOL.md:27-54) |
| J6 STOP closed = run, open = STOP | sheet 4.1 J6 row |
| Stepper motor: machine built, motor type not known; W21 4 x 22 AWG 1 to 3 m; GT2 belt, 20-tooth, 80 steps/mm | sheet 2.1 Motor, Drive; 3.1 "Motor phases" (LH 4.3 W21) |
| 202 WS2812 (6, 8, 90, 8, 90); W64 22 AWG 3-core; code limit 1200 mA | sheet 2.1 LED chain; 3.1 LED chain (main.py:85-89; LH 4.3 W64) |
| Machine switches as coded: IN1 bottom NC, IN3 top NC, IN2 beer on cart NO 1 s, IN4 beer on train NO 300 ms, IN6 reset NO 1 s; types not known | sheet 4.2 (main.py:37-41, :57-60, :111-121) |
| ES1 latching 4 NC, RESET A 3 NO, HOME A 1 NO, not chosen; ES1 2 channels | sheet 2.2 rows HOME A, RESET A, ES1; 9.2 |
| Machine card about 100 x 80 mm, PROPOSED | sheet 2.2 row 1 (LH line 14, 3.4) |
| SR not chosen; SR-1 J2 loop, SR-2 brake, SR-3/SR-4 clear lines | sheet 2.2 SR row; 3.1 rows; 9.2 |
| K-P G7SA-2A2B 24 V; K-RUN G7SA-3A1B 24 V; K-RUN out if pulses stop about 0.1 s | sheet 2.2; 4.5 L12, L13 (LH 3.3, 4.1) |
| J2 loop W19 22 AWG under 0.3 m: SR-1, K-P, K-RUN, 3 A diode, 22 ohm soft charge | sheet 3.1 "Elevator motor" (LH 4.1, 4.3 W19); 2.2 soft charge |
| J6 W61 opto; J9 W63 brake transistor | sheet 4.5 L16, L18 |
| K-P chain RD, then Z1 and Z2, or CS, or HOME A; guard | sheet 4.5 L9 to L12; 9.3 |
| Brake: not fitted, required, part not chosen; 24 V release, 0.5 Nm+, 0.5 A or less; W20 20 AWG pair 2 m, 1 A | sheet 2.1 Brake; 3.1 Brake row (LH 4.3 W20) |
| Zone node A Arduino Mega, PROPOSED; K-R1, K-R2; CS photorelay; W11 | sheet 2.2 Zone node; 4.5 L8, L9 |
| Rails at A DCC 15 V, K-R1, K-R2 working contacts | sheet 3.1 "Rails of section A" |
| Foot: machine built by statement, no record; Rev G breadboard 20 mm/s, current not set | sheet 2.1 rows 1, 2 |
| 24 V worst case 3.0 A (est.) | sheet 3.1 "Elevator 24 V worst case" (LH 7.3) |
| Brake required, not waived | sheet 4.6 D-754 |

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| 24 V main supply, one only; buck converters in place of separate 12 V supplies; model and rating not known | host marks, sample page 184 ("24v MAIN ???? BUCK CONVERTOR") and 187 ("24V MAIN AND BUCK CONVERTOR"); task decision list of 27 December. Replaces the two earlier proposals (coordinator per machine 3.5 to 4.2 A; lift designer LRS-75-24) |
| Zone node A 12 V by buck converter from the 24 V main | same host decision (replaces the GST40A12 12 V supply, sheet 3.1 Zone node A row) |
| Main computer: replacement ORDERED (host statement); runs R.O.N.A.L.D. | host marks, sample page 13 ("ORDERED" twice); sample page 12 (R.O.N.A.L.D.) |
| Dashed link text: RS-485 to the main computer | sheet 4.5 L19; C14 (wording only) |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Master stop box: "4 A fuse, K-S1, K-S2: drawn for one supply per machine"; foot: master stop contacts, fusing and 0 V separation for one 24 V main supply not designed, not known: coordinator. The 4 A fuse and K-S1, K-S2 sit at each 24 V supply, groups a and b, each machine on its own 0 V; one main supply with buck converters is the host's call of 27 December, and the loads on one main (fridge 2.0, lift 3.0, unloader 1.6, wall lift 2.2 A est.) exceed one 4 A fuse | emergency-stop-design-2026-12-25.md lines 84-87; LH lines 360 (W17), 451 (named 0 V), 714-726 (7.3); decisions.md D-825 (1) |
| Foot: Rev G program: motor 20 mm/s on the breadboard, full sequence not confirmed (status of 4 December) | PR 189 firmware/beer_elevator/README.md line 5 |
| Stepper motor box: "stated: NEMA 17, 17HS19-2004S1 (label not read)"; tag "type not confirmed" (the comment does not say which machines it covers) | I173 comment 2026-12-27 03:17, "Your five things" item 4 |
| W18 label moved left, clear of the J1 drop (layout only) | |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 24 V main box: third line 'feeds the lift too: intended' (box 14 px taller) | D-826 (3) |
| Foot: 'Master stop contacts, fusing and 0 V separation for one 24 V main supply: not designed; not known: coordinator' replaced by 'Machines on the main: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator); master stop to be revised for it.' The Master stop box already reads 'drawn for one supply per machine' | D-826 (3); ES:84-85 |
| Foot shortened to fit: '24 V: one main with buck converters'; sources 'lift and hatch design, stop design (proposed); host, 25 to 28 December' | layout; D-826 |
