# Traffic planner

Status: code and tests, **dry run only**. It plans and prints. It opens no port, sends no command, throws no
turnout, and nothing starts it by itself. Every number here comes from a simulation. Nothing was tried on a real layout.

## What it is for

- Plan ahead for all trains together: who goes where, in which order, when, and how fast.
- A beer waits for no train that could have kept out of its way.
- Beer comes before laps. The long trains take turns and rest in between, so they run fewer laps than they could.
- Any mix of directions works. No direction is the normal one.

Do not confuse it with `dispatcher.py`. That is the gate that checks and releases single commands.

## Order of control

| Step | File | What it decides |
|---|---|---|
| 1 | `traffic_planner.py` | the plan: order, times, speed, turnouts wanted |
| 2 | `right_of_way.py` | may this train go into this block now |
| 3 | `dispatcher.py` | checks and releases a command (dry run) |
| 4 | EX-CSB1 | track power and motion |

- Every move is asked at step 2, block by block. A refusal holds the train and causes a new plan.
- A block that was given is checked again at every call, also when the train is already on the turnouts before it. If it
  is no longer known to be clear, the train stops.
- A train goes over a turnout only when the turnout is confirmed set and its IR foul sensor shows clear.
- A halt of right of way, or of the occupancy engine, stops every train wherever it is.
- Without a proven plan the planner asks for nothing new. An older proven order stays in force, or every train holds.
- The planner is not connected to step 3. That needs its own design and the owner's approval (D-255).

## In and out

In (`Snapshot`, plain data):
- Each train: length, the block its head was last seen in and its direction, which detectors show it, the distance
  worked out from the speed steps since then, its line, a wish to turn, its measured pace.
- The open orders and their stage; blocks nobody may use.
- The track (`Track`): sections, turnouts, lengths, loading and delivery places.
- For each beer train: whether its reversing test is passed, whether it runs car first now, whether a can without an order
  is on board or being loaded.

Out (`Proposal`, plain data, `as_dict()` for a screen or a log), for each train:
- go or hold, and the reason in plain words;
- the next reservations with their times;
- the speed in scale mph, and the speed step when the loco has a measured speed table (otherwise none, never a guess);
- the turnouts wanted;
- `turn_round`: the train is to run with its other end first. It holds until its report shows the new direction.

For all trains: the beer train that should get a can ahead of any order (`load_ahead`), and whose turn it is to run a lap.

The exact position of a train is never an input. Between two detections it is an estimate. It is used for times and
speeds, and never to let a train go. Track behind a train is given back only when its detectors are clear and the
estimate also says that the tail is past, so one dead detector does not give away track under a train.

Which train a detector shows (`covers`) is worked out by the occupancy engine. The planner takes it as given.

## Beer first: the rules and their switches

Each rule is a field of `Settings`. `FIRST_RULES` in the same file is the planner as it was before them, for comparisons.

| Rule | Switch | Default |
|---|---|---|
| A beer train that stands may leave **either end first**. Car first at 20 scale mph at most | `car_first`, `car_first_mph` | on, but **only for a locomotive reported as `reverse_tested`**. No locomotive is, until it has passed its test |
| An order goes to the train that **delivers first by a whole plan**, not to the nearest one | `choose_by_plan` | on |
| The search is **wider** while a beer is on order | `beam_open`, `work` | on |
| A second that a beer waits **behind a long train** counts more | `behind_long` | on |
| The **long trains take turns**: one runs a lap, the other rests in a north siding, a lap begins at most every 15 min | `lap_every` | 900 s; 0 = they never rest |
| Long trains **begin no lap while a beer is on order**, unless they have stood for 25 min | `laps_wait`, `laps_wait_most` | on |
| Long trains run at 30 scale mph where the track allows it, so that they are out of the way sooner | `long_top` | 30 |
| A train gets track only as far ahead as it needs to brake | `late_claims` | on |
| **One loaded beer train waits at a delivery place** (D) | `loaded_at` | **off** |

