# Sources, page 112 Double Track With Handover (new, 28 December)

Not in `order.py` (left out on purpose: the coordinator adds it). Short keys: [D] `study/double-track/design.md`; [SIM] `study/double-track/simulation.md`; [GEOM] `study/double-track/geom.py` (run `python -I geom.py`); [PRICE] `study/double-track/price.py` (run `python -I price.py`). All paths below are under `review/stakeholder-report-print/` unless they start with `decisions.md` or `layout-map/`.

## Status and lead

| Fact | Source |
|---|---|
| Status PROPOSED (simulated); paper only, nothing measured, built or bought | [D] line 3; [SIM] line 3 |
| Studied at the host's request against the two short links | host mark p45 "NEED TO EXPLORE THIS VS ADDING DOUBLE TRACK WITH HANDOVER" (rev100/host-marks-219.md line 81); decisions.md line 624, D-827 (4) |
| "Handover" not defined by the host; study meaning: dispatcher moves a train from one track to the other at a crossover | [D] line 5 |
| Each end loop joins the double track with one end on each track | [D] line 26 |
| Line names: present names only | decisions.md line 624, D-827 (3); [D] line 7 |

## Plan drawing

| Fact | Source |
|---|---|
| Track paths: layout "DT" (as drawn, plus track B, X1, X2; TS, WB, WLOW out; corner of A redrawn) | [GEOM] lines 38 to 78 (`DT_NEW`, `layout('DT')`), imported read only; track as drawn from layout-map/index.html line 202 through rev100/pages/100-layout-map/g1map.py |
| Turnout places: T2 (849.4, 296), X1 (882.4, 332) and (891.4, 384), X2 (664, 469.8) and (612, 460.8), TE (891.4, 264) | [GEOM] lines 26 to 36; [D] lines 17 to 22 |
| Seven rail gaps at their map points | study/double-track/polarity_dt.py lines 184, 185 (W-G1, W-G2, W-G4, P-G1, P-G2); study/double-track/plan.py line 35 (W-G3 (877, 293), P-G3 (556, 472)); [D] line 121 |
| C drawn on track A south of X1; exact position not known | [D] line 54 |
| Scale bar 5 m at 36.1 map units per metre | [D] line 9 |

## What it changes

| Fact | Source |
|---|---|
| Track B 13.88 m (45 ft 7 in), inside the kitchen east and south sides, T2 to the kitchen west side | [D] line 25; [GEOM] output "B total (B1+B2+B3): 13.88" |
| T2 just outside hatch 2 (0.52 m south of the wall line, on N2) | [D] line 17 |
| Centres 0.249 m (10 in) as drawn | [D] line 33 |
| Crossovers X1, X2, two turnouts each, 1.47 m (4 ft 10 in) drawn | [D] lines 19, 21; [GEOM] output "DT pieces" XD1 1.47, XD2 1.47 |
| Long trains stand on B; beer trains use A, where C stands, south of X1 | [D] lines 54, 78 |
| Two reversing sections and seven gaps of the layout as drawn are enough; no gap at X1, X2 or T2 | [D] lines 121, 125 to 127 (polarity_result.txt, "DT with the seven gaps") |
| Coordinator's reading does not hold for this layout: crossovers join rails of the same polarity; gaps on the crossover diagonals alone leave a short circuit | [D] line 153 |
| Taken out: turnout TS, west siding (WB with CS and CN); Creston and Nelson sidings cannot be built | [D] line 27 |
| Hatch 2 triangle becomes TE, T2, X1 | [D] line 50 |
| Simulated on a near model; harness has no crossover | [D] line 197; [SIM] line 9 |
| 0 unsafe and 0 stuck in 9,540 runs | [SIM] line 49 |

## Comparison table

