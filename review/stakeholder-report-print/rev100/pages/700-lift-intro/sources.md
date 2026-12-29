# Sources for 700-lift-intro (Loading Lift at A)

Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = E-load-lift-fridge.corrections.md (overrides the sheet).

| Fact on the page | Source |
|---|---|
| Fridge barrel releases the can; outlet ramp 5 degrees to the cart | sheet 2.4 rows "Release barrel", "Outlet ramp" (I172 body; I172 2026-12-20 22:49) |
| Fridge "parked" | sheet 2.4 "Whole unit" (I172 riley316 2026-12-27 04:20) |
| Loader at the top, the owner's existing loader, tested; status BUILT, TESTED | sheet 2.1 "Loader at the top" (I173 2026-12-23 item 1) |
| Beer on train, sensor 4, NO, held 300 ms | sheet 2.1 "Sensor 4"; 4.2 row "Beer on train" (P189 main.py:41, :59, :115) |
| Top and bottom limit switches, NC in the code | sheet 2.1 "Limit switches" (P189 main.py:57) |
| LED strips 2 x 90 WS2812; 202 LEDs in one chain | sheet 2.1 "WS2812 LED chain" (P189 main.py:65-75) |
| FLOW panel 182 x 212 mm, 18 LEDs, 25 mm proud, about 1.1 A at full white (est.); DESIGNED | sheet 2.1 "FLOW backlit panel" (I173 2026-12-22 item D) |
| GT2 belt, 2 mm pitch, 20-tooth pulley, 1:1, 1/16 step, 80 steps/mm | sheet 2.1 "Drive" (P189 main.py:92-94) |
| Stepper on TMC2209; type not recorded; position not stated | sheet 2.1 "Motor" (WC 4.1); Corr item 3 (motor position not stated) |
| Cart, beer-on-cart switch NO, held 1 s | sheet 2.1 "Beer-on-cart switch"; 4.2 (main.py:39, :58, :111) |
| Bottom frame 190 x 110 mm, 60 mm high | sheet 2.1 "Bottom frame" (ST line 21) |
| Foam pads at the foot | sheet 2.1 "Foam pads" (I173 2026-12-25 05:20) |
| No brake fitted; required, not waived; part not chosen | sheet 2.1 "Brake"; 4.6 D-540, D-754; C6 |
| Machine "built and it works", no test record; BUILT, TESTED | sheet 2.1 row 1 (I173 2026-12-25 05:20, 2026-12-27 03:17) |
| Rev G bench board: motor runs 20 mm/s up and down, driver current not set, sequence not confirmed | sheet 2.1 "Bench status" (P189 README.md:5) |
| Rev H, ten ordered, not received; BOUGHT | sheet 2.3 "Board order" (D-530; I153 2026-12-27 04:25) |
| Card, station stop, rail relays: coordinator's paper design, PROPOSED | sheet 2.2 (LH, proposed) |
| Fill: beer-on-cart held 1 s within 30 s of GO | sheet 5.1 step 3 (main.py:682-687) |
| Lift: first trip 50 mm/s measures shaft 500 to 3500 mm; then 150 mm/s, 25 mm/s last 100 mm | sheet 5.1 step 4 (main.py:98-105) |
| Load: sensor 4 300 ms within 10 s | sheet 5.1 step 5 |
| Return: beer-on-cart off 0.5 s after arrival | sheet 5.1 step 7 |
| Driver enabled at all times, also FAULT and STOPPED; full current holds the cart | sheet 3.3 item 9 (main.py:128, :456-459; WC 5) |
| Supply lost or reset: driver off, cart drops; lift designer asks for a waiver; decision stands | sheet 3.3 item 8; 6.1 "24 V lost", "Power loss with a can"; C6 |
| Brake holds a full can without power; before Pi link and live tests | sheet 4.6 D-540 / D-671 / D-754 |
| Station e-stop removes motor power directly; master e-stop; none through the Pi | sheet 4.6 D-509 |
| Pi link USB through J5 and isolated adapter; no wireless; stop on lost heartbeat | sheet 4.6 D-267, D-333, D-344 (3) |
| Train held until BOTTOM; wait below track with can, earlier departure, each subject to a check | sheet 4.6 D-265/D-294, D-804, D-811 |
| Track: fail-safe relay in section feed driven by cart-at-bottom switch | sheet 4.6 D-506 |
| ELEV-LOAD-01 at place A, bypass track beside the fridge, Phase 1 | sheet 1.1 item 1 (D-719, D-739); 4.6 D-739 |
| Track straight 193 mm from the wall (model); earlier host figure about 183 mm, open; lift placed on site to meet it | Corr item 2 (I173 comments 2026-12-22 item 2, 2026-12-23 item 1; D-426) |
| Rail height about 2.30 m (host), 2.40 m in models, not measured | sheet C23 (D-523; I173 2026-12-27 04:26) |

Not sourced, left out or marked not known: motor type, motor position, shaft travel as built (not known; lift designer).

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| Table column "Why it matters" (host, sample page 50: no table without why it matters) | rows below |
| Foam the only drop protection today | sheet 2.1 Brake (none fitted), Foam pads; 6.1 "Power loss with a can on the cart" |
| Rev H replaces the Rev G bench board; proposed one per machine, ten boards | sheet 2.3 paragraph after the table (I153 2026-12-21 03:24); 4.6 last rows |
| Stepper: no rear shaft for a brake (not confirmed) | Corr item 5 (I173 comments 8110654576, 8111475567) |
| Lamps: the panel needs its own 5 V converter | sheet 3.3 item 10 (LH 3.3) |
| Power-up: both limits on FAULT; else homes down at 50 mm/s by itself (moved from 704) | sheet 5.1 steps 0, 1 |
| Stop: STOP wire low or message halts; RESET or button 1 s restarts and homes (moved from 704) | sheet 5.1 "any" row |
| Hold: on supply loss or reset the cart drops to the foam | sheet 3.3 item 8; 6.1 "24 V lost" |
| Brake waiver asked, not granted | sheet C6 (D-754; I173 2026-12-25 05:20, 2026-12-27 03:17, 04:06) |
| "Main computer link" in place of "Pi link" | host marks, sample page 12 ("Main computer" struck, R.O.N.A.L.D.) |
| Supply: one 24 V main supply with buck converters; model and rating not known | host marks, sample pages 184 and 187 ("24V MAIN AND BUCK CONVERTOR"), decision of 27 December |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Rev G bench board: motor 20 mm/s up and down on the breadboard; current not set; full sequence not confirmed (status of 4 December); status "BUILT, TESTED in part" | PR 189 firmware/beer_elevator/README.md line 5 ("Status 2026-12-04: bench testing. The motor runs on the breadboard (20 mm/s up and down test). Driver current still to be set, and the full sequence is not confirmed.") |
| "the owner's existing loader" replaced by "existing loader, tested (lift designer)": "owner" is not a role in the report; the source says only that the existing loader is already tested | I173 comment 2026-12-23 01:38 item 1 |
| Stepper motor: stated NEMA 17, 17HS19-2004S1, 2.0 A, 0.59 N.m (seller's listing, label not read); for this lift not known (the comment does not say which machines it covers); drawing label "type not confirmed, position not stated" | I173 comment 2026-12-27 03:17, "Your five things" item 4 |
| Layout only: Power-up, Train and Supply bullets shortened to fit, facts unchanged | |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 'Decided by the host', Supply bullet: 'Lift on it: intended, being explored (coordinator).' added; 'buck converters' shortened to 'bucks' to fit | D-826 (3) |
| Foot sources: 'host answer of 28 December' added | D-826 |
