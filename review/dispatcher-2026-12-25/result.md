# Train dispatcher on the map page: result

2026-12-25. Page: `index.html` in this folder. Not published. `base.html` (the live page) is unchanged.

- Everything here is **simulated**. Nothing was tried on real track.
- Times are minutes at real speed, from order to delivery: **middle / 90 % under / worst**.
- "No wait" = the beer train never stood behind a long train, or for lack of a plan, for 3 s or more.
- Long trains: FREIGHT-01 and PASS-01. Loading: the fridge. B: wellness room. D: Port of Vancouver.

## In short

- A single beer now typically takes 3.9 min instead of 10.5. Four at once: 9.5 min instead of 22.4.
- The long trains also run about 20 to 25 % farther when one beer is on order.
- **"Beer never waits" is not reached.** 66 % of single beers have no wait (before 13 %). The goal is 95 %.
- No red signal passed, no touch, no deadlock, every beer delivered, in all runs of the final page.
- Interim results (78 beers, work still running) reach 95 % **without new track** for one order at a time: a beer train may leave loading either way round, and the search is wider. That is not in this page yet. See "What would help most".

## How it works

- It plans about 10 minutes ahead for all trains together, not block by block.
- It tries many orders of movements and keeps the best. A beer weighs far more than a lap.
- For each train it decides: when to leave, how fast, which passing place, which track in it, who goes first.
- It uses only what the layout could know: detectors, and the distance worked out from the speed.
- The safety layer decides last. A plan is used only when every train can finish its movements one after the other and no jam can follow.
- No good plan for 90 s: the old step-by-step logic takes over until there is one.

**Two modes, one switch**
- *Dispatcher picks routes*: it may change line, siding and path, and turn a beer train at the wye. The train's card says what was changed and why.
- *Fixed routes*: each train keeps its line and direction. The dispatcher plans times, meets and the track in a passing place. If the routes cannot work together, one sentence names the train, for example "PASS-01 on the Nelson Line leaves no way for BEER-02".

**Directions**
- Phases 1 and 2: all trains one way round, either way, with a button.
- Phase 3: the aim is two trains each way.
- The dispatcher never turns a long train by itself. That needs the two reversing districts, which exist only on paper.

## Before and after

Phase 3, all 16 mixes of directions, 2 beer trains, the same seeds on both pages, dispatcher picks routes, no turning.

| | Live page | New page |
|---|---|---|
| **One order** (128 beers) | 10.5 / 20.5 / 27.9 | **3.9 / 9.1 / 15.5** |
| to B (80) | 8.7 / 14.3 / 20.7 | 3.2 / 4.6 / 9.4 |
| to D (48) | 13.3 / 23.2 / 27.9 | 6.2 / 10.5 / 15.5 |
| no wait | 13 % | 66 % |
| wait of 60 s or less | 20 % | 81 % |
| longest wait | 20.3 min | 5.8 min |
| FREIGHT-01 / PASS-01, laps per hour | 3.3 / 3.1 | 4.2 / 4.1 |
| FREIGHT-01 / PASS-01, distance per hour | 173 / 167 m (568 / 548 ft) | 210 / 209 m (689 / 686 ft) |
| **Four orders at once** (192 beers) | 22.4 / 43.1 / 60.2 | **9.5 / 21.7 / 40.5** |
| all four delivered after (middle) | 33.8 min | 17.1 min |
| no wait | 10 % | 58 % |
| longest wait | 28.3 min | 20.4 min |
| not delivered | 4, in one deadlock | 0 |

- All four trains the same way round, one order (32 beers each):
  - clockwise 3.0 / 6.7 / 8.3, longest wait 140 s
  - counter-clockwise 4.1 / 5.8 / 7.0, longest wait 89 s

**Phases 1 and 2** (48 beers per row, an order every 7 min; Phase 1 to the wellness room, Phase 2 also to Creston and Nelson)

| | Live page | New page |
|---|---|---|
| Phase 1 clockwise | 2.1 / 2.1 / 3.5, no waits | 2.1 / 3.6 / 4.2, no waits |
| Phase 1 counter-clockwise | not possible | 4.0 / 5.4 / 5.4, no waits |
| Phase 2 clockwise | 4.5 / 9.0 / 10.3, no wait 52 % | 4.2 / 5.3 / 8.1, no wait 83 %, longest 95 s |
| Phase 2 counter-clockwise | not possible | 3.4 / 6.3 / 6.9, no wait 69 %, longest 167 s |

- **Phase 1 clockwise got slightly slower** at the slow end. No beer waited for the freight there, before or after.

## The two modes side by side

Phase 3, PASS-01 starts against the others. With orders: 24 runs and 144 beers per mode, an order every 10 min. Without orders: 8 runs per mode.

| | Dispatcher picks routes | Fixed routes |
|---|---|---|
| Beer times | 4.7 / 10.5 / 13.6 | **2.7 / 7.2 / 13.8** |
| No wait / 60 s or less / longest | 59 % / 70 % / 377 s | 73 % / 86 % / 337 s |
| At least one opposing train, with orders | 100 % of the time | 100 % |
| Two and two, with orders / without | 89 % / 100 % | 0 % / 0 % |
| Laps per hour, BEER-01 / BEER-02 / FREIGHT-01 / PASS-01 | 1.6 / 2.6 / 3.0 / 3.3 | 1.3 / 1.9 / 2.8 / 3.1 |
| Turns per hour | 0.8 | 0 |
| Route changes and notices per hour | 6.6 | 3.0 |
| Longest stand of a long train | 40 min | 28 min |

