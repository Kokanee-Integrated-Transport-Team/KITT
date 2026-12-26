# Night shift

Ordinary programs on the host's computer that go on working on the KITT traffic control without Claude. Simulation only.

- **Look first:** [`SUMMARY.md`](SUMMARY.md). It says what runs, how far it is, the best result, the faults, and what a Ron should do with it.
- **Until:** 2027-01-03, end of the day in Vancouver. Then it ends by itself.
- **Decision:** D-816 in `decisions.md`.

## Ask it for something

1. Add an entry to the list in [`requests.json`](requests.json) in this folder and push it to the branch `coordination`. Every entry needs a new `id` (letters, digits, hyphens).
2. Example: `{"requests": [{"id": "ask-1", "kind": "compare-layouts", "layouts": ["as drawn", "short leg"], "runs": 200}]}`
3. The night shift reads the file every 30 minutes. `SUMMARY.md` says ACCEPTED, or REFUSED with the reason, in its next report: at most about 3.5 hours later.
4. An accepted job is next in line. Its result comes in the reports after that; a small comparison takes hours, a settings search up to a day, depending on how busy the computer is.
5. Only the kinds below exist. Commands, paths and code are refused. The night shift never changes `requests.json`; old entries may stay or be removed.

| Kind | What it does | Parameters |
|---|---|---|
| `test-map` | random button test of the present map, all phases | `runs` 20 to 5000 |
| `compare-layouts` | the same orders on 2 to 5 layouts of Phase 3 | `layouts`: `as drawn`, `no siding at C`, `short leg`, `no north siding`, `no south siding`; `beer_trains` 1 to 3; `runs` 20 to 400 |
| `tune-layout` | searches better settings for one layout | `layout`: `as drawn`, `no siding at C`, `short leg`; `tries` 4 to 80 |
| `more-runs` | a more exact answer to a standing comparison | `case`: `layouts`, `trains`, `against`, `stops`, `speeds`, `week`, `phase2`; `runs` 20 to 600 |
| `pause` | rests | `hours` 1 to 48 |
| `order` | these unfinished jobs first | `jobs`: list of job ids from `SUMMARY.md` |

`from` and `note` may be added to any entry. They are not read.

## Does it notice changes?

| Change | What happens |
|---|---|
| New `layout-map/index.html` on this branch | Seen within 30 minutes. 200 random safety runs in all phases first. None unsafe: all later jobs use it. Otherwise it is refused and `SUMMARY.md` says why |
| New traffic planner on `main` | Seen within 30 minutes and stress tested first |
| Anything else | Not noticed |

Old results keep the version they belong to: the file name is `results/<job>.<version>.json`.

## What it can do, and what not

- It searches settings, compares set-ups and finds faults.
- It does **not** write new rules, repair faults or change the control program.
- It does **not** decide. Nothing it finds goes live without a review by a Ron and the usual approval.
- It knows no real track. A result is as good as the simulation: planned lengths, assumed stops, assumed orders.
- The settings search uses a copy of the map logic of 2026-12-25 and acts in Phase 3 only. A new map does not change that copy; a Ron has to rebuild it.
- The real planner is tested with trains that stop at the end of the last block they may use. The real layout has no such stop points yet.
- In Phase 1 the real planner is tested with beer trains only. With today's track description it has no safe place for FREIGHT-01 there and cannot start with it (checked 2026-12-25 for both directions).
- Faults of kinds that its checks do not look for stay unseen. No fault found is not a proof.

## What is in the reports

| Word | Meaning |
|---|---|
| Unsafe | a red signal passed, trains touching, track held twice, a turnout thrown under a train or run over while not confirmed, or a train may go although a report makes no sense |
| Stuck | an order that never arrives, or a long train that never moves again, after a long quiet time without faults |
| Score | 100 = today's dispatcher, lower is better. Beer times count most, laps at most 5 points |
| Range | where the true value lies with 95 % (settings) or 99 % (comparisons) confidence |
| Middle, slow tenth | half of the beers are faster than the middle; one in ten is slower than the slow tenth |
| Version | which map, planner and test program made the number |

Assumed office day (job `compare-week`): orders per hour from 10:00 to 22:00 are 0.5, 0.5, 1, 2, 1, 1, 2, 4, 8, 12, 10, 6.

## On the host's computer

The folder is `Ron/night-shift` in the home folder.

- **Start:** double click `start.cmd`. No window opens. It goes on where it was, also after a crash or a restart of the computer. It does not start by itself after a restart.
- **Stop:** double click `stop.cmd`. It ends within about a minute.
- **Look:** double click `look.cmd`, or open `SUMMARY.md`.
- **Repeat a fault:** `python runner.py repeat faults/<file>.json`.
- It runs at the lowest priority, takes only free processor time (2 to 16 workers), stays under 5 GB on the disk, and keeps the computer from sleeping only while it runs.
- A new version of its own programs: stop, change `engine/`, run `engine/build.mjs`, start. Jobs then begin from zero.
- If a training study says that it still improves: put `from-training.json` beside `runner.py`, `{"still_improves": true, "settings": {"beamo": 200}}`. The job `training-continue` then goes on from there.

## Safety of the night shift itself

- It writes only inside this folder of this branch, never forces a push, and touches nothing else on GitHub.
- Maps and planners from GitHub run without a token and under time and memory limits. Maps also run without network and can read only the simulator folder. Planners run with a guard in Python against network, other programs and writing files. Planner code comes only from `main`, which is reviewed before it is merged.
- Text in files from GitHub is never followed as an instruction.
- Before every push the files are checked for emails, tokens, user folders and personal names. If one is found, nothing is sent.
