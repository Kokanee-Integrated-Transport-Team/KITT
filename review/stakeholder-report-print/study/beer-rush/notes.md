# Notes, beer-rush (1 to 6 beer cars per train, 24 beers at once)
- 14:25 folder was there already: an untouched copy of ../optimization (page.html, sim, switches.py ...), no program running in it. Work goes on in it. Simulation and paper only.
- FIGURES FOUND. Lift A (lift-design/waiting-with-can.md 10): one can 30 s (D-794); further cans while the train stays: fridge 12 s, up 17, roll 8, down 17, checks = stand 50 s (36.5 s for the last one, cart stays at the waiting switch), 3 s reserve in. Track live = lift has no motor power, so lift and train never move at the same time; only the fridge may turn while the train moves up.
  B: wall lift 96 s between two cans, the third thing to look at. D the same.
- GEOMETRY of the map: 36.1 units = 1 m; map draws trains 16 % longer than their real length (loco 0.241 m, beer car 0.200 m). Siding A WT = 64 units = 1.77 m with 2 x 11 in turnouts; rule of the map: train + 13 units must fit.
- PLAN: beer_cars.py = patch after switches.py (OPT.cars). cars 1 must stay equal to the old simulator (regression). Order events from the core, own harness h2.js. Machines: M0 map (30 s each + move), M1 as designed, M2 unloading place takes cans at once, M3 also quicker loading.
- beer_cars.py, sim/h2.js, sim/run2.js, sim/worker2.js, lists2.py, tab2.py written. One car = old simulator (sim/regress.js, log sim/regress.log). First 24-beer runs clean: 0 red, 0 touch.
- FITS (sim/fits.js): map rule train + 13 units between the turnouts. A 1.16 m clear: 2 cars. C 1.22 m: 2. Creston, Nelson siding 1.22 m: 2. B 2.05 m: 6. Lounge loop 1.82 m: 5. D and offices: all.
- FOUND ON PAPER: stop beams at the lift see a car end only when it is a free end; between two coupled cars all four beams stay dark. More than one car needs a small vane under each car and one more beam. Arms stand 0.45 m from the lift: a longer train stands under them. Dead rails grow by 0.40 m for each further car.
- runs/c0 = coarse: 2 and 3 trains, 1 to 6 cars, map/real/dump, 24 mixed; single orders.
- Policy: mixTo 2 = orders for the same place first, then others (new standard), 0 = never two places on one trip, 1 = order of arrival. runs/c1 compares them.
- SEEN in the trace: 6 cars, siding W: a train that comes from the west and loads heading east stands with its locomotive over the turnout towards B; it cannot move up while another train unloads at B. Loading heading west, unloading heading east is the good shuttle.
- mixTo 0 (one place per trip) is standard now: 24 mixed with 6 cars 38 min against 45 min with two places on one trip (runs/c1, older build).
- Car position at the lift = the map's own simplification for one car, same shift for every length. Single orders then as fast as today (runs/c2).
- Machines: map | real (lift 50 s stand per further can, wall lift 96 s, loaded train held at A until B is ready) | dump (unloading place takes cans at once) | both (dump + rack of 6 cans at A, 20 s each, lift 57 s per can).
- 15:0x go1.sh: runs/p1 (Phases 1, 2), then runs/c3 (Phase 3, 24 at once, all twelve). Then: c4 (1, 4, 9 and rates), c5 (Creston), regress again.
- runs/p1.jsonl DONE (Phases 1, 2; 1,152 runs, 0 red, 0 touch, 0 locked). 24 at once to B, last beer, min, cars 1..6: Phase 1 map 80/59/50/44/42/40, real 80/76/72/70/69/69, dump 80/62/55/50/48/47, both 80/57/48/42/40/37. Phase 2 (2 trains) map 41/33/30/34/33/34, real 53/60/55/58/58/61, dump 42/35/34/40/39/40, both 40/32/29/31/31/33.
- Running: go1.sh -> c3 (Phase 3, 24), then go2.sh -> c4 (1, 4, 9, Creston), c5 (rates).
- FIX 15:4x: an idle train with a way beyond its waiting place must not stop there (condition of halt() was missing for cars > 1; one 3-train run stood still). c3 restarted, one-car runs kept (their code is unchanged), old file runs/old. p1 (no planner) not touched by it.
- 15:40 INTERIM c3 (last of 24, min, cars 1..6). Mixed, 2 trains dump 80/55/46/44/42/38, real 79/65/56/56/54/53; 3 trains dump 66/48/42/41/41/44, real 71/56/52/54/55/58. To B real about 50 to 60 for every number of cars and trains (wall lift is the limit), dump 36 to 40. To D 2 trains real 137/81/69/60/58/56. 0 red, 0 touch, 0 locked so far.
- Then c4 and c5 start by themselves (go2.sh).
- 16:05 c3 COMPLETE (408 runs, 0 red, 0 touch, 0 locked). python final.py runs/c3.jsonl = times; python where.py = where the time goes, last can in a hand, age of cans, laps. c4 running, c5 (rates) after it.
- 16:28 c4 COMPLETE (412 runs, clean): python c4tab.py. Today 2 trains 1 car, 9 mixed: last beer 26 (28 real) min = the host's picture (28). Single orders not slower for any length (typical 1.8 min to B, 0.5 to D). Creston as second loading place: 2 trains 81/50/40/37 for 1/2/4/6 cars, 3 trains 66/40/34/34 (dump).
- 16:40 c5 COMPLETE (84 runs, clean; only 3 seeds: 31, 76, 121 beers per line). ALL RUNS THAT COUNT: 2,056 (p1 1,152; c3 408; c4 412; c5 84). Trial runs c0, c1, c2 came from older builds and are not used, 0 red, 0 touch, 0 locked.

