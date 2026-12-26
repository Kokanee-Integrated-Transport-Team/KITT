# KITT cost book, new version: design of today and lean

**Design of today $53,530. Lean $49,050, if every condition in section 2 is accepted.** The old book said $52,990.

- $3,210 of each figure is already acquired.
- Shelves and supports, $16,770, are the same in both columns: design in work by the track support designer, price to follow from that design. One switch replaces them (`SHELVES` in `lean_inputs.py`).
- Without shelves and supports: today $36,760, lean $32,280.
- Canadian dollars, before tax and shipping. No labour except contractor work, no spares, no contingency.
- Estimates are from general knowledge. No seller was read, nothing on site is measured.

## 1. Each phase, as drawn

|  | Phase 1 | Phase 2 | Phase 3 | All phases |
|---|---:|---:|---:|---:|
| Old cost book | $24,810 | $10,040 | $18,140 | $52,990 |
| **Design of today** | $25,280 | $10,040 | $18,210 | $53,530 |
| Design of today, low to high | $16,200 to $41,060 | $6,980 to $14,550 | $12,230 to $28,640 | $35,420 to $84,250 |
| **Lean** | $21,160 | $9,390 | $18,500 | $49,050 |
| Lean, low to high | $13,760 to $34,220 | $6,660 to $14,450 | $12,780 to $29,690 | $33,200 to $78,360 |
| Lean: already acquired | $2,650 | $460 | $100 | $3,210 |
| Lean: still to spend | $18,500 | $8,930 | $18,400 | $45,840 |
| of that, known price | $1,970 | $2,600 | $3,740 | $8,310 |
| of that, estimate | $12,160 | $1,930 | $6,670 | $20,760 |
| of that, shelves and supports, waiting for their design | $4,370 | $4,400 | $7,990 | $16,770 |

| Group | Phase 1, today | Phase 1, lean | Phase 2, today | Phase 2, lean | Phase 3, today | Phase 3, lean | All, today | All, lean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Shelves and supports | $4,370 | $4,370 | $4,400 | $4,400 | $7,990 | $7,990 | $16,770 | $16,770 |
| Lifts, fridge and unloaders | $3,590 | $3,290 | $0 | $0 | $1,650 | $1,500 | $5,240 | $4,800 |
| Trains | $1,300 | $1,300 | $1,210 | $1,210 | $2,590 | $2,590 | $5,100 | $5,100 |
| Wall openings and hatches | $4,760 | $2,920 | $300 | $300 | $0 | $0 | $5,060 | $3,220 |
| Stops and safety relays | $2,780 | $2,420 | $100 | $100 | $1,050 | $860 | $3,930 | $3,380 |
| Turnout control | $1,420 | $530 | $1,400 | $1,400 | $930 | $1,830 | $3,750 | $3,760 |
| Printing, tools and site work | $1,580 | $1,570 | $840 | $240 | $900 | $360 | $3,310 | $2,160 |
| Cables | $1,010 | $890 | $590 | $540 | $1,060 | $1,220 | $2,650 | $2,650 |
| Track | $660 | $660 | $760 | $760 | $1,140 | $1,140 | $2,560 | $2,560 |
| Supplies and protection | $1,650 | $1,300 | $130 | $130 | $320 | $400 | $2,100 | $1,830 |
| Control | $1,220 | $980 | $0 | $0 | $0 | $0 | $1,220 | $980 |
| Track power and command | $540 | $510 | $50 | $50 | $200 | $230 | $790 | $790 |
| Detection | $190 | $190 | $220 | $220 | $280 | $280 | $700 | $700 |
| Barrier arms | $170 | $170 | $0 | $0 | $80 | $80 | $250 | $250 |
| Signals | $30 | $30 | $30 | $30 | $30 | $30 | $100 | $100 |

Added against the old book, in both columns:

