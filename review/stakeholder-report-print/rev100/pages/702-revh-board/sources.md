# Sources for 702-revh-board (Lift Control Board Rev H)

Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = corrections; P160 = PR 160 head a6d956c.

| Fact on the page | Source |
|---|---|
| J1 screw 2 pole; F1 3 A slow SMD; D1 SS54 polarity; U1 LMR51430 buck 3 A; D2 SS14 1 A; JP1 bridged | sheet 2.3 rows J1, F1, D1, U1, D2, JP1; 3.2 path |
| +5V also to J7 fan, J8/J9 LED supply, U3, JP2 (IN4 option) | sheet 3.2 |
| J2.1 VIN, J2.2 VM; external loop; J2 open = no motor supply, controller stays powered | sheet 4.1 J2; 3.3 item 1 (README:20) |
| C1 470 uF 35 V on VM | sheet 2.3 C1 |
| U2 TMC2209, V1.3 to be confirmed | sheet 2.3 U2 (README:18, :66) |
| GP4 EN low = on, GP5 DIR, GP6 STEP, GP43 UART via 1 k | sheet 4.1 internal rows (board.py:157-166) |
| J3 B1, B2, A1, A2 | sheet 4.1 J3 |
| U4 ISO7742, J5 side fed by adapter (VISO) | sheet 2.3 U4; 4.1 J5.1 |
| J5 pins VISO, GND_ISO, TXO, RXI; idle high | sheet 4.1 J5 rows |
| J6: +3V3 via R5 330, button closed = run, R7 1 k to GP44, R6 4.7 k to 0 V; open/cut/unpowered reads low = STOP; 3.1 V, 0.66 mA | sheet 4.1 J6 (board.py:201-208); checked in git show a6d956c board.py lines 199-206 |
| Inputs: 10 k to 3V3, 4.7 k series, 100 nF on the pin side, switch to 0 V; open reads high | sheet 4.1 J21 row; git show a6d956c board.py lines 183-197 (C on pin_net) |
| ESP32-S3-Zero Waveshare in J10, J11, fitted by the owner, not in BOM | sheet 2.3 J10/J11, module (README:15, :57) |
| GP13, 12, 11, 10, 8 = IN1, 2, 3, 4, 6; GP9 fan Q1 JP3 1-2; GP7/GP3 LED via U3; GP1 TX, GP2 RX via U4; 3V3 rail to U2 logic, pull-ups, STOP, U4 side 1 | sheet 4.1; 3.2 |
| USB-C bench programming only | sheet 3.3 item 7; 4.6 D-333 |
| Table: parts MKDS 1,5, XH 2/3/4 per connector | sheet 2.3 J1, J2.., J3/J5, J8/J9/J24 |
| Lift use (Rev G code): IN1 bottom, IN2 beer on cart, IN3 top, IN4 beer on train, IN6 reset | sheet 4.2 |
| J7 proposed K-RUN pulses; J9 proposed brake | sheet 4.5 L13, L18 |
| Cut wire / reset: inputs read high; J8/J9 data low; fan on; J6 STOP | sheet 4.1 |
| IN5 not connected as made; JP2 open as made | sheet 4.1 J25, J24 |
| Back legends reversed; pin 1 square pad; on J5 "V" at pin 4 | Corr item 6 (I153 comment 8111804375; stop design :203) |
| U2 socket holes 0.8 mm; 0.64 mm square leg 0.91 mm across corners | Corr item 6; sheet 6.1 |
| Driver reversed: 24 V onto 3V3 rail | sheet 6.1 (R160-fault-5) |
| J3 and J5 same B4B-XH-A part; any 2-pin lead in J2 bridges the stop loop | sheet 6.1 (D-551; R160-circuit-6) |
| STOP program only; hung controller keeps stepping; only J2 or supply stops it | sheet 3.3 item 2; 6.1 |
| Reset: pins float, EN high, driver off, no holding torque, cart can drop; GP43 boot text | sheet 3.3 item 8; 4.1 GP43 row |
| J2 reclose VIN to about 0.5 V, reset likely, not measured | sheet 3.3 item 3 |
| Hot plug may overshoot 38 V; 100 uF and clamp at terminal block proposed | sheet 3.3 item 4; 2.2 row "100 uF 50 V and clamp" |
| Ground pour 0.20 mm from U4 pin 16; J5 functional isolation only; rated USB isolator | Corr item 6; sheet 4.6 D-695 |
| 100 x 40 mm, 2 layers; designed 19 Dec, revised 20 Dec; DRC 0 unconnected; not reviewed by another person | sheet 2.3 header and "Board checks" |
| Ten boards ordered, not received; proposed use elevator, fridge, unloader pusher, basket lift, spare | sheet 2.3 "Board order"; paragraph after table (I153 2026-12-21 03:24) |
| No motor before the program stop is approved | sheet 3.3 item 12 (D-333) |

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| "adapter to the main computer" in place of "adapter to the Pi" | host marks, sample page 12 ("Main computer" / R.O.N.A.L.D.); wording only, sheet 4.6 D-333 |
| Table column renamed "Cut wire or reset: result" (why the row matters) | host marks, sample page 50; values unchanged (sheet 4.1) |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| ESP32-S3-Zero: "plugs in after assembly; not in BOM" in place of "fitted by the owner" ("owner" is not a role in the report) | PR 160 hardware/beer_elevator/control_board/revH/README.md line 57 (the Zero and the TMC2209 plug into sockets, not on the factory assembly list; the Zero is not a line in either list) |
