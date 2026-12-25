# Wiring

Overview: Overview of layout wiring guidance.
Details: Summarizes wiring conventions and safety considerations.

Wiring guides and connection maps for the physical layout.

## System Overview
Wiring diagrams define how power, data, and sensor lines connect the layout. They
ensure the Pi, EX-CommandStation, microcontrollers, and sensors share a consistent
physical topology.

## Scope Breakdown
- **Pi**: Wiring guides cover Pi IO and power feeds.
- **EX-CSB1/EX-RAIL**: Track and accessory power wiring is specified here.
- **Web app**: UI status depends on wiring for sensors and outputs.
- **Python automation**: Wiring references support troubleshooting and maintenance.
- **Microcontrollers**: Wiring maps define UART, sensor, and actuator connections.
- **Sensors**: Wiring ensures sensor circuits match firmware expectations.
- **Messaging**: Sensor IDs align with MQTT topics from wiring docs.

## Control Flow
1. Wiring diagrams define the physical layout connections.
2. Installers wire the layout according to the diagrams.
3. Firmware and services use the documented IDs.

## Data Flow (authoritative sources)
- **Cable routes**: Wiring diagrams are authoritative.
- **Labeling**: Cable labels defined here are authoritative.
- **Connector pinouts**: Wiring diagrams are authoritative.

## Startup & Runtime Behavior
- Wiring validation occurs during commissioning.
- Updates should be reviewed before powering hardware.

## Operational Philosophy
- Maintain consistent labeling to simplify troubleshooting.
- Keep data wiring isolated from power runs.
- Validate wiring before firmware changes.

## Draft system drawing (with placeholders)

`kitt-system.toml` lists every device and every power and logic connection KITT knows about.
`kitt-power.svg` and `kitt-logic.svg` are wiring drawings generated from it, each with a wire
schedule. `kitt-system.svg` is the whole system on one page. KITT LINK's System tab draws the same
file, with power and logic, filters and the wire schedule (the Wiring tab was merged into it, 2026-12-12).

**These are drafts. Do not wire from them.** Solid items come from KITT's firmware and BOM notes
and have not been checked against the layout. Grey dashed items marked PLACEHOLDER are not known
yet. To fill one in, edit `kitt-system.toml` (set `status = "known"` once checked), then run:

```bash
python3 -m services.pi_services.link_system --write
```

A unit test fails if the SVGs are out of date with the TOML.

## Gauge and load checks (cirKITT Designer, first step)

`kitt-system.toml` can also carry electrical facts. cirKITT Designer's checks use them to say
whether a wire's gauge, a voltage drop, a fuse, a supply, a resistor-and-LED pair or a board's own
5 V regulator (input voltage, heat, current, and back-feed onto its 5 V rail) is suitable:

```bash
python3 -m services.pi_services.cirkitt_checks
```

Each result is OK, WARN, FAIL, CANNOT CHECK (with the facts it still needs) or NOT CHECKED (mains
wiring).

