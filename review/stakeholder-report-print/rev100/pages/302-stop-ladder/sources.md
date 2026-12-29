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

## Fable check of 27 December

| Change | Source |
|---|---|
| MS1.1 label "enclosure" replaced by "at stop relays"; foot: place of the stop relays and MS1 not known, host decides (stop design: "cupboard"; earlier proposal in or at the wellness room) | ESD:27-28; decisions.md D-746, D-825 (9); fact sheet H 2.5, 7 C20 |
| W84 label "4 A or 1 A fuse" replaced by "4 A fuse"; note "Hatch fuse: not known" (hatches motorized, earlier 1 A fuse was for the hand-pulled hatch) | decisions.md D-795; facts/A-track-power.corrections.md lines 17-20 |
| "no part chosen" replaced: relay type Omron G7SA proposed, the rest not chosen | ESD:91-92, 347 |
| "track lift" renamed "loading lift" | draft/STYLE.md rule 17 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added. Applied from a Fable check of job p24 (stop section read as current where the power section says to be revised; 202, 204, 301, 701, 710, 901 already marked).

| Change | Source |
|---|---|
| Foot: 'K-S contacts and 4 A fuse: drawn for one 24 V supply per machine; to be revised for the 24 V main (host intent, not designed; coordinator).' added; the ladder row '24 V, group a / W84, 4 A fuse / K-S1a, K-S2a' draws the per-machine arrangement, as 301 does | D-826 (3); stop design ES:84-85 |
| Foot shortened to fit the added sentence (no fact removed): 'a module that compares two channels, finds a short between them and accepts RESET' became 'compares two channels, finds a short between them, accepts RESET'; 'Times are estimates of the stop design' became 'Times: stop design estimates'; 'Proposed design, paper only: relay type Omron G7SA proposed' became 'Paper design only: relay Omron G7SA proposed' | layout |
