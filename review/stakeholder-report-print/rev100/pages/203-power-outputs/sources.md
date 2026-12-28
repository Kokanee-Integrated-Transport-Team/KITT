# Sources: 203-power-outputs (Track Outputs, Rail Cuts and the Polarity Change)

Rewritten 27 December for the host marks: p9 (rail cuts "WILL JUST DEPEND ON THE FINAL LAYOUT AND IS NOT A BIG DECIOSN. RAILS WILL BE CUT WHERE THEY NEED TO BE CUT"), p41 ("JSUT SHOW ANB ACTUAL WYE", "SHOE THIS" on the polarity change), p42 ("SHOW" on the provisions table), p50 ("WHO CARES..." on the cut-distance table). The test oval plan and TS-MAIN detail moved out (the oval outputs and cuts are on 020-test-table; TS-MAIN is on 201).

Fact sheet = rev100/facts/A-track-power.md (+ corrections). TD = coordination:review/stakeholder-report-print/study/turning/turning-design.md (proposed). OV = test oval system definition, revision 4 (draft).

| Fact on the page | Source |
|---|---|
| Wye: three turnouts, legs A and B, tail; rail polarity drawn from the geometry (left rail of leg A and right rail of leg B meet at the tail) | principle; the wye drawing is schematic, no dimension |
| Reversing section cut in both rails at both ends, opposite, about 1 mm, filled | A H-66 (TD:62-84); sample p50 foot |
| Wheel bridging the cut with opposite rails: short; output in MAIN_AUTO reverses at the first overcurrent check | TD:279, 304, 320 |
| Must reverse within 5 ms or the neighbour output trips first | TD:325; A F-26 |
| MAIN_AUTO maturity on this board and flip time: bench test outstanding | TD:592; A H-67 ("beta" in 5.4.6 notes, UNVERIFIED T3), N-11 |
| First wye leg about 1.7 m; freight 1.84 m with 6 cars | A H-64 (D-770; FC:41) |
| Whole lengths reversed instead: Windermere loop 11.4 m (37 ft), Port Line 30.2 m (99 ft) | TD:24; A H-65 (D-773) |
| Frogs take power from the output feeding their turnout; one detector per output; the wye needs at least one more detector | TD 6.1 |
| Cut positions are not a decision; they follow the final layout | host mark p9 |
| Test oval: 8 cuts between CS-MAIN and A1, A2; no reversing section | OV 2.1 |
| Phase rule: red inner, black outer; swapped pair shorts at each cut | A P-28 (INS:66-68) |
| Feed chain: J101, 16 AWG, TS-MAIN, bus arm 1.31 mm2, feeder 0.52 mm2, BD20 red leg, rail; tap 32 mA fuse + 2 x 510 ohm | A P-04, P-09, H-39, H-43, H-49 |
| Bus 1.31 mm2: plug takes 16 to 28 AWG | A H-07 (CSB:32), C-15 |
| Full-size bus 14 AWG with 16 AWG tail under 300 mm; 1 V drop rule, 20 m of 14 AWG at 3 A = 1.00 V | A H-54, P-40 (FS:452-461) |
| Feeders 20 AWG under 300 mm; accepted at the board trip by owner decision, rating to be read | A H-47, H-55; decisions.md D-566 |
| Short-circuit loop 2.50 ohm or less (15 V / 6 A minimum driver trip); rail resistance not known | A P-18 (OV:353), H-06, N-14 |
| 8 relay contacts at 0.1 ohm lose 2.4 V at 3 A, 1.6 V at 2 A; 2.0 A trip advised | A P-41 (LH:697-710) |

## Revision after the Fable check (27 December)

| Change | Source |
|---|---|
| "Nothing is fed across a cut in use; cuts made early (W-G1 to W-G3, Phase 1 without the triangle) are bridged with a wire link until used" (was "Nothing is wired across a cut") | study/turning/turning-design.md:83 ("nothing may be fed across it"), 97 ("cut now and bridged with a wire link") |
| Foot: "not built" in place of "nothing wired"; wye drawing moved up 18 px to fit | test-track.toml on main (hut 0 lamp wires built) |
