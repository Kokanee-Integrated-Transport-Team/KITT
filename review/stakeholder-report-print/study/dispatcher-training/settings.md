# Settings of the present dispatcher

- 57 settings may be tuned. They only change which plan is proposed. They act in Phase 3 only: Phases 1 and 2 use older rules without a planner.
- Checked by program: every value below is the one in the code, and no setting of the code is missing.

## Fixed, never tuned and never learned

| In the code | What it is |
|---|---|
| adopt(), safeSet(), hops | The safety check of a plan: every plan is proven free of collisions and jams before a train moves. A setting only changes which plan is offered to it. |
| own, ahead(), ends, chunks | Block logic and the lengths of the turnout stretches |
| sig, latch() | Signals and turnout locks |
| rb = 1.0, rbo = 14 | Braking distance that a long train sets aside in front of it (full braking distance plus 0.39 m) |
| la, lb, laa = 0; accOf, decOf | Acceleration and braking of the trains |
| fast = 1, fv = 30, TOP = 30 | Highest speed: 30 scale mph |
| rcap = 20 | Highest speed car first: 20 scale mph |
| lcv = 0 | Speed in curves |
| DWELL = 30 s | Stop for loading and for unloading |
| flip = 1 | Beer trains may leave a lift either way round. Needed so that no direction is preferred |
| lrest = 0, laps = 1 | Old rules that slot replaced; laps 1 = beer trains without a task move out of the way |

## How far ahead

| Setting | Today | Sensible range | What it does |
|---|---|---|---|
| H | 600 | 300 to 1200 | Plans look this many seconds ahead |
| every | 20,000 | 5000 to 40,000 | A new plan is made at least this often, in ms, also when nothing has changed |
| mingap | 1500 | 400 to 5000 | Shortest time between two plans, in ms |

## How many plans

| Setting | Today | Sensible range | What it does |
|---|---|---|---|
| beam | 14 | 8 to 60 | Plans kept side by side while nothing is on order |
| beamo | 120 | 30 to 600 | Plans kept side by side while a beer is on order |
| depth | 11 | 8 to 20 | Longest chain of movements in a plan |
| work | 15,000 | 5000 to 200,000 | Search ends after this many tried movements, once a plan is found |
| wide | 4 | 1 to 10 | How much wider the second search is, when the first finds no way or a later delivery |
| vw | 0 | 0 to 8 | Second, wider search also while trains are compared for an order (0 = off) |
| cg | 9 | 5 to 20 | Movements looked at per step for a train with an order |
| cl | 7 | 4 to 14 | The same for a train without an order |
| det | 60 | 20 to 300 | Longest detour, in seconds, that is still looked at for a beer |
| gik | 0 | 0 to 1 | CORRECTION from map-next: a step counts as seen before only if as many goals are done. 1 = correction on |
| wid | 3 | 2 to 6 | Movements worked out in full, times the plans kept |

## Weights of the plan score

| Setting | Today | Sensible range | What it does |
|---|---|---|---|
| agem | 5 | 0 to 15 | Extra weight an old order can reach (a new order counts 1) |
| agei | 300 | 100 to 900 | Seconds of age that add 1 to the weight of an order |
| wnext | 0.6 | 0.1 to 1.5 | Weight of driving to the fridge for the next waiting order |
| whome | 0.1 | 0 to 0.5 | Weight of going back to the fridge without a waiting order |
| widle | 0.25 | 0.05 to 1 | Weight of an idle beer train reaching its waiting place |
| wlong | 0.02 | 0.002 to 0.15 | Cost of a second lost by a long train (an order counts 1 or more) |
| wbeer | 0.006 | 0.001 to 0.05 | Cost of a second lost by a beer train without an order |
| wberth | 0.03 | 0.005 to 0.2 | Weight of a long train reaching its resting place |
| fair | 2 | 0 to 6 | Extra weight of the long train that has run less |
| old | 15 | 0 to 40 | Extra weight of a long train that has stood for a long time |
| oldb | 12 | 0 to 40 | The same for an idle beer train |
| wait0 | 240,000 | 60,000 to 900,000 | Standing time, in ms, after which that extra weight starts |
| undone | 400 | 150 to 1500 | Cost of an order that the plan does not finish, in seconds |
| wfar | 20 | 0 to 60 | Cost per movement still missing to such an order |
| farw | 6 | 0 to 25 | The same while plans are being sorted |
| lowb | 1 | 0 to 1 | Sorting also looks at how soon an idle beer train could move |
| pw | 3 | 0 to 12 | Extra cost when a beer has to wait for a long train |
| gap | 0 | 0 to 240 | Shortest time between two long trains in the wellness room, seconds, no orders |
| idlo | 3 | 0 to 20 | Cost of moving a train that has nothing to do, orders open |
| idln | 40 | 0 to 100 | The same without orders |
| avk | 4 | 0 to 10 | How strongly long trains are kept off tracks that are not theirs (times 90 s) |
| avwt | 20 | 0 to 100 | Cost of passing through the fridge track, seconds |
| avmain | 9 | 0 to 60 | Cost of passing at Creston, Nelson and C, seconds |
| avsid | 12 | 0 to 60 | Cost of a siding against the main track beside it, seconds |
| avtb | 1500 | 50 to 3000 | With the short leg only: keeps long trains out of the way past the fridge |

## Clearing the way and resting

| Setting | Today | Sensible range | What it does |
|---|---|---|---|
| rest | 1 | 0 to 4 | Long trains start no lap when this many orders are open (0 = they always may) |
| resc | 1500 | 300 to 3000 | A long train that stood this long, in seconds, may run even so |
| slot | 900 | 0 to 1800 | One long train starts a lap at most every so many seconds, the other rests (0 = no rest) |
| relc | 650 | 300 to 1000 | Shortest rest after a late lap, thousandths of slot |
| smx | 100 | 0 to 400 | Keeps long trains off the south main track, where the can at D waits, seconds |
| lcap | 20 | 15 to 30 | Speed of long trains without orders, scale mph (never over 30) |
| roam | 1 | 0 to 1 | An idle beer train in the way goes round once more |
| rmst | 45 | 15 to 180 | After standing this many seconds |
| rmdu | 60 | 20 to 180 | For this many seconds |

## Standby places and choice of train

| Setting | Today | Sensible range | What it does |
|---|---|---|---|
| pre | 2 | 0 or 2 | 2 = one loaded beer train waits at D. 0 = no can is loaded before it is ordered |
| pick | 1 | 0 to 1 | Every free beer train is tried for an order (0 = the nearest one) |
| pfar | 200 | 0 to 600 | How unwillingly the loaded train at D takes an order for another place, seconds |
| ord | 1 | 1 to 5 | NEW: how many waiting orders are compared (1 = always the oldest first) |
| flipm | 5 | 0 to 40 | Leaving car first must save at least this many seconds |
| flst | 30 | 5 to 120 | An idle beer train may change its way of leaving after this many seconds |
| late | 15,000 | 0 to 60,000 | A new plan that brings the beer later than this, in ms, is not taken at once |
| keep | 4 | 1 to 10 | How often in a row the old plan is kept for that reason |
| no2 | 0 | 0 to 60 | Cost for idle beer trains to use the lounge loop, seconds |
