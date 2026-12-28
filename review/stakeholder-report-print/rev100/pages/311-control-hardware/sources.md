# 311 Control: Hardware, Power and Logic: sources

Fact sheet = rev100/facts/H-control-safety-software.md (section 9.1 diagram as start); corrections file. TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (proposed). SAFETY = origin/main docs/SAFETY.md.

| Fact on the page | Source |
|---|---|
| Wall outlet 120 V; GFCI required for the full layout only, not fitted | fact sheet 3 rule set (D-451); SAFETY:50-63 ("no GFCI is fitted or confirmed") |
| Always-on power bar with its own 15 A breaker (test-oval draft) | fact sheet 3.1 row "Test oval mains tree" (TOS:271-294) |
| Screen: EDID "AVC VTF-6510", 120 V, cord type not recorded, in hand | fact sheet 2.1, 3.1 (HWR:34, 56; TOS:175) |
| Pi supply: Raspberry Pi 27 W, 5.1 V 5.0 A; USB-C lead 1.2 m; approved conditionally; order not recorded | fact sheet 2.1, 3.1 (D-401; TOS:304; FIN F-2) |
| Hut 0 supply: own, floating; 9 V 1 A regulated, 5.5 x 2.1 mm centre positive proposed; not decided | fact sheet 2.2, 3.1 (TOS:177, 340-342; Q-132 open); corrections (LHD:214 "Hut 0 stays on its own floating 9 V", proposed) |
| EX-CSB1 supplies 15 V 5 A one per board, bought; through K-T contacts of the stop chain (proposed) | fact sheet 2.8, 3.1 |
| Raspberry Pi 5 16 GB, PI-01, R.O.N.A.L.D.; replacement for the board lost in the fault of 15 December; order not recorded | fact sheet 2.1 (HWR:15-17; D-206; D-401; FIN F-2), N1 |
| M.2 HAT+ on the 40-pin header, the one thing fitted there; NVMe 512 GB in hand, reused after its check | fact sheet 2.1; corrections (TOS:162 for the HAT+) |
| Nothing of the layout on the 40-pin header; USB only | SAFETY "USB only (D-267)"; fact sheet 4.1 heading |
| USB budget: 3 isolators x 0.30 A + keyboard 0.10 A = 1.00 A of 1.6 A (derived, proposed) | fact sheet 3.1 (TOS:336-338) |
| Wi-Fi client, outbound only; no SSH; firewall blocks every incoming connection | fact sheet 2.9 (D-544 (1)-(3)) |
| HDMI to the screen | fact sheet 4.1 L8 |
| USB isolator Adafruit 2107, ADuM4160 data, 5 V 100 mA isolated side, 4 bought | fact sheet 2.4 (D-686, D-687; INV:91) |
| Isolator 2 + SH-C30G isolated USB-to-CAN, listen only; decided, not ordered | fact sheet 2.4 (D-400 (3)); 4.1 L3 |
| Keyboard wired with touchpad, proposed; never behind an isolator | fact sheet 2.1, 4.1 L7 |
| USB to RS-485 adapter behind its own isolator, not chosen, proposed | fact sheet 2.4 (FS1:534) |
| BOS-1: isolator, 3.3 V USB-to-serial adapter, udev rule on serial number; 9600 8N1; Pi sends HB once a second; link designed | fact sheet 4.1 L5 (P189 BOS1_PROTOCOL.md; D-503) |
| USB-to-serial adapter for Rev H J5: FTDI or CP2102N class with serial number; required, model not chosen | fact sheet 2.4 (D-545 (1)) |
| Command station: USB-C J114, CH340C, 115200; lead with VBUS open not chosen (W88) | fact sheet 2.4, 2.8, 4.1 L1; corrections |
| Turnout and zone nodes on CAN, Cat5e, listen-only gateway, 125 kbit/s | fact sheet 4.1 L3 (D-400) |
| Hut 0 Mega 2560 USB-B, 115200; pin test 67 of 68 pass | fact sheet 2.2, 4.1 L2 |
| Booster: RailSync from command station; no USB link to any computer; bought | fact sheet 2.8 (INS:162-163; D-440); 9.1 |
| Station bus: RS-485 half duplex, 19,200 baud, Cat5e, addresses 1 to 7; proposed | fact sheet 4.1 L6 (FS1:525-544) |
| Rev H J5 isolated UART ISO7742DWR; 10 boards ordered; Pi service not written | fact sheet 4.1 L4 (P160 README; D-530) |
| Track from both EX-CSB1 boards | fact sheet 9.1 |
| No common ground point; only links are the two isolated USB links | fact sheet 3 rule set (INS:160-165) |
| Every Arduino its own supply, USB data only | fact sheet 3 rule set (D-242) |
| Radios off on every layout board; ENABLE_WIFI false, ENABLE_ETHERNET false | fact sheet 2.8 (D-553 (1); CFG:21-22) |
| Power ban: isolators fitted, H6 checks passed, main audit passed, recorded; none met | SAFETY:50-63; corrections MISSING (power ban conditions) |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Pi box status: ordered (host), BOUGHT colour | host decision of 27 December |

## Fable check of 27 December

| Change | Source |
|---|---|
| Pi USB budget labelled "test oval: 3 isolators" (1.00 A of 1.6 A); added "full size, 5 isolators: 1.60 A of 1.6 A by the same derivation, not resolved; 5th isolator not bought" (5 x 0.30 + 0.10 = 1.60; four isolators bought: command station, hut 0, order station, spare or CAN) | review/drafts/test-oval-2026-12-24/test-oval-system.md:338; decisions.md D-686; finances.md F-10, F-12 |
| Hut 0 supply fed from the always-on bar (line drawn); box: lead to the hut 0 barrel jack. EX-CSB1 supplies fed from the wall through the track stop, dashed (place not settled); box: out through K-T to each board's J201 | review/drafts/test-oval-2026-12-24/test-oval-system.md:271-294; fact sheet H 3.1 row "Test oval mains tree"; ESD:79-82 |
| Left-column boxes made taller so the status words sit clear of the bottom border; drawing 492 px high | layout only |
| "Radios off on every layout board, checked at commissioning. The KITT configuration on main sets Wi-Fi and Ethernet off on the EX-CSB1; it is flashed later, not before first power-on" (replaces "EX-CSB1 built with Wi-Fi and Ethernet disabled") | origin/main kitt/ex-csb1/myConfig.h:21-22; decisions.md D-553 (1), (2); fact sheet H 2.8 |
