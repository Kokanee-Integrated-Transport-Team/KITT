# Homemade 3.3 kohm wheelsets: build plan

Planning only (D-385, Q-103). Nothing is bought, built or powered (D-215). Prices read 2026-12-20; USD converted at 1.4426 CAD per USD (Bank of Canada, 2026-12-18). Prices exclude GST, PST, duty and shipping unless stated.

## Answer

1. Fit four 3.3 kohm 1206 chip axles per car (two on each truck). Order 200 chips, one 9 mL jar of Wire Glue and the tools in section 3: $26.30 CAD, of which $17.38 CAD (DigiKey shipping and Wire Glue) is not yet confirmed. The same order covers 30 cars (120 axles) or 36 cars (144 axles).
2. The car count is an open point. The wheelset note used 36 cars as a working assumption; the owner said 30 more cars plus 6 locos. The repo confirms one existing car (CP 505972). Quantities are given for both: 120 axles for 30 cars, 144 axles for 36 cars.
3. At four per car the tail truck alone in a block gives 7.27 mA at 12 V (3.83:1) and 9.70 mA at 16 V (5.10:1) against the BD20's 1.9 mA typical trip at 4 turns. Two per car gives 1.91:1 at 12 V, below the 2:1 working margin, and is used only after a passing bench result.
4. The chips come from DigiKey.ca and the glue from Electronix Express (a US store). Neither ships with the CSB1 from Smart Hobby. They are separate orders with separate shipping.
5. Buying needs the owner's yes. The parts and building steps can start once that is given; the bench step is blocked on the command station being powered (D-215).

## 1. Car count

| Basis | Cars | Axles at 4 per car | Axles at 2 per car |
|---|---|---|---|
| Owner's words: 30 more cars | 30 | 120 | 60 |
| Wheelset note: working assumption (existing cars counted as 6, or a planning margin) | 36 | 144 | 72 |

The wheelset note (review/resistive-wheelsets-2026-12-20.md) states the repo confirms one car and uses 36 as a working assumption. The owner's fleet is "the existing cars plus 30 more", so the true total is the existing count plus 30. If there are 6 existing cars, 36 is right; if the owner meant 30 in total, 30 is right. The plan uses 36 as the planning figure and shows 30. The order below covers both, so the difference does not change the first purchase. Locomotives (6) need no resistor wheelsets; each must be proved detected when stopped with no functions on (wheelset note, step 8). An unpowered dummy loco would need them.

## 2. Axles per car, margin and heat

Rule: four per car, per the wheelset note, which sets the fit by the tail truck of a train being the only part in a block. Two per car only after a passing bench result.

The wheelset note's 2.48:1 at 12 V is for two 5.1 kohm axles. For 3.3 kohm the same case gives 3.83:1 (calculated I = V / R, margin over 1.9 mA).

| Case | Axles sensed | 12 V | 16 V |
|---|---|---|---|
| Four per car, tail truck only in block | 2 x 3.3 kohm | 7.27 mA, 3.83:1 | 9.70 mA, 5.10:1 |
| Four per car, one chip failed open on the tail truck | 1 x 3.3 kohm | 3.64 mA, 1.91:1 | 4.85 mA, 2.55:1 |
| Two per car, tail truck only in block | 1 x 3.3 kohm | 3.64 mA, 1.91:1 | 4.85 mA, 2.55:1 |
| Two per car, that chip failed open | none | undetected, block reads CLEAR | undetected |

Heat per chip (one axle, V squared over R): 44 mW at 12 V, 59 mW at 14 V, 68 mW at 15 V, 78 mW at 16 V and 147 mW at the NMRA ceiling of 22 V. The 1206 chip is rated 0.25 W (taken from the part description; datasheet not re-read), so 78 mW is 31% of rating at 16 V and 147 mW is 59% at 22 V. Heat is per axle and does not change with four or two per car.

Booster load of the fleet (calculated, sum of V / R):

| Fit | 12 V | 16 V |
|---|---|---|
| 144 axles (36 cars, four per car) | 524 mA | 698 mA |
| 120 axles (30 cars, four per car) | 437 mA | 582 mA |
| 72 axles (36 cars, two per car) | 262 mA | 349 mA |
| 60 axles (30 cars, two per car) | 218 mA | 291 mA |

The load is spread over the blocks the cars stand in. The worst-case steady load for the whole layout was 4.6 A at 16 V (part B of review/turnout-interlock-2026-12-21.md, section 1).

