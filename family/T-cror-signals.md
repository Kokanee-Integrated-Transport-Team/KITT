# T-cror-signals: CROR trackside signals (tracked, not started)

| Field | Value |
|---|---|
| Task id | `T-cror-signals` |
| Title | CROR signals at every signal location, test track and full layout |
| State | tracked, not started (owner 2026-12-19: "we don't need to work on this just yet") |
| Proposed assignee | none yet |
| Decisions | D-245 (reference and scope), D-244 (M-14 confirmed), D-001 and `CLAUDE.md` safety rules, D-228 (CSB1 is the only turnout authority), D-215 (power ban) |
| Items covered | draft PR #129 (CROR signal design, head `8e3769e`), PR #121 section 6 (route locking), branch `feature/turnout-signal` (salvage), lamp tags in #103 |
| Last checkpoint | 2026-12-19 (Ron) |

## Goal and done means

Every signal location on the test track and the full layout shows CROR aspects correctly, from a
light configuration that can display every aspect the design uses, driven by code that never shows a
proceed aspect on unknown occupancy or an unconfirmed turnout.

Done means:

1. A summary of the CROR 400-series signal rules in Ron's own words (rule number, name, indication,
   lights), from Transport Canada's official CROR, each rule covered once.
2. One signal-location light configuration (heads, lights per head, colours, flashing) that can show
   every aspect in the summary; LED count and driver channels per location.
