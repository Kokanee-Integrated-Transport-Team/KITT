# Night shift: summary

Written by a program, not by Claude, at **2026-12-26 05:51 UTC** (22:51 Vancouver).

- Sent to GitHub about every 3 hours. If this page is older than 7 hours, the night shift is off or has no connection.
- Everything here is **simulation**. Nothing goes live without a review.
- Every number belongs to the job named beside it. Details: `results/<job>.<version>.json`.

## Now

- Works on: **planner-stress-2** (383 of 640 runs), **tune-drawn-2** (try 2 of at most 32, 2 in a row without gain (ends at 6)).
- Since the first start on 2026-12-25 23:50 UTC: 25718 cases, 76.6 hours of processor time, 5 starts, round 2 of the list.
- Uses 13 of 20 threads at the lowest priority; 29 GB of memory free; 0.1 GB on disk.
- Runs until 2027-01-04 07:59 UTC, then it ends by itself.

## Faults

- **Unsafe: 4.** Other (stuck, never ends, program error): 196.
- Unsafe: planner-stress-1, case 5200056, version 1c911a77-1210, found 2026-12-26 01:42 UTC, the same when repeated: yes.
- Unsafe: planner-stress-1, case 5200207, version 1c911a77-1210, found 2026-12-26 02:13 UTC, the same when repeated: yes.
- Unsafe: map-stress-2, case 5510645, version 2821fddc-97e9, found 2026-12-26 04:51 UTC, the same when repeated: yes.
- Unsafe: map-stress-2, case 5510877, version 2821fddc-97e9, found 2026-12-26 05:02 UTC, the same when repeated: yes.
- Lists and examples: `results/faults.json`.

