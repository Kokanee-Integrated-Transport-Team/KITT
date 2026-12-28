# Night shift: summary

Written by a program, not by Claude, at **2026-12-28 07:48 UTC** (00:48 Vancouver).

- Sent to GitHub about every 3 hours. If this page is older than 7 hours, the night shift is off or has no connection.
- Everything here is **simulation**. Nothing goes live without a review.
- Every number belongs to the job named beside it. Details: `results/<job>.<version>.json`.

## Now

- Works on: **rush-24-8** (round 113 of at most 128).
- Since the first start on 2026-12-25 23:50 UTC: 244945 cases, 909.4 hours of processor time, 5 starts, round 8 of the list.
- Uses 14 of 20 threads at the lowest priority; 39 GB of memory free; 0.1 GB on disk.
- Runs until 2027-01-04 07:59 UTC, then it ends by itself.

## Faults

- **Unsafe: 17.** Other (stuck, never ends, program error): 700.
- Unsafe: map-stress-3, case 5710476, version 2821fddc-97e9, found 2026-12-26 09:08 UTC, the same when repeated: yes.
- Unsafe: map-stress-3, case 5710568, version 2821fddc-97e9, found 2026-12-26 09:12 UTC, the same when repeated: yes.
- Unsafe: map-stress-3, case 5711405, version 2821fddc-97e9, found 2026-12-26 09:38 UTC, the same when repeated: yes.
- Unsafe: map-stress-3, case 5711480, version 2821fddc-97e9, found 2026-12-26 09:40 UTC, the same when repeated: yes.
- Unsafe: map-stress-4, case 5910213, version 2821fddc-97e9, found 2026-12-26 13:44 UTC, the same when repeated: yes.
- Unsafe: map-stress-4, case 5910672, version 2821fddc-97e9, found 2026-12-26 14:02 UTC, the same when repeated: yes.
- Unsafe: map-stress-4, case 5911195, version 2821fddc-97e9, found 2026-12-26 14:21 UTC, the same when repeated: yes.
- Unsafe: map-stress-4, case 5911465, version 2821fddc-97e9, found 2026-12-26 14:30 UTC, the same when repeated: yes.
- Unsafe: planner-stress-4, case 5800577, version 1c911a77-1210, found 2026-12-26 15:59 UTC, the same when repeated: yes.
- Unsafe: map-stress-5, case 6110759, version 2821fddc-97e9, found 2026-12-26 20:40 UTC, the same when repeated: yes.
- Unsafe: map-stress-5, case 6111153, version 2821fddc-97e9, found 2026-12-26 21:25 UTC, the same when repeated: yes.
- Unsafe: planner-stress-7, case 6400578, version a16e6e53-1210, found 2026-12-27 18:58 UTC, the same when repeated: yes.
- Lists and examples: `results/faults.json`.

