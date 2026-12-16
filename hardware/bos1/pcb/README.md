# KITT node board v3

> **Do not order yet (design review, 2026-12-15).** To settle first:
>
> 1. **Is this board wanted?** `hardware/wiring/inventory.toml` puts IR sensors and RFID on the Arduino Mega, and turnout servos on the Mini Maestro if servos are used.
> 2. **Which RFID for the trains?** KITT lists 125 kHz readers. This board takes the 13.56 MHz PN532. They cannot read each other's tags.
> 3. **An unplugged IR sensor may read as clear.** Each IR input is pulled up to 3.3 V, so with sensors that go low when they detect something, a broken wire looks clear. KITT's rule is that unknown counts as fouled. The fix depends on the sensor model, which is not chosen.
> 4. **How does each board talk to the Pi?** Several boards need several serial links, or USB, or Wi-Fi.
> 5. **Try it on a breadboard first:** one servo, one reader and one IR sensor together.

**Plan (2026-12-15):** two boards per siding, one at each turnout, so 4 boards for the two sidings of the test layout. The BOS-1 may keep its existing prototype board and box. No buzzer.

| Each siding | Board at one end | Board at the other end |
|---|---|---|
| Servo, SV1 | 1 | 1 |
| PN532 reader A | 1 | 1 |
| IR sensors (5 per siding) | 3: IR1 to IR3 | 2: IR1, IR2 |
| SV2 | free for a frog relay (5 V module with a 3.3 V signal input), if chosen | same |

Each board has 5 IR ports and the LED port, so one board could also take all 5 sensors of a siding if its cables reach.

Open: frog power (relay or frog juicer), and whether the two cube readers are close enough to a board (cable about 30 cm or less) or need a fifth.

One circuit board for three jobs: the BOS-1 order station, RFID reader points and turnouts. All boards are ordered the same; you only fit the parts each job needs.

Status: designed and checked in KiCad, **not yet built or tested**. Order a small batch first.

- Size 40 x 46.4 mm, 2 layers. The BOS-1 back box must be reprinted for it, see "BOS-1 box".
- All connectors stand upright on the top side.
- Controller: Waveshare ESP32-S3-Zero in sockets, USB-C at the "USB END".
- Power: 5 V only. BOS-1: 2 A supply. Two servos: 3 A supply.

## What goes on each board

| Part you fit | BOS-1 | Reader point | Turnouts |
|---|---|---|---|
| ESP32-S3-Zero + two 1 x 9 sockets (J1, J2) | yes | yes | yes |
| 5 V supply wires (J9) | yes | yes | yes |
| Pi serial wires (J5) | yes | yes | yes |
| PN532 reader A (J3), 1 x 6 header | yes | yes | if needed |
| PN532 reader B (J4), 1 x 6 header | no | if needed | if needed |
| WS2812 LED (J6), 1 x 3 header: DIN, GND, 5 V | yes | no | optional |
| Servo 1, servo 2 (J7, J8), 1 x 3 headers | no | no | yes |
| IR sensor 1 to 5 (J10 to J14), 1 x 3 headers | no | if needed | yes |
| C2, 470 uF 10 V, 8 mm wide, 3.5 mm lead spacing | no | no | yes |

J9 (5 V in) is a 2-pin JST VH 3.96 mm upright plug, B2P-VH, which only goes in one way. Check the red wire lands on +5V before first use, because ready-made leads differ. J5 (Pi) is a 1 x 3 header. C2 sits close to J6 and the ESP32, so fit it last, upright, and use one no wider than 8 mm.

**Pin order**

- Readers, from the USB end: SCK, MISO, MOSI, SS, VCC, GND. This is meant to match the red PN532 V3's SPI header, with its last two pins (IRQ, RSTO) unused. **Check it against the print on your reader.**
- Servos: S, V (5 V), G. IR sensors: S, V (**3.3 V**), G. These seven ports are 3.0 mm apart, so plugs up to about 2.9 mm wide fit side by side. Sensor outputs must not exceed 3.3 V.

## What the factory fits (36 parts, top side only)