**Mains and voltage domains.** Mains is found whatever the tags (D-612, #261): a device with `mains =
true`, a supply with `supply_v` above 30 V, or a device that an `ac` link leaves (the outlet, an inverter, a
relay, whatever feeds it) is on the mains side, and so is every device fed from it, except a supply whose
`supply_v` is 30 V or less (a PSU). A supply of 30 V or less that an `ac` link leaves (a strip with a USB
port) is on the mains side itself, but its links tagged `dc` or `dcc` are its low output and pass no mains
on; an untagged one reads CANNOT CHECK. A link is mains when it is tagged `ac`, touches a mains-side device,
or is above 30 V. One link into a mains-side device is not mains by its place: a `dc` power link that runs
straight from a supply recording `supply_v` of 30 V or less (an inverter's battery side, a relay module's
coil supply). Only that link is checked: with any device between the supply and the mains-side device, the
link that enters the mains-side device never reads OK, because a device with no recorded voltage of its own
does not vouch for what leaves it (#261 N261-1). What it reads depends on the device between (round 10,
ruling 3 of the round 9 review). A device that the system file shows only passing current on (a fuse holder,
a switch, an e-stop) is one of kind `power`, not on the mains side, with no `supply_v`, `supply_a` or
`draw_a`, no `dcc_source = true` and no logic link into it, whose every feed is a `dc` power link of 30 V or
less from a supply recording `supply_v` of 30 V or less, or from another such device. A `dc` power link of 30 V or less from such a device into a
mains-side device reads `mains side` CANNOT CHECK, and so do its wires: not NOT CHECKED, because the files
do not show it on mains, and not OK, because no fact in the file says what the device passes on. The row asks
for the feed to be drawn as a `dc` link straight from the supply, with the fuse kept in the wiring file; that
is the only way to clear it. In the ERC a wire of such a link is no longer judged as mains. It is judged as
the DC that the link states (the voltage of the supply behind the fuse), so a pin that does not take that
voltage is an ERROR as on any DC link, and a net with no ERROR reads CANNOT CHECK naming the same fact,
never OK. With any other device
between (a CSB1, a relay module with `draw_a` or a logic link into it, a device that the outlet or a device
in doubt also feeds), or any other tag or kind on the link, the link is mains by its place whatever its tag:
its rows and its wires' rows read NOT CHECKED, and the ERC judges a wire that details it as mains, so a
low-voltage pin on that wire reads ERROR. The wire checks and the ERC also read the part placed for the
device between and for every device behind it: when one is placed as anything but a part of two or more
passive pins with no port (so as a relay or an inverter, with a typed pin or a port), the wire is mains again. A wire of such a link that reaches a mains pin (a contact of
the relay, the outlet) is on mains by that pin whatever the link reads. Mains rows are NOT CHECKED:
OK rows are dropped, WARN and FAIL rows stay. A device downstream of mains whose voltage cannot be told
(a supply with no `supply_v`, or one whose links out are tagged `dc` or `dcc`, even with `volts` on them)
gives its power links (and links tagged `ac`, `dc` or `dcc`), out of it and into it, and wires joined to it,
a `mains side` CANNOT CHECK row asking for `supply_v` on the device where the doubt starts; no row of theirs
reads OK (a link into it: #261 Z261-2). In the ERC a wire of a link into it from a device that is not in
doubt itself is still judged as the DC or DCC that the link states: a pin that does not take it is an ERROR,
and a net with no ERROR reads CANNOT CHECK. A wire of a link out of it has no voltage that can be judged. One link into it is still checked, the same one as for a mains-side
device: a `dc` power link straight from a supply recording `supply_v` of 30 V or less. A row about a device
rests on its links: a board's `regulator input`, `regulator heat`, `regulator current` and `rail voltage`
rows do not read OK when their feed link is mains or held in doubt, its `regulated rail` row when any power
link into the board is (links tagged `ac` included), and a supply's `supply load` row when any power link out
of it is. A booster output's `supply vs trip current` row does not read OK
when any power link that takes its current from the same supply is, behind a fuse too. Their FAIL and WARN rows stay; an OK row becomes CANNOT CHECK naming that link's fact (#261
Z261-1). In the animation's current colours a wire that is mains or may be stays grey. A logic link
counts as mains by place only when it leaves a mains-side device; a logic link that leaves or enters a device
in doubt is not held back (see Limits). The ERC's voltage-domain rule reports a conductor that joins two domains
(mains, DCC, DC of different voltages) as ERROR. On mains, every pin of a part rated for low voltage is ERROR, a power supply's output pins included; a pin rated 125 V or more (a PSU's AC input) is CANNOT CHECK, and an unrated pin is judged by the rest of its part file (below). The mains line is 125 V (D-658,
`MAINS_RATED_V` in cirkitt_erc.py). On a mains-side part, a pin rated 125 V or more is on mains whatever its port or type, and a part-file mark on it gets a WARN. A pin the part file marks as low voltage (a
`[[drives]]` or `[[loads]]` pin, a logic pin, or a pin rated below 30 V) is off mains, and mains onto it is ERROR; this includes a marked pin rated 30 V to 124.9 V. Such a rating does not say whether the pin is a low-voltage one (an SSR control input rated 32 V) or an under-rated mains contact (120 V), so anything it is wired to reads CANNOT CHECK, never OK, in the ERC and in the wire checks; for a correct SSR control wire that row stays, and the datasheet settles it. A pin marked only by a `[[loads]]` port or by its type, with no `v_max` at all, is in the same doubt (a mains lamp's L recorded as a load and a strip's outlet typed `output` have the same marks as an SSR's control input): anything it is wired to reads CANNOT CHECK asking for `v_max`, in the ERC and in the wire checks, until the part file rates the pin; a rating below 30 V settles it as low voltage (#261 N261-3). A `[[drives]]` pin needs no rating for this: the part file states that the part makes that DC or DCC output itself. An unmarked pin rated 30 V or more is on mains. A pin on mains is judged against the line: below it, ERROR; at or above it, CANNOT CHECK. An unmarked, unrated pin is CANNOT CHECK on a part that has low-voltage marks (a relay module's coil GND). On a part with no low-voltage marks it is on mains: the source (a mains-side device that no link feeds, the outlet) is not reported, and a part that a link feeds, or with no power link at all but joined to another one's mains (a strip, terminal block or receptacle), gets one CANNOT CHECK row per part asking for `v_max`, so a part file that leaves the rating out never reads cleaner than one that gives it. A wire is mains by its link, or by a pin of a mains-side device that is on mains (the same pin classes). On a part that is not mains-side, a pin reached by mains is ERROR when the part file rates it below the line or marks it or the part low voltage, and CANNOT CHECK when it does not say. The mains input of a PSU fed from the mains side is on mains even when no wire to the outlet is drawn: a pin rated 125 V or more that is not in a `[[drives]]` port. An unrated, unmarked pin of a PSU reads CANNOT CHECK, whether a link feeds the PSU or not (#261 Z261-5); only a PSU with a link into it, and none from the mains side or from a device in doubt, has no mains input. On DCC, every pin reached is judged, pins joined by a bridge included: a pin rated below the track voltage (`v_max`, or `volts` on its `[[loads]]` port) is ERROR, a rated pin with no track voltage recorded CANNOT CHECK, and an unrated one CANNOT CHECK unless it is a `[[loads]]` pin that takes DCC or a `track_through` pin (the feeder in a BD20's sense hole). On DC, the plus of a supply on its own minus, on a ground or on a load's return is ERROR (a short or reversed polarity); on the minus of another floating supply it is CANNOT CHECK (supplies in series are not added up). Every rated pin is compared, outputs included; DC on a pin that takes DCC (a track's rails) is ERROR, and an unrated pin that is not an output driving the net is CANNOT CHECK, one row per conductor. A USB pin takes 5 V. DC and DCC are followed through a part whose pins nothing in its file separates or joins (a fuse, a switch, a relay contact, a resistor, an LED): if something behind it may not take the voltage, or a DC plus reaches a return with no resistor in the path, the part gets one CANNOT CHECK. A wire whose link is one of several between the same two devices is judged by the one that brings power, whatever their order in the file; with more than one that brings power it reads CANNOT CHECK in the wire checks; the ERC reads CANNOT CHECK too unless a source on the wire's net is at the voltage of one of those links, which it then takes as the link meant. A `[[loads]]` port takes the kind its part file states; with no kind it takes DCC on a system device of kind `track` and DC elsewhere. 30 V is the
CSA C22.1 extra-low-voltage limit as remembered (UNVERIFIED); it may only ever be lowered (D-578).
Limits: line, neutral and earth are one mains domain; an outlet whose links are all tagged another net,
with no `supply_v`, `mains = true` or `volts` above 30 V, is not found (a panel that feeds the outlet by an
untagged link, for one: the outlet is found, the panel is not); an unrated supply with only a
logic link out is not flagged; a logic link that leaves or enters a device in doubt (downstream of mains,
voltage not recorded) keeps its OK rows, though the same link out of a mains-side device is NOT CHECKED; a
relay or inverter recorded like a fuse (kind `power`, none of the facts above, and not placed or placed as a
part with passive pins only) whose mains output is tagged `dc` into a mains-side device reads CANNOT CHECK
at the link and on its wires, and the ERC judges those wires as the DC the link states, not as mains (a pin
that takes that DC reads CANNOT CHECK, not ERROR), where a relay recorded with its `draw_a` or its control
link reads NOT CHECKED and ERROR: neither reads OK; a controller between a low supply and a mains-side device (a
Mega's 5 V pin feeding a relay module) still reads NOT CHECKED and ERROR; a wire with no link of its own
keeps its OK rows when another wire on its net details a link that is mains or in doubt (the ERC reports
the net); an unrated
`[[drives]]` pin on a mains-side part is taken as the DC or DCC output its port states;
behind an unsure supply, the unrated pins of a board with low-voltage marks and no `[[drives]]` port get no
row from the ERC (the wire checks give them a `mains side` row); mains is not followed through a fuse or
switch, whose own pins read CANNOT CHECK; two DCC outputs joined together are not reported. A fact that is not in the file is reported as missing; it is never
guessed. The thresholds are adjustable settings (D-334): the defaults are the values in
`docs/cirkitt-designer.md` 9.5, and `hardware/wiring/cirkitt-settings.toml`, when it exists, changes them
for the command line, the routing report and the cirKITT GUI. A value outside its recommended range on
the strict side is flagged on every report; a value looser than its range is refused (D-578). Values in
the file merge with the defaults, and each WARN value must not exceed its FAIL value: to tighten a FAIL
value below its default WARN, set the WARN value too. A file that cannot be used stops the command line
and the routing report (exit 2), and the GUI then gives no threshold verdicts. The checks are advice only
and touch no hardware. A device downstream of an unrated supply is still checked against what its part
file says: mains onto a Mega pin is ERROR whatever the supply; the unknown voltage only turns a pass into
CANNOT CHECK, and that row names the supply to record. Protective earth onto a PSU's DC minus reads
ERROR, like line or neutral. Not covered yet: a mains part placed only in a wiring file (not a system
device) gives no mains domain.

Fill in a fact once it is known. All are optional; numbers must be above 0. Lengths are one way, in
metres (the report also shows feet and inches).

| On | Field | Meaning |
|---|---|---|
| device | `supply_v`, `supply_a` | a supply's output voltage and current rating |
| device | `mains` | `true`: the device is on the mains side (an outlet, strip, relay or switch on mains) |
| device | `draw_a` | worst-case current the device draws; on a track, the trains on it |
| device | `regulator_v` | output of the board's own linear regulator (an Arduino's 5 V) |
| device | `regulator_w` | that regulator's safe dissipation in watts, cited (it depends on the board's copper) |
| device | `regulator_vin_max` | the regulator's absolute maximum input voltage, cited |
| device | `regulator_vin_low`, `regulator_vin_high` | the board's recommended input voltage range, cited |
| device | `regulator_dropout_v` | the regulator's worst dropout voltage, cited |
| device | `regulator_a` | the regulator's output current rating, cited |
| device | `dcc_source` | `true` for a command station or booster output stage (makes DCC track power), `false` for a device that only passes or uses DCC (a detector, reverse-loop module or rectifier). Unset: a device that is not a track section with DCC links out and none in is taken as a booster; one with a DCC link in reads CANNOT CHECK on its DCC group until this is recorded. Recorded `false` with DCC links out and none in also reads CANNOT CHECK (the record contradicts itself). A booster's DCC signal input is recorded as a logic link |
| device | `part` | the exact part id. Today it is read only to know a USB isolator (`adafruit-usb-isolator-2107`) or a board: a title never makes a device an isolator, and it counts only with status `known`, once it is fitted |
| link | `net` | `dc`, `ac` (mains: not checked), `dcc` (track power) or `logic` |
| link | `volts` | voltage on the link, when there is no supply upstream with `supply_v` |
| link | `awg` | wire gauge, 10 to 30 |
| link | `colour` | insulation colour(s) as bought, e.g. `"red/black"` |
| link | `length_m` | one-way length in metres |
| link | `bundle` | every wire with load current run together in the bundle or cable, the link's own out-and-back pair included; 2 or fewer means the pair alone (derates the gauge; `cirkitt_wire.factor`) |
| link | `current_a` | running current, when known or measured (otherwise worked out from `draw_a`) |
| link | `fuse_a` | fuse rating on this link |
| link | `trip_a` | the booster output's short-circuit trip current (DCC links) |
| link | `output` | on a booster output link, its output terminal (e.g. `"OUT_1"`): cirKITT tells booster outputs apart by this with `trip_a`, never by the link name; with none recorded, each output link counts as its own output |
| link | `resistor_ohm`, `resistor_w` | a series resistor and its power rating |
| link | `led_vf`, `led_if_a` | the LED's forward voltage and current rating |
| link | `pin_limit_a` | the driving pin's recommended current limit |
| link | `into` | on a power link into a board with `regulator_v`: `regulator` (VIN, barrel jack), `usb` (USB VBUS, which the board switches out) or `5v` (straight onto the 5V pin) |

## Pin-level wiring (cirKITT Designer, second step)

`kitt-system.toml` stays the system level: devices and links, as drawn by KITT LINK's System
tab. Its `include` lists wiring files in this folder that go down to pins and wires:

- `[[place]]`: a part from `hardware/parts/` placed in the wiring, either a system device
  (`id = "csb1"`) or a wiring-only item with its own `title` (a terminal strip, a gapped rail).
  `ref` is a stable reference designator (U2, TB1), never reused. `pullups` lists pins with a
  pull-up. A placed resistor takes `ohms`, a placed LED `vf` at `if_a` (its datasheet point), so the
  circuit solver can include them (`python3 -m services.pi_services.cirkitt_circuit`).
- `[[wires]]`: `from = "csb1:TRACK_A_1"`, `to = "track_main:RAIL_1"`, plus `net`, `colour`, `awg`,
  `length_m`, `current_a` (when known or measured), `status` and `link = "csb1 -> track_main"` when
  the wire details a system link. `length_estimated = true` marks a length worked out from a plan.
- `status` of a place or a wire: `placeholder` (not known yet), `planned` (a design value: not installed,
  not measured; its notes name the source of each value) or `known`. The checks on a planned wire read "OK
  if built as planned", "WARN as planned" or "FAIL as planned". A planned part or wire never counts as
  fitted (docs/cirkitt-designer.md 4.1).

Which board pin each device uses (and the sketch constant behind it) and how far each device has got
(planned, acquired, installed, tested, confirmed) are kept once, in the device inventory
(`inventory.toml`, added by the device inventory work, PR 71), not in these files.
`python3 -m services.pi_services.cirkitt_erc` also checks the two against each other
(`cirkitt_inventory.py`).

Nets are worked out from the wires and never typed twice. KITT LINK's cirKITT Designer tab can edit
these files as a draft (Edit draft) and export the change as a patch for a pull request; it never
writes them itself. Check everything with:

```bash
python3 -m services.pi_services.cirkitt_erc --nets
```

`test-track.toml` holds the test track's track, detector and track-power lamp wiring. The track and
detector wires are planned, from the recorded test oval design; the lamp's wires are placeholders.

## Sections
- Track power bus routes and feeder drops.
- Accessory power bus for switches, signals, and lights.
- Data wiring for sensors, RFID readers, and control nodes.

## Conventions
- Red/black for track power, yellow/black for accessories.
- Label both ends of every cable with a durable tag.
- Keep low-voltage data wiring separated from track power runs.

## Missing Info
- Inputs: exact cable gauges and connector part numbers.
- Outputs: finalized wiring map with node IDs and cable labels.
- Actions: test procedure after wiring changes.
- Methods: grounding strategy and noise mitigation checklist.
