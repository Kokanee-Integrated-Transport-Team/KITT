# Commissioning the occupancy sensors

Commissioning proves that every sensor sits at the block (or turnout, or siding end) it is assigned
to in the layout folder's `occupancy.toml`, and that it reads what KITT expects. The occupancy engine
(`services/pi_services/occupancy.py`) trusts a sensor only once it is commissioned.

**Required before the full layout runs anything automatically.** Scheduled runs, right-of-way
diverts and beer runs need every block they use KNOWN clear. Only a commissioned detector, or logic
built on commissioned detectors, can say a block is clear. Until every sensor on a run's blocks is
commissioned and signed off below, the run is refused, and only driving by hand is possible (with a
warning in the blocks whose occupancy is UNKNOWN).

What an uncommissioned sensor does now:

- **Detector:** its reading is shown. OCCUPIED is believed (and can halt KITT if no train can be
  there), but it only widens where a train may be: it never pins a train to that block, because the
  detector is not yet proved to sit there. CLEAR is never believed: the block stays UNKNOWN, and a
  train's possible span runs past it.
- **RFID reader or direction pair marked `placeholder = true`:** not used at all.
- **IR foul sensor (turnout):** a missing or unknown reading counts as fouled, so no turnout is
  thrown. None is fitted yet.
- **Siding IR sensor:** a yielding train's position in the bypass cannot be verified; it must be
  stopped by eye before the exit.

## Turnout controllers: flashing (D-439)

Installed turnout Megas are flashed on the bench only. Before a turnout Mega is taken to the bench, its
12 V supply, DCC tap, frog feed and CAN lead are unplugged. The Pi never connects straight to a turnout
Mega's USB port (D-439, P5-9). One more USB isolator is bought only if in-place updates become routine.

## Who and when

- **Test track (the 4' x 8' oval):** one person may commission, as for any live test
  (CONTRIBUTING.md).
- **Full-size layout:** two people, with the emergency stop in reach of one of them (CONTRIBUTING.md
  safety rules). One person makes the sensor read; the other watches KITT LINK and fills in the table.
- Again after any wiring change on that sensor, a board swap, or a firmware change that renames a
  channel or a sensor number.

An admin wizard in KITT LINK will step through this later (not built yet). Until then, print the
checklist from the layout's own `occupancy.toml`:

```bash
python3 -m services.pi_services.occupancy --layout kitt/layouts/oval-4x8
```

It prints one numbered step per sensor: what to do, and what KITT must show.

## Procedure

Before you start:

1. Open KITT LINK on the Monitor tab. A BD20 detector senses current in a rail feeder, so with no
   DCC on the rails no current flows and a detector step cannot show OCCUPIED. Every detector step
   therefore needs DCC on the rails. Track power comes on only after the power ban (D-215 as amended
   by D-451) is lifted and only with the yes of the owner or the person at the hardware for that
   power-on. The ban: no power returns to the layout, the test oval or any replacement EX-CSB1
   (command station or booster) until all of these are true: (1) the USB isolators are bought and
   fitted in line, so that every USB link between an EX-CSB1 and the Pi, and the link between the Pi
   and the Mega, goes through a fitted isolator, with no bare USB link from either EX-CSB1 to the
   Pi, and each supply's 0 V is confirmed floating (D-451, D-327 item 2); (2) the H6 check of each
   thing that was connected during the 2026-12-15 fault and is powered again has passed and is
   recorded (D-215, D-451); (3) `main` has passed the audit of D-660; (4) Ron has recorded in
   `decisions.md` that 1 to 3 are met. Before power returns to the full layout, GFCI protection also
   covers the layout's mains supply and the outlet that mains tools use (D-327 item 1, D-331,
   D-451), and Ron records in `decisions.md` that it is fitted and tested. None of this is met today
   (see `CLAUDE.md`, "No power after the fault"). The feeder rule also holds at all times: the track
   feeders are unplugged at every EX-CSB1 before the track is cleaned or any mains tool touches it,
   and everything is unplugged for vacuuming (D-208, D-436; `docs/SAFETY.md`, "Cleaning and
   power-off procedure"). Until the ban is lifted, commissioning stops before the first detector
   step. Lifting the ban allows power, not a live run: a step that moves a train also waits for the
   holds on live runs in `CLAUDE.md` ("Named test-oval exceptions"; D-441, D-440, D-481, D-400,
   D-670), starting with a latching TRACK POWER STOP fitted and proven on the bench. None of them is
   met today. With power on and a step that does not need a loco to move, place locos or resistor
   wheelsets by hand.
2. Clear the layout of every loco and car (check by eye). Every commissioned detector must read
   CLEAR. A detector that reads OCCUPIED on an empty layout fails at once.

For each sensor, do the step's **Do**, and check the step's **Expect** on KITT LINK:

- **Block detector** (`[[detectors]]`): put one loco, or a wheelset with a resistor across it, on that
  block only. Within 2 s that block (and no other) shows OCCUPIED with `[S]` on the plan, and the
  Sensors tab shows the sensor's line (`OCC B1 OCCUPIED` for a Mega channel, `<Q n>` for a CSB1
  input). Take it off: CLEAR within 2 s. Repeat at both ends of the block and in the middle: a block
  with a dead spot fails. If a different block lights up, the sensor is wired to the wrong block: fix
  the wiring or `occupancy.toml`, then start this sensor again.
