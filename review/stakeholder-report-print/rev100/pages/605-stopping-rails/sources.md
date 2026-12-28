# 605 Dead Rails and Run-On at A and B: sources

LHD = C:review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md; BAD = .../arms-design/barrier-arms-design.md; BKD = .../backing-design/backing-design.md (all "proposed", 25 December). Fact sheet = rev100/facts/D-detection.md; corrections = D-detection.corrections.md.

| Fact on the page | Source |
|---|---|
| Rail chain: track output, K4a, K4b, loop bus, K-R1, K-R2, tap 2, BD20, dead section, both rails | LHD section 4.1 (RAILS line); fact sheet P12 |
| K4a, K4b hatch relays | LHD section 4.1, parts table (K4a, K4b G7SA-3A3B 24 V, 20.8 mA) |
| Tap 2 read on A12 | LHD section 3.1 pin table |
| Clear line 1: 12 V, 0.25 A fuse, T1, SR-3, S-CLR1 (S1), U1 arm 1 up, K-TMR (A only), K-H pole 1, K-R1 coil | LHD section 4.1 NODE lines; BAD section 5 line 1 |
| Clear line 2: T2, SR-4, S-CLR2 (S2), U2, K-TMR, HUT (A only), K-H pole 2, K-R2 coil | BAD section 5 line 2; LHD 4.1 |
| K-TMR at A: decided 60 s up per raise; arms design proposes 47 s of live rails; not settled (label 'A only, timer' and bullet) | decisions.md D-656 (60 s); BAD:214-217 and question 8 (47 s, proposal); fact sheet C18 |
| Diode and 15 V zener across each K-R coil | LHD section 4.1 |
| At A, S-WAIT parallel to S-CLR1 | LHD section 4.1 |
| K-H coil on D6; keep-alive pulse D7 to K-KA, main loop only; D6 works only through K-KA switched 5 V: frozen program, rails dead | LHD section 3.1 pin table and the sentence after it |
| Dead rail lengths A: 1.65 m with 3 s keep-alive, 1.13 m without (lift); 2.00 m (arms); 1.00 m each side (backing) | LHD section 4.4 table; BAD section 3 table; BKD:18; fact sheet C21 |
| Dead rail lengths B: 1.97 m with 3 s keep-alive, 1.45 m without; 2.20 m; 1.10 m each side, 1.04 m needed | corrections (third MISSING item: LHD:462, BAD:57, BKD:12) |
| Not decided; nothing measured; sections level | fact sheet C21; LHD 4.4 "Nothing measured"; BKD section 5.1 "All dead sections must be level (T9)" |
| K-R1, K-R2 Omron G7SA-2A2B 12 V 30 mA; arms design G7SA-3A3B 41.7 mA socket P7SA-14 (PROPOSED) | fact sheet H81; LHD parts table; BAD section 5 relay table |
| K-H, K-KA Omron G2R-2 5 V per zone node (PROPOSED) | fact sheet H82 |
| T1, T2 Toshiba TLP241A photorelay fed from K-KA switched 5 V (PROPOSED) | LHD parts table; LHD 3.1 (D37, D38) |
| K4a, K4b Omron G7SA-3A3B 24 V 20.8 mA (PROPOSED) | LHD parts table |
| SR-3, SR-4: contacts of the machine stop relay, 24 V two channels, model not chosen | LHD parts table (Safety relay SR "not chosen"); LHD 4.1 |
| Zone node supply MEAN WELL GST40A12, one each for node A and B; type decided (DESIGNED) | fact sheet H84 (D-633) |
| K-H opens within 20 ms on HOLD, a clear line opening, tap 1 or 2 dark 250 ms, FAULT, start; at A opening beam blocked 50 ms; closes only on RELEASE | LHD section 4.1 "What may close K-H" table |
| Overrun cut up to 70 ms: K-H 20 ms + relay release under 50 ms (bench B29); accepted for the report | fact sheet P12, C16; LHD:803 (B29); decisions.md D-822 |
| Backing design estimate 20 to 40 ms; neither measured | BKD:200; fact sheet C16 |
| Run-on 0.05 m from Slow 103 mm/s (estimate); worst cases simulated with 9 to 300 mm | BKD section 5.1 (run-on 0.05 m) and 5.2 (run-on 9 to 300 mm); BKD:42 |
| Each locomotive: bench T9, T10 | fact sheet N21; BKD section 9 T9; BAD T10 |
| 3 s keep-alive adds 0.26 m; such locomotives barred | BKD section 5.2 last bullet; BAD:62 |
| Dead rails stop the locomotive, not a car ahead; A 1.00 m car leading: 68 % before the arm, worst 0.14 m before the machine (simulated) | BKD section 5.1 worst-case table |
| Only LIVE counts as free; detector on dead rails reads empty | LHD section 5 (states); fact sheet L51 |
| Foot: K-TMR and HUT at A only; B has no points and no timer | BAD section 5 ([ ] = A only); BAD section 8 table |
| Foot: guard beams 0.90 m from the lift centre at B cut all track by wire | fact sheet H72; BKD:12-13 |

Left as not known: run-on of each locomotive (coordinator, N21); stop relay model (not chosen).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| Run-on bullet reworded: distance travelled after the rails go dead, 0.05 m from Slow 103 mm/s (estimate), simulated 9 to 300 mm, measured per locomotive (bench T9, T10), result sets the dead rail length | host mark p81 "REWORD" on the run-on line; values unchanged from the first draft (LHD 4.4, BKD 5; fact sheet N21) |
| Node supply row: "buck converter, 24 V main to 12 V (replaces the GST40A12); rating, model not known", NOT KNOWN | host marks p184, p187 (24 V main and buck converters) |

## Fable check of 27 December

| Change | Source |
|---|---|
| K-TMR label no longer gives 47 s as the timer value; new bullet: decided 60 s up per raise, arms design proposes 47 s of live rails, not settled | decisions.md D-656; BAD:214-217, question 8; fact sheet C18 |
