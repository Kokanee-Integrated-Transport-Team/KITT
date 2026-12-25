# Beer never waits: result

2026-12-25. Page: `index.html` in this folder. Not published. Everything here is **simulated**, nothing was tried on real track.

- "No wait" = the beer train never stood for 3 s or more because of FREIGHT-01, PASS-01 or a missing plan.
- Times are minutes at real speed, from order to delivery: **middle / 90 % under / worst**.
- B: wellness room. D: Port of Vancouver. Loading: the fridge.

## Independent check, 2026-12-25 (these numbers replace the ones below where they differ)

Checked by a second helper with new test cases (seeds 20101 and up). Page: the corrected `index.html`.

| Phase 3, all 16 mixes | Beers | No wait (95 % range) | 60 s or less | Longest | Times | Laps per hour | Metres per hour | Two and two |
|---|---|---|---|---|---|---|---|---|
| **One order** | 502 | **98.4 %** (96.9 to 99.2) | 100 % | 55 s | 1.5 / 2.3 / 4.9 | 2.4 / 2.3 | 141 / 135 | 27 % |
| One order, no can waiting at D | 80 | 96 % (90 to 99) | 100 % | 38 s | 4.8 / 6.7 / 9.1 | 2.5 / 2.4 | 136 / 137 | 22 % |
| Two orders at once | 512 | 97.3 % | 100 % | 58 s | 1.5 / 2.3 / 5.5 | 2.2 / 2.3 | 138 / 137 | 30 % |
| **Four orders at once** | 512 | **85.4 %** (82 to 88) | 97 % | 182 s | 5.0 / 11.5 / 16.1 | 2.4 / 2.5 | 134 / 141 | 26 % |
| Six orders, 3 to 15 min apart | 252 | 96.4 % | 99 % | 80 s | 2.1 / 3.7 / 10.7 | 2.2 / 2.2 | 131 / 127 | 27 % |
| One order, first dispatcher | 125 | 58 % | 70 % | 368 s | 5.3 / 10.0 / 15.1 | 3.8 / 3.9 | 214 / 213 | 39 % |
| One order, live map | 109 | 17 % | 22 % | 1,265 s | 11.4 / 20.0 / 28.7 | 3.3 / 3.1 | 183 / 176 | 45 % |

- "No wait" counts only standing because of FREIGHT-01, PASS-01 or a missing plan. With four orders 53 % of the beers wait for any reason: no free beer train yet, the other beer train in the way, or a long train.
- The run without a can waiting at D is short. Before the fixes it was 95.3 % of 256 beers, longest 61 s.
- One order to any of the four places (build before the fixes, 192 beers): 95.8 % no wait, longest 32 s. Nelson alone 88 %.
- Phase 2 on new cases: 81 % clockwise, 58 % counter-clockwise, longest 167 s. Phase 1: 100 %.
- Two faults were found and fixed:
  1. The planner forgot the track under the tail of a long train that stands over several sections. Once this held a beer for 257 s. The same case now takes 30 s.
  2. With an order waiting and no beer train on the track, both long trains stood still for up to 25 min.
- Tried without gain, taken out again: long trains stay in their siding while beers are on order.
- 0 red signals passed, 0 touches, 0 deadlocks in the check runs. The page's own time loop was tested at speeds 1 to 40.
- Files: `check/`. The page before the check: `old/before-check/`.

## In short (first measurement, by the builder)

- **One beer on order: the goal is reached, without new track and without new parts.** 98 % of 256 beers had no wait. The longest wait was 23 s. The goal was 95 % and never more than 60 s.
- A single beer now typically takes 1.5 min. The live map needs 11.8, the first dispatcher 5.2.
- **An order every 10 min: also reached.** 97 % (dispatcher picks routes) and 99 % (fixed routes), longest wait 35 s.
- **Four orders at once: not reached.** 87 % had no wait, 97 % waited 60 s or less, the longest wait was 174 s.
- **The price: fewer laps.** FREIGHT-01 and PASS-01 run 2.3 and 2.4 laps per hour. With the first dispatcher it was 3.8 and 3.9.
- With new track the long trains run 5.5 laps per hour and single beers still do not wait.

