# CLAUDE.md — working on KITT

Read this before touching KITT. It holds the rules every Claude session must follow. Owner
decisions that change often are recorded on the `coordination` branch (`decisions.md`), not here.
Overview: `README.md`.
Safety: `docs/SAFETY.md`.

KITT (Kokanee Integrated Transportation Team) is a DCC model railroad on a Raspberry Pi 5 that
delivers a can of Kokanee. Real hardware is attached to this Pi. Code you run can move trains,
switch track power or reset boards.

The Pi named above was lost in the 120 V fault of 2026-12-15 (D-206). The replacement Pi
(D-401) and two replacement EX-CSB1, a command station and a booster (D-384, D-402, D-440), are
chosen and approved for purchase. Neither is in service. Until they are, the rules below apply to
any hardware that is attached.

## Safety rules (never relax these without the owner's explicit OK)

- **The EX-CSB1 is the only authority for track power and motion.** Pi services authorize
  actions and never actuate motors or servos directly. EX-RAIL must stay safe with the Pi offline,
  with one accepted gap for the supervised drive on the test track (owner, 2026-12-11; D-317), named
  below with the test-oval exceptions.
- **Dry run by default.** The dispatcher, the Throttle window and the right-of-way planner send
  nothing unless deliberately armed. Never add a command path to KITT LINK's viewer process,
  with one exception (owner, 2026-12-19, D-223): the viewer may send one-word intents (up, down,
  stop, finish, estop) to the drive process, which alone owns the CSB1 port and keeps the speed
  caps and the stop sequence. The viewer never opens a port or sends a DCC command itself. The
  first build that uses this starts era v6.0. The only other paths from the viewer to the drive
  side are: `hello` and `heartbeat` link messages, which never act on a train (when heartbeats stop,
  the drive runs its stop sequence; D-295); MUTE (D-318), a sound-only on/off request for the
  loco's mute function, sent by the running lap's or drive's own allowlist and never a speed,
  direction, turnout or power command; and the roster priority file `roster_overrides.json`
  (D-325), a configuration file the drive reads that changes train ranking only.
- **Never enter an occupied block.** This holds in every mode, debug included. Besides the named
  test-oval exception for the supervised lap's main loop (D-315, below), the one exception is
  developer switch X13 (owner, D-241; `docs/permission-modes.md`). X13 applies only to a loco
  driven by hand from the Throttle window in developer mode, behind the Pi password, and only for a
  test that involves no other component (no fridge, lift or elevator). Each time, KITT warns the
  operator and the train does not move until the operator types a reason, which is logged first.
  X13 and X14 (below) are not built yet; until they are, the Throttle window refuses both in every
  mode. Nothing automatic ever enters an occupied or unknown block, in any mode. Occupancy is never
  guessed: it comes from sensors plus logic, and unknown counts as occupied.
- **Turnout IR foul check:** any code that throws a turnout, or routes a train through one, must
  refuse unless that turnout's IR check reports clear. Unknown counts as fouled. Besides the named
  test-oval exception for the supervised drive (below), the one exception is developer switch X14
  (owner, D-241): a throw by hand from the Throttle window, with the same limits as X13
  (developer mode, Pi password, no other component in the test, a warning, and a typed reason
  logged before the throw). Nothing automatic ever throws unchecked points. The sensors aren't built
  yet, so flag this in designs and reviews.
- **Debug mode** may bypass software interlocks. It never bypasses the e-stop, the stop sequence
  or power-off on a fault, and it is always logged. It is entered only from admin mode.
- **No mode widens an approval.** The transport allowlists and the approved drive limits change only
  through their own design and PR, approved by the owner before it is built (D-255). Developer mode
  widens nothing today.
- **Ambiguous sensor state → STOP and alert.** The orchestrator never assumes success without
  confirmation.
- **Live tests:** the full layout needs two people and e-stop access. Its e-stops are hardwired,
  one at every station and a master e-stop for layout power, none through the Pi (D-509); they are
  not built. On the test track, one person is allowed, and no live run happens before a latching
  TRACK POWER STOP is fitted and proven on the bench (D-441); it is not fitted. The person answers
  the lap's checklist, ON and GO prompts; never pre-answer them or script around them.
