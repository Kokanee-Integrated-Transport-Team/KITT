# Sources, page 902 Wall Hatch: Track Interlock

Fact sheet rev100/facts/G-hatches-layout.md (G-nnn) and corrections file (corrections 3 and 4 used).

| Fact | Source |
|---|---|
| Status PROPOSED, coordinator's design; all track dead while a hatch is not proven open: owners to agree | G-016; G-287 |
| SR1 channels from OPEN-A contact 1 (ch 1) and OPEN-B contact 1 (ch 2), 24 V | G-205; G-206 |
| K4a coil through SR1-1 and SR2-1, K4b through SR1-2 and SR2-2, in series, from hatch 1's 24 V | G-196; G-209 |
| Close request drops K4a, K4b (requirement W2), circuit not designed | G-223; G-234; G-306 |
| K4a contacts 1, 2 and K4b contacts 1, 2 in both rails of the wellness loop, 15 V DCC | G-200; G-210 |
| SR-T channels: ch 1 = SR-M contact 3, K4a.3, K-V1.1, K-V2.1, EST.1; ch 2 = SR-M contact 4, K4b.3, K-V1.2, K-V2.2, EST.2 (each channel has a pole of both K-V relays) | G-211; G-201; lift-and-hatch-design.md L480 to L488; emergency-stop-design.md 3.2 (L73, L74) (Fable check, 27 December: "K4a with K-V1, K4b with K-V2" was wrong) |
| K-T1, K-T2 in series in the 15 V of command station and booster, coils from SR-T | G-201 |
| Motor feed enable after rest contacts of K4a, K4b, SR-T prove track dead plus fixed t_w 1.5 s (requirement W3); curtains, edge, close timer clear | G-224; G-225; G-235 |
| Start of SR: RESET (press and release, monitored reset) with both OPEN switches closed and K4a, K4b at rest | G-208; G-046 |
| K4 contacts: 2 working for the rails, 1 for SR-T, rest contacts for the SR start paths, one spare; G7SA-3A3B, 6 poles | G-057; corrections ("each K4 has three rest contacts (one per hatch start path, one spare)", lift-and-hatch-design.md:303) |
| Rails dead 0.03 s after a hatch stop or the panel leaving OPEN (SR 20 ms + K4 10 ms, estimate); time from a close request not known (W2 not designed): coordinator | emergency-stop-design.md 3.4 Times; G-200; G-223 (Fable check, 27 December) |
| All track dead in under 0.2 s | G-201 |
| Table: close request K4 out; panel leaves, OPEN switches open, SR out; shut: CLOSED made, driver off; OPEN, stop, no power: panel back, OPEN switches closed, SR stays out | G-234 to G-238; G-240 to G-242; G-205 |
| Panel at 50 mm/s or less | G-236 |
| RESET 1 then RESET T: command station starts STOPPED, outputs off; power on after speed 0 to every loco | G-242; G-243 |
| K4a or K4b welded: the other cuts the loop and its SR-T channel; RESET 1, 2 and T refused | G-209; G-260 |
| One OPEN switch stuck or shorted: other drops the SR; found at the next closing, monthly by a person | G-261 |
| Hatch 1's 24 V lost: K4a and K4b lose their feed | G-196 ("hatch 1's 24 V lost") |
| RESET with a speed stored: command station off by wire until RESET T, then STOPPED; UNVERIFIED | G-263 |
| Dead section each side of a hatch 1.99 m, 2.25 m with 3 s keep-alive (FREIGHT-01), does not fit in the room: reason for one K4 pair and all track dead | corrections file item 3 (lift-and-hatch-design.md:465; study/hatch-review/review.md:56) |
| Voltage drop: 8 contacts to A and B (4 K4, 4 K-R); wires 0.252 ohm (0.76 V at 3.0 A, 0.50 V at 2.0 A); allowed per contact 0.010 ohm at 3.0 A, 0.031 ohm at 2.0 A; Omron limit 0.1 ohm; advice 2.0 A trip, measure each contact | corrections file item 4 (lift-and-hatch-design.md:697 to 712) |
| Detectors read dead rails empty; handled for the hatches | G-269 |
| Keep-alive locomotives barred until run-on measured | G-239; G-270 |
| Trip current 2.0 or 3.0 A not settled | G-310; D-822 |
| Times are design allowances, not measured | G-006; G-235 ("(E)") |

## Revision of 27 December (host marks: "ELABORATE" on "Proven by" and "If not proven", sample page 83)

Ladder row "All track" removed (now a row of the proof table); "Times" note replaced by "Why one pair and all track" (times stay in the state table). Failure bullets folded into the proof table's last column. Voltage-drop note moved to page 904 (trip current row).

| Proof table row | Source |
|---|---|
| Panel fully back: OPEN-A contact 1, OPEN-B contact 1, separate switches and actuators; W31 4-core 22 AWG, hatch 24 V; SR n channels 1, 2; one stuck: other drops SR, found at the next closing | G-038; G-205; G-206; G-261 |
| Both hatches proven open: SR1 contacts 1, 2 in series with SR2 contacts 1, 2; W33 20 AWG; K4a, K4b coils; K4 welded: other cuts the loop, resets refused | G-196; G-209; G-260 |
| Hatches open, to SR-T: ch 1 SR-M 3, K4a.3, K-V1.1, K-V2.1, EST.1; ch 2 SR-M 4, K4b.3, K-V1.2, K-V2.2, EST.2; W89a, W89b 2 x 0.33 mm2 (22 AWG); SR-T channels 1, 2; K-T1, K-T2 cut 15 V | G-211; G-201; lift-and-hatch-design.md L480 to L488 |
| SR n may start: RESET n 1 NO in series with K4a, K4b rest; W36 2-core 22 AWG, hatch 24 V; refused if panel not back or K4 welded | G-208; G-209; corrections (three rest contacts per K4) |
| Track proven dead: rest contacts of K4a, K4b, SR-T; requirement W3, circuit not designed; motor feed enable after 1.5 s | G-224; G-235; G-306 |
| Panel shut: CLOSED 1 contact on the hard stop; W35 6-core 24 AWG, node 5 V (inform only); read by node D28 (copy only). How the close timer reads CLOSED: not known, coordinator; close timer circuit not designed (W8 keeps the board out of the feed path) | G-024; G-038; G-207; G-040; G-306; lift-and-hatch-design.md W35 row (L425) and 3.2 (L147, D28 CLOSED); PR #290 materials-and-prices.md L76; docs/wall-hatches.md L327 to L329, L359 (Fable check, 27 December) |
| Stop pressed, both poles: optos 1, 2 (15 V zeners), opto 3 supply present; W32 5-core 24 AWG; node D23, D24, D22; counted only if opto 3 stays lit | G-213 |
| Track off: K-T1, K-T2 in series in the 15 V, coils from SR-T; W82, W83 16 AWG; all track dead in under 0.2 s | G-201 |
| Copies on D30, D31 (OPEN-A, OPEN-B contact 2) and D4 (SR contact 3); node cannot close the motor feed (W8 rule) or the track | G-207; G-212; G-222 |
