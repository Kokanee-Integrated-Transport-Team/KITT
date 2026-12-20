# Current detection for rolling stock: resistive wheelsets (research, 2026-12-20)

Ron recommends factory resistor wheelsets, JB Wheelsets 5.1 kohm (part 10805 for 33 in wheels, 10605 for 36 in), fitted to all four axles of every car, with homemade 3.3 kohm wheelsets as the fallback. Four per car is the planning fit because this note works to a 2:1 margin over the BD20's best threshold of 1.9 mA at 4 turns. When only the tail truck of a train is in a block, two fitted axles draw 4.71 mA at 12 V (2.48:1) and 6.27 mA at 16 V (3.30:1). With one 5.1 kohm axle per truck the tail truck gives 1.24:1 at 12 V and 1.65:1 at 16 V, so two per car is used only if the bench test below proves the threshold low enough. No failure-rate data was found for factory or homemade wheelsets. The preference for factory sets rests on two facts: the resistor joint is made in the factory (a 1/8 W wire-lead resistor compression-mounted along a split axle, per Chubb, 2014), and every failure mode found in the sources is in a joint the modeller makes with glue or conductive paint. Every wheelset is metered on receipt by either route. The owner's fleet is 6 locomotives and the existing cars plus 30 more. The repo confirms one car, so 36 cars is used here as a working assumption. The locomotives need no resistor wheelsets, but each must be proved detected when stopped with no functions on, a case that a published BD20 test found can fail. At four per car, 36 cars need 144 wheelsets, which is 13 packs of 12 with one pack spare: $480.87 USD, or $693.70 CAD. That is $12.33 USD ($17.79 CAD) per car before the spare pack. Two per car would be 7 packs, $258.93 USD or $373.53 CAD ($6.17 USD, $8.89 CAD, per car). These figures use the Hiawatha Hobbies price of the 10 kohm part, $36.99 USD per 12 (read 2026-12-20); the maker lists the 5.1 kohm parts at $36.99 with no currency named. Conversions use the Bank of Canada rate of 1.4426 for 2026-12-18 and exclude shipping, duty and taxes. Do not use 10 kohm or higher values with the BD20 on KITT. The owner's breadboard resistors (1/4 W carbon or metal film) are electrically suitable at 2.2 kohm and above at 16 V track voltage, or 3.9 kohm and above at 22 V. Use them for the bench threshold test and for a homemade trial, not as the fleet fit. Nothing is bought without the owner's yes.

## The question

The owner asked on 2026-12-20:

1. Buy resistive wheelsets, or make them?
2. Cost and reliability, with reliability the priority.
3. Can the breadboard resistors on hand (through-hole axial, likely 1/4 W carbon or metal film) be used, or is another type needed?
4. Allow for expansion to 6 locomotives and 30 more rolling stock. The repo names one existing car (CP 505972, `hardware/wiring/inventory.toml`), so the fleet is the existing cars (count not confirmed, at least 1) plus 30. This note uses 36 cars as a working assumption and gives per-car costs so the totals can be scaled when the count is known.
5. An NCE BD20, or similar, on every block.

## Basis

- Scale: HO, 22 in radius curves, confirmed 2026-12-09 (`kitt/layouts/oval-4x8/README.md`).
- Command station: the EX-CSB1 was lost in the 2026-12-15 fault (D-206). The replacement is not chosen (Q-047).
- Track voltage: on the EX-CSB1 the track voltage equals the supply voltage (`hardware/parts/ex-csb1.toml`). The only supply on record is "CSB1 power supply (12 V DC)", with model and rating not recorded (`inventory.toml`, `psu_csb1`). The voltage has not been measured. DCC-EX recommend 14 to 16 V for HO, and NMRA S-9.1 gives 8.5 V to 22 V peak, 15 V nominal (as cited in `docs/cirkitt-designer.md`). The figures below are worked at 12 V, 14 V, 15 V and 16 V.
- Detector wiring: the BD20 LOGIC output (open collector, no pull-up) goes to Mega pin 24 with the Mega's internal pull-up, 20 to 50 kohm (`firmware/arduino/kitt_mega/kitt_mega.ino` line 14, `docs/hardware-reference.md`).
- Locomotives: four on the roster now (`kitt/locos/roster.toml`), all with DCC addresses, including BC Rail 688, an M420B cabless booster. No unpowered dummy is listed.

