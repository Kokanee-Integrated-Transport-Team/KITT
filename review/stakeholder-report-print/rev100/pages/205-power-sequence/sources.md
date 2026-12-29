# Sources: 205-power-sequence (Track Power: Trip, Stop and Return)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md; ES = .../study/stop-design/emergency-stop-design.md.

| Fact on the page | Source |
|---|---|
| Step 1: feeders plugged as the stage allows, A2 out; stop plugged in, ON not pressed | S-01; OV:796 |
| Step 2: always-on bar on; Pi, nodes, hut 0 boot; nothing moves, lamps dark, frogs dead | S-02; OV:797 |
| Step 3: ON at the stop; both boards boot STOPPED, outputs off; start script runs POWEROFF | S-03; OV:798; OV:660 (AUTOSTART row (a)) |
| Step 4: operator starts the broker on the Pi; it resets the command station by a pulse | S-04; OV:799 |
| Step 5: broker loop, Pi-alive latch 200, speed 0 to the session cab | S-05; OV:800 |
| Step 6: clear stop 968, then power on 950; CS-MAIN on; booster on handler powers A1, A2 | S-06; OV:801 |
| Step 7: each node proves CS-MAIN and its far output within 250 ms; Pi sets 241, 242; 950 sets 201 | S-06; OV:801 |
| Step 8: lamp green; under 1 s | S-06; L-08 |
| Short on CS-MAIN: driver limits in microseconds; firmware cuts after 5 ms (fault pin and current) or 100 ms (current alone); off 40 ms; re-powers and raises overload; handler 961 POWEROFF first, latches 203, 202, e-stops locos; 203 clears only by a restart (the stop), then clear stop and power on | F-02; S-18; L-19; OV:842; OV:662 (row (b)) |
| Short on A1 or A2: booster cuts (5 or 100 ms), re-powers after 40 ms, handler switches A1 and A2 off, latch 209; Pi clears 242/243; guard 963 all off; others e-stopped about 0.45 s later; restore at booster reset button or the stop, clear stop, power on | F-03; S-16; L-17; OV:843; D-589 PQ-104 (b) |
| RailSync lost: firmware switches both BOOST outputs off 100 ms after last packet, no script handler | F-04; S-15; L-02; OV:845 |
| Output not proven within 3 s of power on: 965 stop | S-11; OV:664 (row (d), ATTIMEOUT 3000) |
| Pi silent: latch 200 not refreshed with 205 set: 964 stop; e-stop within 0.5 to 1.0 s | L-01, L-11; OV:663, 850 |
| TRACK POWER STOP pressed: both boards lose 15 V and die; coast while supplies drain, time not known; ON restarts STOPPED, outputs off | F-01; OV:833 |
| Script stop 960: LATCH 202, UNLATCH 205, 201, ESTOPALL, ESTOP_PAUSE, DELAY 100, POWEROFF | S-17; OV:665 (row (e)) |
| POWEROFF acts on MAIN and PROG only; booster uses SET_POWER and follows RailSync loss after 100 ms | L-21; S-15; OV:638, 655, 689 |
| Clear stop 968 refused while move lock, 203 or 205 set; ESTOPALL, ESTOP_RESUME, UNLATCH 202; then a separate power on 950; after both every loco still at stop | S-19, S-20, L-22; OV:670 (row (k)); OV:44 |
| Full-size return after a master stop: 7 steps (cause removed and buttons released; throttles to 0; RESET M; RESET 1 and 2 at the hatches, proven open; RESET T, refused while a hatch is not open; RESET A and B; confirm, clear stop, speed 0, power on) | corrections (replaces S-26 to S-30); ES:144-154; S-29 |
| After EST: steps 1, 2, 5, 7; after a hatch stop or shut hatch: 1, 2, 4 (that hatch), 5, 7 | corrections; ES:154 |
| RESET T through the rest contacts of K-T1, K-T2; welded K-T refuses reset | L-25; ES:75, 314; F-18 |
| 15 V supply fails and returns: K-V drops SR-T; track stays dead; RESET T needed | F-20; ES:284 |
| Very short dip or K-V welded: K-V may not drop; command station restarts STOPPED: a program's work (weak) | F-21; ES:285 |
| Firmware retry 40 ms (OV, v5.6.6 source) differs from 10 s in main lap-test notes | C-14; LAP:473-474; OV:842 |
| Trip levels 3000, 2000 mA not settled | C-03; D-822 |

Not sourced, left as not known: coast time after the stop (supply drain time); keep-alive run-on distance.

## Revision of 27 December: content of 206-power-open folded in (206 is dropped)

| Fact on the page | Source |
|---|---|
| TRACK POWER STOP row: supplies lose 120 V, coast time not known, ON restarts STOPPED | F-01; OV:833 |
| Train on a cut as CS-MAIN drops: steady DC ended by the 100 ms rule | F-13; OV:879 |
| Booster processor hangs: steady DC possible, screen can show track off; only the stop and a watchdog | F-09; OV:869 |
| Booster out of phase: short at the first wheel; phase test | F-10; OV:870; S-42 |
| Ordinary USB lead on isolator 1 keeps logic alive; lead with no 5 V conductor | F-11; OV:874 |
| Stop contact welds: stop plug out, then five board plugs | F-12; OV:878; OV:453 |
| Supply folds back: board restarts STOPPED, booster stays off, broker alarm | F-14; OV:880 |
| Mains on one rail: 120 V to earth; floating protects equipment only | F-15, F-30; OV:898, 894 |
| Mains across both rails: tap fuses open at 94 to 118 mA | F-16; OV:899-900 |
| K-T closes onto about 330 uF, surge not limited; relay switches 6 A at most | F-25 (HC finding 2, lead; ES:351) |
| Open between sources: where the stop cuts; trip 3.0 or 2.0 A; RailSync source; loss handler (D-440) vs none on purpose (OV); four or five plugs; retry 40 ms or 10 s | C-01, C-03, C-05, C-13, C-14; corrections (D-440 vs OV:689, 695) |
| Not covered: steady DC not seen; no screen text means safe to touch | F-31; OV:60 |
| Not known items: pointer to the Not Known page (983-not-known) | A section 8 (N-01 to N-29) |
| Dropped from the 206 table (left to the Not Known page and the stop chapter): wellness route owners' conflict (C-08), "a stop does not free a trapped hand" (F-33) | C-08; F-33 |
| Power-on boxes shortened to two lines; same steps | S-01 to S-06 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added. Applied from a Fable check of job p24 (stop section read as current where the power section says to be revised; 202, 204, 301, 701, 710, 901 already marked).

| Change | Source |
|---|---|
| 'Open between sources' bullet: 'stop design: 15 V and 24 V outputs' became 'stop design: 15 V and 24 V outputs, drawn for one supply per machine' | D-826 (3); stop design ES:84-85 |