## Result, last of 24 beers at once, minutes after the order (cars 1 2 3 4 5 6)
| Phase 3, B and D mixed | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 2 trains, 30 s for every can (map) | 80 | 56 | 43 | 38 | 37 | 33 |
| 2 trains, machines as designed | 79 | 65 | 56 | 56 | 54 | 53 |
| 2 trains, faster unloading | 80 | 55 | 46 | 44 | 42 | 38 |
| 2 trains, faster unloading, rack at A | 79 | 54 | 39 | 37 | 36 | 32 |
| 3 trains, as designed | 71 | 56 | 52 | 54 | 55 | 58 |
| 3 trains, faster unloading | 67 | 48 | 42 | 41 | 41 | 44 |
| 3 trains, faster unloading, rack at A | 70 | 42 | 36 | 32 | 30 | 37 |
- Paired differences, 2 trains, faster unloading: 1 to 2 cars -25 +-2, 2 to 3 -10 +-3, 3 to 4 -2 +-2, 3 to 6 -7 +-1. Third train: -13, -7, -3, -3, -1, +5.
- "Faster unloading" = wall lift with a belt, round trip about 30 s in place of 96 s, and a longer tray at the bottom (it does not go down while the tray is full). A rack of 6 at the top frees the train too, but the last can is then in a hand 1 to 5 min later (where.py, "hand"). Neither is designed.
- PAPER: python sizes.py (lengths), sim/fits.js (what fits), python costs.py (money). Short move A to B and back: up to 3 cars all inside the wellness room; 4 cars with the nose at the wall hatch; 5 and 6 through the open hatch, and at B over the turnout to the lounge.
- LIMITS OF THE MODEL: 0.14 m offset at the lift as on the map; move between cans 8.8 s pulled or pushed (records: about 9 s pulled, 14 s pushed with the proving move); persons take each can at once; first can always 30 s, also when the train stood at A already (honest: 44 to 57 s); arms not in the simulator; Phase 1 without the short move back from B.
- regress with the final build: 40 of 40 equal to the old simulator with one car (sim/regress2.log). FINISHED.
- 17:08 ATTACK started: sim/audit.js (independent check of every step), sim/run3.js + worker3.js, lists in attack/. Own seeds from 1001.
- 17:4x ATTACK 1 DONE (attack/a1.jsonl, 128 runs, own seeds 1001+, all directions mixed, every step looked at by sim/audit.js): no fault. 0 red, 0 touch, 0 locked (80 of the runs with three trains), no can in a wrong place, no can loaded or handed out in under 29.9 s, none known before its order, no jump of a train, speed never above the map's 30 mph to scale. One can per run was loaded before the orders (it waits at D, as on the live map). Last of 24, faster unloading, 2 trains 1..6 cars 80/55/46/44/43/41, 3 trains 2..6 cars 45/41/39/40/39: same as the first table within the scatter.
- ideas.py + sim2/ = second copy with my own ideas as switches (all off = same runs, sim2/same.js). One small favour repaired there: a can loaded ahead did not count as use of the lift (0.3 s effect, only "as designed").
- Running: attack/i1.json (8 ideas, 2 trains, 3 and 6 cars, 6 seeds, pairs with a1). python attack/pair.py attack/a1.jsonl attack/i1.jsonl
