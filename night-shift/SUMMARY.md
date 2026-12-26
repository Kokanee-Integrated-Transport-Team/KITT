# Night shift: summary

Written by a program, not by Claude, at **2026-12-26 02:42 UTC** (19:42 Vancouver).

- Sent to GitHub about every 3 hours. If this page is older than 7 hours, the night shift is off or has no connection.
- Everything here is **simulation**. Nothing goes live without a review.
- Every number belongs to the job named beside it. Details: `results/<job>.<version>.json`.

## Now

- Works on: **planner-stress-1** (317 of 320 runs), **tune-drawn-1** (try 4 of at most 24, 4 in a row without gain (ends at 6)).
- Since the first start on 2026-12-25 23:50 UTC: 4430 cases, 20.3 hours of processor time, 4 starts, round 1 of the list.
- Uses 16 of 20 threads at the lowest priority; 33 GB of memory free; 0.0 GB on disk.
- Runs until 2027-01-04 07:59 UTC, then it ends by itself.

## Faults

- **Unsafe: 2.** Other (stuck, never ends, program error): 79.
- Unsafe: planner-stress-1, case 5200056, version 1c911a77-1210, found 2026-12-26 01:42 UTC, the same when repeated: yes.
- Unsafe: planner-stress-1, case 5200207, version 1c911a77-1210, found 2026-12-26 02:13 UTC, the same when repeated: yes.
- Lists and examples: `results/faults.json`.

## Results so far

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-1`, version `1c911a77-1210`: running, 317 of 320 runs.
- 317 runs, 358 simulated hours, 3321 orders.
- Faults: 2 x unsafe (0.6 %), 30 x an order never arrives (only with a smaller search or older rules than today) (9.5 %), 16 x an order never arrives (5.0 %). Unsafe: **2**.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-1`, version `study-ef8c7cc7`: running, try 4 of at most 24, 4 in a row without gain (ends at 6).
- No better settings found so far (4 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-1`, version `study-ef8c7cc7`: not finished, try 0 of at most 24, 0 in a row without gain (ends at 6).
- No better settings found so far (0 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-1`, version `2821fddc-97e9`: finished (600 runs), 600 of 600 runs.
- 600 runs, 2130 simulated hours, 17051 orders.
- Faults: 28 x a long train never moves again (4.7 %), 5 x a beer never arrives (0.8 %). Unsafe: **0**.

## What a Ron should do with it

- **First: look at the unsafe cases.** `results/faults.json` has the case; the same case and version give the same run again. Find the rule that failed, repair it in the planner or the map, add the case as a test, and send it through the normal review.
- Stuck cases are not dangerous, but a beer does not arrive: look at the kinds in `results/faults.json` and whether one cause explains many.
- To ask for something: `requests.json`, see `README.md`.

## Still to come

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
