# 306 Failure Modes and Responses: sources

New page (rev100). Host on sample page 81: "THIS PAGE IS GOOD"; "DESIGN IT" at the status "planned" of turnout hut failure, network cable break, R.O.N.A.L.D. computer failure, RFID reader failure, unexpected RFID tag and detached car; run-on bullet "REWORD"; "Car without a functioning resistor wheelset" struck.

Fact sheets in rev100/facts: B = B-turnouts.md, C = C-signals.md, D = D-detection.md, H = H-control-safety-software.md, A = A-track-power.md (corrections files read; none changes these rows). TP = origin/main docs/traffic-planner.md "When something is wrong". RF = review/drafts/host-questions-2026-12-25/signal-parts/build_rfid.py, row "Failure response" (the reader sheet of 25 December; coordinator design). ESD = review/emergency-stop-design-2026-12-25.md (proposed).

Every row combines sourced device behaviour into one response; where the combination or a display is the coordinator's design it is marked "(proposed)" or carries the PROPOSED tag.

| Fact on the page | Source |
|---|---|
| Hut: K-KA keep-alive, about 0.1 s; servo, lamps, frog-enable, route relay drop together; live route ends in full stop within about 0.45 s; restarts with throw hold on | B TF-03; hut sheet row 2 |
| Undervoltage monitor opens the keep-alive before the 4.3 V brown-out | B TF-04 |
| Points stay put: servo powered only during a move | hut sheet row 4 (403 page) |
| Block counts occupied while its node is silent | B TF-22 (D-567 JQ-5) |
| Hut frame older than 250 ms | D L06 |
| Light 5 flashes, P and lights 2 to 4 dark when the program stops | C F218 (BLK:72) |
| Signals dark = Stop | C F230 |
| A person commands again | B TF-08 |
| KITT LINK: block unknown | H 6.1 (D-310: blocks UNKNOWN until a live report); display of a silent hut: proposed |
| CAN cut: nodes beyond the cut unknown, full stop, 250 ms | D F21 (LHD:603) |
| Adapter or first cable lost: latches cleared, all off, STOPPED | D L06 |
| Lined latches expire: no train through a turnout without a fresh "lined" | B TL-49, TL-51, TL-55 |
| Huts do not depend on the gateway; light 1 works without the Mega and the Pi | B TL-36; D L09 |
| A returning link never ends "stopped"; "clear stop", then "power on" by a person | ESD 3.7; H 5.6 |
| Pi alive latch every 100 ms, guard loop every 500 ms; stop in 0.5 to 1.0 s; stored speeds overwritten | H L1a (TOS, proposed); B TF-19 (PR 280: about 1.1 s) |
| Every block occupied with the Pi offline | H corrections (D-587 PQ-115 a); D L07 |
| Lifts stop by themselves on a missed heartbeat, stop latches until RESET; unloader safe state plates open, can lowered | H L4 (D-267, D-664, D-511 (2)) |
| Order station: no line for 3.5 s, offline, ignores taps | H L5 |
| Stops work without R.O.N.A.L.D. | ESD section 5 ("RONALD dead") |
| Light 4 flashes after 5 s without a status message | C F172 (coordinator design, being checked) |
| Enclosure lamp red flashing after 3 s | H L2 (kitt_mega lamp watchdog) |
| Nothing starts by itself after a restart | D-752 (H 5.5) |
| Reader read in a bounded slice; reader FAULT on CAN; runs on, identity unknown; no effect on turnout, frog, lamps, lined; recovers at the next node power cycle | D L24, F11 (D-409 (3)) |
| No lift moves without a valid read; three misses in a row: inspection | RF (planned, coordinator) |
| Wrong tag during a live route: full stop (`</ START 967>`) | D F12 (TOS:752) |
| Reader not commissioned: halt; direction pair reads the other way: HALT everything | D F13, F14 |
| Train seen where it has no permission: every train holds, notice, plan made again; a person says where the train is | TP table |
| Resistor wheelsets 3.3 kohm, four per car; purchase approved, order not known | A H-52 (D-386, D-822) |
| Loco or resistor wheelset on a block: OCCUPIED | D S91 |
| Tag on every car; last car not read keeps the track behind reserved | RF row "Tag on every car" |
| No train into an occupied block | host-preferences.md "Beer never waits" (safety rules absolute); TP "A block ahead becomes unknown or occupied" |
| Loco without its car caught by the tag, the can beam, the order of events | D F27 |
| A person says the train was taken off (`removed`) | TP table |
| Detector loop-back: 20 ms each second while clear; fails: unproven, block occupied | B TL-18; D L04, F02 |
| Turnout motor jam: D6 off within 2 s, UNKNOWN, no resend, a person commands again | B TF-08 |
| Mains outage and return: nodes reboot, nothing moves, lamps dark then Stop; a person starts the run | B TF-17; D-752 |
| Run-on: 0.25 s at 60 scale mph is 78 mm, plus run-on not measured | ESD 3.4 |
| Pi alive expiry and lined latch expiry required, not built | H 6.2 |
| A car with no current draw is seen by no detector | D F07 |
| Removed from the sample: "car without a resistor wheelset" row (struck by the host) | |

## Fable check of 27 December

| Change | Source |
|---|---|
| Detached car at a lift: a loco without its car makes the same beam picture; caught by its tag (not the car's tag), the can beam and the order of the beam events (replaces "the beam picture ... refuse") | review/stakeholder-report-print/study/backing-design/backing-design.md:153-156; facts/D-detection.md F27 |
| R.O.N.A.L.D. failure: 0.5 to 1.0 s (test-oval draft) or about 1.1 s (turnout confirmation design), not settled, not built | review/drafts/test-oval-2026-12-24/test-oval-system.md:835; facts/B-turnouts.md TF-19 (PR 280:459) |
| Every status DESIGNED changed to PROPOSED; heading "Other Faults, as Proposed"; foot names the test-oval draft (review not passed). The rows come from the test-oval draft ("Do not build, buy or quote from it"; check "has not passed"), classed PROPOSED in fact sheet H, as page 312 does | fact sheet H 1.2 rows TOS, TOC; facts/B-turnouts.md line 51 |
| Row "Main computer failure" renamed "R.O.N.A.L.D. failure"; foot "4: R.O.N.A.L.D. lost" | host-marks-219.md, System overview p12 ("Main computer" struck, "R.O.N.A.L.D." written) |
| Bullet "Vehicles drawing no current ... resistor wheelsets" removed (the host struck the row "car without a resistor wheelset" on sample page 81) | host-marks-219.md, Equipment p81 |
| Shorter wording in the unexpected tag, detached car, occupancy detector and run-on cells (same facts) | as above |
