# Double track with handover: simulation stage

Written 04:30 UTC 29 December 2026 (21:30 28 December host time, UTC-7). Study for decisions D-825, D-826 and D-827 (4). Everything here is **simulated** with the layout study's dispatcher harness and the design stage's nearest model of the double track (`design.md` section 5). Nothing was tried on real track. Nothing was committed or posted; no hardware or serial port was touched.

Layouts compared, same names as `design.md`:

- **As drawn.**
- **Two short links:** as drawn plus the short link just outside hatch 2 (TB, 1.71 m (5 ft 7 in)) and the arrival link at the kitchen south-west (TS, 1.50 m (4 ft 11 in)).
- **Double track:** harness model `DT` (track B 11.58 m (38 ft) beside track A from K1 to TS, with TB standing for T2, B1 and X1; Creston, Nelson and west sidings out). Its seven differences from the proposal are listed in `design.md` section 5.2 and repeated in section 6 below.
- **Controls:** as drawn and two short links, each without the west siding (WB), because the double track has none.
- **Single-track version of page 109:** not run. The design stage did not build it, and page 109's sources say its south end is not designed.

## 1. Result

### 1.1 Summary (dispatcher page of the design stage, two beer trains)

Unsafe = runs with a red signal passed, trains touching, two trains with the same track reserved, a train on track that is out of the layout, or an exception. Stuck = orders not delivered within 60 min, or all trains stopped for good. Beer delivery time = order given to can delivered, in seconds. Ranges are 99 % (section 3.4). Differences are paired over the same jobs; a range that includes 0 means no measurable difference.

| | As drawn | Two short links | Double track |
|---|---|---|---|
| **Phase 2** (A to B; 720 jobs per layout) | | | |
| Unsafe / stuck | 0 / 0 | 0 / 0 | 0 / 0 |
| Beer delivery time, mean | 186.3 s (181.6 to 190.9) | 175.6 s (170.6 to 180.4) | 180.0 s (174.4 to 185.6) |
| Middle | 191.0 s (191.0 to 191.0) | 183.5 s (129.0 to 191.0) | 188.0 s (129.0 to 191.0) |
| Slow tenth | 253 s (253 to 253) | 239 s (224 to 251) | 252 s (241 to 268) |
| Mean against as drawn | | −10.7 s (−14.6 to −7.1) | −6.3 s (−10.9 to −1.7) |
| Mean against two short links | | | +4.4 s (+0.9 to +8.0) |
| FREIGHT-01 full laps per hour | 6.00 (5.82 to 6.18) | 0.12 (0.05 to 0.19) | 0.14 (0.07 to 0.22) |
| FREIGHT-01 laps along the kitchen south side per hour | 8.57 (8.34 to 8.79) | 9.50 (9.28 to 9.71) | 10.81 (10.59 to 11.04) |
| FREIGHT-01 stops of 3 s or more per hour; share of time standing | 4.3; 6 % | 7.1; 5 % | 3.6; 5 % |
| Long train backed up | 0 | 0 | 0 |
| Passes on the double track per hour | no double track | no double track | 0 |
| **Phase 3** (A to B or A to E; 576 jobs per layout) | | | |
| Unsafe / stuck | 0 / 0 | 0 / 0 | 0 / 0 |
| Beer delivery time, mean | 325.4 s (305.5 to 347.7) | 273.0 s (259.4 to 287.4) | 262.6 s (250.3 to 276.7) |
| Middle | 309.0 s (245.0 to 329.0) | 309.0 s (191.0 to 317.0) | 292.5 s (194.5 to 309.0) |
| Slow tenth | 615 s (587 to 656) | 463 s (436 to 481) | 413 s (395 to 439) |
| Mean against as drawn | | −52.4 s (−67.4 to −38.5) | −62.8 s (−78.0 to −48.7) |
| Mean against two short links | | | −10.3 s (−18.4 to −2.3) |
| Full laps per hour, FREIGHT-01 / PASS-01 | 3.43 / 3.34 | 0.00 / 0.00 | 0.00 / 0.00 |
| Laps along the kitchen south side per hour, FREIGHT-01 / PASS-01 | 3.34 / 3.20 | 2.98 / 3.00 | 4.41 / 4.24 |
| Stops of 3 s or more per hour, FREIGHT-01 / PASS-01 | 4.3 / 4.5 | 4.0 / 3.8 | 3.7 / 3.6 |
| Share of time standing, FREIGHT-01 / PASS-01 | 24 % / 24 % | 12 % / 12 % | 10 % / 10 % |
| Long train backed up | 0 | 0 | 0 |
| Passes on the double track per hour | no double track | no double track | 1.04 (0.88 to 1.21), in 34 % of runs |