- **RFID reader** (`[[rfid_readers]]`): pass a tagged loco slowly over it. One `TAG` line with that
  loco's tag, and KITT places the loco in the reader's block. Pass an untagged loco: no read.
- **Direction pair** (`[[direction_pairs]]`): run a tagged loco through the pair CW (as seen on the
  track plan from above: west to east along the north side), then CCW. CW: the `cw_first` reader reads
  first and the loco shows CW; CCW: the other reader first. Each reader reads the tag only once per
  pass. If both read at once, the readers are closer than one tag's read range: move them apart.
- **Turnout IR foul sensor** (`[[foul_ir]]`): hold a car in the turnout's fouling zone: FOULED; take
  it away: CLEAR. A throw is refused while FOULED.
- **Siding IR sensor** (`[[siding_ir]]`): stop a loco at that end of the bypass: ON; back it away:
  OFF.

Dropouts: KITT ignores a CLEAR that lasts less than `clear_holdoff_s` (`[timing]` in
`occupancy.toml`, 1 s on the oval) after OCCUPIED: the block stays OCCUPIED until the CLEAR has
lasted that long. Board-side debounce is much shorter (the BD20 Mega sketch's is 50 ms), so this
hold-off is what stops a dirty wheel or rail from showing a block CLEAR under a train (and then halting KITT
when it reads OCCUPIED again). While checking a detector, watch for flicker with a train standing
still: a block that drops out for longer than the hold-off fails. Clean the wheels and track, or
raise the hold-off (every CLEAR then shows that much later).

Trains must be detectable along their whole length, or the engine cannot tell when a train's tail has
left a block. Give the last car of every train a resistor wheelset, and check it on one detector as
above (the block must stay OCCUPIED until the last car has left it).

When a sensor passes, record it in `occupancy.toml`: for a detector set `commissioned = true`, `date`
and a short `notes` line (who, what was checked); for a reader, pair or IR sensor fill in its `block`
or `turnout`, and set `placeholder = false`. Then fill in the table below and commit both files
(no personal names in git: use initials or a role, for example "owner").

## Sign-off

| # | Sensor | Kind | Assigned to | Checked (Do / Expect) | Date | By | Second person (full layout) |
|---|---|---|---|---|---|---|---|
| 1 | mega:B1 | detector | west_curve | UNCOMMISSIONED 2026-12-12 (owner): BD20 unwired. Was accepted 2026-12-11. Redo the loco on/off test after rewiring | | | n/a (test track) |
| 2 | RFID-A | RFID reader | PLACEHOLDER: not placed | | | | |
| 3 | RFID-B | RFID reader | PLACEHOLDER: not placed | | | | |
| 4 | DIR-1 | direction pair | PLACEHOLDER: not placed | | | | |
| 5 | IR-T1 | turnout IR | T1 (PLACEHOLDER: not fitted) | | | | |
| 6 | IR-T2 | turnout IR | T2 (PLACEHOLDER: not fitted) | | | | |
| 7 | IR-T3 | turnout IR | T3 (PLACEHOLDER: not fitted) | | | | |
| 8 | IR-T4 | turnout IR | T4 (PLACEHOLDER: not fitted) | | | | |
| 9 | IR-NB-W | siding IR | north_bypass, A end (PLACEHOLDER) | | | | |
| 10 | IR-NB-E | siding IR | north_bypass, B end (PLACEHOLDER) | | | | |
| 11 | IR-SB-W | siding IR | south_bypass, A end (PLACEHOLDER) | | | | |
| 12 | IR-SB-E | siding IR | south_bypass, B end (PLACEHOLDER) | | | | |

The other five blocks of the test track (east_curve, north_main, north_bypass, south_main,
south_bypass) have no detector yet. On the full layout every block gets one, and each gets a row here.
