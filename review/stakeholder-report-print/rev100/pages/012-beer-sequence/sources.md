# 012-beer-sequence: sources (revised 27 December: elevation with step 0 and the operator)

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`. Step facts as 012a-beer-steps/sources.md.

| Fact on the page | Source |
|---|---|
| Elevation layout, five interlocks a to e, step numbers | sample p11 (ref, host marked only the operator line); rev100/host-marks-219.md p59 "SHOW STEP 0 NO BEER ORDERED YET" (same request for the sequence, task text) |
| Rail 2.3 m (7 ft 6 in); pickup 1.05 m (3 ft 6 in), drawn to scale | D-523 via F corrections (rail about 2300 mm); F corrections (pick-up floor 961 or 1061 mm) |
| Interlock a: blocks clear, lift at bottom with heartbeat; order stays queued | E 4.7 (beer-delivery-runs.md:86, 248-250); F 4.4 (3) |
| Interlock b: own tag, beams, rails at A dead; lift stays below track | E 5.2 steps 5, 6 (LH 5.1) |
| Interlock c: beer-on-train sensor, bottom switch; train held | E 5.1 steps 4, 5; E 4.7 (:91) |
| Interlock d: car-in-position sensor (not designed), wall lift top beam | F 5.1 steps 1, 6; D H73 |
| Interlock e: plate HOME switches, can-on-car clear; alarm holds | F 5.1 step 8 and rules |
| Command station moves trains only through lined turnouts | B TL-49 (D-249) |
| Wired data links, radios disabled | rev100/host-marks-219.md p15 (wired controllers, radios disabled: reliability); A L-20 (ENABLE_WIFI false) |
| Operator answer: attends every run in testing; CHECKED, ON, GO on the wired keyboard; only ON in that run powers the track (built) | rev100/host-marks-219.md p11 "OPERATOR? HOW ARE THESE THINGS SET AND CONTROLLED?"; H 5.2 steps 3, 4 (SSD:184-210); H L7 |
| After a stop: remove cause, reset relays in order, clear stop, power on | A corrections (ES 3.6 seven steps); H row 7 (ESD:152) |
| Normal operation unattended after acceptance; only after integration into the Phase 1 full layout | G G-011 (D-750, D-752); rev100/host-marks-219.md p10 "BEFOER INTEGRATIONINT PHASE 1 FULL LAYOUT" |
| Interlocks set by sensors and relays, never by a timer | basis "elapsed time is not a confirmation" (sample p15, kept by the host) |
| No message can reset a stop | H 299 (ESD:142) |
| TAKEN typed at the keyboard closes the order (proposed) | F 5.1 step 10; H L7 |
