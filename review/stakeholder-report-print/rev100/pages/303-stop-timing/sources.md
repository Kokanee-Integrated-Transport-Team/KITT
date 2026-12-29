# 303 Stop Chain: What Each Stop Removes, and How Fast: sources

ESD = review/emergency-stop-design-2026-12-25.md (coordination branch), proposed, paper only.

| Fact on the page | Source |
|---|---|
| Matrix rows and cells: master MS1, ES5, MS2, ES6: all track, all machines, both hatches open; Pi, huts, nodes stay on | ESD section 2 table (MS1 row: "Stays energized: RONALD, huts, zone nodes ..."); fact sheet 3.2 |
| EST: command station and booster, all track; machines, hatches, huts, R.O.N.A.L.D. stay | ESD section 2 table EST row |
| ES3, ES4: hatch magnet (panel springs open) and all track; A and B machines and huts stay | ESD section 2 table ES3, ES4 row |
| ES1: both motors, brakes grip, rails at A; other track, B, hatches, huts stay | ESD section 2 table ES1 row |
| ES2a, ES2b: unloader (spring opens it), wall lift, rails at B | ESD section 2 table ES2 row |
| On-screen stop: trains by command; not an emergency stop; needs a working computer | ESD section 2 table last row and bullet |
| Station stops remove the brake feed (contact 2) | ESD 3.3 (SR contact 2 brake feed); fact sheet 4.3 S8 |
| Step times and totals, all rows of the time table | ESD 3.4 table; corrections MISSING (ESD:119-132) |
| Totals "as stated": the totals are those printed in the design; steps in ms | ESD 3.4 |
| Bar drawing: station SR 20 + capacitor 10 to 50; master SR-M 20 + K-S 10 + brake 50; master all track SR-M 20 + SR-T 20 + K-T 10 + capacitors up to 100 | ESD 3.4 table (drawn to scale from these step values) |
| 60 scale mph = 0.31 m/s; 0.25 s is 78 mm (3 in), plus run-on not measured | ESD 3.4 last line; corrections MISSING |
| K4 rail contacts cut the output that feeds the hatches first; third K4 contact in each SR-T channel cuts the rest | ESD 3.1 bullet "A hatch stop or a shut hatch does the same through K4" |
| A shut hatch acts as ES3 on the track; all track off until hatch open, RESET 1 or 2, RESET T | ESD section 2 last bullet |
| Stays energized after a master stop: RONALD, huts, zone nodes, stop circuit, 15 V and 24 V supplies up to K-T and K-S (inside the enclosure), fridge 120 V | ESD section 2 table MS1 row; section 9 "Found while correcting" |
| Any master button opens the hatches and ends privacy in the room | ESD section 2 bullet |
| Bench test ST3: each button; each of the three track outputs and the programming track by itself | ESD section 7 ST3 row |
| Phase 1: three track outputs on two boards (proposed) | ESD:50 (3.1); corrections 2.8 |

## Fable check of 27 December

| Change | Source |
|---|---|
| Hatch cells "both open", "that one opens" replaced by "magnets off", "its magnet off"; bullet: a hatch opens by spring only if the spring is kept; hatch drive (spring or none) not decided, owners decide | decisions.md D-795 ("Still open: opening without power"); PR 290 head b3e1cd3 docs/wall-hatches.md:38, 42, 118-123 |
| "inside the enclosure" replaced by "at the stop relays (place not known, host decides)" | ESD:27-28; decisions.md D-746, D-825 (9); fact sheet H 2.5, 7 C20 |
| Bar drawing: K-S and K-T labels set above their 10 ms boxes; "under 0.1 s" moved clear of the 100 ms line; bar pitch 36 px | layout only (same values, ESD 3.4) |
| Column name "loading lift" kept; pages 300 to 302 now use the same name | draft/STYLE.md rule 17 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added. Applied from a Fable check of job p24 (stop section read as current where the power section says to be revised; 202, 204, 301, 701, 710, 901 already marked).

| Change | Source |
|---|---|
| 'Stays energized after a master stop' bullet: ', drawn for one supply per machine' added after 'the 15 V and 24 V supplies up to K-T and K-S at the stop relays (place not known, host decides)' | D-826 (3); stop design ES:84-85 |
