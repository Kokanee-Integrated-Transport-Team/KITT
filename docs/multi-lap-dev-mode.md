# Two laps at once in developer mode, separated by timing (design)

Status: **design only, for the owner's decisions.** Nothing is built. The questions are at the end.

The owner asked, on 2026-12-12: "have someone work on making dev mode allow multiple test laps
simultaneously", and answered the separation question (PR 137, L1): **"Developer mode may rely on timing on
the test track"**. So on the test track, in developer mode only, two trains may run on the main loop at the
same time **with nothing but timing keeping them apart**. No detector, no block reservation and no turnout
protects them. This design makes timing as safe as timing can be. It does not make it as safe as detection.

## Limits (unchanged except where the owner widened them)

- **Developer mode only**, with the "Several laps at once" switch (PR 137 section 8). Normal and admin modes
  stay one lap at a time. The program refuses a second loco unless it is handed the developer token record; no
  command-line flag alone unlocks it.
- **At most 2 locos**, and only locos with approved drive limits: today **6313 and 645**. Each at or below its
  own cap (6313 step 24, 645 step 60). Forward only. Test track only (`--layout full` refused).
- **One program owns the CSB1:** one `lap_scheduler supervised` run drives both locos. Never two lap programs.
- **One guardian** (PR 84) covers both: if the program dies, it sends the stop sequence, which turns track
  power off and so stops both.
- No new command strings: both locos' drive allowlists (`<t LOCO N 1>` notches, `<m LOCO 120 56>`), the
  clear and stop sequences, and the safe start (PR 124).

## How the trains are kept apart

### Driven by KITT's throttle, not by EX-RAIL

Each train runs the throttle test lap's timetable (PR 134): KITT sets its speed with `<t LOCO N 1>`. Not
EX-RAIL `SEQUENCE(201)`: two copies of the 45 s sequence cannot be started or stopped together exactly, they
reserve and free the same block, and their speed (25) cannot be matched to each loco. With the throttle, one
program starts, changes and stops both in the same tick.

### Speeds matched by measurement (calibration)

The same speed step does not move two different locos at the same real speed (different decoders, motors and
gearing). Timing only works if both take the same time to go round. So, before any two-train run:

1. **Measure each loco alone**, with a single-loco throttle lap at a chosen step: the person times several laps
   with a stopwatch (there is no working detector to do it). KITT records the times in a calibration file
   (`kitt/locos/lap-calibration.toml`: loco, step, lap times, date, who measured).
2. **Pick a step for each loco** so their measured lap times agree within a tolerance (question 3; proposed
   5 %). For example 6313 at step 24 and 645 at whichever of its approved notches matches 6313's lap time.
3. The two-train run uses those steps, and refuses to start if either loco's calibration is missing, older
   than a set age (question 3), or outside the tolerance.

### Placed half a loop apart, started and stopped together

- The person places the two trains **about half a loop apart** on the main loop, both facing forward, and
  confirms it on the checklist (by eye). Half a loop is the largest gap a loop allows.
- Both start in the same tick, with the same profile shape (one notch a second up to each loco's matched step,
  the same momentum `<m LOCO 120 56>`), hold, and ease down together. A stop (SPACE, `q`, the attention
  timer) eases both together.
- **The run is kept short enough** that a speed difference within the tolerance cannot close the gap to less
  than half of it: with lap time T, a 5 % mismatch closes the gap by about 5 % of a lap per lap, so in 5 laps
  the half-loop gap shrinks to about a quarter loop. KITT computes the longest allowed run from the measured
  lap times and the tolerance, and caps the run there (proposed: never more than 5 minutes).

### Start gap if they cannot be placed apart (question 2)

If both trains must start from the same place (nose to tail), the second starts only when the first is half a
lap ahead: a start gap of T/2 from the first train's measured lap time, plus a margin (proposed 20 % of T).
The same short-run limit applies.

## If the Pi stops: nothing stops the trains (question 7)

**Nothing on the CSB1 stops a speed set with `<t>`.** The cap, the timetable, the run-length limit and every
stop rule above are enforced by KITT on the Pi. If the Pi loses power, hangs or reboots, the USB cable is
pulled, or the CSB1 stops listening, **both trains keep running at their last speed**, with no cap and no end.
With any speed mismatch they close on each other at the mismatch rate until **they collide**, and nothing but a
person cutting track power stops that. The drive guardian (PR 84) cannot help: it runs on the same Pi.