### 1.2 What the numbers say

- **No unsafe run and no stuck order** in any of the 9,540 runs of this stage (sections 2 and 4), on either dispatcher page, with two or three beer trains.
- **Phase 2:** both new layouts are faster than as drawn by 6 to 11 s on the mean. The two short links are faster than the double track by 4.4 s (0.9 to 8.0).
- **Phase 3, dispatcher page of the design stage:** the double track is 62.8 s faster than as drawn on the mean and 10.3 s (2.3 to 18.4) faster than the two short links. The slow tenth falls from 615 s to 413 s. The gain is mostly on beers to E: −111.2 s (−137.7 to −84.7) against as drawn and −21.0 s (−36.6 to −6.4) against the two short links. Beers to B: −14.3 s (−22.4 to −7.1) against as drawn, +0.3 s (−5.4 to +5.7) against the two short links.
- **Phase 3, layout study's final dispatcher** (one long train rests while the other runs; beer trains may reverse where they stand): all three layouts are within a few seconds and **no difference is measurable** (section 4.2). On this page one loaded beer train waits at E before the order (page setting pre 2; the design-stage page has no such setting). 92 of 96 orders to E in the double track rows were served in 46 s, the unloading stop alone; mean to E 47.7 s, to B 134.5 s (as drawn 90 of 96, two short links 91 of 96 at 46 s; `results/sim_final.jsonl`). For orders to E this page therefore cannot show a difference between layouts. Which dispatcher the built railway will use decides whether the double track saves beer delivery time in Phase 3. That choice is not set by any source read here.
- **Full laps through the wellness room fall to about 0** with both the two short links and the double track. The harness's planner sends the long trains over the short link outside hatch 2 (TB, standing for T2 and B1 in the double track model), past the wellness room. The layout study reported the same for TB (result.md, Phase 2 table: 0.1 full laps). Whether long trains must go through the wellness room is an open question in the layout study (result.md line 220); it is a host decision.
- **The long trains run further with the double track:** 247 m (810 ft) and 241 m (791 ft) per hour against 213 m (699 ft) and 208 m (682 ft) as drawn in Phase 3, and they stand for 10 % of the time instead of 24 %.
- **Passes on the double track** are mostly trains meeting in opposite directions (0.76 per hour) and beer trains passing a standing long train (0.23 per hour). No beer train overtook a moving long train: in the model all trains run at the same speed. In Phase 2 every train runs the same way, so there were no passes.
- **The west siding:** taking it out changes nothing measurable in either layout (section 2.3), so the double track's result is not caused by losing the west siding.
- **Three beer trains** (Phase 3, design-stage page): same order of layouts; the double track is 77.1 s faster than as drawn and 19.3 s (4.6 to 34.6) faster than the two short links (section 4.3).

## 2. Results in full, dispatcher page of the design stage

Page `base_today.html` (md5 7c586584). Results `results/sim.jsonl` (rounds r1 to r4, 6,480 runs), summary `results/summary_today.json` and `results/summary_today.txt`, extras `results/extra_today.json`.

### 2.1 Phase 2: loading at A, unloading at B

720 jobs per layout: 360 seeds, each clockwise and counter-clockwise. Trains: BEER-01, BEER-02, FREIGHT-01 (no PASS-01 in Phase 2).

| Layout | Unsafe | Stuck | Mean | Middle | Slow tenth | Mean against as drawn | Mean against two short links | Beers held behind a long train |
|---|---|---|---|---|---|---|---|---|
| As drawn | 0 | 0 | 186.3 s (181.6 to 190.9) | 191.0 (191.0 to 191.0) | 253 (253 to 253) | | +10.7 s (+7.1 to +14.6) | 42 %, mean 19 s |
| Two short links | 0 | 0 | 175.6 s (170.6 to 180.4) | 183.5 (129.0 to 191.0) | 239 (224 to 251) | −10.7 s (−14.6 to −7.1) | | 14 %, mean 7 s |
| Double track | 0 | 0 | 180.0 s (174.4 to 185.6) | 188.0 (129.0 to 191.0) | 252 (241 to 268) | −6.3 s (−10.9 to −1.7) | +4.4 s (+0.9 to +8.0) | 16 %, mean 6 s |
| As drawn, no west siding | 0 | 0 | 187.3 s (182.5 to 192.1) | 191.0 (191.0 to 191.0) | 253 (253 to 257) | +1.0 s (−0.2 to +2.4) | +11.7 s (+7.9 to +15.7) | 42 %, mean 19 s |
| Two short links, no west siding | 0 | 0 | 175.1 s (170.2 to 180.0) | 183.5 (129.0 to 191.0) | 233 (224 to 250) | −11.2 s (−15.0 to −7.2) | −0.5 s (−2.9 to +2.2) | 14 %, mean 7 s |