Two per car, one axle per truck, needs the bench test to pass. Part B and the wheelset note give different thresholds, so the rule used here is the arithmetic: one 3.3 kohm axle per truck meets 2:1 only if the BD20 detects a resistance of at least 6.6 kohm (twice 3.3 kohm). The 10.2 kohm figure in the wheelset note applies to the factory 5.1 kohm sets (twice 5.1 kohm). Four per car needs a passing value of at least 3.3 kohm (per-truck 1.65 kohm, doubled).

## 3. Bill of materials (CAD)

| Item | Source | Price | Quantity | Cost |
|---|---|---|---|---|
| Yageo RC1206FR-073K3L, 3.3 kohm 1% 0.25 W 1206, cut tape | DigiKey.ca, 38,710 in stock, read 2026-12-20 | $0.0446 CAD each at 100 (1: $0.18, 10: $0.085, 1,000: $0.02712) | 200 | $8.92 CAD |
| Wire Glue, electrically conductive, 9 mL | Electronix Express (US store), $6.50, SKU 03WIREGLUE, read 2026-12-20; currency not named, taken as USD | $6.50 USD x 1.4426 = $9.38 CAD | 1 jar | $9.38 CAD |
| DigiKey.ca shipping under $100.00 CAD | Search summary only, not confirmed | $8.00 CAD | 1 order | $8.00 CAD |
| Total | | | | $26.30 CAD |

Notes on the table:

1. Order cut tape, not Digi-Reel. Digi-Reel adds a $9.50 reeling fee on every order (DigiKey page, 2026-12-20).
2. Spares. 200 chips cover 144 axles with 56 spare (39%), which allows for chips lost, cracked or glued wrongly in a first build. For 30 cars it leaves 80 spare. If the owner chooses two per car after the bench test, 100 chips cover 72 axles and the total falls to $21.84 CAD. Order 200 now: the price difference is $4.46 CAD, and the chips are needed for a retry.
3. Wire Glue shipping to Canada, duty, GST and the Electronix Express minimum order are not known. The $26.30 CAD total includes no cost for them. A US order may need a second shipping charge not shown here.
4. Wire Glue quantity per axle is not known. One 9 mL jar is the planned start; the Golden State museum and Chubb use Wire Glue with 1206 chips (wheelset note, homemade methods). If the trial shows it dries out or runs short, a second jar is $9.38 CAD plus shipping.
5. The chips and glue do not come from Smart Hobby, so they cannot ship with the CSB1. They are two separate orders from DigiKey.ca and Electronix Express. Delivery of the CSB1 does not bring them.

Tools and consumables (not priced; the owner to say what is already on hand):

1. Multimeter with a kohm range. Many meters misread a DCC waveform, so use it for resistance on an unpowered axle only.
2. Fine tweezers and a magnifier or a head loupe; 1206 chips are 3.1 x 1.6 mm.
3. Gel CA (cyanoacrylate), not priced, used to set the chip and to overcoat the joint.
4. Toothpicks or a fine brush to place glue.
5. Wheel gauge (NMRA back-to-back) to check each wheelset after fitting. The HO back-to-back gap was not obtained in the earlier notes (NMRA S-4.2 PDF returned 404); the gauge sets it.
6. Optional: conductive ink pen, an alternative to Wire Glue (about $25.00 USD per 100 axles, forum claim, not confirmed). A trial of both on a few axles is in the wheelset note's step 10.

Wheelsets, only if the cars do not already have metal insulated ones: Intermountain 40070, 33 in, 12 per pack, $20.99 CAD (OVR Trains, out of stock on 2026-12-20). 144 axles need 12 packs ($251.88 CAD); 120 axles need 10 packs ($209.90 CAD). Plastic-wheel cars also need new wheelsets. The wheel size (33 in or 36 in) of each car is not known and sets the product.

Cost with and without new wheelsets: $26.30 CAD on existing metal insulated wheelsets; $278.18 CAD for 36 cars with new wheelsets ($26.30 + $251.88), before CA and shipping for the wheelsets.

