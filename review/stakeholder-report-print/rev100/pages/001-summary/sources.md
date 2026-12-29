# 001-summary: sources (new page, 27 December)

| Fact on the page | Source |
|---|---|
| Start with what KITT stands for, then purpose | rev100/host-marks-219.md p9 "START WITH WHAT kitt standsfor.", "WHY. WHAT IS PURPOSE" |
| Kokanee Integrated Transport Team (as printed); Transport or Transportation NOT KNOWN, host to confirm | main README.md line 1 and repository description read "Transportation"; organization slug reads "Transport" (see 000-cover/sources.md) |
| Purpose: deliver a can of Kokanee Lager from a mechanically cooled compartment to a defined human-accessible delivery point; separation of concerns, explicit interfaces, deterministic control at the lowest layer, offline-first | main README.md lines 5 to 9 |
| Control designed (not built) for unattended operation after acceptance | G G-011 (D-750); 002-basis lead; H 2.6 (stops not built); H 5.3 (planner, dispatcher dry run) |
| R.O.N.A.L.D. spelled out; plans each run; command station alone moves trains | draft/STYLE.md rule 2; H 5.3; main README (EX-CommandStation "sole authority for DCC track power and locomotive motion") |
| Shelving approximately 2.3 m (7 ft 6 in) | D-523 via F corrections |
| Network track per phase 16.5, 44.0, 94.0 m (54, 144, 308 ft), printed to 0.1 m so that metres and feet agree | calculated in page.py from layout-map/index.html path data at 36.1 units per metre, same method and exclusions (L3, CR, NL) as 100-layout-map/page.py |
| Second track on the kitchen south-east: 14.0 m (pieces E1, CM, E2, NW, S1) | rev100/host-marks-219.md p9 "ADD COLUMN FOR TOTAL TRACK OF NETWORK. ASS UME DOUBLE TRACK ON SE KITCHEN"; length calculated in page.py; reading of "SE kitchen" as the east and south sides is the coordinator's, stated on the page |
| Safety provisions "to be designed with"; emergency stops "both of which operate without software"; "in the event"; attended commissioning removed | rev100/host-marks-219.md p9 |
| Stops at every station and master stop, none through the Pi | H 2.6 (D-509) |
| Beer delivery times: Phase 1 1.9 / 5.2 min (compare-against-7, rest 0 s); Phase 2 4.5 / 7.9 min (compare-phase2-7, 2 beer trains, finished 2026-12-27 23:12 UTC); Phase 3 3.5 / 10.4 min (compare-layouts-7, as drawn); map version ee499000; demands | night-shift/results/*.json (read at run time); night-shift/SUMMARY.md of 2026-12-27 22:46 UTC; rev100/host-marks-219.md p9 "UPDATE THIS WITH NEW SIMULATION" |
| Limits: planned lengths, assumed stops and orders, no real track | night-shift/README.md "What it can do, and what not" |
| Key decisions as revised; Phase 1 budget, ceiling test, rail cuts, right-of-way rules removed | rev100/host-marks-219.md p9; 981-decisions items 1, 2, 4, 5, 13, 16, 22 |
| Expenses to date $4,921.50 (CAD); no total cost known | finances section 4 |


## R.O.N.A.L.D. meaning (after the Fable check, 28 December)

"Main computer software" changed to the central control system: the main computer, hut 0 and the control network they run (decisions.md D-690, D-767).

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Key Decisions Required, first bullet: "the south triangle and the hatch 2 triangle (as read from the host's sketch, to be confirmed)" changed to "geometry of the south triangle and the hatch 2 triangle (places confirmed by the host)". Source: D-826 item (1); geometry is still to design.
- Single track with handovers or added double track: left as it was; the host asked for a suggestion (D-826 item (5)), not decided.
- KITT name printed "Transport": left; host answer "tbd" (D-826 item (4)).
