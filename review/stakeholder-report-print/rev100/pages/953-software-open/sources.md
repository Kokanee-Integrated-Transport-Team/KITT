# 953 Software: Status, Conflicts, Not Known: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections file. ESD = review/emergency-stop-design-2026-12-25.md (proposed).

| Fact on the page | Source |
|---|---|
| "Merged" = code on main with tests or simulation; not tested on hardware since the fault | fact sheet status key (line 3, BUILT) |
| KITT LINK view only; occupancy engine; orders service; mega_feed writes only lamp letters and `?` | fact sheet 9.4; kitt_mega README ("It writes only the six lamp letters and ?") |
| Throttle window dry run; STOP and EMERGENCY STOP always work | fact sheet 3.2 note (TD:3-4, 20-22) |
| Supervised lap and drive with guardian: live refused today | fact sheet 9.4 (D-302, D-323) |
| Planner, right of way, dispatcher: dry run; planner not connected | fact sheet 5.3, 9.4 |
| Scaffolds: MQTT topic names only; no client | fact sheet 9.4; 4.4 P7 |
| Viewer intents up, down, stop, finish, estop: design open, not on main | fact sheet 4.4 P5 (P130; D-223; D-295) |
| Broker with Pi-alive sender, CAN reader, station bus service: to write (test-oval draft) | fact sheet 8 N20; 9.4 |
| kitt_mega 2 merged, not flashed; board runs pin-test sketch | fact sheet 2.2, 2.3 |
| AVR watchdog 2 s, open change, conflicting with main | fact sheet 2.3; corrections 2.3 |
| LIVE TEST write path (letters T, E, K) approved as a design; reflash and merge need their own yes | fact sheet 5.8 (D-314) |
| EX-RAIL routes 1, 2, 3, 101 and sequence 201; Pi-alive expiry and lined latch not built | fact sheet 6.2 (EXR read 2026-12-27; D-400 (1)) |
| Elevator program reviewed on 24 December breaks bench stop rules 1, 7, 9 and 10 | ESD 4.2 last line before "Not covered yet" |
| Rev H firmware tasks designed; Pi service not written | fact sheet 4.1 L4 |
| Conflict developer mode entry: not resolved; SAF:11 says CLAUDE.md governs | fact sheet 7 C3 |
| Conflict people at live runs: D-750 newest; CLAUDE.md wording PR not done | fact sheet 7 C4 |
| Conflict dispatcher sign-off: D-324 governs | fact sheet 7 C6 |
| Conflict MQTT broker listener 0.0.0.0 vs D-553 (4) reading | fact sheet 7 C8 |
| Conflict MQTT as the bus vs code | fact sheet 7 C9 |
| Conflict KILL ALL | fact sheet 7 C13 |
| Conflict lamp letters | fact sheet 7 C14 |
| Not known: programs to write | fact sheet 8 N20 |
| Not known: who writes stop_status.json and estop_status.json | fact sheet 8 N19 |
| Not known: code-base size and split | fact sheet 8 N22 |
| Not known: debug mode entry rule, host by a CLAUDE.md wording change | fact sheet 8 N23 |
| Not known: LIVE TEST pin, colour, place, unpowered gap acceptance | fact sheet 8 N15 |
| Not known: Pi OS version | fact sheet 8 N24 |
