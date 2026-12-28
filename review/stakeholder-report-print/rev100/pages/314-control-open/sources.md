# 314 Control: Failures, Conflicts, Not Known: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections file. Main = origin/main e60094dd.

| Fact on the page | Source |
|---|---|
| Pi stops during a supervised drive: loco keeps last speed, at most step 24 for 6313 or step 60 for 645, until track power is cut by hand; accepted for the test track only | origin/main docs/supervised-drive.md "The gap when the Pi stops"; fact sheet 6.1 (CL:69-73; SD:221-239) |
| Drive program killed: guardian sends the stop sequence, waits 1 s for `<p0` | supervised-drive.md guardian paragraph; fact sheet 6.1 (SD:204-209) |
| Command station restart: every output OFF, EX-RAIL fresh, loco table empties | fact sheet 6.1 (SSD:36-42) |
| Hut 0 silent: red flashing in 3 s; DTR reset after 3 s; after 3 resets in 60 s letters stay held | fact sheet 6.1 (KMR:136-146); kitt_mega README |
| Dispatcher send faults: link down before a byte failed + HALT; partial write or timeout unknown_outcome, never retried | fact sheet 6.1 (DD:80-84); origin/main docs/dispatch-design.md section 4 |
| CAN adapter: can0 disappears on USB loss; listen-only not restored after a replug | fact sheet 4.1 L3 (P5-115; corrections: line 53 of the communications paper) |
| Remote session: KITT LINK view only in every mode; every stop stays available | fact sheet 6.1 (D-495-497; PM:333) |
| Pi-alive expiry on the CSB1 required before any Pi-commanded run except the supervised drive; not built; EX-RAIL on main has routes 1, 2, 3, 101 and sequence 201 only | fact sheet 4.1 L1, 6.2 (D-441; D-670; EXR read 2026-12-27) |
| Lined latch that expires on its own required before any automated run; not built | fact sheet 6.2 (D-400 (1); CL:83-84) |
| Board acknowledging writes with a stuck output not detected | fact sheet 6.2 (KMR:54); kitt_mega README "Known gap" |
| Conflict hut 0 power | fact sheet 7 C1 |
| Conflict EX-CSB1 supply 12 V vs 15 V 5 A kit | fact sheet 7 C2 |
| Conflict isolator chip ADuM3160 vs ADuM4160/ADuM5000 | fact sheet 7 C12 |
| Conflict common ground | fact sheet 7 C15 |
| Conflict BD20 inputs | fact sheet 7 C16; corrections 6.2 (D-587) |
| Conflict Rev H link | fact sheet 7 C19 |
| Conflict SSH | fact sheet 7 C7 |
| Conflict station bus medium, open | fact sheet 7 C18 |
| Conflict enclosure position, open | fact sheet 7 C20 |
| Watchdog change stacked on a superseded change; GitHub reports it conflicting with main; who reworks it not known | fact sheet 7 C21; corrections 2.3 (gh pr view 2026-12-27); 8 N17 |
| Not known: Pi, HAT, 27 W supply ordered; UPS | fact sheet 8 N1, N21 |
| Not known: hut 0 supply; 5 V source for temperature bar and EPICAC | fact sheet 8 N3 |
| Not known: isolator rating; VBUS-open lead part | fact sheet 8 N6, N7 |
| Not known: CAN adapter listen-only, terminator, current | fact sheet 8 N13 |
| Not known: station bus medium and adapter; keyboard | fact sheet 8 N12, N14 |
| Not known: wdt_bench result; office network; Pi OS version | fact sheet 8 N16, N18, N24 |
