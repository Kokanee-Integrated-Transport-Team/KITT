# BOS-1 Beer Order Station

A wall-mounted card reader for beer orders. A card tapped on the window is read by a PN532 (13.56 MHz), and the
LED ring shows the answer from the Pi. Everything for BOS-1 is in this folder and in `firmware/bos1/`.

| Folder | What | Status (2026-12-18) |
| --- | --- | --- |
| `firmware/bos1/` | Station program `main.py`, message list, reader and LED ring tests | Reader and 24-LED ring work on the perfboard. Not yet tested with the Pi |
| `housing/` | The case: front plate, diffuser, reader carrier, back box. `rev2/` for the 72 mm ring and 40 mm deep box, `rev3/` light-tight inserts, `rev4/` full reprint with the front plate text corrected to HAPPINESS | rev3 and rev4 not printed or test fitted |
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

## Reader and tags in use

| Item | What we have | Notes |
| --- | --- | --- |
| Reader | Generic red "PN532 NFC RFID Module V3" board, about 43 x 40 mm, NXP PN532 chip, 13.56 MHz. Bought as a kit on Amazon. The seller and brand were not recorded | Mode switches set to SPI. The same red V3 board is sold under many brand names |
| Tags | The two that came in the reader kit: one white card (credit card size) and one key fob | Type not confirmed. Kits of this kind normally include MIFARE Classic 1K ("S50") tags. `main.py` reads only the tag's ID number, at 13.56 MHz ISO 14443A |

**Smaller tags are available.** The PN532 reads 13.56 MHz ISO 14443A tags in other shapes, including coin tags and
thin stickers about 25 mm across (sold as MIFARE Classic or NTAG213 / NTAG215 stickers). A sticker could go on a
phone case, a mug or a membership card. Not tested here yet. Points to check before buying:

1. Read distance is shorter with a small tag than with the card. Test through the case window.
2. A plain sticker does not read when stuck on metal. Tags sold as "on-metal" or "anti-metal" are made for that.
3. 125 kHz tags (often sold as "EM4100" or "ID" fobs) look the same and do not work with this reader.

## Open items

1. **Board v1 power and Pi link differ from the perfboard.** It powers everything from the Pi through the Zero's
   USB-C and plans the Pi link over USB serial. `main.py` still uses the GP7/GP8 serial link. Decide before
   ordering the board, then change the firmware to match.
2. **Board v1 buzzer on GP12:** `main.py` has no buzzer code yet.
3. **Board v1 LED level shifter:** the perfboard drives the ring straight from GP6 and works. Board v1 adds a
   74AHCT1G125, which is the safer design.
4. The rev3 case parts are not printed or test fitted.
