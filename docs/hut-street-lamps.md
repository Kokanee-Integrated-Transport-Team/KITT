# Street lamps around the huts

Design for small HO street lamps around each block hut, lit between sunset and sunrise and powered
by the hut. Status: **design only**. Nothing is built, flashed, wired or bought without the owner's yes.

Owner, 2026-12-12 (relayed by Mom): "there should be little street lamps that go on around the block
huts when it is between sunset and sunrise. get someone to work on this. have the block hut power
them."

Lead: Block Controller Hut. LED drive advice: Block Occupancy Lights. Hut CAD:
`hardware/3d/block-hut/` (concrete-block communications building, the owner's pick).

## What the lamps are, and what they are not

- They're **scenery lights**. They are not signals and not status lights, and KITT never reads them.
- They show **warm white only**: no red, yellow or green, and they never flash. That way they can't be
  mistaken for a CROR aspect or for the block occupancy lights (white rows by the track, which wink or
  blink).
- Each lamp head is **hooded and points down**, and the lamps stand on the hut's back and end sides,
  away from signal sightlines. A driver at track level sees a lit pad, not a bare LED.

## How many, and the look (owner questions L1, L2)

Proposal: **3 per hut.**
- **2 pole lamps** at the corners of the hut's pad. Mid-1990s BC style: a wooden utility pole with a
  short arm and a cobra-head luminaire, as on rural roads and railway sites of the time.
- **1 wall pack** over the door, a small box light, as on concrete-block equipment buildings.

HO sizes, from a typical 7.5 m pole, 1.2 m arm and 0.6 m head:
- pole about 86 mm tall;
- arm about 14 mm;
- head about 7 mm long.

A 3 mm or 5 mm LED doesn't fit a 7 mm head. So either the head is drawn oversize around the LED, or
the lamp uses a pre-wired micro SMD LED (0603/0805 class). Which one depends on **the owner's LED
stock** (memory `owner-led-stock`: Amazon B073QMYKDM, specs not known). **Never guessed: owner question
L3.**

Printing: an 86 mm pole about 2.5 mm thick is fragile in FDM. The proposal is a printed base socket and
head on a brass tube pole, with the LED wires running down the tube. This is to be drawn once the LED is
known. Or the whole lamp is printed in resin, if the owner has a resin printer (question L4).

## Power and drive

Revised with Block Occupancy Lights' advice (docs/block-lights.md, PR 117; NXP PCA9685 datasheet
Rev. 4).

