# Sources, page 902 Wall Hatch: Track Interlock

Fact sheet rev100/facts/G-hatches-layout.md (G-nnn) and corrections file (corrections 3 and 4 used).

| Fact | Source |
|---|---|
| Status PROPOSED, coordinator's design; all track dead while a hatch is not proven open: owners to agree | G-016; G-287 |
| SR1 channels from OPEN-A contact 1 (ch 1) and OPEN-B contact 1 (ch 2), 24 V | G-205; G-206 |
| K4a coil through SR1-1 and SR2-1, K4b through SR1-2 and SR2-2, in series, from hatch 1's 24 V | G-196; G-209 |
| Close request drops K4a, K4b (requirement W2), circuit not designed | G-223; G-234; G-306 |
| K4a contacts 1, 2 and K4b contacts 1, 2 in both rails of the wellness loop, 15 V DCC | G-200; G-210 |
| SR-T channels: K4a contact 3 and K-V1, K4b contact 3 and K-V2; SR-T also drops on EST and master | G-211; G-201 |
| K-T1, K-T2 in series in the 15 V of command station and booster, coils from SR-T | G-201 |
| Motor feed enable after rest contacts of K4a, K4b, SR-T prove track dead plus fixed t_w 1.5 s (requirement W3); curtains, edge, close timer clear | G-224; G-225; G-235 |
| Start of SR: RESET (press and release, monitored reset) with both OPEN switches closed and K4a, K4b at rest | G-208; G-046 |
| K4 contacts: 2 working for the rails, 1 for SR-T, rest contacts for the SR start paths, one spare; G7SA-3A3B, 6 poles | G-057; corrections ("each K4 has three rest contacts (one per hatch start path, one spare)", lift-and-hatch-design.md:303) |
| Rails dead 0.03 s after K4 drop | G-200 |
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
