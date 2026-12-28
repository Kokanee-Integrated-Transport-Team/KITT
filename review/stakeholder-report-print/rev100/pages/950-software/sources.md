# 950 Software: What Runs Where: sources

Revised 27 December 2026 for the host marks (p159, p173) and to take in the dropped page 953; revised again after the Fable check of 27 December (Throttle stop wording, expiry and latch conditions, stop file scope, R.O.N.A.L.D. meaning, turnout row finders). Table set at 11.2 px to fit the split expiry and stop writer rows. Fact sheet = rev100/facts/H-control-safety-software.md (section 9.4 as start) with its corrections file. Main = origin/main e60094dd.

| Fact on the page | Source |
|---|---|
| R.O.N.A.L.D. spelled out: Railway Operations Network for Automated Lager Delivery; it means the main computer (Pi), hut 0 and the control network they run; the main computer and hut 0 boxes are both marked "part of R.O.N.A.L.D." | decisions.md D-690 (meaning), D-767 (dots, spelled out at first mention); fact sheet H line 5; host marks p11 ("FIRST MENTION OF RONALD"), p12 ("Main computer" struck, "R.O.N.A.L.D." written). Revised after the Fable check of 27 December: the earlier "main computer software" had no recorded source |
| Replacement main computer and command station are ordered | host marks p13 "ORDERED" twice; p159 "replacement not installed" struck (host statement) |
| Pi programs are Python standard library only | fact sheet 9.4; 7 C9 (CL:104) |
| KITT LINK view only; Throttle window built in dry run, sends nothing; STOP and EMERGENCY STOP never locked; in dry run every stop result begins "DRY RUN, NOTHING WAS SENT" and tells the operator to cut track power by hand | origin/main docs/link-monitor.md:1-3, 984-985; docs/throttle-design.md:3-4, 20-22, 85, 362-365 |
| Occupancy engine: unknown counts occupied | link-monitor.md "Occupancy and the HALT banner"; fact sheet 9.4 |
| Orders service: queue, SQLite services/data/orders.db | fact sheet 9.4; link-monitor.md Orders tab |
| Supervised lap and drive merged; live refused; guardian runs the stop sequence if the drive dies | fact sheet 9.4 (D-302, D-323); 6.1 (SD:204-209) |
| prog_reader: a person types YES per read; mega_feed sole owner of the hut 0 port | fact sheet 9.4 |
| Planner plans all trains ahead, asks right of way per block, not connected to the dispatcher; dispatcher releases one command; dry run | origin/main docs/traffic-planner.md "What it is for", "Order of control"; fact sheet 5.3 |
| Scaffolds: MQTT topic names only; real links are Unix sockets and serial | fact sheet 4.4 P7; 7 C9 |
| Central control programs to write: broker with Pi-alive sender, CAN reader, station bus service | fact sheet 8 N20; 9.4 (TOS) |
| Gates: dispatcher live needs armed serial transport, store, a yes typed per serve; only START, Q, S; lap and drive: a person types CHECKED, ON, GO; only ON in that run powers the main track | fact sheet 5.4 (D-324; DD:26-36); 5.2 (SSD:184-210; D-306) |
| Command station: CommandStation-EX; EX-RAIL routes 1, 2, 3, 101 and sequence 201; Wi-Fi and Ethernet off; Pi-alive expiry and self-expiring latch not built | fact sheet 2.8; 6.2 (EXR read 2026-12-27; D-400 (1)) |
| Hut 0: kitt_mega 2 merged, not flashed; lamp, temperature bar; AVR watchdog 2 s in an open change, bench test first | fact sheet 2.3; corrections (PR #143 conflicting) |
| Turnout hut: no hut exists; no hut program written | fact sheet B line 7; B TN-31 |
| Rev H: Pi heartbeat, latched STOP, no motion at power-up until RESET required; final firmware not started; Pi service not written | fact sheet E 4.3 (D-664 (1); builder on I173 2026-12-27 03:17 "Final firmware has not been started"); H 4.1 L4 |
| BOS-1: text lines 9600 8N1, heartbeat every 1 s; protocol designed | fact sheet H 4.1 L5 |
| Table "Not written yet", turnout hut row: hut hardware drawings and bench build, DCC library loop check (two DCC inputs, three serial ports, 5 ms), latch ids, firmware version of the replacement command station; finds out: hut designer (TN-07, TN-11, TN-12, TN-15, TN-18, TN-31), latch ids coordinator then host (TN-19), firmware version host on arrival (TN-21) | fact sheet B TN-07, TN-11, TN-12, TN-15, TN-18, TN-19, TN-21, TN-31 |
| Why: the planner lets no train over an unconfirmed turnout | traffic-planner.md "Order of control" (turnout confirmed set and IR foul sensor clear); "A turnout is not confirmed: the train waits before it" |
| Lift and fridge board row: final firmware not started; no Rev H motor before the firmware stop is approved and merged; none before the emergency stop is finished; fridge cooling and controller not chosen | fact sheet E 4.3; E item 12 (D-333, D-756); E conflict C17 |
| Why: Orders tab shows "queued: delivery not built yet" | link-monitor.md Orders tab, "Live queue" |
| Central control programs row: station bus medium open (CAN or RS-485); test-oval definition has not passed its review | fact sheet H 7 C18, 8 N12; 6.2 (TOC:5) |
| Planner to dispatcher link row: own design and owner's approval; stop point at the end of each block; measured lengths and speed tables | traffic-planner.md "Before it can be used on a real layout" |
| Command station "Pi alive" expiry: required before any Pi-commanded or Pi-held run other than the supervised drive; to be built and proven on the bench; latch that expires on its own: required before any automated run; who writes them: not known yet, coordinator | origin/main docs/SAFETY.md:40-43 (D-317, D-441, D-670, D-400); fact sheet H 6.2 first two bullets. No source names the writer; "coordinator" as the role that settles it |
| Stop state writer (stop_status.json): "a later program", nothing writes it today; KITT LINK shows stops from stop buttons, hatches, lifts and the operator call only from that file (track overload, HALT, unconfirmed stop and guardian takeover are shown today from other sources); stop circuit parts not chosen; who writes it: coordinator (stop design follow-up) | origin/main docs/link-monitor.md:458-460, 482-483; fact sheet H 8 N19, N10; 6.2 (ESD:347). No source makes the writer a condition of an automated run |
| "Merged" = on main with unit tests or simulation, not run on hardware since the fault | fact sheet status key (line 3) |
| Network: Wi-Fi client, outbound only; no SSH; no screen sharing; reading to confirm: no listener off the Pi | fact sheet 2.9 (D-544, D-553) |

Dropped from the old page: the clear-step row of the gate table (it is in the stop chapter). From page 953 (dropped): the program status table is merged into the drawing; the "Not known" rows are in the "Finds out" column; the conflicts table was left out (no decision hangs on it here); the developer-mode conflict stays on page 952 and the dispatcher sign-off rule on page 951.
