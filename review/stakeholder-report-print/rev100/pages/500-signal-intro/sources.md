# 500-signal-intro: sources

Fact sheet: `rev100/facts/C-signals.md` (row ids Fnnn); corrections `C-signals.corrections.md` (none affect this page).

| Fact on the page | Source |
|---|---|
| Entry: trunk side before the points; main: straight leg before the clearance point; siding: diverging leg before the clearance point | F013 (P263:192-196) |
| Entry high mast two sets 6 lights; main high mast one set A plate 3; siding short mast one set 3; 12 per turnout | F008 (D-725, opened in decisions.md line 522); F030 |
| Status DESIGNED for the three masts (draft CAD, not printed) | F018-F020 |
| Each signal has only the lights it can show | D-725 ("only the lights each signal needs") |
| Two turnouts joined directly: no signal between them | F014 (P263:1057-1058) |
| CROR, Transport Canada version of January 28, 2025 | F002; D-614 (decisions.md line 411, opened) |
| Aspects used 405, 409, 411, 431, 435, 438, 439 | F133-F140; F187-F200 |
| Wholly dark signal reads as 439, CROR 27(a) | F201 |
| Automated trains and hand drivers obey the signals | F006; D-626 (decisions.md line 423, opened) |
| Signals are not the control logic; stopped Pi must stop trains whether signals lit or not | F005; D-670 (decisions.md line 467, opened) |
| Hand driving while lit only from the Pi throttle, speed above the block cap refused | F006; D-635 (decisions.md line 432, opened) |
| Chain: EX-RAIL picks aspect; ASPECT(addr, code) DCC packet on own track output; 6N137 to Mega D3; hut may only lower to 439; TBD62083APG sinks lamp to 0 V | F122, F123, F124, F155, F146 |
| Lamp supply: accessory 5 V through K-KA pole 1, held only while program pulses keep-alive timer | F082, F089, F047, F048 |
| Program stops: K-KA opens in about 0.1 s, all lamps dark = 439 | F089; F220 |
| EX-RAIL only source of proceed; Pi and KITT LINK send no aspects | F122 (P263:944-946); F256 (D-320) |
| Hut shows 439 when: no fresh aspect; no valid DCC packets; IR fouled; points not proven; code unknown | F156 (P263:990-1008), condensed |
| Speed family only, 405 vs 409/411 not distinguished; test each signal and route once with the real program | F159; F234 (MECH5 page.py:30) |
| Shown aspect and reason reported on CAN in one frame; requirement, firmware not written | F157; F128 |
| Masts 16 printed parts per turnout, DESIGNED | F028 (CH60:13); F018-F025 |
| LEDs 5 mm red, yellow, green; size decided, model not selected: NOT KNOWN | F012 (D-719), F030 |
| Resistors one per light in the foot, 470 ohm start value set on the bench: PROPOSED | F033 |
| Hut controller, drivers, keep-alive relay on the oval parts list, none in hand: DESIGNED | F043 (APPROVED, not ordered), F045 (none in hand), F047 (TO BUY, on no order list) |
| Command station ordered: BOUGHT | D-687 (decisions.md line 484, opened: "CSB1s ordered (1 booster, one standard)") |
| Signal design document still three sets everywhere; rewrite needed | F249, F280 (D-725) |
| Aspect reference program on main: three sets assumed (HEADS = 3); unit tests only; change needed | F250; status definition in sheet header; checked `git show origin/main:services/pi_services/cror_aspects.py` line 47 `HEADS = 3` |
| Hut firmware and EX-RAIL aspect loop: requirements written, code not written | F157 (firmware not written); F186 (EX-RAIL must resend in a loop) |
| DCC-EX 5.2.35 or later needed; installed version on the replacement not known | F132; F281 |
| Block lights are status lights for people, not signals | F003, F004 (D-244) |
| Nothing printed, wired, flashed or powered | F001; sheet header |

Not sourced, left as not known: DCC-EX version on the new command station (coordinator, bench).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| R.O.N.A.L.D. throttle (name of the main computer software) | host marks of 27 December, sample p10 and p12 (host-marks-219.md) |
| Triangles, wye and kitchen beer sidings: same rules, on their own page (proposed) | host mark sample p143 "SESIGN THEM"; page 507 (coordinator proposal) |
| Masts: print bed on Printed Parts | host marks p138, p145; page 508 |
| Status span: NOT KNOWN items settled before a signal is lit | F033 (resistor set on the bench per LED colour), F132 (DCC-EX 5.2.35 or later needed for ASPECT) |
| Command station: ordered | host statement, sample p13 "ORDERED" (host-marks-219.md) |

## Revision after the Fable check of 27 December

| Change on the page | Source |
|---|---|
| Hut shows 439 when a turnout light beam reads fouled before the signal clears (no longer: at any time) | D-709 (decisions.md line 506, opened): (1) beam clear before a throw, during it and before a signal clears; F162, F163; page 506 conflicts row "Beam broken by the train" |
| Beam broken by the train holding the route: it keeps its permission; points not proven still stop it (host, 24 December) | D-709 (2) and (3) |
| "main computer" replaced by R.O.N.A.L.D. in the three places where the software is meant; first use "R.O.N.A.L.D. (the main computer software)" | host mark p12 ("Main computer" struck, "R.O.N.A.L.D." written; host-marks-219.md line 48); page 990 terms (R.O.N.A.L.D. = the main computer software). Whether the host wants the name in every chapter: not known, host |
| Throttle bullet shortened (same content) | F006; D-635 |


## R.O.N.A.L.D. meaning (after the Fable check, 28 December)

"Main computer software" changed to the central control system: the main computer, hut 0 and the control network they run (decisions.md D-690, D-767).