- $320: interface relays for the light curtains. Some curtain types need none: the least certain of the added parts.
- $192: wired latch: the rails at a lift place stay dead after a reset. Recommended by both designs, not drawn yet.
- $9: light beam that proves the upper lift opening empty, so that the train may leave early. Accepted by the host; a second safety check is still to be done.
- $19: two switches, a latch and cable for the can that waits just below the track.

## 2. From today to lean

| Change | Phase 1 | Phase 2 | Phase 3 | All | How sure | What must be accepted | Who | Risk |
|---|---:|---:|---:|---|---|---|---|---|
| Tested light beams in place of four light curtains at the wall hatches | $1,830 | $0 | $0 | $1,830 | only if | A finger or a flat hand is no longer seen, a fist or an arm is | Owners, after a second safety check | If the slipping clutch seizes, only the contact edge is left |
| One concrete scan for all three phases in place of three | −$300 | $600 | $600 | $900 | only if | The layout of all phases and every drill hole are fixed before Phase 1 is constructed | Owners, track support designer, second engineer | A support that moves later needs a new scan |
| One safety relay module for each station in place of one for each machine, stop buttons with two contacts | $360 | $0 | $190 | $550 | only if | One failed module stops both machines of a station | Owners, after a second safety check; stop circuit designer | Motor and brake of a machine then share one contact. No module type is chosen yet |
| Lift guards with plywood sides and a clear front | $230 | $0 | $150 | $380 | likely | Plywood sides are enough; closed on all sides, with door switch | Lift designer | Own hours are not counted |
| Fridge on the circuit of the trains in place of a circuit of its own | $270 | $0 | $0 | $270 | only if | The earlier no to receptacle changes is withdrawn, and a fault of the fridge can stop the trains | Owners | The project reviews advise against it. Breaker size and other loads are not known yet |
| Main computer with 8 GB of memory in place of 16 GB | $240 | $0 | $0 | $240 | only if | 8 GB is enough, shown by measuring the use | Owner who approved the 16 GB computer | A larger one is needed later if the use grows |
| Force gauge and bench supply borrowed | $160 | $0 | $0 | $160 | only if | The firm has a gauge to 50 N (11 lbf) and a bench supply that limits the current | Owners | Bought after all if not |
| Printing filament already paid is used first | $90 | $0 | $0 | $90 | only if | Approximately 3 kg (6.6 lb) is left on the spools | Owners: weigh the spools | The quantity left is not recorded |
| Fridge parts already paid are used | $70 | $0 | $0 | $70 | only if | The $155 of fridge controls and hardware covers part of the dispenser | Lift designer | The contents are not recorded |
| Four turnout controllers bought in Phase 3 in place of Phase 1 | $1,170 | $50 | −$1,230 | −$10 | likely | The two controllers left and those at A and B can read all 5 detectors and readers of Phase 1 | Coordinator | A later payment, not a saving. A locked turnout needs a red lamp and a check by hand |

- A positive figure is money saved. None of them is certain today.
- The late controllers move money, they save none.

## 3. Layouts: price against beer time

- Prices: lean, earlier phases included, everything as in section 1. Every layout holds the same shelves and supports input; the difference between two layouts is much surer than the total.
- Beer times: finished layout study, **45 s stops at each lift**, simulated with single orders. The runs with 30 s stops are not finished.
- Beers that never wait: not held behind a long train. Full laps: through the wellness room, in Phase 3 freight / passenger train.
- Phase 3: the long trains rest in turn.

### Phase 1

**What one second costs: passing track at A approximately $31 (26 s faster); $27 of it is new money, because part of it is already paid.**

| Layout or places | Total, lean | Still to spend | Against drawn | Average beer | Never wait | Full laps per hour | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| As drawn | $21,160 | $18,500 | drawn | 2.90 min | 65 % | 16.2 |  |
| Without the passing track at A | $20,340 | $17,800 | −$820 | 3.33 min | 96 % | 10.3 | A third fewer laps. Phase 3 needs this track |
| As drawn, the test table stays, without power | $21,130 | $18,870 | −$20 | 2.90 min | 65 % | 16.2 | $370 more to spend: turnouts, track, detectors and readers of the table are bought again |
| As drawn, 3.5 m (12 ft) of the lounge triangle waits for Phase 2 | $20,280 | $17,710 | −$870 | not simulated |  |  | Trains cannot turn in Phase 1. The money moves to Phase 2 |

