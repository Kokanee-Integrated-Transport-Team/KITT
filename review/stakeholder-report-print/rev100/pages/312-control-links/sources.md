# 312 Links: Serial, CAN, USB and Sockets: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections file. Main = origin/main at e60094dd.

| Fact on the page | Source |
|---|---|
| Supervised lap and drive are the live senders (refused live today) | fact sheet 9.4 |
| kitt-link.sock: Unix datagram socket, copy of each sent line after its bytes are written; dropped with no listener | fact sheet 4.4 P1 (LM:969-992; link_tap.py:20-21, 38) |
| kitt-lap-control.sock: KITT LINK MUTE to the running lap, sound only | fact sheet 4.4 P3 (kitt_mute.py:16-18) |
| Drive and guardian: drive's own port fd and a control socket; guardian sends the stop sequence if the drive ends without confirmed stop | fact sheet 4.4 P4 (SD:187-219) |
| Lamp socket kitt-mega-lamp.sock, mode 0600, one client | fact sheet 4.4 P2 (KMR:112-124); main firmware/arduino/kitt_mega/README.md "Who talks to the Mega" |
| mega_feed sole owner of the hut 0 port; passes every line to KITT LINK | main kitt_mega/README.md ("one owner: mega_feed ... passes every line to KITT LINK") |
| Kernel USB monitor: read-only copy of CH340 bulk traffic to KITT LINK (and EPICAC) | fact sheet 4.4 P6 (LM:1374-1398) |
| estop_status.json and stop_status.json read by KITT LINK; nothing writes them today | fact sheet 4.3 S12, 4.4 P9 (LM:483-490, 505-525) |
| last_known.json never fed into any decision | fact sheet 4.4 P8 (SSD:212-243) |
| KITT LINK view only, opens no port | main docs/link-monitor.md:1, 984-985 ("never opens a serial port") |
| MQTT topic names only; no MQTT client in services | fact sheet 4.4 P7; 7 C9 |
| Command station: /dev/ttyUSB0 today; one owner at a time with flock and TIOCEXCL | fact sheet 4.1 L1 |
| Isolator 1 for the command station; isolator 3 for hut 0 (numbering as in the fact sheet diagram 9.1) | fact sheet 9.1 |
| Hut 0 opened only by its /dev/serial/by-id name | fact sheet 4.1 L2 |
| DCC-EX text, 115200 baud | fact sheet 4.1 L1; 2.8 |
| Drive: link error runs the stop sequence; dispatcher HALT link_lost; USB pulled: loco keeps last speed until track power cut, accepted for test track only | fact sheet 4.1 L1 (SD:174, 221-239; DD:94-99; CL:69-73) |
| Link used before the fault; isolator bought, not fitted | fact sheet 4.1 L1 status |
| "Pi alive" latch 200: one command every 100 ms; guard loop every 500 ms; on expiry all off, stored speeds overwritten; stop in 0.5 to 1.0 s, at most 0.32 m at 60 scale mph; proposed draft | fact sheet 4.1 L1a (TOS:609, 663, 768, 835) |
| Pi-alive expiry required before any Pi-commanded run except the supervised drive; not built | fact sheet 4.1 L1; 6.2 |
| Hut 0 link: one character from the Pi; lines READY, OCC, TAG; lamp red flashing in 3 s; mega_feed holds letters after 2 s silence, DTR reset after 3 s, at most 3 in 60 s | fact sheet 4.1 L2 (KMR:68-146) |
| Hut 0 link ran kitt_mega 1 from 11 to 15 December | fact sheet 4.1 L2 status |
| CAN: SocketCAN, listen only, 125 kbit/s; disappears on USB loss; listen-only not restored after replug; no Pi code reads it yet | fact sheet 4.1 L3 |
| Block occupancy: BD20 on turnout Megas, reported on CAN, expiring "block clear" latch per block set by the Pi; Pi offline every block occupied, nothing runs; decided, not built | corrections 6.2 (D-587 PQ-115 (a)) |
| Rev H J5: heartbeat from the Pi, stop latching until RESET; elevator must stop itself on missed heartbeat; unloader safe state plates open, can lowered | fact sheet 4.1 L4 (P160 README; D-267; D-511 (2)) |
| BOS-1: 9600 8N1, HB once a second; offline after 3.5 s, ignores taps | fact sheet 4.1 L5 (BOS1_PROTOCOL.md) |
| Station bus RS-485 19,200 baud, each station every 0.5 s, 3 s silence unknown, not a safety path; proposed | fact sheet 4.1 L6 (FS1:525-544) |
| No stop passes through any of these links | fact sheet 4.3 rule (D-509) |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| KITT LINK box "today view only"; foot: train and turnout control from KITT LINK not barred, not designed yet | host mark sample page 162 (struck "moves a train", "moves a turnout") |

## Fable check of 27 December

| Change | Source |
|---|---|
| Pi to hut 0: "Pi to Mega: one character each; Mega to Pi: lines READY, OCC, TAG and replies" (the Mega also sends ERR, OK, WATCHDOG, FAULT, BAD) | origin/main firmware/arduino/kitt_mega/README.md:70-98 |
| Box "Supervised lap, drive": "live senders; refused live today" (replaces "the only senders today"; the port has one owner at a time out of several programs) | fact sheet H 4.1 L1 and 9.4; decisions.md D-302, D-323 |
| Foot: KITT LINK control not barred (host, 27 December); a design for throttle panels in KITT LINK is open, not approved; the Throttle window is built as a dry run and sends nothing | gh pr view 130 (OPEN, "Design: throttle panels inside KITT LINK (design only ...)"); fact sheet H 4.4 P5; origin/main docs/throttle-design.md:3-4; decisions.md D-825 (10) |
| "Pi alive" latch: "required before any Pi-commanded run except the supervised drive on the test track; not built" | decisions.md D-670, D-441; fact sheet H 4.1 L1 |
| "Pi alive" latch time: 0.5 to 1.0 s (test-oval draft, at most 0.32 m at 60 scale mph) or about 1.1 s (turnout confirmation design); not settled | review/drafts/test-oval-2026-12-24/test-oval-system.md:835; facts/B-turnouts.md TF-19 (PR 280:459) |
