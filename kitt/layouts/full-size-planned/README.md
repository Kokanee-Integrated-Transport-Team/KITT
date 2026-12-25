# Full-size layout: planned, not built

**None of this exists.** This folder is a drawing for KITT LINK's full layout view (Monitor tab, **Full layout
(planned)**). KITT runs on the test oval, [`../oval-4x8`](../oval-4x8/README.md), and that stays the default
everywhere.

![Track plan](track-plan.svg)

## Files

| File | What it is |
|---|---|
| `map.toml` | The 16 block names and the phase of each. `planned = true` |
| `diagram.toml` | The 16 turnouts, the places A to D, the planned trains and the text drawing. `planned = true` |
| `track-plan.svg` | The drawing. Not to scale; bends are simplified. Neutral place names only |

There is no sketch, `occupancy.toml` or `block_signals.toml`, on purpose.

## What `planned = true` does

- **Refused by everything that acts on a layout, or says what is on it:** the dispatcher, the supervised lap
  and drive, the Throttle window, the right-of-way plan, the occupancy engine, the CROR signal layout, the
  programming track reader and KITT LINK's own track diagram (`refuse_planned` in
  `services/pi_services/dispatch_map.py`).
- **A mark in either file is enough.** `map.toml` and `diagram.toml` both carry it.
- **Only a missing flag or exactly `false` means built.** Any other value is refused too.
- **Shown only by** `services/pi_services/link_planned.py`, which has no block state other than "planned, not
  built": never free, never occupied.
- **IDs, detector numbers and tags are refused** in these files, because none is decided.

## Blocks

| Phase | Blocks | Total |
|---|---|---|
| 1, wellness | WW, WT (place A), WQ (bypass beside A), WE (place B), N2 | 5 |
| 2, kitchen | N1, NW, S1, WC (place C), WB (siding beside C) | 10 |
| 3, offices | ARRS, SM (place D), SS, UT, NM, NS | 16 |

Track is drawn in the phase that lays it. The legs of the triangle and of the wye are laid with their
turnouts (Phases 1 and 2), before the trains that use all of them.

Track at the turnouts, between two blocks, belongs to no block here: where each gap goes is not decided.

## Turnouts

| Phase that lays them | Turnouts | Total |
|---|---|---|
| 1 | FW and FE (bypass), TW, TL and TN (triangle), TE | 6 |
| 2 | TS, CS and CN (siding at C), WY.E, WY.W and WY.S (wye) | 12 |
| 3 | P1 to P4 (passing sidings) | 16 |

## Sources

- Counts, phases, bypass, siding and places: D-739 to D-745. The request for this view: D-765.
- Block and turnout names: the planning map's own short names. No decision fixes them yet. The planning map
  has one name, WY, for the three turnouts of the wye; the endings .E, .W and .S are used only here.

## Left out, because it is not decided

- Lengths, curves, gaps, turnout sizes, EX-RAIL IDs, turnout IDs, detectors, readers, tags, signals.
- The elevator tags at A to D: their numbers are a proposal.
- Two optional sidings in the kitchen, with 4 more turnouts.
- The triangle and the wye can turn a train round, which needs a polarity change that is not designed.

When the layout is built it gets its own folder, with real files and its own review. This one is not
converted by removing the flag.
