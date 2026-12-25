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
speeds, and never to let a train go or to give track back behind it.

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
| Speed wrong by up to 30 % | nothing special: turns on the track depend on detections, not on times |
| A detection does not come | every train holds until a person says where the train is |
| A train is seen where it has no permission to be | every train holds |
| Right of way refuses | the train holds, the plan is made again |
| No order of movements is found | the last proven one stays in force; after 2 minutes the trains close up as far as right of way allows |

## Tests

- `tests/data/planned-full-size/` is **planned test data, not a built track**. It comes from the KITT map page.
- 29 cases were exported from the page's planner. The Python planner gives the same movements, the same order and the
  same times (to 0.01 s) in all 29.
- `tests/unit/test_traffic_planner.py` covers beer first, all 16 mixes of directions, turning, Phases 1 and 2 both ways
  round, late and stopped trains, wrong speeds, lost detections, no plan, refusals, a long run, both modes and the test oval.
- The simulation stops at once if two trains share a stretch, a turnout is thrown under a train, or a train runs past
  its permission. None of these happened in the final code.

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
- A stop point at the end of each block that the drive side can hold.
- A place to run it outside the Throttle window: that window has the EMERGENCY STOP button, which must never wait for a plan.
- The owner's approval of the design that connects it to `dispatcher.py`.

## Try it

`python -m services.pi_services.traffic_planner --layout kitt/layouts/oval-4x8 --snapshot FILE.json`

The file holds `lengths_mm` (block to length), `trains` (`name`, `cab`, `kind`, `length_mm`, `head` as `[block, true]`),
and, if known, `occupancy`, `turnouts`, `ir_clear` and `halt`. Without lengths it says which are missing.