## One order, Phase 3, all 16 mixes of directions

All rows use the same new test cases (seeds 9241 and up). Laps, distance: FREIGHT-01 / PASS-01, per hour.

| | Live map today | First dispatcher | **This version** | + detection blocks | + new track |
|---|---|---|---|---|---|
| Beers measured | 128 | 128 | 256 | 256 | 128 |
| **No wait** | 11 % | 61 % | **98 %** | 98 % | 98 % |
| 95 % range of that number | 7 to 18 % | 52 to 69 % | 96 to 99 % | 96 to 99 % | 94 to 100 % |
| No wait, to B / to D | 19 / 3 % | 81 / 41 % | 96 / 100 % | 97 / 100 % | 97 / 100 % |
| Wait of 60 s or less | 16 % | 79 % | 100 % | 100 % | 100 % |
| Longest wait | 1,401 s | 342 s | **23 s** | 17 s | 5 s |
| **Times, all** | 11.8 / 21.6 / 30.1 | 5.2 / 10.1 / 13.5 | **1.5 / 2.3 / 5.8** | 1.5 / 2.3 / 4.9 | 1.5 / 3.9 / 6.6 |
| Times to B | 6.6 / 14.6 / 16.8 | 3.1 / 4.8 / 5.8 | 2.1 / 2.3 / 5.8 | 2.1 / 2.3 / 4.9 | 2.3 / 4.2 / 6.6 |
| Times to D | 14.7 / 26.4 / 30.1 | 6.5 / 10.9 / 13.5 | 0.8 / 0.8 / 0.8 | 0.8 / 0.8 / 0.8 | 0.8 / 0.8 / 0.8 |
| **Laps per hour** | 3.2 / 3.2 | 3.8 / 3.9 | **2.3 / 2.4** | 2.3 / 2.4 | 5.5 / 5.5 |
| Metres per hour | 184 / 180 | 216 / 214 | 134 / 138 | 135 / 139 | 280 / 274 |
| Feet per hour | 604 / 591 | 709 / 702 | 440 / 453 | 443 / 456 | 919 / 899 |
| Two and two, share of time | 38 % | 38 % | 26 % | 28 % | 34 % |

- In the long run expect about **96 to 97 %** for this version, not 98 %. The way to B is closed 7 % of the time.
- Before the last setting I measured 512 beers with a start every 800 s instead of 900 s: 94.9 %. That was too close to the line, so I gave it more margin and measured again on new cases.

## Four orders at once

192 beers per column. Two beer trains.

| | Live map today | First dispatcher | **This version** | + detection blocks | + new track |
|---|---|---|---|---|---|
| **No wait** | 7 % | 53 % | **87 %** | 87 % | 81 % |
| No wait, counting only FREIGHT-01 and PASS-01 | 14 % | 53 % | 88 % | 89 % | 93 % |
| Wait of 60 s or less | 12 % | 71 % | 97 % | 99 % | 92 % |
| Longest wait | 1,922 s | 750 s | 174 s | 126 s | 132 s |
| **Times** | 23.3 / 41.3 / 70.8 | 10.6 / 19.8 / 28.9 | **5.1 / 11.2 / 14.0** | 4.4 / 10.9 / 14.2 | 5.2 / 11.8 / 19.4 |
| All four delivered after (middle) | 35.4 | 18.1 | 10.7 | 10.5 | 11.2 |
| Laps per hour | 3.0 / 3.1 | 3.5 / 3.7 | 2.5 / 2.2 | 2.6 / 2.3 | 5.1 / 5.0 |
| Metres per hour | 178 / 183 | 202 / 218 | 147 / 127 | 153 / 127 | 262 / 254 |
| Two and two, share of time | 38 % | 39 % | 27 % | 27 % | 41 % |