Middle and slow tenth differences (paired, 99 % range):

| Layout | Middle against as drawn | Slow tenth against as drawn | Middle against two short links | Slow tenth against two short links |
|---|---|---|---|---|
| Two short links | −7.5 s (−62.0 to 0.0) | −14 s (−29 to −2) | | |
| Double track | −3.0 s (−62.0 to 0.0) | −1 s (−12 to +15) | +4.5 s (−0.5 to +19.5) | +13 s (−3 to +37) |

The beer delivery times bunch at a few values (129, 160, 191 s and so on: loading and unloading stops and fixed train runs), so the middle jumps between them and its range is wide. The mean is the measure to compare.

FREIGHT-01, Phase 2:

| Layout | Full laps per hour | Laps along the kitchen south side per hour | Metres per hour | Stops of 3 s or more per hour | Share of time standing | Changes of running direction |
|---|---|---|---|---|---|---|
| As drawn | 6.00 (5.82 to 6.18) | 8.57 (8.34 to 8.79) | 247 m (810 ft) (245 to 250 m) | 4.3 (3.9 to 4.8) | 6 % (5.3 to 6.7 %) | 0 |
| Two short links | 0.12 (0.05 to 0.19) | 9.50 (9.28 to 9.71) | 244 m (801 ft) (241 to 246 m) | 7.1 (6.6 to 7.6) | 5 % (4.5 to 5.5 %) | 0 |
| Double track | 0.14 (0.07 to 0.22) | 10.81 (10.59 to 11.04) | 259 m (850 ft) (256 to 261 m) | 3.6 (3.3 to 4.0) | 5 % (4.1 to 5.4 %) | 0 |

Passes on the double track, Phase 2: 0. All trains run the same way at the same speed. Track B is used: BEER-02 had its middle on track B for 27.6 % of the simulated time and FREIGHT-01 for 10.1 %; every run had a train on track B (`results/extra_today.json`). The idle beer train often runs round on track B while FREIGHT-01 runs on track A.

### 2.2 Phase 3: loading at A, unloading at B and E

576 jobs per layout: 18 seeds, 16 direction mixes of BEER-01, BEER-02, FREIGHT-01 and PASS-01, order to B or to E.

| Layout | Unsafe | Stuck | Mean | Middle | Slow tenth | Mean against as drawn | Mean against two short links | Beers held behind a long train |
|---|---|---|---|---|---|---|---|---|
| As drawn | 0 | 0 | 325.4 s (305.5 to 347.7) | 309.0 (245.0 to 329.0) | 615 (587 to 656) | | | 43 %, mean 50 s |
| Two short links | 0 | 0 | 273.0 s (259.4 to 287.4) | 309.0 (191.0 to 317.0) | 463 (436 to 481) | −52.4 s (−67.4 to −38.5) | | 29 %, mean 21 s |
| Double track | 0 | 0 | 262.6 s (250.3 to 276.7) | 292.5 (194.5 to 309.0) | 413 (395 to 439) | −62.8 s (−78.0 to −48.7) | −10.3 s (−18.4 to −2.3) | 25 %, mean 15 s |
| As drawn, no west siding | 0 | 0 | 326.1 s (305.0 to 350.2) | 309.0 (230.0 to 328.0) | 615 (577 to 670) | +0.7 s (−18.7 to +20.2) | | 41 %, mean 51 s |
| Two short links, no west siding | 0 | 0 | 273.4 s (259.3 to 288.1) | 309.0 (197.5 to 309.0) | 444 (418 to 469) | −52.0 s (−67.9 to −37.3) | +0.4 s (−8.0 to +9.3) | 31 %, mean 21 s |

| Layout | Middle against as drawn | Slow tenth against as drawn | Middle against two short links | Slow tenth against two short links |
|---|---|---|---|---|
| Two short links | 0.0 s (−113.0 to 0.0) | −152 s (−194 to −120) | | |
| Double track | −16.5 s (−85.5 to 0.0) | −202 s (−243 to −169) | −16.5 s (−55.5 to +41.5) | −50 s (−77 to −14) |

By destination, mean against as drawn and against two short links (`results/extra_today.json`, 288 jobs each):