## What the BD20 needs

The BD20 manual (rev 07/01/02, p.3, Table 2, at 0.7 V output with a 10 kohm pull-up to 5 V) gives a typical threshold of 8 mA at 1 turn, 4 mA at 2 turns, 2.5 mA at 3 turns, 1.9 mA at 4 turns and 1.5 mA at 5 turns. Table 1 limits a 5 A booster to 4 turns and a 10 A booster to 2 turns. On a 5 A EX-CSB1 output the best available threshold is therefore 1.9 mA. The manual (p.2) states that the sensitivity is specified with a 500 uA load on the output transistor and that heavier loads give slightly less sensitivity. The values in Table 2 are typical, not minimum, and only one BD20 is to be bench tested.

DCC is a bipolar square wave, so the current magnitude through a resistor across the rails is V / R throughout the waveform, and its peak and RMS values are equal. The manual does not say whether its thresholds are RMS or peak; for a resistor load this does not change the result.

Current per axle and margin over 1.9 mA (calculated):

| R per axle | 12 V | 14 V | 15 V | 16 V | Power at 16 V |
|---|---|---|---|---|---|
| 3.3 kohm | 3.64 mA, 1.91:1 | 4.24 mA, 2.23:1 | 4.55 mA, 2.39:1 | 4.85 mA, 2.55:1 | 78 mW |
| 4.7 kohm | 2.55 mA, 1.34:1 | 2.98 mA, 1.57:1 | 3.19 mA, 1.68:1 | 3.40 mA, 1.79:1 | 54 mW |
| 5.1 kohm | 2.35 mA, 1.24:1 | 2.75 mA, 1.44:1 | 2.94 mA, 1.55:1 | 3.14 mA, 1.65:1 | 50 mW |
| 10 kohm | 1.20 mA, 0.63:1 | 1.40 mA, 0.74:1 | 1.50 mA, 0.79:1 | 1.60 mA, 0.84:1 | 26 mW |

Two axles of the same value in one block double the current: two 5.1 kohm axles give 4.71 mA at 12 V, a 2.48:1 margin.

The largest single resistor that just reaches 1.9 mA is 6.3 kohm at 12 V and 8.4 kohm at 16 V. Chubb (C/MRI Applications Handbook v3.0, ch. 2, p.2-11) gives about 7.5 kohm at 14.2 V and notes that NCE suggest 4.7 kohm, a 1.6:1 margin. He states that reliable detection needs a value much lower than the calculated one and suggests 3.6 kohm for the BD20, slightly over 2:1. On p.2-15 he reports that the resistance of a rolling car measured across the rails swings from the wheelset value up to near open circuit, even on fairly clean track. This note takes 2:1 as the working margin.

The margin falls further in four cases:

1. A long block with a desensitising resistor (500 ohm to 10 kohm, per the manual p.2) has a higher threshold. NCE give no figure for how much higher.
2. A replacement booster rated above 5 A limits the BD20 to 2 turns, a 4 mA threshold. A single 5.1 kohm axle then fails at every voltage up to 16 V, and two 5.1 kohm axles give 1.47:1 at 15 V.
3. The tail of a train. When the last truck of the last car is the only part in a block, only that truck's axles are sensed.
4. The input the LOGIC output drives. See the HUB Division test below.

Case 3 decides the number of resistor axles per car. With one 5.1 kohm axle per truck, the tail truck gives 1.24:1 at 12 V and 1.55:1 at 15 V. With both axles of each truck fitted, it gives 2.48:1 and 3.10:1. Two axles per truck also give redundancy: if one resistor fails open, the truck is still detected, at 1.24:1 to 1.65:1 between 12 V and 16 V. With one axle per truck an open resistor leaves that truck undetected, and the block reads CLEAR under it with no alarm.

