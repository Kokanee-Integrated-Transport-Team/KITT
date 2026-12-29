# Sources: 202-power-distribution (Power Distribution From the Wall)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md. LH, ES, FS as keyed in the fact sheet section 1.2.

| Fact on the page | Source |
|---|---|
| Wall duplex 15 A, existing; half 1 to always-on bar, half 2 to the stop | P-01; OV:273-286 (mains tree) |
| Always-on bar 8 outlets, 15 A, own breaker; PROPOSED (TO BUY) | H-20; OV:143 (item 5) |
| Bar loads: Pi supply, display, hut 0 supply, PSU-A, PSU-B, bench PC, two free outlets | OV:276-282 (mains tree) |
| None of the bar loads cut by the stop | P-20; OV:294 |
| TRACK POWER STOP 120 V 9 A, latching, part not confirmed, PROPOSED | H-18, H-27; OV:141; D-441 |
| Two-outlet tap 15 A, PROPOSED | H-19; OV:142 |
| Supply 1 and 2, 15 V 5 A, BOUGHT; 75 W each | H-15, H-16; D-687; OV:292 (2 x 75 W in the mains load sum) |
| Stop load 150 W, 1.25 A of 9 A | P-17; OV:292 |
| No power bar fed from another bar | OV:290 ("No power bar is fed from another power bar") |
| Receptacle on circuit N17, shared, breaker not read | P-30; FS:392-394; LH:734 |
| GFCI groups G1 electronics (Pi, hut 0, stop loop, 4 x 12 V, alarm charger), G2 track (2 x 15 V), G3 machines (6 x 24 V), G4 tools; devices not chosen; PROPOSED | P-56, H-22; LH:736-742 |
| G2: 15 V supplies then K-T1, K-T2 then boards | P-31, P-32; ES:79-82 |
| G3: 24 V supplies then K-S1, K-S2 | P-44 to P-49; ES:84-85 |
| Stop loop 24 V 1 A | H-35, P-50; ES:65 |
| Fridge on its own circuit and GFCI, not cut by any KITT stop | P-56; LH:742 |
| GFCI grouping open: one device (older draft), two or three (check), four (lift and hatch design) | C-17; FS:465; FC:49 (lead); LH:736-742; corrections (D-746: two or three GFCI groups) |
| Supply 1 protection: own limit, behaviour not known; reverse-polarity FET; firmware trip | P-02; OV:300 |
| Supply 1 loads: CS-MAIN 3.00 A trip, PROG 0.25 A, logic 0.15 A (E); 3.40 A, 68 % | P-15; OV:300 |
| Supply 2 loads: A1 2.00, A2 2.00, logic 0.15 A; 4.15 A, 83 % | P-15; OV:301 |
| PSU-A, PSU-B: MEAN WELL GST40A12, 12 V 3.34 A; 2 A fast fuse per node; 0.82 mm2 (18 AWG) up to 3 m; two nodes each; DESIGNED (one approved, second decided, purchase not recorded) | P-11, P-12; OV:217 (item 50), 302; D-633 |
| PSU worst 2 x 16.1 = 32.2 W of 40 W (81 %) | OV:302 (budget column) |
| Pi supply 27 W, 5.1 V 5.0 A, fixed 1.2 m lead; approved unless the old supply passes its check (NOT KNOWN which) | P-13; OV:304; OV:166 (item 14) |
| Hut 0 supply 9 V 1 A regulated; Mega regulator; Mega and lamp 0.09 A (E); TO BUY (DESIGNED) | P-14; OV:305; OV:176 (item 24) |
| Mains test oval 264.5 W, 2.2 A before display and bench PC | P-17; OV:292 |
| As shipped 5000 mA per output; booster could ask 10.15 A, command station 5.40 A; no feeder plugged in until KITT builds flashed; KITT builds 3000 and 2000 mA | P-16; OV:307 |
| GFCI required for full layout only, not before test oval first power-on; none fitted | C-18; D-451; S-44 (SAF:62-63) |
| Full size: about 460 W out, 540 W in, 4.5 A by sums; about 940 W, 7.8 A by plates; under 12 A allowed on 15 A circuit | P-54; LH:734 |
| Older draft 1,135 W, 9.5 A | P-55; FS:430 |
| Where the stop cuts: oval 120 V side; FS mains contactors K-M; ES 15 V and 24 V outputs; none adopted | C-01; OV:283-294; FS:408-411; ES:42-50; D-761 |
| 12 V node supplies stay on after every stop | P-43; FS:426 |
| Wire size conversion 18 AWG = 0.82 mm2; 3 m = 10 ft; 1.2 m = 3.9 ft | standard conversion |

Not sourced, left as not known: breaker size of the wall circuits; whether the old Pi supply passes its check; display and bench PC ratings; GFCI device models.

## Revision of 27 December (host marks on the 219-page sample)

| Change on the page | Source |
|---|---|
| G1 no longer lists "4 x 12 V"; G3 = one 24 V main supply: bucks to 12 V huts; machines too: reading, to confirm (no source says the main replaces the six per-machine 24 V supplies; not known: host) | host marks p184, p187 (one 24 V main with buck converters in place of separate 12 V supplies); D-825 (1); A P-56 (groups G1 to G4) |
| Mains sums 4.5 A and 7.8 A were for six 24 V and four 12 V supplies; to be recalculated; 24 V main rating not known | A P-54 (LH:734), P-56; host marks p184, p187 |
| Hut supplies stay on after every stop so huts report dead track | A P-43 (FS:426) |
| Oval PSU-A, PSU-B: whether it changes to the 24 V main is to be confirmed | no source states it either way |
| Table heading: load against rating, what a stop removes | host mark p50 |

## Revision after the Fable check (27 December)

| Change | Source |
|---|---|
| Mains, test oval: "against the 15 A outlet rating; breaker size not read" (was "circuit 15 A") | test-oval-system.md section 4.1 (line 292, "against 15 A"); A P-01 (wall duplex outlet 15 A; building breaker size not read) |
| G3: machines from the 24 V main marked as a reading, to confirm (same point as the 204 finding) | host-marks-219.md line 115; D-825 (1) |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| G3 24 V main: 'machines too: reading, to confirm' replaced by 'machines too: host intent, not designed; coordinator explores' (two label lines; role for the exploring named (Fable check of p24); the check's wording 'being explored (coordinator)' ran past the page edge, so shortened) | D-826 (3) |
| 'Where the stop cuts' bullet: stop design cut at the 15 V and 24 V supply outputs marked 'drawn for one supply per machine, to be revised for the 24 V main' | D-826 (3); ES:84-85; fact sheet A H-69, H-72 |
| Foot sources: 'host decisions to 27 December' became 'host, to 28 December' | D-826 |
