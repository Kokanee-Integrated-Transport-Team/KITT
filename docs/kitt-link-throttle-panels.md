# KITT LINK: throttle panels inside KITT LINK (design)

Status: **design only, nothing built.** **Major change**: it is the first time KITT LINK itself causes
commands to a train, so it starts a new KITT LINK era (Mom decides the number, v6.0 expected). Nothing is
built until the owner approves this plan.

The owner's request (2026-12-12, through Mom): "kitt throttle should when active live in kitt-link and not be
its own window. have a vertical throttle panel underneath the layout for the train. if multiple trains being
controlled at once, throttles side by side. should be able to toggel clicking on a throttle panel to control
or if just hovering over it will take control of that when multiple are active".

Lead: KITT LINK App. With: Testing & Automation (owns `supervised_drive.py`, `drive_guardian.py`,
`throttle_gui.py`, the drive limits and allowlist).

## 1. What is there today

- **The supervised drive** (`lap_scheduler supervised --drive`, docs/supervised-drive.md) is the only thing
  that sets a person-chosen speed. It runs in a terminal at the layout, holds the CSB1 port alone, sends
  only its allowlisted commands, and is driven by keys (Up/Down a notch, Space speed 0, Enter "still
  watching", `q` finish, Ctrl-C emergency stop). The person types the checklist, `ON` and `GO`.
- **Its limits** (owner, 2026-12-11; `DRIVE_LIMITS`): 6313 to step 24, 645 to step 60, notches of 4, at
  most one notch faster per second, forward only, test track only, one loco per drive.
- **The drive guardian** (PR 84) shares the drive's open port and sends the stop sequence if the drive is
  killed or crashes. It cannot help if the Pi itself stops (accepted for the test track only).
- **The Throttle window** (`throttle_gui.py`) is a separate window, in dry run: it sends nothing.
- **KITT LINK already reaches a running lap**, never the CSB1: the MUTE button sends a one-word datagram to
  the lap's control socket (`kitt_mute.py`), and the lap applies it through its own allowlist.

## 2. What the owner sees

### 2.1 Where the panels go

While a drive is running, the Monitor tab's left column changes: the track plan stays on top, and a
**strip of throttle panels** sits directly under it, one **vertical** panel per controlled train, side by side.
The CSB1 pane below gives up the height. When no drive is running the strip is gone and the tab is as
today.

```
┌ LAYOUT (track plan) ───────────────┐┌ BLOCKS & TURNOUTS ┐┌ SENSORS ─┐
│                                     ││                    ││          │
├ THROTTLES   Control: (•) Click ( ) Hover        [■ STOP ALL] ┤          │
│ ┌ 645 ──────────┐ ┌ 6313 ─────────┐ │                    ││          │
│ │ ▶ IN CONTROL  │ │  click to     │ │                    ││          │
│ │  step 28 / 60 │ │  control      │ │                    ││          │
│ │   ▲ faster    │ │  step 0 / 24  │ │                    ││          │
│ │   █ ░ speed   │ │   ▲  █  ▼     │ │                    ││          │
│ │   ▼ slower    │ │               │ │                    ││          │
│ │  0  Watching  │ │  0  Watching  │ │                    ││          │
│ │  STOP  Finish │ │  STOP  Finish │ │                    ││          │
│ └───────────────┘ └───────────────┘ │                    ││          │
├ CSB1 pane (shorter while driving) ──┤ ARDUINO MEGA pane ───────────────┤
```

(Two panels are drawn to show the layout. Phase 1 drives **one** loco: section 6.)

### 2.2 One panel

Top to bottom, for one train:
- **Loco**: number, name, picture, the cap ("forward only · cap 60").
- **Who has control**: a thick Flow blue border and **▶ IN CONTROL** on the panel that takes keys and the
  wheel; the others are thin-bordered and say "click to control" or "hover to control".
- **Speed**: a vertical bar with the step KITT asked for and, beside it, the step the CSB1 last reported, and
  "Waiting for the CSB1" when they differ.
- **▲ faster / ▼ slower** (one notch of 4 steps; faster at most once a second, as on the keyboard),
  **0** (`stop`: speed 0, eases to a stop, power stays on), **Watching** (resets the attention timer), **Finish**
  (as `q`: speed 0, wait for step 0, stop sequence, power off).
- **STOP**: this train to speed 0 at once. **■ STOP ALL** (in every panel and at the strip's right end):
  the emergency stop sequence for the drive, track power off, as Ctrl-C in the drive's terminal.
- **Status**: the attention countdown ("ease to 0 in 6 s unless you press Watching or a speed key"), time
  left in the session, the guardian line ("guardian ready"), the last CSB1 reply.

STOP and STOP ALL work at every moment, from every panel, whichever panel has control and in either
control mode, and also while admin mode is off.

### 2.3 Click to control, or hover to control

A toggle at the left of the strip, **Control: (•) Click ( ) Hover**, remembered by KITT LINK for this user.

| | Click (default, recommended) | Hover |
|---|---|---|
| Which panel takes keys and the wheel | the last panel clicked | the panel under the pointer, only while it is there |
| Pointer over no panel | the clicked panel keeps control | **no panel** has control: keys and the wheel do nothing, and the strip says "move over a throttle to control it" |
| Buttons in a panel | always act on their own panel (and give it control in Click mode) | always act on their own panel |

Rules in both modes:
- **Moving the mouse never changes a speed.** Taking or losing control changes nothing on the track: only a
  key, a wheel notch or a button press does. Hovering is not "watching" (the attention timer needs a key,
  wheel or button).
- Keys and the wheel act only on the panel with control: Up / `+` / wheel up a notch faster, Down / `-` /
  wheel down a notch slower, Space / `0` speed 0, Enter Watching, `q` Finish. Wheel steps follow the same
  one-notch-per-second limit as keys: extra wheel clicks are dropped, never saved up.
- STOP ALL has its own key that works with any panel or none in control (open question 2).
- Keys typed into a text box (the Console, Find) never reach a throttle.

## 3. One port owner: how a panel drives a train

KITT LINK stays a viewer. It never opens the CSB1 port and never builds a DCC command. A panel sends
**intents** (one word each) to the **drive process**, which owns the port and turns each intent into the
same action as its key, through its own allowlist, cap, notch rate, attention timer and stop sequence.

```
KITT LINK (viewer process)                    drive process (port owner)            CSB1
 panel ─▶ throttle_link (intents only) ─▶ Unix socket ─▶ intent = key action ─▶ allowlist ─▶ /dev/ttyUSB0
 panel ◀─ status ◀───────────────────── same socket ◀─ speed, CSB1 report, timers
                                                       drive_guardian (shares the open port; stops the loco
                                                       if the drive dies)
```

### 3.1 The link

- **Socket:** a Unix stream socket the drive makes at start, `$XDG_RUNTIME_DIR/kitt-drive-control.sock`
  (the user's private RAM folder, mode 0600), next to the lap control socket MUTE uses. A stream (not a
  datagram) so each side sees the other go away.
- **Who may connect:** the drive accepts one connection at a time, only from the same Pi user (checked with
  `SO_PEERCRED`), and only with the **admin token** (`admin_token.py`): KITT LINK in admin mode starts the
  drive with the token in its environment; the panel's first message carries it and the drive checks it
  as the Throttle window does today (file owned by this user, not expired, KITT LINK still running, hash
  matches). It is checked again every few seconds.
- **Panel → drive**, one JSON line each: `hello` (token, KITT LINK's pid), `heartbeat` (every 1 s),
  and the intents `up`, `down`, `stop` (this train to speed 0), `watching`, `finish`, `estop`. Each carries
  the loco number; the drive refuses a loco that is not the one it drives. **Nothing else:** no speed
  number, no DCC text. An unknown word is dropped and logged. The vocabulary lives in one small module both
  sides import, and a test pins it.
- **Each intent is a key the drive already has** (Testing & Automation, 2026-12-12):

  | Intent | Same as the drive's key | What it does |
  |---|---|---|
  | `up` | Up | one notch (4 steps) faster, at most one notch per second |
  | `down` | Down | one notch slower, at once |
  | `stop` | SPACE / `0` | speed 0, eases through momentum, track power stays on |
  | `watching` | Enter | sends nothing; resets the attention timer |
  | `finish` | `q` | speed 0, wait for step 0, then the stop sequence |
  | `estop` | Ctrl-C | the stop sequence at once, track power off |

- **Two inputs, one drive:** the terminal's keys and the panel feed the same drive. The one-notch-per-second
  limit, the attention timer and the drive's other timers and rules (no speed-up in the last 30 s of the
  session) are **shared**, not one per input.
- **Attention:** only `watching` and the speed intents (`up`, `down`, `stop`) count as "still watching", as
  keys do today. The **heartbeat never does**, nor does hovering.
- **When the drive takes them** (agreed with Testing & Automation, 2026-12-12): the token is checked on
  every message. **Before `GO`** only `estop` is taken; every other intent is dropped and logged, never
  queued, as keys typed before `GO` are thrown away today. **`estop` is always taken**, even with a bad or
  expired token, because it can only stop things. Only key, click and wheel actions become intents: pointer
  moves, hover, entering or leaving a panel never reach the drive.
- **One connection:** the drive takes one panel connection at a time. A second connection is refused (the
  refusal sends nothing to the CSB1) and the connected panel keeps control.
- **Where it listens:** today the drive opens the lap control socket (`kitt_mute.ControlListener`, a datagram
  socket) only for a loco with a known mute function (6313, not 645), and STOP LAP reaches it as Ctrl-C
  through the embedded terminal. With panels the drive always listens, for every loco. A stream socket is
  proposed so KITT LINK going away is seen at once (end of file); the 2 s heartbeat timeout is the backstop
  either way, and the only signal if the drive side keeps a datagram socket.
- **Drive → panel**, twice a second: the loco, the step asked for, the step the CSB1 reported, the cap,
  the drive's state (checklist, safe start, waiting for ON, waiting for GO, driving, stopping, ended; "safe
  start" is PR 124's step that stops every roster loco in the CSB1 before ON), the attention and
  session timers, the guardian's state, and the last refusal. KITT LINK also keeps seeing every command on
  the CSB1 link through its tap, as today.

### 3.2 Starting a drive

1. In admin mode, the Test & routes tab gets **Start drive…** next to the lap: loco 6313 or 645 (the only
   ones in `DRIVE_LIMITS`). It starts `lap_scheduler supervised --drive --loco N` in the tab's embedded
   terminal, with the admin token in its environment, as the lap is started today.
2. **The person types the checklist, `ON` and `GO` in that terminal**, as now. Nothing is pre-answered and
   the panel cannot answer them (CLAUDE.md).
3. After `GO`, the panel appears under the map and takes speed. The terminal's keys keep working too:
   both are inputs to the same drive, and the drive's own limits apply to both.

### 3.3 When something goes wrong

| What happens | What the drive does | What the owner sees |
|---|---|---|
| A panel's heartbeat stops for 2 s, or the socket closes (KITT LINK frozen or gone) | **the stop sequence at once** (emergency stop, track power off), as Ctrl-C in the drive's terminal (Testing & Automation's proposal; the owner's choice, question 3) | the terminal says "KITT LINK panel lost: stop sequence"; driving again means a new drive (checklist, ON, GO) |
| KITT LINK closes while a drive runs | KITT LINK asks first ("A drive is running: finish it?"), as it does for a running lap; Yes sends `finish` and waits for "power off confirmed" | the close waits for the stop |
| KITT LINK crashes or is killed | the socket closes: the stop sequence, as above. Its embedded terminal closes too, so the drive's terminal hangs up: SIGHUP is already one of the drive's handled signals and runs the stop sequence (no new work) | the guardian or drive line in the log; KITT LINK shows the stop when reopened |
| The drive process dies | **the guardian** sends the stop sequence (PR 84) | the panel says "Drive ended: the guardian stopped loco 645" |
| Admin mode re-locks (15 min idle) or is left, or the token check fails mid-drive | speed 0 with **track power on**: the drive keeps its own timers (5 min idle at speed 0 finishes it). The panel becomes **stop-only** (STOP, STOP ALL, Finish); the drive's terminal keeps working, since the person there typed the gates. Typing `sudo` again gives the panel back. (If the owner prefers, this can be the stop sequence instead.) | "Admin mode is off: this throttle can only stop" |
| The Pi loses power or hangs, the USB is pulled, or both programs are killed | nothing on the CSB1 stops the loco: **unchanged, accepted for the test track only** | the panel repeats the drive's banner: keep a hand on track power |

## 4. Gating and limits

- **Admin mode** to start a drive and to drive from a panel (owner, 2026-12-11: "a future KITT LINK Drive
  button goes behind admin mode"). Stopping never needs it.
- **No limit is widened by this work:** same locos, caps, notch, rate, forward only, test track, checklist,
  attention and session timers, the guardian. The drive's pinned allowlist test stays as it is. A panel can
  ask for nothing a key can't.
- The drive's "terminal at the layout, no SSH" rule stands: the drive still runs in a real terminal at the
  Pi (KITT LINK's embedded one) and still refuses SSH, mosh, tmux and screen. The socket takes intents only
  from a KITT LINK on the Pi's own screen in admin mode (token checked).
- **"On the Pi's own screen", for panels** (a decision, question 6). Proposed: KITT LINK offers **Start
  drive…** and live panels only when all of these hold: none of `SSH_CONNECTION`, `SSH_CLIENT`, `SSH_TTY` is
  set; its display is the Pi's own (`WAYLAND_DISPLAY` or `DISPLAY` naming a local display, `:0`, not a
  forwarded `localhost:10`); and the login session it runs in is local (`loginctl` says `Remote=no`). Any
  doubt: no live panel, with the reason. The drive, started as KITT LINK's child, makes its own check too.
- KITT LINK is **still not a safety device**: never use it to decide that power is off. The STOP buttons ask
  the drive; the CSB1's own reply (`<p0`) is the confirmation, as today.

## 5. View-only tests: what changes

Today `VIEWER_MODULES` may not open a tty, import a serial or command path, or name a sender. After this:
- The viewer may import **one** new module, `throttle_link.py` (the client). It is a viewer module: it
  passes every existing check (no `serial`, no `fcntl`, no tty, no DCC sender).
- New checks on `throttle_link.py`: it opens only an `AF_UNIX` socket at the drive's path; its only send
  function takes a member of the shared intent list (checked in the code's syntax tree: no free text, no
  number); and no string in it looks like a DCC command (`<t `, `<1`, `<!`, `</ `…).
- The panel code in `link_monitor_gui.py` may call only `throttle_link`'s intent functions to act on a train.
- The drive side (Testing & Automation): tests that every intent maps to its key action (the table in 3.1);
  that an unknown intent, a wrong loco or any intent but `estop` before `GO` is dropped; that `estop` is taken
  with a bad token; that **a lost heartbeat or socket end runs the stop sequence**; that the heartbeat never
  resets the attention timer; that the notch rate is shared between the terminal and the panel; that a
  second connection is refused; and that the allowlist test is unchanged.

## 6. Build plan (small PRs; each needs Mom's review; v6.0 when the first live one merges)

1. **This design.** Reviewed by Testing & Automation (2026-12-12): split agreed (they build the drive side;
   KITT LINK App the client, panels and view-only tests).
2. **Drive side** (Testing & Automation, agreed 2026-12-12; their notes: `embedded-throttle-command-side.md`
   in the shared notes): the drive always listens (645 too), the token check per message, intents as key
   actions after GO, `estop` always, the 1 s heartbeat with a 2 s timeout, status lines, socket end or
   terminal hang-up = stop sequence. In `--simulate` first.
3. **Panel, one loco** (KITT LINK App): `throttle_link.py`, the strip and panel, Click/Hover, STOP ALL,
   stop-only outside admin mode, close prompt, the static tests. Tried against `--simulate` (nothing moves).
4. **Start drive… in Test & routes** (KITT LINK App with Testing & Automation): the drive in the embedded
   terminal, with the token.
5. **Oval session** (owner present, hand on track power): the panel drives 645 and 6313 within their caps;
   STOP, STOP ALL, a killed KITT LINK and a killed drive each stop the loco.
6. Later, each with its own owner approval: **several trains at once** (today one drive owns the port and
   drives one loco; two live panels need the drive to run two locos, a widening); the Throttle window's
   dry-run modes (semi-auto, debug) moving into panels, and retiring the separate window.

## 7. Open questions for the owner

1. **Default control mode:** Click (recommended: nothing changes hands by accident) or Hover?
2. **STOP ALL key:** which key stops everything from anywhere in KITT LINK? Recommended: the Pause key,
   plus Ctrl-C when no text box or terminal has the keyboard (as in the drive's terminal).
3. **Panel lost** (no heartbeat for 2 s, or the socket closed): the full stop sequence at once
   (recommended, Testing & Automation's proposal: the train never runs on with nobody able to control it), or
   speed 0 first and Finish after 20 s?
4. **Checklist, ON and GO** stay typed in the drive's terminal (recommended), or move into the panel later as
   typed fields?
5. **Several trains at once** needs a new approval of the drive limits. Approve it later, after the
   one-loco panel has run on the oval (recommended)? Until then only one panel is live.
6. **"On the Pi's own screen"**: is the check in section 4 (no SSH, a local display, a local login
   session) enough, or should a live panel also need something done at the Pi, such as typing `GO` in its
   terminal (already required)?
