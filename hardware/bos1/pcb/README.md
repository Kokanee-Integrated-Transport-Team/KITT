# KITT node board v1

One circuit board for three jobs: the BOS-1 order station, RFID reader points and turnouts. All boards are ordered the same; you only fit the parts each job needs.

Status: designed and checked in KiCad, **not yet built or tested**. Order a small batch first.

- Size 40 x 38.9 mm, 2 layers, same outline and screw holes as the BOS-1 prototype board (hole positions measured from its drawing, so check against the box with a 1:1 print before ordering).
- Controller: Waveshare ESP32-S3-Zero in sockets, USB-C at the "USB END".
- Power: 5 V only. BOS-1: 2 A supply. Two servos: 3 A supply.

## What goes on each board

| Part you fit | BOS-1 | Reader point | Turnouts |
|---|---|---|---|
| ESP32-S3-Zero + two 1 x 9 sockets (J1, J2) | yes | yes | yes |
| 5 V supply wires (J9) | yes | yes | yes |
| Pi serial wires (J5) | yes | yes | yes |
| PN532 reader A (J3) | yes | yes | if needed |
| PN532 reader B (J4) | no | if needed | if needed |
| LED ring (J6) | yes | no | no |
| Servo 1, servo 2 (J7, J8) | no | no | yes |
| C2, 470 uF 10 V, 8 mm wide, 3.5 mm lead spacing | **no, too tall for the box** | no | yes |
| Buzzer, passive piezo only (J10) | optional | optional | optional |

On the BOS-1, solder wires straight into the holes: parts on the lower half must stay under 6 mm tall. On other boards, 2.54 mm pin headers fit the same holes. C2 sits close to J1, J6 and J7, so fit it last.

## What the factory fits (25 parts, top side only)

| Ref | Part | Job | LCSC |
|---|---|---|---|
| F1 | Resettable fuse, 2.6 A hold | Cuts off on a short | C49318461 |
| Q1, Q2 | AO3401A | Blocks a reversed 5 V supply | C15127 |
| D1 | SMAJ5.0A | Clamps voltage spikes | C10758 |
| D2 | SS34 | Stops USB power feeding the 5 V rail | C8678 |
| U2 | 74AHCT1G125 | Lifts the LED data signal to 5 V | C7484 |
| C1 | 220 uF 6.3 V | Steadies 5 V | C970693 |
| C3, C7 | 22 uF | Steadies 5 V | C45783 |
| C5, C6 | 10 uF | At each reader | C15850 |
| C4 | 100 nF | At U2 | C14663 |
| R1, R4, R5 | 330 ohm | LED data and Pi serial | C23138 |
| R7, R8 | 220 ohm | Servo signals | C22962 |
| R12 | 100 ohm | Buzzer | C22775 |
| R2, R3, R6, R9 to R11, R13 | 10 k | Hold signals steady at power-up | C25804 |

F1, D1, U2 and C1 are "extended" parts at JLCPCB (extra loading fee each). All were in stock on 2026-12-15.

## Pins

| ESP32-S3-Zero | Use | | ESP32-S3-Zero | Use |
|---|---|---|---|---|
| GP1 | Reader A SCK | | GP13 | Reader B SCK |
| GP2 | Reader A MISO | | GP12 | Reader B MISO |
| GP4 | Reader A MOSI | | GP11 | Reader B MOSI |
| GP5 | Reader A SS | | GP10 | Reader B SS |
| GP6 | LED ring data | | GP9 | Servo 2 signal |
| GP3 | Servo 1 signal | | RX (GP44) | Buzzer |
| GP7 | Serial out, to adapter **RXD** | | GP8 | Serial in, from adapter **TXD** |

The BOS-1 pins are the same as on the prototype board, so the current BOS-1 `main.py` needs no pin changes. The labels TXD and RXD at J5 are the **adapter's** pins. Each reader has its own four signal wires, so one faulty reader cannot block the other.

## Wired link and wireless backup

The 3-wire serial link to the Pi stays the main link. The Wi-Fi backup uses the ESP32-S3-Zero's own radio and needs no extra parts. **The firmware for Wi-Fi backup, reader B and the servos is not written yet.**

## Ordering (JLCPCB)

1. Upload `factory/kitt-node-gerbers.zip`. 2 layers, 1.6 mm, 1 oz copper.
2. Turn on PCB Assembly, Economic, top side.
3. Upload `factory/BOM.csv` and `factory/CPL.csv`.
4. **Check part rotation in the preview against `kitt-node-top.png`**, mainly Q1, Q2, U2, C1, D1 and D2. KiCad and JLCPCB do not always agree on rotation, and a wrong one means a dead board.

## Check before ordering

- Antenna end: the copper-free area assumes the Zero's antenna is at the end away from the USB-C plug. Look at the module to confirm.
- Print `kitt-node-top.png` at 40 mm wide and hold it against the box posts.

## First power-up

On USB alone the readers, LED ring and servos have no power, because D2 blocks it. Test with the 5 V supply connected.

1. Nothing plugged in: meter between +5V and GND at J9 must not beep.
2. 5 V on, Zero out: about 5 V at reader A 5V; slightly less at the first pin of J1.
3. Power off, fit the Zero, then one reader, then one servo at a time.

## Check results (KiCad 10.0.8)

- Schematic check: 0 errors. Missing connections: 0. Copper spacing errors: 0.
- 6 "courtyard" errors accepted: parts closer than KiCad's standard margin. Three involve C2 (not used on the BOS-1), three are parts beside mounting screws. Use M2 screws with heads 4 mm wide or less, no washers.

Rebuild with `bash check.sh` then `bash export.sh`. Edit `design.py` to change parts or pins.
