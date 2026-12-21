# Maintenance: test oval

TO CONFIRM: intervals. Until they are set, do these checks before each operating session and after
any change listed below.

**Power ban (D-215, as amended by D-451).** No power returns to the test oval or a replacement command
station until the USB isolators are procured and fitted (D-451; Ron's reading, to confirm with the
owner: fitted in line before power, and the H6 checks still apply to any equipment from the 2026-12-15
fault that is powered again). After that, each power-on needs a yes from the owner or the person at the
hardware in that session. Every check below that needs track power waits for this.

**Before cleaning or any mains tool on the track:** unplug the track feeders at the command station
(D-327 item 3, D-436), and unplug everything when vacuuming (D-208).

## Routine checks

| Check | How | Pass |
|---|---|---|
| Mega firmware | KITT LINK shows the `kitt_mega` READY line | `kitt_mega` is on the board, not a bench sketch |
| Servo end positions | Throw and close each turnout | Points close fully in both positions; no buzzing from the servo at rest |
| Point contacts | Throw and close each turnout | Each end-of-travel contact closes only at its end position, and the turnout reports lined only when one contact is made and fresh (D-395) |
| Frog relays | Throw and close each turnout; then stop the turnout controller's keep-alive | The route relay follows the point contacts; the frog goes dead when the keep-alive stops (D-395, D-397) |
| Joiners and feeders | Run a loco slowly over every block and through both routes of every turnout (track power needed) | No dead spots or stalls |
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
