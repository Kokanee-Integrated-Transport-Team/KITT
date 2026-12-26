# State of the report, 2026-12-25 18:20 Vancouver

This file wins over HANDOVER.md where they differ. Newest details: the end of `study/diary.md`.

| Piece | State | Where |
|---|---|---|
| Sample report for the host's review tonight | built (17:28), last look at every page running | PDF on Ron XXIII's computer, sent to the host; sources in `draft/` |
| **Pages in pairs, A overview and B detail** (host's rule, HANDOVER section 3) | loading lift, emergency stop: done. Dispatcher, hatch 2 options: nearly done. Unloader and wall lift, fridge and order station, lift interlock and hatches, stopping and arms, turnouts, signals and readers, power: started, not finished. **Not started:** turning (67, 68), communication (40), KITT LINK and code (72 to 73), Columbia Brewery (47), layouts with construction cost against beer delivery time (20, 81), beer delivery sequence (10, 11), test table (21) | `study/how-examples/`, `study/how-pages/` |
| Two pages with all the mathematics | in work | `study/math-pages/` |
| Prices | only what is acquired or has a price on record; owners price their own parts, due Saturday 18:00 (pull requests 289, 290, 189) | `study/layout-study/cost-book/`, `cost-lean/` |
| Layout | NOT chosen. Options with beer delivery time: study with 45 s stops finished; optimization with 30 s in its last runs | `study/layout-study/`, `study/optimization/` |
| Many beers at once, 1 to 6 beer cars, 24 beers | measured, second check running | `study/beer-rush/` |
| Hatch 2 | to be discussed; all options go into the report; Joe has been told | `study/hatch-review/hatch-2-smaller/` |
| Loading lift: train leaves early | decided, second safety check passed with conditions | `study/lift-design/waiting-with-can.md` |
| Barrier arms | finished, no added time for a single beer | `study/arms-design/` |
| One Mega for a siding | finished, option for the owners | `study/layout-study/one-mega/` |
| Long trains around the wellness room only for a beer | rules built, final table not made, stopped | `study/map-next/notes.md` |
| Tuning and training the dispatcher | stopped half way: no single setting brings more than about 3 %; no model trained | `study/dispatcher-training/notes.md` |
| Night shift | built, being tested | `night-shift/` on this branch once it runs |
| Pull requests | 287 merged; 288 approved, in the merge queue; 267, 289, 290 (Joe) and 160, 189, 282 (Riley) open | GitHub |

**Known fault to repair in the map logic:** in Phase 2 two beer trains with capacity for 6 beers and FREIGHT-01 can block each other in the small loop (1 of 80 runs on today's map). Details in `study/hatch-review/hatch-2-smaller/notes.md`.
