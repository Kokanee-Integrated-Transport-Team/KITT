# BOS-1 Beer Order Station

A wall-mounted card reader for beer orders. A card tapped on the window is read by a PN532 (13.56 MHz), and the
LED ring shows the answer from the Pi. Everything for BOS-1 is in this folder and in `firmware/bos1/`.

| Folder | What | Status (2026-12-18) |
| --- | --- | --- |
| `firmware/bos1/` | Station program `main.py`, message list, reader and LED ring tests | Reader and 24-LED ring work on the perfboard. Not yet tested with the Pi |
| `housing/` | The case: front plate, diffuser, reader carrier, back box. `rev2/` for the 72 mm ring and 40 mm deep box, `rev3/` light-tight inserts | rev3 not printed or test fitted |
| `perfboard/` | The hand-built board in use now: wiring and solder sheets | Built and working |
| `pcb_v1/` | BOS-1 station circuit board, to replace the perfboard | Designed, not ordered |
| `pcb/` | KITT node board for turnouts, **not for BOS-1**. It shares this folder only for history | On hold: KITT plans an Arduino Mega in each track box |

## Facts both chats agreed on

| Item | Value |
| --- | --- |
| Board | Waveshare ESP32-S3-Zero, in sockets |
| Reader | Red PN532 V3, switches set to SPI: SCK GP1, MISO GP2, MOSI GP4, SS GP5 |
| LED ring | 24 LEDs, 72 mm outside, data on GP6 (`RING_LEDS = 24` in `main.py`) |
| Pi link now | 3.3 V serial, station TX GP7, RX GP8, 9600 baud (`BOS1_PROTOCOL.md`) |
| Power now | The perfboard's own 5 V supply. USB alone does not power the reader or the ring |

## Open items

1. **Board v1 power and Pi link differ from the perfboard.** It powers everything from the Pi through the Zero's
   USB-C and plans the Pi link over USB serial. `main.py` still uses the GP7/GP8 serial link. Decide before
   ordering the board, then change the firmware to match.
2. **Board v1 buzzer on GP12:** `main.py` has no buzzer code yet.
3. **Board v1 LED level shifter:** the perfboard drives the ring straight from GP6 and works. Board v1 adds a
   74AHCT1G125, which is the safer design.
4. The rev3 case parts are not printed or test fitted.