| Order | Double track mean | Against as drawn | Against two short links |
|---|---|---|---|
| To B | 154.7 s | −14.3 s (−22.4 to −7.1) | +0.3 s (−5.4 to +5.7) |
| To E | 370.5 s | −111.2 s (−137.7 to −84.7) | −21.0 s (−36.6 to −6.4) |

Long trains, Phase 3:

| Layout | Train | Full laps per hour | Laps along the kitchen south side per hour | Metres per hour | Stops of 3 s or more per hour | Share of time standing |
|---|---|---|---|---|---|---|
| As drawn | FREIGHT-01 | 3.43 (3.29 to 3.57) | 3.34 (3.19 to 3.48) | 213 m (699 ft) (207 to 220 m) | 4.3 (4.1 to 4.5) | 24 % (22.5 to 26.1 %) |
| As drawn | PASS-01 | 3.34 (3.20 to 3.47) | 3.20 (3.06 to 3.34) | 208 m (682 ft) (202 to 215 m) | 4.5 (4.2 to 4.7) | 24 % (22.5 to 26.2 %) |
| Two short links | FREIGHT-01 | 0.00 (0.00 to 0.00) | 2.98 (2.77 to 3.16) | 231 m (758 ft) (225 to 236 m) | 4.0 (3.7 to 4.2) | 12 % (10.6 to 12.8 %) |
| Two short links | PASS-01 | 0.00 (0.00 to 0.02) | 3.00 (2.83 to 3.19) | 228 m (748 ft) (223 to 232 m) | 3.8 (3.6 to 4.0) | 12 % (10.6 to 12.7 %) |
| Double track | FREIGHT-01 | 0.00 (0.00 to 0.00) | 4.41 (4.28 to 4.52) | 247 m (810 ft) (242 to 251 m) | 3.7 (3.4 to 3.9) | 10 % (9.2 to 11.0 %) |
| Double track | PASS-01 | 0.00 (0.00 to 0.00) | 4.24 (4.13 to 4.35) | 241 m (791 ft) (237 to 245 m) | 3.6 (3.4 to 3.8) | 10 % (8.5 to 10.5 %) |

- Changes of running direction (backing up) of a long train: 0 in every run of every layout. The harness's dispatcher never backs up a long train in these runs; long trains changing direction was tested only in the design stage's self-test (`design.md` 5.3).
- With the two short links, the laps along the kitchen south side are fewer than as drawn although the long trains run further: the arrival link TS gives a short lap round the offices only (layout study notes line 150).

Passes on the double track, Phase 3: 1.04 per hour (0.88 to 1.21) over 234.6 simulated hours; 34 % of runs had at least one.

| Kind | Per hour |
|---|---|
| Beer train and long train met in opposite directions | 0.76 |
| Beer train passed a standing long train | 0.23 |
| Long train passed a standing beer train | 0.04 |
| Beer train overtook a moving long train, or the reverse | 0 |

Track B in use, Phase 3: FREIGHT-01 12.4 % of the time, PASS-01 11.7 %, BEER-01 2.6 %, BEER-02 3.1 %; every run had a train on track B.

### 2.3 The west siding

Taking out the west siding changes nothing measurable: as drawn +1.0 s (−0.2 to +2.4) in Phase 2 and +0.7 s (−18.7 to +20.2) in Phase 3; two short links −0.5 s (−2.9 to +2.2) and +0.4 s (−8.0 to +9.3) against the two short links with it. The layout study found the same (result.md, Phase 2, "−1 s (−2 to 0)").

## 3. Method

### 3.1 Harness and versions

| Item | Version |
|---|---|
| Dispatcher page, design stage | `base_today.html`, md5 7c586584a92a51fdc55abc91bcdc7cc6, identical to `study/layout-study/base_today.html` (25 December) |
| Dispatcher page, layout study final | `sim/final_page.html`, md5 4ec62fffaecc71778dbd256934080a67, copy of `study/layout-study/final_page.html` as it is in the folder today (md5 4ec62fff). The layout study notes (lines 128, 132) record the frozen page as md5 12b13787, and its self-test file is `st_12b13787.json` (`selftest.py` line 3 names it by the md5 of the page); the two do not match and the reason is not known (coordinator). Results on this page are for the file as found |
| Variant builder | `variants.py` with the DT model, md5 2d6477047e1f4c8abe571206fc119366 (design stage; `sim/variants.py` is a copy) |
| Runner | `run.py`, md5 e437a4f436b74b313ae4f8ffe1bc1f60, unchanged from `study/layout-study/run.py` (`sim/run.py` is a copy). `sim/run3.py` = run.py plus `window.KITT_BEER3=1` (third beer train) |
| Driver | `sim/m3.js`, md5 4531d2b596fc82ddcaf45979a23e8702, made by `sim/mkm3.py` from `m3.js` (md5 bcc8cb1e, unchanged from the layout study) by adding observation only (3.3) |
| Run list | `sim/runlist_sim.json`, md5 a028af6d, made by `sim/mkrunlist_sim.py` |
| Analysis | `sim/ana_sim.py`, `sim/extra_sim.py`, `sim/eqsim.py` |
| Layout map | `layout-map/index.html` (commit ce9f175e, 26 December, "Layout map 43", md5 4f5ca150) is **not** what the harness runs. Both dispatcher pages have their own copy of the track from 25 December; the design stage's geometry (`geom.py`) came from the layout map. The two have not been compared track by track. The signal repairs of layout map 43 (26 December) are not in the harness pages |

