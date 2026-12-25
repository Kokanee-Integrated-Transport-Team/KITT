# BOS-1 firmware

MicroPython for the BOS-1 beer order station (Waveshare ESP32-S3-Zero). Message list: `BOS1_PROTOCOL.md`. Hardware and an overview of all BOS-1 parts: `hardware/bos1/README.md`. Wiring: `hardware/bos1/perfboard/`.

| File | Use |
|---|---|
| `main.py` | The station program. Save it on the board as `main.py` |
| `rfid_test.py`, `rfid_diag.py`, `pin_toggle.py` | Reader and wiring tests. Run from Thonny, do not save as `main.py` |
| `rfid_beep_lights_test.py` | Bench test of reader, sounds and lights. Holds the IDs of two sample tags |
| `pc_sounds.py` | Runs on a PC: plays the test's sounds |
| `rfid_test_standalone.py` | Reader and LED ring test that runs without a computer: save it as `main.py`, power from the 5 V supply. A tap circles green (good) or red (bad card), flashes, holds 2 s and fades. The bad card is set in `BAD_CARD` |
| `led_bright_test.py` | LED ring only, full brightness, one colour at a time. For checking the ring's wiring |

The fitted LED ring has **24 LEDs** (`RING_LEDS = 24`). The reader and ring get power only from the 5 V supply, not from USB.

## Reader wiring

| PN532 | ESP32-S3-Zero |
| --- | --- |
| SCK | GP1 |
| MISO | GP2 |
| MOSI | GP4 |
| SS | GP5 |
| VCC | 5 V |
| GND | GND |

Set the PN532 switches to SPI (1 OFF, 2 ON). Run tests from Thonny; only the program meant to start on its own is saved as `main.py`.
