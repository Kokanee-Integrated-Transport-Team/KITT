# 111 Edge Cases: Many Orders at Once: sources

New page, 27 December 2026, for host mark p37 ("EDGE CASES", on "What if somebody orders 24 beers at once?"). NS = night-shift/SUMMARY.md and README.md on branch coordination at commit 1b57cb08, summary written 2026-12-28 01:47 UTC (18:47 Vancouver, 27 December); NSR = night-shift/results/rush-24-7.rush.json at the same commit (finished; updated 2026-12-27 23:34 UTC). Revised after the Fable check of 27 December: the round 49 figures (22:46 UTC files) replaced by the final ones. LM = origin/main docs/link-monitor.md; TP = origin/main docs/traffic-planner.md.

| Fact on the page | Source |
|---|---|
| 24 cans, one full fridge as designed; capacity not decided | fact sheet E row "Can track: 24 cans on one zig-zag track", DESIGNED; E conflict C20 (not decided) |
| Queue: special guests first, then first come, first served; 1 to 24 beers per order | LM "Special guests first", "Order beer" |
| One order served at a time (one fridge, one elevator) | LM "Live queue", Beer trains bullet |
| More than the fridge holds: only 1 beer may queue, partial order, big-order question; delivery never waits for the answer; no stock limit until fridge sensors are commissioned; an order the fridge runs out on waits for a restock | LM "Fridge rules", "Big-order question" |
| Planner: order to the train that delivers first by a whole plan; wider search while a beer is on order; long trains no lap unless stood 25 min | TP rules table `choose_by_plan`, `beam_open`, `laps_wait` |
| Right of way block by block; refusal holds the train and causes a new plan | TP "Order of control" |
| Not reconciled: queue one order at a time; simulation runs 2 or 3 beer trains | LM (as above) against NSR set-ups (2 and 3 trains); coordinator's reading |
| Chart: middle beer delivery time for 2 and 3 trains, 1 to 6 cars, lifts as designed and "unloading takes all cans at once" (24 values); labels 41.0 (2 trains, 1 car, lifts as designed) and 22.1 (3 trains, 3 cars, all cans unloaded at once) | NSR table, field `middle_min`, final values, read into page.py by script |
| 2688 runs, 0 unsafe; not delivered: 3 trains 1 car lifts as designed 6 of 2688; 3 trains 1 car all cans at once 11 of 2688; 2 trains 1 car all cans at once 5 of 2688; every other set-up 0 | NSR `runs`; table `unsafe`, `not_delivered`; beers per set-up 112 runs x 24 = 2688 (table `beers` counts delivered beers) |
| Middle 22.1 to 41.0 min; slow tenth 37.4 to 74.2 min | NSR `middle_min` 22.13 to 40.97, `slow_tenth_min` 37.4 to 74.22 (minimum and maximum over the 24 set-ups) |
| 24 beers at once: finished, round 112 of at most 112; a day at the office: finished, round 140 of at most 140 | NS lines 54, 95 |
| Phase of the 24-beer case not named in the result file | NSR (no phase or layout field); NS README |
| Phase 1 (one beer train): 24 at once not simulated | NSR has 2 and 3 trains only; host: only one beer train in Phase 1 (decisions.md D-810) |
| Office day: orders per hour 0.5 to 12 from 10:00 to 22:00 (assumed); 2 beer trains middle 2.3, slow tenth 9.4 min; 1 train 7.9 and 36.8 min | NS README ("Assumed office day"); NS lines 95 to 98, "A day at the office", job compare-week-7, version ee499000-97e9, finished (set-ups "2 beer trains, stops 30 s" and "1 beer train") |
| Special guest goes ahead of every open order, never ahead of a started one | LM "Special guests first" |
| A cancelled beer is still delivered; no can returns to the fridge | host marks p10; computed task (host decision of 27 December) |
| An order goes only to a beer train nobody is driving; with both driven it waits | LM "Live queue", Beer trains bullet |
| "Middle": half the beers are faster; "slow tenth": one in ten is slower | NS README "What is in the reports" |
| "All cans unloaded at once" is a simulation option, not a designed unloader | NSR set-up names ("unloading takes all cans at once" against "lifts as designed") |
| Why: number of beer trains and cars sets siding lengths | host request of 25 December (decisions.md D-810: "how this effects siding lengths, possible layouts, cost, time") |