How the direction of a train is changed:
- Only for a beer train that is tested for it, stands still, and covers no turnout.
- The planner only asks. The train gets no track until its own report shows the new direction. After 30 s without that there
  is a notice, and a person must look.
- Never while a lift works, a person holds the train, or anything holds all trains.
- A change of direction nobody asked for is a fault: every train holds, there is a notice, and the plan is made again from
  the new report.
- A train that is set to run car first without its test holds.

Which locomotives pass the test, whether cans may wait on a train at D, and laps against beer are for the owners to decide.

## Two modes

- **Dispatcher picks routes**: it may change the line, the siding and the path, and turn a beer train at the wye while
  no beer is on order (not one that may run car first: that one changes direction where it stands). It says when a train
  leaves its line and when it is back.
- **Fixed routes**: every train keeps its line, and the long trains their direction. A tested beer train may still leave a
  stop either end first. The planner still plans times, meets and the track of a passing place. If a line holds up a beer by more than a minute, one sentence names the train and
  the change that would solve it. Some lines leave a beer no way at all: then every train holds until a person changes the line.

Beer goes first in both. Long trains are never turned by the planner: on the real layout they can turn only with the two
reversing districts, which are designed on paper and not built.

## When something is wrong

| What happens | What the planner does |
|---|---|
| A train is late | plans again, and lets others go first where the track allows |
| A train is stopped by hand | the others keep out of its way; the order stays free of deadlock; the other long train gets the turn |
| A beer train stops a little before its lift | it creeps on at 2 scale mph until the reader or beam sees it, at most to the stopping place of its block. It stops at once if the turnout ahead shows it |
| A beer train stands past its lift | it is planned round again, or back if it may run car first |
| A train does not report the direction it was asked for | it holds, and a person must look |
| Speed wrong by up to 30 % | who goes first depends on detections, not on times. **It needs a stop point at the end of each block**, see below |
| A block ahead becomes unknown or occupied | the train stops before it, or on the turnouts if it is already there |
| A turnout is not confirmed | the train waits before it |
| A train is missing from the reports | every train holds until it is back, or a person says it was taken off (`removed`) |
| A report makes no sense (a place that does not exist, a length of 0, two trains with one address) | every train holds, with the reason |
| An order makes no sense | that order is left out, with a notice |
| An error in the planner itself | every train holds, with the reason |
| A report that cannot be read at all, by the planner or by right of way | every train of the plan before holds, with the reason |
| A detection does not come | every train holds until a person says where the train is |
| A train is seen where it has no permission to be | every train holds, there is a notice, and the plan is made again from where it is now |
| Right of way refuses | the train holds, the plan is made again |
| No order of movements is found | the last proven one stays in force; after 2 minutes the trains close up as far as right of way allows |

## Tests

- `tests/data/planned-full-size/` is **planned test data, not a built track**. It comes from the KITT map page.
- **Same plans as the map page.** 47 cases were exported from the final page (2026-12-25), 25 of them with a train that runs car
  first. The Python search gives the same movements, the same order and the same times (to 0.01 s) in all 47. Of 86 more
  fresh cases that are not stored all were the same too.
- What is NOT the same as the page: the rules of `right_of_way.py`, which the page does not have. With them the plans differ.
- `tests/unit/test_traffic_planner_beer.py` tests each new rule and its switch, and compares the first rules with the new ones.
- `tests/unit/test_traffic_planner.py` covers beer first, all 16 mixes of directions, turning, Phases 1 and 2 both ways
  round, late and stopped trains, wrong speeds, lost detections, no plan, refusals, a long run, both modes and the test oval.
- `tests/unit/test_traffic_planner_faults.py` comes from the safety review: it tries to make the planner do something wrong.
  All of it still holds.
