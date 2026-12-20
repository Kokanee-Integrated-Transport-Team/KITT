# Beer elevator control board, Rev H

Design files for the beer elevator controller, Rev H (2026-12-19, revised 2026-12-20). Approved for ordering on issue #153 (D-287); the assembly price has since changed and is waiting on the owner (Q-080). The files are with PCBWay for review. Not built, not tested.

Revised 2026-12-20, after the D-287 approval (see "Changes on 2026-12-20" below): PCBWay's file review found vias on solder pads, and a fan switch was added.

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
| Motor supply switch | J2 "MOTOR SW", 2 pin JST-XH | A connector for a switch in series with the motor supply: it sits between the 24 V rail after F1 and D1 and the driver's motor supply pin (with C1). The 5 V buck is fed ahead of J2, so the logic stays powered with the switch open. With nothing across J2 the driver has no motor supply. J2 is not the stop circuit; STOP is the button on J6. |
| 5 V supply | TI LMR51430 buck (U1) | Feeds the LED and fan connectors and, through D2 and JP1, the Zero's 5V pin. |
| Inputs | Six JST-XH inputs | 10 k pull-up to 3V3, 4.7 k series, 100 nF. IN4 has a sensor power pin, 3V3 or 5V by solder jumper JP2. IN5 shares GP9 with the fan switch (JP3). |
| LED outputs | Two WS2812 outputs through a 74AHCT125 (U3) | 330 R series. |
| Fan | 5 V fan on J7, switched on its low side by Q1 (AO3400A) from GP9 | On/off or PWM. D3 across the fan. R36 holds the gate high, so the fan runs while the ESP32 boots or if GP9 is not driven. Solder jumper JP3, bridged 1-2 as made: GP9 drives the fan and the IN5 port is not connected. Cut 1-2 and bridge 2-3: GP9 reads IN5 and the fan runs all the time. |

D-242: the Pi's USB cable is data only. The accepted Pi connections are listed under "Power and Pi link" below. D-225: a NODE- tag box is printed on the back; the number comes when the board is added to the inventory.

## Power and Pi link

Power: the board runs from its own 24 V DC supply on J1, through fuse F1 (24 V DC supply, model to be confirmed by the owner). That supply powers the whole board, including the ESP32-S3-Zero: the 5 V buck (U1) feeds the Zero's 5V pin through D2 and JP1, and the 3V3 rail comes from the Zero's 3V3 pin.

JP1 is bridged as made. Cutting JP1 gives the "Zero runs from USB only" mode printed on the back of the board. That mode is for bench programming and early bench testing only, with 24 V off and nothing else connected. It is not used in the finalized install, where the board runs from its own supply.

Pi link, requirement: the Pi is never connected so that it shares power or ground with the board. The accepted arrangements are:

1. On the layout: J5 only. A USB-to-serial adapter plugs into the Pi's USB port and connects to J5. J5 goes through the on-board ISO7742 isolator (U4), so the adapter's supply powers only the isolated side (D-266, D-267, D-287, D-333).
2. On the bench only: the Zero's USB-C port, for programming, with 24 V off, or through an inline USB isolator if 24 V is on. The Zero's USB-C port is never connected to the Pi on the layout.

The Zero's 5V pin is understood to be tied to its USB power pin (VBUS) inside the module. This is not confirmed against the Waveshare schematic. For that reason the isolator is required when USB-C is used with 24 V present.

The silkscreen on the back of the board still reads "ISOLATOR OR VBUS-CUT CABLE". The requirement in this README governs: a VBUS-cut cable alone is not accepted.

## Files

| Path | Contents |
| --- | --- |
| `BeerElevator_RevH_gerbers.zip` | Gerber and drill files for PCBWay |
| `pcb/BOM_RevH_factory_assembly.csv` | Parts PCBWay fits (18 lines, 53 surface-mount parts per board) |
| `pcb/BOM_RevH_full.csv` | All parts, including the 7 through-hole lines fitted by hand |
| `pcb/RevH_pick_and_place_top.csv` | Placement file for assembly (solder jumpers left out) |
| `pcb/board.kicad_pcb`, `pcb/board.kicad_pro` | KiCad 10 board |
| `pcb/board.py` | Schematic as code (SKiDL); writes `board.net` |
| `pcb/drc.json` | Design rule check of `board.kicad_pcb` |
| `pcb/beer.pretty` | Project footprint library |
| `pictures/` | Board renders and the board in the elevator's bottom box |

Parts list note: the ESP32-S3-Zero module and the TMC2209 driver module are not on the factory assembly list; they plug into sockets. The full list shows the TMC2209 (U2) as fitted by the owner. The Zero module itself is not a line in either list (only its sockets J10 and J11 are); it is also to be fitted by the owner.

## Checks

- KiCad design rule check, all severities: 0 unconnected items. Two courtyard overlaps are intentional (solder jumper JP1 beside C1; the isolator U4 beside the Zero socket J10). One silkscreen warning.
- Via-on-pad check (`pcb/via_in_pad.py`, every via against every pad): 0 of 282 vias touch a pad. Via rings are at least 0.1 mm clear of every pad. KiCad's rule check does not flag a via in a pad of the same net, so this check is separate.
- Every GND pad is joined by track as well as by the pours.
- Socket rows checked against Waveshare's published ESP32-S3-Zero pinout.
- The 2026-12-19 Gerbers loaded correctly in PCBWay's online viewer. The revised Gerbers have not been checked there yet.
- Not reviewed by another person. The TMC2209 V1.3 marking is still to be confirmed on the part. The AO3400A and 1N4148WS part choices are to be confirmed by PCBWay's parts review.
- Fuse F1 is a Littelfuse 0452003.MRL (2410 size, 6.10 x 2.69 mm body per the maker's 452/454 datasheet) on KiCad's NANO2 451/453 footprint. The pad match is to be confirmed by the assembler.

## Changes on 2026-12-20

1. Vias moved off solder pads. PCBWay's review found vias in pads (about 48 of 290), where solder can drain into the hole during assembly. The router now keeps every via clear of every pad, and the board was re-routed. Routing order changed to suit: GND tracks are laid after the other nets, except C9 and C12, which are joined first.
2. Fan switch added: Q1, D3, R35, R36 and solder jumper JP3 (see the Fan row above). The fan connector J7 moved 1.2 mm left. The fan was wired straight to 5 V before.
3. The Zero's GND pin (J10 pin 2) has a solid pour connection.
4. Factory parts went from 16 lines and 49 parts to 18 lines and 53 parts. The parts list and the placement file changed, so the assembly quote will change.

No firmware uses GP9 for the fan yet; until it does, the fan runs whenever the board has power.

## Rebuilding

The scripts use absolute paths on the author's machine (KiCad 10 under `%LOCALAPPDATA%\Programs\KiCad\10.0`). `pcb/build.sh` runs netlist and placement, then `pcb/route_and_check.sh` (routing, ground ties, clean-up, the rule check and the via-on-pad check); `pcb/export_all.sh` writes the factory files and pictures.

## Not in this PR

The firmware changes (stop on a missed heartbeat and on a USB disconnect) are not included. They change the elevator's STOP behaviour, so they wait for riley316's approval of the timeouts and stop logic. They will follow in a separate PR.

No firmware is in this folder. The board is not to be run with a motor until the firmware stop on a missed heartbeat or lost link is approved by the owner and merged.
