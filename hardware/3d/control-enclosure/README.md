# Central control enclosure (Columbia Brewery)

The 3D-printed building inside the test table's west curve. It holds the Pi 5, the Mega and its sensor
shield, a PCA9685 servo board (the Mini Maestro is dropped, owner 2026-12-12), a DCC input board, the EX-CSB1, two USB hubs, the power supplies and the power bar.

**Stage: concept 1, waiting for the owner's approval (2026-12-12).** No printable parts have been
released, and nothing is printed or wired yet. Concept page:
https://claude.ai/artifact/TRJfujfDEBrXw7zwNti8w1 (source in `concept/`, images in `renders/`).

## Files

| File | What it is |
|---|---|
| `params.scad` | Every size. Each one is either sourced (cited on its line) or an allowance named `*_allow` until the owner measures |
| `control_enclosure.scad` | The building. `view` = assembled, lids_off, cutaway, power_open, exploded, fan_tower or deck_plan |
| `../common/fan_tower.scad` | Three-fan cooling-tower module, shared with the Block Controller Hut and the Turnout Stop Lights |
| `POWER.md` | Power options and safety note (owner question 2026-12-12), with sources and owner questions |
| `renders/` | Concept images |
| `concept/index.html` | Concept page for the owner |

## Render

OpenSCAD 2021.01. The Pi has no system package installed, so a copy is unpacked under
`~/.local/opt/openscad-deb` and run through `~/.local/bin/openscad`.

```bash
openscad -D 'view="assembled"' --imgsize=1400,1000 --camera=240,140,120,60,0,25,1250 -o front.png control_enclosure.scad
```

## Layout

- **Power storey**, floor to the deck at 100 mm: the power bar along the rear wall with the supplies in it. It is reached
  through the removable lower west panel (two halves), or through the annex east wall. Owner go-ahead 2026-12-12: every Arduino
  has its own supply on the same power bar as the CSB1, and USB is data only after the swap. LED driver boards and servos share their
  own 5 V supply. Allowed for: Pi 5 V, CSB1 12 V, LED+servo 5 V, hubs, Mega 1, Mega 2 and 3 (future), fans 12 V. Lights and fans
  never draw through an Arduino's regulator, and grounds are common. Supply sizes are allowances until the owner confirms models.
  DC cords rise through a west-wall deck slot (at the Megas' barrel jacks) and the rear slot (Pi, hubs, CSB1, 5 V to the PCA9685 boards). View
  `power_plan` shows it from above.
- **Deck**: 4 lift-out tiles with M3 nut pockets on a 20 mm grid. Each board sits on a printed sled that bolts anywhere on it.
- **Electronics storey**, 100 to 230 mm: the Mega, the PCA9685 servo board, the DCC input board and two spare Mega spaces at the front under the west lid. The Pi 5
  and the hubs sit at the back under the fans. The CSB1 is on the east side, with the future EX-MotorShield8874 stacked on it.
- **Roof**: two gravity lids lift off, with no tools. The fixed rear strip carries the cooling tower.
- **Downspouts**: hollow U-channels with snap covers, one wiring group each (Test Table Wiring, PR 106). East wall, 62 mm from
  the front: DCC trunks, 22 x 15 mm outside, about 16 % fill with nine 16 AWG wires. Rear wall at 40 mm: B1's feed through its
  BD20. Rear at 230 mm: logic (Mega). Rear at 360 mm: servo (PCA9685). Rear channels are 16 x 12 mm. The mains cord leaves at
  the rear-west corner.
- **Light panel** (`light_panels.scad`). Owner 2026-12-12: back to the first EPICAC layout, no thermometer shape, every light the
  same size, all in ONE square panel with small printed dividers between the groups. The panel is 114 x 114 mm on the front wall,
  west half. Temp bar (10, LED 1 at the bottom) up the left; the LIVE TEST light (PR 135, owner to confirm) in its own cell above it;
  track power G R Y in its own top-right cell (owner approved the panel with that change); EPICAC 8 x 8 in the middle; the blue beer-order row underneath. Dividers are 1.2 mm ribs, 2 mm proud.
  Behind it: a retainer clamping the LED rims, EPICAC's driver allowance (70 x 55 x 35) at the top, and the temp-bar PCA9685 (0x43)
  at the bottom. Two keyed 2 x 5 ribbons (EPICAC's; status: 5 V, SDA, GND, SCL, GND, OE, G, R, Y, LIVE TEST). The tower front is
  plain. Install stack as before: hole led_d + 0.15, rim against the plate back, 2 mm retainer with 4 x M2, and 4 x M3 from inside into
  the bezel. LED size is still a placeholder (5 mm).
- **Airflow, two compartments** (owner 2026-12-12: two PC fans, vertical, one per compartment). Both are 80 mm (80 x 80 x 25,
  71.5 mm hole square: to check on the fans bought), the largest that fits the 96 mm power storey. Power storey: in through the
  west panel and east louvres, out the rear wall by its own fan (exhaust). The deck is solid, with cable slots closed by grommet
  strips. Controller storey: a filtered intake fan in the west wall plus the front louvres, out through the 3-fan cooling tower,
  which stays. Fans mount with 4 x M3 x 35 and nuts through the printed louvred grille, the wall and the fan. Switching: the
  controller fan shares A14 with the tower; the power fan is proposed on A15 (unclaimed). Each has its own MOSFET, diode and
  fail-on gate pull-up. 12 V from the fans' supply.

## Fans (proposed, not wired)

Mega **A14** (used as a plain digital output; D44 and D30 are proposed for the block lights, and every PWM pin is taken) drives one logic-level N-MOSFET
(for example an IRLZ44N) for all three fans. It has a 220 Ω gate resistor, a 10 kΩ gate pull-up to the Mega's 5 V (so the
fans are ON at power-up and during a reset), and a 1N5819 flyback diode across the fans. Unknown = fans on: at power-up and on a
watchdog. The fan output needs a kitt_mega change, which belongs to the Mega Firmware session and goes to Mom as a major change first. The load is 3 × 0.12 A = 0.36 A at 12 V. The fans switch
on and off with hysteresis. The proposal is on at 35 °C and off at 30 °C, measured inside the electronics storey, and on if
the sensor fails. The Mega has no temperature sensor of its own. The owner approves the thresholds and the sensor.

## Waiting on the owner

Scale (1:86 or 1:87), the clear space inside the west curve, the fan's hole pitch and hole size (size known: 40 x 40 x 10 mm), which PCA9685 breakout, a sensor shield
photo and stack height, the USB hubs, the power supplies (plus a 5 V supply for EPICAC, about 0.5 A), the power bar, the printer
bed and fastener choice, and the LED size (3 or 5 mm).

## Now and next (owner 2026-12-12: six block huts "soon", one Mega today)

Nothing is removed for the huts step. Today's Mega keeps its space and wiring. The planned step keeps space for: the rear 360 mm
downspout as the hut-link exit (one RS-485 Cat5e daisy chain out plus six 12 V home-run pairs, about 24 % fill; widened to 22 x 15 mm), an RS-485 adapter beside
the hubs, and the huts' 12 V supply in the annex. Owner 2026-12-12: the enclosure keeps a Mega on USB for its own lights (EPICAC,
temp bar via its PCA9685, lamp), today and after the huts, so the front-row Mega stays for good.