| Row | As drawn | Two short links | Double track with handover | Source |
|---|---|---|---|---|
| Track in all | 93.95 m | 97.32 m, 3.37 m more | 106.52 m, 12.57 m more | [D] lines 91, 92; [GEOM] output "added per phase" |
| Turnouts, Phase 1 / 2 / 3 | 6 / 12 / 16 | 6 / 14 / 20 | 6 / 14 / 18 | [D] line 86 |
| Reversing sections; rail gaps | 2; 7 | 2; 8 | 2; 7, none at X1, X2, T2 | [D] lines 93, 119 to 121 |
| Where trains pass | bypass at A, office north and south sidings, west siding | plus the hatch 2 triangle leg TB | without the west siding, plus the double track | rev100/pages/102-layout-options/sources.md line 6; [D] lines 27, 75, 76 |
| Where trains change direction | lounge triangle and Fort Langley wye, one way each | both ways, hatch 2 (Phase 2) and south (Phase 3) | both ways at hatch 2 (same moves as TB); south: the wye, one way (TS taken out) | rev100/pages/105-hatch2-triangle/page.py line 37; rev100/pages/108-south-triangle/page.py line 28; [D] lines 27, 80, 153 |
| Phase 2 mean | 186.3 s (181.6 to 190.9) | 175.6 s (170.6 to 180.4) | 180.0 s (174.4 to 185.6); +4.4 s (+0.9 to +8.0) | [SIM] lines 23, 27 |
| Phase 3 mean; slow tenth | 325.4 s (305.5 to 347.7); 615 s | 273.0 s (259.4 to 287.4); 463 s | 262.6 s (250.3 to 276.7); 413 s; &minus;10.3 s (&minus;18.4 to &minus;2.3) | [SIM] lines 35, 37, 39 |
| Phase 3 mean, layout study final dispatcher | 95.0 s (85.8 to 104.6) | 93.3 s (84.6 to 102.6) | 91.1 s (82.9 to 99.4); &minus;2.3 s (&minus;7.9 to +1.8) | [SIM] lines 242 to 244 |
| Long trains, Phase 3, full laps per hour (FREIGHT-01 / PASS-01) | 3.43 / 3.34 | 0.00 / 0.00 | 0.00 / 0.00 | [SIM] line 40 |
| Laps along the kitchen south side per hour; share of time standing | 3.34 / 3.20; 24 % (both trains) | 2.98 / 3.00; 12 % | 4.41 / 4.24; 10 % | [SIM] lines 41, 43 |
| Price, Phase 2, CAD | 12,650 to 15,820 (14,235) | 13,456 to 16,829 (15,142) | 13,813 to 17,287 (15,550) | [D] line 94; [PRICE] output, re-run 28 December |
| Price, Phase 3, CAD | 17,510 to 23,110 (20,310) | 19,120 to 25,094 (22,107) | 18,673 to 24,577 (21,625) | [D] line 95; [PRICE] output |

- Ranges are 99 % percentile bootstrap ranges over paired jobs: [SIM] lines 17, 183. Two beer trains: [SIM] line 15.
- Signed figures in the last column are against the two short links: [SIM] lines 27, 39, 244.
- Prices: Canadian dollars, before tax and shipping: [PRICE] lines 1 to 3; study/layout-study/prices.md line 3. Middle in brackets.
- Arrival link with the double track: 2 turnouts, $807 to $979, not simulated: [D] lines 87, 101; [SIM] line 294. Shown on the page rounded as "about 810 to 980 CAD".
- Final dispatcher figures: on that page a loaded beer train waits at E before the order (`PAR pre:2`), so it cannot show a difference for orders to E: [SIM] lines 52, 238.

## Not known and who finds out

| Item | Who | Source |
|---|---|---|
| What the host means by "handover" | host | [D] line 241 |
| Real track centres; turnout type and crossover length | coordinator, test table | [D] lines 242, 243 |
| Position of C along the kitchen east wall | host, site visit | [D] line 244 |
| Door swing, sprinklers, free corner at the hatch 2 corner; the 650 mm kitchen west wall passage | site visit | [D] lines 245, 246 |
| Shelf and supports | track supports designer | [D] line 247 |
| Signal aspect over a crossover diagonal | signal designer | [D] line 249 |
| Beer delivery time with real crossovers | dispatcher builder | [SIM] line 291 |
| Which dispatcher; a loaded beer train waiting at E (the can warms while it waits) | host, dispatcher builder | [SIM] line 301 |
| Price of rail joiners, roadbed, signal masts | coordinator | study/layout-study/prices.md line 102 (not priced in the records); role as on rev100/pages/105-hatch2-triangle/page.py line 50 ("pack price not known yet (coordinator)") |

## Why it matters

| Fact | Source |
|---|---|
| Double track adds 9.20 m (30 ft) against the two short links | calc: 106.52 &minus; 97.32 = 9.20 m ([D] line 91); 9.20 / 0.3048 = 30.2 ft |
| 2 fewer turnouts in Phase 3 | [D] line 86: 18 against 20 |
| 10.3 s faster in Phase 3 on the design-stage dispatcher; no measurable difference on the final dispatcher; 4.4 s slower in Phase 2 | [SIM] lines 27, 39, 244, 52 |
| The dispatcher chosen decides whether the double track saves beer delivery time in Phase 3 | [SIM] line 52 |

## Foot

| Fact | Source |
|---|---|
| 36.1 units per metre, curves &plusmn;15 % | [D] line 9 |
| Design-stage dispatcher unless stated | [SIM] lines 15, 61 |
| Dates: design stage 28 December; simulation 21:30 28 December Vancouver (04:30 UTC 29 December, UTC-7) | [D] line 3; [SIM] line 3 |