The HUB Division, NER, NMRA tested BD20s on its modular layout in 2012; the report is hosted on NCE's help site. With the BD20 feeding an NCE AIU, a single 4.7 kohm axle and a pair of 10 kohm axles were detected reliably. With the LOGIC output wired to a C/MRI SuperMini input as the BD20 manual shows, a single 4.7 kohm axle was not detected at 1, 2 or 3 turns: the output read 4.62 V, 4.00 V and 2.66 V with the on-board LED off, against 0.32 V to 0.36 V with LOGIC disconnected. The group also found that a stopped DCC locomotive with a high-efficiency can motor and no functions on was not detected, and cites the same result from the Northern California and San Luis Obispo Free-mo group. Detection was restored only by changing the wiring: a 5 V supply on terminal 4 and the C/MRI input taken from the relay driver, terminal 3. With that wiring at 3 turns, single 4.7 kohm axles and trucks with two 10 kohm axles were detected reliably. Track voltage is not stated. KITT's Mega input is not a C/MRI input, and its pull-up (100 to 250 uA at 5 V) is a lighter load than the manual's 500 uA, but this result shows that the input the BD20 drives can reduce its sensitivity well beyond "slightly". The bench test and commissioning must therefore be run with LOGIC wired to the Mega exactly as in service.

NCE's own method (manual p.4) uses an 0805, 1/10 W, 4.7 kohm chip, which "will draw about 3 milliamps per wheel set", and says a 10 kohm resistor "will probably need two wheel sets with resistors per car". That agrees with the calculation against single 10 kohm axles. A Trains.com post reports the BD20 working well with 10 kohm; the page returned 403 and was read from a search summary only, and the calculation does not support it at KITT's voltages.

## Buy: options and prices

Prices were read on 2026-12-20 and exclude shipping, duty, GST and PST.

