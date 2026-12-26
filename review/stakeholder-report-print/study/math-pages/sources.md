# Where each equation comes from

Units in the code: 36.1 map units = 1 m of the model; 1 scale mph = 0.44704 / 87.1 = 0.00513 m/s of the model; times in s or ms. So 10 units = 0.28 m, 14 = 0.39 m, 13 = 0.36 m, 5 = 0.14 m, 4 = 0.11 m, 3 = 0.08 m, 2 = 0.06 m, 130 = 3.6 m.

Files:

- `map` = C:/Users/Matthew/Ron/out-2026-12-24/map-live/index.html
- `h` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/sim/h.js
- `space` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/model.py
- `front` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/front2.py
- `fin` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/fin.py
- `paired` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/paired.py
- `race` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/race.py
- `readme` = C:/Users/Matthew/Ron/out-2026-12-24/optimization/README.md
- `score` = C:/Users/Matthew/Ron/night-shift/score.py
- `jobs` = C:/Users/Matthew/Ron/night-shift/jobs.py
- `stress` = C:/Users/Matthew/Ron/night-shift/engine/stress_map.mjs
- `splan` = C:/Users/Matthew/Ron/night-shift/engine/stress_planner.py
- `eng` = C:/Users/Matthew/Ron/out-2026-12-24/layout-study/cost-lean/book/engine.py
- `totals` = C:/Users/Matthew/Ron/out-2026-12-24/layout-study/cost-lean/book/totals.csv
- `sec` = C:/Users/Matthew/Ron/out-2026-12-24/layout-study/cost-lean/book/price-of-a-second.csv
- `fit` = C:/Users/Matthew/Ron/out-2026-12-24/dispatcher-training/fit.mjs
- `cases` = C:/Users/Matthew/Ron/out-2026-12-24/dispatcher-training/cases.mjs
- `sets` = C:/Users/Matthew/Ron/out-2026-12-24/dispatcher-training/settings.md

| Eq. | Source (file: line) | Remark |
|---|---|---|
| 1 | `map`: 241 | The path starts with the section under the tail. |
| 2 | `map`: 243 |  |
| 3 | `map`: 387 | Checked: 13,680 time steps of a Phase 3 run, limit (3) and (4) exceeded in 2 (the cap changes inside the step). |
| 4 | `map`: 377 |  |
| 5 | `map`: 376 | Radius from points 0.14 m apart. |
| 6 | `map`: 386, `map`: 377 | Without a lift stop ahead only the first term. |
| 7 | `map`: 387, `map`: 374 |  |
| 8 | `map`: 380, `map`: 384 |  |
| 9 | `map`: 382 | The order of trains counts only for elements the train does not hold yet. Phases 1 and 2: line 383. |
| 10 | `map`: 454 | Phases 1 and 2: reserved for the train, or free. |
| 11 | `map`: 350, `map`: 351, `map`: 335 | Speeds used: 22 scale mph (freight), 25 (beer). A freight train already on the way of the beer runs on ahead. A train that has stood for 8 s with an order, or 180 s without, gets the next track first (firstRight). |
| 12 | `map`: 163 | Checked on 296 movements: mean difference to the program 0.4 %, largest 2.4 % (finer steps). |
| 13 | `map`: 165 | An element that is not clear at the end of a movement stays with the train until a later one. Checked against real runs: see below. |
| 14 | `map`: 188 |  |
| 15 | `map`: 189 |  |
| 16 | `map`: 189 |  |
| 17 | `map`: 189, `map`: 185 | Checked: 2,533 movements worked out again, ready time and time free: mean difference 0.09 s, largest 2.9 s. The program keeps its time tables for head positions rounded to 0.03 m, and α grows small differences. |
| 18 | `map`: 193, `map`: 172, `map`: 190, `map`: 190, `map`: 283, `map`: 300, `map`: 315 | Checked twice: recalculated from the parts the program counts (870 schedules, largest difference below 1e-11), and from the list of movements alone with (12) to (21) (730 schedules, mean score 250, mean difference 0.01, largest 0.44). |
| 19 | `map`: 172 |  |
| 20 | `map`: 303, `map`: 304, `map`: 305 |  |
| 21 | `map`: 316 | 60 m is 2,150 map units / 36.1 = 59.6 m. |
| 22 | `map`: 194, `map`: 283 |  |
| 23 | `map`: 195, `map`: 317 | S0: `N.f`, without what `leaf` adds. At most 3 B candidates get the full bound. Movements that lead to the same places, directions and ready times (within 4 s) count once. The simulator adds the stops already made to this test (fix:1); the live map does not have this correction yet. |
| 24 | `map`: 174, `map`: 195 | At most 4 direct ways. An element under a train at rest counts as free 15 s after that train is ready. Lap trains: cut off at 600 s. While movements are listed, the estimate of a train with a stop to make counts half. |
| 25 | `map`: 354, `map`: 320 |  |
| 26 | `map`: 312, `map`: 310 | Also there: 100,000 is added when the schedule does not reach the next stop of an order. Phases 1 and 2: the train with the shortest way. |
| 27 | `map`: 250, `map`: 253 |  |
| 28 | `map`: 252, `map`: 251 | Turning on the wye left out. |
| 29 | `map`: 257 | Checked: worked out again by plain reachability for three mixes of directions, the same set. Numbers of all 16 mixes: check/safe_all.mjs. |
| 30 | `map`: 293, `map`: 295, `map`: 296 | Elements between the stop and the next one must be free of trains at rest. |
| 31 | `h`: 13 | The page draws the starts of Phases 1 and 2 with a second generator: x = 16807 x mod (2^31 - 1). |
| 32 | `h`: 28, `map`: 361, `jobs`: 5, `jobs`: 103, `race`: 4 | Checked with seeds 1 to 3: in Phases 1 and 2 BEER-01 stands at loading, FREIGHT-01 and BEER-02 start at a place that differs from seed to seed. Phase 3 with 8 of the 16 mixes in the layout search, 16 in the comparisons of the night shift. |
| 33 | `h`: 39 | Ends of the ranges: 300 + 0..419, 700 + 0..899, 1,500 + 0..3,599 s. |
| 34 | `h`: 49, `h`: 46 |  |
| 35 | `h`: 43, `score`: 11 |  |
| 36 | `h`: 44, `score`: 11, `jobs`: 128 |  |
| 37 | `h`: 34, `readme`: 65 |  |
| 38 | `jobs`: 136, `jobs`: 138, `jobs`: 86, `fin`: 10 | Needs at least 4 pairs. |
| 39 | `jobs`: 141, `jobs`: 118, `jobs`: 152 |  |
| 40 | `eng`: 190, `eng`: 210 |  |
| 41 | `eng`: 11, `eng`: 210, `totals`: 9 | K = 53,527; low 35,417, high 84,252; to spend 50,317, of it known price 8,881, estimate 24,669, shelves and supports 16,768. Column "design of today". The low and high figures also vary quantities. |
| 42 | `sec`: 3 | 825 / 34.0 = 24.3. Price from the lean column, K in (41) from the column "design of today". Finished layout study, single orders, 45 s at each lift. |
| 43 | `space`: 41, `front`: 6 | Tolerances 0.10 and 0.2 min, as used in front2.py. Prices of the layout search: optimization/costs.json, not the later cost book of (41). |
| 44 | `score`: 15 |  |
| 45 | `score`: 26, `score`: 4 |  |
| 46 | `jobs`: 175, `jobs`: 196, `jobs`: 243, `jobs`: 255 | Step sizes: normal distribution, 0.18 of the range of a setting in round 1; 15 % of the changes are drawn from the whole range. Range by drawing the cases again 400 times. |
| 47 | `h`: 17, `h`: 36, `stress`: 35, `stress`: 16, `stress`: 30, `stress`: 33, `splan`: 71, `splan`: 27 | Control program: 1 h limit. |