| Ref | Part | Job | LCSC |
|---|---|---|---|
| F1 | Resettable fuse, 2.6 A hold | Cuts off on a short | C49318461 |
| Q1, Q2 | AO3401A | Blocks a reversed 5 V supply | C15127 |
| D1 | SMAJ5.0A | Clamps voltage spikes | C10758 |
| D2 | SS34 | Stops USB power feeding the 5 V rail | C8678 |
| U2 | 74AHCT1G125 | Lifts the LED data signal to 5 V | C7484 |
| C1, C3, C7, C9 | 22 uF | Steadies 5 V | C45783 |
| C5, C6, C8 | 10 uF | At each reader and on 3.3 V | C15850 |
| C4 | 100 nF | At U2 | C14663 |
| R1, R4, R5, R12, R14 to R16, R21 | 330 ohm | LED data, Pi serial, IR sensors | C23138 |
| R7, R8 | 220 ohm | Servo signals | C22962 |
| R2, R3, R6, R9 to R11, R13, R17 to R20, R22 | 10 k | Hold signals steady at power-up | C25804 |

F1, D1 and U2 are "extended" parts at JLCPCB (extra loading fee each). All were in stock on 2026-12-15.

## Pins

| ESP32-S3-Zero | Use | | ESP32-S3-Zero | Use |
|---|---|---|---|---|
| GP1 | SCK, both readers | | TX (GP43) | IR sensor 4 |
| GP2 | MISO, both readers | | RX (GP44) | IR sensor 3 |
| GP3 | Servo 1 | | GP13 | IR sensor 1 |
| GP4 | MOSI, both readers | | GP12 | IR sensor 5 |
| GP5 | Reader A SS | | GP11 | IR sensor 2 |
| GP6 | LED ring data | | GP10 | Reader B SS |
| GP7 | Serial out, to adapter **RXD** | | GP9 | Servo 2 |
| | | | GP8 | Serial in, from adapter **TXD** |

The BOS-1 pins are the same as on the prototype board, so `main.py` needs no pin changes. TXD and RXD at J5 are the **adapter's** pins. The readers share SCK, MOSI and MISO, so a fault on one can stop both. **Two readers on one board is not tested:** it needs each reader to let go of MISO when its SS is high. If they clash, use one reader per board. The IR4 pin may pulse for a moment at power-up, so do not put anything that moves on it.

## Wired link and wireless backup

The 3-wire serial link to the Pi stays the main link. The Wi-Fi backup uses the ESP32-S3-Zero's own radio and needs no extra parts. **The firmware for Wi-Fi backup, reader B, the servos and the sensors is not written yet.**

## Ordering (JLCPCB)

1. Upload `factory/kitt-node-gerbers.zip`. 2 layers, 1.6 mm, 1 oz copper.
2. Turn on PCB Assembly, Economic, top side.
3. Upload `factory/BOM.csv` and `factory/CPL.csv`.
4. **Check part rotation in the preview against `kitt-node-top.png`**, mainly Q1, Q2, U2, D1 and D2. KiCad and JLCPCB do not always agree on rotation, and a wrong one means a dead board.

## Check before ordering

- Reader pin order, as above.
- Antenna end: the copper-free area assumes the Zero's antenna is at the end away from the USB-C plug. Look at the module to confirm.

## BOS-1 box

Settings for `make_order_station.py` (box coordinates, mm):

| | Old | New |
|---|---|---|
| Board outline | x -10 to 30, y 27.6 to 66.5 | x -10 to 30, **y 20.1 to 66.5** |
| Top posts | unchanged (about x -8 and 28, y 64.5) | same |
| Bottom posts | | **x -7.8 and 27.8, y 22.3** |

**The box also needs to be deeper.** Only 6 mm is free above the lower part of the board. An upright header with a standard jumper plug needs about 22 mm including the wire bend (estimate, measure yours). That means about 16 mm more depth, roughly 46 mm in total instead of 30.

## First power-up

On USB alone the readers, LED ring and servos have no power, because D2 blocks it. Test with the 5 V supply connected.

1. Nothing plugged in: meter between +5V and GND at J9 must not beep.
2. 5 V on, Zero out: about 5 V at reader A 5V; slightly less at the first pin of J1.
3. Power off, fit the Zero, then one reader, then one servo at a time.

## Check results (KiCad 10.0.8)

- Schematic check: 0 errors. Missing connections: 0. Copper spacing errors: 0.
- 8 "courtyard" errors accepted: parts closer than KiCad's standard margin. Six are the bottom ports, set 3.0 mm apart on purpose. One is C2 beside the LED header J6 (about 0.2 mm), one is D2 beside a mounting screw. Use M2 screws with heads 4 mm wide or less, no washers.

Rebuild with `bash check.sh` then `bash export.sh`. Edit `design.py` to change parts or pins.
