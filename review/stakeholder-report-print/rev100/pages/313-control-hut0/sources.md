# 313 Hut 0 and the Control Enclosure: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections file. KMR = origin/main firmware/arduino/kitt_mega/README.md. LHD = review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md (proposed).

| Fact on the page | Source |
|---|---|
| Hut 0: Arduino Mega 2560 Rev3; MEGA Sensor Shield V1.3; pin test 16 Dec 67 of 68 pins pass | fact sheet 2.2 (INV:113-124; HWR:47) |
| USB to the Pi through isolator 3 (bought, not fitted), 115200, USB-B | fact sheet 4.1 L2; 2.4 |
| Own floating supply; 9 V barrel proposed; not decided | fact sheet 2.2, 3.1 (Q-132); corrections (LHD:214) |
| 0.10 A in all with the call card and stop inputs; regulator 0.32 W against 0.77 W allowed | corrections MISSING (LHD:732) |
| kitt_mega 2 merged, not flashed; board runs the pin-test sketch | fact sheet 2.2, 2.3 |
| AVR watchdog 2 s (WDTO_2S) in an open change, not merged; bench test first (wdt_bench) | fact sheet 2.3 (P143; D-216); corrections 2.3 (conflicting with main) |
| D33, D32, D31 each 220 ohm to an LED to GND: green track power on, red off/unknown, yellow short (nothing sends it yet) | KMR pin table; fact sheet 4.2 H1-H3 |
| Letters G, B, R, F, Y, O, ?, a to m, n to y, z and their meanings | KMR letter table (lines 84-100 region) |
| LED values from the owner's kit unknown | fact sheet 2.2 ("LEDs from owner's kit, values unknown") |
| D20, D21 I2C to PCA9685 at 0x43; 10 LEDs sourced, 470 ohm to 1 kohm; Pi temperature bar | KMR temperature bar paragraph; fact sheet 2.2, 4.2 H4 |
| D5 to OE; pull-up about 1 kohm to the board's VDD at the board; dark on reset or dead Mega | KMR "Why the bar is dark" and "Check the OE pull-up"; fact sheet 4.2 H5 |
| D30 pulses to K-CALL timer through opto; A6 K-CALL pulled in; A7 IN USE key switch; pulses stop: lamps on | LHD:204-210 (section 3.6 table); fact sheet 4.2 H6-H8 |
| W67 4-core 24 AWG 1 m; W68 own 2-core 24 AWG 1 m | LHD wire table rows W67, W68 |
| Two stop status inputs, pins not chosen: optos across K-S1 coils and K-T1 coil; W87 3 x 0.20 mm2 (24 AWG); dark or cut wire = stop | LHD:211-212; ESD 3.5, section 6 W87; fact sheet 4.2 H9-H10 |
| LIVE TEST hold pin not chosen; toggling holds the Unknown LED dark; through an opto; ribbon pin 10 | fact sheet 2.7, 4.2 H11 (P135:60-69; PTB:110) |
| A14 to fan MOSFET gate; gate pull-up so fans run at power-up and reset; proposed | fact sheet 2.5, 4.2 H14 (ENC:55-70) |
| D24 BD20 and D17 tag reader still read by kitt_mega; superseded / to be removed | fact sheet 2.2 (KMI:78-80, 89-91; D-587; D-446) |
| Ribbon keyed 2 x 5: 1 5 V, 2 SDA, 3 GND, 4 SCL, 5 GND, 6 OE (D5), 7 lamp G (D33), 8 lamp R (D32), 9 lamp Y (D31), 10 LIVE TEST or spare | fact sheet 2.5 status panel row (ENC:92-95; PTB:105-110) |
| Panel 114 x 114 mm: temperature bar, LIVE TEST, track power G R Y top right, EPICAC 8 x 8, blue beer-order row; proposed, concept waiting for approval | fact sheet 2.5 (ENC:47-54; ENC:1-8) |
| Lamp watchdog 3 s to red flashing; bar watchdog 5 s to unknown | fact sheet 2.3; KMR "Watchdog" paragraph |
| Enclosure on the test table: printed "Columbia Brewery"; power storey floor to 100 mm, electronics 100 to 230 mm; proposed | fact sheet 2.5 (ENC:1-8, 30-46) |
| Full-size position not decided | fact sheet 2.5 (D-543, D-746), 8 N4 |
| Test-oval draft sends only G and F; no lamp state means off or safe to touch | fact sheet 7 C14 (TOS:753) |
| Reserved D0, D1 USB; D18, D19 kept free | fact sheet 4.2 last row; KMR pin table |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Retitled "Hut 0 and Its Inputs" (order.py); enclosure content moved to 315-brewery | order.py |
| Ribbon caption "PROPOSED" (host struck "Concept only, not approved") | host mark sample page 120 |
| Bullet "Mega silent: DTR reset after 3 s, after 3 resets in 60 s letters held" folded in from 314 | fact sheet H 6.1 (KMR:136-146) |
| Enclosure: proposed on top of the fridge | host mark sample page 120 |

## Fable check of 27 December

| Change | Source |
|---|---|
| Letters a to m: "bar: 0 to 12 lit; positions 11 and 12 are spare channels, no LED fitted" (board channels 0 to 9 are LEDs 1 to 10; channels 10 and 11 are spare positions) | origin/main firmware/arduino/kitt_mega/README.md:33-34, 96-97 |