## Other figures

- Speeds, accelerations and braking: `map`: 374 and 299. 30 scale mph = 154 mm/s, 20 = 103, 21 = 108. 2, 0.5, 0.25, 1, 0.7 scale mph per s = 10.3, 2.6, 1.3, 5.1, 3.6 mm/s².
- Train lengths: `map`: 221 and 223, vehicles plus 16 %. Printed by check/check.mjs; Phase 1 freight train: 1.16 × (2 × 0.213 + 6 × 0.235) = 2.13 m.
- Time step 0.34 s: `h`: 13.
- 57 settings: `sets`, first line; list in night-shift/engine/train/settings.json.
- Safe placings 5,048 to 5,460 of 5,460: check/safe_all.mjs (Phase 3, track as drawn).

## Left out of the pages

- Turning on the wye (in `S`: 0.06 × (time + 200), and 0.06 × 100 when not done); no run of the comparisons turns a train.
- BEER-01 backing up between A and B (Windermere Turn) and FREIGHT-01 running against it: `map`, functions haul and oppStop.
- The turn of the long trains to run laps: relay and berthOf, 900 s.
- The slower approach of a free train that would arrive too early (factor 0.45 to 1).
- The fallback after 90 s without a schedule for the oldest order (function control), the wider search when the oldest beer would come more than 15 s later than promised, and which movements are listed at all (detour up to 60 s; 9 or 7 of those that pass a place).
- A beer train leaves a lift the other way round only if the score gets better by more than 5.
- Regression: least squares with a ridge of 2, for layouts with few runs (`space`: 17) and for the first rounds of the tuning (`fit`: 18).
- Money: tax, shipping, labour, spares and contingency are not in the cost book. In layouts that move an unloading place, longer cables have no price.

## Checks

- `check/check.mjs` (score, safe set, train lengths), `check/check2.mjs` (motion, running time, starts), `check/safe_all.mjs`, and `check/check3.mjs 4` (second check: running time, occupancy times, waits and score of every schedule in three Phase 3 runs, own calculation). Run with tools/node/node.exe. They only read the simulator.
- Prediction against what the simulated trains then did (check3): time at which an element is freed, 591 cases predicted 15 s or more before: the prediction is 1.5 s early in the middle, 5 to 95 % range 14.7 s early to 0 s. Beer times of six orders: last prediction 1 to 10 s early.
- Build: `python build_math.py`, `python sources.py`.
