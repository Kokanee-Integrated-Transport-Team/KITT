# Maintenance: test oval

TO CONFIRM: intervals. Until they are set, do these checks before each operating session and after
any change listed below.

**Power ban (D-215 as amended by D-451).** No power returns to the layout, the test oval or any
replacement EX-CSB1 (command station or booster) until all of these are true: (1) the USB isolators
are bought and fitted in line, so that every USB link between an EX-CSB1 and the Pi, and the link
between the Pi and the Mega, goes through a fitted isolator, with no bare USB link from either
EX-CSB1 to the Pi, and each supply's 0 V is confirmed floating (D-451, D-327 item 2); (2) the H6
check of each thing that was connected during the 2026-12-15 fault and is powered again has passed
and is recorded (D-215, D-451); (3) `main` has passed the audit of D-660; (4) Ron has recorded in
`decisions.md` that 1 to 3 are met. Before power returns to the full layout, GFCI protection also
covers the layout's mains supply and the outlet that mains tools use (D-327 item 1, D-331, D-451),
and Ron records in `decisions.md` that it is fitted and tested. None of this is met today. After
Ron's record, each power-on still needs a yes from the owner or the person at the hardware in that
session. Every check below that needs track power waits for this, and for the checks before track
power in [commissioning.md](commissioning.md#before-track-power-first-power-on-checks).

**Before any check that runs a loco:** no loco goes through the south straight (B5, B6, T3, T4) until
the B5/B6 shorts are fixed and the fix is recorded (D-323). Such a check is also a live run, so it
waits for the holds on live runs in `docs/SAFETY.md` (D-441, D-440, D-481).

**Before cleaning or any mains tool on the track** (soldering iron, rotary tool, heat gun, vacuum):
unplug the track feeders at every EX-CSB1 that feeds the track (D-208, D-327 item 3, D-436). The
test oval has two (D-440): the command station, which feeds the main district and the programming
track (district labels B2 and B1 in D-440; they are not blocks B1 and B2 and are to be renamed,
D-567 JQ-8), and the booster, which feeds districts A1 and A2. Unplug all four outputs' feeders, at
both units. For vacuuming, unplug everything (D-208). The test oval has no GFCI, so this rule is the
protection against a repeat of the 2026-12-15 fault (D-451).

- A step to label the feeder plugs and to check by eye that none is left in before the tool is
  plugged in is needed and not decided.
- The turnout controllers' DCC taps and the frog feeds stay connected to the rails when the feeders
  are unplugged at the EX-CSB1. Whether they are unplugged too is needed and not decided.

## Routine checks

| Check | How | Pass |
|---|---|---|
| Mega firmware | KITT LINK shows the `kitt_mega` READY line | `kitt_mega` is on the board, not a bench sketch |
| Servo end positions | Throw and close each turnout | Points close fully in both positions; no buzzing from the servo at rest |
| Point contacts | Throw and close each turnout | Each end-of-travel contact closes only at its end position, and the turnout reports lined only when one contact is made and fresh (D-395) |
| Frog relays | Throw and close each turnout; then stop the turnout controller's keep-alive | The route relay follows the point contacts; the frog goes dead when the keep-alive stops (D-395, D-397) |
| Joiners and feeders | Run a loco slowly over every block and through both routes of every turnout, except the south straight until its fix is recorded (track power needed; see "Before any check that runs a loco") | No dead spots or stalls |
| Detectors | Loco on each block (track power needed) | That block alone reads OCCUPIED; CLEAR when lifted |

## After a change

| Change | Redo |
|---|---|
| Any bench test or bench sketch on a Mega | Re-flash its firmware, with the owner's yes and a saved .hex backup first (D-248) |
| Any wiring change | Coin test at the farthest point ([commissioning.md](commissioning.md), step 6), and the detector check for every block affected (step 7) |
| A new or moved gap, feeder or joiner | Block isolation and polarity checks (steps 3 and 4) |
| A servo, point contact or frog relay replaced or re-linked | Servo end positions, point contacts and frog relays (step 5) |
| A BD20 replaced | BD20 bench test (step 2), then the detector check for its block (step 7) |
| Any change to the CAN wiring | CAN bus check: power off, about 60 Ω across CAN-H and CAN-L ([full-layout.md](full-layout.md#commissioning-and-maintenance-can-bus-check)) |
| A board swap or firmware change that renames a pin | Detector check for every block on that board ([`docs/commissioning.md`](../commissioning.md)) |

## Repairs

- **Dead spot within a block:** check the rail joiners first. Solder the joiners within a block. Never
  solder or bridge a joiner across a block boundary.
- **Servo buzzing at rest:** adjust that turnout's end positions so the servo is not pushing against
  the points.
- **Frog polarity wrong in one route:** check that the route relay follows the right point contact,
  correct the wiring, then repeat commissioning step 5 for that turnout.
