# 980-prices: sources

finances = `KITT-coordination/finances.md` (expense record). cost book = `review/stakeholder-report-print/study/layout-study/cost-book/acquired.md`. Price list = lift designer, PR #189 comment 8124401935 (2026-12-27 15:58 UTC), read with `gh api repos/Kokanee-Integrated-Transport-Team/KITT/issues/comments/8124401935`.

| Fact on the page | Source |
|---|---|
| Paid or on firm order, all items $4,921.50 | finances line 75 (section 4, total so far; D-737) |
| Not in it: shipping, duty, tax of the isolator order | finances line 24 (F-12: final total not given yet), line 72 |
| In hand for the layout $2,842.96 (trains, track, servos and switches, piano wire, fridge parts) | cost book line 22 |
| Two command stations with supplies $407.38; arrival 4 to 12 January (est.) | finances line 13 (F-1), line 71 |
| 15 tag readers $132.18; 50 tags $28.22 | finances lines 25, 26, 73, 74 |
| 4 isolators, 4 cables, 1 clock $242.61, from $169.10 USD converted; before shipping, duty, tax | finances line 24 (F-12), line 72 |
| Replacement main computer and M.2 adapter $576.97; supply, shipping, duty, tax not in it | finances line 14 (F-2) |
| Turnout controller parts, 5 sets, $950.54, partly estimated | cost book line 190 ("known, partly estimate", F-3); finances line 15 ($922.34 + $28.20) |
| 3 BD20 $71.97, unit price of the detector approval, purchase not recorded | cost book line 191 (D-697, unit price from C-1); D C02 |
| Wheel resistors (200) and glue $26.30 with shipping | finances line 18 (F-6) |
| Wall lift mechanical parts $156 to $205, then the designer's judgement, no ceiling | finances line 19 (F-7) |
| Unloader parts and light towers $133.70 or more, as corrected, before tax and shipping | finances line 20 (F-8) |
| Second 12 V node supply $27.00, currency not verified; adapter and cord not priced | finances line 23 (F-11) |
| 18 more BD20 $431.82, only after the loop-back bench check | finances line 32 (C-1) |
| Rev H boards, 5 assembled, $97.19 USD quote; 10 on order, price for 10 not quoted | finances line 21 (F-9); F corrections (2.4); price list row "Rev H boards" |
| Price list: shop prices before tax and shipping; nothing ordered except Rev H | price list header |
| 24 V 75 W supply Mean Well LRS-75-24 $15.89, not ordered, not checked against the load (lift designer); whether the 24 V main replaces it: not known, host (D-825 (1) names only the 12 V supplies) | price list row 1 (PR 189 comment 8124401935); E corrections; decisions.md D-825 (1) |
| Unloader at B $41.00, rods and bearings; screws on hand | price list row 2; F corrections |
| Wall lift at B $164.04: C-beam, lead screw (price and stock not confirmed), small parts; cart and motor on hand; shipping excluded | price list row 3 |
| Sensors and screws at B $19.75; catch tray $9.81 plus about 170 g filament (est.) | price list rows 4, 5 |
| Order station: no further cost; designer: built and working | price list row 7 |
| Order station not tested with the main computer | F 1.4 |
| Brake motor about $47 USD each; about $150 USD for three machines before reprints (estimates) | E corrections (Issue #173 comments 8110654576, 8111475567) |
| Track supports Phase 1 $4,929.26 to $9,219.06 (back-to-back or deep rails); not the full cost | PR 289 head 7ca2361, docs/track-supports/materials-and-prices.md lines 49, 54-57 (file dated 2026-12-26); G G-076 |
| Track supports Phase 2 added $4,984.36 to $8,845.18 | same file lines 49, 56-57 |
| Not in it: anchors, labour, drilling | G G-075 (anchor not chosen); short/pages/30-prices (same file lines 6-9, 83-99) |
| Wall hatches, both, candidate parts $2,659.47 and $3,288.00 USD, currencies not added; mechanism, contact edges, motor boards, wiring, labour not priced | G G-065, G-056 |
| No price: fridge, cooling unit, relay box; brakes; guards; floor frames | price list footer ("fridge is parked... no price. Brakes, guards and floor frames are not designed and have no price"); E N18, N22 |
| No price: stop relays and buttons; other 24 V supplies; layout track and turnouts; hut enclosures; anchors | H 2.6 (stop parts not chosen); A N-18; G G-075; B TH-56 |
| Fridge controls $154.98 paid; no fridge bought | finances line 64; E 2.4 |

## Revision of 27 December after the host's marks

| Change | Source |
|---|---|
| Currency written as CAD, "$ (CAD)" | rev100/host-marks-219.md p185 "(CAD)" |
| Replacement main computer moved to "ordered by the host's statement, not on the expense record" | rev100/host-marks-219.md p13 "ORDERED", p178 "computer" struck |
| Peco SL-100 code 100 flex track, 25 x 914 mm (36 in), 22.9 m (75 ft), $204.99 before shipping and tax; $8.97 per metre, $2.73 per foot; host buys only this pack | rev100/host-marks-219.md p184; task text (host's invoice of 12 January 2026); calc. 204.99 / 22.86 = 8.97, 204.99 / 75 = 2.73 |
| Packs for the network 1; 2; 5; track printed 16.5, 44.0, 93.9 m as on 001-summary (16.47, 43.97, 93.95 m calculated) | calc. (001-summary calculation) / 22.86 m, rounded up |
| Second 12 V node supply row removed; LRS-75-24 no longer marked as replaced (D-825 (1) covers the 12 V supplies only); 24 V main and buck converters without a price | rev100/host-marks-219.md p184, p187; task text |
| Signals, controller boxes and block lights: can be added later | rev100/host-marks-219.md p184 "MENTION. CAN BE ADDED LATER" |
| Parts list by phase: to be included following design finalization | rev100/host-marks-219.md p202 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| Mean Well LRS-75-24 row: basis 'not ordered; not checked against the load (lift designer)' replaced by 'not ordered; the host intends the 24 V main to replace it; being explored (coordinator)'; 'Not in it' cell 'whether the 24 V main replaces it: not known (host)' replaced by 'not checked against the load (lift designer)' (fact moved from the basis column, not removed; role for the exploring added (Fable check of p24)) | D-826 (3); lift designer's price list of 27 December |
| Foot sources: 'host answer of 28 December' added | D-826 |
