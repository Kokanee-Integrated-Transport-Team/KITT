# 950 Software: What Runs Where: sources

Fact sheet = rev100/facts/H-control-safety-software.md (section 9.4 as start). Main = origin/main e60094dd.

| Fact on the page | Source |
|---|---|
| Pi programs are Python standard library only | fact sheet 9.4; 7 C9 (CL:104) |
| KITT LINK: operator screen, GTK, view only, sends nothing to a board | origin/main docs/link-monitor.md:1-3, 29-31, 993-994; fact sheet 9.4 |
| Throttle window: dry run, sends nothing; STOP and EMERGENCY STOP always work | origin/main docs/throttle-design.md:3-4, 20-22; fact sheet 9.4 |
| Occupancy engine: unknown counts occupied; HALT latch | link-monitor.md "Occupancy and the HALT banner"; fact sheet 9.4 |
| Orders service: SQLite services/data/orders.db | fact sheet 9.4 |
| Supervised lap and drive merged; live refused today; guardian runs the stop sequence if the drive dies | fact sheet 9.4 (D-302, D-323); supervised-drive.md guardian paragraph |
| Person types CHECKED, ON and GO | fact sheet 5.2 (SSD:184-191, 207-210; D-306) |
| prog_reader: programming track read only; a person types YES per read | fact sheet 9.4 |
| mega_feed: sole owner of the hut 0 port | fact sheet 9.4; kitt_mega README |
| Order of control: traffic_planner, right_of_way, dispatcher, EX-CSB1; planner asks right of way block by block; planner not connected to the dispatcher | origin/main docs/traffic-planner.md "Order of control"; fact sheet 5.3 |
| Traffic planner: dry run, plans and prints | traffic-planner.md status line |
| Dispatcher: checks and releases one command; dry run | dispatch-design.md sections 1, 4, 7 |
| Dispatcher live: armed SerialTransport, a store, and a yes typed at the console for each serve | fact sheet 5.4 (D-324); dispatch-design.md section 7 |
| Only `</ START n>`, `<Q>`, `<S>` used; others refused | dispatch-design.md section 2; fact sheet 5.4 |
| Scaffolds train_orchestrator, sensor_gateway, loadcell_monitor, display_dashboard: MQTT names only; no MQTT client | fact sheet 9.4; 4.4 P7; 7 C9 |
| Test-oval draft programs to write: broker, CAN reader, station bus service, Pi-alive sender | fact sheet 9.4; 8 N20 (TOS P6, P7, P15-P17) |
| Command station: CommandStation-EX; EX-RAIL routes 1, 2, 3, 101 and sequence 201; Wi-Fi and Ethernet off; written on main, flashed later | fact sheet 2.8 (CFG:21-22; D-553 (2)); 6.2 (EXR read 2026-12-27) |
| Not built on the command station: Pi-alive expiry, lined latch expiry, trip latch | fact sheet 9.4; 6.2 |
| Hut 0: kitt_mega 2 merged, not flashed; lamp, temperature bar, old BD20 and RFID inputs | fact sheet 2.3 |
| AVR watchdog 2 s in an open change, not merged; bench test first | fact sheet 2.3 |
| Rev H firmware tasks: heartbeat from the Pi, stop latching until RESET, no motion at power-up until RESET; Pi service not written | fact sheet 4.1 L4 (P160 README:17, 34-37) |
| BOS-1: text lines 9600 8N1, HB once a second | fact sheet 4.1 L5 |
| "Merged" means code on main with unit tests or simulation; not run on hardware since the fault | fact sheet status key (line 3: BUILT = merged, not tested on hardware since the fault); traffic-planner.md "Tests"; dispatch-design.md file table (95 unit tests) |
| Gate table: only a person typing ON powers the main track; nothing at login or timer; CHECKED, ON, GO typed before every lap and drive; clear step: speed 0 forward set for each loco with power off, emergency stop, last report must be forward e-stop, else stop before ON | fact sheet 5.2 (SSD:145-210) |
| Network: Wi-Fi client, outbound only; no SSH; no screen sharing; reading to confirm: no listener off the Pi | fact sheet 2.9 (D-544, D-553) |