### 3.2 Orders and runs

- One order per run, given after the run's own warm start, as in the layout study (`m3.js`). Warm start: Phase 2 300 to 719 s of simulated time (m3.js default); Phase 3 700 to 1,599 s (run list `warm [700, 900]`, as `runlist_dt.json`). An order not delivered within 3,600 s is late (stuck).
- Orders as `runlist_dt.json` of the design stage: Phase 2 loading at A, unloading at B, all trains clockwise or all counter-clockwise; Phase 3 loading at A, unloading at B and E (harness place d), order to B or to E, all 16 direction mixes, trains placed at random safe places. The kitchen east wall place C is not in these orders (it was in the self-test).
- Paired: every job (phase, order, direction mix, seed) runs on every layout.
- Rounds: r1 Phase 2 seeds 1 to 24, Phase 3 seeds 1 to 6 (the same 1,200 jobs as `runlist_dt.json`); r2 and r3 more seeds of both; r4 Phase 2 seeds 121 to 360. Phase 2: 720 jobs per layout; Phase 3: 576.
- Processes: 3 browser processes, one job at a time on the computer.

### 3.3 Observation added to the driver (sim/m3.js)

`sim/mkm3.py` adds code that only reads the trains' state after every step; it moves nothing. Check: the 18 jobs of round `eq` gave identical results with the unchanged `m3.js` and with `sim/m3.js` (`results/eq_orig.jsonl`, `results/eq_sim.jsonl`; `python sim/eqsim.py`: 18 of 18 identical, computing time and the new key left out).

- **Long train stops:** times a long train stood still for 3 s or more (any cause: signal, block, planner), and the seconds of those stops.
- **Changes of running direction:** times a train's running direction flag changed (the page's `endFor`, used for backing up or reversing).
- **Laps along the kitchen south side:** times a train's middle passed a point on the kitchen south side (map x about 731), on any track. One per lap of any route along the kitchen south side. Full laps through the wellness room are the harness's own count (`m3.js` laps at WX), as the layout study.
- **Passes on the double track:** the line of track B (variants.py S2L, 11.58 m (38 ft), sampled every map unit: 419 points, 418 units). A pass is counted when the middles of a beer train and a long train change order along that line while both lie within 25 map units (0.69 m (2 ft 3 in)) of it and their side offsets differ by more than 4.5 map units (0.125 m (4.9 in), half the track spacing), so they are on different tracks. Kind by their movement in that step: opposite directions = met; same direction = overtook; one standing = passed a standing train. As drawn and two short links have no second track on that stretch in these orders (the Creston and Nelson sidings are on the page only while that place is in use), so they show 0.
- **Time on track B:** seconds a train's middle lay within 4.5 map units of track B's line.

### 3.4 Statistics

- Mean; middle = half of the beers were faster (with an even split, the mean of the two middle beers, as the layout study); slow tenth = nearest rank, the beer delivery time that 90 % of beers do not exceed.
- 99 % ranges: percentile bootstrap over jobs, 4,000 resamples (rates of laps, stops and passes: 1,000 resamples). The same resample is used for every layout, so differences are paired.
- Rates per hour: summed over all runs of a row, divided by the simulated time of those runs, warm start included.
- Beers held behind a long train: the beer stood 3 s or more behind FREIGHT-01, PASS-01 or a missing plan (`m3.js` b.slong), as the layout study's "no wait".
- **Enough runs:** the 99 % range on the mean difference is about ±4.6 s in Phase 2 and ±15 s (against as drawn) or ±8 s (against two short links) in Phase 3, on the design-stage page. Every difference stated as measurable above has a range that excludes 0.

### 3.5 Safety checks before timing

