# Sources for 705-lift-open (Loading Lift: Failures, Conflicts, Not Known)

Fact sheet = rev100/facts/E-load-lift-fridge.md; Corr = corrections.

| Fact on the page | Source |
|---|---|
| No can 30 s after GO: NOBEER | sheet 6.1 (main.py:684-687) |
| Not on train 10 s: FAULT; can left on cart: FAULT | sheet 6.1 (main.py:702-704, :716-717) |
| 50 mm past shaft; start switch 1.5 s: FAULT | sheet 6.1 (main.py:536-540) |
| Limit wire broken / shorted to 0 V | sheet 6.1 (R160 single faults) |
| STOP lead shorted: reads RUN, single channel | sheet 6.1 |
| Controller hung, pulses running: keeps stepping; only J2 or supply | sheet 6.1 |
| 24 V lost or reset: driver off, cart drops; homes on return | sheet 6.1 (PA-4, PA-5) |
| Serial adapter lost: idles high; heartbeat not written | sheet 6.1 |
| Brake does not grip: foam foot about 17 J | sheet 6.1 (LH 6) |
| Belt breaks: falls in closed shaft; latch keeps guard shut | sheet 6.1 (LH 6; WC 4) |
| Can stuck half way: no RELEASE (CS not returned), train held | sheet 6.1 (LH 6) |
| K-R welded: other relay cuts; locked also downward | sheet 6.1 |
| K-P welded: K-RUN drops, motor off, brake on | sheet 6.1 |
| Conflict brake | sheet C6 |
| Conflict train release | sheet C4, C5 |
| Program on main placeholder 3 levels by time vs order station branch | sheet C1 |
| STOP pull | sheet C8 |
| Inputs 5 usable, lift needs 8 vs 2 switches per input | sheet C12 |
| Input use: IN6 reset vs feed live, permission | sheet C13 |
| Rail cut-out one relay vs K-R1, K-R2, K-H | sheet C16 |
| 24 V supply per machine 3.5 to 4.2 A vs LRS-75-24 75 W shared (lift and unloader, not checked) | Corr item 4 |
| Pi link | sheet C14; N17 |
| Rail height 2.30 m vs 2.40 m vs 2.64 m | sheet C23 |
| Not covered: hand in upper opening; derailment; foot shock 14 mm about 150 g, 50 mm foot; HOME A; can lost A to B | sheet 6.2 items 1, 2, 8, 4, 3 |
| Not known rows and roles | sheet 8 N1, N2, N3, N4, N5/N6, N7, N11, N9/N10, N14 |
| Board review confirmed by the lift designer | sheet 1.2 R160 row |

## Revision of 27 December (host marks)

| Change on the page | Source |
|---|---|
| Failures that a sequence step proves (NOBEER, can not on train, can left on cart, can stuck half way, K-R welded, K-P welded) moved to 704 Sequence and Proofs | host marks, sample page 83 ("ELABORATE"); sheet 6.1 |
| No heartbeat from the lift for 3 s (est.): R.O.N.A.L.D. holds the train; the run never sends RESET (moved from 704) | sheet 4.7 "Lost heartbeat" (beer-delivery-runs.md:248-250) |
| FAULT waits for RESET | sheet 4.3 STATE row (PI_PROTOCOL.md:28-33) |
| 24 V supply conflict removed: host decided one 24 V main supply with buck converters (sample pages 184, 187); now under Not known: model and rating, coordinator and lift designer (loads), host buys | host marks; sheet N4 (roles) |
| "Station link" in place of "Pi link" | sheet N17 wording; C14 |
| "Track cut-out at A" in place of "Rail cut-out" (rail cuts in the layout are not a decision, host sample page 9) | sheet C16 |
| Not covered: shaft sketch with markers 1 to 5 in place of a bullet list (host: no page of bullets without a drawing) | sheet 6.2 items 1, 2, 8, 4, 3 (unchanged facts) |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Key 3 and foot: "shock about 150 times gravity (est.)" in place of "about 150 g" (read as grams) | WC line 146 ("With the 14 mm gap in today's drawing the shock would be about 150 times gravity; with 50 mm about 40 times (E)") |
| Conflicts table: last column "State; why it matters" (host, sample page 50). Brake needed for live tests: 700 Decided by the host (D-540, D-754). Train release sets departure: sheet 4.6 D-804, D-811. Main older; basis of the Rev H code: I173 2026-12-27 03:17 item 1 (Rev H firmware not started; bench code for the old board). STOP pull: program to change for Rev H (702 STOP input). Inputs short without two switches per input (Rev H 5 usable, lift needs 8). IN6 one input, two uses. Track cut-out sets the rail wiring at A (703). Station link sets cables and adapters (701). Rail height sets the shaft length | as listed |
| Not known table: "Why it matters" column. Motor row now "Motor type (stated 17HS19-2004S1, label not read)": I173 2026-12-27 03:17 item 4, not confirmed for this lift; matters for driver current and brake fit (700 stepper row: no rear shaft for a brake). Shaft travel: drop height, 2.06 m used (WC line 144). Brake: needed before link and live tests. 24 V main: stop, fuse, 0 V for one main not designed (701). Rev H program: Rev H cannot run the lift without it. Board delivery: start of Rev H bench tests. Switches: the wired proofs on Sequence and Proofs (704). Stop button, safety relay: station e-stop wiring. Hood: unattended use at A (key 1) | as listed |
| Conflict texts shortened to fit one line, facts unchanged (brake: "lift designer: foam pads only; waiver asked") | I173 2026-12-27 03:17 item 2 |
