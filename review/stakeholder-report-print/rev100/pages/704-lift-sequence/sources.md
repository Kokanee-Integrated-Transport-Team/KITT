# Sources for 704-lift-sequence (Loading Lift: Sequence)

Fact sheet = rev100/facts/E-load-lift-fridge.md; WC = study/lift-design/waiting-with-can.md (read directly, section 9).

| Fact on the page | Source |
|---|---|
| Step 0: both limits on at power-up: FAULT | sheet 5.1 step 0 (main.py:662-663) |
| Step 1: homes down at 50 mm/s by itself unless STOP held | sheet 5.1 step 1 |
| Step 2: BOTTOM green, waits for GO; GO refused in other states | sheet 5.1 step 2; 4.3 GO row (PI_PROTOCOL.md:50) |
| Step 3: ARMED blue; beer-on-cart 1 s within 30 s, else NOBEER back to BOTTOM | sheet 5.1 step 3 |
| Step 4: first trip 50 mm/s measures 500 to 3500 mm; then 150 mm/s; 25 mm/s last 100 mm | sheet 5.1 step 4 |
| Step 5: TOP; sensor 4 300 ms within 10 s else FAULT; LOADED | sheet 5.1 step 5 |
| Step 6: DOWN to bottom limit | sheet 5.1 step 6 |
| Step 7: beer-on-cart off 0.5 s after arrival else FAULT; DONE n | sheet 5.1 step 7; 4.3 DONE |
| Any: STOP wire low or message: halt, STOPPED, red flashing; RESET refused while STOP low; reset button 1 s; restart homes | sheet 5.1 "any" row |
| Start switch still on 1.5 s; 50 mm overrun: FAULT | sheet 5.1 step 4; 6.1 |
| T = car proven at its mark; timeline T-80 CAN, T-70 CAN ON CART 1 s steady, T-49 AT WAIT (brake proof, asleep), T-36 RELEASE (S1, S2 closed; 13 s reserve), T train stands HOLD, T+2 GO (CS on, lift wakes), T+14 LOADED, T+19 AT WAIT DONE (S1, S2 closed), T+20 rails live train leaves | WC section 9 table (lines 238 to 254); sheet 5.2 paragraph after table |
| Time at A 20 s, plan 23 s; 34 s back to bottom; 47 s without waiting place; order later than 67 s before T | sheet 5.2 paragraph (LH 5.1; WC 1); WC section 9 bullet "Order later than 67 s" |
| Protocol text on LOADED "Restart the train" | sheet 4.3 LOADED; C4 |
| Host: held until BOTTOM | sheet 4.6 D-265, D-294; C4 |
| Later host decision: leave once cart back at S-WAIT with beam proving opening empty, second check; until then waits for bottom switch | sheet 4.6 D-811; C5 |
| Pi side: ARMED within 2 s (est.); LOADED 10 s else FAULT; DONE and BOTTOM 15 s (est.); never started on LOADED alone | sheet 4.7 (beer-delivery-runs.md:88-91) |
| HB once a second; no Pi heartbeat checked; Pi holds after 3 s without HB (est.); final firmware not started | sheet 4.3 paragraph; 4.7 "Lost heartbeat" |
| Protocol example sends GO and starts fridge before ARMED | sheet 5.1 last paragraph (PI_PROTOCOL.md:87-91) |
| Motor run on bench 20 mm/s; full sequence not confirmed; not merged | sheet 2.1 "Bench status"; 1.2 P189 row |
| Simulations 30 s loading stop | sheet 4.6 D-794 |