### Phase 2

**What one second costs: passing track at A approximately $24 (34 s faster); then the long cut-off approximately $40 to $104 (25 s faster) or the short leg approximately $88 (14 s faster), both of which take the long train out of the wellness room. Siding at C: no measurable gain.**

| Layout or places | Total, lean | Still to spend | Against drawn | Average beer | Never wait | Full laps per hour | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| As drawn, with the siding at C | $30,540 | $27,440 | drawn | 3.11 min | 65 % | 6.0 |  |
| Without the siding at C | $29,670 | $26,570 | −$870 | 3.10 min | 63 % | 6.0 | Not possible if C becomes an unloading place |
| Without C and without the passing track at A | $28,850 | $25,760 | −$1,690 | 3.67 min | 63 % | 4.2 | Phase 3 needs the track at A |
| Without C, with a short leg beside the wellness room | $30,920 | $27,810 | +$370 | 2.86 min | 90 % | 0.1 | The long train no longer passes the wellness room. It uses the lounge triangle: part of the late controllers is then needed in Phase 2 |
| Without C, with the long cut-off | $30,690 to $32,290 | $27,580 to $29,190 | +$140 to +$1,750 | 2.68 min | 100 % | 0.0 | The long train no longer passes the wellness room. Room not measured. Higher price: shelf and steel of its own |
| As drawn, with a kitchen south siding | $31,590 | $28,470 | +$1,040 | 3.20 min | 54 % | 6.3 | Room not measured |
| Loading at A, unloading at C | $30,540 | $27,440 | same | 4.44 min | 65 % | 8.3 | Unloading machines move; their longer cables are not priced. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A, unloading at Nelson | $31,390 | $28,280 | +$850 | 4.67 min | 69 % | 7.8 | Unloading machines move; their longer cables are not priced |
| Loading at A, unloading at B and C | $33,530 | $30,430 | +$2,990 | 3.77 min | 65 % | 7.2 | 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A, unloading at B and Nelson | $34,380 | $31,270 | +$3,840 | 3.89 min | 67 % | 7.0 | 1 more set of unloading machines |
| Loading at A, unloading at B, C and Nelson | $37,380 | $34,260 | +$6,830 | 4.15 min | 62 % | 7.3 | 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at Creston, unloading at B | $31,490 | $28,370 | +$940 | 4.46 min | 63 % | 7.4 | Loading machines move from A to Creston |
| Loading at Creston, unloading at C | $31,490 | $28,370 | +$940 | 4.35 min | 71 % | 8.4 | Loading machines move from A to Creston. Unloading machines move; their longer cables are not priced. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at Creston, unloading at Nelson | $32,340 | $29,210 | +$1,790 | 2.15 min | 79 % | 7.3 | Loading machines move from A to Creston. Unloading machines move; their longer cables are not priced |
| Loading at Creston, unloading at B and C | $34,480 | $31,360 | +$3,940 | 4.36 min | 71 % | 7.8 | Loading machines move from A to Creston. 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at Creston, unloading at B and Nelson | $35,330 | $32,200 | +$4,780 | 3.31 min | 72 % | 7.4 | Loading machines move from A to Creston. 1 more set of unloading machines |
| Loading at Creston, unloading at B, C and Nelson | $38,320 | $35,190 | +$7,780 | 3.62 min | 74 % | 7.6 | Loading machines move from A to Creston. 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A and Creston, unloading at B | $34,830 | $31,700 | +$4,290 | 2.58 min | 77 % | 6.5 | Second fridge and lift |
| Loading at A and Creston, unloading at C | $34,830 | $31,700 | +$4,290 | 3.81 min | 65 % | 8.3 | Second fridge and lift. Unloading machines move; their longer cables are not priced. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A and Creston, unloading at Nelson | $35,680 | $32,540 | +$5,140 | 2.11 min | 83 % | 7.3 | Second fridge and lift. Unloading machines move; their longer cables are not priced |
| Loading at A and Creston, unloading at B and C | $37,820 | $34,700 | +$7,280 | 3.19 min | 71 % | 7.4 | Second fridge and lift. 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A and Creston, unloading at B and Nelson | $38,670 | $35,540 | +$8,130 | 2.34 min | 80 % | 6.9 | Second fridge and lift. 1 more set of unloading machines |
| Loading at A and Creston, unloading at B, C and Nelson | $41,660 | $38,530 | +$11,120 | 2.83 min | 74 % | 7.4 | Second fridge and lift. 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |

