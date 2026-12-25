# Prices of the track pieces and beer places

- Canadian dollars. Before tax and shipping for what is still to buy.
- Prices come only from the project records. Nothing was looked up again.
- The project has no contingency line. It uses low and high figures; so does this page.
- Made by `build_prices.py`. All items and sources are in `prices.json`.

## Price of each piece

| Piece | From phase | In the report total | What it needs | Low to high | Middle |
|---|---|---|---|---|---|
| Passing track at A (map WQ; WT if WQ stays) | 1 | yes | 2.1 m (7 ft) track, 2 turnouts, 2 huts, 1 block | $810 to $990 | $900 |
| Double track at C (map WB; WC if WB stays) | 2 | yes | 2.9 m (10 ft) track, 2 turnouts, 2 huts, 1 block | $830 to $1,020 | $920 |
| North office siding (map NS; NM if NS stays) | 3 | yes | 8.2 m (27 ft) track, 2 turnouts, 2 huts, 1 block | $940 to $1,190 | $1,070 |
| South office siding (map SS; SM if SS stays) | 3 | yes | 7.9 m (26 ft) track, 2 turnouts, 2 huts, 1 block | $930 to $1,180 | $1,060 |
| Creston siding (map CR) | 2 | no | 2.0 m (7 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks | $810 to $1,020 | $920 |
| Nelson siding (map NL) | 2 | no | 2.0 m (7 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks | $810 to $1,020 | $920 |
| NEW long siding, south side of the kitchen loop, beside S1 (map S2) | 2 | no | 9.3 m (31 ft) track, 2 turnouts, 2 huts, 1 block | $960 to $1,230 | $1,100 |
| NEW turn-back leg TB, beside the wellness room (map TB) | 2 | no | 1.7 m (6 ft) track, 2 turnouts, 2 huts, 1 to 2 blocks | $810 to $1,010 | $910 |
| NEW turn-back leg TS, at the arrival, with the arrival bend redrawn (map TS) | 3 | no | 1.7 m (5 ft) track, 2 turnouts, 2 huts, 1 block | $800 to $970 | $890 |
| NEW long cut-off past the wellness room (map CO) | 2 | no | 8.3 m (27 ft) track, 2 turnouts, 2 huts, 1 block | $940 to $1,190 | $1,070 |
| Unloading place B | 1 | yes | wall lift, unloader, light towers | $240 to $300 | $270 |
| Unloading place C | 2 | no | wall lift, unloader, light towers | $240 to $300 | $270 |
| Unloading place Nelson | 2 | no | wall lift, unloader, light towers | $240 to $300 | $270 |
| Unloading place D | 3 | yes | wall lift, unloader, light towers | $240 to $300 | $270 |
| Second loading place (A and Creston both) | 2 | no | fridge controls only; **fridge and lift not priced in the records** | $150 | $150 |

- About $740 to $890 of each piece with turnouts is the pair of turnouts with their huts. Track length matters little.
- Creston in place of A for loading: $0 difference on the records, because the fridge and lift only move.
- Passing track at A: its 2 turnouts, track and reader are already bought (about $110 to $150). Leaving it out saves that part only from Phase 2 on, and the Phase 1 prices below count it that way.
- The long south siding crosses no wall on the map, so it needs no hatch. Room for the wider shelf is not measured.
- If one unloading place is moved, not added, the difference is about $0.
- TB and the short cut-off past the wellness room are the same piece: one price, both jobs. The long cut-off is a different piece, and it crosses TB as drawn: a layout has one or the other.
- None of the three new pieces needs a wall opening. Room for them is not measured.

## Unit prices

| Item | Price | Source | How sure |
|---|---|---|---|
| Turnout | $39.99 to $54.95 each | KITT-coordination/review/drafts/meta-expenses-2026-12-23.json, track | low |
| Hut electronics with turnout motor | $265.58 each | KITT-coordination/finances.md F-3 | medium |
| Hut box, lamps, supply | $60.00 to $120.00 per hut | out-2026-12-24/signal-parts/build_cost.py (table behind chapter 80-cost) | low, assumed rate |
| Fuse and holder | $3.00 per hut | KITT-coordination/review/drafts/meta-expenses-2026-12-23.json, wiring | low |
| Flex track | $9.83 to $13.10 per metre | KITT-coordination/review/drafts/meta-expenses-2026-12-23.json, track | low |
| Shelving | $7.00 to $12.00 per metre | out-2026-12-24/signal-parts/build_cost.py (table behind chapter 80-cost) | low, assumed rate |
| Cable | $4.00 to $8.00 per metre | out-2026-12-24/signal-parts/build_cost.py (table behind chapter 80-cost) | low, assumed rate |
| Occupancy detector | $23.99 each | KITT-coordination/finances.md C-1 | high |
| Tag reader | $8.81 each | KITT-coordination/finances.md F-14 | high |
| Wall lift parts | $156.00 to $205.00 each | KITT-coordination/finances.md F-7 | medium |
| Unloader | $72.40 to $76.40 each | KITT-coordination/finances.md F-8, corrected in KITT-coordination/review/riley-notes-2026-12-23.md (unloaders-87); "or more" | medium |
| Light and sensor towers | $15.90 set | KITT-coordination/finances.md F-8 | medium |
| Fridge controls and hardware | $154.98 set | KITT-coordination/finances.md section 4 | medium |

## Price of a layout

- Layout price = report_total of the phase - pieces left out that are in the report + pieces added that are not (use only pieces with first_phase <= phase). Do it for low, mid and high alike. In Phase 1 a layout without passing_A gets its already_bought amount added back.

| Layout | Low to high | Middle |
|---|---|---|
| Phase 1, as in the report | $8,710 to $10,330 | $9,520 |
| Phase 1, no passing track at A | $8,010 to $9,490 | $8,750 |
| Phase 2, as in the report (load A, unload B) | $12,650 to $15,820 | $14,240 |
| Phase 2, no passing tracks | $11,000 to $13,810 | $12,410 |
| Phase 2, with the long south siding | $13,610 to $17,050 | $15,330 |
| Phase 2, Creston Turn: load Creston, unload Nelson only, both sidings | $14,270 to $17,860 | $16,060 |
| Phase 2, load A and Creston, unload B, C and Nelson, both sidings (second fridge and lift not priced) | $14,920 to $18,610 | $16,760 |
| Phase 3, as in the report (load A, unload B and D) | $17,510 to $23,110 | $20,310 |
| Phase 3, no passing tracks or office sidings | $13,990 to $18,730 | $16,360 |
| Phase 3, with the long south siding | $18,470 to $24,340 | $21,410 |
| Phase 2, with TB | $13,460 to $16,830 | $15,140 |
| Phase 2, with the long cut-off | $13,590 to $17,010 | $15,300 |
| Phase 3, with TB | $18,320 to $24,120 | $21,220 |
| Phase 3, with TS | $18,320 to $24,080 | $21,200 |
| Phase 3, with TB and TS | $19,120 to $25,090 | $22,110 |
| Phase 3, everything (second fridge and lift not priced) | $22,350 to $29,110 | $25,730 |

## Check against the report

- The totals per phase are the report's own: middle $9,520, $14,235 and $20,310. The report rounds them to $9,500, $14,200 and $20,300.
- The rows were rebuilt from the unit prices above:

| Phase | Report row | Report | Rebuilt | Difference, middle | Why |
|---|---|---|---|---|---|
| 2 | track | $540 to $710 | $504 to $682 | −32 | the difference is probably rail joiners and waste |
| 3 | track | $600 to $810 | $594 to $799 | −8 | the difference is probably rail joiners and waste |
| 1 | huts, computer, detectors, readers | $2,490 to $2,850 | $2,384 to $2,640 | −158 | 6 huts, computer, 1 to 3 detectors, 2 to 4 huts without a turnout at 94.66; the rest of the row has no breakdown on record |
| 2 | huts, computer, detectors, readers | $1,910 to $2,380 | $1,808 to $1,903 | −290 | 6 huts, 5 detectors, 1 to 2 huts without a turnout; the rest of the row has no breakdown on record |
| 3 | huts, computer, detectors, readers | $1,340 to $2,030 | $1,379 to $1,593 | −199 | 4 huts, 6 detectors, 1 reader, third command station (164 to 189), 0 to 2 huts without a turnout; the rest of the row has no breakdown on record |
| 1 | lift and unloader | $240 to $300 | $244 to $297 | +1 | one unloading place |
| 3 | lift and unloader | $240 to $300 | $244 to $297 | +1 | one unloading place |
| 1 | allowance | $940 to $1,790 | $618 to $1,196 | −458 | shelf, cable, hut boxes, 1 auto-reverser; what is left is the loading lift, stop buttons and small parts |
| 2 | allowance | $720 to $1,380 | $696 to $1,338 | −33 | shelf, cable, hut boxes, 1 auto-reverser; what is left is stop buttons and small parts |
| 3 | allowance | $760 to $1,430 | $726 to $1,364 | −50 | shelf, cable, hut boxes; what is left is stop buttons and small parts |

- The row with huts and computer has no breakdown on record. The mix above is a reading of it, not a record.
- Track by today's map is 95.9 m (315 ft) in Phase 3 without the Creston and Nelson sidings. The report has 90.9 m (298 ft). The map grew a little after the estimate. That is about $100 to $170, not corrected here.
- The report reuses the test table's track and turnouts in Phase 1. The buy list keeps the test table, and buys 4 turnouts and 6 lengths of flex track. That adds $210 to $290 to every phase, not counted here.
- Cross-check: the records price the north office siding at $611 to $641 for turnouts and hut electronics only. The same two items here give $611 to $641.

## Not priced in the records

- **Every track piece:** insulated and metal rail joiners, cork roadbed, printed signal masts and hut covers (filament), hangers, brackets and anchors beyond the shelving allowance, catch edges and trays.
- **Every unloading place:** 24 V supply, catch tray, barrier arms, guards, lift control boards (approved, 97.19 USD for 5, but the report leaves them out, so they are left out here too).
- **Second loading place:** fridge, loading lift, 24 V supply, catch tray. The lift is hidden in the Phase 1 allowance; at most about $322 to $594 is left there for the lift, the stop buttons and small parts together.
- **Reversing districts:** not priced. The report holds one auto-reverser of $40 to $80 in the allowance of Phase 1 and one in Phase 2. The records have no price for the third track output of Phase 3 or for the rail cuts. Today's triangle and wye need both districts already; TB and TS add no district, TS adds one gap place.
- **Soft start of the lift sections:** not priced. No record has it.
- **Wall hatches:** no price anywhere. No piece on this page needs one, but every layout with the wellness room needs two.
