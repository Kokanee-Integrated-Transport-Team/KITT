# BOS-1 station board v1 (2026-12-17)

Designed, passes KiCad DRC. **Not ordered, built or tested.** Factory files (Gerbers, BOM, placement) are not made yet.

![top](render_top.png)

## What it does

54 x 46 mm, 2 layers. Replaces the perfboard in the BOS-1 order station.

| Part | Use |
| --- | --- |
| ESP32-S3-Zero in two 1x9 sockets | Its own USB-C, at the bottom edge, goes to the Pi for power and data |
| J3, JST-XH 6 | PN532: SCK GP1, MISO GP2, MOSI GP4, SS GP5, 5V, GND (same pins as the perfboard) |
| J4, JST-XH 3 | LED ring: 5V, DIN, GND. U1 74AHCT1G125 shifts GP6 to 5 V, R1 330R, R2 10k pull-down, C1 470 uF |
| J5, JST-XH 3 | Pi serial backup: TX out GP7, RX in GP8, GND |
| BZ1 | 12 mm passive buzzer on GP12 through Q1 MMBT3904, D1 flyback |
| F1 | 0.75 A PTC on the 5 V rail |
| J6, JP1 | Optional external power, see below |

## Power jumper JP1

| Jumper | Power |
| --- | --- |
| USB (pins 2 and 3), normal | The Pi powers everything through the Zero's USB-C |
| EXT (pins 1 and 2) | A USB-C charger in J6 powers the reader, LED ring and buzzer. The Pi powers only the Zero. The two supplies are never joined |

If the station is moved beyond a USB cable's reach: charger in the Zero's own USB-C, jumper on USB, Pi link through J5 or a USB-over-Cat-6 extender.

Estimated draw on USB: about 0.5 A (LED cap 300 mA in `main.py`, PN532 and ESP32 about 100 mA each, estimates). A Pi 5 gives 1.6 A in total to its USB ports only with a 5 V 5 A supply; otherwise 600 mA total.

## Check before ordering

1. The Zero's 5V pin is tied to its USB VBUS (a third-party pinout guide says so; Waveshare's schematic not checked).
2. The LED count on the ring: 24 (confirmed 2026-12-18; `RING_LEDS = 24` in `firmware/bos1/main.py`).
3. Firmware: move the Pi link from UART (GP7/GP8) to USB serial.

## Files

| File | Use |
| --- | --- |
| `bos1_station_v1.kicad_pcb` | The board (KiCad 10) |
| `bos1_parts.py` | Part positions, footprints and nets |
| `make_bos1_pcb.py` | Builds the board: run with KiCad's Python. Set `KICAD10_FOOTPRINT_DIR` to KiCad's footprint folder |
| `show_pads.py` | Prints pad positions for routing |
| `drc.json` | Last DRC report: 0 violations, 0 unconnected |