## Results so far

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-2`, version `1c911a77-1210`: running, 383 of 640 runs.
- 383 runs, 434 simulated hours, 4150 orders.
- Faults: 35 x an order never arrives (only with a smaller search or older rules than today) (9.1 %), 15 x an order never arrives (3.9 %). Unsafe: **0**.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-2`, version `study-ef8c7cc7`: running, try 2 of at most 32, 2 in a row without gain (ends at 6).
- No better settings found so far (2 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-2`, version `2821fddc-97e9`: finished (1200 runs), 1200 of 1200 runs.
- 1200 runs, 4247 simulated hours, 34282 orders.
- Faults: 2 x unsafe (0.2 %), 60 x a long train never moves again (5.0 %), 3 x a beer never arrives (0.2 %), 1 x the program of the run stops with an error (0.1 %). Unsafe: **2**.

### Repeats old cases: same case, same version, same result

- Job `drift-1`, version `all`: finished (60 cases repeated), 60 of up to 60 cases.
- 60 of 60 old cases gave exactly the same result again.

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-1`, version `2821fddc-97e9`: finished (the most runs that were planned (20 per set-up and kind of order)), round 20 of at most 20.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.8 min, slow tenth 11.0 min, 994 beers, long trains 22 scale km per hour, slower than the best by 3.2 % (-9.1 to 17.3 %), not a clear difference
- 1 beer train: middle 11.7 min, slow tenth 39.2 min, 994 beers, long trains 22 scale km per hour, slower than the best by 243.8 % (177.4 to 326.1 %)
- 3 beer trains: middle 3.0 min, slow tenth 10.2 min, 994 beers, long trains 21 scale km per hour
- no siding at C: middle 2.8 min, slow tenth 11.4 min, 994 beers, long trains 22 scale km per hour, slower than the best by 4.6 % (-9.6 to 21.0 %), not a clear difference
- short leg: middle 2.5 min, slow tenth 11.0 min, 994 beers, long trains 19 scale km per hour, slower than the best by 0.4 % (-12.9 to 15.6 %), not a clear difference

### Phase 2: one or two beer trains

- Job `compare-phase2-1`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 80.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 21.6 min, slow tenth 74.0 min, 1877 beers, long trains 28 scale km per hour, not delivered 8, slower than the best by 73.7 % (50.0 to 101.2 %)
- 2 beer trains: middle 5.9 min, slow tenth 20.1 min, 1885 beers, long trains 20 scale km per hour

### Trains that run slower or faster than the program believes

- Job `compare-speeds-1`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 60.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.5 min, slow tenth 11.6 min, 944 beers, long trains 22 scale km per hour, slower than the best by 21.6 % (14.7 to 28.9 %)
- slower by up to 10 %: middle 7.4 min, slow tenth 25.9 min, 944 beers, long trains 22 scale km per hour, slower than the best by 97.7 % (71.4 to 127.9 %)
- faster by up to 10 %: middle 3.9 min, slow tenth 10.2 min, 944 beers, long trains 23 scale km per hour, slower than the best by 9.5 % (3.9 to 15.3 %)
- slower by up to 30 %: middle 10.6 min, slow tenth 39.3 min, 944 beers, long trains 20 scale km per hour, slower than the best by 171.9 % (132.2 to 218.4 %)
- faster by up to 30 %: middle 3.2 min, slow tenth 9.2 min, 944 beers, long trains 24 scale km per hour
- mixed by up to 30 %: middle 7.6 min, slow tenth 21.8 min, 944 beers, long trains 19 scale km per hour, slower than the best by 96.7 % (73.9 to 122.6 %)

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-1`, version `rush`: finished (the most runs that were planned (16 per set-up and kind of order)), round 16 of at most 16.
- Fastest so far: **3 trains, 4 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 40.7 min, slow tenth 75.6 min, 384 beers, long trains 23 scale km per hour, slower than the best by 110.4 % (97.1 to 124.5 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 40.6 min, slow tenth 74.7 min, 384 beers, long trains 24 scale km per hour, slower than the best by 108.7 % (95.0 to 123.3 %)
- 2 trains, 2 cars, lifts as designed: middle 31.5 min, slow tenth 55.3 min, 384 beers, long trains 21 scale km per hour, slower than the best by 59.5 % (51.6 to 67.9 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 28.0 min, slow tenth 49.0 min, 384 beers, long trains 21 scale km per hour, slower than the best by 39.6 % (30.7 to 49.0 %)
- 2 trains, 3 cars, lifts as designed: middle 29.6 min, slow tenth 53.0 min, 384 beers, long trains 16 scale km per hour, slower than the best by 45.8 % (36.7 to 55.5 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 24.9 min, slow tenth 44.2 min, 384 beers, long trains 19 scale km per hour, slower than the best by 21.8 % (16.4 to 27.4 %)
- 2 trains, 4 cars, lifts as designed: middle 28.6 min, slow tenth 51.0 min, 384 beers, long trains 18 scale km per hour, slower than the best by 40.1 % (30.7 to 50.2 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.6 min, slow tenth 40.5 min, 384 beers, long trains 20 scale km per hour, slower than the best by 12.2 % (2.6 to 22.6 %)
- 2 trains, 5 cars, lifts as designed: middle 28.1 min, slow tenth 50.1 min, 384 beers, long trains 14 scale km per hour, slower than the best by 40.9 % (29.9 to 52.9 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.8 min, slow tenth 39.7 min, 384 beers, long trains 17 scale km per hour, slower than the best by 11.9 % (4.2 to 20.1 %)
- 2 trains, 6 cars, lifts as designed: middle 30.2 min, slow tenth 50.7 min, 384 beers, long trains 14 scale km per hour, slower than the best by 38.3 % (24.7 to 53.4 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 23.8 min, slow tenth 38.9 min, 384 beers, long trains 14 scale km per hour, slower than the best by 2.8 % (-5.9 to 12.4 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 34.8 min, slow tenth 62.4 min, 384 beers, long trains 22 scale km per hour, slower than the best by 74.0 % (61.4 to 87.6 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 33.7 min, slow tenth 59.5 min, 384 beers, long trains 22 scale km per hour, slower than the best by 70.7 % (56.3 to 86.4 %)
- 3 trains, 2 cars, lifts as designed: middle 26.4 min, slow tenth 48.7 min, 384 beers, long trains 18 scale km per hour, slower than the best by 39.5 % (27.0 to 53.3 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 21.8 min, slow tenth 39.3 min, 384 beers, long trains 17 scale km per hour, slower than the best by 11.2 % (-0.1 to 23.6 %), not a clear difference
- 3 trains, 3 cars, lifts as designed: middle 27.4 min, slow tenth 45.9 min, 384 beers, long trains 14 scale km per hour, slower than the best by 31.0 % (20.8 to 42.1 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.3 min, slow tenth 38.1 min, 373 beers, long trains 12 scale km per hour, not delivered 11, slower than the best by 3.1 % (-6.2 to 13.3 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 26.6 min, slow tenth 47.8 min, 384 beers, long trains 13 scale km per hour, slower than the best by 28.3 % (20.0 to 37.1 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 21.5 min, slow tenth 36.8 min, 384 beers, long trains 16 scale km per hour
- 3 trains, 5 cars, lifts as designed: middle 27.6 min, slow tenth 49.4 min, 384 beers, long trains 13 scale km per hour, slower than the best by 33.6 % (23.7 to 44.2 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 22.8 min, slow tenth 36.5 min, 384 beers, long trains 15 scale km per hour, slower than the best by 1.9 % (-6.5 to 11.1 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 31.6 min, slow tenth 55.8 min, 384 beers, long trains 11 scale km per hour, slower than the best by 50.7 % (40.9 to 61.2 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 23.7 min, slow tenth 41.4 min, 384 beers, long trains 14 scale km per hour, slower than the best by 7.2 % (-1.4 to 16.6 %), not a clear difference

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-1`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 60.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 10.9 min, slow tenth 34.4 min, 1874 beers, long trains 21 scale km per hour
- 30 s: middle 12.5 min, slow tenth 36.4 min, 1874 beers, long trains 20 scale km per hour, slower than the best by 18.6 % (11.2 to 26.5 %)
- 45 s: middle 16.0 min, slow tenth 43.7 min, 1873 beers, long trains 20 scale km per hour, not delivered 1, slower than the best by 41.9 % (32.3 to 52.3 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-1`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 80.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 28.1 min, slow tenth 83.3 min, 2335 beers, long trains 22 scale km per hour, not delivered 109, slower than the best by 164.0 % (128.5 to 205.1 %)
- 2 beer trains: middle 8.4 min, slow tenth 28.3 min, 2444 beers, long trains 22 scale km per hour, slower than the best by 12.8 % (4.5 to 21.8 %)
- 3 beer trains: middle 6.9 min, slow tenth 18.8 min, 2444 beers, long trains 19 scale km per hour

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-1`, version `2821fddc-97e9`: finished (the most runs that were planned (120 per set-up and kind of order)), round 120 of at most 120.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.4 min, slow tenth 11.4 min, 3170 beers, long trains 22 scale km per hour, slower than the best by 1.6 % (-2.1 to 5.4 %), not a clear difference
- no siding at C: middle 3.5 min, slow tenth 11.6 min, 3170 beers, long trains 22 scale km per hour, slower than the best by 3.1 % (-0.5 to 6.8 %), not a clear difference
- short leg: middle 3.3 min, slow tenth 11.4 min, 3170 beers, long trains 20 scale km per hour
- no north siding: middle 5.7 min, slow tenth 14.6 min, 3169 beers, long trains 17 scale km per hour, not delivered 1, slower than the best by 69.3 % (57.1 to 82.5 %)
- no south siding: middle 4.5 min, slow tenth 12.4 min, 3164 beers, long trains 21 scale km per hour, not delivered 1, slower than the best by 30.1 % (21.5 to 39.3 %)

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-1`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 24, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-1`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 120.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 2.0 min, slow tenth 5.3 min, 1048 beers, long trains 20 scale km per hour, slower than the best by 2.9 % (1.6 to 4.3 %)
- rest 60 s: middle 2.0 min, slow tenth 5.3 min, 1048 beers, long trains 20 scale km per hour, slower than the best by 2.9 % (1.6 to 4.3 %)
- rest 120 s: middle 2.0 min, slow tenth 5.3 min, 1048 beers, long trains 17 scale km per hour, slower than the best by 3.4 % (1.7 to 5.1 %)
- rest 300 s: middle 1.8 min, slow tenth 5.4 min, 1048 beers, long trains 10 scale km per hour, slower than the best by 2.5 % (1.0 to 3.9 %)
- rest 600 s: middle 1.7 min, slow tenth 5.3 min, 1048 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-1`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 24, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-1`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 24, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-1`, version `1c911a77-1210`: finished (320 runs), 320 of 320 runs.
- 320 runs, 362 simulated hours, 3344 orders.
- Faults: 2 x unsafe (0.6 %), 31 x an order never arrives (only with a smaller search or older rules than today) (9.7 %), 18 x an order never arrives (5.6 %). Unsafe: **2**.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-1`, version `2821fddc-97e9`: finished (600 runs), 600 of 600 runs.
- 600 runs, 2130 simulated hours, 17051 orders.
- Faults: 28 x a long train never moves again (4.7 %), 5 x a beer never arrives (0.8 %). Unsafe: **0**.

## What a Ron should do with it

- **First: look at the unsafe cases.** `results/faults.json` has the case; the same case and version give the same run again. Find the rule that failed, repair it in the planner or the map, add the case as a test, and send it through the normal review.
- Stuck cases are not dangerous, but a beer does not arrive: look at the kinds in `results/faults.json` and whether one cause explains many.
- Finished comparisons (compare-against-1, compare-layouts-1, compare-trains-1, rush-24-1, compare-stops-1, compare-speeds-1, compare-week-1, compare-phase2-1) may go to the host as they are, with the word simulation.
- To ask for something: `requests.json`, see `README.md`.

## Still to come

- `training-continue-1`: Goes on from the best settings of the training study (waits for from-training.json: the training study has not said that it still improves)
- `tune-noC-2`: Better settings for the dispatcher, layout: no siding at C
- `tune-leg-2`: Better settings for the dispatcher, layout: short leg
- `compare-against-2`: Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes
- `compare-layouts-2`: Layouts of Phase 3 that are still in question
- `compare-trains-2`: One, two or three beer trains in Phase 3
- `optimization-close-2`: Set-ups of the layout study that were too close to call
- `rush-24-2`: 24 beers at once: trains with 1 to 6 beer cars
- `compare-stops-2`: Stops at the lifts of 20, 30 and 45 s
- `compare-speeds-2`: Trains that run slower or faster than the program believes
- `compare-week-2`: A day at the office, over and over: quiet mornings, busy evenings
- `compare-phase2-2`: Phase 2: one or two beer trains
- `drift-2`: Repeats old cases: same case, same version, same result
- After that a new round begins by itself, with new seeds and longer runs.

## Versions

- Map: `2821fddc`, in use since 2026-12-25 23:50 UTC.
- Planner: `1c911a77`, the same as on the main branch. Main branch, commit 3e7817e7: planner version 1c911a77.
- Settings search: works on a copy of the map logic of 2026-12-25 (`study-ef8c7cc7`). A new map does not change it; a Ron has to rebuild it then.