### Phase 3

**What one second costs: south office siding approximately $18 (59 s faster). Siding at C: no measurable gain. Short legs and New track proposal: no measurable gain.**

| Layout or places | Total, lean | Still to spend | Against drawn | Average beer | Never wait | Full laps per hour | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| As drawn, with the siding at C | $49,050 | $45,840 | drawn | 1.62 min | 98 % | 2.9 / 1.7 |  |
| Without the siding at C | $48,180 | $44,970 | −$870 | 1.64 min | 96 % | 2.7 / 2.2 | If the long trains rest in turn |
| Without C and without the south office siding | $47,100 | $43,890 | −$1,940 | 2.63 min | 100 % | 2.9 / 1.6 |  |
| Without C, with a kitchen south siding | $49,220 | $46,010 | +$170 | not simulated |  |  | Room not measured |
| As drawn, with a short leg at the offices | $50,340 | $47,130 | +$1,290 | 1.57 min | 100 % | 0.4 / 0.0 | Takes most full laps away |
| As drawn, with a short leg beside the wellness room | $50,290 | $47,080 | +$1,240 | 1.58 min | 100 % | 0.0 / 0.0 | Long trains no longer pass the wellness room |
| Without C, with a kitchen south siding and the long cut-off | $50,230 to $51,840 | $47,020 to $48,630 | +$1,190 to +$2,790 | 1.57 min | 100 % | 0.0 / 0.0 | Long trains no longer pass the wellness room. Room not measured. Higher price: shelf and steel of its own |
| As drawn, with the whole New track proposal | $53,370 to $54,980 | $50,160 to $51,770 | +$4,330 to +$5,930 | 1.60 min | 100 % | 0.0 / 0.0 | Long trains no longer pass the wellness room. Higher price: shelf and steel of its own |
| Loading at A, unloading at B | $45,980 | $42,770 | −$3,070 | 2.34 min | 95 % | 2.8 / 1.6 | One set of unloading machines fewer |
| Loading at A, unloading at D | $45,980 | $42,770 | −$3,070 | 0.91 min | 100 % | 3.0 / 1.8 | One set of unloading machines fewer. Unloading machines move from B; their longer cables are not priced |
| Loading at A, unloading at Nelson | $46,830 | $43,620 | −$2,220 | 3.36 min | 97 % | 2.7 / 2.2 | One set of unloading machines fewer. Unloading machines move; their longer cables are not priced |
| Loading at A, unloading at B, C and D | $52,040 | $48,830 | +$2,990 | 2.39 min | 98 % | 2.8 / 1.9 | 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A, unloading at B, D and Nelson | $52,890 | $49,680 | +$3,840 | 2.17 min | 98 % | 2.8 / 2.0 | 1 more set of unloading machines |
| Loading at A, unloading at B, C, D and Nelson | $55,880 | $52,670 | +$6,830 | 2.64 min | 98 % | 2.8 / 2.1 | 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at Creston, unloading at B | $46,920 | $43,710 | −$2,130 | 2.42 min | 93 % | 2.7 / 1.5 | Loading machines move from A to Creston. One set of unloading machines fewer |
| Loading at Creston, unloading at D | $46,920 | $43,710 | −$2,130 | 5.73 min | 95 % | 2.4 / 2.0 | Loading machines move from A to Creston. One set of unloading machines fewer. Unloading machines move from B; their longer cables are not priced |
| Loading at Creston, unloading at Nelson | $47,770 | $44,560 | −$1,280 | 2.05 min | 98 % | 2.8 / 2.3 | Loading machines move from A to Creston. One set of unloading machines fewer. Unloading machines move; their longer cables are not priced |
| Loading at Creston, unloading at B and D | $49,990 | $46,780 | +$940 | 4.07 min | 94 % | 2.5 / 1.8 | Loading machines move from A to Creston |
| Loading at Creston, unloading at B, C and D | $52,980 | $49,770 | +$3,940 | 4.11 min | 94 % | 2.5 / 1.9 | Loading machines move from A to Creston. 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at Creston, unloading at B, D and Nelson | $53,830 | $50,620 | +$4,780 | 3.38 min | 98 % | 2.6 / 2.1 | Loading machines move from A to Creston. 1 more set of unloading machines |
| Loading at Creston, unloading at B, C, D and Nelson | $56,820 | $53,610 | +$7,780 | 3.54 min | 98 % | 2.6 / 2.1 | Loading machines move from A to Creston. 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A and Creston, unloading at B | $50,260 | $47,050 | +$1,220 | 3.29 min | 92 % | 2.6 / 1.5 | Second fridge and lift. One set of unloading machines fewer |
| Loading at A and Creston, unloading at D | $50,260 | $47,050 | +$1,220 | 0.98 min | 100 % | 3.0 / 1.6 | Second fridge and lift. One set of unloading machines fewer. Unloading machines move from B; their longer cables are not priced |
| Loading at A and Creston, unloading at Nelson | $51,110 | $47,900 | +$2,070 | 2.26 min | 95 % | 2.8 / 2.1 | Second fridge and lift. One set of unloading machines fewer. Unloading machines move; their longer cables are not priced |
| Loading at A and Creston, unloading at B and D | $53,330 | $50,120 | +$4,290 | 2.13 min | 96 % | 2.8 / 1.5 | Second fridge and lift |
| Loading at A and Creston, unloading at B, C and D | $56,330 | $53,120 | +$7,280 | 2.92 min | 91 % | 2.7 / 1.7 | Second fridge and lift. 1 more set of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |
| Loading at A and Creston, unloading at B, D and Nelson | $57,170 | $53,960 | +$8,130 | 2.20 min | 94 % | 2.8 / 2.1 | Second fridge and lift. 1 more set of unloading machines |
| Loading at A and Creston, unloading at B, C, D and Nelson | $60,170 | $56,960 | +$11,120 | 2.71 min | 92 % | 2.8 / 2.1 | Second fridge and lift. 2 more sets of unloading machines. C needs approximately 2.9 m (9 ft 6 in) between its turnouts, 1.2 m (4 ft) is drawn |

