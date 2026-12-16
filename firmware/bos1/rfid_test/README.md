# BOS-1 RFID reader test code

MicroPython for the Waveshare ESP32-S3-Zero with a PN532 reader (13.56 MHz) over SPI. No LED ring or Pi needed.
Open a file in Thonny and press Run. Do not save it on the board as `main.py`.

| File | Use |
| --- | --- |
| `rfid_test.py` | Finds the reader and prints the ID of each card |
| `rfid_diag.py` | Wiring check when the reader does not answer |
| `pin_toggle.py` | Switches pins slowly so they can be checked with a meter |
| `BOS1_PROTOCOL.md` | Serial messages between the station and the Pi |

| PN532 | ESP32 |
| --- | --- |
| SCK | GP1 |
| MISO | GP2 |
| MOSI | GP4 |
| SS | GP5 |
| VCC | 5 V |
| GND | GND |

Set the PN532 switches to SPI. Wiring and solder sheets are in `hardware/bos1/perfboard/`, the case is in `hardware/bos1/housing/`.
The station program (`main.py`) is not included here; a newer version is still to be uploaded.