The owner accepted this gap on 2026-12-11 for **one** loco ("a guardian process must land before the cap is
raised or other locos are allowed"). With two trains the consequence is a collision, not one runaway train, so
it needs its own decision. Ways to close or shrink it (question 7):

- **A. A CSB1-side watchdog (recommended before any two-train run).** An EX-RAIL task on the CSB1 that turns
  track power off (`POWEROFF`) unless the Pi has sent a keep-alive within a few seconds. Works with the Pi
  dead. Needs a sketch change, a new keep-alive command string and a CSB1 reflash: each needs the owner's yes.
- **B. EX-RAIL sequences instead of the throttle.** Each train runs a fixed-length EX-RAIL sequence that stops
  by itself, as today's 45 s lap does: with the Pi dead, both still stop at the end of their sequence. The
  price: start and stop are not in the same tick, and the speed is the sketch's, not matched per loco.
- **C. Accept it on the test track**, with the owner's hand on track power for the whole run, and the banner
  saying so.

Until the owner decides, the run refuses a second loco.

## What stops everything

**Any of these runs the one stop sequence** (`</ KILL ALL>`, `<!>`, `<0>` track power off, confirmed by
`<p0`): Ctrl-C, KITT LINK's STOP / STOP ALL, `q`, any track fault or short on either train (no grace period),
a CSB1 restart or `<p0`, a missing or wrong speed reply for either loco, a report above either loco's cap or
above its speed sent, the attention timer, the program stalling, a lost terminal, and the guardian if the
program dies. One train stopping always stops the other: it then ends the run. A short is not traced to one
train; everything stops.

## B1's detector

The only detector on the test track is the BD20 on B1, and it reads OCCUPIED with no loco there (not
commissioned). It cannot be used today. Once it is commissioned, KITT predicts from the timing when each train
should be in B1, and **any mismatch (occupied when no train should be, or clear for too long when one should
be) stops everything**. It is a check, never the thing that keeps them apart.

## What the person sees and does

- A banner, in the terminal and in KITT LINK, for the whole run: **"SEPARATED BY TIMING ONLY: no detector
  keeps these trains apart. If this Pi stops, both trains keep running: cut track power. Watch both trains;
  keep a hand on track power."**
- The checklist, one item at a time, typed in full: each loco on the main loop, stopped, facing forward; the two
  trains about half a loop apart (or nose to tail, for the start gap); turnouts set so nothing shorts **and so
  both trains take the same path round the loop**; the loop clear of people and other trains; the whole oval in
  view; a hand on the track power cut.
- The safe start (PR 124) for all four roster locos with track power off, then `ON` once and `GO` once (both
  trains start together).
- Attention: as the throttle lap decides (PR 134, question 5); with two trains, one Enter counts for both.
- The track-power lamp blinks green while either train runs; the LIVE TEST light (PR 135) shows Live.
- Mute: 6313's F8 as the drive does; 645 has no known mute.
- Log: one line per run in `services/data/supervised_drives.log`, `mode=two-trains`, both locos, their steps,
  the calibration used, how it ended, power off confirmed. Written before anything moves (the start line) and at
  the end.

## The B5/B6 shorts and T3/T4

The owner reported that B5 shorts with T3/T4 closed and B6 with T3/T4 thrown, and set the turnouts to a
position that does not short. Both trains must take the same path, and that path must be one that does not
short. Until the shorts are fixed this is checked only by eye, and the checklist's "bypass pairs matching" item
may contradict the owner's setting (asked, no answer yet).

## Build plan (after the owner's answers, and after PR 134)

1. The calibration file and a single-loco "time a lap" helper (the person presses Enter at each pass of a mark).
2. Two locos in the throttle lap: one program, both plans, one allowlist, one guardian, the developer-mode check.
3. `--simulate` first; tests against the fake CSB1 for every stop path, the calibration checks and the run-length
   cap.
4. A first live run with the owner's yes in the session, at low steps, short.

## Questions for the owner

1. **Which mechanism:** KITT's throttle (recommended) or two EX-RAIL lap sequences?
2. **Placement:** half a loop apart and started together (recommended), or nose to tail with a start gap of
   half a lap plus a margin?
3. **Calibration:** stopwatch laps per loco, matched within 5 %? How old may a calibration be (proposed: same
   day)?
4. **Run length:** capped from the calibration and never more than 5 minutes?
5. **B1's detector:** use it as a stop-all check once it is commissioned?
6. **The path round the loop:** which turnout setting, given the B5/B6 shorts?
7. **If the Pi stops:** A, a CSB1-side watchdog that cuts track power (recommended, a sketch change and a
   reflash); B, EX-RAIL sequences that stop by themselves; or C, accept it with a hand on track power?