## Street lamps (planned, not drawn)

Block Controller Hut PR 122 (docs/hut-street-lamps.md): hut 0's lamps stand round the brewery, 2 pole lamps and 1 wall light by
the annex entrance. They run from hut 0's Mega D6 through a MOSFET, on the 5 V light supply, about 15 mA. Kept free: pole sockets
just outside the base at the front-west corner and beside the annex entrance (`street_lamp_sockets` in params.scad). The wire runs from
the power storey through the annex wall. Count and LED are owner questions; the sockets get drawn once they're decided.

## Status-face board notes (from Pi Temperature Lights, 2026-12-12; electrical, for the build)

- Ribbon pinout, keyed 2 x 5: 1 = 5 V, 2 = SDA, 3 = GND, 4 = SCL, 5 = GND, 6 = OE (Mega D5), 7 = lamp G (D33), 8 = lamp R (D32),
  9 = lamp Y (D31), 10 = LIVE TEST (if confirmed; else spare). SDA and SCL each sit next to a GND; keep the ribbon short.
- Temp-bar PCA9685 at 0x43: A0 and A1 bridged, the rest open. Label it on the board.
- OE: many ready-made PCA9685 breakouts pull OE low on the board. A weak added pull-up then fights it and the outputs may not
  go dark when the Mega is gone. Either remove the breakout's OE pull-down, or use a strong pull-up (about 1 kohm to 5 V). Check
  the resistor on the chosen breakout's schematic (Datasheets session) once the board is named (owner question 9).
- I2C pull-ups: each breakout adds its own; count them across all boards on the Mega's bus (Pin Map / Cirkitt).
- LED current comes from the chip's VDD (sourcing): about 60 mA with all 10 lit at 470 ohm. Add a 0.1 uF cap at VDD if the breakout
  has none.