3. The aspect logic: inputs (block occupancy, point position, route, next signal's aspect), rules for
   each aspect, stale or failed input = Stop, how it fits D-228 (CSB1 authority) and route locking.
4. Where it runs (Pi, hut, node or CSB1 side), decided with Q-033 and Q-044.
5. Code and tests in small PRs (D-235: SAFETY items in their own PRs); installation per layout.

## References

- Transport Canada, Canadian Rail Operating Rules (2022-2023):
  https://tc.canada.ca/en/rail-transportation/rules/2022-2023/canadian-rail-operating-rules
  (section "General description and location of fixed signals" and the signal rules). The site's
  browser check blocked Ron's browser on 2026-12-19; read it from a normal browser or ask the owner.
- Visual aid: "CROR (Canadian Rail Operating Rules).gif", Wikimedia Commons, author Signalfanjack,
  CC BY 4.0 (two frames looping every 2.2 s, which shows the flashing aspects). Any copy needs
  attribution and the licence link.
- Never commit Transport Canada pages or third-party charts into the repo; cite rule numbers.

## Open points

- Q-055 (b): start after Q-033 (turnout controller) or not.
- Signals for loading and delivering beer (M-14): which rules apply at the beer spots.
- LED stock and colours (lunar white needed or not), flash rate, head mounting; buying confirm-first.

## Rule index (from the owner's screenshots of the Transport Canada page, 2026-12-19 22:13 UTC)

The owner sent three screenshots of "General Description and Location of Fixed Signals" (CROR
2022-2023) because the site's browser check blocks Ron's browser. Names and meanings below are
summarised in Ron's words; the screenshots stay out of git (Crown copyright). The light pictures in
the screenshots are too small to read reliably: take each aspect's lights from the source at full size
when the design starts.

General: 401 location (signals above or to the right of the track they govern, exceptions by bulletin
or special instructions); 401.1 the signal displayed governs to the next signal or block end; 401.2 no
advance signal (approach prepared to stop where there is none); 402 positioning (dummy masts and
cantilevers per company instructions); 403 appearance (colour, position, flashing, arrows, plates,
number plates); 404 standard indications are rules 405 to 440.

| Rule | Name | Meaning (short) |
|---|---|---|
| 405 | Clear | Proceed |
| 406 | Clear to Limited | Proceed, approach next signal at Limited speed |
| 407 | Clear to Medium | Same, at Medium speed |
| 408 | Clear to Diverging | Same, at Diverging speed |
| 409 | Clear to Slow | Same, at Slow speed |
| 410 | Clear to Restricting | Proceed, next signal shows Restricting |
| 411 | Clear to Stop | Proceed, prepare to stop at next signal |
| 412 | Advance Clear to Limited | Proceed, approach the second signal at Limited speed |
| 413 | Advance Clear to Medium | Same, at Medium speed |
| 414 | Advance Clear to Slow | Same, at Slow speed |
| 414A | Advance Clear to Diverging | Same, at Diverging speed |
| 415 | Advance Clear to Stop | Proceed, prepared to stop at the second signal |
| 416 | Limited to Clear | Limited speed past the signal and through turnouts |
| 417 | Limited to Limited | Limited through; approach next signal at Limited |
| 418 | Limited to Medium | Limited through; next at Medium |
| 419 | Limited to Slow | Limited through; next at Slow |
| 419A | Limited to Diverging | Limited through; next at Diverging |
| 420 | Limited to Restricting | Limited through; next signal shows Restricting |
| 421 | Limited to Stop | Limited through; prepare to stop at next signal |
| 422 | Medium to Clear | Medium speed past the signal and through turnouts |
| 423 | Medium to Limited | Medium through; next at Limited |
| 424 | Medium to Medium | Medium through; next at Medium |
| 425 | Medium to Slow | Medium through; next at Slow |
| 425A | Medium to Diverging | Medium through; next at Diverging |
| 426, 427 | not in the screenshots | to read from the source |
| 428 | Diverging to Clear | Diverging speed past the signal and through turnouts |
| 429 | Diverging to Stop | Diverging through; prepare to stop at next signal |
| 430 | Diverging | Reduced speed, not over Diverging, past the signal and through turnouts |
| 431 | Slow to Clear | Slow speed past the signal and through turnouts |
| 432 | Slow to Limited | Slow through; next at Limited |
| 432A | Diverging to Limited | Diverging through; next at Limited |
| 433 | Slow to Medium | Slow through; next at Medium |
| 433A | Diverging to Medium | Diverging through; next at Medium |
| 434 | Slow to Slow | Slow through; next at Slow |
| 434A | Diverging to Diverging | Diverging through; next at Diverging |
| 435 | Slow to Stop | Slow through; prepare to stop at next signal |
| 436 | Restricting | Proceed at Restricted speed |
| 437 | Stop and Proceed | Stop, then proceed at Restricted speed |
| 438 | Take or Leave Siding or Other Track | Indication set in special instructions for each use (candidate for the beer spur) |
| 439 | Stop | Stop (an optional note on stopping short of the signal) |
| 440 | Direction Indicator | Flashing arrow with block signals: the route at the next controlled location is lined and secured in the arrow's direction |

Preliminary reading of the pictures, to verify at full size: aspects use up to three colour-light
heads on one mast (red, yellow, green), some with flashing lights, dwarf signals, a "DV" (diverging)
plate, and the 440 arrow board. A location that can show every aspect therefore needs about three
three-colour heads with flashing control, the plate, and the arrow; the count per location is a design
item. Speed values (Limited, Medium, Diverging, Slow, Restricted) are not in these screenshots; Mom's
memory gave 45, 30, 25 and 15 mph from the lost chart: verify against the CROR definitions.

## Which lights flash (2026-12-19 22:19 UTC)

The Wikimedia Commons chart (CC BY 4.0, Signalfanjack) is a two-frame GIF: lights that differ between
the frames are the flashing ones. Ron read it in the browser pane by decoding both frames and marking
every light that changes (for example 406 Clear to Limited: yellow over flashing green; 415 Advance
Clear to Stop: flashing yellow over red). The chart also shows 426 (Medium to Restricting) and 427
(Medium to Stop), which the Transport Canada screenshots did not include. When the design starts, Ron
transcribes every aspect (heads, colours, solid or flashing, plates) from this chart and checks each
against Transport Canada's text, which is the authority.