- Phase 1: the freight train now runs against the beer train (decided after this study). The options were not simulated that way; all trains run the same way round here.
- The prices hold the parts for shorter stops; the times here do not yet count them.
- All 66 sets of places: `layouts.csv`. Places serve different people, so a faster place is not a faster beer for the same person.
- D is fast only because a loaded can already waits there.
- C needs approximately 2.9 m (9 ft 6 in) between its turnouts for unloading, 1.2 m (4 ft) is drawn.
- The study over all places and directions gives, for Phase 3: passing track at A 79 s, north office siding 90 s, south office siding 34 s for the average beer.
- **The cheapest seconds are at the lift, not in the track:** one light beam, approximately $9, shortens the loading stop from 34 s to 20 s. Calculated, not simulated; the second safety check is still to be done.

## 4. Each piece and place by itself, price to buy

| Piece or place | As drawn | Today | Lean | Lean, low to high |
|---|---|---:|---:|---:|
| Passing track at A | yes | $820 | $820 | $660 to $1,070 |
| Siding at C | yes | $870 | $870 | $680 to $1,150 |
| North office siding | yes | $1,080 | $1,080 | $820 to $1,490 |
| South office siding | yes | $1,070 | $1,070 | $810 to $1,480 |
| Creston siding | no | $880 | $880 | $670 to $1,150 |
| Nelson siding | no | $850 | $850 | $670 to $1,150 |
| Kitchen south siding | no | $1,040 | $1,040 | $800 to $1,390 |
| Long cut-off, on a wider shelf | no | $1,010 | $1,010 | $790 to $1,350 |
| Long cut-off, on a shelf and steel of its own | no | $2,620 | $2,620 | $1,730 to $4,050 |
| Short leg beside the wellness room | no | $1,240 | $1,240 | $900 to $1,710 |
| Short leg at the offices | no | $1,290 | $1,290 | $940 to $1,830 |
| Whole New track proposal, wider shelf | no | $4,330 | $4,330 | $3,090 to $6,040 |
| Whole New track proposal, own shelf for the cut-off | no | $5,930 | $5,930 | $4,030 to $8,750 |
| Unloading place C | no | $3,330 | $2,990 | $1,940 to $5,050 |
| Unloading place Nelson | no | $3,330 | $2,990 | $1,940 to $5,050 |
| Unloading place D | yes | $3,410 | $3,070 | $1,990 to $5,180 |
| Second loading place at Creston | no | $3,660 | $3,410 | $2,080 to $5,670 |
| Loading moves from A to Creston | no | $70 | $70 | $30 to $140 |