- **One PCA9685 channel per hut drives all its lamps together**, on one of the hut's own light
  boards, never on the 50 Hz servo board (0x42).
  - **Planned huts H1–H6, and the full layout:** channel 15 of the hut's block-light board (0x46). Each
    of these huts drives only its own block's 3 occupancy lights, so that board has spare channels.
  - **Hut 0 now:** its 0x46 is full (all six blocks), so the lamps take a spare channel on a signal
    board, channel 15 of 0x48 (channels 12–15 are spare in PR 129's map). The exact channel is to be
    agreed with Pin Map and Turnout Stop Lights.
  - **Per-hut 0x46 channel map** (one block per hut; Block Occupancy Lights, who will also add it to
    `docs/block-lights.md` as "full-size hut"):

    | Channel | Use | Wiring |
    |---|---|---|
    | 0, 1, 2 | block lights 2, 3, 4 | sourced |
    | 3 | block light 5 (self-flashing) | sunk |
    | 4–14 | spare | — |
    | 15 | street lamps, via the N-MOSFET | sourced |

    Hut 0's 0x46 is different (full; ch14/15 are light 5, sunk). Never copy hut 0's map onto a hut
    board.
  - The PWM gives a dusk fade-in for free, with no Mega timing needed.
- **Fail dark:** each lamp is wired **sourced** (channel → R → LED → GND), so it is dark whenever
  nothing drives it. PCA9685 outputs are LOW at power-up and whenever OE is high (MODE2 defaults; every
  channel starts full OFF), and each board's OE has a pull-up at the board, so a reset or an unplugged
  Mega leaves them dark. Lamps lit at noon would be a false message, so dark is the proposal (owner Q
  L7).
- **Current:** a PCA9685 output sources at most 10 mA at 5 V. Three lamps at about 5 mA each is about
  **15 mA per hut**, which is over that, so the channel drives a **low-side logic-level N-MOSFET** (gate
  pull-down, so LOW still means dark). Pick one specified for full turn-on at Vgs = 4.5 V (Rds(on) given at 4.5 V),
  because the gate sees the board's 5 V. Each lamp has its own series resistor, **R = (5 V − Vf) / I**,
  with Vf and the current from the chosen LED's datasheet.
- **Supply:** the light board's own 5 V supply (`psu_acc`, memory `arduino-own-power`), with its ground
  tied to the Mega's through the I2C/OE cable. Not the Mega's 5 V pin.
- **Wiring:** out through the hut's back-wall "local" notch to each lamp's socket.
- **Inventory:** one item per lamp, as a pwm-channel row with driver = the board item and
  `shared = true` (PR 110 convention).

## Night or day: who decides

**The Pi decides; the hut follows.**

1. The Pi computes sunset and sunrise with the standard NOAA solar equations (sun 0.833° below the
   horizon), from each hut's location and the Pi's own clock and timezone.

   **Locations** (owner, 2026-12-12: "creston for beer loading. vancouver for beer unloading"). Each
   is computed from its own longitude, though both are on Pacific time today:

   | End | Place | Latitude | Longitude | Source |
   |---|---|---|---|---|
   | beer loading | Creston, BC | 49.0975° N | 116.513056° W | Canadian Geographical Names Database, key JAIUJ (geogratis.gc.ca) |
   | beer unloading | Vancouver, BC | 49.261111° N | 123.113889° W | Canadian Geographical Names Database, key JBRIK |

   Which huts count as the loading end and which as the unloading end isn't set yet. The test table's
   spots aren't placed, and Fridge and Track Lift know where loading and unloading happen. Nor is it
   set what the huts in between use: the nearer end, or a split point. Owner questions L5a and L5b;
   **not guessed**. Until a hut is assigned, its lamps get NIGHT UNKNOWN, which means off. The code is stdlib `math` only,
   per CLAUDE.md. If the clock isn't synchronised (no NTP and no set RTC), the Pi sends UNKNOWN.
2. The Pi sends each hut `NIGHT <1|0|UNKNOWN> NEXT <seconds to the next change>`:
   - **hut 0 now:** a line from `mega_feed` to the Mega over USB. That is a new Pi → Mega write path:
     opt-in, off by default, owner's yes, and `mega_feed` stays the port's single owner;
   - **planned huts:** a field in each RS-485 poll.
3. The hut sets its lamp channel from NIGHT. It also keeps the NEXT countdown (millis), so **with the
   Pi offline the lamps still switch at the predicted time.** The Mega's clock source drifts a little; this is
   checked on the bench.

**Failure behaviour (they're scenery, so they fail dark, never "on" by guess):**

| Situation | Lamps |
|---|---|
| Mega booting, reset or unplugged | off (PCA9685 outputs LOW, OE pulled up, sourced wiring) |
| Hut booted, no NIGHT received yet | off |
| Pi offline after a NIGHT message | follow the NEXT countdown for up to 24 h, then off |
| NIGHT UNKNOWN (Pi clock not set, location not configured) | off |
| Lamp supply missing | off (nothing else affected; they share no channel with signals) |

## KITT LINK (view only)

The hut's view shows the lamp state (ON/OFF), its source (AUTO, with today's sunset and sunrise and
the location name), and the time of the last NIGHT message.

A manual **ON / OFF / AUTO override** is noted for later. It's a new command path to the huts, so it
needs its own design and the owner's yes, and it goes through the permission modes. KITT LINK sends
nothing for now.

## Test table first (hut 0)

Hut 0's Mega lives in the central control enclosure, the Columbia Brewery building. So the first lamps
stand around that enclosure. Central Control Enclosure has kept two pole-socket spots: the front-west
corner, and beside the annex entrance door, where the wall light goes too. The wire runs from the 5 V
light supply in the power storey, through the annex, out a small hole by the door. The pole base
diameter and socket depth come from the lamp CAD once the LED is known. When the planned H1–H6 arrive, each gets the same 3 lamps.

Bench steps, each needing the owner's yes:
1. One lamp, its LED and resistor on the 5 V light supply, with the MOSFET driven from a spare PCA9685
   channel.
   Measure the current and check the colour beside a signal head.
2. Compute sunset and sunrise on the Pi for the owner's location, and compare them with a published
   table.
3. The NIGHT and NEXT line to the hut: lamps follow; unplug the Pi feed and check the countdown switches
   them on time; reset the Mega and check they stay off until NIGHT arrives.

## Owner questions

| # | Question |
|---|---|
| L1 | How many lamps per hut (3 proposed: 2 poles + 1 wall pack)? |
| L2 | Pole style: wooden pole with a cobra head (proposed) or a steel pole? |
| L3 | Which LEDs (size, colour temperature, Vf and current), from the stock (B073QMYKDM) or a purchase you confirm first? Warm white about 2700–3000 K is proposed. Orange high-pressure sodium is the realistic 1990s look, but it's close to a yellow aspect, so it isn't recommended near the track. |
| L4 | FDM with a brass tube pole, or resin? |
| L5 | Decided: Creston, BC for the beer-loading end and Vancouver, BC for the unloading end. |
| L5a | Which huts are at the loading end and which at the unloading end? |
| L5b | Huts in between: use the nearer end, or a split point (where)? |
| L6 | With the Pi offline, follow the countdown for up to 24 h, then off (proposed), or hold the last state? |
| L7 | When nothing drives them (Mega lost), dark (proposed, sourced wiring) or lit (sunk wiring)? |
