# Night shift: summary

Written by a program, not by Claude, at **2026-12-26 00:13 UTC** (17:13 Vancouver).

- Sent to GitHub about every 3 hours. If this page is older than 7 hours, the night shift is off or has no connection.
- Everything here is **simulation**. Nothing goes live without a review.
- Every number belongs to the job named beside it. Details: `results/<job>.<version>.json`.

## Now

- Works on: **planner-stress-1** (0 of 320 runs), **map-stress-1** (11 of 600 runs).
- Since the first start on 2026-12-25 23:50 UTC: 15 cases, 0.2 hours of processor time, 3 starts, round 1 of the list.
- Uses 2 of 20 threads at the lowest priority; 28 GB of memory free; 0.0 GB on disk.
- Runs until 2027-01-04 07:59 UTC, then it ends by itself.

## Faults

- None so far.

## Results so far

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-1`, version `2821fddc-97e9`: running, 11 of 600 runs.
- 11 runs, 40 simulated hours, 346 orders.
- **No fault so far.**

## What a Ron should do with it

- Nothing yet. Look again later.
- To ask for something: `requests.json`, see `README.md`.

## Still to come

- `tune-drawn-1`: Better settings for the dispatcher, layout: as drawn
- `tune-noC-1`: Better settings for the dispatcher, layout: no siding at C
- `tune-leg-1`: Better settings for the dispatcher, layout: short leg
- `compare-against-1`: Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes
- `compare-layouts-1`: Layouts of Phase 3 that are still in question
- `compare-trains-1`: One, two or three beer trains in Phase 3
- `optimization-close-1`: Set-ups of the layout study that were too close to call
- `rush-24-1`: 24 beers at once: trains with 1 to 6 beer cars
- `training-continue-1`: Goes on from the best settings of the training study
- `compare-stops-1`: Stops at the lifts of 20, 30 and 45 s
- `compare-speeds-1`: Trains that run slower or faster than the program believes
- `compare-week-1`: A day at the office, over and over: quiet mornings, busy evenings
- `compare-phase2-1`: Phase 2: one or two beer trains
- `drift-1`: Repeats old cases: same case, same version, same result
- After that a new round begins by itself, with new seeds and longer runs.

## Versions

- Map: `2821fddc`, in use since 2026-12-25 23:50 UTC.
- Planner: `1c911a77`, the same as on the main branch. Main branch, commit 3e7817e7: planner version 1c911a77.
- Settings search: works on a copy of the map logic of 2026-12-25 (`study-ef8c7cc7`). A new map does not change it; a Ron has to rebuild it then.