| Check | Page | Runs | Problems | File |
|---|---|---|---|---|
| Design stage self-test (`selftest_dt.py`) | design stage | 408 | 0 | `st_dt_bda372aa.jsonl` (design stage) |
| Same self-test, cells and pass rule unchanged (`sim/selftest_final.py`) | final | 408 | 0; 48 of 48 trains changed direction on request, longest 1,992 s | `results/st_final_2d7f7ed1.jsonl` |
| Phase 3 cells of the self-test with BEER-03 on (`sim/selftest_b3.py`) | design stage | 264 | 0; BEER-03 ran in all 264 | `results/st_b3_0be5540b.jsonl` |

Pass rule (layout study `selftest.py`): no exception, no red signal passed, no trains touching, no two trains with the same track reserved, no late order, no standstill for good.

### 3.6 Exact commands

From `study/double-track/sim`:

```
python mkm3.py
python mkrunlist_sim.py
python ../run.py runlist_sim.json ../results/eq_orig.jsonl 2 85 --round eq
python run.py runlist_sim.json ../results/eq_sim.jsonl 3 85 --round eq
python eqsim.py ../results/eq_orig.jsonl ../results/eq_sim.jsonl
python run.py runlist_sim.json ../results/sim.jsonl 3 3000 --long --round r1
python run.py runlist_sim.json ../results/sim.jsonl 3 3000 --long --round r2
python run.py runlist_sim.json ../results/sim.jsonl 3 3000 --long --round r3
python selftest_final.py
python selftest_b3.py
python run.py runlist_sim.json ../results/sim_final.jsonl 3 3000 --long --round r1 --page final_page.html
python run.py runlist_sim.json ../results/sim.jsonl 3 3000 --long --round r4
python run3.py runlist_sim.json ../results/sim_b3.jsonl 3 3000 --long --round b3
```

From `study/double-track`:

```
python sim/ana_sim.py results/sim.jsonl --boot 4000 --out results/summary_today.json
python sim/ana_sim.py results/sim_final.jsonl --boot 4000 --out results/summary_final.json
python sim/ana_sim.py results/sim_b3.jsonl --boot 4000 --out results/summary_b3.json
python sim/extra_sim.py results/sim.jsonl results/extra_today.json
python sim/extra_sim.py results/sim_final.jsonl results/extra_final.json
```

Computing time (wall clock, from the logs in `results/`): r1 296 s, r2 325 s, r3 344 s, r4 107 s, final page 257 s, three beer trains 503 s, self-tests 98 s and 151 s, equality check about 25 s. Total about 35 min.

## 4. Other runs

### 4.1 Same jobs, both pages, Phase 2

The final page gives **identical** Phase 2 results: 240 of 240 jobs of round r1 the same, key for key (computing time left out). The two pages differ in Phase 3 only.

### 4.2 Layout study's final dispatcher, Phase 3

Page `sim/final_page.html`; round r1, 192 jobs per layout (seeds 1 to 6). Results `results/sim_final.jsonl`, `results/summary_final.json`, `results/summary_final.txt`, `results/extra_final.json`. On this page one long train rests while the other runs, and beer trains may reverse where they stand. On this page one loaded beer train also waits at E before the order (page setting `PAR pre:2` in `sim/final_page.html`; `base_today.html` has no `pre` setting). 92 of 96 orders to E in the double track rows were served in 46 s, the unloading stop alone (result `hist [[3,0]]`: the order starts at the unloading step); mean to E 47.7 s, to B 134.5 s. As drawn: 90 of 96; two short links: 91 of 96 (`results/sim_final.jsonl`). For orders to E this page therefore cannot show a difference between layouts.

| Layout | Unsafe / stuck | Mean | Middle | Slow tenth | Mean against as drawn | Mean against two short links | Beers held |
|---|---|---|---|---|---|---|---|
| As drawn | 0 / 0 | 95.0 s (85.8 to 104.6) | 129.0 (46.0 to 129.0) | 136 (136 to 136) | | | 1 % |
| Two short links | 0 / 0 | 93.3 s (84.6 to 102.6) | 129.0 (46.0 to 129.0) | 136 (136 to 136) | −1.6 s (−9.0 to +5.3) | | 0 % |
| Double track | 0 / 0 | 91.1 s (82.9 to 99.4) | 112.0 (46.0 to 129.0) | 136 (136 to 136) | −3.9 s (−11.0 to +1.1) | −2.3 s (−7.9 to +1.8) | 0 % |

By destination, double track: to B −1.6 s (−7.9 to +3.3) against as drawn, +0.7 s (−1.0 to +4.3) against two short links; to E −6.2 s (−19.4 to +1.8) and −5.2 s (−14.9 to +2.3).

