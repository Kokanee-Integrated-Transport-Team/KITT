# Live-test light (design)

Status: **design only, for the owner's decisions.** Nothing is built, wired or flashed. The questions are at
the end. The Mega Firmware & Power Lamp session owns `kitt_mega` and `mega_feed`, and the Pin Map session the
pins; both join once this is approved. Revised after Mom's safety review (2026-12-12).

The owner asked, on 2026-12-12: "have someone start working on having some lights blink when a live TEST is
underway".

## What it tells people

Blinking: "A KITT program can move a train or switch track power right now. Keep hands off the track."

Dark means only **"no KITT test is known to be running"**. It never means the track is safe: another program
(DecoderPro, a browser) can hold the CSB1 without KITT knowing, and a train can be left running by hand. The
light must not look like a railway signal (CROR aspects) or the block status lights.

## What counts as a live test (question 1)

Every KITT program that can **write** to the CSB1, from the moment its port opens until the CSB1 has confirmed
track power off (`<p0`) at the end of its run:

- the supervised lap (`lap_scheduler supervised`), any loco;
- the supervised drive (`--drive`) and the throttle test lap (`--throttle-lap`, PR 134, if approved);
- the dispatcher's live mode (`serve --live`, refused today until its gates are met, but listed so it is
  covered when it is enabled).

Not live: every `--simulate` run, the dry-run scheduler, KITT LINK (it never sends), the Throttle window (dry
run), and `prog_reader`'s read-only decoder reads. Cirkitt LIVE/Test panels and bench tests of other hardware
are an owner question.

**Not optional.** The live signal is sent by the CSB1 link itself when it opens (the supervised transport and
the dispatcher's live transport), not by an option such as today's `--lamp`. A live program cannot run without
telling the light. If the light is not there to hear it (see "Acknowledged"), the owner decides whether the run
refuses `ON` or only warns (question 3).

## The three states

| State | Looks like (question 4) | Shown when |
|---|---|---|
| **Live** | fast double flash: two 0.15 s flashes, then 0.7 s dark | a live program said `T` within the last 3 s |
| **Unknown** | its own flasher, about 1 Hz (from the hardware, below) | at every start of the Mega or of `mega_feed`; when `T` stops without `E` (the program was killed or crashed; the guardian may be stopping the train); when the Mega has heard nothing from the Pi for 3 s; and whenever the Mega itself is lost |
| **No KITT test known running** | dark | only after a live program sent `E`, which it sends only after its stop sequence had `<p0` confirmed by the CSB1, and the Mega has kept hearing from the Pi since |

There is no "none" letter and no "dark by silence": dark is reached only through a confirmed end of a run.
After a crash the light stays on Unknown until the next KITT run ends with its power off confirmed. There is no
"clear" button in KITT LINK: KITT LINK never sends and never decides power is off (CLAUDE.md).

## Fail-safe hardware: dark needs the Mega to hold it dark

The Mega's own watchdog cannot cover the Mega itself: on a reset, a stuck bootloader (memory
`mega-reset-bootloader-gap`), a hang, an unplugged USB cable or a lost Mega supply, its pins float or go low.
So the window must light **by itself** unless the Mega actively holds it dark, as block light 5 does:

- **Unknown LED:** a self-flashing LED (it flashes on its own, about 1 Hz), switched by a transistor that is
  **on through a pull-up** when the Mega's pin is released, floating or unpowered. The Mega holds it off only in
  the Live and Not-live states, and lets go in Unknown.
- **Live LED:** a second LED in the same window, driven by the Mega for the double flash.
- **Its own supply:** the Unknown LED's circuit takes its power from the enclosure's 5 V or 12 V rail, not from
  the Mega's 5 V, so a lost Mega supply still shows Unknown. If the whole enclosure is unpowered the window is
  dark: the owner accepts or rejects that gap (question 5), and the panel label says "dark: no KITT test known
  running, or this panel is unpowered".
- The pin and the exact parts (transistor, resistors, the self-flashing LED's current) go to the Pin Map and
  Cirkitt sessions after approval. Nothing is claimed here.

## How it is driven

- **Its own state, not the lamp's.** `mega_feed` keeps the light's state apart from the track-power lamp's
  one letter: its own last command, its own repeat every second, its own hold under `NO_READY` and `QUIET`
  (nothing is sent while the Mega may be resetting, as for the lamp letters), and it is sent again after every
  `READY`. On the Mega it has its own watchdog timestamp, apart from the lamp's `lastLetterMs`.
- **Letters:** `T` (live, repeated every second) and `E` (ended, power off confirmed). In use today: the lamp's
  `G B R F Y O` and `?`, the temperature bar's lowercase letters, EPICAC's proposed bytes from 0x80, and the
  block occupancy lights' `L` lines. `T` and `E` are free; to be agreed with the Mega Firmware session.
- **Advertised:** `kitt_mega` lists the light in its `READY` line (for example `live 30`). `mega_feed` sends
  `T`/`E` only to firmware that lists it; otherwise it tells the live program "no live-test light".
- **Acknowledged:** the Mega answers `OK live` / `OK ended`; `mega_feed` relays the acknowledgement to the live
  program, which shows it ("LIVE TEST light: on") before `ON` (question 3).
- **When:** the live program says `T` as soon as its CSB1 port opens. It says `E` only after its stop sequence
  had `<p0` confirmed, before it closes the port. A stop that is not confirmed never says `E`: the light goes
  Unknown 3 s later. The light is told only after the stop commands have been sent (as the lamp is), so it can
  never delay a stop.
- **This adds a write path** (two letters through `mega_feed`) and a Mega output, so it needs the owner's yes,
  a `kitt_mega` change and a Mega reflash (also the owner's yes).

## Questions for the owner

1. **What counts as live:** the lap, drive, throttle lap and the dispatcher's live mode, from port open to power
   off confirmed? Should Cirkitt LIVE/Test panels or other hardware bench tests count?
2. **Where:** a dedicated window lettered LIVE TEST on the enclosure status face (recommended)?
3. **No light acknowledged** (no `mega_feed`, old Mega firmware, Mega lost): should a run **refuse `ON`**, or
   only **warn** and carry on?
4. **Colour and patterns:** a colour that no CROR aspect and no block or panel light uses, confirmed in the LEDs
   on hand (magenta proposed; not white, which the block lights use and CROR's lunar resembles). Fast double
   flash for Live, the self-flasher for Unknown, dark for No KITT test known running?
5. **The unpowered-panel gap:** accept that the window is dark when the enclosure itself has no power, with the
   label saying so? (The Mega being lost is covered by the self-flasher.)
6. **The write path and reflash:** may `mega_feed` relay `T` and `E` and `kitt_mega` drive the light, with a
   Mega reflash when it is ready?
