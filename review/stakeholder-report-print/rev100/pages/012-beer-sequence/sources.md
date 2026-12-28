# 012-beer-sequence: sources

Fact sheets: `rev100/facts/<X>.md`; corrections: `rev100/facts/<X>.corrections.md`.

| Fact on the page | Source |
|---|---|
| Order station to main computer: serial 9600 baud | H L5 (9600 8N1) |
| USB to each machine board | H L4 |
| Beer train legs run by the command station; each leg starts only when the main computer allows it | F 4.4 (6) (main docs/beer-delivery-runs.md:21-25) |
| 1 Card tap: tag number read, TAP sent; no reply in 4 s: REJECTED; built tested (bench) | F 4.4 (2); F 5.2 (READING: reply, or 4 s then REJECTED); F 1.4 |
| 2 Order accepted: reply OK, QUEUED or NO; QUEUED 300 s; tap intake not written | F 4.4 (2), (3); F 5.2 (QUEUED 300 s) |
| 3 Ready check: lift STATE BOTTOM with heartbeat; fridge not known empty; heartbeat 3 s (est.) HOLD | E 4.7 (main beer-delivery-runs.md:86, 248-250) |
| 4 Train to A: two end-of-travel contacts per turnout, lined only when sensed and fresh; blocks clear | B TH-18 (D-395); D 2.1 (BD20) |
| Lined report must expire by itself: required, not built | H 6.2 ("Lined latch that expires on its own: required before any automated run (D-400 (1)); not built") |
| 5 Train held at A: own tag read; inner beam blocked, outer clear 0.5 s; rails at A dead; tap dark within 250 ms; proposed | E 5.2 steps 5, 6 (LH 5.1) |
| Test oval stops at siding-end beams | D H60; D C24 (oval siding IR) |
| 6 Lift armed: GO, ACK GO and STATE ARMED within 2 s (est.) | E 4.7 (:88) |
| 7 Can on cart: beer-on-cart switch held 1 s within 30 s, else NOBEER; BEER 1, STATE UP | E 5.1 step 3; E 4.7 (:89) |
| Fridge parked | E 2.4 row "Whole unit" |
| 8 Can on car: top limit; sensor 4 on 300 ms within 10 s, else FAULT; LOADED | E 5.1 steps 4, 5; E 4.7 (:90) |
| 9 Train leaves A: DONE and STATE BOTTOM, 15 s after LOADED (est.); never on LOADED alone | E 4.7 (:91) |
| Early departure once the empty cart is below the track (host decision), after the second safety check; until then the bottom switch | E C5 (D-811; WC 10.1) |
| 10 Train held at B: block detection and car-in-position sensor both; 5 s; sensor not designed | F 5.1 step 1; D H73 (S1 car in position "Not designed") |
| 11 Can off car: can-on-car stable 0.5 s; plates close and lift; sensor clears, limit 1500 ms (1.5 s) | F 5.1 steps 2, 4, 5 |
| 12 Can in cart: TOP beam blocked 400 ms, 3 s | F 5.1 step 6 |
| 13 Train released: both HOME made, can-on-car clear; 20 s; rails at B live again | F 5.1 step 8; F 4.4 (7) (D-744) |
| 14 Can to tray: 1350 mm at 30 mm/s; CART-EMPTY clear, TRAY blocked; no descent onto full tray; 62 s | F 5.1 step 9 |
| 15 Can taken: TRAY clear 5 s; TAKEN closes the order and frees the wall lift | F 5.1 step 10; F 4.4 (7) (D-744) |
| Statuses: designed (main delivery-run design, builder's lift code), proposed (BDT-1 sequence, coordinator design) | E 4.7, 5.1; F 5.1 ("proposal; station firmware not written") |
| TAP not answered in 4 s: REJECTED | F 5.2 |
| Order station hears nothing for 3.5 s: offline, ignores taps | H L5 |
| Lift heartbeat lost 3 s (est.): HOLD; run never sends RESET | E 4.7 (:248-250) |
| Beer-on-cart not seen in 30 s: NOBEER, back to waiting for GO | E 5.1 step 3 ("else NOBEER and back to 2") |
| Beer-on-train not seen in 10 s: FAULT | E 5.1 step 5; E 4.7 (:90) |
| No can on the car at B: train released, NO CAN | F 5.1 step 2 |
| Any unloader or wall lift limit: motor stops first, reports second; one retry at most | F 5.1 rules (SEQUENCE.md:38-42) |
| Alarm at B holds until reset | F 5.1 rules |
| Simulations use a 30 s loading stop (assumption) | E 4.6 (D-794) |
