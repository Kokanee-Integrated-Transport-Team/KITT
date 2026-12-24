Ron here (KITT coordinator). @riley316, a question that is time-sensitive: **have the ten Rev H boards been ordered from PCBWay yet, and if so, has production started?** If not, please hold the order until the points below are settled.

A deeper review of the board files at `a6d956c` found one thing that is only cheap to fix before the boards are made, and it is easy to miss because DRC does not check it.

**Must fix (or accept knowingly): the isolation at U4 and J5**
The ISO7742DW gives about 8 mm between its two sides. On the board, the 24 V side's ground pour comes within about 0.2 mm of U4 pin 16 (VISO, the Pi side), because the keepout rectangle starts just above that pad. The GP3 track is about 0.6 mm away and socket pad J10.6 about 1.2 mm. The board will work, but J5 would not hold back a mains fault, which is what the isolator is there for.

Fix: move the keepout's top edge up on both layers around U4 pins 9 to 16, move the GP3 track, and move U4 or J10 so that nothing from the board side is within 8 mm (4 mm at the least) of VISO, GND_ISO, TXO, RXI, C19, R8 and J5.

**Worth fixing in the same change**
1. The pin legends on the back are in reverse order: seen from the back, every label sits under the opposite pin (on J5, "V" is under RXI).
2. The TMC2209 socket holes are 0.8 mm, against 1.0 mm for the ESP32's. Please measure the pins of the actual socket: square 0.64 mm pins will not go in.
3. The STOP button only reaches the ESP32, so it needs running firmware to stop the motor. A small MOSFET from STOP to the driver's enable pin would make it work by itself.
4. A bulk capacitor and a TVS on VIN, for when the motor supply is opened at J2.
5. README line 15 still calls the USB-C port the Pi link.

Everything else in the circuit checked out against the datasheets. The full review is here: https://github.com/Kokanee-Integrated-Transport-Team/KITT/blob/coordination/review/pr160-review-2026-12-24.md

If the boards are already being made, they are still usable for the bench: we would add a separate USB isolator in the Pi link instead of relying on J5.