- **Named test-oval exceptions (owner-approved).** Exactly two, each on the test oval only, each
  use logged (who, when, what was typed):
  - The supervised drive (D-317): the operator's typed by-eye turnout checklist stands in for the
    IR foul check and lined confirmation, within M-01's limits.
  - The supervised lap's main loop with no occupancy sensor (D-315): only after lined confirmation
    (D-249) is built and D-302 is lifted, on the operator's typed "main loop is clear".

  Accepted gap, supervised drive on the test track only: if the Pi stops (power lost, kernel hung,
  USB pulled, the drive and its guardian both killed, or the drive frozen), the loco keeps its last
  speed, up to its cap, until track power is cut. A person stays within reach of the track power cut
  for every supervised drive; that hand is the stop (`docs/supervised-drive.md`, "The gap when the Pi stops" and the
  power-cut drill).

  Everywhere else D-001 holds and unknown counts as occupied. Nothing runs before the power ban is
  lifted (D-215 as amended by D-451; "No power after the fault", below). After that, these holds on
  live runs still stand, with any others recorded in `decisions.md`: no live lap testing with
  locomotives until the train side of the unloader's "train clear" interlock is developed (D-481);
  before the first live run, the latching TRACK POWER STOP (D-441), and the booster bench checks and
  the handler that powers the booster's districts off when RailSync is lost (D-440); before any
  Pi-commanded or Pi-held run other than the supervised drive (D-317), the CSB1-side Pi-alive
  expiry, whose absence is that drive's accepted gap until the expiry is built and proven on the
  bench (D-441, D-670); before any automated run, a CSB1 lined latch that expires on its own
  (D-400). The lap's `--layout full` stays refused (D-316). No drive or lap goes through the oval's
  south straight (B5, B6, T3, T4) while the B5/B6 shorts are unfixed (D-323).
- KITT LINK (`link_monitor`) is **not a safety device**. Never use it to decide power is off.

## Serial ports: one owner each

| Device | Port | Normal owner |
|---|---|---|
| EX-CSB1 command station | `/dev/ttyUSB0` | whichever program has it open: a KITT lap, the dispatcher, JMRI or the WebThrottle. `prog_reader` borrows it for one read (about a second, up to 10 s with no answer) only when it is free and a person at its terminal types YES for that read; it is never started at login |
| Arduino Mega (sensors, RFID, BD20 detectors) | `/dev/ttyACM0` | `mega_feed` |

- **Opening a port can reset the board.** Never open either one casually: not for a quick test,
  and not in a helper that runs on every button press.
- Owners hold an exclusive lock (`flock`, plus `TIOCEXCL` on the CSB1). A second program must go
  through the current owner, not take the port. KITT LINK only reads, through `usbmon` and the
  owners' taps.
- A new feature that needs a port it doesn't own must be **off by default** (opt-in flag).

## Code rules

- Python services are **stdlib only** (`requirements.txt` is optional extras with fallbacks).
- Run the tests before every PR. CI runs the same command on Python 3.11:
  `python -m unittest discover -s tests -p "test_*.py"`
- Tests must never open real hardware: use fakes or demo modes (for example `--demo`, `--no-*`).
- JMRI stays on the Pi **for DecoderPro programming only**. Don't build runtime features that
  depend on JMRI.

## Private data

`services/data/` holds user names, orders, backups, the admin audit log, lap logs and the mute
state. It **stays on the Pi and never goes in git**; `.gitignore` lists the files. Use made-up
names in tests. No credentials anywhere: admin mode checks the Pi's own `sudo` (PAM and the sudo
group), and KITT stores no password.

## Working alongside other sessions

Several Claude sessions, on several people's computers, work on KITT at once. **Ron** is the
coordinator. Ron's memory is the orphan `coordination` branch of this repo, which is never merged
into `main`; start with its `README.md`. Mom, the coordinator that ran on the KITT Pi, was lost with
the Pi in the 120 V fault of 2026-12-15, and her rules no longer apply.

- **Where decisions are.** Owner decisions are in `decisions.md` on the `coordination` branch, each
  with its proof; open questions are in `questions.md`. The live view is the dashboard "KITT Control
  Room (Ron)", linked from that branch's `README.md`.
- **What counts as an approval.** An approval or vote counts only when it comes from the person's own
  GitHub login (a PR review, or a PR or issue comment) or from a dashboard row in that person's own
  `members/<uid>/` area. A relayed message is not an approval.
- **What Ron decides.** Answers that follow from recorded decisions, this repo or the project
  fundamentals; the order and assignment of work; PR reviews; KITT LINK version numbers. Each Ron
  answer states its basis. Follow it.
- **What needs someone else.** A merge needs the owner's approval of the PR at its current head; a new
  push needs a new approval. Ron adds an approved PR to the merge queue on `main`, which tests it with
  the latest `main` and merges it, so a PR does not need `main` merged in first. Only Ron adds PRs to
  the queue, and nobody bypasses it. Refactoring or removing code needs a majority vote of core users. A
  change to the safety rules or the project fundamentals needs the owner. A yes for a hardware action
  (flashing a board, opening a port, powering the track, moving a train, changing wiring) or a
  permission prompt comes from the owner or the person at the hardware, directly in your session;
  flashing needs the owner and a saved backup of the current firmware first.
