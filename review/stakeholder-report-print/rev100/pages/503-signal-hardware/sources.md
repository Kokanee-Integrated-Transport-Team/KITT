# 503-signal-hardware: sources

Diagram started from fact sheet section 9.1 and checked against the tables.

| Fact on the page | Source |
|---|---|
| 12 V supply MEAN WELL GST40A12-P1J, 12 V 3.34 A, one per two huts: DESIGNED | F055, F076; D-633 (decisions.md line 430, opened) |
| Supply fed from a 120 V receptacle | GST40A12-P1J has a C14 inlet (F055); receptacle details not on this page |
| 2 A fast fuse, 5 x 20 mm, 2-way fuse block at the supply: DESIGNED | F053, F078 |
| 12 V pair 0.82 mm² (18 AWG) to 3 m on the oval; 1.31 mm² (16 AWG) to 27 m full size | F079 (OVAL:242, 302; HUT2:25); mm² for 18 AWG converted here (0.823) |
| Input plug 2-pin 5.08 mm pluggable screw terminal | F080 |
| Schottky 3 A 40 V reverse-polarity diode, NOT KNOWN (not selected) | F054 |
| OKI no. 1 logic 5 V always on; OKI no. 2 accessory 5 V; OKI-78SR-5/1.5, 1.5 A: DESIGNED | F051, F081, F103 |
| K-KA pole 1: OKI no. 2 VOUT to pin 3 common, pin 4 work contact to accessory (lamp) rail | F082 (HUT:285-286, H-055/H-056; opened) |
| Lamp fuse resettable 0.5 A hold, 0.25 A advised; part NOT KNOWN | F052, F083 |
| Lamp +5 V down to the lamp plug | F084, F088 |
| Controller Keyestudio KS0002 Mega 2560 R3 with KS0006 shield: DESIGNED | F043, F044 |
| Lamp rail read back on D29 | HUT H-058 (opened: accessory 5 V rail, 10 kohm, Mega D29); F221 (D29 readback) |
| K-KA released: all lamps dark | F089 |
| D7 keep-alive pulse to CD74HC123E | F089; HWC:52 / F236 (D7); sheet section 9.1 |
| TL7705ACP undervoltage cut-off 4.46 to 4.64 V, resets the timer: DESIGNED | F049, F090 |
| CD74HC123E timer holds K-KA while pulsed: DESIGNED | F048 |
| 2N7000 coil switch for K-KA: DESIGNED | F050 |
| K-KA Omron G2R-2 DC5, 2 poles, 5 A; pole 2 for block light 5 | F047 |
| TBD62083APG no. 1 (8-channel sink) and no. 2 (7 of 8 used): DESIGNED | F045; F150 (15 of 16 outputs used) |
| D37 to D44 to driver no. 1; D45 to D48 and D49, A0, A1 to driver no. 2 | F141-F144, F168-F170; sheet 9.1 |
| Pin 9 GND to hut 0 V; pin 10 COMMON to lamp +5 V | F088 (HUT:541, H-266); F095 (H-267) |
| Lamp plug 2 x 10 boxed IDC: fused +5 V and 16 returns: PROPOSED | F039, F084 |
| 6N137 no. 1 tap A: commands and aspects; to D3 (INT5) | F056, F123, F124 |
| 6N137 no. 2 tap B: next output live proof only, no command; to A12 | F056, F125, F126 |
| MCP2515 + ISO1042 CAN: DESIGNED; SPI to Mega | F128; D-408 (decisions.md line 205, opened); hut.md rows D50 to D53 (opened) |
| Hut enclosure PROPOSED | F057 (D-736) |
| 20-way ribbon about 0.5 m to the lamp terminal board | F038, F085 |
| Lamp terminal board not designed: NOT KNOWN | F037, F289 |
| Entry cable 10 conductors, foot 6 x 470 ohm, 7 in mast; main and siding 5, 3 x 470 ohm, 4 | F034, F035, F027, F033 |
| Cable 0.08 mm² (28 AWG) flat; mast 0.05 mm² (30 AWG); +5 V on 4 of 10, 2 of 5 conductors | F034, F035, F086 |
| Mast status DESIGNED | F018-F024 |
| Command station DCC-EX EX-CSB1, ordered: BOUGHT | D-687 (decisions.md line 484, opened) |
| EX-RAIL sends aspects as ASPECT(address, code), DCC accessory packet, on own track output | F122; D-412 (decisions.md line 209, opened) |
| Next track output tapped for live proof | F125 |
| CAN on Cat5e chain | F128; D-408 |
| SH-C30G USB-CAN, listen-only: DESIGNED (decided, not bought) | F128; D-400 (decisions.md line 197, opened) |
| Pi 5 main computer, approved, order not recorded: DESIGNED | D-401 (decisions.md line 198, opened: "replacement Pi is approved ... The owner places the order") |
| USB: LATCH 244 to 255 = head shows proceed | F129 (OVAL:625) |
| Stop: no D7 pulse, K-KA opens about 0.1 s, lamp rail dead, all dark = 439 CROR 27(a) | F089, F201 |
| Loads: lamps about 0.1 A calculated, 0.24 A budget | F093 |
| Accessory rail 1.37 to 1.40 A of 1.5 A with assumed servo stall 1.00 A | F094 (1.396 A; about 1.37 A with 470 ohm lights) |
| DCC tap: fuse in one leg, 2 x 510 ohm 0.5 W, 22 AWG twisted pair under 0.5 m | F056, F123; 0.33 mm² converted here (22 AWG = 0.326 mm²) |
| Colour per pin and driver channel not recorded | F145, F277 |
| Paper design; nothing built, wired or powered | sheet header; F001 |

Not sourced, left as not known: Schottky diode part; lamp fuse part; lamp terminal board design; colour per pin and channel (all coordinator).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| 24 V main supply, one for the layout, replaces the 12 V supplies; rating, model NOT KNOWN | host marks of 27 December, sample p184 and p187 ("24V MAIN AND BUCK CONVERTOR"); ratings and models not given by the host |
| Buck converter to the hut input; model NOT KNOWN | same host marks; number and output voltage not given |
| Fuse 2 A and 18 / 16 AWG pair were sized for 12 V; to be re-checked | F078, F079 (12 V design values) |
| Main computer runs R.O.N.A.L.D.; BOUGHT: ordered (Pi 5 model name removed: the replacement model is not in a source) | host statement sample p13 "ORDERED"; host marks p12 (R.O.N.A.L.D.) |

## Revision after the Fable check of 27 December

| Change on the drawing | Source |
|---|---|
| ASPECT(address, code) / DCC accessory packet moved to the own track output line into 6N137 no. 1 (A: aspects, throws); it stood beside the line to 6N137 no. 2 (B: live proof only) | F122 (ASPECT packet on the controller's own district track bus), F123, F124 (6N137 no. 1, DCC-A commands), F125, F126 (6N137 no. 2, far district proof only, no command taken) |
| Next track output line now starts at the command station box (it started in open space) | F125 (second tap on the next district bus); command station and booster outputs (D-687) |
| Own track output line enters 6N137 no. 1 further right, clear of its label; "reset" label clear of the TL7705ACP box (box moved up 6 px) | drawing fix |
