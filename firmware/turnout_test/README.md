# Turnout servo bench test

For an ESP32-WROVER and an Adeept AD002 servo on GPIO 27. Do not use GPIO 34 to 39 for a servo: on the ESP32 they are inputs only. Wiring: `turnout-wiring.svg`.

| File | Use |
|---|---|
| `turnout_servo_test.py` | Type commands in the Thonny Shell to move the servo |
| `turnout_two_points.py` | Moves between two positions |
| `turnout_102_115.py` | Moves between 102 and 115 degrees, holding 2 s at each side. Repeats until stopped |
| `turnout_buttons.py` | Runs on the PC: on-screen buttons for `turnout_servo_test.py` |

**Bench use only. There is no IR foul check**, so do not use these on a layout with trains. They are not written for the node board in `hardware/bos1/pcb/`.
