# 302 Stop Chain: Contacts and Relays: sources

ESD = review/emergency-stop-design-2026-12-25.md (coordination branch), proposed, paper only (line 3). Fact sheet = rev100/facts/H-control-safety-software.md.

| Fact on the page | Source |
|---|---|
| SR-M channel 1: MS1.1, ES5.1, MS2.1, ES6.1; channel 2 the .2 contacts | ESD 3.2 block; fact sheet 4.3 S1, S2 |
| MS1 in the enclosure (cupboard), ES5 wellness room by the door, MS2 outside the room, ES6 order station | ESD section 2 table; fact sheet 2.6 |
| Loop 24 V, 0.05 A in the button wires; W80 4 x 0.33 mm2 (22 AWG), 35 m | ESD section 6 table |
| RESET M through rest contacts of K-S1a, K-S1b, K-S2a, K-S2b to SR-M start; W86a | ESD 3.2; section 6 (W86a) |
| SR-T channel 1: SR-M contact 3, K4a.3, K-V1.1, K-V2.1, EST.1; channel 2: SR-M contact 4, K4b.3, K-V1.2, K-V2.2, EST.2; W89a, W89b | ESD 3.2; section 6 (W89) |
| RESET T through rest contacts of K-T1, K-T2; W86b | ESD 3.2; section 6 |
| K-T1 and K-T2 in series in the 15 V plus line to the command station (W82, 3.40 A) and booster (W83, 4.15 A) | ESD 3.2; section 6 |
| 24 V group a through K-S1a and K-S2a: fridge, track lift, hatch 1; group b K-S1b, K-S2b: unloader, wall lift, hatch 2; W84 | ESD 3.2 |
| Fuse 4 A machines, 1 A hatches | corrections 3.1 (LHD:288, 420, 441, 495) |
| Force-guided: a welded working contact keeps its rest contact open; RESET refused | ESD 3.2 bullet K-S, K-T; fact sheet 4.3 S3 |
| K4a, K4b drop when hatch 1's 24 V is cut by the master (second way) | ESD 3.1 bullet "The master cuts all track through SR-T. A second way exists" |
| Master: brakes grip 0.1 s; all track dead 0.15 to 0.25 s; estimates, test ST3 | ESD 3.4; corrections MISSING (ESD:119-132) |
| RESET M: machines powered, still; RESET 1 and 2: both hatches proven open, track stays off; RESET T: command station starts STOPPED, outputs off | ESD 3.6 steps 3 to 5; fact sheet 5.5 |
| Welded K-S or K-T: second relay cuts, RESET refused | ESD section 5 |
| One button contact shorted or its block off: other channel cuts; RESET refused after a press | ESD section 5 |
| Broken wire, channels shorted: stop | ESD section 5 |
| RESET held or taped: refused, SR wants press and release | ESD section 5 |
| Both blocks off or button jammed: that button dead; weak; test press only | ESD section 5 |
| 15 V supply fails and returns: K-V drops SR-T; stays dead until RESET T | ESD section 5; fact sheet 6.1 |
| SR definition (compares two channels, finds a short, RESET only after press and release) | ESD 3.2 bullet SR |
| No part chosen; nothing built or tested | ESD:3, 347 |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Safety relay inputs named by terminal: SR-M S11-S12, S21-S22; SR-T S11-S12, channel 2 S21-S22 (host mark sample page 79 "TOO VAGUE") | review/emergency-stop-design-2026-12-25.md 3.2 |
