# 604 Stopping the Beer Car at Its Mark: sources

BKD = C:review/stakeholder-report-print/study/backing-design/backing-design.md (third version, 25 December, "Proposed, paper only"). BDR = origin/main:docs/beer-delivery-runs.md. Fact sheet = rev100/facts/D-detection.md.

| Fact on the page | Source |
|---|---|
| Rail cut at A 1.00 m before the mark (1.00 m on each side of the lift) | BKD:18 (section 1 item 10); fact sheet C21 |
| Car 225 mm (estimate); locomotive 241 mm (estimate) | BKD:114-116 (section 3) |
| Beams 10 mm above the rail; b1, b2 at -120.5, -104.5 mm; b3, b4 at +104.5, +120.5 mm; half the car length minus and plus 8 mm | BKD:116-121; fact sheet H67 |
| Arm beams at -450 and +450 mm at A | BKD:122; fact sheet H68 |
| Mark = lift centre = centre of the can and the car | BKD:114 |
| Drawn case: from side 1, locomotive leading, at rest picture 0111 | BKD section 3, "The four cases" table, case 1 |
| Entry: Slow 103 mm/s; rail cut, signal at proceed, arms proven up | BKD:175; fact sheet S60 |
| Near arm beam 804 mm to go; slow to 50 mm/s | BKD case 1 (804); BKD:176; S61 |
| b1 474 mm, b3 249 mm; node times one car length: true speed v | BKD case 1; BKD:177; S62 |
| Creep point 16 mm + 0.33 s x v + v squared / 60; 74 mm at 50 mm/s; creep 15 mm/s | BKD:178; S63 |
| b1 clears at 8 mm; node waits 0.1 s; speed 0 always | BKD case 1; BKD:179; S64 |
| At rest: picture 0111 unchanged 0.5 s; then HOLD, rails dead | BKD section 6 items 7, 8 (fact sheet S86, S87); LHD:518 step 6 |
| Pushed: 30 mm/s from b3 (217 mm to go); creep when near arm beam clears (97 mm at A, 127 at B), at the latest 4 s after b3; stop when b2 blocks; proving move back and forward, about 4 s | BKD:177-180; fact sheet S62-S65; BKD case 2 |
| Zone node runs the stop at the lifts (proposed) | BKD:200; LHD:9-13 (fact sheet C24) |
| Oval north bypass B4 | fact sheet C25 (D-696) |
| EX-RAIL leg: FWD(RUN_SPEED), AT(near IR), FWD(CREEP_SPEED), ATTIMEOUT(far IR, T_creep), STOP in both branches | BDR section 4 table "Leg sequences" (fact sheet S20) |
| Creep speed is a bench value | decisions.md D-517 (DR6 bench value within step 24) |
| Arrival check by the Pi, five conditions; any one missing: HOLD and alert | BDR section 3.1 (fact sheet S24) |
| Oval design status: designed on main; beam path chosen 22 December | BDR; decisions.md D-517 (03:01 UTC 2026-12-22) |
| Beam pictures 0111, 1110, 0110, 0011 or 1111 and their meanings; unverified until T2 | BKD section 3 picture table; fact sheet L52 |
| Same picture, wrong tag: locomotive without its car, or a train standing the other way; caught by tag, can beam, order of events | BKD section 3 bullets; fact sheet F27 |
| Overrun more than 8 mm: any further beam change; node cuts the rails itself | BKD:200; fact sheet S67 |
| Up to 70 ms, accepted for the report, not measured | decisions.md D-822; fact sheet C16 |
| Simulated 40,000 stops: 15 mm/s, 99 % between -6 and +4 mm, none past 8 mm (no overrun beam change); 30 mm/s 64 % within 8 mm | BKD section 4 simulation table; fact sheet S66 |
| Tag never decides the stop; always speed 0; it decides the permission | BKD section 4 bullet; S64 |
| Needed accuracy plus or minus 8 mm at B from an older unloader; none for A: not known, lift designer | BKD:171; fact sheet S69, N19 |
| Oval: beam through a siding node with per-beam test; broken wire, dead node or failed test reads "train at the stop" | BDR section 6.1 option (a); D-517 |
| IR model and command station input not chosen | fact sheet H60 (placeholders), N29; BDR section 6.1 last paragraph |
| Oval arrival conditions (far beam blocked, near beam blocked or train past it; B4 detector occupied, fresh, commissioned; B4 reader read the beer train tag; speed 0; no block outside the siding occupied) | BDR section 3.1 |
| Foot: four cases are mirror images, none needs more proof | BKD section 3 "All four are equal" |
| Foot: T_creep = 2 x siding length / creep speed + 2 s (estimate) | BDR section 6.1 backstop 1 |

Left as not known: needed stop accuracy at A (lift designer, N19); oval IR model and command station input (coordinator, N29).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| "a train standing the other way round" changed to "a train facing the other way" | host mark p43 (no "turn round" wording) |