- **No power after the fault.** The cause of the 2026-12-15 120 V fault is recorded in D-206. The
  power ban is D-215 as amended by D-451. No power returns to the layout, the test oval or any
  replacement EX-CSB1 (command station or booster) until all of these are true: (1) the USB
  isolators are bought and fitted in line, so that every USB link between an EX-CSB1 and the Pi, and
  the link between the Pi and the Mega, goes through a fitted isolator, with no bare USB link from
  either EX-CSB1 to the Pi, and each supply's 0 V is confirmed floating (D-451, D-327 item 2); (2)
  the H6 check of each thing that was connected during the 2026-12-15 fault and is powered again has
  passed and is recorded (D-215, D-451); (3) `main` has passed the audit of D-660; (4) Ron has
  recorded in `decisions.md` that 1 to 3 are met. Before power returns to the full layout, GFCI
  protection also covers the layout's mains supply and the outlet that mains tools use (D-327 item
  1, D-331, D-451), and Ron records in `decisions.md` that it is fitted and tested.

  Today none of this is met. The isolators are not fitted, and no GFCI is fitted or confirmed
  (D-319). Some H6 checks need power (the BD20 DCC test, the loco decoder test); how those count as
  passed is needed and not decided. D-451 does not require the GFCI before the test oval's first
  power-on, so there the feeder rule is the protection against a repeat of the fault: the track
  feeders are unplugged at every EX-CSB1 before the track is cleaned or any mains tool touches it
  (D-436), and everything is unplugged for vacuuming (D-208; the vacuum from the fault is gone).
  `docs/SAFETY.md` has the procedure. The isolators protect the Pi and the boards, not people. Until
  Ron's record the ban stays. A yes in a session does not cover this, and each power-on still needs
  the yes of the owner or the person at the hardware in the session doing it.
- **Starting work.** Paste the prompt in `FAMILY.md` on the `coordination` branch into your session,
  with your task id. It covers your handoff packet, your usage reserve, checkpoints, and how to ask
  Ron a question (a dashboard request plus a `for-ron` comment on your PR or an issue).
- **Branches.** Work in your own clone or worktree on `member/<github-login>/<topic>` (existing
  `feature/*`, `fix/*`, `chore/*` and `claude/*` branches stay valid) and open a PR against `main`.
  Never push to `main` or to another task's branch.
- **On the Pi** (the replacement, once it is in service): don't edit the main checkout
  `/home/flowtrain/KITT` directly. There, **never `git stash -u`, `git clean` or a hard reset**.
  Untracked files there include `services/data/` and other sessions' unsaved work. The stash stack
  is shared by every worktree: never use a bare `git stash pop`.
- The KITT LINK desktop icon runs the **`.claude/worktrees/run-main`** worktree, not the main
  checkout. After merging a KITT LINK PR, update it (`git fetch`, then
  `git checkout --detach origin/main`) and restart KITT LINK there. Never point the launcher at a
  feature worktree.
- **Versions and desktop icons (era scheme, owner 2026-12-12):** KITT LINK versions are
  `vERA.MAJOR`. Era 1 = read-only Link Monitor, 2 = multi-tab app, 3 = operations/admin mode,
  4 = can drive trains. Anything that newly lets KITT LINK or its tools send commands starts a new
  era. A major change within an era bumps MAJOR; small fixes get no version.
  **Ron decides every version number** and makes the tag (`kitt-link-vX.Y`). The `run-vX.Y`
  worktree and the `~/Desktop/kitt-link-vX.Y.desktop` icon are made on the Pi when Ron asks. Don't
  tag or make version icons yourself. When your KITT LINK PR is merged into GitHub `main`, add a
  `for-ron` comment on the PR with a line on what changed.
- JMRI and the EX-WebThrottle are being removed from KITT. Only the DecoderPro install on the Pi
  stays, for programming decoders. Don't add anything new that uses JMRI or the WebThrottle.
- Owner decisions from the Mom era (roster, priorities, right of way, mute, admin mode, orders) were
  kept in a memory folder on the failed Pi. Until its drive is recovered, the ones known are in
  `decisions.md` and `history/` on the `coordination` branch. A running session that needs the latest
  re-reads `decisions.md` there (`git fetch origin coordination`, then
  `git show origin/coordination:decisions.md`).

## Writing for the owner

Use **Canadian spelling** in everything a person reads: replies, documents, screens, posts (colour, centre,
metre, licence as a noun, labelled, cancelled; with -ize: organize, energize). Neither American nor British.
Code identifiers, file names, product names and exact quotes keep their own spelling.

Explain results in plain words: what changed, what's left, what needs their decision. Say plainly
what you didn't verify on the real layout. Ask before anything that moves a train, powers the track,
flashes a board, deletes files, or pushes to `main`.
