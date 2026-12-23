# Installation: test oval

How the 4' x 8' test oval is wired. Block and turnout numbers are from
[`kitt/layouts/oval-4x8/README.md`](../../kitt/layouts/oval-4x8/README.md). Equipment is listed in
[products.md](products.md).

## Wiring diagram

![Track wiring: blocks B1 to B6, turnouts T1 to T4, cut gaps, red and black bus, BD20 detectors and turnout servos and relays](img/track-wiring.svg)

The printable version is withdrawn until the diagram is redrawn: it shows the first design without
the warning below. Do not wire from an old printout.

**The diagram shows the first design** (servo driver and MCP23017 on the command station's I2C bus, a
timed frog relay). The turnout part is superseded: see [Turnouts and frog relays](#turnouts-and-frog-relays).
The blocks, gaps, bus, feeders and BD20s still apply. TO CONFIRM: redraw it.

**Do not wire the I2C, the 5 V accessory rail or the 0 V returns from this diagram.** It draws I2C
from the command station to the accessory boards and one common ground point. That joins the command
station's 0 V to the Mega's 0 V and so to the Pi, which the USB isolators exist to prevent (D-327
item 2). See [Power](#power) for what is decided.

Key (the I2C, relay output, 5 V and 0 V lines are the first design and are not built):

- Black line: outer rail, bus (thick) and feeders (thin). Red line: inner rail, bus and feeders.
- Blue rectangle across the track: cut gap in both rails.
- Dot: solder point or bus tee.
- BD20 box: detector on the block's red feeder, with its Mega pin beside it.
- Solid blue line: I2C from the command station to the servo driver and the MCP23017.
- Dashed blue line: servo control from the servo driver. Dash-dot blue line: relay output from the
  MCP23017.
- Thick green line: 5 V accessory rail. Dotted black line: 0 V (GND) return to the common ground
  point (TO CONFIRM).
- Orange line: frog feed and relay contacts; the orange dot is the frog or the tap.
- Dotted grey line: servo linkage to the throw bar.

## Blocks and turnouts

| Block | Track | BD20 LOGIC pin |
|---|---|---|
| B1 | West curve, with turnouts T1 and T4 | D24 (wired) |
| B2 | East curve, with turnouts T2 and T3 | D25 (proposed) |
| B3 | North main | D26 (proposed) |
| B4 | North bypass | D27 (proposed) |
| B5 | South main | D28 (proposed) |
| B6 | South bypass | D29 (proposed) |

T1 and T4 belong to B1 (west curve). T2 and T3 belong to B2 (east curve).

## Gaps

- Both rails are cut at every block boundary: 8 gap locations, at each end of the north main, north
  bypass, south main and south bypass, just past each turnout frog.
- No rail joiner bridges a block boundary, and the cut rail ends must not touch.
- The turnout toe ends join the curves with metal joiners in both rails. Each turnout is fed from its
  curve through these joiners.

## Bus and feeders

- One red and one black bus per power district, from that district's command station output, run
  under the table. The test oval has three power districts plus a programming track on the two
  command stations (D-440); the turnout blocks, B1 and B2, are on the command station's main
  district (D-567 JQ-8). Which of the other blocks each district feeds is needed and not decided.
- Each block has one red and one black feeder, soldered to that block's rails. No other wire connects
  to a block's rails, apart from the frog feeds.
- Red is the inner rail and black the outer rail, on every block including the bypasses. The colours
  then match on both sides of every gap. A swapped pair shorts the track each time a wheel crosses the
  gap.
- Turnouts have no feeders of their own.

## BD20 detectors

- One BD20 per block, on the block's **red** feeder near the bus, with the feeder passed once through
  the hole (trips at 8 mA). The black feeder goes straight to the bus.
- Each BD20 connects to the Mega sensor shield as follows:

| BD20 terminal | Shield |
|---|---|
| 1 GND | G |
| 2 LOGIC | S on the block's pin (table above). LOW = occupied; the Mega's internal pull-up is used |
| 4 V+ | V (5 V) |
| 3 output | Indicator LED only: LED short leg through 330 Ω to 1 kΩ to terminal 3, long leg to terminal 4 |

- With the pull-up alone, a LOGIC or GND lead that is unplugged or broken reads a steady CLEAR. A
  presence wire in each detector plug, so that an open lead reads UNKNOWN (D-001: unknown counts as
  occupied), is Ron's design requirement (`docs/full-size-layout.md`). It is not built and its pin is
  not assigned. No detector is marked commissioned until it is built and checked
  ([commissioning.md](commissioning.md), step 7).
- D25 to D29 are free in the current `kitt_mega` pin map. Each new BD20 is added to the sketch's
  `detectors[]`, the READY line, the sketch README and `hardware/wiring/kitt-system.toml`, and passes
  the BD20 bench test before it is fitted.

## Turnouts and frog relays

Superseded on 2026-12-21. The first version of this section used a `SERVO_TURNOUT` on a servo driver
on the command station's I2C bus, with a frog relay switched from ONTHROW and ONCLOSE after a fixed
delay. That throws points with no foul check, no point-position sensor and no power-up rule, which
D-001 and D-204 require, so it is not used. The owner's decided design:

- **One turnout controller per turnout** (D-330, D-387, D-395): on the test oval, an Arduino Mega 2560
  with sensor shield, tagged `MEGA-NODE-TC-01` to `-04` (D-408, D-444), in a box beside its turnout
  (D-456), on CAN (MCP2515 with an ISO1042-class isolated transceiver, Cat5e chain, D-397). The hut 0
  Mega stays on USB to the Pi, behind its isolator, and powers EPICAC (D-408). It has its own supply;
  the USB link is data only (D-242).
- **Commands:** turnout commands start in EX-RAIL on the command station (D-228). Each controller takes
  them from its own district's track bus through an optocoupler, tapped upstream of every BD20 sense
  loop; no DCC edges for a short window counts as a dead district (D-412). CAN is for feedback only.
- **Foul check first:** every throw checks the IR foul beam, and unknown counts as fouled (D-001,
  D-204). The beams are 38 kHz modulated (TSSP4038 with TSAL6200, D-416). Fouled while moving: the
  points stop where they are, the position reads UNKNOWN, the frog-enable relay drops, and nothing
  resumes until a fresh command (D-413). Nothing moves at power-up.
- **Points proven:** two end-of-travel contacts per turnout; the turnout counts as lined only when one
  is made and fresh (D-249, D-395).
- **Frog:** a route relay (SPDT) sets the frog polarity from the sensed point position, switched by the
  point contacts directly in hardware, not through an I2C expander (D-397). A frog-enable relay (SPST,
  normally open) connects the frog only while the controller sees a proven position and its keep-alive
  runs, so a stopped controller leaves the frog dead (D-395). The frog contacts must take a 5 A district
  short until the command station trips (D-395): TO CONFIRM the rating of the relays fitted.
- **Frog feed:** from the red and black feeders of the turnout's curve block (T1 and T4 to B1, T2 and T3
  to B2), taken on the **track side** of that block's BD20 so a loco on the frog is still detected. Each
  turnout, its frog and guard rails sit wholly inside one block and one power district.
- Cut Peco's factory link between the point blades and the frog so the frog is fed only through the
  relays. Check Peco's instructions for the model fitted first (SL-E88 or SL-E89, TO CONFIRM).
- A train entering a turnout from the leg it is not set for shorts the track.

The full design is in `review/turnout-interlock-2026-12-21.md` on the `coordination` branch.

## Power

| Circuit | Source | Loads |
|---|---|---|
| Track | Command station and its supply | Rails, through the bus, feeders and BD20s |
| Accessory 5 V | 5 V, 5 A plug-in supply, on its own 5 V rail | Servos and relay coils. TO CONFIRM per turnout controller box |
| Mega (hut 0) | Its own plug-in supply (D-242). Never the Pi: USB to the Pi carries data only, through the isolator | Mega, sensor shield, BD20 V+ |

- **The Mega is not powered from the Pi's USB.** Every Arduino has its own supply, and USB is for data
  only (D-242). The isolated side of a USB isolator cannot power the Mega and its loads (about 100 mA
  on the model considered, UNVERIFIED). Never take the isolator out of the link to make the Mega run.
  Which Mega input the supply uses, and its voltage, are needed and not decided. Ron's physical audit
  of 2026-12-22 (PA-43, L-4; not an owner decision) proposes the barrel jack at 7.5 to 9 V and never
  the 5V pin, because a supply on the 5V pin sits in parallel with the isolator's output. Until the
  owner decides, the 5V pin is not used.
- Required (D-327 item 2): a USB isolator between the command station and the Pi, and another between
  the Pi and the hut 0 Mega, with the command station and Mega supplies floating (DC 0 V not earthed).
  No power returns until they are bought and fitted in line and each supply's 0 V is confirmed floating
  (D-451, reading confirmed by the owner, row Q-141); the full power ban is stated in
  [commissioning.md](commissioning.md). Not fitted yet. The isolators protect the Pi and the boards,
  not people.
- Required for the full layout (D-331, D-451): GFCI on the layout's mains supply and on the outlet
  that mains tools use (D-327 item 1). Not fitted or confirmed yet (D-436).
- Before the track is cleaned, and before any mains tool touches the track, the track feeders are
  unplugged at every EX-CSB1 that feeds the track (D-208, D-327 item 3, D-436). The test oval has
  two (D-440): the command station, which feeds the main district and the programming track
  (district labels B2 and B1 in D-440; they are not blocks B1 and B2 and are to be renamed, D-567
  JQ-8), and the booster, which feeds districts A1 and A2. Unplug all four outputs' feeders, at both
  units. For vacuuming, unplug everything (D-208). Each output that feeds the track needs a plug-in
  feeder connector (D-327 item 3). The steps are in [maintenance.md](maintenance.md).
- Certified plug-in products only, one supply per job and a fuse per low-voltage branch are still open
  (Q-012): the supplies stay TO CONFIRM.
- **There is no common ground point.** No wire joins the 0 V of any two of these: the track and the
  command stations with their supplies; the Pi; the hut 0 Mega with its supply and loads. The only
  links between them are the two isolated USB links. The booster has no USB link to the Pi or to any
  other computer. A 0 V wire or a plain USB or serial cable between them bypasses the isolators and
  rebuilds the path of the 2026-12-15 fault. This replaces the first design's single ground point,
  which the diagram still shows. How the accessory supply's 0 V and each turnout controller's 0 V
  are arranged is needed and not decided.

## Full layout notes

The full layout is a loop of about 100 ft. A proposed control design with a node at each turnout is in
[full-layout.md](full-layout.md). The same wiring rules apply: gaps in both rails at every
block boundary, red on the inner rail, one BD20 per block on the red feeder, frog relays fed from
the track side of the BD20. The full layout's length is open: design for about 100 ft with room for
about 170 ft (D-224).

- Bus: 12 to 14 AWG. Feeders: 20 to 22 AWG, every few feet.
- TO CONFIRM: how a block with several red feeders is routed through its one BD20.
- Run the coin test (see [commissioning.md](commissioning.md), step 6) at the farthest point from the
  command station on every block.
- A booster may be needed later. TO CONFIRM once the full layout's current is known.
