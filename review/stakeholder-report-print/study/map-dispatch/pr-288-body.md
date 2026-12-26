# Traffic planner: plans ahead for all trains, beer first (dry run only)

**Dry run only.** This code plans and prints. It opens no port, sends no command, throws no turnout, and nothing starts it by itself. `right_of_way.py` and `dispatcher.py` are not changed.

## What

- `services/pi_services/traffic_planner.py`: plans all trains together. For each train it gives go or hold with the reason, the next reservations with times, the speed, and the turnouts wanted.
- Two modes: "Dispatcher picks routes" and "Fixed routes". Beer goes first in both.
- Every move is asked of `right_of_way.py`, block by block. A refusal holds the train and causes a new plan.
- `docs/traffic-planner.md`: how it works, the switches, the numbers, what is missing before real use, and the proposed changes to `right_of_way.py` for the owners.
- Tests, a small simulated railway, and planned test data of the full-size layout. That data is marked as not built.

## New in this update: the rules of the improved map page

Each rule is a setting:

- A beer train that stands may leave **either end first**. Only for a locomotive reported as tested for reversing, at 20 scale mph at most. The planner asks for the new direction, and the train holds until its report shows it. No locomotive is marked as tested today.
- An order goes to the train that delivers first by a whole plan. The search is wider while a beer is on order.
- The long trains take turns: one runs a lap, the other rests in a siding. None begins a lap while a beer is on order. Can be switched off.
- One loaded beer train waits at the Port of Vancouver (D). **Off by default.**

Faults of the first version found and fixed on the way:

- The search forgot the track under the tail of a long train.
- A beer train a few centimetres off its lift could wait there for ever. It now creeps on until the lift beam sees it.
- The block behind a long train stayed reserved too long.

Found and fixed in the final safety review (head 9e532554), each with a test:

- An unreadable report of the trains made the planner stop with an error. Now every train holds, with the reason.
- A report that right of way cannot read did the same before the first plan. Now it is a halt and every train holds.
- A long train reported as running car first could be told 30 scale mph. Now 20 at most for any train.

## What it brings (simulated only)

One order, four trains, all 16 mixes of directions. Minutes from order to delivery: middle / 90 % under / worst.

| | Beers | Minutes | Never stands | Longest stand |
|---|---|---|---|---|
| First rules | 96 | 6.1 / 12.1 / 20.1 | 38 % | 456 s |
| New rules, default settings | 96 | 5.6 / 10.3 / 13.9 | 40 % | 335 s |
| New rules, a loaded train waits at D | 96 | 2.2 / 6.7 / 9.5 | 75 % | 127 s |
| The same, with proposals 1 to 4 for `right_of_way.py` | 64 | 2.0 / 2.2 / 2.2 | 100 % | 2 s |

- With one more set of starting places, left out of the table at first, the last row is 96 beers: 2.0 / 2.2 / 4.6 min, 98 % never stand, longest stand 46 s.
- The price is laps: the long trains run about 2 per hour in place of about 3.
- **The full gain needs a decision of the owners on `right_of_way.py`.** The last row was measured with those rules changed in the measuring tool only.

## The seven proposals for `right_of_way.py`, checked again

| | Proposal | Still needed? |
|---|---|---|
| 1 | No overtaking, passing places | Yes, for beer |
| 2 | No overtaking, branches | Yes, for beer |
| 3 | Rank of a beer train off a delivery: with a plan, the plan says who leaves first | Yes, for beer |
| 4 | Meets: with a plan, the plan says who gives way | Yes, for beer |
| 5 | The way asked for | Not for beer, makes the question simpler |
| 6 | Train length | Not for beer, needed before a long train runs on a real track |
| 7 | One block at a time | No longer needed |

- 1 to 3 belong together: changing only a part of them brought no clear gain in shorter tests.
- The occupied-block rule, the turnout check and the IR foul check stay as they are in every proposal.

## How it was tested

All in simulation:

- 47 stored cases from the final map page give the same movements, order and times (to 0.01 s). 86 more fresh cases as well.
- New tests for each rule and its switch, and one that compares the first rules with the new ones.
- All tests of the earlier safety review still pass.
- 696 simulated runs of the final code and 29 with random faults, orders and settings: no two trains on the same stretch, no turnout thrown under a train, no train over a turnout that was not confirmed, no locomotive car first without its test or too fast.
- CI runs all tests of the project on Linux with Python 3.11.

## What is not tested, and what it cannot do yet

- Nothing was tried on real track or with real detectors.
- **It needs a stop point at the end of each block that the drive side holds.** The simulation takes that for granted. Without it, 7 of 8 runs with speeds wrong by 30 % ended unsafe, and 1 of 8 with 5 % (measured with the first version).
- It needs a reader or lift beam at each loading and delivery place, and a drive side that can change the direction of a standing train and report it.
- On the test oval everything would hold today: no measured lengths, no IR foul sensors at the turnouts, and most blocks have no detector.
- Planning time on a Raspberry Pi 5 was not measured. On a busy desktop computer it was about 0.1 s on average and up to 4.4 s.
- It is not connected to `dispatcher.py` or the Throttle window. That needs its own design and the owner's approval.
- In Fixed routes a chosen line can leave a beer no way at all. Then every train holds, and one sentence says which line to change.
- Long trains are never turned. They need the two reversing districts, which are designed on paper and not built.

## For the owners to decide

- Proposals 1 to 4 for `right_of_way.py`.
- Beer or laps: may the long trains rest?
- May a loaded can wait on a train at D? It gets warm slowly.
- Which locomotives may run car first, after their reversing test.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