## 5. Choices of the owners, in no column

| Choice | Low | Middle | High | Effect or risk |
|---|---:|---:|---:|---|
| Hatch panels: motors with light curtains, as in the hatch note | $2,500 | $5,080 | $8,990 | reference |
| Hatch panels: motors with tested light beams (in step 2) | $1,960 | $3,240 | $5,590 | A finger or a flat hand can pass between two beams |
| Hatch panels: pulled shut by hand | $990 | $1,500 | $2,400 | The person cannot see the other side; needs a slipping link |
| Hatch panels: none for now, framed openings only | $0 | $0 | $0 | No closing of the two openings: sound and sight pass. No pinch point. The frames stay ready |
| PASS-01 with all 16 cars | $2,360 | $2,590 | $3,380 | Looks only; most cars not found in stock |
| PASS-01 shortest believable train, 5 cars | $1,010 | $1,050 | $1,180 | Looks only; saves about $1,540 |
| 18 more box cars for a 20-car freight train | $740 | $870 | $990 | Looks only; 12 more cars: about $580 |
| Unloading place D at the offices | $1,990 | $3,070 | $5,180 | No beer at the offices; people walk to B |
| Barrier arms, Phases 1 and 3, without the hands-out lamps | $210 | $360 | $580 | The arms show the closed track; the dead rails are the real barrier |
| Fridge at A with its dispenser, controls and outlet | $600 | $900 | $1,600 | Cans would be put on the lift by hand; not cold by themselves |
| Metal detector for steel in concrete, rented, in place of the scan | $50 | $100 | $200 | Would save about $600, but it is NOT an equal replacement: it sees steel near the surface, not every cable or pipe. Whether the beams hold tensioned steel cables is not known, and drilling into one is dangerous. Only with the written yes of the second engineer and the building |

## 6. Files

- `cost-book.csv`: every line in both columns, with reason, requirement, what falls away, who may change it, risk.
- `totals.csv`, `lean-changes.csv`, `places-and-pieces.csv`, `layout-prices.csv`: prices only.
- `beer-times.csv`: times only, written by `take_times.py`.
- `layouts.csv`, `price-of-a-second.csv`: both joined.
- `check_book.py`: adds everything up again.
