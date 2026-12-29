# 951 Dispatcher, Pre-Ordering and Traffic: sources

Revised 27 December 2026 for host marks p156 ("MENTION PRE ORDERING HOW IT IS CONTROLLING TRAFFIC"), p158 ("EXPLORE ADDING THE DELIVERY SIDING"), p159 ("replacement not installed" struck). TP = origin/main docs/traffic-planner.md (last change 9e532554); DD = origin/main docs/dispatch-design.md; NS = night-shift/SUMMARY.md and night-shift/README.md on branch coordination (summary written 2026-12-27 22:46 UTC).

| Fact on the page | Source |
|---|---|
| Order of control: planner (order, times, speed, turnouts wanted), right of way, dispatcher, EX-CSB1; planner not connected to step 3, needs its own design and the owner's approval | TP "Order of control"; fact sheet H 5.3 |
| Replacement command station ordered | host marks p13 "ORDERED", p159 struck "replacement not installed" |
| Pre-ordering: each plan gives every train go or hold with the reason, next reservations with their times, speed, turnouts wanted | TP "In and out", Out list |
| A new plan after every order, delay and refusal | TP "When something is wrong" (late train: plans again; right of way refuses: plan made again); 951 old page (order arrives) |
| Order goes to the train that delivers first by a whole plan, not the nearest; wider search while a beer is on order | TP rules table `choose_by_plan`, `beam_open` |
| Each plan names the beer train that should get a can ahead of any order | TP "For all trains: the beer train that should get a can ahead of any order (`load_ahead`)" |
| Long trains: no lap while a beer is on order unless stood 25 min; 30 scale mph; track only as far ahead as needed to brake; take turns, a lap at most every 15 min, the other rests in a siding | TP rules table `laps_wait`, `long_top`, `late_claims`, `lap_every` |
| Right of way: refusal holds and causes a new plan; turnout passed only when confirmed set and IR foul sensor clear | TP "Order of control" bullets |
| Schematic of the order of moves: drawn by the coordinator from the rules above; no times | TP rules; labelled "schematic: the order of moves, not simulated times" |
| Reading of "pre ordering": the planner fixing the order of all moves ahead and naming the train that takes a can ahead of an order | coordinator's reading of host mark p156 (arrow to "It looks ahead"); to confirm |
| Simulation table (one order, four trains, 16 direction mixes; minutes middle / 90 % / worst; laps freight / passenger) | TP "Numbers" tables |
| Loaded beer train waits at E, the offices: off; for the owners (the planner code names this place D; the report letter is E, D-826 item 2) | TP rules table `loaded_at`; "whether cans may wait on a train at D ... are for the owners to decide" |
| Phase 1: freight with no rest 1.9 min middle, 5.2 min slow tenth, freight 19 scale km/h; rest 600 s 1.7 and 5.3 min, freight 6 scale km/h | NS "Phase 1, FREIGHT-01 against BEER-01", job compare-against-7, version ee499000-97e9 |
| Freight laps without a break; trains pass only at A; A to B one train at a time | host decision of 25 December (decisions.md D-807, map v42); sample page 158 |
| Delivery siding at B: to explore; not simulated yet; reading of the note (a beer train stands at B off the line) to be confirmed; what the siding is for: not known, host | host mark p158, words only ("EXPLORE ADDING THE DELIVERY SIDING", at B); the marks log records no sketch at p158, so the dashed line is the coordinator's reading, not a drawn source (Fable check of 27 December) |
| Real planner: Phase 1 track description has no safe place for FREIGHT-01; tested with beer trains only | NS README "What it can do, and what not" (checked 2026-12-25 for both directions) |
| Dispatcher: command gate; dry run; states; live mode starts HALTED; partial write never retried (second START could start the route twice) | DD sections 1, 4 |
| 101 unit tests: 97 in the other test classes, 4 in SerialPtyTests on a pseudo-terminal (os.openpty() pairs), written on the page as "a simulated serial link" | count of `def test_` in origin/main tests/unit/test_dispatch.py (main e60094dd; file last changed a794990c); DD:22 still says 95, stale |
| Checks before a send (summary of P1 to P7, T1 to T7) | DD section 5 |
| Only `</ START n>`, `<Q>`, `<S>`; loco, turnout, power and stop commands refused | DD section 2 |
| Live: a yes typed at its console for each serve | fact sheet H 5.4, 7 C6 (D-324) |
| Simulation assumes a train stops at the end of its last block | TP "What the simulation takes for granted" |

Removed: the rules table (its content is in the pre-ordering bullets) and the line "7 of 8 runs with speeds 30 % wrong ended unsafe" (the condition is kept in the foot).

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Simulation table, third row: "Same, a loaded beer train waits at D (setting off, for the host)" changed to "Same, a loaded beer train waits at E, offices (off; host decides)". Source: D-826 item (2), the offices become E. The planner's D is the offices place: TP rules table `loaded_at` ("waits at a delivery place (D)"), TP "Numbers" ("D (Port of Vancouver)"), layout-map/index.html line 228 (`d`: block SM, "D, Port of Vancouver"), D-728 ("place D = Port of Vancouver"). The planner code still names it D. Wording shortened from "the offices (setting off, for the host)" so the row stays on one line; the page printed OVERFLOW with the longer text.


## Host answers of 28 December (D-827)

- Pre-ordering: the dispatcher orders every train's moves in advance (host 'yes'); the page already reads this way.
- Orders for a later time, 15-minute steps, through KITT LINK: added to the project scope by the host; not designed (decisions.md D-827 (2)).
