# 952 KITT LINK Operator Screen: sources

LM = origin/main docs/link-monitor.md; PM = origin/main docs/permission-modes.md; SAFETY = origin/main docs/SAFETY.md (main at e60094dd).

| Fact on the page | Source |
|---|---|
| Not a safety device; shows what was last seen; can be stale; never used to decide power is off | LM:13-15; SAFETY "KITT LINK is not a safety device"; fact sheet 6.2 |
| Tap socket: copy of each line the serial transports send (lap, drive; guardian shows under drive_guardian) | LM "How it works"; supervised-drive.md guardian paragraph; fact sheet 4.4 P1 |
| Kernel USB monitor: CSB1 traffic whoever has the port | LM "Seeing the CSB1 whoever has the port (usbmon)"; fact sheet 4.4 P6 |
| mega_feed passes every hut 0 line to KITT LINK | kitt_mega README "Who talks to the Mega" |
| Files: stop states (nothing writes them yet), orders | fact sheet 4.3 S12, 4.4 P9; 9.4 orders service |
| View only; never opens a serial port; no command changes power or motion | LM:984-985 ("never opens a serial port, never writes to a board and has no command that changes power or motion") |
| Two controls reach other programs: Test & routes starts the supervised lap; MUTE asks a running lap | LM:29-32 |
| Tabs: nine for everyone; admin Users & totals, Roster; developer Test & routes, cirKITT Designer; and what each shows | LM "Tabs (graphical window)" and the two tables |
| Run mode: commissioning only, person at every run; normal LOCKED; nothing can be pressed | LM Run mode row |
| Order beer 1 to 24 | LM Orders row |
| Admin: "admin" + Pi password; PAM sudo and the sudo group; 15 min idle re-lock | PM:62, 131-136; fact sheet 9.5 |
| Developer: "dev" + Pi password; 10 min idle, 60 min limit; every switch ON at start, each flip logged, all back ON at exit | PM:65, 76; fact sheet 9.5 |
| 3 wrong passwords: locked 60 s | PM:133 |
| Remote session (SSH, tmux, screen, mosh, screen-sharing server): view only in every mode | PM:139; fact sheet 6.1 (D-495-497) |
| Admin runs KITT and bypasses no safeguard; developer is admin plus switches | PM:83-87 |
| Conflict: dev from normal or admin (PM, owner 2026-12-12) vs only from admin (CLAUDE.md, SAFETY:47-49); not resolved | fact sheet 7 C3; SAFETY.md:47-49; PM:57-68 |
| Never bypassed list | fact sheet 9.5 (N1 to N14) |
| Modes are not a security boundary; the Pi login is | PM:105-110; fact sheet 6.2 |
| Occupied block by hand and throw without IR check: not built, refused in every mode | fact sheet 9.5 (CL:40-41) |
| Every block UNKNOWN until a live report; with no proof a track output is live, a detected block not occupied shows UNKNOWN | fact sheet 6.1 (D-310); LM "Occupancy and the HALT banner" |
| Run mode stop circuits A, B, H1, H2, T, M; closed ready, open pressed or broken wire, else not known; counts 5 s; nothing writes it today | fact sheet 4.3 S12 (LM:505-525; RUN:62-68) |
| Cannot show: traffic while the port is closed (restart, short not seen); Mega link while mega_feed not running; real signal lamps; blocks without a detector | LM "What it cannot show" |
| Merged on main with tests | LM "Tests" section heading (line 1647) |
