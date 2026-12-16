# Turnout servo bench test

For an ESP32-WROVER and an Adeept AD002 servo on GPIO 27. Wiring: `turnout-wiring.svg`.

| File | Use |
|---|---|
| `turnout_servo_test.py` | Type commands in the Thonny Shell to move the servo |
| `turnout_two_points.py` | Moves between two positions |
| `turnout_buttons.py` | Runs on the PC: on-screen buttons for `turnout_servo_test.py` |

**Bench use only. There is no IR foul check**, so do not use these on a layout with trains. They are not written for the node board in `hardware/bos1/pcb/`.