- The simulation stops at once if two trains share a stretch, a turnout is thrown under a train, or a train runs over a
  turnout that is not confirmed for it. None of these happened in 696 simulated runs of the final code, nor in 29 runs with random
  faults, orders, settings and changes of direction.
- New in the simulation: trains slow down in bends as planned, and a lift beam sees a train only when it is really there.
- **What the simulation takes for granted:** a train stops exactly at the end of the last block it may use. So these runs
  cannot show whether a train would run past its permission. Without that stop, 7 of 8 runs with speeds wrong by 30 %
  ended unsafe, 2 of 8 with 10 %, 1 of 8 with 5 % and none with exact speeds (measured with the first rules).

Faults of the first version that these tests found, now fixed:
- The search forgot the track under the tail of a long train that stands over several sections (found on the map page).
- A beer train a few centimetres short of its lift, or just past it, could wait there for ever.
- A block behind a long train stayed reserved while the train stood only on the turnout after it.

### Numbers

One order, four trains, planned layout, all 16 mixes of directions, starting places the settings were never tuned on. Half of the
orders go to B (wellness room), half to D (Port of Vancouver). Minutes from order to delivery: middle / 90 % under / worst.
"Stands" counts every stop except at the lifts, for any reason. "Laps" are laps per hour of FREIGHT-01 / PASS-01.

| `right_of_way.py` as it is today | Beers | Minutes | Never stands | 60 s or less | Longest | Laps |
|---|---|---|---|---|---|---|
| First rules | 96 | 6.1 / 12.1 / 20.1 | 38 % | 62 % | 456 s | 2.9 / 2.6 |
| **New rules, default settings** | 96 | 5.6 / 10.3 / 13.9 | 40 % | 83 % | 335 s | 2.0 / 1.8 |
| **New rules, a loaded train waits at D** | 96 | **2.2 / 6.7 / 9.5** | **75 %** | 92 % | 127 s | 2.1 / 2.0 |

| New rules, a loaded train at D, and `right_of_way.py` changed in the measuring tool only | Beers | Minutes | Never stands | 60 s or less | Longest | Laps |
|---|---|---|---|---|---|---|
| Proposals 1 to 3 below | 64 | 2.0 / 2.2 / 7.7 | 91 % | 100 % | 32 s | 2.4 / 2.5 |
| Proposal 4 below | 63 | 2.1 / 6.4 / 9.3 | 95 % | 100 % | 46 s | 2.3 / 2.3 |
| **Proposals 1 to 4** | 64 | **2.0 / 2.2 / 2.2** | **100 %** | 100 % | 2 s | 2.4 / 2.7 |

- With proposals 1 to 4 the control program does what the map page shows: 1.5 / 2.3 / 4.9 min, 98.4 % without waiting for a long train.
- The tables leave out one more set of starting places that was also run with the final code. With it, proposals 1 to 4 give
  96 beers, 2.0 / 2.2 / 4.6 min, 98 % that never stand and a longest stand of 46 s, and proposals 1 to 3 a longest stand of 63 s.
  The other rows change little.
- **Without them one beer in four still stands**, and the slowest tenth takes 6.7 min or more in place of 2.2. The new rules of the planner
  alone cannot make up for that.
- With the default settings the times are only a little better than before, because nothing waits at D: that way alone takes about 5 min.
- Four orders at once, 60 to 64 beers each: first rules 13.8 / 24.2 / 31.2 min, new rules with a loaded train at D 8.3 / 16.0 / 24.0,
  with proposals 1 to 4 as well 5.7 / 13.0 / 18.7. The map page has 5.0 / 11.5 / 16.1.
- The price of the new rules is laps, as on the map page: about 2 per hour in place of about 3.
- One plan takes about 0.1 s on a desktop computer that was busy with other work, at most 4.4 s. It was not measured on a Raspberry Pi 5.

## Proposed changes to right_of_way.py, for the owners

