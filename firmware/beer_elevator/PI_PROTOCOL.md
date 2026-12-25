# Elevator to Raspberry Pi link

Board header J5 to the Pi. Text lines ending in a newline, 115200 baud, 8N1, 3.3 V logic.

| J5 pin | Board | Pi header |
| --- | --- | --- |
| 1 | GND | pin 6 (GND) |
| 2 | TX out, GPIO1 | pin 10 (GPIO15 RXD) |
| 3 | RX in, GPIO2 | pin 8 (GPIO14 TXD) |
| 4 | STOP in, GPIO44 (pulled up on the board) | pin 11 (GPIO17) |

## Pi setup

1. `sudo raspi-config` > Interface Options > Serial Port: login shell **No**, serial hardware **Yes**. Reboot.
2. Add to `/boot/firmware/config.txt` so the STOP wire is driven high ("run") from early in the Pi's start-up:
   ```
   gpio=17=op,dh
   ```
3. The port is `/dev/serial0`.

The STOP wire is low whenever the Pi is off or starting up without that line, and the elevator treats low as STOP. This is intended: the Pi controls everything.

## Board to Pi

| Message | Meaning |
| --- | --- |
| `HELLO BOS-ELEV 1.0` | Board started (also after every restart) |
| `STATE HOMING` | Driving down to the bottom after start-up |
| `STATE BOTTOM` | At the bottom, ready for `GO` |
| `STATE ARMED` | `GO` accepted, waiting for a can on the cart |
| `STATE UP` / `STATE TOP` / `STATE DOWN` | Moving up, at the top, moving down |
| `STATE STOPPED` | Stopped by the STOP wire or `STOP` message; waits for `RESET` |
| `STATE FAULT` | Stopped by a fault; waits for `RESET` |
| `FAULT <text>` | The fault description (sent just before `STATE FAULT`) |
| `BEER 1` / `BEER 0` | Beer-on-cart switch changed |
| `LOADED` | Sensor 4 has seen the beer on the train. Restart the train |
| `DONE <n>` | Cart back at the bottom; n = total beers delivered |
| `NOBEER` | No can arrived within 30 s of `GO`; back to `BOTTOM` |
| `POS <mm> <mm/s>` | Height and speed, every 250 ms while moving (-1 = height unknown, while homing) |
| `HB` | Heartbeat, once a second |
| `PONG` | Reply to `PING` |
| `STATUS <state> beer=<0/1> on_train=<0/1> beers=<n> faults=<n> travel=<mm>` | Reply to `STATUS` |
| `ACK <cmd>` / `NAK <cmd> <reason>` | Reply to each command |
| `RESTARTING` | Board is restarting after `RESET` |

## Pi to board

| Command | Effect | Refused when |
| --- | --- | --- |
| `GO` | Arm: the next can on the cart (held 1 s) sends it up | Not in `BOTTOM` (`NAK GO NOT_READY <state>`) |
| `STOP` | Stop now | Never |
| `RESET` | Clear `STOPPED` or `FAULT`; board restarts and homes | STOP wire still low (`NAK RESET STOP_WIRE_LOW`) |
| `STATUS` | Board replies with `STATUS ...` | Never |
| `PING` | Board replies `PONG` | Never |

## One delivery

```
Pi: train at loading spot          board: STATE BOTTOM
Pi -> GO                           board: ACK GO, STATE ARMED
Pi starts fridge                   (can lands)  BEER 1, STATE UP, POS ...
                                   board: STATE TOP
                                   (sensor 4 sees can on train)  LOADED, STATE DOWN
Pi restarts train
                                   board: DONE 413, STATE BOTTOM
```

Timeouts (settings in `main.py`): `ARM_TIMEOUT_MS` 30 s (then `NOBEER`), `ON_TRAIN_TIMEOUT_MS` 10 s (then `FAULT beer not on train ...`).

## Minimal Pi example (Python)

```python
import serial
from gpiozero import OutputDevice

stop_ok = OutputDevice(17, initial_value=True)    # high = run, low = STOP
link = serial.Serial("/dev/serial0", 115200, timeout=0.1)

def send(cmd):
    link.write((cmd + "\n").encode())

while True:
    line = link.readline().decode(errors="ignore").strip()
    if not line or line == "HB" or line.startswith("POS"):
        continue
    print("elevator:", line)
    if line == "STATE BOTTOM" and train_in_position():   # your reed switch check
        send("GO")
        start_fridge()                                     # your fridge dispenser
    elif line == "LOADED":
        start_train()                                      # your train control
```

`train_in_position`, `start_fridge` and `start_train` are placeholders for the rest of the system.