- Fixed routes was faster by 1.3 min per beer on average (standard error 0.2 min).
- The reason: running two and two costs beer time. Fixed routes keeps three trains one way and one the other.
- Two and two is the host's aim for Phase 3, so it stays. It has this price.

## What holds a beer now, and why

- Of all the time a beer train stands in the way of others: PASS-01 40 %, FREIGHT-01 30 %, the other beer train 27 %, no plan 2 %.
- It is mostly the long run. D: 19 of 48 beers waited more than 60 s. B: 5 of 80.
- Two long trains running against each other can pass only at the Port. The rest of the loop is single track for them.
- **Correction to earlier reports.** The builder and the tester read this as a limit of the track. The newer work shows most of it is not:
  - A beer train may leave loading only one way round today. It then often meets a long train head on, although the other way is free.
  - The search sometimes misses a better way that exists.
- When beers are ordered all the time, a long train can stand up to 40 min, because beer goes first.

## The third beer train

- **Not worth it now.** It is built in, but off. `?beer3=1` in the page address turns it on.
- One order: 3.2 / 8.7 / 12.4, against 3.5 / 7.8 / 13.8 with two (64 beers, same seeds).
- Four orders: 9.3 / 19.3 / 35.2, against 9.5 / 21.7 / 40.5. All four delivered after 15.2 min instead of 17.1.
- FREIGHT-01 and PASS-01 lose 18 % and 23 % of their distance with four orders.

## What would help most

**First, no track at all.** Interim numbers from `map-95-rules`, still running and not checked by a second person. One order, Phase 3, laps unchanged at about 4 per hour:

| | Beers | Times | No wait | Longest wait |
|---|---|---|---|---|
| This page, on their test cases | 96 | 5.2 / 9.8 / 16.6 | 60 % | 662 s |
| Beer leaves either way round, wider search | 95 | 5.2 / 7.2 / 14.1 | 89 % | 69 s |
| The same, idle beer train moves out of the way | 78 | 5.2 / 7.2 / 7.9 | 95 % | 39 s |

- Leaving either way means some runs start cars first. The lift design has to allow that.

**Then track.** Interim numbers from `map-95-track`, one order, 128 beers each, all on the same seeds. Without new track their copy of this page gives 65 % and 4.0 / 9.5 / 15.5:

| Change | No wait | Times |
|---|---|---|
| Cut-off, about 8.3 m (27 ft), so that long trains pass the wellness room without entering it | 77 % | 3.2 / 9.9 / 13.6 |
| Long siding beside the Nelson Line | 58 % | 3.8 / 6.9 / 9.1 |
| Second track through the wellness room | 64 % | 4.1 / 10.0 / 16.2 |
| Cut-off + long siding | 90 % | 3.2 / 6.1 / 7.2 |

- **The cut-off is the best single change.** With the long siding it also removes the worst cases.
- On new seeds cut-off + long siding gave 90 % again (192 beers), against 57 % without.
- The second track through the wellness room, suggested earlier, does not help.
- With four orders at once, track alone brought little so far (62 % against 55 %, small samples).
- **More detection blocks bring nothing measurable** (`map-95-blocks`).
- Prices are not in this document. The layout study covers them.

## How it was tested

- Final page, run again for this document: one order 128 runs, four orders 48, same way round 64, two modes 32 + 48, Phases 1 and 2 32.
- Faults: speeds up to 30 % wrong, detections 20 s late, 20 % of detections missing, all three together, a long train stopped by hand. 144 runs, 288 beers, all delivered, worst 26.6 min.
- Random presses on every control: 36 new runs, 76 simulated hours, 1,590 presses. Clean.
- In all of these: 0 red signals passed, 0 touches, 0 deadlocks, 0 undelivered.
- Planning time on this computer: 10 ms on average with one order, 17 ms with four. Longest single plan 285 ms, and up to about 0.5 s in the random presses.

## Not done, not known

- Not measured on a phone. Planning takes longer there.
- Loading at Creston was only covered by the random presses.
- Phases 1 and 2 use a simpler rule on the page, not the planner.
- Trains can turn only from clockwise to counter-clockwise on this map.
- The simulated safety layer uses exact train positions. The real one has only detectors, see `control-program.md`.
- Long trains run up to 30 scale mph through the wellness room and while a beer is on order. Check this on the real curves.

## For the host to decide

- Which mode is on at the start. Fixed routes is faster for beer. Dispatcher picks routes gives two and two.
- Whether a beer train may leave loading either way round. This is the change that matters most.

## Where the numbers are

- New page: `z_1`, `z_4`, `z_same`, `z_m` (no orders), `z_m2` (orders), `z_ph`, `z_r`, `z_fuzz`, `x_final_3` (third beer train), all `.jsonl`.
- Live page: `x_1b`, `x_4b`, `z_phb`. Tables: `python st2.py FILE`.