## Results so far

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-8`, version `rush`: running, round 113 of at most 128.
- Fastest so far: **3 trains, 4 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 40.7 min, slow tenth 74.7 min, 2736 beers, long trains 23 scale km per hour, slower than the best by 107.7 % (101.8 to 113.8 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 40.6 min, slow tenth 74.7 min, 2736 beers, long trains 23 scale km per hour, slower than the best by 107.1 % (100.9 to 113.5 %)
- 2 trains, 2 cars, lifts as designed: middle 31.6 min, slow tenth 56.0 min, 2736 beers, long trains 20 scale km per hour, slower than the best by 58.3 % (54.2 to 62.4 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 27.7 min, slow tenth 49.4 min, 2736 beers, long trains 20 scale km per hour, slower than the best by 39.3 % (35.9 to 42.7 %)
- 2 trains, 3 cars, lifts as designed: middle 29.8 min, slow tenth 52.4 min, 2736 beers, long trains 17 scale km per hour, slower than the best by 44.8 % (40.8 to 48.9 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 25.0 min, slow tenth 43.5 min, 2736 beers, long trains 19 scale km per hour, slower than the best by 18.1 % (14.9 to 21.4 %)
- 2 trains, 4 cars, lifts as designed: middle 29.2 min, slow tenth 50.7 min, 2736 beers, long trains 17 scale km per hour, slower than the best by 40.9 % (37.0 to 45.0 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.7 min, slow tenth 40.8 min, 2736 beers, long trains 19 scale km per hour, slower than the best by 11.5 % (8.2 to 14.9 %)
- 2 trains, 5 cars, lifts as designed: middle 29.2 min, slow tenth 50.9 min, 2712 beers, long trains 15 scale km per hour, slower than the best by 41.4 % (37.1 to 45.8 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 22.8 min, slow tenth 39.2 min, 2712 beers, long trains 17 scale km per hour, slower than the best by 8.9 % (5.7 to 12.2 %)
- 2 trains, 6 cars, lifts as designed: middle 31.1 min, slow tenth 52.8 min, 2712 beers, long trains 14 scale km per hour, slower than the best by 42.6 % (37.9 to 47.5 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 23.4 min, slow tenth 39.8 min, 2736 beers, long trains 14 scale km per hour, slower than the best by 4.8 % (1.6 to 8.1 %)
- 3 trains, 1 car, lifts as designed: middle 32.8 min, slow tenth 59.7 min, 2688 beers, long trains 20 scale km per hour, slower than the best by 68.5 % (63.3 to 73.9 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 32.3 min, slow tenth 58.9 min, 2682 beers, long trains 19 scale km per hour, not delivered 6, slower than the best by 65.2 % (60.0 to 70.6 %)
- 3 trains, 2 cars, lifts as designed: middle 26.5 min, slow tenth 46.6 min, 2712 beers, long trains 17 scale km per hour, slower than the best by 32.0 % (28.3 to 35.9 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 22.7 min, slow tenth 40.2 min, 2712 beers, long trains 18 scale km per hour, slower than the best by 14.2 % (10.7 to 17.7 %)
- 3 trains, 3 cars, lifts as designed: middle 26.7 min, slow tenth 45.6 min, 2712 beers, long trains 14 scale km per hour, slower than the best by 27.1 % (23.1 to 31.2 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.4 min, slow tenth 36.9 min, 2712 beers, long trains 16 scale km per hour, slower than the best by 2.2 % (-1.0 to 5.6 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 27.7 min, slow tenth 46.4 min, 2712 beers, long trains 14 scale km per hour, slower than the best by 29.0 % (25.3 to 32.9 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.1 min, slow tenth 36.8 min, 2712 beers, long trains 14 scale km per hour
- 3 trains, 5 cars, lifts as designed: middle 28.3 min, slow tenth 49.2 min, 2712 beers, long trains 13 scale km per hour, slower than the best by 34.6 % (29.7 to 39.8 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 22.5 min, slow tenth 36.9 min, 2712 beers, long trains 15 scale km per hour, slower than the best by 3.1 % (-0.2 to 6.5 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 31.1 min, slow tenth 53.6 min, 2712 beers, long trains 11 scale km per hour, slower than the best by 42.9 % (37.5 to 48.6 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 24.2 min, slow tenth 38.6 min, 2712 beers, long trains 12 scale km per hour, slower than the best by 1.9 % (-2.0 to 5.8 %), not a clear difference

### Repeats old cases: same case, same version, same result

- Job `drift-8`, version `all`: finished (240 cases repeated), 240 of up to 240 cases.
- 240 of 240 old cases gave exactly the same result again.

### Phase 2: one or two beer trains

- Job `compare-phase2-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 640.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 23.0 min, slow tenth 74.1 min, 1871 beers, long trains 28 scale km per hour, not delivered 63, slower than the best by 107.4 % (69.3 to 154.0 %)
- 2 beer trains: middle 4.7 min, slow tenth 8.1 min, 1934 beers, long trains 17 scale km per hour

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-8`, version `ee499000-97e9`: finished (the most runs that were planned (160 per set-up and kind of order)), round 160 of at most 160.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.7 min, slow tenth 9.5 min, 7715 beers, long trains 22 scale km per hour, slower than the best by 2.6 % (-1.7 to 7.0 %), not a clear difference
- 1 beer train: middle 10.5 min, slow tenth 40.0 min, 7715 beers, long trains 23 scale km per hour, slower than the best by 238.3 % (208.7 to 270.6 %)
- 3 beer trains: middle 2.9 min, slow tenth 9.0 min, 7715 beers, long trains 21 scale km per hour
- no siding at C: middle 2.8 min, slow tenth 9.6 min, 7715 beers, long trains 22 scale km per hour, slower than the best by 3.3 % (-1.1 to 8.0 %), not a clear difference
- short leg: middle 2.4 min, slow tenth 9.7 min, 7715 beers, long trains 19 scale km per hour, slower than the best by 0.9 % (-3.6 to 5.7 %), not a clear difference

### Trains that run slower or faster than the program believes

- Job `compare-speeds-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 480.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.1 min, slow tenth 11.6 min, 942 beers, long trains 22 scale km per hour, slower than the best by 16.5 % (10.9 to 22.4 %)
- slower by up to 10 %: middle 7.4 min, slow tenth 28.1 min, 942 beers, long trains 24 scale km per hour, slower than the best by 94.3 % (66.7 to 126.6 %)
- faster by up to 10 %: middle 3.8 min, slow tenth 11.5 min, 942 beers, long trains 22 scale km per hour, slower than the best by 11.1 % (5.5 to 17.1 %)
- slower by up to 30 %: middle 10.9 min, slow tenth 35.9 min, 925 beers, long trains 21 scale km per hour, slower than the best by 159.4 % (118.7 to 207.7 %)
- faster by up to 30 %: middle 3.4 min, slow tenth 9.9 min, 942 beers, long trains 25 scale km per hour
- mixed by up to 30 %: middle 7.7 min, slow tenth 22.9 min, 925 beers, long trains 19 scale km per hour, slower than the best by 97.7 % (76.1 to 121.9 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 480.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 10.4 min, slow tenth 35.6 min, 1881 beers, long trains 22 scale km per hour
- 30 s: middle 12.0 min, slow tenth 38.4 min, 1881 beers, long trains 21 scale km per hour, slower than the best by 16.4 % (10.8 to 22.4 %)
- 45 s: middle 14.6 min, slow tenth 47.4 min, 1881 beers, long trains 20 scale km per hour, slower than the best by 39.9 % (31.6 to 48.7 %)

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-8`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 11 of at most 80, 6 in a row without gain (ends at 6).
- Best settings: **score 94.9** (95 % range 90.9 to 99.9), today = 100, lower is better. Beer times 99.9 (95.9 to 104.9), long trains run 378 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 0.0 (today 12), avtb 59.2 (today 1500), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 21.4 ms (today 19.8 ms).

### One, two or three beer trains in Phase 3

- Job `compare-trains-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 640.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 31.5 min, slow tenth 87.8 min, 2370 beers, long trains 23 scale km per hour, not delivered 149, slower than the best by 191.2 % (154.1 to 233.8 %)
- 2 beer trains: middle 8.8 min, slow tenth 33.8 min, 2517 beers, long trains 22 scale km per hour, not delivered 2, slower than the best by 13.6 % (5.5 to 22.4 %)
- 3 beer trains: middle 7.4 min, slow tenth 21.9 min, 2519 beers, long trains 19 scale km per hour

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 600 of at most 960.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.8 min, slow tenth 10.7 min, 16057 beers, long trains 22 scale km per hour, slower than the best by 1.9 % (0.3 to 3.6 %)
- no siding at C: middle 3.7 min, slow tenth 10.5 min, 16057 beers, long trains 22 scale km per hour, slower than the best by 1.8 % (0.2 to 3.4 %)
- short leg: middle 3.6 min, slow tenth 10.4 min, 16057 beers, long trains 20 scale km per hour
- no north siding: middle 5.4 min, slow tenth 13.2 min, 16021 beers, long trains 18 scale km per hour, not delivered 1, slower than the best by 61.9 % (56.5 to 67.4 %)
- no south siding: middle 4.3 min, slow tenth 11.6 min, 15973 beers, long trains 21 scale km per hour, not delivered 3, slower than the best by 24.4 % (20.8 to 28.1 %)

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-8`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 960.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 1.9 min, slow tenth 5.5 min, 1040 beers, long trains 20 scale km per hour, slower than the best by 2.0 % (0.7 to 3.3 %)
- rest 60 s: middle 1.9 min, slow tenth 5.5 min, 1040 beers, long trains 20 scale km per hour, slower than the best by 2.0 % (0.7 to 3.3 %)
- rest 120 s: middle 2.0 min, slow tenth 5.7 min, 1040 beers, long trains 17 scale km per hour, slower than the best by 3.5 % (1.7 to 5.4 %)
- rest 300 s: middle 1.7 min, slow tenth 5.5 min, 1040 beers, long trains 10 scale km per hour, slower than the best by 1.3 % (-0.3 to 2.9 %), not a clear difference
- rest 600 s: middle 1.7 min, slow tenth 5.5 min, 1040 beers, long trains 6 scale km per hour

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-8`, version `a16e6e53-1210`: finished (1280 runs), 1280 of 1280 runs.
- 1280 runs, 1465 simulated hours, 13770 orders.
- Faults: 120 x an order never arrives (only with a smaller search or older rules than today) (9.4 %), 69 x an order never arrives (5.4 %). Unsafe: **0**.

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-8`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 80, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-8`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 80, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-8`, version `ee499000-97e9`: finished (3600 runs), 3600 of 3600 runs.
- 3600 runs, 12793 simulated hours, 104518 orders.
- Faults: 187 x a long train never moves again (5.2 %), 4 x a beer never arrives (0.1 %), 2 x the run does not end within its time limit (0.1 %). Unsafe: **0**.

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-7`, version `rush`: finished (the most runs that were planned (112 per set-up and kind of order)), round 112 of at most 112.
- Fastest so far: **3 trains, 4 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 41.0 min, slow tenth 74.2 min, 2688 beers, long trains 24 scale km per hour, slower than the best by 104.1 % (98.8 to 109.6 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 40.6 min, slow tenth 74.0 min, 2683 beers, long trains 23 scale km per hour, not delivered 5, slower than the best by 102.6 % (97.1 to 108.2 %)
- 2 trains, 2 cars, lifts as designed: middle 31.2 min, slow tenth 55.7 min, 2688 beers, long trains 22 scale km per hour, slower than the best by 54.9 % (50.8 to 59.2 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 27.6 min, slow tenth 49.5 min, 2688 beers, long trains 22 scale km per hour, slower than the best by 37.1 % (33.3 to 41.0 %)
- 2 trains, 3 cars, lifts as designed: middle 30.1 min, slow tenth 52.5 min, 2688 beers, long trains 16 scale km per hour, slower than the best by 43.9 % (40.0 to 47.9 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 24.6 min, slow tenth 43.6 min, 2688 beers, long trains 18 scale km per hour, slower than the best by 17.2 % (14.1 to 20.4 %)
- 2 trains, 4 cars, lifts as designed: middle 29.9 min, slow tenth 51.8 min, 2688 beers, long trains 17 scale km per hour, slower than the best by 40.5 % (36.4 to 44.8 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.9 min, slow tenth 41.2 min, 2688 beers, long trains 19 scale km per hour, slower than the best by 10.7 % (7.4 to 14.0 %)
- 2 trains, 5 cars, lifts as designed: middle 29.7 min, slow tenth 50.6 min, 2688 beers, long trains 16 scale km per hour, slower than the best by 39.5 % (35.4 to 43.7 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.6 min, slow tenth 40.2 min, 2688 beers, long trains 17 scale km per hour, slower than the best by 9.6 % (6.6 to 12.6 %)
- 2 trains, 6 cars, lifts as designed: middle 30.9 min, slow tenth 52.7 min, 2688 beers, long trains 14 scale km per hour, slower than the best by 39.7 % (35.1 to 44.5 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 24.0 min, slow tenth 39.4 min, 2688 beers, long trains 14 scale km per hour, slower than the best by 1.9 % (-1.4 to 5.3 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 32.6 min, slow tenth 59.7 min, 2682 beers, long trains 20 scale km per hour, not delivered 6, slower than the best by 66.0 % (60.9 to 71.3 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 32.1 min, slow tenth 59.5 min, 2677 beers, long trains 19 scale km per hour, not delivered 11, slower than the best by 63.2 % (58.2 to 68.3 %)
- 3 trains, 2 cars, lifts as designed: middle 26.9 min, slow tenth 48.2 min, 2688 beers, long trains 17 scale km per hour, slower than the best by 33.5 % (29.5 to 37.7 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 23.0 min, slow tenth 40.8 min, 2688 beers, long trains 19 scale km per hour, slower than the best by 16.0 % (12.4 to 19.8 %)
- 3 trains, 3 cars, lifts as designed: middle 26.6 min, slow tenth 46.1 min, 2688 beers, long trains 15 scale km per hour, slower than the best by 26.4 % (21.9 to 31.1 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.1 min, slow tenth 37.5 min, 2688 beers, long trains 16 scale km per hour, slower than the best by 2.3 % (-1.1 to 5.8 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 28.4 min, slow tenth 48.1 min, 2688 beers, long trains 14 scale km per hour, slower than the best by 29.3 % (25.9 to 32.9 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.3 min, slow tenth 37.4 min, 2688 beers, long trains 15 scale km per hour
- 3 trains, 5 cars, lifts as designed: middle 28.8 min, slow tenth 49.8 min, 2688 beers, long trains 13 scale km per hour, slower than the best by 32.4 % (26.9 to 38.1 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 23.5 min, slow tenth 38.2 min, 2688 beers, long trains 15 scale km per hour, slower than the best by 1.3 % (-2.0 to 4.7 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 30.4 min, slow tenth 53.2 min, 2688 beers, long trains 11 scale km per hour, slower than the best by 39.3 % (33.3 to 45.4 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 23.9 min, slow tenth 39.3 min, 2688 beers, long trains 11 scale km per hour, slower than the best by 1.6 % (-2.2 to 5.6 %), not a clear difference

### Repeats old cases: same case, same version, same result

- Job `drift-7`, version `all`: finished (240 cases repeated), 240 of up to 240 cases.
- 240 of 240 old cases gave exactly the same result again.

### Phase 2: one or two beer trains

- Job `compare-phase2-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 560.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 21.4 min, slow tenth 73.5 min, 1869 beers, long trains 28 scale km per hour, not delivered 38, slower than the best by 104.7 % (66.1 to 152.3 %)
- 2 beer trains: middle 4.5 min, slow tenth 7.9 min, 1907 beers, long trains 18 scale km per hour

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-7`, version `ee499000-97e9`: finished (the most runs that were planned (140 per set-up and kind of order)), round 140 of at most 140.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.3 min, slow tenth 9.4 min, 6556 beers, long trains 22 scale km per hour, slower than the best by 1.0 % (-2.3 to 4.4 %), not a clear difference
- 1 beer train: middle 7.9 min, slow tenth 36.8 min, 6543 beers, long trains 22 scale km per hour, not delivered 13, slower than the best by 210.3 % (188.7 to 233.5 %)
- 3 beer trains: middle 2.7 min, slow tenth 8.9 min, 6556 beers, long trains 21 scale km per hour, slower than the best by 1.9 % (-2.9 to 6.9 %), not a clear difference
- no siding at C: middle 2.2 min, slow tenth 9.9 min, 6556 beers, long trains 22 scale km per hour, slower than the best by 0.9 % (-2.8 to 4.6 %), not a clear difference
- short leg: middle 2.1 min, slow tenth 9.7 min, 6556 beers, long trains 19 scale km per hour

### Trains that run slower or faster than the program believes

- Job `compare-speeds-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 420.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.1 min, slow tenth 10.8 min, 945 beers, long trains 22 scale km per hour, slower than the best by 21.0 % (14.5 to 27.9 %)
- slower by up to 10 %: middle 7.1 min, slow tenth 26.1 min, 945 beers, long trains 22 scale km per hour, slower than the best by 108.7 % (80.5 to 141.4 %)
- faster by up to 10 %: middle 3.9 min, slow tenth 10.2 min, 945 beers, long trains 23 scale km per hour, slower than the best by 12.9 % (6.9 to 19.1 %)
- slower by up to 30 %: middle 9.6 min, slow tenth 34.6 min, 943 beers, long trains 20 scale km per hour, not delivered 2, slower than the best by 178.3 % (135.2 to 229.3 %)
- faster by up to 30 %: middle 3.1 min, slow tenth 9.0 min, 945 beers, long trains 25 scale km per hour
- mixed by up to 30 %: middle 7.6 min, slow tenth 21.6 min, 945 beers, long trains 19 scale km per hour, slower than the best by 101.4 % (76.4 to 130.0 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 420.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 9.3 min, slow tenth 27.6 min, 1809 beers, long trains 22 scale km per hour
- 30 s: middle 11.0 min, slow tenth 32.8 min, 1809 beers, long trains 22 scale km per hour, slower than the best by 13.6 % (5.7 to 22.1 %)
- 45 s: middle 13.1 min, slow tenth 37.1 min, 1809 beers, long trains 21 scale km per hour, slower than the best by 35.8 % (25.5 to 47.0 %)

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 416 of at most 840.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.5 min, slow tenth 10.4 min, 11166 beers, long trains 22 scale km per hour, slower than the best by 0.7 % (-1.2 to 2.7 %), not a clear difference
- no siding at C: middle 3.6 min, slow tenth 10.4 min, 11166 beers, long trains 22 scale km per hour, slower than the best by 0.7 % (-1.3 to 2.8 %), not a clear difference
- short leg: middle 3.4 min, slow tenth 11.1 min, 11166 beers, long trains 20 scale km per hour
- no north siding: middle 5.4 min, slow tenth 13.6 min, 11165 beers, long trains 17 scale km per hour, slower than the best by 60.6 % (54.2 to 67.2 %)
- no south siding: middle 4.2 min, slow tenth 11.5 min, 11148 beers, long trains 21 scale km per hour, not delivered 3, slower than the best by 23.9 % (19.3 to 28.8 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 560.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 27.6 min, slow tenth 81.7 min, 2322 beers, long trains 22 scale km per hour, not delivered 143, slower than the best by 171.2 % (139.0 to 207.8 %)
- 2 beer trains: middle 8.4 min, slow tenth 30.6 min, 2465 beers, long trains 21 scale km per hour, slower than the best by 11.7 % (3.4 to 20.7 %)
- 3 beer trains: middle 7.2 min, slow tenth 20.1 min, 2465 beers, long trains 20 scale km per hour

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-7`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 72, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-7`, version `a16e6e53-1210`: finished (1280 runs), 1280 of 1280 runs.
- 1280 runs, 1455 simulated hours, 13891 orders.
- Faults: 1 x unsafe (0.1 %), 99 x an order never arrives (only with a smaller search or older rules than today) (7.7 %), 83 x an order never arrives (6.5 %). Unsafe: **1**.

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-7`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 840.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 1.9 min, slow tenth 5.2 min, 1036 beers, long trains 19 scale km per hour, slower than the best by 1.8 % (0.5 to 3.1 %)
- rest 60 s: middle 1.9 min, slow tenth 5.2 min, 1036 beers, long trains 19 scale km per hour, slower than the best by 1.8 % (0.5 to 3.1 %)
- rest 120 s: middle 2.0 min, slow tenth 5.3 min, 1036 beers, long trains 17 scale km per hour, slower than the best by 3.8 % (2.0 to 5.6 %)
- rest 300 s: middle 1.7 min, slow tenth 5.3 min, 1036 beers, long trains 10 scale km per hour, slower than the best by 0.5 % (-0.7 to 1.7 %), not a clear difference
- rest 600 s: middle 1.7 min, slow tenth 5.3 min, 1036 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-7`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 72, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-7`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 72, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-7`, version `ee499000-97e9`: finished (3600 runs), 3600 of 3600 runs.
- 3600 runs, 12816 simulated hours, 105166 orders.
- Faults: 193 x a long train never moves again (5.4 %), 10 x a beer never arrives (0.3 %). Unsafe: **0**.

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-6`, version `rush`: finished (the most runs that were planned (96 per set-up and kind of order)), round 96 of at most 96.
- Fastest so far: **3 trains, 4 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 41.7 min, slow tenth 74.6 min, 2304 beers, long trains 24 scale km per hour, slower than the best by 103.6 % (97.6 to 109.7 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 41.4 min, slow tenth 74.1 min, 2304 beers, long trains 24 scale km per hour, slower than the best by 102.0 % (96.0 to 108.1 %)
- 2 trains, 2 cars, lifts as designed: middle 31.9 min, slow tenth 56.5 min, 2304 beers, long trains 20 scale km per hour, slower than the best by 56.5 % (51.4 to 61.9 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 27.8 min, slow tenth 49.0 min, 2304 beers, long trains 21 scale km per hour, slower than the best by 36.0 % (31.6 to 40.6 %)
- 2 trains, 3 cars, lifts as designed: middle 30.0 min, slow tenth 52.5 min, 2304 beers, long trains 16 scale km per hour, slower than the best by 43.6 % (38.8 to 48.5 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 25.0 min, slow tenth 43.2 min, 2304 beers, long trains 19 scale km per hour, slower than the best by 17.3 % (13.1 to 21.6 %)
- 2 trains, 4 cars, lifts as designed: middle 30.0 min, slow tenth 51.0 min, 2304 beers, long trains 17 scale km per hour, slower than the best by 38.6 % (34.1 to 43.3 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 24.0 min, slow tenth 41.5 min, 2304 beers, long trains 19 scale km per hour, slower than the best by 10.4 % (6.8 to 14.1 %)
- 2 trains, 5 cars, lifts as designed: middle 29.6 min, slow tenth 51.0 min, 2304 beers, long trains 16 scale km per hour, slower than the best by 38.6 % (34.4 to 43.0 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 22.4 min, slow tenth 39.0 min, 2304 beers, long trains 17 scale km per hour, slower than the best by 6.5 % (3.2 to 9.9 %)
- 2 trains, 6 cars, lifts as designed: middle 30.4 min, slow tenth 52.6 min, 2304 beers, long trains 14 scale km per hour, slower than the best by 38.9 % (33.4 to 44.6 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 23.6 min, slow tenth 39.7 min, 2304 beers, long trains 14 scale km per hour, slower than the best by 3.4 % (-0.2 to 7.1 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 32.4 min, slow tenth 59.7 min, 2296 beers, long trains 19 scale km per hour, not delivered 8, slower than the best by 65.4 % (60.0 to 70.9 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 32.5 min, slow tenth 59.8 min, 2278 beers, long trains 19 scale km per hour, not delivered 26, slower than the best by 62.4 % (57.1 to 67.9 %)
- 3 trains, 2 cars, lifts as designed: middle 27.6 min, slow tenth 48.2 min, 2304 beers, long trains 17 scale km per hour, slower than the best by 34.0 % (29.0 to 39.3 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 23.7 min, slow tenth 41.5 min, 2304 beers, long trains 18 scale km per hour, slower than the best by 13.6 % (9.6 to 17.6 %)
- 3 trains, 3 cars, lifts as designed: middle 27.2 min, slow tenth 45.8 min, 2304 beers, long trains 14 scale km per hour, slower than the best by 26.9 % (21.8 to 32.1 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.2 min, slow tenth 37.1 min, 2304 beers, long trains 16 scale km per hour, slower than the best by 1.9 % (-2.3 to 6.2 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 27.9 min, slow tenth 47.2 min, 2304 beers, long trains 14 scale km per hour, slower than the best by 28.1 % (23.7 to 32.7 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.0 min, slow tenth 37.3 min, 2304 beers, long trains 15 scale km per hour
- 3 trains, 5 cars, lifts as designed: middle 27.9 min, slow tenth 49.5 min, 2304 beers, long trains 13 scale km per hour, slower than the best by 31.3 % (25.5 to 37.4 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 23.2 min, slow tenth 37.2 min, 2304 beers, long trains 15 scale km per hour, slower than the best by 0.6 % (-3.2 to 4.6 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 29.9 min, slow tenth 52.7 min, 2304 beers, long trains 11 scale km per hour, slower than the best by 37.9 % (32.5 to 43.5 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 22.3 min, slow tenth 38.8 min, 2304 beers, long trains 12 scale km per hour, slower than the best by 0.3 % (-3.8 to 4.6 %), not a clear difference

### Repeats old cases: same case, same version, same result

- Job `drift-6`, version `all`: finished (240 cases repeated), 240 of up to 240 cases.
- 240 of 240 old cases gave exactly the same result again.

### Phase 2: one or two beer trains

- Job `compare-phase2-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 480.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 18.1 min, slow tenth 64.0 min, 1810 beers, long trains 28 scale km per hour, not delivered 16, slower than the best by 105.7 % (69.3 to 149.8 %)
- 2 beer trains: middle 4.4 min, slow tenth 7.7 min, 1826 beers, long trains 18 scale km per hour

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-6`, version `ee499000-97e9`: finished (the most runs that were planned (120 per set-up and kind of order)), round 120 of at most 120.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.8 min, slow tenth 10.2 min, 5856 beers, long trains 22 scale km per hour, slower than the best by 5.4 % (-0.3 to 11.4 %), not a clear difference
- 1 beer train: middle 9.9 min, slow tenth 41.9 min, 5840 beers, long trains 23 scale km per hour, not delivered 14, slower than the best by 252.1 % (215.1 to 293.4 %)
- 3 beer trains: middle 2.9 min, slow tenth 9.1 min, 5856 beers, long trains 21 scale km per hour
- no siding at C: middle 2.8 min, slow tenth 10.1 min, 5856 beers, long trains 22 scale km per hour, slower than the best by 4.7 % (-1.5 to 11.2 %), not a clear difference
- short leg: middle 2.5 min, slow tenth 10.2 min, 5856 beers, long trains 19 scale km per hour, slower than the best by 3.2 % (-2.0 to 8.8 %), not a clear difference

### Trains that run slower or faster than the program believes

- Job `compare-speeds-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 360.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.3 min, slow tenth 10.7 min, 952 beers, long trains 22 scale km per hour, slower than the best by 22.0 % (14.9 to 29.5 %)
- slower by up to 10 %: middle 7.8 min, slow tenth 26.2 min, 952 beers, long trains 24 scale km per hour, slower than the best by 111.8 % (82.2 to 146.2 %)
- faster by up to 10 %: middle 4.1 min, slow tenth 9.8 min, 952 beers, long trains 23 scale km per hour, slower than the best by 13.3 % (7.3 to 19.6 %)
- slower by up to 30 %: middle 10.7 min, slow tenth 35.4 min, 952 beers, long trains 20 scale km per hour, slower than the best by 178.3 % (138.1 to 225.3 %)
- faster by up to 30 %: middle 3.3 min, slow tenth 8.3 min, 952 beers, long trains 24 scale km per hour
- mixed by up to 30 %: middle 7.5 min, slow tenth 21.4 min, 952 beers, long trains 20 scale km per hour, slower than the best by 108.1 % (85.5 to 133.4 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 360.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 13.3 min, slow tenth 40.8 min, 1948 beers, long trains 21 scale km per hour
- 30 s: middle 15.1 min, slow tenth 45.6 min, 1948 beers, long trains 21 scale km per hour, slower than the best by 15.1 % (9.4 to 21.1 %)
- 45 s: middle 18.6 min, slow tenth 50.4 min, 1946 beers, long trains 20 scale km per hour, not delivered 2, slower than the best by 37.5 % (27.9 to 47.8 %)

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 240 of at most 720.
- Fastest so far: **as drawn**. Unsafe runs: **0**.
- as drawn: middle 3.6 min, slow tenth 10.8 min, 6457 beers, long trains 22 scale km per hour
- no siding at C: middle 3.6 min, slow tenth 10.7 min, 6457 beers, long trains 22 scale km per hour, slower than the best by 0.3 % (-1.9 to 2.6 %), not a clear difference
- short leg: middle 3.4 min, slow tenth 10.9 min, 6457 beers, long trains 20 scale km per hour, slower than the best by 0.1 % (-2.4 to 2.7 %), not a clear difference
- no north siding: middle 5.4 min, slow tenth 13.4 min, 6455 beers, long trains 18 scale km per hour, not delivered 1, slower than the best by 60.9 % (52.2 to 70.0 %)
- no south siding: middle 4.3 min, slow tenth 11.8 min, 6437 beers, long trains 21 scale km per hour, not delivered 1, slower than the best by 18.5 % (13.5 to 23.6 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 480.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 26.5 min, slow tenth 83.8 min, 2431 beers, long trains 22 scale km per hour, not delivered 131, slower than the best by 161.4 % (127.7 to 200.2 %)
- 2 beer trains: middle 8.2 min, slow tenth 29.8 min, 2562 beers, long trains 21 scale km per hour, slower than the best by 10.2 % (2.2 to 18.7 %)
- 3 beer trains: middle 7.1 min, slow tenth 21.0 min, 2562 beers, long trains 19 scale km per hour

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-6`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 64, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-6`, version `a16e6e53-1210`: finished (1280 runs), 1280 of 1280 runs.
- 1280 runs, 1453 simulated hours, 13885 orders.
- Faults: 99 x an order never arrives (only with a smaller search or older rules than today) (7.7 %), 80 x an order never arrives (6.2 %). Unsafe: **0**.

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-6`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 720.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 2.0 min, slow tenth 5.8 min, 1080 beers, long trains 19 scale km per hour, slower than the best by 2.2 % (0.8 to 3.7 %)
- rest 60 s: middle 2.0 min, slow tenth 5.8 min, 1080 beers, long trains 19 scale km per hour, slower than the best by 2.2 % (0.8 to 3.7 %)
- rest 120 s: middle 2.1 min, slow tenth 5.8 min, 1080 beers, long trains 17 scale km per hour, slower than the best by 4.4 % (2.6 to 6.2 %)
- rest 300 s: middle 1.8 min, slow tenth 5.8 min, 1080 beers, long trains 10 scale km per hour, slower than the best by 1.5 % (0.1 to 3.0 %)
- rest 600 s: middle 1.7 min, slow tenth 5.8 min, 1080 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-6`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 64, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-6`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 64, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-6`, version `ee499000-97e9`: finished (3600 runs), 3600 of 3600 runs.
- 3600 runs, 12786 simulated hours, 104079 orders.
- Faults: 202 x a long train never moves again (5.6 %), 6 x a beer never arrives (0.2 %), 2 x the run does not end within its time limit (0.1 %). Unsafe: **0**.

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-5`, version `rush`: finished (the most runs that were planned (80 per set-up and kind of order)), round 80 of at most 80.
- Fastest so far: **3 trains, 6 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 40.8 min, slow tenth 74.0 min, 1920 beers, long trains 24 scale km per hour, slower than the best by 105.9 % (99.0 to 113.0 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 41.1 min, slow tenth 73.8 min, 1920 beers, long trains 24 scale km per hour, slower than the best by 104.2 % (97.1 to 111.5 %)
- 2 trains, 2 cars, lifts as designed: middle 31.4 min, slow tenth 56.4 min, 1920 beers, long trains 21 scale km per hour, slower than the best by 57.0 % (52.1 to 62.1 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 27.4 min, slow tenth 49.3 min, 1920 beers, long trains 22 scale km per hour, slower than the best by 37.1 % (32.7 to 41.7 %)
- 2 trains, 3 cars, lifts as designed: middle 30.4 min, slow tenth 52.3 min, 1920 beers, long trains 17 scale km per hour, slower than the best by 44.3 % (39.5 to 49.2 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 25.0 min, slow tenth 42.9 min, 1920 beers, long trains 18 scale km per hour, slower than the best by 17.4 % (13.1 to 21.9 %)
- 2 trains, 4 cars, lifts as designed: middle 28.9 min, slow tenth 50.6 min, 1920 beers, long trains 16 scale km per hour, slower than the best by 38.3 % (33.1 to 43.7 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.3 min, slow tenth 41.0 min, 1920 beers, long trains 18 scale km per hour, slower than the best by 11.0 % (7.1 to 14.9 %)
- 2 trains, 5 cars, lifts as designed: middle 29.2 min, slow tenth 51.3 min, 1920 beers, long trains 16 scale km per hour, slower than the best by 40.3 % (35.7 to 45.0 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.0 min, slow tenth 39.4 min, 1920 beers, long trains 17 scale km per hour, slower than the best by 7.7 % (3.8 to 11.6 %)
- 2 trains, 6 cars, lifts as designed: middle 30.6 min, slow tenth 53.1 min, 1920 beers, long trains 14 scale km per hour, slower than the best by 39.8 % (34.9 to 44.8 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 23.7 min, slow tenth 39.9 min, 1920 beers, long trains 14 scale km per hour, slower than the best by 3.1 % (-0.2 to 6.5 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 32.9 min, slow tenth 60.6 min, 1920 beers, long trains 20 scale km per hour, slower than the best by 68.0 % (61.4 to 75.0 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 32.4 min, slow tenth 59.2 min, 1920 beers, long trains 20 scale km per hour, slower than the best by 64.2 % (57.7 to 71.1 %)
- 3 trains, 2 cars, lifts as designed: middle 26.6 min, slow tenth 46.8 min, 1920 beers, long trains 16 scale km per hour, slower than the best by 31.4 % (26.6 to 36.3 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 22.7 min, slow tenth 40.4 min, 1920 beers, long trains 18 scale km per hour, slower than the best by 14.9 % (10.5 to 19.5 %)
- 3 trains, 3 cars, lifts as designed: middle 27.4 min, slow tenth 46.5 min, 1920 beers, long trains 15 scale km per hour, slower than the best by 28.8 % (24.1 to 33.6 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.2 min, slow tenth 37.8 min, 1920 beers, long trains 16 scale km per hour, slower than the best by 2.8 % (-1.0 to 6.8 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 28.1 min, slow tenth 49.5 min, 1920 beers, long trains 14 scale km per hour, slower than the best by 32.9 % (27.3 to 38.7 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 23.0 min, slow tenth 38.5 min, 1920 beers, long trains 15 scale km per hour, slower than the best by 3.0 % (-1.1 to 7.4 %), not a clear difference
- 3 trains, 5 cars, lifts as designed: middle 28.8 min, slow tenth 49.0 min, 1920 beers, long trains 12 scale km per hour, slower than the best by 30.7 % (24.8 to 36.8 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 22.4 min, slow tenth 36.8 min, 1920 beers, long trains 14 scale km per hour, slower than the best by 0.5 % (-3.7 to 4.9 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 31.0 min, slow tenth 53.3 min, 1920 beers, long trains 11 scale km per hour, slower than the best by 41.0 % (35.8 to 46.3 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 23.9 min, slow tenth 38.7 min, 1920 beers, long trains 12 scale km per hour

### Repeats old cases: same case, same version, same result

- Job `drift-5`, version `all`: finished (124 cases repeated), 124 of up to 240 cases.
- 124 of 124 old cases gave exactly the same result again.

### Phase 2: one or two beer trains

- Job `compare-phase2-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 400.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 22.2 min, slow tenth 70.4 min, 1884 beers, long trains 28 scale km per hour, not delivered 19, slower than the best by 113.7 % (75.2 to 160.7 %)
- 2 beer trains: middle 4.5 min, slow tenth 8.2 min, 1903 beers, long trains 18 scale km per hour

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-5`, version `ee499000-97e9`: finished (the most runs that were planned (100 per set-up and kind of order)), round 100 of at most 100.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.6 min, slow tenth 10.4 min, 4818 beers, long trains 22 scale km per hour, slower than the best by 2.2 % (-4.0 to 8.8 %), not a clear difference
- 1 beer train: middle 9.3 min, slow tenth 41.1 min, 4805 beers, long trains 23 scale km per hour, not delivered 13, slower than the best by 230.2 % (195.2 to 269.4 %)
- 3 beer trains: middle 2.9 min, slow tenth 9.2 min, 4818 beers, long trains 21 scale km per hour
- no siding at C: middle 2.6 min, slow tenth 10.1 min, 4818 beers, long trains 22 scale km per hour, slower than the best by 2.0 % (-4.6 to 8.9 %), not a clear difference
- short leg: middle 2.3 min, slow tenth 10.2 min, 4818 beers, long trains 19 scale km per hour, slower than the best by 1.1 % (-5.2 to 7.9 %), not a clear difference

### Trains that run slower or faster than the program believes

- Job `compare-speeds-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 300.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.8 min, slow tenth 11.3 min, 951 beers, long trains 22 scale km per hour, slower than the best by 26.5 % (19.3 to 34.2 %)
- slower by up to 10 %: middle 7.9 min, slow tenth 29.6 min, 951 beers, long trains 23 scale km per hour, slower than the best by 127.5 % (94.1 to 166.5 %)
- faster by up to 10 %: middle 3.9 min, slow tenth 10.3 min, 951 beers, long trains 23 scale km per hour, slower than the best by 14.7 % (8.7 to 21.0 %)
- slower by up to 30 %: middle 10.4 min, slow tenth 33.7 min, 949 beers, long trains 21 scale km per hour, not delivered 2, slower than the best by 178.0 % (139.0 to 223.3 %)
- faster by up to 30 %: middle 3.2 min, slow tenth 8.7 min, 951 beers, long trains 24 scale km per hour
- mixed by up to 30 %: middle 8.1 min, slow tenth 24.6 min, 951 beers, long trains 19 scale km per hour, slower than the best by 117.2 % (90.7 to 147.5 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 300.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 8.7 min, slow tenth 28.2 min, 1880 beers, long trains 21 scale km per hour
- 30 s: middle 10.8 min, slow tenth 33.6 min, 1880 beers, long trains 21 scale km per hour, slower than the best by 17.1 % (9.6 to 25.2 %)
- 45 s: middle 13.3 min, slow tenth 40.6 min, 1880 beers, long trains 19 scale km per hour, slower than the best by 39.7 % (31.7 to 48.3 %)

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 280 of at most 600.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.7 min, slow tenth 10.9 min, 7461 beers, long trains 22 scale km per hour, slower than the best by 2.7 % (0.2 to 5.3 %)
- no siding at C: middle 3.8 min, slow tenth 11.2 min, 7461 beers, long trains 22 scale km per hour, slower than the best by 0.3 % (-2.0 to 2.6 %), not a clear difference
- short leg: middle 3.5 min, slow tenth 11.4 min, 7461 beers, long trains 20 scale km per hour
- no north siding: middle 5.4 min, slow tenth 14.5 min, 7461 beers, long trains 18 scale km per hour, slower than the best by 61.5 % (53.6 to 69.7 %)
- no south siding: middle 4.4 min, slow tenth 11.8 min, 7448 beers, long trains 21 scale km per hour, not delivered 2, slower than the best by 22.6 % (17.4 to 28.0 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 400.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 31.6 min, slow tenth 86.6 min, 2364 beers, long trains 22 scale km per hour, not delivered 163, slower than the best by 178.6 % (142.7 to 219.8 %)
- 2 beer trains: middle 8.9 min, slow tenth 31.7 min, 2527 beers, long trains 21 scale km per hour, slower than the best by 17.3 % (8.7 to 26.6 %)
- 3 beer trains: middle 7.4 min, slow tenth 21.8 min, 2527 beers, long trains 19 scale km per hour

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-5`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 56, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-5`, version `a16e6e53-1210`: finished (1280 runs), 1280 of 1280 runs.
- 1280 runs, 1457 simulated hours, 13710 orders.
- Faults: 123 x an order never arrives (only with a smaller search or older rules than today) (9.6 %), 73 x an order never arrives (5.7 %). Unsafe: **0**.

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-5`, version `ee499000-97e9`: finished (more runs do not change the answer), round 40 of at most 600.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 2.0 min, slow tenth 5.5 min, 1062 beers, long trains 19 scale km per hour, slower than the best by 2.8 % (1.5 to 4.1 %)
- rest 60 s: middle 2.0 min, slow tenth 5.5 min, 1062 beers, long trains 19 scale km per hour, slower than the best by 2.8 % (1.5 to 4.1 %)
- rest 120 s: middle 2.1 min, slow tenth 5.5 min, 1062 beers, long trains 17 scale km per hour, slower than the best by 3.4 % (1.6 to 5.2 %)
- rest 300 s: middle 1.7 min, slow tenth 5.5 min, 1062 beers, long trains 10 scale km per hour, slower than the best by 1.0 % (-0.4 to 2.4 %), not a clear difference
- rest 600 s: middle 1.7 min, slow tenth 5.5 min, 1062 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-5`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 56, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-5`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 56, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-5`, version `ee499000-97e9`: finished (3000 runs), 3000 of 3000 runs.
- 3000 runs, 10646 simulated hours, 86334 orders.
- Faults: 176 x a long train never moves again (5.9 %), 5 x a beer never arrives (0.2 %), 1 x the program of the run stops with an error (0.0 %). Unsafe: **0**.

### Stress test of the planner now on the main branch, version a16e6e53

- Job `new-planner-a16e6e53`, version `a16e6e53-1210`: finished (320 runs), 320 of 320 runs.
- 320 runs, 358 simulated hours, 3437 orders.
- Faults: 26 x an order never arrives (8.1 %), 18 x an order never arrives (only with a smaller search or older rules than today) (5.6 %). Unsafe: **0**.

### Safety test of the new map ee499000 from GitHub, all phases

- Job `new-map-ee499000`, version `ee499000-97e9`: finished (200 runs), 200 of 200 runs.
- 200 runs, 722 simulated hours, 5860 orders.
- Faults: 14 x a long train never moves again (7.0 %). Unsafe: **0**.

### Repeats old cases: same case, same version, same result

- Job `drift-4`, version `all`: finished (240 cases repeated), 240 of up to 240 cases.
- 240 of 240 old cases gave exactly the same result again.

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-4`, version `2821fddc-97e9`: finished (the most runs that were planned (80 per set-up and kind of order)), round 80 of at most 80.
- Fastest so far: **no siding at C**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.8 min, slow tenth 10.1 min, 3852 beers, long trains 22 scale km per hour, slower than the best by 0.9 % (-3.3 to 5.3 %), not a clear difference
- 1 beer train: middle 9.7 min, slow tenth 44.1 min, 3852 beers, long trains 23 scale km per hour, slower than the best by 236.0 % (202.5 to 273.3 %)
- 3 beer trains: middle 3.0 min, slow tenth 9.9 min, 3852 beers, long trains 21 scale km per hour, slower than the best by 0.2 % (-6.0 to 6.9 %), not a clear difference
- no siding at C: middle 2.7 min, slow tenth 10.2 min, 3852 beers, long trains 22 scale km per hour
- short leg: middle 2.5 min, slow tenth 10.5 min, 3852 beers, long trains 19 scale km per hour, slower than the best by 0.9 % (-4.4 to 6.4 %), not a clear difference

### Phase 2: one or two beer trains

- Job `compare-phase2-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 320.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 23.1 min, slow tenth 67.9 min, 1874 beers, long trains 28 scale km per hour, not delivered 9, slower than the best by 78.2 % (53.4 to 107.1 %)
- 2 beer trains: middle 5.9 min, slow tenth 20.1 min, 1883 beers, long trains 21 scale km per hour

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-4`, version `rush`: finished (the most runs that were planned (64 per set-up and kind of order)), round 64 of at most 64.
- Fastest so far: **3 trains, 5 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 41.3 min, slow tenth 74.3 min, 1536 beers, long trains 23 scale km per hour, slower than the best by 102.4 % (95.3 to 109.8 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 41.3 min, slow tenth 74.3 min, 1536 beers, long trains 24 scale km per hour, slower than the best by 102.6 % (95.2 to 110.3 %)
- 2 trains, 2 cars, lifts as designed: middle 31.7 min, slow tenth 56.2 min, 1536 beers, long trains 21 scale km per hour, slower than the best by 56.4 % (51.5 to 61.3 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 27.9 min, slow tenth 49.0 min, 1536 beers, long trains 21 scale km per hour, slower than the best by 35.1 % (30.8 to 39.5 %)
- 2 trains, 3 cars, lifts as designed: middle 30.4 min, slow tenth 52.4 min, 1536 beers, long trains 17 scale km per hour, slower than the best by 42.2 % (37.6 to 46.9 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 25.0 min, slow tenth 42.8 min, 1536 beers, long trains 19 scale km per hour, slower than the best by 15.3 % (11.6 to 19.1 %)
- 2 trains, 4 cars, lifts as designed: middle 29.2 min, slow tenth 50.8 min, 1536 beers, long trains 17 scale km per hour, slower than the best by 38.2 % (33.0 to 43.6 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.6 min, slow tenth 41.2 min, 1536 beers, long trains 19 scale km per hour, slower than the best by 10.8 % (6.1 to 15.7 %)
- 2 trains, 5 cars, lifts as designed: middle 30.2 min, slow tenth 49.7 min, 1536 beers, long trains 14 scale km per hour, slower than the best by 37.0 % (31.4 to 42.8 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.3 min, slow tenth 39.0 min, 1536 beers, long trains 17 scale km per hour, slower than the best by 8.0 % (4.1 to 12.1 %)
- 2 trains, 6 cars, lifts as designed: middle 30.0 min, slow tenth 51.7 min, 1536 beers, long trains 14 scale km per hour, slower than the best by 36.9 % (31.3 to 42.6 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 24.2 min, slow tenth 39.6 min, 1536 beers, long trains 15 scale km per hour, slower than the best by 3.4 % (-0.7 to 7.8 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 33.5 min, slow tenth 60.1 min, 1536 beers, long trains 20 scale km per hour, slower than the best by 66.3 % (59.9 to 73.0 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 33.0 min, slow tenth 59.0 min, 1536 beers, long trains 21 scale km per hour, slower than the best by 65.3 % (58.5 to 72.3 %)
- 3 trains, 2 cars, lifts as designed: middle 27.0 min, slow tenth 47.4 min, 1536 beers, long trains 17 scale km per hour, slower than the best by 32.1 % (27.0 to 37.3 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 22.9 min, slow tenth 40.5 min, 1536 beers, long trains 18 scale km per hour, slower than the best by 12.9 % (8.2 to 17.8 %)
- 3 trains, 3 cars, lifts as designed: middle 26.2 min, slow tenth 46.2 min, 1536 beers, long trains 15 scale km per hour, slower than the best by 26.7 % (21.8 to 31.8 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.4 min, slow tenth 37.2 min, 1536 beers, long trains 17 scale km per hour, slower than the best by 1.2 % (-2.9 to 5.3 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 27.4 min, slow tenth 46.8 min, 1536 beers, long trains 14 scale km per hour, slower than the best by 25.3 % (19.1 to 31.8 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.4 min, slow tenth 38.1 min, 1536 beers, long trains 16 scale km per hour, slower than the best by 0.1 % (-4.6 to 5.1 %), not a clear difference
- 3 trains, 5 cars, lifts as designed: middle 28.1 min, slow tenth 49.8 min, 1536 beers, long trains 13 scale km per hour, slower than the best by 31.3 % (25.9 to 36.9 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 22.9 min, slow tenth 37.1 min, 1536 beers, long trains 14 scale km per hour
- 3 trains, 6 cars, lifts as designed: middle 30.2 min, slow tenth 52.9 min, 1536 beers, long trains 12 scale km per hour, slower than the best by 38.3 % (32.3 to 44.7 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 23.0 min, slow tenth 39.8 min, 1536 beers, long trains 13 scale km per hour, slower than the best by 0.1 % (-4.2 to 4.6 %), not a clear difference

### Trains that run slower or faster than the program believes

- Job `compare-speeds-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 240.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.7 min, slow tenth 11.0 min, 973 beers, long trains 22 scale km per hour, slower than the best by 19.4 % (11.5 to 27.8 %)
- slower by up to 10 %: middle 8.8 min, slow tenth 31.8 min, 948 beers, long trains 24 scale km per hour, slower than the best by 121.0 % (90.0 to 157.0 %)
- faster by up to 10 %: middle 4.2 min, slow tenth 10.1 min, 973 beers, long trains 23 scale km per hour, slower than the best by 10.2 % (4.3 to 16.4 %)
- slower by up to 30 %: middle 12.8 min, slow tenth 46.8 min, 966 beers, long trains 21 scale km per hour, not delivered 1, slower than the best by 208.7 % (163.3 to 261.9 %)
- faster by up to 30 %: middle 3.7 min, slow tenth 9.1 min, 973 beers, long trains 25 scale km per hour
- mixed by up to 30 %: middle 8.7 min, slow tenth 25.7 min, 973 beers, long trains 20 scale km per hour, slower than the best by 109.0 % (84.4 to 136.8 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 240.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 10.7 min, slow tenth 37.4 min, 1869 beers, long trains 22 scale km per hour
- 30 s: middle 13.3 min, slow tenth 43.3 min, 1869 beers, long trains 21 scale km per hour, slower than the best by 18.1 % (12.2 to 24.4 %)
- 45 s: middle 14.7 min, slow tenth 50.8 min, 1869 beers, long trains 20 scale km per hour, slower than the best by 39.1 % (30.8 to 47.9 %)

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 472 of at most 480.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.7 min, slow tenth 11.0 min, 12681 beers, long trains 22 scale km per hour, slower than the best by 0.7 % (-1.1 to 2.5 %), not a clear difference
- no siding at C: middle 3.9 min, slow tenth 11.6 min, 12681 beers, long trains 22 scale km per hour, slower than the best by 2.2 % (0.2 to 4.2 %)
- short leg: middle 3.6 min, slow tenth 11.1 min, 12681 beers, long trains 20 scale km per hour
- no north siding: middle 5.3 min, slow tenth 13.8 min, 12681 beers, long trains 17 scale km per hour, slower than the best by 59.6 % (53.8 to 65.6 %)
- no south siding: middle 4.5 min, slow tenth 11.9 min, 12626 beers, long trains 21 scale km per hour, not delivered 4, slower than the best by 22.5 % (18.4 to 26.7 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 320.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 31.2 min, slow tenth 89.0 min, 2372 beers, long trains 23 scale km per hour, not delivered 237, slower than the best by 170.4 % (136.8 to 208.8 %)
- 2 beer trains: middle 9.1 min, slow tenth 38.6 min, 2609 beers, long trains 21 scale km per hour, slower than the best by 11.1 % (3.1 to 19.8 %)
- 3 beer trains: middle 7.9 min, slow tenth 24.9 min, 2609 beers, long trains 19 scale km per hour

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-4`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 48, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-4`, version `1c911a77-1210`: finished (1280 runs), 1280 of 1280 runs.
- 1280 runs, 1431 simulated hours, 13825 orders.
- Faults: 1 x unsafe (0.1 %), 111 x an order never arrives (only with a smaller search or older rules than today) (8.7 %), 52 x an order never arrives (4.1 %). Unsafe: **1**.

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-4`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 480.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 1.9 min, slow tenth 5.1 min, 1074 beers, long trains 19 scale km per hour, slower than the best by 2.5 % (1.1 to 3.9 %)
- rest 60 s: middle 1.9 min, slow tenth 5.1 min, 1074 beers, long trains 19 scale km per hour, slower than the best by 2.5 % (1.1 to 3.9 %)
- rest 120 s: middle 2.0 min, slow tenth 5.1 min, 1074 beers, long trains 17 scale km per hour, slower than the best by 3.5 % (2.0 to 5.0 %)
- rest 300 s: middle 1.7 min, slow tenth 5.0 min, 1074 beers, long trains 10 scale km per hour, slower than the best by 1.0 % (-0.4 to 2.5 %), not a clear difference
- rest 600 s: middle 1.7 min, slow tenth 5.1 min, 1074 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-4`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 48, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-4`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 48, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-4`, version `2821fddc-97e9`: finished (2400 runs), 2400 of 2400 runs.
- 2400 runs, 8528 simulated hours, 68991 orders.
- Faults: 4 x unsafe (0.2 %), 147 x a long train never moves again (6.1 %), 9 x a beer never arrives (0.4 %), 2 x the program of the run stops with an error (0.1 %). Unsafe: **4**.

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-3`, version `2821fddc-97e9`: finished (the most runs that were planned (60 per set-up and kind of order)), round 60 of at most 60.
- Fastest so far: **no siding at C**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 2.6 min, slow tenth 9.8 min, 2831 beers, long trains 22 scale km per hour, slower than the best by 2.4 % (-2.5 to 7.5 %), not a clear difference
- 1 beer train: middle 8.3 min, slow tenth 34.7 min, 2831 beers, long trains 23 scale km per hour, slower than the best by 209.7 % (178.3 to 244.6 %)
- 3 beer trains: middle 2.9 min, slow tenth 9.1 min, 2831 beers, long trains 21 scale km per hour, slower than the best by 3.3 % (-4.3 to 11.4 %), not a clear difference
- no siding at C: middle 2.6 min, slow tenth 9.4 min, 2831 beers, long trains 21 scale km per hour
- short leg: middle 2.4 min, slow tenth 9.7 min, 2831 beers, long trains 19 scale km per hour, slower than the best by 0.3 % (-5.3 to 6.2 %), not a clear difference

### Repeats old cases: same case, same version, same result

- Job `drift-3`, version `all`: finished (180 cases repeated), 180 of up to 180 cases.
- 180 of 180 old cases gave exactly the same result again.

### Phase 2: one or two beer trains

- Job `compare-phase2-3`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 240.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 25.1 min, slow tenth 74.9 min, 1928 beers, long trains 28 scale km per hour, not delivered 37, slower than the best by 75.1 % (50.1 to 104.1 %)
- 2 beer trains: middle 6.1 min, slow tenth 22.3 min, 1965 beers, long trains 20 scale km per hour

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-3`, version `rush`: finished (the most runs that were planned (48 per set-up and kind of order)), round 48 of at most 48.
- Fastest so far: **3 trains, 6 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 41.6 min, slow tenth 75.3 min, 1152 beers, long trains 23 scale km per hour, slower than the best by 108.0 % (99.9 to 116.4 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 41.6 min, slow tenth 74.9 min, 1152 beers, long trains 24 scale km per hour, slower than the best by 106.2 % (97.6 to 115.1 %)
- 2 trains, 2 cars, lifts as designed: middle 32.3 min, slow tenth 56.6 min, 1152 beers, long trains 21 scale km per hour, slower than the best by 58.6 % (52.5 to 64.9 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 28.7 min, slow tenth 49.7 min, 1152 beers, long trains 22 scale km per hour, slower than the best by 38.7 % (32.6 to 45.0 %)
- 2 trains, 3 cars, lifts as designed: middle 29.9 min, slow tenth 51.4 min, 1152 beers, long trains 18 scale km per hour, slower than the best by 43.0 % (37.7 to 48.5 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 24.9 min, slow tenth 42.8 min, 1152 beers, long trains 18 scale km per hour, slower than the best by 16.0 % (11.4 to 20.9 %)
- 2 trains, 4 cars, lifts as designed: middle 29.4 min, slow tenth 50.6 min, 1152 beers, long trains 17 scale km per hour, slower than the best by 40.2 % (33.8 to 46.9 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 23.9 min, slow tenth 41.5 min, 1152 beers, long trains 19 scale km per hour, slower than the best by 10.9 % (6.0 to 15.9 %)
- 2 trains, 5 cars, lifts as designed: middle 29.4 min, slow tenth 50.8 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 40.1 % (33.9 to 46.5 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.2 min, slow tenth 37.9 min, 1152 beers, long trains 18 scale km per hour, slower than the best by 6.6 % (2.9 to 10.5 %)
- 2 trains, 6 cars, lifts as designed: middle 29.9 min, slow tenth 52.2 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 42.3 % (36.5 to 48.4 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 23.0 min, slow tenth 39.0 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 4.1 % (-0.4 to 8.9 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 32.6 min, slow tenth 60.1 min, 1152 beers, long trains 20 scale km per hour, slower than the best by 68.7 % (60.2 to 77.8 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 32.5 min, slow tenth 59.9 min, 1152 beers, long trains 21 scale km per hour, slower than the best by 66.7 % (58.0 to 75.9 %)
- 3 trains, 2 cars, lifts as designed: middle 27.9 min, slow tenth 47.0 min, 1152 beers, long trains 17 scale km per hour, slower than the best by 35.1 % (28.2 to 42.3 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 23.8 min, slow tenth 41.2 min, 1152 beers, long trains 18 scale km per hour, slower than the best by 17.4 % (10.6 to 24.6 %)
- 3 trains, 3 cars, lifts as designed: middle 27.4 min, slow tenth 46.2 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 26.5 % (20.1 to 33.2 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 22.5 min, slow tenth 38.2 min, 1152 beers, long trains 16 scale km per hour, slower than the best by 4.3 % (-1.2 to 10.2 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 27.4 min, slow tenth 47.3 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 30.1 % (22.9 to 37.7 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.3 min, slow tenth 37.5 min, 1152 beers, long trains 17 scale km per hour, slower than the best by 2.7 % (-3.7 to 9.6 %), not a clear difference
- 3 trains, 5 cars, lifts as designed: middle 28.6 min, slow tenth 48.9 min, 1152 beers, long trains 13 scale km per hour, slower than the best by 31.1 % (24.7 to 37.7 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 23.9 min, slow tenth 36.9 min, 1152 beers, long trains 15 scale km per hour, slower than the best by 0.6 % (-4.0 to 5.3 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 30.6 min, slow tenth 52.0 min, 1152 beers, long trains 10 scale km per hour, slower than the best by 37.5 % (31.6 to 43.6 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 23.6 min, slow tenth 38.2 min, 1152 beers, long trains 11 scale km per hour

### Trains that run slower or faster than the program believes

- Job `compare-speeds-3`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 180.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.7 min, slow tenth 11.9 min, 967 beers, long trains 22 scale km per hour, slower than the best by 21.9 % (15.9 to 28.3 %)
- slower by up to 10 %: middle 8.7 min, slow tenth 29.7 min, 967 beers, long trains 24 scale km per hour, slower than the best by 109.9 % (82.4 to 141.5 %)
- faster by up to 10 %: middle 4.2 min, slow tenth 11.5 min, 967 beers, long trains 23 scale km per hour, slower than the best by 14.4 % (9.3 to 19.8 %)
- slower by up to 30 %: middle 12.0 min, slow tenth 37.9 min, 964 beers, long trains 21 scale km per hour, not delivered 3, slower than the best by 190.9 % (149.9 to 238.7 %)
- faster by up to 30 %: middle 3.6 min, slow tenth 9.7 min, 967 beers, long trains 24 scale km per hour
- mixed by up to 30 %: middle 8.9 min, slow tenth 24.9 min, 954 beers, long trains 19 scale km per hour, slower than the best by 111.4 % (86.6 to 139.5 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-3`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 180.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 9.9 min, slow tenth 38.0 min, 1915 beers, long trains 22 scale km per hour
- 30 s: middle 12.3 min, slow tenth 43.2 min, 1915 beers, long trains 21 scale km per hour, slower than the best by 17.0 % (9.4 to 25.1 %)
- 45 s: middle 14.9 min, slow tenth 50.9 min, 1915 beers, long trains 21 scale km per hour, slower than the best by 41.6 % (30.5 to 53.7 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-3`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 240.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 27.1 min, slow tenth 80.4 min, 2391 beers, long trains 22 scale km per hour, not delivered 131, slower than the best by 180.0 % (143.3 to 222.4 %)
- 2 beer trains: middle 7.8 min, slow tenth 28.1 min, 2522 beers, long trains 21 scale km per hour, slower than the best by 12.0 % (4.8 to 19.7 %)
- 3 beer trains: middle 6.6 min, slow tenth 18.8 min, 2522 beers, long trains 18 scale km per hour

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-3`, version `2821fddc-97e9`: finished (the most runs that were planned (360 per set-up and kind of order)), round 360 of at most 360.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 3.4 min, slow tenth 10.9 min, 9617 beers, long trains 22 scale km per hour, slower than the best by 1.5 % (-0.7 to 3.7 %), not a clear difference
- no siding at C: middle 3.7 min, slow tenth 10.9 min, 9617 beers, long trains 22 scale km per hour, slower than the best by 1.8 % (-0.4 to 4.0 %), not a clear difference
- short leg: middle 3.5 min, slow tenth 10.8 min, 9617 beers, long trains 20 scale km per hour
- no north siding: middle 5.4 min, slow tenth 12.7 min, 9612 beers, long trains 18 scale km per hour, slower than the best by 61.7 % (54.7 to 69.1 %)
- no south siding: middle 4.2 min, slow tenth 11.3 min, 9598 beers, long trains 21 scale km per hour, slower than the best by 22.4 % (18.0 to 27.1 %)

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-3`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 40, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-3`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 360.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 1.9 min, slow tenth 6.0 min, 1103 beers, long trains 19 scale km per hour, slower than the best by 2.3 % (1.3 to 3.4 %)
- rest 60 s: middle 1.9 min, slow tenth 6.0 min, 1103 beers, long trains 19 scale km per hour, slower than the best by 2.3 % (1.3 to 3.4 %)
- rest 120 s: middle 2.0 min, slow tenth 6.0 min, 1103 beers, long trains 17 scale km per hour, slower than the best by 3.2 % (1.8 to 4.5 %)
- rest 300 s: middle 1.8 min, slow tenth 5.9 min, 1103 beers, long trains 10 scale km per hour, slower than the best by 1.7 % (0.4 to 3.1 %)
- rest 600 s: middle 1.7 min, slow tenth 5.8 min, 1103 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-3`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 40, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-3`, version `1c911a77-1210`: finished (960 runs), 960 of 960 runs.
- 960 runs, 1073 simulated hours, 10413 orders.
- Faults: 74 x an order never arrives (only with a smaller search or older rules than today) (7.7 %), 41 x an order never arrives (4.3 %). Unsafe: **0**.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-3`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 40, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the map logic: random buttons in all phases

- Job `map-stress-3`, version `2821fddc-97e9`: finished (1800 runs), 1800 of 1800 runs.
- 1800 runs, 6378 simulated hours, 52533 orders.
- Faults: 5 x unsafe (0.3 %), 92 x a long train never moves again (5.1 %), 7 x a beer never arrives (0.4 %), 1 x the run does not end within its time limit (0.1 %). Unsafe: **5**.

### Repeats old cases: same case, same version, same result

- Job `drift-2`, version `all`: finished (120 cases repeated), 120 of up to 120 cases.
- 120 of 120 old cases gave exactly the same result again.

### A day at the office, over and over: quiet mornings, busy evenings

- Job `compare-week-2`, version `2821fddc-97e9`: finished (the most runs that were planned (40 per set-up and kind of order)), round 40 of at most 40.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 2 beer trains, stops 30 s: middle 3.1 min, slow tenth 10.3 min, 1997 beers, long trains 21 scale km per hour, slower than the best by 5.8 % (-3.0 to 15.4 %), not a clear difference
- 1 beer train: middle 12.2 min, slow tenth 44.0 min, 1997 beers, long trains 23 scale km per hour, slower than the best by 277.8 % (213.9 to 354.6 %)
- 3 beer trains: middle 2.9 min, slow tenth 9.1 min, 1997 beers, long trains 21 scale km per hour
- no siding at C: middle 2.9 min, slow tenth 10.3 min, 1997 beers, long trains 22 scale km per hour, slower than the best by 4.3 % (-4.2 to 13.7 %), not a clear difference
- short leg: middle 2.6 min, slow tenth 10.3 min, 1997 beers, long trains 20 scale km per hour, slower than the best by 3.8 % (-4.1 to 12.3 %), not a clear difference

### Phase 2: one or two beer trains

- Job `compare-phase2-2`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 160.
- Fastest so far: **2 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 23.8 min, slow tenth 77.0 min, 1878 beers, long trains 28 scale km per hour, not delivered 25, slower than the best by 79.3 % (54.3 to 108.4 %)
- 2 beer trains: middle 5.7 min, slow tenth 23.0 min, 1903 beers, long trains 21 scale km per hour

### 24 beers at once: trains with 1 to 6 beer cars

- Job `rush-24-2`, version `rush`: finished (the most runs that were planned (32 per set-up and kind of order)), round 32 of at most 32.
- Fastest so far: **3 trains, 4 cars, unloading takes all cans at once**. Unsafe runs: **0**.
- 2 trains, 1 car, lifts as designed: middle 42.1 min, slow tenth 75.7 min, 768 beers, long trains 23 scale km per hour, slower than the best by 106.8 % (94.4 to 120.0 %)
- 2 trains, 1 car, unloading takes all cans at once: middle 42.0 min, slow tenth 75.2 min, 768 beers, long trains 23 scale km per hour, slower than the best by 105.3 % (92.4 to 118.9 %)
- 2 trains, 2 cars, lifts as designed: middle 31.9 min, slow tenth 56.6 min, 768 beers, long trains 20 scale km per hour, slower than the best by 56.4 % (47.9 to 65.5 %)
- 2 trains, 2 cars, unloading takes all cans at once: middle 28.2 min, slow tenth 50.1 min, 768 beers, long trains 21 scale km per hour, slower than the best by 37.7 % (29.0 to 47.0 %)
- 2 trains, 3 cars, lifts as designed: middle 30.2 min, slow tenth 52.6 min, 768 beers, long trains 17 scale km per hour, slower than the best by 44.2 % (35.5 to 53.5 %)
- 2 trains, 3 cars, unloading takes all cans at once: middle 24.6 min, slow tenth 41.8 min, 768 beers, long trains 19 scale km per hour, slower than the best by 16.8 % (9.9 to 24.0 %)
- 2 trains, 4 cars, lifts as designed: middle 29.6 min, slow tenth 50.9 min, 768 beers, long trains 17 scale km per hour, slower than the best by 39.9 % (31.2 to 49.3 %)
- 2 trains, 4 cars, unloading takes all cans at once: middle 24.2 min, slow tenth 40.6 min, 768 beers, long trains 18 scale km per hour, slower than the best by 10.2 % (3.6 to 17.2 %)
- 2 trains, 5 cars, lifts as designed: middle 29.1 min, slow tenth 51.3 min, 768 beers, long trains 15 scale km per hour, slower than the best by 41.3 % (32.0 to 51.3 %)
- 2 trains, 5 cars, unloading takes all cans at once: middle 23.1 min, slow tenth 39.4 min, 768 beers, long trains 17 scale km per hour, slower than the best by 7.7 % (1.4 to 14.3 %)
- 2 trains, 6 cars, lifts as designed: middle 31.2 min, slow tenth 52.0 min, 768 beers, long trains 14 scale km per hour, slower than the best by 38.1 % (30.3 to 46.4 %)
- 2 trains, 6 cars, unloading takes all cans at once: middle 24.2 min, slow tenth 39.3 min, 768 beers, long trains 14 scale km per hour, slower than the best by 3.1 % (-2.7 to 9.2 %), not a clear difference
- 3 trains, 1 car, lifts as designed: middle 33.0 min, slow tenth 60.0 min, 753 beers, long trains 18 scale km per hour, not delivered 15, slower than the best by 62.6 % (52.9 to 72.9 %)
- 3 trains, 1 car, unloading takes all cans at once: middle 31.8 min, slow tenth 58.4 min, 761 beers, long trains 20 scale km per hour, not delivered 7, slower than the best by 58.9 % (49.7 to 68.7 %)
- 3 trains, 2 cars, lifts as designed: middle 29.0 min, slow tenth 48.2 min, 768 beers, long trains 16 scale km per hour, slower than the best by 35.6 % (27.5 to 44.2 %)
- 3 trains, 2 cars, unloading takes all cans at once: middle 22.8 min, slow tenth 39.7 min, 768 beers, long trains 18 scale km per hour, slower than the best by 12.2 % (5.8 to 18.9 %)
- 3 trains, 3 cars, lifts as designed: middle 27.1 min, slow tenth 47.0 min, 768 beers, long trains 16 scale km per hour, slower than the best by 27.1 % (17.9 to 36.9 %)
- 3 trains, 3 cars, unloading takes all cans at once: middle 21.7 min, slow tenth 38.0 min, 768 beers, long trains 15 scale km per hour, slower than the best by 4.5 % (-4.1 to 13.8 %), not a clear difference
- 3 trains, 4 cars, lifts as designed: middle 28.1 min, slow tenth 47.0 min, 768 beers, long trains 14 scale km per hour, slower than the best by 26.3 % (18.8 to 34.3 %)
- 3 trains, 4 cars, unloading takes all cans at once: middle 22.6 min, slow tenth 36.2 min, 768 beers, long trains 17 scale km per hour
- 3 trains, 5 cars, lifts as designed: middle 27.7 min, slow tenth 50.5 min, 768 beers, long trains 14 scale km per hour, slower than the best by 34.3 % (24.3 to 45.2 %)
- 3 trains, 5 cars, unloading takes all cans at once: middle 22.9 min, slow tenth 36.5 min, 768 beers, long trains 14 scale km per hour, slower than the best by 0.4 % (-6.1 to 7.2 %), not a clear difference
- 3 trains, 6 cars, lifts as designed: middle 31.7 min, slow tenth 54.6 min, 768 beers, long trains 11 scale km per hour, slower than the best by 41.5 % (31.1 to 52.7 %)
- 3 trains, 6 cars, unloading takes all cans at once: middle 24.3 min, slow tenth 38.9 min, 768 beers, long trains 11 scale km per hour, slower than the best by 3.4 % (-2.6 to 9.7 %), not a clear difference

### Trains that run slower or faster than the program believes

- Job `compare-speeds-2`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 120.
- Fastest so far: **faster by up to 30 %**. Unsafe runs: **0**.
- as believed: middle 4.0 min, slow tenth 10.4 min, 913 beers, long trains 22 scale km per hour, slower than the best by 19.5 % (12.3 to 27.2 %)
- slower by up to 10 %: middle 6.8 min, slow tenth 22.4 min, 897 beers, long trains 24 scale km per hour, not delivered 1, slower than the best by 96.2 % (69.1 to 127.5 %)
- faster by up to 10 %: middle 3.5 min, slow tenth 9.2 min, 913 beers, long trains 23 scale km per hour, slower than the best by 9.8 % (3.3 to 16.7 %)
- slower by up to 30 %: middle 9.6 min, slow tenth 30.4 min, 913 beers, long trains 20 scale km per hour, slower than the best by 156.4 % (119.5 to 199.5 %)
- faster by up to 30 %: middle 2.9 min, slow tenth 8.0 min, 913 beers, long trains 24 scale km per hour
- mixed by up to 30 %: middle 7.2 min, slow tenth 19.0 min, 913 beers, long trains 19 scale km per hour, slower than the best by 95.1 % (72.7 to 120.5 %)

### Stops at the lifts of 20, 30 and 45 s

- Job `compare-stops-2`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 120.
- Fastest so far: **20 s**. Unsafe runs: **0**.
- 20 s: middle 10.4 min, slow tenth 32.9 min, 1858 beers, long trains 23 scale km per hour
- 30 s: middle 11.9 min, slow tenth 36.6 min, 1858 beers, long trains 21 scale km per hour, slower than the best by 15.9 % (10.5 to 21.7 %)
- 45 s: middle 14.3 min, slow tenth 43.0 min, 1858 beers, long trains 20 scale km per hour, slower than the best by 39.7 % (30.4 to 49.6 %)

### One, two or three beer trains in Phase 3

- Job `compare-trains-2`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 160.
- Fastest so far: **3 beer trains**. Unsafe runs: **0**.
- 1 beer train: middle 36.2 min, slow tenth 85.6 min, 2429 beers, long trains 23 scale km per hour, not delivered 193, slower than the best by 196.4 % (160.1 to 237.8 %)
- 2 beer trains: middle 8.8 min, slow tenth 37.4 min, 2622 beers, long trains 22 scale km per hour, slower than the best by 15.6 % (8.2 to 23.6 %)
- 3 beer trains: middle 8.0 min, slow tenth 22.2 min, 2622 beers, long trains 19 scale km per hour

### Better settings for the dispatcher, layout: short leg

- Job `tune-leg-2`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 8 of at most 32, 6 in a row without gain (ends at 6).
- Best settings: **score 96.9** (95 % range 94.6 to 99.2), today = 100, lower is better. Beer times 97.0 (94.6 to 99.4), long trains run 101 % of today's laps. Checked on 288 cases that were not used for the search.
- Changed: avsid 20.9 (today 12), depth 12.0 (today 11), det 122.0 (today 60), roam 0 (today 1), wberth 0.0481 (today 0.03). Computing time per plan 19.8 ms (today 18.1 ms).

### Layouts of Phase 3 that are still in question

- Job `compare-layouts-2`, version `2821fddc-97e9`: finished (the most runs that were planned (240 per set-up and kind of order)), round 240 of at most 240.
- Fastest so far: **short leg**. Unsafe runs: **0**.
- as drawn: middle 4.0 min, slow tenth 11.0 min, 6493 beers, long trains 22 scale km per hour, slower than the best by 1.2 % (-1.2 to 3.7 %), not a clear difference
- no siding at C: middle 3.9 min, slow tenth 11.3 min, 6493 beers, long trains 22 scale km per hour, slower than the best by 2.3 % (-0.4 to 5.1 %), not a clear difference
- short leg: middle 3.9 min, slow tenth 11.7 min, 6493 beers, long trains 20 scale km per hour
- no north siding: middle 5.6 min, slow tenth 14.3 min, 6493 beers, long trains 18 scale km per hour, slower than the best by 60.5 % (52.5 to 69.1 %)
- no south siding: middle 4.4 min, slow tenth 11.9 min, 6439 beers, long trains 21 scale km per hour, not delivered 2, slower than the best by 22.6 % (17.3 to 28.2 %)

### Phase 1, FREIGHT-01 against BEER-01: how long the freight train rests between two passes

- Job `compare-against-2`, version `2821fddc-97e9`: finished (more runs do not change the answer), round 40 of at most 240.
- Fastest so far: **rest 600 s**. Unsafe runs: **0**.
- rest 0 s: middle 2.0 min, slow tenth 5.5 min, 1053 beers, long trains 19 scale km per hour, slower than the best by 1.9 % (0.6 to 3.1 %)
- rest 60 s: middle 2.0 min, slow tenth 5.5 min, 1053 beers, long trains 19 scale km per hour, slower than the best by 1.9 % (0.6 to 3.1 %)
- rest 120 s: middle 2.1 min, slow tenth 5.8 min, 1053 beers, long trains 17 scale km per hour, slower than the best by 4.9 % (2.9 to 6.9 %)
- rest 300 s: middle 1.8 min, slow tenth 5.5 min, 1053 beers, long trains 10 scale km per hour, slower than the best by 0.9 % (-0.2 to 2.1 %), not a clear difference
- rest 600 s: middle 1.7 min, slow tenth 5.5 min, 1053 beers, long trains 6 scale km per hour

### Better settings for the dispatcher, layout: no siding at C

- Job `tune-noC-2`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 32, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

### Stress test of the real planner (Python): random orders, faults, nonsense reports, wrong speeds, all direction mixes

- Job `planner-stress-2`, version `1c911a77-1210`: finished (640 runs), 640 of 640 runs.
- 640 runs, 733 simulated hours, 7070 orders.
- Faults: 58 x an order never arrives (only with a smaller search or older rules than today) (9.1 %), 31 x an order never arrives (4.8 %). Unsafe: **0**.

### Better settings for the dispatcher, layout: as drawn

- Job `tune-drawn-2`, version `study-ef8c7cc7`: finished (no more gain in 6 tries in a row), try 6 of at most 32, 6 in a row without gain (ends at 6).
- No better settings found so far (6 tries): today's dispatcher stays the best.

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
- Better settings are a **proposal**. Compare them with today's on the map in all phases, then propose them in a pull request. Do not copy them into the live map without a review.
- Finished comparisons (compare-against-1, compare-layouts-1, compare-trains-1, rush-24-1, compare-stops-1, compare-speeds-1, compare-week-1, compare-phase2-1, compare-against-2, compare-layouts-2, compare-trains-2, rush-24-2, compare-stops-2, compare-speeds-2, compare-week-2, compare-phase2-2, compare-against-3, compare-layouts-3, compare-trains-3, rush-24-3, compare-stops-3, compare-speeds-3, compare-week-3, compare-phase2-3, compare-against-4, compare-layouts-4, compare-trains-4, rush-24-4, compare-stops-4, compare-speeds-4, compare-week-4, compare-phase2-4, compare-against-5, compare-layouts-5, compare-trains-5, rush-24-5, compare-stops-5, compare-speeds-5, compare-week-5, compare-phase2-5, compare-against-6, compare-layouts-6, compare-trains-6, rush-24-6, compare-stops-6, compare-speeds-6, compare-week-6, compare-phase2-6, compare-against-7, compare-layouts-7, compare-trains-7, rush-24-7, compare-stops-7, compare-speeds-7, compare-week-7, compare-phase2-7, compare-against-8, compare-layouts-8, compare-trains-8, compare-stops-8, compare-speeds-8, compare-week-8, compare-phase2-8) may go to the host as they are, with the word simulation.
- To ask for something: `requests.json`, see `README.md`.

## Still to come

- `training-continue-1`: Goes on from the best settings of the training study (waits for from-training.json: the training study has not said that it still improves)
- After that a new round begins by itself, with new seeds and longer runs.

## Versions

- Map: `ee499000`, in use since 2026-12-26 23:39 UTC.
- Planner: `a16e6e53`, the main branch. Main branch, commit e60094dd: planner version a16e6e53.
- Settings search: works on a copy of the map logic of 2026-12-25 (`study-ef8c7cc7`). A new map does not change it; a Ron has to rebuild it then.

## What changed

- 2026-12-27 02:02 UTC: Planner a16e6e53 from the main branch: 320 runs, 0 unsafe, 0 program errors. All later stress tests use it.
- 2026-12-27 00:59 UTC: The main branch has a new planner (version a16e6e53). It is stress tested first.
- 2026-12-26 23:39 UTC: New map ee499000 passed the safety test (200 runs, none unsafe). All later jobs use it. Jobs that were not finished start again with it; old results keep the version they belong to.
- 2026-12-26 23:29 UTC: A new map came to GitHub (version ee499000). It is tested first; until then the older map stays in use.
