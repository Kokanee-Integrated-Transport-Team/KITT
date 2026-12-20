# Beer elevator control board, Rev H

Design files for the beer elevator controller, Rev H (2026-12-19). Approved for ordering on issue #153 (D-287); the assembly price has since changed and is waiting on the owner (Q-080). Not ordered, not built, not tested.

Bench testing only: powered from its own bench supply and not connected to the layout, the test oval, the CSB1 or the Pi until D-215 is met (D-264).

## Board

100 x 40 mm, 2 layers, 24 V input.

| Function | Part | Notes |
| --- | --- | --- |
| Controller | Waveshare ESP32-S3-Zero in two 1x9 sockets (J10, J11) | Its USB-C port is the link to the Pi (D-267). |
| Backup link | TI ISO7742DWR digital isolator (U4) to J5 | UART on GP1 / GP2 for a USB-to-serial adapter, which powers the isolated side. Never wired to the Pi header (D-266, D-287). |
| STOP | Local stop button on J6, GP44 | Wired closed to run. An open wire, unplugged button or unpowered board reads STOP (4.7 k pull-down). |
| Motor driver | BigTreeTech TMC2209 V1.3 in a StepStick socket | MS1 = MS2 = 3V3; UART write-only from GP43 through 1 k. |
| 24 V input | J1 screw terminal, F1 3 A slow-blow SMD fuse, D1 reverse-polarity diode, C1 470 µF 35 V | |
| 5 V supply | TI LMR51430 buck (U1) | Feeds the LED and fan connectors and, through D2 and JP1, the Zero's 5V pin. |
| Inputs | Six JST-XH inputs | 10 k pull-up to 3V3, 4.7 k series, 100 nF. IN4 has a sensor power pin, 3V3 or 5V by solder jumper JP2. |
| LED outputs | Two WS2812 outputs through a 74AHCT125 (U3) | 330 R series. |

D-242: the Pi's USB cable is data only. Use a USB isolator or a VBUS-cut cable between the board and the Pi (printed on the back of the board). D-225: a NODE- tag box is printed on the back; the number comes when the board is added to the inventory.

## Files

| Path | Contents |
| --- | --- |
| `BeerElevator_RevH_gerbers.zip` | Gerber and drill files for PCBWay |
| `pcb/BOM_RevH_factory_assembly.csv` | Parts PCBWay fits (16 lines, 49 surface-mount parts per board) |
| `pcb/BOM_RevH_full.csv` | All parts, including the 7 through-hole lines fitted by hand |
| `pcb/RevH_pick_and_place_top.csv` | Placement file for assembly (solder jumpers left out) |
| `pcb/board.kicad_pcb`, `pcb/board.kicad_pro` | KiCad 10 board |
| `pcb/board.py` | Schematic as code (SKiDL); writes `board.net` |
| `pcb/drc.json` | Design rule check of `board.kicad_pcb` |
| `pcb/beer.pretty` | Project footprint library |
| `pictures/` | Board renders and the board in the elevator's bottom box |

## Checks

- KiCad design rule check, all severities: 0 unconnected items. Two courtyard overlaps are intentional (solder jumper JP1 beside C1; the isolator U4 beside the Zero socket J10). One silkscreen warning.
- Socket rows checked against Waveshare's published ESP32-S3-Zero pinout.
- The Gerbers load correctly in PCBWay's online viewer.
- Not reviewed by another person. The TMC2209 V1.3 marking is still to be confirmed on the part.

## Rebuilding

The scripts use absolute paths on the author's machine (KiCad 10 under `%LOCALAPPDATA%\Programs\KiCad\10.0`). `pcb/build.sh` runs netlist, placement, routing and the rule check; `pcb/export_all.sh` writes the factory files and pictures.

## Not in this PR

The firmware changes (stop on a missed heartbeat and on a USB disconnect) are not included. They change the elevator's STOP behaviour, so they wait for riley316's approval of the timeouts and stop logic. They will follow in a separate PR.