Labour: 5 to 10 minutes per axle for a first build (Ron's estimate), 10 to 24 hours for 120 to 144 axles. Practised builders in the sources work faster.

## 4. Build steps per axle

Sources: NCE BD20 manual p.4, Chubb (C/MRI Applications Handbook, ch. 2, pp.2-12 to 2-14), as set out in the wheelset note. These are the steps for the first trial axles; the owner or member records any change.

1. Check the wheelset. It must be a metal wheelset with one wheel insulated from the axle. Meter between the two wheels: an open circuit proves the insulation.
2. Mark the axle for traceability (car number, truck, position) on a tag or in the record below.
3. Set the chip with a small amount of CA across the insulating gap between wheel and axle (beside or across the bushing, per Chubb Fig. 2-7c to 2-7e). Keep CA off the chip ends; glue on the ends blocks contact.
4. Join each chip end to its metal (wheel on one end, axle on the other) with Wire Glue. Keep the glue and any other material clear of the flange and the back of the wheel, which bear on turnout guard rails.
5. Let the joint dry overnight before metering (Chubb does this).
6. Meter the axle. Expect about 3.3 kohm (1% chip, plus the meter's error and joint resistance). Near zero is a short; open is a failed joint or a chip glued on its end. Reject and redo any axle outside the owner's chosen tolerance.
7. Overcoat the joint with CA once the reading is good, to protect it from flaking. Meter again after the overcoat cures.
8. Check back-to-back with the wheel gauge and that the wheelset spins free in the truck.
9. Refit to the truck and meter across the rails of the car on a test strip, wheel to wheel, before the car goes onto the layout.

Failure modes the steps guard against: glue on the chip ends, a broken conductive joint, a conductive material that is past its shelf life or untested before dry, and flaking silver without an overcoat (wheelset note, homemade failure modes). No failure-rate data was found for any method. An open resistor is silent in service; the block reads CLEAR under that car.

## 5. Marking a fitted car, and the record

Marking. The owner or member should choose one small visible mark, so that a fitted car can be told from an unfitted one by eye: a dot of paint on the underside of the car or a label inside it, with the number of axles fitted (2 or 4). The mark must not affect clearances, uncouplers or planned RFID readers. The repo does not specify a mark; this is for the owner to choose.

Record. The repo has no rolling-stock roster. `kitt/locos/roster.toml` lists locos only. The one car on record is CP 505972, an item in `hardware/wiring/inventory.toml` (as a note in an RFID item, not as its own car record). The fitting place options are:

1. `hardware/wiring/inventory.toml`, as one `[[items]]` row per car, or
2. `docs/inventory.md` (the inventory document), or
3. a new car roster alongside `kitt/locos/roster.toml`.

The inventory is the open PR #132 (family/W-inventory-132.md), so a change to it should go through that task. Which place to use is the owner's decision (open point 6). This plan changes none of them.

Fields to keep per car: car number, wheel size (33 in or 36 in), truck type, original wheelsets metal-insulated or not, axles fitted (2 or 4), date fitted, meter readings per axle (kohm), who fitted it, test date and result, and last roll-through date.

## 6. Bench test of the BD20 threshold

Waits for the command station to be powered under D-215. Nothing here is to be done until Ron records both conditions of D-215 as met (H6 checks passed and Q-011 decided) and the owner or the person at the hardware gives the yes for the power-on.

Before the fleet is fitted:

1. Set the BD20 at 4 turns on the longest block, with any desensitising resistor fitted, LOGIC wired to the Mega input exactly as in service, and the track at the in-service voltage. Read the result on KITT LINK, not on the BD20 LED (wheelset note, step 3). Record the track voltage and the meter used.
2. Threshold with the owner's breadboard resistors, clipped across the rails in descending order: 22, 18, 15, 12, 10, 8.2, 6.8, 5.6, 5.1, 4.7, 3.9, 3.3 kohm. A value passes when the block reads OCCUPIED within 2 s and stays OCCUPIED for 1 minute. Record the largest value that passes.
3. Decision from that result:
   1. 6.6 kohm or more: two per car meets 2:1 with 3.3 kohm chips (the wheelset note's table lists the same range for homemade at two per car).
   2. 3.3 kohm up to 6.6 kohm: four per car.
   3. Under 3.3 kohm: no fit in this plan meets 2:1. Stop and report to the owner before anything more is built or bought.
4. One car: fit one car with four metered axles, set it alone on a block. It must read OCCUPIED within 2 s and stay OCCUPIED for 1 minute, at 12 V if the supply allows and at the in-service voltage. Roll it over the block in both directions. Then test the tail case: a car with only its tail truck in the block.
5. One train: fit the cars that make up one train, run it in loops with KITT logging each OCCUPIED to CLEAR transition. Accept when no block clears under the train for longer than `clear_holdoff_s` (1 s). The number of laps is the owner's to set (wheelset note, open point 6).
6. Prove each locomotive detected while stopped with no functions on (wheelset note, step 8).

Steps 4 and 5 are blocked on power. Metering and the first axle trial do not need it.

## 7. Task card text

Title: Fit homemade 3.3 kohm resistor wheelsets to the rolling stock

One line: Build, meter and mark four 3.3 kohm chip axles per car, test one car and one train on the BD20, and record the result.

Hands-on task. A member takes it themselves (D-339); Ron records the assignee at the next check-in and does not approve or refuse it. Buying the parts needs the owner's approval (D-264); the quantities and prices are in review/wheelset-3k3-plan-2026-12-21.md, section 3. Nothing is bought until the owner says yes.

Steps:

1. Count the cars. For each, record wheel size (33 in or 36 in), truck type and whether its wheelsets are metal with one wheel insulated. Settle 30 or 36 cars with the owner.
2. With the owner's yes, order 200 Yageo RC1206FR-073K3L chips (DigiKey.ca, cut tape, about $8.92 CAD) and one 9 mL Wire Glue (Electronix Express, about $9.38 CAD), about $26.30 CAD with DigiKey shipping. These do not ship with the CSB1.
3. Check the tools on hand: meter with a kohm range, fine tweezers, magnifier, gel CA, wheel gauge.
4. Build three trial axles. Meter each after an overnight cure and again after the CA overcoat. Reject any axle that reads open or near zero.
5. Build the rest of the axles for the cars of one train, four per car, and mark each fitted car. Meter every axle.
6. Add the cars to the chosen record (inventory or a car roster) once the owner has said where it goes.
7. Bench test one car, then one train, on the BD20 as in the plan, section 6. Record track voltage, meter, results.
8. Report the result to Ron. Fit the remaining cars only after the owner's yes to the result.

Blocked on: command station powered (D-215), for steps 7 and 8 only. Steps 1 to 6 can start before that, once the purchase has the owner's yes.

## 8. Open points

1. Car count: 30 or 36? How many cars exist now, and which have metal insulated wheelsets, and what wheel size?
2. SPENDING: may a member order the chips and Wire Glue ($26.30 CAD, about $17.38 CAD unconfirmed)? Shipping, duty and tax from Electronix Express (US) are not known.
3. Wire Glue and DigiKey shipping are search or page figures not confirmed at checkout; the Wire Glue listing currency is not stated.
4. The 0.25 W rating of the 1206 chip is taken from the part description; the datasheet was not re-read.
5. Track voltage is not measured. The old supply was 12 V; DCC-EX recommends 14 to 16 V. At 12 V two per car gives 1.91:1.
6. Where is the car record kept: inventory.toml, docs/inventory.md or a new car roster? The inventory work is in the #132 task.
7. Marking: which mark does the owner want?
8. Bench test: how many laps for the train acceptance, and how often to roll every car through a block to find failed chips?
9. The LOGIC input on the Mega may cut BD20 sensitivity (HUB Division test); only the bench test settles it.
10. Are any locomotives unpowered dummies? Those need resistor wheelsets like cars.
11. Factory JB 5.1 kohm is the wheelset note's preferred fleet fit ($693.70 CAD for 36 cars at four per car); homemade 3.3 kohm is its fallback. This plan does not change that recommendation. The fleet choice should follow the bench test.
12. Labour of 5 to 10 minutes per axle is an estimate; no failure-rate data exists for homemade or factory sets.

## Sources

Repo (origin/coordination, read 2026-12-20): review/resistive-wheelsets-2026-12-20.md; review/bd20-build-vs-buy-2026-12-20.md; review/turnout-interlock-2026-12-21.md (part B, section 8); decisions.md (D-206, D-215, D-339, D-385); family/W-inventory-132.md. origin/main: kitt/locos/roster.toml, hardware/wiring/inventory.toml, docs/commissioning.md.

Web, read 2026-12-20:

- DigiKey.ca, RC1206FR-073K3L: https://www.digikey.ca/en/products/detail/yageo/RC1206FR-073K3L/728766
- Electronix Express, Wire Glue 9 mL (search result, $6.50): https://elexp.com/products/03wireglueconductive-wire-glue
- Bank of Canada, 1.4426 for 2026-12-18: https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/
- NCE BD-20 manual and B. Chubb, C/MRI Applications Handbook ch. 2, as cited in the wheelset note.
