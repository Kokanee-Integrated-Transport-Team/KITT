# Dispatcher in the KITT control program

2026-12-25. For the owners and whoever builds it.

- The code exists as a **dry run**: `services/pi_services/traffic_planner.py`, branch `ron/dispatcher` in `KITT-dispatcher`.
- It plans and prints. It sends nothing, opens no port, and nothing starts it by itself.
- Three commits, on this computer only. Not pushed.
- Details and all numbers: `docs/traffic-planner.md` on that branch.

## Where it sits

| Step | File | Its question | Today |
|---|---|---|---|
| 1 | `traffic_planner.py` | who goes where, in which order, when, how fast | new, dry run |
| 2 | `right_of_way.py` | may this train enter this block now | exists, unchanged |
| 3 | `dispatcher.py` | may this one command be sent | exists, unchanged, dry run |
| 4 | EX-CSB1 | track power and motion | exists |

- **Two different things share a name.** "Dispatcher" on the map page is the planner, step 1. `dispatcher.py` is the command gate, step 3.
- The planner asks step 2 for every block. A refusal holds the train and causes a new plan.
- **Steps 1 and 3 are not connected.** The gate today lets through only the start of a stored routine and three read-only queries. It has no command for speed or for a single turnout, and handles one request at a time.

## Inputs

- **Trains**: length, type, line chosen, wish to turn, last block seen and direction, which detectors show it, distance since then from the speed steps, measured pace.
- **Orders**: number, destination, stage (to loading, loading, with beer, unloading).
- **Track**: blocks, turnouts, lengths, loading and unloading places.
- **Blocked**: every block or turnout that is unknown, faulty or occupied by something KITT cannot name.
- **Mode**: "Dispatcher picks routes" or "Fixed routes".

Where they should come from:
- `occupancy.py`: which train is where. It already never guesses.
- `beer_orders.py`: the order queue.
- The layout folder (`kitt/layouts/...`): blocks and turnouts. Lengths are missing there today.

## Outputs, for each train

- Go or hold, with the reason in plain words.
- The next blocks it gets, with times.
- Speed in scale mph. A speed step only if the locomotive has a measured speed table, never a guess.
- The turnouts wanted.
- Notices: route changes, late trains, refusals. In Fixed routes, one sentence that names the train blocking a beer and the change that solves it.

## What stays in the safety layer

The planner can never overrule any of this:

- Never into an occupied block. An unknown block counts as occupied for anything automatic.
- No turnout moves unless its infrared sensor (it sees whether a car stands over the turnout) shows clear.
- A detection nobody can explain stops every train.
- A halt stops every train, wherever it is.
- A person driving by hand, and the EMERGENCY STOP, come before any plan.

The planner adds its own checks:

- A plan is used only when it is proven free of deadlock without relying on times. A late train makes others wait, it does not lock the layout.
- Track behind a train is given back only when the detector is clear **and** the estimate says the tail is past.
- A missing train, a senseless report or an error in the planner: every train holds, with the reason.

## Rules that must change

- These are in `right_of_way.py`. They hold back a beer, and the planner now has to work around them.
- They cost a beer about 1 to 2 min with trains both ways, and about 7 min with all trains the same way round.
- **None is changed. The owners decide.**

| Rule today | Problem | Proposed |
|---|---|---|
| **No overtaking**, passing places | a train standing on one track closes the free track beside it | with a plan, allow the free track |
| **No overtaking**, branches | a train waits for one on a branch it will not take | look only along its own way |
| **A beer train off a delivery ranks as freight** (owner, 2026-12-12) | its rank jumps when an order comes, and trains side by side can lock each other in | keep the turn until one of them has left |
| **A decided meet never flips** (owner, 2026-12-11) | a beer given out during the meet still gives way | allow a new decision while both stand and no turnout is set |
| It picks the next block itself | cannot be told the block the plan needs | accept a wanted block |
| Train length is not known | a long train covers more than two blocks | give it the length and all blocks covered |
| One block at a time | a long train at 30 scale mph needs about 3.3 m (11 ft) to stop | allow several blocks in a row |

- The first two matter most for beer.

## Sensors and data it needs

- A detector in **every** block. The test oval has one entered today, and that one is out of service.
- An infrared sensor at **every** turnout. Without it the turnout never moves.
- Turnouts that report how they stand.
- **A stop point at the end of each block, held by the drive side by itself.** This is a condition for safety:

| Speed wrong by | Runs that ended unsafe without a stop point |
|---|---|
| 0 % | 0 of 8 |
| 5 % | 1 of 8 |
| 10 % | 2 of 8 |
| 30 % | 7 of 8 |

- Measured lengths of blocks and trains, in mm.
- A speed table for each locomotive.
- Tag readers at the loading and unloading places, so that a train is known by name and not only seen.
- For turning long trains: the two reversing districts in `turning/turning-design.md`. Paper only. Until then the planner never turns a long train.

## Tested so far, without hardware

- 30 planner tests and 18 tests that try to break it: all pass, run again for this document.
- Same plans as the map page: 31 of 31 stored cases. Of 25 fresh ones 24 are the same. The other is also free of deadlock, and why it differs was not found.
- Simulated deliveries: 451 runs before the safety review, 192 repeated after it. No two trains on one stretch, no turnout moved under a train.
- Minutes per beer after the review, trains both ways (middle / 90 % under / worst):

| | To B, wellness room | To D, Port of Vancouver |
|---|---|---|
| Dispatcher picks routes | 3.5 / 5.7 / 9.6 | 8.5 / 12.8 / 23.4 |
| Fixed routes | 3.5 / 6.1 / 10.7 | 8.6 / 12.1 / 22.6 |

- **Known weak case:** all four trains the same way round, order to D. 2 of 6 took more than 30 min.
- One plan takes about 0.1 s on average, up to 1.8 s after the review (3.1 s before), on a desktop computer.

Not tested:
- the whole test set on Linux with Python 3.11
- the time on a Raspberry Pi 5
- several orders at once in a large sample, a third beer train
- anything on real track

## Steps to build it

Each step ends with a check. No step starts before the one above has passed.

1. **Host**: say yes to the push. Then a pull request.
2. **Program**: bring the branch up to date with `main`, run all tests on Linux.
3. **Owners**: decide on the seven rules above. Change `right_of_way.py` rule by rule, each with tests. Measure the beer times again after each.
4. **Program**: measure the planning time on the Raspberry Pi 5.
5. **Program**: run it as its own service, not inside the Throttle window. That window has the EMERGENCY STOP and must never wait for a plan.
6. **Program**: feed it from `occupancy.py` and `beer_orders.py`, and show its advice on a screen. Still nothing is sent. Compare its advice with what a person does.
7. **Test table**: fit the detectors, infrared sensors and tag readers. Measure block lengths, train lengths and speed tables.
8. **Test table**: build and test the stop point at each block end.
9. **Owners**: approve the design that connects the planner to `dispatcher.py`: new speed and turnout commands, and several trains at once.
10. **Test table**: one train under the planner, a person at the EMERGENCY STOP. Then two trains the same way, then two against each other.
11. **Full layout**: Phase 1, then 2, then 3. Phases 1 and 2 use a simpler rule on the map page; here the planner itself covers them.

## Not carried over yet

- The map page may still change. Work in progress lets a beer train leave loading either way round and searches wider: 95 % of single beers without a wait, against 60 % on the same test (`result.md`).
- If the host accepts that, change `traffic_planner.py` the same way **before** step 3. Otherwise the rules are judged with an old planner.
