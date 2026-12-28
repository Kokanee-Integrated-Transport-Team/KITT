# 012-beer-sequence: sources (revised 27 December: elevation with step 0 and the operator)

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`. Step facts as 012a-beer-steps/sources.md.

| Fact on the page | Source |
|---|---|
| Elevation layout, five interlocks a to e, step numbers | sample p11 (ref, host marked only the operator line); rev100/host-marks-219.md p59 "SHOW STEP 0 NO BEER ORDERED YET" (same request for the sequence, task text) |
| Rail 2.3 m (7 ft 6 in); pickup 1061 mm (3 ft 6 in) drawn or 961 mm (3 ft 2 in), by wall lift option, not chosen; drawn to scale | D-523 via F corrections (rail about 2300 mm); F 2.2 (pick-up gondola floor 1061); F corrections (issue 173 comment 8111814999: option 1 travel 1350, pick-up 961; option 2 travel 1250, pick-up 1061; site measurement first) |
| Interlock a: blocks clear, lift at bottom with heartbeat; order stays queued | E 4.7 (beer-delivery-runs.md:86, 248-250); F 4.4 (3) |
| Interlock b: own tag, beams, rails at A dead; lift stays below track | E 5.2 steps 5, 6 (LH 5.1) |
| Interlock c: can on the car; empty cart at the bottom, DONE and STATE BOTTOM (as on main); train held. Release with the cart below the track decided for later, after the second safety check | E 5.1 steps 4, 5; E 4.7 (:91); E C5; E 5.2 step 13 (S-WAIT, zone switches, opening beam); decisions.md D-811 |
| Interlock d: car-in-position sensor (not designed), wall lift top beam | F 5.1 steps 1, 6; D H73 |
| Interlock e: plate HOME switches, can-on-car clear; alarm holds | F 5.1 step 8 and rules |
| Command station moves trains only through lined turnouts | B TL-49 (D-249) |
| Wired data links, radios disabled | rev100/host-marks-219.md p15 (wired controllers, radios disabled: reliability); A L-20 (ENABLE_WIFI false) |
| Operator answer: attends every run in testing; CHECKED, ON, GO on the keyboard of the main computer; wired keyboard proposed, not decided (keyboard in hand is a wireless set); only ON in that run powers the track (rule built in the software) | rev100/host-marks-219.md p11 "OPERATOR? HOW ARE THESE THINGS SET AND CONTROLLED?"; H 5.2 steps 3, 4 (SSD:184-210); H L7 (PROPOSED, PQ-118 open); H 2.1 (Logitech wireless set in hand); H N14; 982-decisions2 item 40 |
| After a stop: remove cause, reset relays in order, clear stop, power on | A corrections (ES 3.6 seven steps); H row 7 (ESD:152) |
| Normal operation after acceptance: an operator starts the system and the run (reset, train positions, power on, start); R.O.N.A.L.D. then starts each delivery from the queue, unattended, until the operator ends the run or a stop occurs; no automatic start after a power cut, a restart or a stop | decisions.md D-752, D-750; G G-011; H 5.5. Heading no longer says "after Phase 1 integration": the host's mark p10 reads "BEFOER INTEGRATIONINT PHASE 1 FULL LAYOUT" (before integration); its meaning is not known, host to confirm (see 012a) |
| Interlocks released by devices, never by elapsed time (lead) | basis "elapsed time is not a confirmation" (sample p15, kept by the host) |
| No message can reset a stop | H 299 (ESD:142) |
| TAKEN typed at the keyboard closes the order (proposed) | F 5.1 step 10; H L7 |