| Layout | Train | Full laps per hour | Kitchen south laps per hour | Metres per hour | Stops per hour | Standing |
|---|---|---|---|---|---|---|
| As drawn | FREIGHT-01 | 2.85 (2.72 to 2.98) | 2.66 (2.49 to 2.83) | 167 m (548 ft) (157 to 176 m) | 6.0 | 43 % |
| As drawn | PASS-01 | 1.85 (1.56 to 2.12) | 1.82 (1.52 to 2.13) | 121 m (397 ft) (108 to 132 m) | 4.8 | 59 % |
| Two short links | FREIGHT-01 | 0.00 | 1.50 (1.22 to 1.77) | 136 m (446 ft) (127 to 144 m) | 5.4 | 50 % |
| Two short links | PASS-01 | 0.00 | 0.51 (0.31 to 0.72) | 113 m (371 ft) (104 to 119 m) | 5.1 | 58 % |
| Double track | FREIGHT-01 | 0.00 | 2.36 (2.15 to 2.55) | 147 m (482 ft) (137 to 158 m) | 5.1 | 48 % |
| Double track | PASS-01 | 0.00 | 2.05 (1.78 to 2.28) | 128 m (420 ft) (120 to 136 m) | 5.2 | 57 % |

- Long trains backed up: 0. Beer trains reversed where they stood 3.04, 2.63 and 2.09 times per hour (as drawn, two short links, double track).
- Passes on the double track: 0.50 per hour (0.32 to 0.69), in 18 % of runs; met 0.35, beer train passed a standing long train 0.15 per hour.
- Standing includes resting in turn; on this page the share of time standing is a dispatcher setting, not a sign of a blocked line.
- This page's Phase 3 means (91 to 95 s) are close to the layout study's 1.6 min for "rest in turn" (result.md, Recommendation). The layout study's figure is for its page of md5 12b13787; whether that is the file run here (md5 4ec62fff) is not known (section 3.1).

### 4.3 Three beer trains, design-stage page, Phase 3

`sim/run3.py` (BEER-03 on), round b3: seeds 1 to 12, 384 jobs per layout. BEER-03 always starts clockwise: `m3.js` places trains by the direction mix of the other four only. Results `results/sim_b3.jsonl`, `results/summary_b3.json`, `results/summary_b3.txt`.

| Layout | Unsafe / stuck | Mean | Middle | Slow tenth | Mean against as drawn | Mean against two short links |
|---|---|---|---|---|---|---|
| As drawn | 0 / 0 | 349.9 s (320.4 to 381.2) | 328.0 (202.0 to 337.0) | 659 (643 to 749) | | |
| Two short links | 0 / 0 | 292.1 s (269.5 to 315.3) | 309.0 (191.0 to 327.0) | 508 (470 to 545) | −57.8 s (−78.3 to −37.4) | |
| Double track | 0 / 0 | 272.8 s (254.2 to 291.7) | 309.0 (191.0 to 329.0) | 468 (428 to 494) | −77.1 s (−98.7 to −57.3) | −19.3 s (−34.6 to −4.6) |

| Layout | FREIGHT-01 / PASS-01 full laps per hour | Kitchen south laps per hour | Metres per hour | Standing |
|---|---|---|---|---|
| As drawn | 2.46 / 2.33 | 2.38 / 2.31 | 157 m (515 ft) / 154 m (505 ft) | 42 % / 44 % |
| Two short links | 0.01 / 0.00 | 2.73 / 2.67 | 218 m (715 ft) / 216 m (709 ft) | 17 % / 17 % |
| Double track | 0.00 / 0.00 | 4.17 / 4.09 | 236 m (774 ft) / 226 m (741 ft) | 14 % / 15 % |

- Passes on the double track: 1.13 per hour (0.94 to 1.34), in 35 % of runs; met 0.89, beer train passed a standing long train 0.19, long train passed a standing beer train 0.05.
- With one order per run, the third beer train makes every layout slower than with two (as drawn 349.9 s against 325.4 s for the jobs of seeds 1 to 18). The jobs are not the same set (seeds 1 to 12 here), so that comparison is indicative only. The dispatcher study of 25 December also found a third beer train "not worth it now" (review/dispatcher-2026-12-25/result.md line 102).

## 5. Reading the results against the proposal

