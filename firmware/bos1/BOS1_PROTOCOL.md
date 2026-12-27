# BOS-1 order station to Raspberry Pi link

3-wire serial cable from the station's prototype board to a 3.3 V USB-to-serial adapter plugged into the Pi. Text lines ending in a newline, 9600 baud, 8N1. Cable run 5 m or less.

| Station lead | Zero pin | Adapter |
| --- | --- | --- |
| PI RX (station TX) | GP7 | RXD |
| PI TX (station RX) | GP8 | TXD |
| GND | GND | GND |

Use an adapter with 3.3 V logic (set its jumper to 3.3 V if it has one). Do not connect the adapter's 5 V or 3.3 V pin: the station has its own power. The adapter appears on the Pi as `/dev/ttyUSB*`; add a udev rule on its serial number so the name does not change between restarts.

The Pi must send a line at least every 3.5 s (`HB` once a second). With no line from the Pi, the station shows the offline pulse and ignores taps.

## Station to Pi

| Message | Meaning |
| --- | --- |
| `HELLO BOS-1 1.0` | Station started (also after every restart) |
| `READER OK <version>` / `READER FAULT not responding` | PN532 found, or not found (the station retries every 5 s) |
| `TAP <id> <uid>` | Card tapped. `id` = order number 1 to 9999, `uid` = card UID in hex, for example `04A1B2C3D4E5F6`. The same card held on the reader is sent once |
| `STATE <state>` | Ring state changed: `IDLE`, `READING`, `ACCEPTED`, `QUEUED`, `REJECTED`, `OFFLINE`, `FAULT` |
| `HB` | Heartbeat, once a second |
| `PONG` | Reply to `PING` |
| `STATUS <state> reader=<0/1> taps=<n> order=<id>` | Reply to `STATUS` |
| `ACK <cmd> [id]` / `NAK <cmd> <reason>` | Reply to each command |

## Pi to station

| Command | Ring | Notes |
| --- | --- | --- |
| `OK <id>` | Green fill, then green chase | Order accepted and delivery started. The chase stops at `DONE` (or after 2 min) |
| `QUEUED <id>` | Amber spin | Order accepted, waiting behind another delivery. Send `OK <id>` when its delivery starts |
| `NO <id>` | Two red flashes | Refused: unknown card, limit reached and so on |
| `DONE <id>` | Back to blue breathing | Delivered |
| `CANCEL <id>` | Two red flashes | Accepted order could not be delivered (`NOBEER`, elevator fault) |
| `HB` | None | Keeps the station online |
| `PING` | None | Station replies `PONG` |
| `STATUS` | None | Station replies `STATUS ...` |
| `TEST <state>` | Shows that state | For checking the lights, for example `TEST QUEUED` |

Answer a `TAP` within 4 s. With no answer, the station shows the red flashes and forgets that tap.

## One order

```
station: TAP 12 04A1B2C3D4E5F6      ring: blue spin
Pi -> OK 12                         ring: green fill, green chase
(Pi runs the delivery: train, GO to the elevator, fridge, LOADED, DONE from the elevator)
Pi -> DONE 12                       ring: blue breathing
```

## Minimal Pi example (Python)

```python
import time
import serial

link = serial.Serial("/dev/ttyUSB0", 9600, timeout=0.1)

def send(cmd):
    link.write((cmd + "\n").encode())

last_hb = 0
while True:
    now = time.monotonic()
    if now - last_hb >= 1:
        send("HB")
        last_hb = now
    line = link.readline().decode(errors="ignore").strip()
    if line.startswith("TAP "):
        _, order_id, uid = line.split()
        if card_allowed(uid):          # your card list
            send("OK " + order_id)
            start_delivery(order_id)   # your delivery sequence; send "DONE <id>" when finished
        else:
            send("NO " + order_id)
```

`card_allowed` and `start_delivery` are placeholders for the control program.
