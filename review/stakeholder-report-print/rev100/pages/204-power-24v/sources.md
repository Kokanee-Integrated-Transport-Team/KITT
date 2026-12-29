# Sources: 204-power-24v (24 V Main Supply to the Beer-Handling Equipment and Huts)

Rewritten 27 December for the host marks p184 ("24v MAIN ???? BUCK CONVERTOR" on "1 power supply, 12 V") and p187 ("24V MAIN AND BUCK CONVERTOR" on the 12 V hut supply and 24 V supply rows): one 24 V main supply with buck converters in place of separate 12 V supplies; ratings and models not known.

Fact sheet = rev100/facts/A-track-power.md (+ corrections). ES = study/stop-design/emergency-stop-design.md; LH = study/lift-design/lift-and-hatch-design.md (both proposed, 25 December).

| Fact on the page | Source |
|---|---|
| One 24 V main supply; buck converters 24 V to 12 V replace separate 12 V supplies; rating and model not known | host marks p184, p187 |
| Buck place (per hut or central): not set | no source |
| Receptacle on circuit N17, breaker not read; GFCI grouping open | A P-30, C-17, N-17 |
| Huts not cut by any stop, so they report dead track | A P-43 (FS:426), P-20 |
| Huts dark: blocks read occupied, no train sent | OV 1.2 item 3 (a silent node makes its blocks occupied); D-567 JQ-5 |
| One fused branch per machine through K-S1 and K-S2; groups a (fridge, track lift, hatch 1) and b (unloader, wall lift, hatch 2) | A P-44 to P-49 (ES:84-85; LH:360), H-72. Drawn as branches of the one main: that the main replaces the six per-machine 24 V supplies is a reading of the host marks, to confirm (no source says it; D-825 (1) and marks p184, p187 name only the 12 V supplies). Marked on the page 'reading, to confirm', not known: host |
| K-S: Omron G7SA-3A1B, 24 V coil, force-guided | A H-72 (ES:91) |
| Machine branches W17: 1.31 mm2 (16 AWG) pair, 4 to 8 m | A P-44 to P-47 (LH:360) |
| Hatch branches: cable not known (hatch designer). W30 (two 2-core 0.82 mm2 (18 AWG), 12 m, 1 A fuse) was for the hand-pulled hatch, dropped by D-795 | A P-48, P-49 (LH:420); A corrections (hatch 24 V load and fuse not known) |
| TB: 100 uF 50 V and clamp below 38 V; RESET M swing toward twice the supply past the 38 V limit | A H-73, P-57 (ES:87, 94) |
| Loads (E): fridge 2.0 A, track lift 3.0 A, unloader 1.6 A, wall lift 2.2 A; sum 8.8 A | A P-52 (LH:716-724) |
| Hatch: motorized, stepper up to 1.2 A (A: assumed in the source) through Rev H J2; 24 V load and fuse not known | corrections (D-795); PR 290 head b3e1cd34 docs/wall-hatches.md:235-236 ('current at or under 1.2 A (A)') |
| With no 24 V: unloader plates spring open; wall lift brake grips | A P-46, P-47 |
| Hatch with no 24 V: spring opens the panel (design as written); drive with no spring proposed 27 December (riley316, revision 10): type B stays where it was, free to be pushed; type A tends to fall shut; owners decide | PR 290 head b3e1cd34 docs/wall-hatches.md:42, 48 ('no spring'), 75-80, 112-123 (2A.4) |
| Fridge and track lift with no 24 V: motor stops; power-off brake holds the barrel / the cart; brake 24 V to release, 0.5 Nm or more, 0.5 A or less, not chosen (also at the wall lift) | Rev H J2 motor feed opened (A P-51); LH:16 ('Without power both lifts and the fridge barrel are held by a brake'), LH:80 (parts table), LH:598; decisions.md D-540, D-754 (passive safe state, SAFETY) |
| Stop loop supply 24 V 1 A floating, always on; MS1, ES5, MS2, ES6, 2 NC, 2 channels; SR-M; broken wire = stop | A H-34, H-35, L-23, P-50 |
| RESET M through rest contacts of all four K-S; refused if one welded | A F-18 (ES:274); old page 204 |
| Class 2: about 100 W limit; the stop design had one supply per machine so a fault stops one machine | review/drafts/host-questions-2026-12-25/signal-parts/power24_part.html (track-electrics.md section 3); A H-69 |
| One main above 100 W is not Class 2; each branch then depends on its fuse | follows from the 100 W limit above; fuse ratings not set |
| Track supplies (two 15 V 5 A) apart from the 24 V | A H-15, H-16 |
| Not known: main model; buck model and place; fuse ratings; stop loop supply from the main or not; whether the oval changes from PSU-A, PSU-B | no source settles these |

## Revision after the Fable check (27 December)

| Change | Source |
|---|---|
| Fridge, track lift: power-off brake holds (brake not chosen); wall lift marked (1) too | LH:16, 80, 598; D-540; D-754 |
| Hatches: spring as written, no-spring drive proposed, not decided, not known: owners; 1.2 A marked (A); hatch boxes grey (proposal) | PR 290 docs/wall-hatches.md:42, 48, 75-80, 112-123, 235-236 |
| Branch cable: W17 for the machines only; hatch cable not known: hatch designer | A P-44 to P-49; corrections |
| Main box and first bullet: host decision limited to the 12 V supplies; machines from the main is a reading, to confirm | host-marks-219.md line 115 (p184, p187); D-825 (1); track-electrics.md:139 (one supply per machine recommended) |
| Coil line ends at the K-S contact column, caption moved left | drawing fix |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| Lead added: 'The host intends the 24 V main to feed the machines too, in place of their own 24 V supplies; not designed, being explored (coordinator).' | D-826 (3) |
| Main box: 'reading, to confirm' under 'feeds the machines too:' replaced by 'intended; not designed' | D-826 (3) |
| Red note over the branches: 'K-S and fuses: drawn for one supply per machine; to be revised for the 24 V main' | D-826 (3); stop design ES:84-85; lift and hatch design LH:360, 495 |
| Left column, first bullet rewritten: intended by the host, not designed; the existing designs assume one Class 2 (about 100 W) supply per machine, with a floating 0 V, cut by the master stop, so a fault stops one machine; one main above 100 W is not Class 2 and each branch depends on a fuse sized to its cable; being explored (coordinator): the stop, branch fuses, 0 V separation. No new numbers: 100 W Class 2 limit already cited on this page | D-826 (3); fact sheet A H-69 ('one per machine, Class 2, floating'), H-71 (fuse at each supply ahead of K-S1), H-72 (K-S1a to K-S2b at the 24 V outputs), P-44 to P-47 ('own 24 V supply', cut by K-S1, K-S2); power24_part.html (Class 2, about 100 W) |
| Bullet text tightened to fit ('power-limited' dropped from the Class 2 note); bullet order unchanged | layout |
| Foot: 'Whether the same main replaces the six per-machine 24 V supplies: reading, to confirm (host)' replaced by 'Host, 28 December: the main is intended to replace the six per-machine 24 V supplies; not designed'; 'drawn on the one-supply reading' became 'drawn for one supply per machine' | D-826 (3) |
