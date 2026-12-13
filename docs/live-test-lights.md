# Live-test light (design)

Status: **design only, for the owner's decisions.** Nothing is built, wired or flashed. The questions are at
the end. The Mega Firmware & Power Lamp session owns `kitt_mega` and `mega_feed`; it joins once this is
approved.

The owner asked, on 2026-12-12: "have someone start working on having some lights blink when a live TEST is
underway".

## What it should tell people

"A KITT program can move a train or switch track power right now. Keep hands off the track." It must never
suggest the opposite, that the track is safe, and it must not look like a railway signal (CROR aspects) or
the block status lights.

## What counts as a live test (proposed; question 1)

A program that has the **CSB1 port open with the right to send commands**, from the moment it opens the port
until the CSB1 has confirmed track power off and the port is closed:

- the supervised lap (`lap_scheduler supervised`), any loco;
- the supervised drive (`--drive`) and the throttle test lap (`--throttle-lap`, PR 134, if approved);
- later, the dispatcher's live runs.

Not live: every `--simulate` run, the dry-run scheduler, KITT LINK (it never sends), `prog_reader`'s
read-only decoder reads, and the Throttle window (dry run). Cirkitt's LIVE/Test panels and bench tests of
other hardware (lift, fridge) are an owner question.

## Which light (proposed; question 2)

Options, with the recommendation first:

1. **A dedicated "LIVE TEST" light on the enclosure status face (recommended).** One LED (or a small group)
   behind a lettered window that reads LIVE TEST, so the meaning is in the words, not only the colour.
   Proposed colour: white or magenta, neither of which is used for the track-power lamp (green, red,
   yellow), the temperature bar (blue, green, yellow, red) or EPICAC's order row (blue). The owner picks.
2. The track-power lamp's green blink (already "a train is known running"). Not recommended: green reads
   as "clear", and the lamp is about track power, not about who is in control.
3. An EPICAC row. Not recommended: EPICAC shows link traffic, and a test is not a link.

## What it shows

| State | Pattern (proposed; question 3) | When |
|---|---|---|
| **Live test** | fast double flash (two 0.15 s flashes, then 0.7 s dark) | a live program said "live" within the last 3 s |
| **Not live** | dark | a live program said "ended" after the CSB1 confirmed power off, or no live program has run since mega_feed started and mega_feed says "none" |
| **Unknown** | slow blink (1 s on, 1 s off) | the live program stopped saying "live" without saying "ended" (it was killed or crashed: the guardian may be stopping the train), or the Mega has had no word from the Pi for 3 s, or at Mega power-up |

Unknown is never shown as dark: a program that died mid-test leaves the light blinking slowly until a person
starts a new run (which takes it over) or clears it (question 4). The pattern differs from the track-power
lamp's red flash (unknown power) and green blink (train running), so the two are never confused.

## How it is driven (one port owner)

- The Mega's port has one owner, `mega_feed`. A live program already talks to it through the lamp socket
  (`power_lamp.FeedLamp`, the lap's `--lamp`). The live program sends one new letter every second while it is
  live, and another when it has ended. `mega_feed` relays them to the Mega, exactly like the lamp letters.
- Proposed letters: `T` (live test, repeated every second) and `E` (test ended, power off confirmed). Neither
  is used today: the lamp uses `G B R F Y O ?`, the temperature bar the lowercase letters, and EPICAC's
  proposal uses bytes from 0x80. To be agreed with the Mega Firmware session.
- **This adds a write path** (two new letters through `mega_feed`, and a new output on the Mega), so it needs
  the owner's yes, and a `kitt_mega` change and reflash of the Mega (also the owner's yes).
- On the Mega: the light's own watchdog. No `T` for 3 s while live means unknown (slow blink), as the lamp's
  watchdog does for its letters.
- In the programs: the live program says `T` from the port opening, and `E` only after its stop sequence has
  had `<p0` confirmed. A stop that is not confirmed never says `E`, so the light stays live or goes unknown.
  The light is told only after the stop commands have been sent, as the lamp is, so it can never delay a stop.
- A pin: one free Mega pin, to be agreed with the Pin Map session (not claimed here). An LED at the panel's
  usual current needs only a resistor; a brighter beacon would need a transistor.

## Questions for the owner

1. **What counts as live:** the supervised lap, drive and throttle lap (and later the dispatcher's live runs),
   from port open to power off confirmed? Should Cirkitt LIVE/Test panels or other hardware bench tests count?
2. **Which light:** a dedicated LIVE TEST light on the status face (recommended), or another place? Which
   colour (white or magenta proposed)?
3. **The patterns:** fast double flash for live, slow blink for unknown, dark for not live?
4. **After a crash** (unknown): stay blinking slowly until the next run, or a "clear" button in KITT LINK
   admin mode?
5. **The write path:** may `mega_feed` relay two new letters (`T`, `E`) and `kitt_mega` drive one more output?
   That means a Mega reflash, with your yes when it is ready.
