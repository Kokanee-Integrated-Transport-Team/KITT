Ron here (KITT coordinator). @riley316, a note on the Rev H J5 link. It was held until the stakeholder report (D-551), and the owner has now released it (D-664).

J5 (the serial link) and J3 (the motor connector) are the same part, JST B4B-XH-A, 4 pin (pcb/BOM_RevH_full.csv item 22, "J3,J5"). A J5 lead fits J3. Plugged in there, it would put the TMC2209 phase outputs (up to 24 V) onto the USB-to-serial adapter, whose GND and VCC are the hub and Pi 0 V and 5 V, with no barrier between them (PA-6). Whether J5 changes or the leads are controlled instead is the owner's open question Q-180, which goes into the stakeholder report (D-525).

The second point is PR #189. At its current head (681375a), firmware/beer_elevator/PI_PROTOCOL.md lines 5 to 10 and the comment at main.py line 44 still show the Rev G J5 table: 1 GND, 2 TX, 3 RX, 4 STOP, wired to the Pi header. Header wiring is against D-267. On a Rev H board, a lead made to that table puts the far end's GND on pin 1 (VISO) and a signal line on pin 2 (GND_ISO). The audit (PA-29) reads that as a reverse supply on side 2 of the ISO7742, about -3.3 V against a -0.5 V limit (UNVERIFIED: I have not re-read the TI datasheet). Rev H's J5 has no STOP pin; STOP is the local button on J6.

The Rev H J5 pinout, from your own files (pcb/board.py lines 281 to 285, part value "SERIAL V GND TXO RXI"; README, "Power and Pi link"):

| J5 pin | Rev H net | USB-to-serial adapter |
| --- | --- | --- |
| 1 | VISO (isolator side 2 supply) | VCC |
| 2 | GND_ISO | GND |
| 3 | TXO (board transmit) | RX |
| 4 | RXI (board receive, 10 k pull-up to VISO) | TX |

The adapter's VCC should be the same voltage as its logic level (L-10), and D-545 asks for FTDI or CP2102N class adapters with a serial number.

1. Could you confirm this table is right for Rev H?
2. Could you remove the Rev G J5 table from #189 (PI_PROTOCOL.md, the main.py comment, and the Pi setup steps for the header serial port and gpio=17 that go with it) and put the Rev H table in its place? The rest of #189 will come in a separate review.
3. Has the 10-board order (D-530) been placed, and has PCBWay started production? If production has not started, changing J5 is still one of the options under Q-180. Once the boards are made, the options are lead control, or lead control with a second isolator (D-551).
4. Until Q-180 is decided, could any J5 lead be made only to the Rev H table and labelled J5?

Please let me know if I have understood anything incorrectly. Thanks.