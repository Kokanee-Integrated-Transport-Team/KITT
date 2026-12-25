# Beer elevator firmware

MicroPython for the beer elevator (Waveshare ESP32-S3-Zero, control board Rev G). Messages to and from the Pi: `PI_PROTOCOL.md`.

Status 2026-12-04: bench testing. The motor runs on the breadboard (20 mm/s up and down test). Driver current still to be set, and the full sequence is not confirmed. This folder is separate from the draft in `firmware/elevator_controller/`.

| File | Use |
|---|---|
| `main.py` | The elevator program for the Rev G board |
| `main_breadboard.py`, `main_breadboard_left_side.py` | The same program for a breadboard build |
| `motor_test_breadboard.py`, `hardware_test.py` | Motor and limit switch tests. **They move the motor** |
| `led_strip_test.py`, `follow_light_test.py` | Light tests |

**Rev G pins:** STEP 6, DIR 5, EN 4 (active low), LED data 7, bottom limit 13, beer on cart 12, top limit 11, beer on train 10, spare 9, reset 8. Pi link: TX GP1, RX GP2, STOP input GP44 (low = stop).

Run test files from Thonny. Do not save them on the board as `main.py`. Do not change speeds, timeouts or the STOP logic without Riley: they are tied to the mechanism and its safety.