- The model is more permissive than the proposal at X1 (all four moves allowed, the proposal allows two: `design.md` 1.5) and slower at X1 and X2 (one train at a time through each junction; one block on track B). So the model may overstate the double track where trains on track A need to reach track B against the proposal's crossover hands, and understate it where two trains could pass X1 or X2 at the same time.
- The proposal's rule "long trains stand on track B, beer trains use track A" is close to what the harness did: long trains were on track B 10 to 12 % of the time, beer trains 3 % (Phase 3). In Phase 2 the idle BEER-02 often used track B.
- The double track's Phase 3 gain on the design-stage page comes mostly from beers to E (offices). The model's track B joins the kitchen west side and ARRS at TS; the proposal sends track B only to the kitchen west side. Whether the proposal keeps the gain for beers to E is not known without a crossover model.

## 6. What the simulation does not model

| Not modelled | Effect | Who finds out |
|---|---|---|
| The proposal's crossovers X1 and X2 and their hands; the harness has no crossover. Model: TB plus one junction at K1 for X1, the drawn turnout TS for X2 and B's join to the kitchen west side (`design.md` 5.2, items 1 to 3) | the double track result is for the model, not the proposal | a harness that can express a crossover (dispatcher builder) |
| Track B as four blocks (proposal) instead of one block of 11.58 m with signals at its ends (model, `design.md` 5.2 item 4) | in the model one train at a time stands on track B | same |
| Lengths and places of the proposal (track B 12.36 m plus diagonals, T2 at 849.4 with 0.91 m radius, south-east corner of track A redrawn at 0.86 m) | small changes in running times | same |
| The arrival link with the double track (layout "DTS"); the single-track version of page 109 | not simulated | design, then simulation |
| Real track: real lengths after measuring, real track centres (0.249 m drawn, not known on curves), turnout type and frog angle, crossover length | all times | coordinator, test table and site |
| Real stops: stopping distance, acceleration, braking, real speeds of the 85 ft cars, real dwell at A, B and E | all times | coordinator, on track |
| Rail polarity and gaps. No layout has them in the harness. The double track as proposed needs no gap at X1, X2 or T2 (`design.md` 3.2); the Windermere and Port reversing districts switch when a train crosses their gaps in every layout. Switching time of the reversing outputs, and the rule that a train must not bridge two gaps of different setting, are not modelled | none known; same in all three layouts | track and electrical designers, on the test table |
| Turnout throw time, frog polarity of the crossover turnouts, signal aspects over a crossover diagonal (not set by any source) | not known | signal designer |
| Detection faults, RFID reads, barrier arms, the wall lifts (lift time is inside the harness's fixed unloading stop) | not known | coordinator |
| Whether long trains must go through the wellness room. The harness's planner sends them over the short link outside hatch 2 when it is built, which ends the full laps | the full lap figures of the two new layouts | host |
| Which dispatcher the railway will use (design-stage page or the layout study's final page), and the later dispatcher of layout map 43 (26 December); with the final page, whether a loaded beer train may wait at E before an order (page setting pre 2; the can warms while it waits) | decides whether the double track saves beer delivery time in Phase 3 | host (pre-loaded can) and dispatcher builder |
| Orders arriving at a rate (the night shift's harness runs demands of one, four and 10 per hour on layout map 43); this harness gives one order per run | waiting behind earlier orders is not in these numbers; not comparable with the night shift figures on page 102 | night shift, with a double track model |
| Orders for a later time (D-827: ordering for a future time in 15 min steps) and the dispatcher moving a beer train into place before the order is due | not in the harness | dispatcher builder |
| BEER-03 starting counter-clockwise | not run | harness change |

## 7. Files

All in `study/double-track/`.

- `simulation.md`: this file.
- `sim/`: `mkm3.py`, `m3.js` (driver with observation), `mkrunlist_sim.py`, `runlist_sim.json`, `run.py` and `variants.py` (copies, unchanged), `run3.py` (third beer train), `base_today.html` (copy), `final_page.html` (copy), `selftest_final.py`, `selftest_b3.py`, `eqsim.py`, `ana_sim.py`, `extra_sim.py`.
- `results/` (raw results as JSON lines, one run per line; summaries as JSON):
  - `sim.jsonl`: design-stage page, five layouts, rounds r1 to r4, 6,480 runs.
  - `sim_final.jsonl`: final page, round r1, 1,200 runs.
  - `sim_b3.jsonl`: three beer trains, 1,152 runs.
  - `eq_orig.jsonl`, `eq_sim.jsonl`: equality check of the driver.
  - `st_final_2d7f7ed1.json(l)`, `st_b3_0be5540b.json(l)`: self-tests.
  - `summary_today.json/.txt`, `summary_final.json/.txt`, `summary_b3.json/.txt`, `extra_today.json`, `extra_final.json`: the numbers in this file.
  - `log_*.txt`: runner output with computing times.
  - `*.page`: page checksums the runner writes beside each results file.
