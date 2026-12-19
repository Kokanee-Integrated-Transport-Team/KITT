# H4: Re-flash `kitt_mega` on the Arduino Mega 2560 (human task)

- State: open; needs the owner's yes in the session doing it, plus a firmware backup first
- Last checkpoint: 2026-12-18 (Ron, task created)

## Facts (2026-12-16, from `BD-FLOW`'s sessions and PR #146)

- The Mega passed a full pin test: 67 of 68. D13 fails only the pull-up test, likely because of the clone's on-board L LED.
- It still has `mega_pin_test` flashed, not `kitt_mega`.

## Open before flashing

1. Which `kitt_mega`: the version on `main`, or `kitt_mega 2` from PR #109 / #139 / #143 (not merged; #109 and #139 both claim "kitt_mega 2"). Ron sets this in the Phase 1 plan; the owner approves.
2. Bench only, not connected to the layout. The owner says whether H2 must close first.
3. Backup: read the current flash with `avrdude` (read mode) and save the `.hex` before writing.

## Done means

Backup saved, `kitt_mega` flashed with the owner's yes, version reported by the board recorded here.
