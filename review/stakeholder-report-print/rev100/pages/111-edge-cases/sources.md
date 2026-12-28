# 111 Edge Cases: Many Orders at Once: sources

New page, 27 December 2026, for host mark p37 ("EDGE CASES", on "What if somebody orders 24 beers at once?"). NS = night-shift/SUMMARY.md and README.md on branch coordination, summary written 2026-12-27 22:46 UTC; NSR = night-shift/results/rush-24-7.rush.json (same time). LM = origin/main docs/link-monitor.md; TP = origin/main docs/traffic-planner.md.

| Fact on the page | Source |
|---|---|
| 24 cans, one full fridge as designed; capacity not decided | fact sheet E row "Can track: 24 cans on one zig-zag track", DESIGNED; E conflict C20 (not decided) |
| Queue: special guests first, then first come, first served; 1 to 24 beers per order | LM "Special guests first", "Order beer" |
| One order served at a time (one fridge, one elevator) | LM "Live queue", Beer trains bullet |
| More than the fridge holds: only 1 beer may queue, partial order, big-order question; delivery never waits for the answer; no stock limit until fridge sensors are commissioned; an order the fridge runs out on waits for a restock | LM "Fridge rules", "Big-order question" |
| Planner: order to the train that delivers first by a whole plan; wider search while a beer is on order; long trains no lap unless stood 25 min | TP rules table `choose_by_plan`, `beam_open`, `laps_wait` |
| Right of way block by block; refusal holds the train and causes a new plan | TP "Order of control" |
| Not reconciled: queue one order at a time; simulation runs 2 or 3 beer trains | LM (as above) against NSR set-ups (2 and 3 trains); coordinator's reading |
| Chart: middle beer delivery time for 2 and 3 trains, 1 to 6 cars, lifts as designed and "unloading takes all cans at once" (24 values) | NSR table, field `middle_min` (values as at 22:46 UTC 27 December; job still running) |
| 1173 runs, 0 unsafe; 3 trains with 1 car: 6 not delivered of 1152 | NSR `runs`; table `unsafe`, `not_delivered`, `beers` |
| Middle 22.0 to 41.6 min; slow tenth 37.0 to 74.4 min | NSR `middle_min`, `slow_tenth_min` (minimum and maximum over the 24 set-ups) |
| Job running, round 49 of at most 112 | NS "Now", "24 beers at once" |
| Phase of the 24-beer case not named in the result file | NSR (no phase or layout field); NS README |
| Phase 1 (one beer train): 24 at once not simulated | NSR has 2 and 3 trains only; host: only one beer train in Phase 1 (decisions.md D-810) |
| Office day: orders per hour 0.5 to 12 from 10:00 to 22:00 (assumed); 2 beer trains middle 2.4, slow tenth 9.8 min; 1 train 8.6 and 40.7 min | NS README ("Assumed office day"); NS "A day at the office", job compare-week-7, version ee499000-97e9, running |
| Special guest goes ahead of every open order, never ahead of a started one | LM "Special guests first" |
| A cancelled beer is still delivered; no can returns to the fridge | host marks p10; computed task (host decision of 27 December) |
| An order goes only to a beer train nobody is driving; with both driven it waits | LM "Live queue", Beer trains bullet |
| "Middle": half the beers are faster; "slow tenth": one in ten is slower | NS README "What is in the reports" |
| "All cans unloaded at once" is a simulation option, not a designed unloader | NSR set-up names ("unloading takes all cans at once" against "lifts as designed") |
| Why: number of beer trains and cars sets siding lengths | host request of 25 December (decisions.md D-810: "how this effects siding lengths, possible layouts, cost, time") |
