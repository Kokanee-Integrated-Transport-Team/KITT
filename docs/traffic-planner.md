# Traffic planner

Status: code and tests, **dry run only**. It plans and prints. It opens no port, sends no command, throws no
turnout, and nothing starts it by itself. Every number here comes from a simulation. Nothing was tried on a real layout.

## What it is for

- Plan ahead for all trains together: who goes where, in which order, when, and how fast.
- A beer waits for no train that could have kept out of its way.
- Trains run full laps. On the planned full-size layout (Phase 3) the aim is two trains each way.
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

Out (`Proposal`, plain data, `as_dict()` for a screen or a log), for each train:
- go or hold, and the reason in plain words;
- the next reservations with their times;
- the speed in scale mph, and the speed step when the loco has a measured speed table (otherwise none, never a guess);
- the turnouts wanted.

The exact position of a train is never an input. Between two detections it is an estimate. It is used for times and
speeds, and never to let a train go. Track behind a train is given back only when its detectors are clear and the
estimate also says that the tail is past, so one dead detector does not give away track under a train.

Which train a detector shows (`covers`) is worked out by the occupancy engine. The planner takes it as given.

## Two modes

- **Dispatcher picks routes**: it may change the line, the siding and the path, and turn a beer train at the wye while
  no beer is on order. It says when a train leaves its line and when it is back.
- **Fixed routes**: every train keeps its line and direction. The planner still plans times, meets and the track of a
  passing place. If a line holds up a beer by more than a minute, one sentence names the train and the change that would solve it.

Beer goes first in both. Long trains are never turned by the planner: on the real layout they can turn only with the two
reversing districts, which are designed on paper and not built.

## When something is wrong

| What happens | What the planner does |
|---|---|
| A train is late | plans again, and lets others go first where the track allows |
| A train is stopped by hand | the others keep out of its way; the order stays free of deadlock |
| Speed wrong by up to 30 % | who goes first depends on detections, not on times. **It needs a stop point at the end of each block**, see below |
| A block ahead becomes unknown or occupied | the train stops before it, or on the turnouts if it is already there |
| A turnout is not confirmed | the train waits before it |
| A train is missing from the reports | every train holds until it is back, or a person says it was taken off (`removed`) |
| A report makes no sense (a place that does not exist, a length of 0, two trains with one address) | every train holds, with the reason |
| An order makes no sense | that order is left out, with a notice |
| An error in the planner itself | every train holds, with the reason |
| A detection does not come | every train holds until a person says where the train is |
| A train is seen where it has no permission to be | every train holds |
| Right of way refuses | the train holds, the plan is made again |
| No order of movements is found | the last proven one stays in force; after 2 minutes the trains close up as far as right of way allows |

## Tests

- `tests/data/planned-full-size/` is **planned test data, not a built track**. It comes from the KITT map page.
- 29 cases were exported from the page's planner. The Python planner gives the same movements, the same order and the
  same times (to 0.01 s) in all 29. The review added 2 cases with a turn at the wye, also the same.
- The review exported 25 fresh cases: 24 the same. One, with a turn, gave another plan that is also proven. The page's own
  search gives exactly the Python plan when it gets the Python table of jam-free places, so the search is the same and
  the page's table differs in that case. Why was not found.
- What is NOT the same as the page: the rules of `right_of_way.py`, which the page does not have. With them the plans differ.
- `tests/unit/test_traffic_planner.py` covers beer first, all 16 mixes of directions, turning, Phases 1 and 2 both ways
  round, late and stopped trains, wrong speeds, lost detections, no plan, refusals, a long run, both modes and the test oval.
- `tests/unit/test_traffic_planner_faults.py` comes from the safety review: it tries to make the planner do something wrong.
  Most of its tests failed on the first version.
- The simulation stops at once if two trains share a stretch, a turnout is thrown under a train, or a train runs over a
  turnout that is not confirmed for it. None of these happened in the final code.
- **What the simulation takes for granted:** a train stops exactly at the end of the last block it may use. So these runs
  cannot show whether a train would run past its permission. Without that stop, 7 of 8 runs with speeds wrong by 30 %
  ended unsafe, 2 of 8 with 10 %, 1 of 8 with 5 % and none with exact speeds.

### Numbers

One order, four trains, planned layout. 451 runs: all 16 mixes of directions, 5 starting positions, delivery at B
(wellness room) or D (Port of Vancouver). Minutes from order to delivery.