- Why it stays below 95 %: the beer train from D has to come back for the next can. It then meets a long train that was already on its lap.

## What is new in this version

1. **Relay of the long trains.** One runs a lap, the other rests in a north siding, then they change. A lap starts at most every 15 min. No new lap starts while a beer is on order, unless the train has stood for 25 min.
2. **A beer train leaves a lift either way round.** Locomotive first, or car first at 20 scale mph. It takes the side the long trains leave free.
3. **One loaded beer train waits at D**, the other waits empty at loading. A button on the page turns this off.
4. **The planner chooses the train for each order** and searches wider while an order is open.
5. **Long trains reserve track later**, only as far as they need to brake.

- Real speeds are kept: 30 scale mph at most, slower in bends, normal braking.

## Why some beers still wait

- A long train closes the wellness room for longer than the 45 s of loading. An order that comes in that moment has to wait.
- Measured with two trains and no chance: 57 s clockwise and 72 s counter-clockwise, for each pass.
- So waits to B depend only on the number of passes. No rule can get around this on the planned track at real speeds.

| What you choose | No wait | Laps per hour | Beers |
|---|---|---|---|
| This version | 98 % | 2.3 / 2.4 | 256 |
| No can waits at D (times 4.2 / 7.0 / 8.7) | 95 %, longest 106 s | 2.4 / 2.4 | 128 |
| Long trains never rest | 93 %, longest 50 s | 4.0 / 3.9 | 128 |

## The two proposals

Both are in the same page, under "Proposals, not decided". They are off. A red line at the top shows when one is on.

**More detection blocks**
- 3 more blocks: two cuts in the wellness room, one west of loading. 3 detectors, 3 rail cuts, 6 signal heads.
- They shorten the closed time for B from 57 to 45 s (clockwise) and from 72 to 66 s (counter-clockwise).
- With beers on order the gain is too small to see. **I would not build them for this.**
- Three cuts do as much for B as the six or 21 tried before.

**New track**
- Kitchen cut-off, kitchen siding, straight track at Arrival. About 27 m (89 ft) of track, 6 turnouts, 3 detectors, 6 signals, no hatch.
- Long trains no longer pass through the wellness room. The closed time for B is zero in the two-train test.
- It is the only way found to have full laps and no waiting together: more than twice the laps of this version.
- It also works without a can waiting at D: 99 % no wait, 5.0 / 5.3 / 6.7 min, 128 beers.
- Four orders at once are not better with it than without.

## Both dispatcher modes, an order every 10 min

72 beers per row. PASS-01 starts against the others.

| | No wait | Longest wait | Times | Laps per hour | Metres per hour | Two and two |
|---|---|---|---|---|---|---|
| First dispatcher, picks routes | 65 % | 409 s | 5.3 / 8.8 / 21.6 | 2.8 / 3.1 | 171 / 183 | 89 % |
| First dispatcher, fixed routes | 68 % | 213 s | 4.7 / 10.1 / 13.8 | 2.6 / 3.1 | 149 / 182 | 0 % |
| **This version, picks routes** | **97 %** | 3 s | 2.1 / 2.8 / 6.8 | 1.9 / 2.0 | 121 / 135 | 39 % |
| **This version, fixed routes** | **99 %** | 35 s | 2.1 / 2.4 / 6.2 | 2.0 / 1.8 | 121 / 133 | 52 % |
| Blocks, picks routes | 97 % | 3 s | 2.1 / 3.3 / 6.8 | 1.9 / 1.9 | 119 / 141 | 42 % |
| Blocks, fixed routes | 100 % | 0 s | 2.1 / 2.1 / 5.0 | 1.9 / 2.0 | 117 / 142 | 47 % |
| Track, picks routes | 99 % | 14 s | 2.1 / 2.1 / 6.3 | 4.9 / 5.0 | 247 / 246 | 37 % |
| Track, fixed routes | 94 % | 91 s | 2.1 / 5.3 / 6.9 | 4.5 / 4.3 | 244 / 246 | 37 % |

