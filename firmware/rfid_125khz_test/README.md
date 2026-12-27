# Grove 125 kHz RFID bench test

For an ESP32-WROVER, MicroPython. Wiring: `rfid-wiring.svg`.

| File | Use |
|---|---|
| `rfid_test.py` | Prints the number of each tag |
| `rfid_check.py` | Signal check and tag reader |
| `rfid_two_wire_check.py` | Checks both data wires |

This reader cannot read the 13.56 MHz cards used by the BOS-1's PN532.