Nothing in `right_of_way.py` was changed. The planner knows its rules and plans around them. The block, the turnout and the IR foul
check stay as they are in every proposal; they are what keeps the trains apart. All seven were checked again with the new planner:

| | Proposal | Still needed? |
|---|---|---|
| 1 | No overtaking, passing places | **Yes, for beer.** Together with 2 and 3 the largest gain |
| 2 | No overtaking, branches | **Yes, for beer** |
| 3 | The rank of a beer train off a delivery | **Yes, for beer** |
| 4 | Who gives way when two trains meet | **Yes, for beer**, and wider than before |
| 5 | The way asked for | Not for beer. It makes the question to `plan()` simpler |
| 6 | Length | Not for beer. **Needed before a long train runs on a real track** |
| 7 | One block at a time | **No longer needed.** Can be dropped |

Decide 1 to 3 together: only the overtaking rules (1 and 2) or only the leaving order (3) changed brought no clear gain in shorter tests.

1. **No overtaking, passing places.** A train waits when one going the same way stands anywhere in the passing place
   ahead, also on the other track. A beer train standing by at loading therefore closes the bypass at the fridge, and a long
   train that rests closes the track beside it. *Proposed:* with a plan, a train may go into the free track of a passing place.
2. **No overtaking, branches.** A train also waits for a train on a branch it does not take. Example: one in the lounge loop
   stops a freight train on its way to the kitchen. *Proposed:* look only along the way the train will take.
3. **A beer train off a delivery ranks as freight** (owner, 2026-12-12; D-312). Of two trains side by side the higher rank leaves first.
   The ranking changes the moment an order comes, and the trains can then lock each other in. So an order sometimes may not go to
   the train that stands at loading. *Proposed:* the rank stays as it is, but with a plan the plan says who leaves first.
4. **Meets.** A decided meet never flips (owner, 2026-12-11), so a beer given out during a meet still gives way. New: an empty beer
   train ranks as freight, and between equal ranks the lower loco number gives way, which is the beer train. So it stands on
   its way to the fridge until a freight train has passed. *Proposed:* with a proven plan, the plan says who gives way; without one, the rules of
   today.
5. **The way asked for.** `plan()` picks the next block itself. *Proposed:* an optional wanted block for each train. Today
   the planner asks as if the turnouts already stood right; the IR foul check applies all the same.
6. **Length.** A passing place is chosen without regard to train length, and a train is taken to cover its block and the
   one behind. The long trains cover up to five. *Proposed:* give `Train` its length, and all blocks it covers.
7. **One block at a time.** The planner asks for the blocks one after the other. Since it asks only as far ahead as a train needs to
   brake, this costs nothing any more.

## Before it can be used on a real layout

- Measured lengths of blocks and trains, and a speed table for each loco. None are in the repository.
- Detectors in every block and an IR foul sensor at every turnout. Without them everything holds, as it should.
- A reader or lift beam at every loading and delivery place. Without it a train never counts as arrived.
- A reversing test for each beer locomotive, and a drive side that sets the direction of a standing train and reports it.
- **A stop point at the end of each block that the drive side holds by itself**, for example a detector there. Without it
  a train that is faster than its speed table can run into the next block. This is a condition, not an improvement.
- Turnouts that report how they stand.
- A place to run it outside the Throttle window: that window has the EMERGENCY STOP button, which must never wait for a plan.
- The owner's approval of the design that connects it to `dispatcher.py`.

## Try it

`python -m services.pi_services.traffic_planner --layout kitt/layouts/oval-4x8 --snapshot FILE.json`

The file holds `lengths_mm` (block to length), `trains` (`name`, `cab`, `kind`, `length_mm`, `head` as `[block, true]`),
and, if known, `occupancy`, `turnouts`, `ir_clear`, `halt`, `blocked` and `orders`. Without lengths it says which are missing.
`--fixed-routes`, `--no-rest` and `--loaded-at D` change the settings.