- **Two and two drops from 89 to 39 %.** Beer trains now turn round where they stand, so the dispatcher no longer sends one to Fort Langley to turn.

## One hour without orders

| | Laps per hour | Metres per hour | Way to B closed |
|---|---|---|---|
| Live map | 3.1 / 3.3 | 195 / 196 | 17 % of the time |
| First dispatcher | 3.6 / 3.6 | 222 / 220 | 15 % |
| This version | 2.0 / 2.0 | 122 / 122 | 7 % |
| + detection blocks | 2.0 / 2.0 | 122 / 122 | same trains, shorter window |
| + new track | 6.0 / 5.6 | 308 / 297 | 1 % |

- In this version all four trains stand still for up to 4 min between two laps.
- A long train stands up to 22 min with single orders and up to 31 min in the busiest cases.
- The two beer trains together run about 140 m (460 ft) per hour instead of about 270 m (890 ft).

## Phases 1 and 2

48 beers per row, an order every 7 min. This version does not change these phases, the numbers are the same as with the first dispatcher.

| | Live map | This version |
|---|---|---|
| Phase 1 clockwise | 2.1 / 2.4 / 4.2, no wait 100 % | 2.1 / 2.1 / 4.2, no wait 100 % |
| Phase 1 counter-clockwise | not possible | 3.9 / 5.4 / 5.4, no wait 100 % |
| Phase 2 clockwise | 4.2 / 8.9 / 10.4, no wait 56 % | 3.2 / 4.6 / 6.4, no wait 90 %, longest 118 s |
| Phase 2 counter-clockwise | not possible | 5.1 / 6.2 / 8.2, no wait 65 %, longest 167 s |

- **Phase 2 is still below the goal.** It uses the older step-by-step logic. I tried a resting freight train there. It brought nothing and is out again.

## Safety and faults

- All final runs: 0 red signals passed, 0 touches, 0 deadlocks, every beer delivered. About 2,100 runs and 4,500 beers.
- Faults on this version: speeds up to 30 % wrong, detections 20 s late, 20 % of detections missing, all three together, a long train stopped by hand. 288 beers, all delivered, 96 % no wait, worst delivery 12.5 min.
- Random presses on every control: 50 runs, 81 simulated hours, about 1,800 presses.
  - One fault, only with the new track: a turnout changed under a train in the first seconds of Phase 3. Fixed, 10 more runs clean.
  - Once PASS-01 stood 30 min while beers were ordered without a break.
- Planning time on this computer: 3 to 18 ms on average, longest 0.2 s. With new track 46 to 96 ms, longest 0.9 s.

## For you to decide

- **Laps or beer.** This version puts beer first. "Long trains never rest" gives 4 laps per hour and 93 %.
- **May a can wait on the train at D?** It gets warm, roughly 3 °C (5 °F) in 20 min by estimate, not measured. How a can gets back to the fridge is not designed.
- **May a beer train run car first, loaded?** Each locomotive must pass its reversing test first.
- **New track:** worth a price and a check on site if you want full laps and no waiting.

## Not done, not known

- Not in the KITT control program, and not merged into `map-dispatch`.
- Not measured on a phone.
- Orders to Creston, Nelson and C in Phase 3 were covered only by the random presses. The third beer train was not measured with the new rules.
- The new track was measured in Phase 3 only. Room sizes and map scale are assumptions. The space for it must be checked on site.

## Where things are

- `index.html`: the page. `python build.py` builds it from `base.html`, `core.js`, `page.js` and `patch_std.py`.
- `r_f1*`, `r_f4*`, `r_fm*`, `r_f0*`, `r_fp*`, `r_fr*`, `fz_*` (all `.jsonl`): results. `python final.py` prints the tables.
- `probe.js`, `pb.sh`: the test with two trains and no chance.
- `old/`: results of earlier settings. `notes.md`: every step.
- `shot_std.png`, `shot_blocks.png`, `shot_track.png`, `shot_phone.png`: pictures of the page.
