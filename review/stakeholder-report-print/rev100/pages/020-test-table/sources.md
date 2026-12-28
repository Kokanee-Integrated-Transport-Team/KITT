# Sources: 020-test-table (Test Table: The Oval as It Stands)

New page, 27 December revision. Host mark on sample page 51: "YOUVE NEVER SHOWN THE TEST TABLE AND NOW YOU'RE EXPANSING IT. GO THROUGH THE TEST TABLE FIRST." Fact sheet = rev100/facts/A-track-power.md (+ corrections); B = B-turnouts.md; D = D-detection.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md (revision 4, draft). PLAN = origin/main (e60094dd):kitt/layouts/oval-4x8/README.md and track-plan.svg (6 px = 1 in).

3D view: oval3d.py in this folder (drawing code build3d.py, copied from review/drafts/host-questions-2026-12-25/signal-parts/sheet_template.html and block_part.html; copies in this folder). Rebuild: `python -I oval3d.py`, then `python -I page.py`.

| Fact on the page | Source |
|---|---|
| Table 1.22 x 2.44 m (4 x 8 ft) | OV:23 (1.1); PLAN title |
| Curves 22 in (560 mm) radius, curve centres 46 in (1168 mm) apart, about 2 in from the edge | PLAN README lines 30-31 ("confirmed 2026-12-09"); track-plan.svg arcs r=132 px |
| Bypasses inside at 2 in (51 mm) centres; turnouts about 9 in; cuts at 37 in and 59 in from the west edge (gap path x=274, 406 px) | PLAN README "Still to check"; track-plan.svg data-gaps path. Drawing only: to be checked on the table |
| Turnouts T1 to T4, Peco code 100 Electrofrog SL-E88 / SL-E89, laid; 6 bought | B TH-01 (D-541, D-567, D-737) |
| Servos Adeept AD002 glued beside the track, arm up, steel wire to the tie bar; fitted, 3 wires not connected, not tested | B TH-05, TH-08 (D-687, D-730, D-732) |
| 8 cuts, 16 insulated joiners; in hand or not, not known | A H-50; OV 2.1 |
| B1, B2 = CS-MAIN (command station A); B3, B4 = A1 (booster A); B5, B6 = A2 (booster B), plug out until shorts fixed; programming track 300 mm (1 ft), CS-PROG | A P-04 to P-07; OV 2.2; D-323 |
| Programming track laid or not: not known | 201 sources (no source states it laid) |
| Loading and delivery spot on the north bypass B4; B6 plain passing siding | D C25; decisions.md D-696 |
| Command station and booster bought, due 4 to 12 January 2027 | A H-01, H-02; D-687 |
| Hut 0 Mega with track lamps, confirmed by eye 11 December before the fault | A H-53; TT:118 |
| Turnout huts TC-01 to TC-04: designed (Megas chosen, not ordered) | OV 2.3; hardware-check-2026-12-25/test-track.md H11 |
| BD20: 6 needed, 4 in hand, 3 more bought | A H-49, C-12; D-697, D-737 |
| RFID readers: 12 needed on the oval; 15 PN532 V3 bought (two 5-packs due 2027-01-05, a third 5-pack, date not recorded); delivery not recorded | D H33; decisions.md D-687 |
| IR beams 12: designed (TSSP4038 / TSAL6200 pair; emitters approved, receivers to buy); 'Infrared beam sensors' bought, model not recorded | D H61, H62 |
| Point microswitches: 8 used on the oval, 16 in hand, not fitted | B TH-13 |
| Pi 5 replacement ordered, runs R.O.N.A.L.D. | host marks p13 ("ORDERED"), p12 (R.O.N.A.L.D.) |
| Wired at the fault: rails to CSB1, CSB1 to Pi (USB), Pi to Mega (USB); CSB1 lost | decisions.md D-206; A H-03 |
| Planned wires W001 to W008 on paper only; W009 to W017 are the hut 0 lamp wires (built; colour, gauge, length not recorded); present state of the fault-time connections: not known (host); power ban | origin/main:hardware/wiring/test-track.toml lines 5-15, 110-118; fact sheet header (D-215, D-451) |
| 560 mm = minimum radius where space limits; curve clearance of full-length cars pending | host marks p15, p16, p188 |
| Tests on the oval (power, turnouts, blocks, position, stops) | OV 1.2 items 1 to 6 |
| Limits of the oval (no lap until B5/B6 shorts fixed; one loco; no reversing section; no lift, unloader or hatch); the last three are what the L layout tests | OV 1.3; OV 2.1 ("The oval has no reversing section"); D-323; pages/021-test-table-l table |
| Test stages 0, 1, 2, host decision of 24 December (02:06 UTC 25 December, 19:06 Vancouver 24 December; the report dates by Vancouver date) | decisions.md D-723; host mark p14 (L proposal) |
| Power permitted again: isolators fitted, 0 V floating, fault items checked, main audited, all recorded | A S-31 to S-34; origin/main:docs/SAFETY.md lines 50-57 |

## Revision after the Fable check (27 December)

Wired Today bullet 2, RFID and beam rows, last bullet of Limits ("last three"), stage box conditions, stage date (24 December), headings as nouns (host marks p3, p13). Image width 530 px and first table column 160 px to fit the page.
