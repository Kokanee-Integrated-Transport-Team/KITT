# The simulator without a browser: short instructions

It runs the train logic of the live map (`page.html`, md5 96d3e613, frozen copy of `map-live/index.html`) in Node.js. The logic is taken from the page by a script. Nothing is retyped and nothing is drawn.

## Use

    cd C:/Users/Matthew/Ron/out-2026-12-24/optimization
    set N=C:/Users/Matthew/Ron/tools/node/node.exe

1. Write a run list, for example `t1.py` or `modes.py` (they use `lists.py`).
2. `%N% sim/run.js runs/LIST.json runs/LIST.jsonl` runs what is missing. Start it in the background. Stop and start it as often as you like.
3. `python tab.py runs/LIST.jsonl [text]` prints one line per set-up and demand. `--same` uses only the mixes and seeds that all set-ups have.
4. `python count.py` counts all runs, beers and simulated hours so far.
5. `%N% sim/trace.js runs/LIST.json "RUN ID" 0 600 10` prints where the trains are, here from 0 to 600 s, every 10 s.

- **Processor:** low priority, 4 to 16 workers, as many as there are free threads. `--workers 8` fixes the number, `--max 12` caps it, `--seconds 80` stops after that time.
- **A run that takes too long** (300 s, or `cap` in the job) is stopped, written to `LIST.jsonl.timeouts` and repeated, up to 4 times with double the limit. What is still missing is printed at the end.
- **Results of two versions of the simulator are never mixed** (`LIST.jsonl.code`).
- Same set-up and same seed give the same result, in any order.

## A set-up

| Setting | Values |
|---|---|
| `phase` | 1, 2, 3 |
| `mode` | `''` dispatcher, `'set'`, `'random'`, `'random0'` (random with block safety alone) |
| `beers` | 1, 2 or 3 beer trains. The page allows 1 in Phase 1, 2 in Phase 2, 3 in Phase 3 |
| `load` | `'A'`, `'AA'` (second elevator at A, on the bypass), `'Creston'`, `'both'`, `'AA+Creston'` |
| `act` | unloading places in use, letters of `b c d n` |
| `can` | `'D'` a loaded can waits at D (page), `'no'`, `'all'` a loaded can waits on every beer train that stands by |
| `rest` | 1 long trains rest in turn (page), 0 never |
| `gone`, `add` | track pieces out: `WQ WB NS SS CR NL`; added: `S2 TB TS CO` |
| `show` | `'track'` with `add: S3, CO, A2` = the New track proposal; `'next'` = rules and short leg of `map-next` (not final) |
| `loadS`, `unloadS` | stop times in seconds (30 and 30) |
| `fix` | 1 = cure for a fault of the page's planner, see below. Use 1 for layout comparisons, 0 for "as the page is now" |
| `pars` | settings of the planner |

- **Directions** (`mix`): Phases 1 and 2 `>` clockwise or `<`; Phase 1 also `><` and `<>` (BEER-01 against FREIGHT-01). Phase 3 one sign each for BEER-01, BEER-02, FREIGHT-01, PASS-01, BEER-03.
- **Demand:** `one` (n orders one after the other, the next one 8 to 18 min after the delivery), `burst` (n at once), `rate` (orders at random moments, perH per hour), `full` (always that many open: the most a layout can carry), `idle` (no orders).

## A fault of the page's planner, found with this simulator

- With several orders open, two beer trains can run round and round the wellness room for hours and never load. No red signal, no touching, no error message.
- **Cause:** the search remembers where all trains stand, but not which one has already loaded or delivered. It throws good plans away as doubles.
- **Cure:** one more item in that memory. `fix:1` puts it in. The helper of `map-next` found and cured the same fault independently.
- The live map still has the fault.

## The three ways of running

- **Set routes.** Every train keeps its line and direction, and the long trains run laps without a rest. A train goes on when the next stretch is free and no jam can follow; nobody plans ahead in time.
- **Random routes.** A train without a task draws its way at every turnout. A beer train with an order heads for its place, step by step, as the page did before the dispatcher.
- **Dispatcher.** The page as it is: in Phase 3 it plans about 10 minutes ahead for all trains together and puts beer first. In Phases 1 and 2 it is a simpler rule: the freight train waits outside the way of a beer, or runs on ahead of it.

What I had to build, because the page has no true version of it:
- **Set routes, Phase 3:** the page's Fixed routes button still plans ahead. Here the button is pressed, the planner is off, and the page's older step-by-step logic decides. Long trains may not leave their line at all. They still take whichever track of a passing place is free.
- **Set routes, Phases 1 and 2:** no giving way to a beer. The waiting beer train uses the main track at A, all other trains the bypass.
- **Random routes, all phases:** new. A drawn way is kept until the train has it, or drawn again after 30 s. Long trains never take the small wellness loop: they do not fit there.
- **Random routes keep the rule "no move that can end in a jam".** With block safety alone the trains lock up for good in Phase 3 (`random0`, 28 of 32 test runs).

## What a result line holds

- `b`: one entry per delivered beer = place, order to delivered (s), standing behind a long train or without a plan (s), longest such stop, longest stop of any kind, all standing, wait for a beer train, loaded after, train.
- "Not held" in the table = less than 3 s behind FREIGHT-01, PASS-01 or a missing plan.
- `t`: per train metres, seconds standing, and for the long trains `full` laps (offices, kitchen and wellness room in Phase 3; kitchen and wellness room in Phase 2), `w` passes through the wellness room, `o` offices, `k` kitchen.
- Scale kilometres = metres times 87, divided by 1,000.
- `undel`, `dead`, `late`: orders not delivered, all trains stuck, an order open for more than 60 min (120 min with several orders).
- `red`, `touch`, `own`: red signals passed, trains touching, a train on track set aside for another. All must be 0.

## Speed, measured with the processor at 100 % by other work

- The same 96 single orders of Phase 3, four at a time: Edge 24 and 36 s, Node 33 and 29 s (two tries each). All 96 delivery times were the same. **Run for run there is no clear gain:** it is the same code in the same kind of engine.
- The gain comes from the way of running: no browser windows, up to 16 threads that step back for other programs, long runs that need no watching, and several orders in one run instead of a new warm-up for each beer.

## Checks

- `%N% sim/selftest.js` (about 5 to 10 min; `quick` leaves out the comparison with the page). Must end with ALL GOOD.
- `python prooflist.py`, `python proof_page.py 5`, `%N% sim/proof_node.js`: the comparison with the real page in Edge.
- Building again: `python build.py sim`. Changes go into `switches.py`, never into `sim/core.js`.
