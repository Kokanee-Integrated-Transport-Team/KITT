# Throttle test lap (design)

Status: **design only, for the owner's decisions.** Nothing is built. The questions are at the end.

The owner asked, on 2026-12-12: "have someone create a test lap that uses the throttle. (run for 5 min)".

## What it is

A supervised test run on the test oval in which **KITT itself sets the loco's speed** with the supervised
drive's throttle commands, on a fixed timetable, for about 5 minutes, then stops. Today's test lap is
different: the Pi only starts the CSB1's EX-RAIL `SEQUENCE(201)`, which drives the loco for 45 s. Today's
supervised drive is different too: a person sets every speed with the keys.

It would run as a new mode of the supervised drive:

```bash
python3 -m services.pi_services.lap_scheduler supervised --throttle-lap --loco 6313 --simulate   # practise
python3 -m services.pi_services.lap_scheduler supervised --throttle-lap --loco 6313 --port /dev/ttyUSB0
```

## What stays exactly as it is

The throttle lap is the supervised drive with its keys replaced by a timetable. Everything else is the
drive's, unchanged:

- **The same commands, no new strings.** Only the drive's allowlist for that loco (`DRIVE_LIMITS`, approved
  2026-12-11): `<t LOCO N 1>` for N = 0, 4, 8, ... up to the cap, `<m LOCO 120 56>`, and the lap's clear,
  power and stop commands, including the safe start's four `<t L 0 1>` (PR 124, merged).
- **The same limits:** 6313 up to step 24, 645 up to step 60, forward only, test track only, no route, no
  turnout command, `--layout full` refused, at most one notch faster per second.
- **The same gates:** run from a terminal at the layout (SSH, tmux and screen refused); the typed checklist,
  one item at a time; the safe start with track power off (PR 124, merged); `ON` and `GO` typed in full.
- **The same protection:** every `<t>` must be answered within 1 s by the matching `<l LOCO ...>`, a report
  above the speed sent stops it, any track fault stops it at once (no grace), a CSB1 restart or `<p0` stops
  it, the stall watchdog, the drive guardian (PR 84) if the program dies, and the stop sequence on every
  exit path (Ctrl-C, KITT LINK's ■ STOP LAP, closing the window, SIGTERM).
- **The accepted gap**, as for the drive: if the Pi itself loses power or hangs, or the USB cable is pulled,
  the loco keeps its last speed until track power is cut. A person stays within reach of track power.

## The timetable (proposed; question 2)

From `GO`, for loco 6313 (cap 24):

| Time from GO | KITT sends | Speed |
|---|---|---|
| 0:00 | `<t 6313 0 1>` (GO, as the drive) | 0 |
| 0:02 to 0:08 | one notch a second: 4, 8, 12, 16, 20, 24 | climbs to 24 |
| 0:08 to 4:40 | nothing new; KITT checks every report stays at or below 24 | 24 (the test lap's speed) |
| 4:40 to 4:46 | one notch down a second: 20, 16, 12, 8, 4, 0 | eases to 0 |
| until step 0 is reported, plus 1 s | nothing | 0 |
| then | the stop sequence: track power off, confirmed by `<p0` | off |

Total about 4 min 50 s plus the stop. With the drive's momentum (`<m LOCO 120 56>`) each change is gentle.
For 645 the same shape, at a target the owner chooses from 645's approved notches (0, 4, 8, ... 60; question 1).
The cap itself is never raised, and a target off the notch list is refused.

## Supervision for 5 minutes (question 5)

The drive's attention timer expects a key that changes the speed, or Enter, at least every 15 s, and eases
the loco to 0 at 20 s. In the throttle lap KITT changes the speed, so those changes must **not** count as a
person watching. Two choices:

- **A. Keep the attention timer (recommended).** The person presses Enter at least every 15 s for the whole
  run. The terminal beeps at 15 s, KITT eases the loco to 0 at 20 s and then runs the stop sequence. This
  is the only proof on the test track that someone is still watching, because there are no detectors.
- **B. No attention timer.** The person watches; the guardian, the stop paths and the 10 min session limit
  remain. Simpler for 5 minutes, but nothing notices a person who has walked away.

The person can always: Ctrl-C or ■ STOP LAP (stop sequence at once), SPACE (ease to 0 now and finish).
Up and Down are ignored in the throttle lap, so a person cannot change KITT's timetable.

## The lamp

While the loco is known running (KITT has sent a step above 0 and the CSB1 reported it), the track-power
lamp blinks green, as in today's lap with `--lamp` (letters `B`, `G`, `R`, `F` through `mega_feed`; no new
write path). After the stop sequence it shows unknown. For the throttle lap the lamp link is **always on**, not
an option: if `mega_feed` is not reachable, the run says so before `ON` (whether it then refuses is the same
owner question as for the LIVE TEST light). The LIVE TEST light (PR 135) is not optional either: it is told by
the CSB1 link itself, so the throttle lap shows on it whatever the lamp does.

## What ends it early (question 4)

Proposed, all running the stop sequence: Ctrl-C, ■ STOP LAP, SPACE (after easing to 0), a track fault, a
`<p0`, a CSB1 restart, a missing or wrong speed reply, a report above the cap or above the speed sent, the
attention timer (if kept), the program stalling, a lost terminal. The test track has no working block
detector yet (the B1 BD20 reads occupied with no loco), so no occupancy or RFID reading can end it today.

## Logs

One line per run in `services/data/supervised_drives.log` with `mode=throttle-lap` (or
`mode=throttle-lap-simulate`): loco, target, top step reported, how long it ran, how it ended, power off
confirmed. Kept apart from the lap log, so lap statistics are unchanged.

## Build plan (after the owner's answers)

1. A timetable "key source" for the drive (in place of the terminal keys), with `--throttle-lap`,
   `--simulate` first; tests against the drive's fake CSB1 (no device), including every stop path and that
   KITT's own speed changes never count as watching.
2. The lamp for the drive and the throttle lap: always on for the throttle lap (as `--lamp` in the lap).
3. Docs: `docs/supervised-drive.md`.
4. A bench run with the owner's yes in the session, at a low target first.

## Questions for the owner

1. **Which loco?** 6313 (cap 24) or 645 (cap 60, at what target)? Recommended: 6313 at step 24, the test
   lap's speed.
2. **The speed profile:** climb a notch a second to the target, hold, ease down a notch a second, as in the
   table? Or a different shape (for example a slower hold speed)?
3. **5:00 exactly, or about 5 minutes?** Proposed: the ease-down starts at 4:40 so the loco is stopped by
   about 4:50, then the stop sequence.
4. **What ends it early:** the list above. Anything to add or remove?
5. **The attention timer:** A (Enter at least every 15 s, recommended) or B (no attention timer)?
6. Does it run only by hand (supervised), never on the schedule? Proposed: by hand only.