1. JB Wheelsets (Jay-Bee), resistor wheelsets. HO, RP25 contour, 0.110 in tread, 1.000 in axle, pointed ends, machine-turned brass wheels, resistor "contained in the axle" (maker's page). Chubb (p.2-9, 2014) describes the construction as a 1/8 W wire-lead resistor compression-mounted along a special split axle; the maker's page does not give the resistor rating. Listed values are 5.1, 10, 20 and 39 kohm in 33 in (10805, 10810, 10820, 10839) and 36 in (10605, 10610, 10620, 10639), 12 per pack. The maker's page gives $36.99 per pack without naming the currency, has no stock statement for the 33 in and 36 in rows, and states that one resistor wheelset per car is typical. Chubb (p.2-10) states that Jay-Bee make any other value as a special order; the maker's page does not mention this. Hiawatha Hobbies (USD store) lists 10810 at $36.99 USD (16 in stock), 10820 at $36.99 USD (7) and 10610 at $36.99 USD (10). The 5.1 kohm parts are not listed at Hiawatha. Shipping to Canada is not confirmed. A 2018 MRH thread recorded JB as temporarily unavailable, so supply has lapsed before.
2. Logic Rail Technologies, part 150 (33 in) and 152 (36 in). Intermountain metal axle and nickel-plated brass wheels, 10 kohm, 4 per pack, $10.95 (currency not named on the page). Other values on request, with 5.1 kohm and 15 kohm given as examples. Out of stock on 2026-12-20. The page does not state how the resistor is fitted; Chubb (p.2-9, 2014) states that Logic Rail use a surface-mount chip across the insulation gap.
3. Named but not checked: W.S. Ataras Engineering, now Signaling Solutions (Chubb p.2-9 gives 5.1 kohm, surface-mount chip; the 2018 MRH thread links a wheelset price list at wsaeng.com, which could not be read on 2026-12-20 because of a certificate error), and Litchfield Station (named in the 2018 MRH thread, no details).
4. Not suitable or not available: Intermountain (plain wheelsets only), NCE (no resistor wheelset on the 9-1-26 price list), Fox Valley (HO resistor sets no longer found), DCC Concepts (UK OO and EM, fit in 1.000 in North American trucks not confirmed), Roco 40186 and 40187 (European H0, 18 kohm, 24.75 mm axle), Atlas, Rapido and Digitrax (none found).

No Canadian retailer was found for JB or Logic Rail resistor wheelsets. JB 5.1 kohm is the only commercial value found, listed by the maker, that reaches the 1.9 mA threshold with one axle at 12 V. Its stock is not confirmed, and it is single source.

A special-order 3.3 or 3.6 kohm wheelset at two per car (one per truck) would meet 2:1 on the tail truck at 14 V and above: 3.3 kohm gives 2.23:1 at 14 V and 2.55:1 at 16 V; 3.6 kohm gives 2.05:1 and 2.34:1. It does not meet 2:1 at 12 V (1.91:1 and 1.75:1). If the resistor is 1/8 W as Chubb describes, 3.3 kohm dissipates 78 mW at 16 V (62% of 1/8 W) and 147 mW at the NMRA ceiling of 22 V, which exceeds 1/8 W. A 5.1 kohm 1/8 W resistor dissipates 50 mW at 16 V (40%) and 95 mW at 22 V (76%). The special order therefore needs the track voltage held at 16 V or less. Price and lead time are not known.

Reliability of factory sets: no failure-rate data or user reports were found for JB, Logic Rail or Ataras. The factory joint is mechanical, not glue or paint, and is made before the wheelset is shipped. A factory resistor that fails open is as silent in service as a homemade one.

## Homemade: methods, cost and reliability

1. Surface-mount chip on the axle. A chip is set with CA beside or across the insulating bushing of a metal wheelset, joined to the wheel and axle with conductive ink pen or graphite Wire Glue, checked with a meter, and overcoated. This is NCE's method (manual p.4, 0805 chip, conductive ink pen and overcoat pen) and Chubb's Fig. 2-7c to 2-7e (p.2-13). Chubb (p.2-14) quotes John Morrison of the Golden State Model Railroad Museum: the museum fits 1206 chips with CA and Wire Glue, finds Wire Glue works better than anything else it tried, and is on its second reel of 5,000 resistors. Chubb himself lets Wire Glue dry overnight before metering and overcoats with CA. Stephen Priest (KC2018 clinic, reported on the Richmond Terminal RR blog) fitted 10 kohm 1206 chips, one axle per car, to 700+ cars in two half Saturdays. Bruce Carpenter reports 200 wheelsets in the time of a televised football game (Chubb p.2-14). The 1206 chip (0.25 W, 3.1 x 1.6 mm) is the largest the museum found; 0201 was too small for one BD20 user (forum, search summary only).
2. Through-hole axial resistor along the axle, leads fixed to the wheel backs with conductive epoxy or solder. Chubb's original method was an 11 kohm, 1/8 W resistor in holes drilled in metal wheels (p.2-9); Fig. 2-7a and 2-7b (p.2-12) show a 1/8 W lead resistor with conductive epoxy to the inside wheel faces. Lee Nicholas has soldered over a thousand resistors directly to Intermountain wheelsets (Chubb p.2-15). One RMweb poster reported soldering failing on some wheels and suspected cast wheels (search summary only).
3. Resistive paint or graphite as the resistor itself, or a resistor on the truck with wipers on the wheels. Neither is recommended. The paint value is not controlled, and wipers add drag and lose spring tension (Ron's assessment, no source).

Reported failure modes, all in homemade sets:

1. Glue on the chip ends blocking contact (NCE manual p.4 and Chubb p.2-13 both say to keep glue off the ends).
2. An incomplete or broken conductive joint, shown as an open reading on the meter (Chubb p.2-14). Forum posts call this the usual cause of a dead wheelset (search summary only).
3. Conductive pen past its life: Chubb (p.2-14) gives a rated shelf life of 12 months, and the Richmond Terminal author found the pen had a finite life and his was past it.
4. Conductive material tested before it is dry. Chubb waits overnight before metering (p.2-14).
5. Paint not bonding to slick plastic axles, and silver flaking off without an overcoat (forum posts, search summary only).

Material must stay clear of the flange and the wheel backs, which bear on turnout guard rails (Chubb p.2-12 for the flange). No multi-year service record or failure rate was found for any method.

Materials, for 72 axles at two per car (prices read 2026-12-20):

- 1206 chip, Yageo RC1206FR-073K3L 3.3 kohm 1% 0.25 W: $0.0446 CAD each at 100, so $4.46 CAD for 100 (DigiKey.ca, 38,710 in stock). The 4.7 kohm part, RC1206FR-074K7L, is the same price.
- DigiKey.ca shipping under $100.00 CAD: $8.00 CAD (search summary only, not confirmed).
- Wire Glue, 9 mL: $6.50 USD, or $9.38 CAD at 1.4426 (listing seen in search results only, not confirmed).
- Gel CA: not priced.
- Metal insulated wheelsets, if the cars do not already have them: Intermountain 40070, 33 in, 12 per pack, $20.99 CAD (OVR Trains, Tillsonburg ON, out of stock). Six packs cost $125.94 CAD.

The total is $21.84 CAD on existing metal wheelsets and $147.78 CAD with new Intermountain wheelsets, plus CA and wheelset shipping. Both totals include $17.38 CAD of unconfirmed figures (shipping and Wire Glue). Labour at 5 to 10 minutes per axle for a first-timer, including the meter check, is 6 to 12 hours for 72 axles. That rate is Ron's estimate; the Priest and Carpenter reports above show practised builders working much faster.

The homemade route allows 3.3 kohm, which gives 1.91:1 on one axle at 12 V, 2.23:1 at 14 V and 2.39:1 at 15 V. At 14 V and above that meets 2:1 with one axle per truck, which no listed commercial value does. Its weakness is the joint, made by hand and checked only by meter.

## The breadboard resistors

They can be used. At 3.3 kohm a resistor dissipates 78 mW at 16 V (31% of 1/4 W) and 147 mW at the NMRA ceiling of 22 V (59%). Carbon film and metal film both serve; a 5% tolerance changes the current by 5%.

Ron's derating criterion is 50% of rating, 125 mW for a 1/4 W part. That sets the lowest value at 2.05 kohm at 16 V and 3.87 kohm at 22 V; in standard values, 2.2 kohm and 3.9 kohm. At 2.2 kohm the dissipation is 116 mW at 16 V (47%) and 220 mW at 22 V (88%). Chubb (p.2-11) lists 2.2 kohm as a usable value for the BD20, provided the resistor's power rating is not exceeded, and warns that 1 kohm at 14.2 V (0.202 W) exceeds the 1/8 W and 0.1 W parts used in wheelsets and can damage plastic parts nearby. Tie the final floor to the measured track voltage from step 2 below.

The values in the kit are not confirmed; read the colour bands or measure each one. The physical fit is the open question. A full-size 1/4 W body (Yageo CFR-25) is 6.3 mm long and 2.4 mm in diameter; the miniature 1/4 W body (CFR-25S) is 3.4 x 1.9 mm. The body turns with the axle and must clear the truck bolster, the brake detail, and anything between the rails: uncoupling magnets, the planned RFID readers and turnout throwbars. The HO back-to-back gap and the axle diameter were not obtained; measure them on one truck.

Use them for the bench threshold test (below) and, if wanted, a homemade trial on a few cars. For a homemade fleet, 1206 chips are smaller, lighter and cheaper at $0.0446 CAD each.

## Fleet cost and booster budget

Fleet: 6 locomotives and the existing cars plus 30, taken as 36 cars. JB prices are taken as $36.99 USD per pack of 12, from the Hiawatha listings of the 10 and 20 kohm parts; the USD price of the 5.1 kohm parts is not confirmed. That is $3.08 USD per wheelset, $12.33 USD ($17.79 CAD) per car at four per car and $6.17 USD ($8.89 CAD) per car at two. USD is converted at 1.4426 CAD (Bank of Canada, 2026-12-18).

| Fit | Wheelsets | Packs | Cost |
|---|---|---|---|
| Locomotives, decoder current | 0 | 0 | none (prove each stopped, no functions on, on a block) |
| Trial, JB 5.1 kohm, one pack per wheel size | 12 or 24 | 1 or 2 | $36.99 to $73.98 USD ($53.36 to $106.72 CAD) |
| JB 5.1 kohm, four per car (planning fit) | 144 | 13 (12 spare) | $480.87 USD ($693.70 CAD) |
| JB 5.1 kohm, two per car (only if the bench test reaches 10.2 kohm) | 72 | 7 (12 spare) | $258.93 USD ($373.53 CAD) |
| Homemade 3.3 kohm chips, two per car, existing metal wheelsets | 72 | n/a | $21.84 CAD plus CA ($17.38 CAD unconfirmed) |
| Homemade 3.3 kohm chips, two per car, new Intermountain wheelsets | 72 | 6 | $147.78 CAD plus CA and shipping ($17.38 CAD unconfirmed) |

The trial packs count toward the fleet order. The split between 33 in and 36 in wheels is not known; it sets the pack mix and may add a pack. Homemade at four per car needs 200 chips, $8.92 CAD.

BD20s: the test track has 6 blocks with 1 BD20 fitted, so 5 more are needed. The NCE MSRP list dated 9-1-26 (p.2) gives the BD20, 524-205, at 19.95 with no currency stated anywhere on the list. That figure is not converted and no total is given; a dealer price in a named currency is needed. The number of BD20s for the full layout depends on its block count, which is not known yet.

Booster load (calculated, I = V / R per axle, summed):

| Fit | 12 V | 16 V | Share of 5 A at 16 V |
|---|---|---|---|
| 72 x 5.1 kohm | 169 mA | 226 mA | 4.5% |
| 144 x 5.1 kohm | 339 mA | 452 mA | 9.0% |
| 72 x 3.3 kohm | 262 mA | 349 mA | 7.0% |

This load is spread over the blocks and booster districts the cars stand in. Locomotive running and sound current is not included; read it from the replacement command station's current display. The resistor load does not change the BD20 turn limit, which is set by the booster rating.

## Recommendation and order of work

1. Choose the replacement command station (Q-047) with outputs rated 5 A or less on every BD20 district, so that 4 turns (1.9 mA) is allowed. A higher rating limits the BD20 to 2 turns and needs this design reworked.
2. Set the track supply to 14 V to 16 V, per the DCC-EX HO recommendation, and record the supply model, rating and measured voltage. Many meters misread a DCC waveform; record the meter used.
3. Bench threshold test, using the breadboard resistors, after steps 1 and 2. Use one BD20 at 4 turns on the longest block, with any desensitising resistor fitted, its LOGIC output wired to the Mega input exactly as in service, and the track at the in-service voltage. Read the result on KITT LINK, not on the BD20 LED. Meter each test resistor, then clip it across the rails in descending order: 22, 18, 15, 12, 10, 8.2, 6.8, 5.6, 5.1, 4.7, 3.9 and 3.3 kohm, using series pairs from the kit where a value is missing. A value passes when the block reads OCCUPIED within 2 s and stays OCCUPIED for 1 minute without a CLEAR. Record the largest value that passes, the measured track voltage, the meter used, the number of turns, any desensitising resistor and the BD20 used. Half of the largest passing value is the largest per-truck resistance that gives 2:1.
   - 10.2 kohm or more: two JB 5.1 kohm per car (one per truck) meet 2:1. The calculation predicts this result will not be reached (6.3 kohm at 12 V, 8.4 kohm at 16 V).
   - 6.6 kohm to under 10.2 kohm: four JB 5.1 kohm per car, or homemade 3.3 kohm at two per car.
   - 5.1 kohm to under 6.6 kohm: four JB 5.1 kohm per car.
   - Under 5.1 kohm: no fit in this note meets 2:1. Stop and report to the owner before anything is bought. The HUB Division wiring (terminal 4 powered, input taken from terminal 3) is one possible remedy; it is a wiring change, is not verified for the Mega, and needs the owner's decision.
4. Count the cars, and record for each its wheel size (33 in or 36 in), truck type, and whether its wheelsets are metal with one wheel insulated.
5. With the owner's yes, buy one JB 5.1 kohm pack per wheel size. Meter every wheelset (expect about 5.1 kohm; near zero is a short, open is a failed resistor). Fit them to the cars that make up one train, at the fit step 3 calls for, and run that train in loops with KITT logging every OCCUPIED to CLEAR transition. Accept when no block clears under the train for longer than `clear_holdoff_s` (1 s). The number of laps for acceptance is for the owner to set.
6. With the owner's yes, order the rest at four per car, or two if step 3 reached 10.2 kohm, with one spare pack.
7. Commission every block as `docs/commissioning.md` describes, with track power on at the in-service voltage and LOGIC wired as in service. Use a test resistor of twice the fleet's per-truck resistance, placed at both ends and the middle of the block: 5.1 kohm for four per car (2.55 kohm per truck), 10.2 kohm for two per car (5.1 kohm per truck). A single 5.1 kohm axle proves only 1:1 for a two-per-car fleet.
8. Prove each locomotive detected on one block while stopped, with lights off, sound muted and no functions on. The HUB Division and the Free-mo group both found a stopped locomotive with no functions undetected on a C/MRI input. The idle current of KITT's decoders is not confirmed. A locomotive that is not detected needs its own fix, which is not covered here.
9. Roll every car through one commissioned block at an interval the owner sets, to find resistors that have failed open. An open resistor is silent in service: the block reads CLEAR under the car.
10. If JB 5.1 kohm cannot be obtained, use the homemade method: 1206 chips at 3.3 kohm on metal insulated wheelsets, two per car only if step 3 reached 6.6 kohm and four per car otherwise, metered after an overnight cure and overcoated with CA. Choose the joint material after a trial of Wire Glue against conductive ink pen on a few axles. Wire Glue is the leading candidate from the Golden State museum and Chubb reports above, which are not failure-rate data.

`docs/commissioning.md`, "Before you start" step 1, says to leave track power off and place locos or resistor wheelsets by hand. The BD20 senses track current, so with power off every block reads CLEAR and the step cannot pass. The step should say that track power is on.

Every car should be fitted. With a resistor on the last car only, a break-in-two leaves the cut-off cars undetected, and a car standing alone or set out on a bypass is undetected. In each case the block reads CLEAR while it is fouled.

## Open points for the owner

1. Do you agree with JB 5.1 kohm at four per car as the planning fit ($480.87 USD, $693.70 CAD, for 36 cars; $12.33 USD per car), two per car only if the bench test reaches 10.2 kohm, and homemade 3.3 kohm as the fallback?
2. SPENDING: may Ron price one JB 5.1 kohm trial pack per wheel size delivered to Canada, and ask JB and Logic Rail for a price and lead time on 3.3 or 3.6 kohm wheelsets, before anything is ordered? Nothing is bought without your yes.
3. SAFETY: which supply voltage will the replacement command station run at, and is each output rated 5 A or less? The track voltage sets the heat in every resistor across the rails (a 1/8 W 3.3 kohm wheelset exceeds its rating above about 20 V), and the supply on record is unidentified and was on the bench during the 2026-12-15 fault.
4. How many cars are there now, and which have 33 in or 36 in wheels, metal or plastic?
5. If the bench test with LOGIC wired to the Mega finds the threshold under 5.1 kohm, do you want the HUB Division wiring (terminal 4 powered, input from terminal 3) tried? It changes the detector wiring.
6. How many laps should the trial train run without a dropout before the rest is ordered?
7. How often should every car be rolled through a commissioned block to find failed resistors?
8. SPENDING: five more BD20s for the test track. The NCE list price is 19.95 with no currency stated; may Ron get a dealer price?
9. Should `docs/commissioning.md` be corrected to say track power is on when detectors are checked?
10. Is any locomotive, now or planned, an unpowered dummy? A dummy needs resistor wheelsets like a car.

## Not verified

- The track voltage of the replacement command station.
- The BD20 threshold with LOGIC on a Mega input with the internal pull-up (20 to 50 kohm). The manual (p.2) says heavier loads than 500 uA give slightly less sensitivity, and the Mega's load is lighter, but the HUB Division test found a C/MRI input cut sensitivity far more than that. Only the bench test settles it.
- Unit-to-unit variation between BD20s; Table 2 gives typical values only.
- The increase in threshold from a desensitising resistor on a long block.
- The JB 5.1 kohm price in USD, its stock, shipping to Canada, whether the resistor is still 1/8 W (Chubb, 2014), whether special-order values are still offered, and the axle material. Hiawatha lists the JB finish as Black Nickel; the maker's page says Gun Metal for the 33 in and 36 in sizes.
- The Logic Rail price currency and resistor construction today.
- Long-term reliability of any resistor wheelset, factory or homemade. No failure-rate data was found for any route.
- These returned 403 and were read from search summaries only: NCE's "BD20 installation and sensitivity notes" (its "4.7 kohm single axle or a pair of 10 kohm" wording also appears in the HUB Division report), the Trains.com threads, and the RMweb thread. The 0201 chip report, the soldering failure on cast wheels, the "usual cause of a dead wheelset" statement and the plastic-axle and flaking reports come from these.
- The DigiKey shipping charge, the Wire Glue listing, and the silver pen price (about $25.00 USD per 100 axles, forum claim).
- W.S. Ataras / Signaling Solutions and Litchfield Station: not checked.
- The HO back-to-back gap (NMRA S-4.2 PDF returned 404), the axle diameter, and the fit of a 1/4 W axial resistor in KITT's trucks.
- Decoder idle current of KITT's locomotives.
- The labour estimate of 5 to 10 minutes per axle.

## Sources

Repo, origin/main, read 2026-12-20: `hardware/parts/nce-bd20.toml`, `hardware/parts/ex-csb1.toml`, `hardware/wiring/inventory.toml`, `hardware/wiring/kitt-system.toml`, `hardware/bom/parts.csv`, `firmware/arduino/kitt_mega/kitt_mega.ino`, `docs/commissioning.md`, `docs/hardware-reference.md`, `docs/cirkitt-designer.md`, `docs/full-size-layout.md`, `kitt/layouts/oval-4x8/README.md`, `kitt/locos/roster.toml`.

Web, all read 2026-12-20:

- NCE BD-20 manual, rev 07/01/02 (pp.2 to 4): https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199
- NCE MSRP price list dated 9-1-26: https://www.ncedcc.com/_files/ugd/f2c702_cdf41352aaac4330ac84a3d1ea4d249a.pdf
- HUB Division, NER, NMRA, BD20 sensitivity tests with C/MRI (2012), hosted on NCE's help site: https://ncedcc.zendesk.com/hc/en-us/article_attachments/200585105
- B. Chubb, C/MRI Applications Handbook v3.0, ch. 2, pp.2-9 to 2-15, (c) 2014: https://cdn.shopify.com/s/files/1/0947/9088/files/CHB-02_Detection_Fundamentals.pdf
- DCC-EX EX-CSB1 full guide (page dated 2026-12-11): https://dcc-ex.com/mkdocs-test/support/ex-csb1/ex-csb1-full-guide/
- A. Gartner, Wiring for DCC, block detection: https://wiringfordcc.com/blockdet.htm
- MERG BDC1 (2007): https://merg.org.uk/merg_resources/dcc/download/BDC1_txt.pdf
- Digitrax KB607 (updated 2011-08-06): https://www.digitrax.com/tsd/KB607/resistance-wheel-sets/
- JB Wheelsets resistor page: https://www.jbwheelsets.com/resistor.html
- Hiawatha Hobbies, JBW10810: https://hiawathahobbies.com/products/jb-wheelsets-33-resistor-wheelsets-10k-ohm-pointed-axle-ends-rp25-contour-0110a-tread-black-nickel-wheel-finish-12pk-jbw10810
- Logic Rail Technologies, HO detectable wheelsets: https://www.logicrailtech.com/xcart/product.php?productid=16236
- Intermountain wheels: https://www.intermountain-railway.com/wheels.htm
- OVR Trains, Intermountain 40070: https://www.ovrtrains.com/intermountain-railway-40070-ho-33-inch-high-detail-insulated-brass-wheelsets-12-pkg-
- MRH forum, sources of HO resistor wheelsets (2018): https://forum.mrhmag.com/post/sources-of-ho-resistor-wheelsets-12211425
- Richmond Terminal RR blog (2018, updated 2024), including the Stephen Priest KC2018 clinic: https://richmond-terminal.blogspot.com/2018/10/detecting-trains-for-signaling.html
- Bachmann forum, 2018-09-30: https://www.bachmanntrains.com/home-usa/board/index.php?msg=259643
- cbn1959 blog, 2011-07-09: https://cbn1959.blogspot.com/2011/07/success-at-resistor-wheels.html
- Yageo CFR datasheet V.2, 2023-09-27: https://cdn.sparkfun.com/assets/a/9/3/0/e/yageo-cfr_datasheet.pdf
- DigiKey.ca, RC1206FR-073K3L: https://www.digikey.ca/en/products/detail/yageo/RC1206FR-073K3L/728766
- DigiKey.ca, RC1206FR-074K7L: https://www.digikey.ca/en/products/detail/yageo/RC1206FR-074K7L/728887
- Bank of Canada daily exchange rates (1.4426 for 2026-12-18): https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/
- Wire Glue 9 mL listing (search result only): https://reach.dog/shop/electronix-express/products/03wireglueconductive-wire-glue
- Not read (certificate error): https://www.wsaeng.com/
- Search summaries only (pages returned 403): https://ncedcc.zendesk.com/hc/en-us/articles/203665289-BD20-installation-and-sensitivity-notes, https://forum.trains.com/t/installing-axle-resistors-for-block-detection/304721, https://forum.trains.com/t/adventures-in-resistor-wheelsets-part-2/226513, https://forum.trains.com/t/axle-brushing-electric-pickups-reliable/327007, https://www.rmweb.co.uk/forums/topic/46618-soldering-query/, https://dccwiki.com/Measuring_Track_Voltage
