# Notes for 82-buying.html
FIN = KITT-coordination/finances.md, TEAM = KITT-coordination/review/drafts/host-questions-2026-12-25/team.md section 6, META = KITT-coordination/review/drafts/meta-expenses-2026-12-23.json, COST = signal-parts/build_cost.py (source of fig/cost.png).

## Bought (FIN section 4, D-737)
Same groups as fig/cost.png; the sums were made again and add up to 4,921.50.
- Trains 1,035.74 + 288.45 + 102.94 + 67.18 + 92.34 = 1,586.65
- Track 267.62 + 291.70 + 281.89 = 841.21
- Control 621.50 + 162.75 + 407.38 + 242.61 + 244.24 + 132.18 + 28.22 + other 139.90 (12.31 + 56.54 + 55.17 + 15.88) = 1,978.78
- Fridge 154.98
- Tools 151.36 + 63.10 + 145.42 (14.52 + 55.35 + 11.27 + 23.99 + 24.62 + 15.67) = 359.88
- The 242.61 is before shipping and duty (F-12).
- First Pi and command station destroyed by the December fault: D-206, D-225 in equipment-tags.md. New Pi: order not recorded (F-2).

## Boxing Day list
| Line | Source |
|---|---|
| Pi 5 and storage board, $576.97 | D-401, F-2. Converted from US dollars. The 27 W supply ($12.95 USD) is not on the page: only if the old one fails its check, but the test oval parts list calls it required |
| 3 detectors, $72 | D-697. Computed: C-1 is $431.82 for 18, so $23.99 each |
| Resistors and glue, $26.30 | D-386, F-6 |
| Lift parts, $156 to $205 | D-426, D-427, F-7. Rail and screw were out of stock on 2026-12-21 (TEAM) |
| Label maker, $34 to $52 | D-449, META "other" (unconfirmed; the low price was a refurbished one). Owner still picks the model |
| Embossed tape tool | D-724. No price in our files |
| Reader cable 24 AWG | D-742, D-741, D-724 (1 m). 20 m is our count: 16 x 1 m plus spare. The page with one reader per block still waits for a yes, and the data signal at 1 m is not tested |
| Sum $865 to $930 | 576.97 + 71.97 + 26.30 + 34.19 + 156 = 865.43; with 51.99 and 205 = 932.23 |

## What should wait
| Line | Source |
|---|---|
| 4 controller sets, $950 | F-3 (922.34 + 28.20), D-408, D-539. The approval was for the test track's four turnouts; Phase 1 uses 2 turnouts, Phase 2 uses 8 |
| 12 V supply, $27 | D-634, F-11 (currency not verified) |
| 24 V supplies, 6 then 2 | D-724, fig/power24.png (six machines, two are hatches). The 2 at D are our count. No price in our files |
| Safety outlet and track plug, $60 to $130 | D-327, C-4 less the isolators already ordered; range from COST, which includes fuses |
| Unloader and towers, $88 | D-480: 72.40 + 15.90 = 88.30 or more. TEAM: design changed, check the list |
| 6 spools | D-667 |
| 5 mm signal lights | D-719, D-725 (12 a turnout). Total not given: the triangle and wye are not designed |
| 9 detectors, $216 | 16 blocks less 4 in hand less 3 = 9; x $23.99; D-378 (wait for the test) |
| 1 tag reader, $9 | D-741; $44.06 for five (F-14), so $8.81 each |
| 14 box cars in 3 packs | D-733, COST. 3 packs are 18 cars, so 4 are left over |
| PASS-01, shelves | COST, rough guesses |
| 10 lift control boards | D-530, D-695. Quote $97.19 USD was for 5, so no price on the page |

Open or left out
- No row approves one "Boxing Day order" (TEAM). "Yes" in the table means an older decision approves that item.
- Not on the page: anti-metal tags for the bench test (D-584, no price), hub, cables, screws and magnets of the older list (D-667), and the many small parts of the test oval list.
- Counts assume that the test track's parts move to Phase 1, as fig/cost.png says.

## Checked by the checker, 2026-12-24
- Safety outlet: before the full layout gets power, not before any power (D-451).
- New computer supply: $12.95 USD x 1.4347 = about $19 (F-2, 78 smaller choices). All sums made again and correct.
- Open: the 24 V supplies and the catch trays are not named in fig/cost.png, neither in the totals nor among what is left out.

## Draft 3
Language only, all amounts and quantities unchanged, except:
- Computer supply, $19: now "if required" (finances.md F-2: only if the old one fails its check).
- Resistors and "special glue": "conductive glue", purpose "make every car detectable" (D-386, F-6).
- Signal LEDs wait for a sample measurement "to confirm the housing fit" (signal-parts/sheet_template.html, footer).
- 24 V supplies: motor currents "set the supply rating" (reason added; engineering reasoning, no source row).
- Reason why the layout stays de-energized: corrective measures not complete (D-451, 35-incident, 70-before-power).
- PASS-01 and shelving: "allowance", an assumed rate without quotations (D-737: rough guesses, not looked up).

### Draft 3, checker, 2026-12-25
- Wording only: main computer and GFCI explained.
