# 951 Dispatcher and Traffic Planner: sources

TP = origin/main docs/traffic-planner.md; DD = origin/main docs/dispatch-design.md (main at e60094dd).

| Fact on the page | Source |
|---|---|
| Order of control: traffic_planner (plan: order, times, speed, turnouts wanted), right_of_way (may this train go into this block now), dispatcher (checks and releases a command, dry run), EX-CSB1 (track power and motion) | TP "Order of control" table; fact sheet 5.3 |
| Planner not connected to step 3; needs own design and owner's approval | TP "Order of control" last bullet (D-255); fact sheet 5.3 note (D-814) |
| Planner status: code and tests, dry run only; plans and prints; opens no port; nothing tried on a real layout | TP status line |
| Plans all trains together; beer before laps; any mix of directions; no normal direction | TP "What it is for" |
| Inputs: length, block of head and direction, detectors, distance from speed steps; exact position never an input, never used to let a train go | TP "In and out" |
| Outputs: go or hold and reason; reservations with times; speed in scale mph; speed step only with measured speed table; turnouts wanted | TP "In and out" |
| Every move asked at step 2 block by block; refusal holds the train and causes a new plan; turnout passed only when confirmed set and IR foul sensor clear | TP "Order of control" bullets |
| Car first at 20 scale mph at most, only for a loco reported reverse_tested; none is yet | TP rules table row 1 |
| Long trains take turns, lap at most every 15 min (900 s); no lap while a beer is on order unless stood 25 min | TP rules table rows `lap_every`, `laps_wait` |
| Long trains 30 scale mph where the track allows | TP rules table `long_top` |
| One loaded beer train waits at D: off; for the owners | TP rules table `loaded_at`; "Which locomotives pass the test, whether cans may wait on a train at D ... are for the owners to decide" |
| Simulation table: one order, four trains, 16 direction mixes; minutes middle / 90 % / worst; laps per hour of the two long trains: first rules 6.1/12.1/20.1, 2.9/2.6; new default 5.6/10.3/13.9, 2.0/1.8; loaded at D 2.2/6.7/9.5, 2.1/2.0; proposals 1 to 4 in the measuring tool only 2.0/2.2/2.2, 2.4/2.7 | TP "Numbers" tables |
| Dispatcher: the command gate; code and 95 unit tests; dry run | DD section 1 file table; TP "Do not confuse it with dispatcher.py" |
| States requested, validated, sent, confirmed, failed, cancelled; confirmed/failed/cancelled have no exits | DD section 4 |
| Live mode starts HALTED; halt clears only through resume() after a reply on the current link and only while track power known ON | DD section 4; fact sheet 5.4 |
| Partial write or timeout: unknown_outcome, never retried, because a second START could start the route twice | DD section 4 |
| Checks P1 to P7 then T1 to T7 (summarised in plain words) | DD section 5 |
| Only `</ START n>`, `<Q>`, `<S>` used; loco, turnout, power and emergency stop commands refused, never written | DD section 2 table |
| Live serve: armed SerialTransport, store, and a yes typed at its console for each live serve | DD section 7 (armed transport, store); fact sheet 5.4 and 7 C6 (D-324 replaces the sign-off) |
| Simulation takes for granted a train stops exactly at the end of its last block; without that stop 7 of 8 runs with speeds 30 % wrong ended unsafe | TP "What the simulation takes for granted" |
