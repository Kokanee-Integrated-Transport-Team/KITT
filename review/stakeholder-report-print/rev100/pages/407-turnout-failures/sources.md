# Sources, page 407 Turnout: Controller, Cable and Supply Failures

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = test-oval system draft (marked do not build). FHC = hardware-check-2026-12-25/hut.md (lead, finding not re-verified). PR280 = open turnout confirmation proposal (docs/turnout-confirmation.md, head eddaa0e, updated 24 December). PR193 = open clearance sensor proposal.

| Fact on the page | Source |
|---|---|
| Keep-alive: D7 edge every loop pass keeps K-KA closed; edges stop: K-KA opens after about 100 ms; servo, lamps, frog-enable and route relay lose power together | TL-06 (TOS:464, 856); TH-39 |
| Signals dark = Stop | TP-32 (DEC D-329 L625) |
| Mega hangs: dead frog stalls a loco; live route ends in a full stop within about 0.45 s; restarts with throw hold on | TF-03 (TOS:856) |
| Mega in reset: D6 and D8 float; 10 kohm pull-downs keep servo off and frog dead | TL-05 (OBN:253; TOS:463); TL-07 (TOS:465, 503) |
| Logic rail low: TL7705A holds timer reset below 4.46 to 4.64 V; opens keep-alive at or before 4.3 V brown-out | TH-40; TF-04 (TOS:857); TP-35 |
| K-KA welds: hung node keeps lamps and frog-enable as they were; residual risk; D29 readback at start-up | TF-13 (TOS:876) |
| D7 floats into the timer in reset (fix 10 kohm pull-down); K-SV second-pole check on D22 proves nothing | TF-34 (FHC:681-683, finding) |
| Pi lost (open proposal): all locos e-stopped in about 1.1 s; all lined latches clear; no route can start | TF-19 (PR280:459) |
| Contact wire open, switch stuck, link unhooked: route refused; moving train full stop (967); frog dead in hardware; X low, UNKNOWN | TF-06 (TOS:860); TL-12 |
| A and B shorted: X high both ways; K-RT wrong polarity possible; only firmware protects; bench test | TF-07 (TOS:861) |
| IR: broken OUT, VS or GND reads FOULED via 33 kohm internal pull-up; OUT shorted to ground caught by emitter-off test | TL-11 (TOS:478; PR193:105-107, 132-138); TF-23 (PR193:105-110); TH-29 (33 kohm pull-up) |
| Check finding: D34 to D36 have no pull-up, a cut receiver wire may float low (clear); conflict not settled | TF-34 (FHC:681-683) |
| DCC tap A open: node reports CS-MAIN dead; Pi clears the latch after 500 ms; all off, STOPPED | TF-11 (TOS:865) |
| DCC tap B open: facing head stays at Stop | TF-12 (TOS:866) |
| Controller dies or cable cut: turnout expires; whole block counts occupied | TF-20 (PR280:462; DEC D-567 L364 JQ-5, decision) |
| Wrong plug: cannot seat (different families); tested at step 7 | TF-15 (TOS:883, 563) |
| PSU-A or B fails or 12 V fault: two huts dark; servos, lamps, frogs lose power; blocks occupied; one hut's fault may drop both; 2 A fuse 1.75 to 2.5 times below hiccup start | TF-10 (TOS:855) |
| Accessory rail lost: X low, UNKNOWN, frog dead, lamps dark; node still reports on CAN | TF-05 (TOS:858) |
| Track power stop: points stay; frog relays keep state; nodes report both track outputs dead; nodes stay powered | TF-18 (TOS:833); TP-40 |
| Mains outage and return: nodes reboot, nothing moves, lamps dark then Stop | TF-17 (TOS:848) |
| Servo stall above 1.00 A: accessory regulator must be a 2 A part; AD002 stall not known | TP-11 (TOS:319); TN-01 |
