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

- **One output per hut drives all its lamps together.** In the approved hut-0 map, **D6** (free since
  the Pi temperature bar left D2–D13; PWM on Timer4) drives a logic-level N-MOSFET. Every hut uses the
  same pin, including H3–H6, which have no signal boards.
  - Why not a PCA9685 channel? It works on hut 0 (each signal board has spare channels 12–15). But on the
    planned H3–H6 the only board is the occupancy board, and on hut 0 that one is full. One Mega pin is
    the same everywhere.
- **Supply:** the hut's own 5 V light supply (memory `arduino-own-power`: LED driver boards on their
  own 5 V), not the Mega's 5 V pin. Each lamp has its own series resistor:
  **R = (5 V − Vf) / I**, with Vf and the maximum current from the chosen LED's datasheet.
- **Current:** proposed about 5 mA per lamp (HO lamps look right dim), so about **15 mA per hut for 3
  lamps**. Confirm on the bench from the LED's datasheet. A fade in and out is possible with PWM on D6.
- **Gate pull-down** (100 kΩ) so the lamps are **off** whenever the Mega isn't driving D6: at boot,
  during a reset or with the Mega unplugged.
- **Wiring:** out through the hut's back-wall "local" notch to each lamp's socket.

## Night or day: who decides

**The Pi decides; the hut follows.**

1. The Pi computes sunset and sunrise from a **real location** (owner question L5) and its clock, with
   the standard NOAA solar equations (sun 0.833° below the horizon). The code is stdlib `math` only,
   per CLAUDE.md. If the clock isn't synchronised (no NTP and no set RTC), the Pi sends UNKNOWN.
2. The Pi sends each hut `NIGHT <1|0|UNKNOWN> NEXT <seconds to the next change>`:
   - **hut 0 now:** a line from `mega_feed` to the Mega over USB. That is a new Pi → Mega write path:
     opt-in, off by default, owner's yes, and `mega_feed` stays the port's single owner;
   - **planned huts:** a field in each RS-485 poll.
3. The hut sets D6 from NIGHT. It also keeps the NEXT countdown (millis), so **with the Pi offline the
   lamps still switch at the predicted time.** The Mega's clock source drifts a little; this is
   checked on the bench.

**Failure behaviour (they're scenery, so they fail dark, never "on" by guess):**

| Situation | Lamps |
|---|---|
| Mega booting, reset or unplugged | off (gate pull-down) |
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
stand around that enclosure. The layout is agreed with Central Control Enclosure, and wiring runs from
the enclosure's light supply to D6 on hut 0. When the planned H1–H6 arrive, each gets the same 3 lamps.

Bench steps, each needing the owner's yes:
1. One lamp, its LED and resistor on the 5 V light supply, with the MOSFET driven from a bench Mega.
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
| L5 | The location for sunset and sunrise (your real location, or Creston BC for the model's setting), or a fixed schedule instead? |
| L6 | With the Pi offline, follow the countdown for up to 24 h, then off (proposed)? |