| | B: middle / 90 % under / worst | D: middle / 90 % under / worst |
|---|---|---|
| Trains both ways, dispatcher picks routes | 3.8 / 6.1 / 9.7 | 8.3 / 12.7 / 22.0 |
| Trains both ways, fixed routes | 3.4 / 6.1 / 11.0 | 8.1 / 11.9 / 22.5 |
| The same without `right_of_way` (comparison only) | 2.9 / 4.6 / 7.5 | 6.3 / 10.6 / 19.4 |
| All the same way round, dispatcher picks routes | 9.8 / 14.5 / 14.5 | 12.4 / over 30 / over 30 |
| The same without `right_of_way` (comparison only) | 2.9 / 3.5 / 3.5 | 5.3 / 6.2 / 6.2 |

- These numbers are from before the safety review. 192 of the runs with `right_of_way` were repeated after it: nothing unsafe.
  Trains both ways, dispatcher picks routes: B 3.5 / 5.7 / 9.6 (before 3.6 / 5.8 / 9.7), D 8.5 / 12.8 / 23.4 (before
  8.4 / 12.7 / 22.0). Waiting for each turnout to be confirmed took 1 s in these runs. A real turnout may take longer.
- In 3 runs the beer was not delivered within 30 minutes: all four trains ran the same way round to D. The trains
  kept moving; the beer had to pass D because a long train stood there.
- One plan takes about 0.1 s on a desktop computer, at most 3 s. It was not measured on a Raspberry Pi 5.

## Proposed changes to right_of_way.py, for the owners

Nothing in `right_of_way.py` was changed. These rules hold back a beer without a need for safety, because the block, the
turnout and the IR foul check already keep the trains apart. The planner knows the rules and plans around them. That
costs a beer about 1 to 2 minutes with trains both ways, and 7 minutes with all trains the same way round.

1. **No overtaking, passing places.** A train waits when one going the same way stands anywhere in the passing place
   ahead, also on the other track. A beer train standing by at loading therefore closes the bypass at the fridge.
   *Proposed:* with a plan, a train may go into the free track of a passing place.
2. **No overtaking, branches.** A train also waits for a train on a branch it does not take. Example: one in the lounge loop
   stops a freight train on its way to the kitchen. *Proposed:* look only along the way the train will take.
3. **A beer train off a delivery ranks as freight** (owner, 2026-12-12). The ranking changes the moment an order comes, and
   trains standing side by side can then lock each other in. *Proposed:* a train that already stands side by side with
   another keeps its turn until one of them has left.
4. **A decided meet never flips** (owner, 2026-12-11). A beer given out during a meet still gives way. *Proposed:* the
   planner may ask for a new decision while both trains stand and no turnout has been set for the meet.
5. **The way asked for.** `plan()` picks the next block itself. *Proposed:* an optional wanted block for each train. Today
   the planner asks as if the turnouts already stood right; the IR foul check applies all the same.
6. **Length.** A passing place is chosen without regard to train length, and a train is taken to cover its block and the
   one behind. The long trains need more. *Proposed:* give `Train` its length, and all blocks it covers.
7. **One block at a time.** A long train at 30 scale mph needs about 3.3 m to stop, more than some blocks. *Proposed:*
   allow several blocks in a row. Today the planner asks for them one after the other and slows down when it gets fewer.

## Before it can be used on a real layout

- Measured lengths of blocks and trains, and a speed table for each loco. None are in the repository.
- Detectors in every block and an IR foul sensor at every turnout. Without them everything holds, as it should.
- **A stop point at the end of each block that the drive side holds by itself**, for example a detector there. Without it
  a train that is faster than its speed table can run into the next block. This is a condition, not an improvement.
- Turnouts that report how they stand.
- A place to run it outside the Throttle window: that window has the EMERGENCY STOP button, which must never wait for a plan.
- The owner's approval of the design that connects it to `dispatcher.py`.

## Try it

`python -m services.pi_services.traffic_planner --layout kitt/layouts/oval-4x8 --snapshot FILE.json`

The file holds `lengths_mm` (block to length), `trains` (`name`, `cab`, `kind`, `length_mm`, `head` as `[block, true]`),
and, if known, `occupancy`, `turnouts`, `ir_clear`, `halt`, `blocked` and `orders`. Without lengths it says which are missing.
