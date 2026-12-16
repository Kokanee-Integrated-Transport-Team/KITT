# BOS-1 firmware

MicroPython for the BOS-1 beer order station (Waveshare ESP32-S3-Zero). Message list: `BOS1_PROTOCOL.md`. Hardware: `hardware/bos1/`.

| File | Use |
|---|---|
| `main.py` | The station program. Save it on the board as `main.py` |
| `rfid_test.py`, `rfid_diag.py`, `pin_toggle.py` | Reader and wiring tests. Run from Thonny, do not save as `main.py` |
| `rfid_beep_lights_test.py` | Bench test of reader, sounds and lights. Holds the IDs of two sample tags |
| `pc_sounds.py` | Runs on a PC: plays the test's sounds |
