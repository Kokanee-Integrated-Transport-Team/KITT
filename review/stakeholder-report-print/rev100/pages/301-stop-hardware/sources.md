# 301 Stop Chain: Hardware, Power and Logic: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections = H-control-safety-software.corrections.md. ESD = review/emergency-stop-design-2026-12-25.md (coordination branch, proposed). LHD = review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md (proposed).

| Fact on the page | Source |
|---|---|
| Stop design is a draft of 25 December, second version, paper only, nothing approved, built or tested | ESD:3; fact sheet 1.2 row ESD |
| No safety rating claimed; safety relay and other parts not chosen | ESD:347; fact sheet 6.2 |
| Master buttons MS1, ES5, MS2, ES6, 2 NC each, latching, contacts forced open | ESD:20, 30-35; fact sheet 2.6 |
| RESET M; RESET needs press and release | ESD:69, 90; fact sheet 4.3 S3 |
| EST 2 NC, in the control enclosure (cupboard in source), RESET T | ESD:27; fact sheet 3.2 |
| SR-M, SR-T: compare two channels, 4 contacts used (c1 to c4), type not chosen | ESD:67-75, 90; fact sheet 2.6, 4.3 S1-S6 |
| SR-M contacts 3, 4 in SR-T channels; contacts 1, 2 to coils K-S | ESD:70-74; fact sheet 4.3 S4, S5 |
| SR-T contacts 1, 2 to coils K-T1, K-T2 | ESD:75-77 (3.2 block) |
| Loop supply 24 V 1 A, Class 2, floating, always on, 1 A fuse | ESD:65, 297; fact sheet 2.6, 3.1 |
| Status optos across K-S1a/K-S1b coils and across K-T1 coil, to hut 0 by W87 | ESD:140; LHD:211-212; fact sheet 4.2 H9, H10 |
| Hut 0 two stop inputs, pins not chosen | ESD:347; LHD:211-212; fact sheet 2.2 |
| Hut 0 board pin test, 67 of 68 pins pass | fact sheet 2.2 (INV:113-124) |
| Hut 0 to Pi by USB through an isolator | fact sheet 4.1 L2; ESD:140 (route "hut 0, two inputs, USB isolator") |
| Pi: indication only; opto passes light, cannot hold a stop closed; no message can reset | ESD:142; fact sheet 4.3 rule |
| Replacement Pi: order not recorded | fact sheet 2.1; N1 |
| No stop path through the Pi | fact sheet 4.3 rule (D-509); ESD:5 (line 5 of section 1) |
| 15 V supply 1, 2: kit supplies, 15 V 5 A, bought | fact sheet 2.8 (FIN F-1); 3.1 |
| Supplies float; only plus switched | ESD 3.2 last bullet; corrections MISSING (ESD:95-96) |
| K-V1, K-V2 across each 15 V supply, 12 V coil, 100 ohm 3 W resistor | ESD:93 (3.2 bullet); fact sheet 2.6 |
| K-T1, K-T2: Omron G7SA-3A1B, 24 V, force-guided; one pole per 15 V plus line in series; rest contacts in RESET T path; third poles spare | ESD:79-82, 91, 75; fact sheet 2.6 |
| EX-CSB1 command station and booster, bought; 15 V in by barrel into J201 | fact sheet 2.8, 3.1 |
| Booster linked to command station by RailSync | fact sheet 9.1 (D-440); corrections (2.8) |
| 3.40 A command station, 4.15 A booster | ESD:301; fact sheet 3.1 |
| Station outputs and programming track on command station; loop and wellness on booster: full-size Phase 1 proposed split | corrections 2.8 (ESD:50) |
| All track dead when K-T opens (both 15 V supplies cut) | ESD:50-52 |
| Six 24 V supplies, Class 2, floating | ESD:84, fact sheet 3.1 |
| Fuse 4 A machines, 1 A hatches | corrections 3.1 (LHD:288, 420, 441, 495) |
| K-S1a, K-S2a / K-S1b, K-S2b, G7SA-3A1B, two in series; group a fridge, track lift, hatch 1; b unloader, wall lift, hatch 2 | ESD:84-85, 91 |
| Machine terminal blocks with 100 uF 50 V and clamp below 38 V | ESD:87, 94 |
| Hatch magnet through ES3 or ES4; hatch 24 V 0.6 A | ESD:111; corrections (LHD:420 W30 row) |
| Station SRs: ES1 to SR track lift and SR fridge; ES2a + ES2b to SR unloader and SR wall lift; ES3, ES4 to SR1, SR2 | ESD:101-103, 111 |
| Station SR contact 1 J2 motor feed, contact 2 brake feed | ESD:105-106 |
| Station SR contact 2 opto to Rev H J6, J5, station bus; hatch SR contact 3 to hatch node, CAN | ESD:138-139 |
| K4a, K4b G7SA-3A3B; rail contacts on hatch output; third contact in SR-T | ESD:92, 111-114 |
| Wire W80 4 x 0.33 mm2 (22 AWG), 35 m (115 ft), 24 V 0.05 A | ESD section 6 table |
| W81 0.82 mm2 (18 AWG), 0.5 m, 0.34 A | ESD section 6 table |
| W82, W83 1.3 mm2 (16 AWG), 1 m, 3.40 A, 4.15 A | ESD section 6 table |
| W84 1.3 mm2 (16 AWG), 0.5 m, 24 V 3.0 A | ESD section 6 table; LHD W84 row |
| W17 16 AWG (1.3 mm2 is the conversion of 16 AWG) | corrections 3.1 |
| W17 length 4 to 8 m (13 to 26 ft) | ESD 3.2 bullet "100 uF and clamp" |
| W30 two 2-core 18 AWG, 12 m there and back, 24 V 0.6 A | corrections 3.1; LHD:420 |
| W85 4 x 0.33 mm2, W86a/b 2 x 0.33 mm2 each, 1 m, 0.05 A | ESD section 6 table |
| W87 3 x 0.20 mm2 (24 AWG), 1 m, 5 V 0.5 mA | ESD section 6 table |
| Lengths are estimates | ESD section 6 ("Lengths (E)") |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Pi box: replacement ordered (host statement of 27 December), status BOUGHT | task brief, host decision of 27 December |
| Foot: one 24 V main supply with buck converters in place of separate 12 V supplies; ratings and models not known; machine feeds and K-S on it not drawn | host marks sample pages 184, 187 |

## Fable check of 27 December

| Change | Source |
|---|---|
| Hatch 24 V load and fuse: "not known" (0.6 A and the 1 A fuse were the hand-pulled hatch, "Motor: none"; hatches motorized from the start; PR 290 feeds a stepper up to 1.2 A through J2 of a Rev H); W30 conductor kept, marked as sized for the hand-pulled hatch | decisions.md D-795; facts/A-track-power.corrections.md lines 17-20 (overrides the H correction 3.1); study/lift-design/lift-and-hatch-design.md:716-726; PR 290 docs/wall-hatches.md |
| Foot: currents and lengths are estimates of the stop design; 3.40 A and 4.15 A are test-oval sums that need the KITT trip settings 3000 mA and 2000 mA (not flashed) | ESD:297-305; review/drafts/test-oval-2026-12-24/test-oval-system.md:300-307 |
| "no part chosen" replaced: relay type Omron G7SA proposed, other parts not chosen | ESD:91-92, 347 |
| Link labels W80, W86a (RESET M to SR-M) and W85, W86b (RESET T to SR-T); table rows W85 and W86a, b split; W84 and W17 joined in one row (same values) | ESD:309-314 |
| RailSync line drawn from command station to booster | ESD:50; fact sheet H corrections 2.8 |
| "track lift" renamed "loading lift" | draft/STYLE.md rule 17 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| 'Six 24 V supplies' box (taller, two lines added): 'Drawn for one supply per machine; to be revised for the 24 V main' | D-826 (3); fact sheet A H-69, H-70, H-71 |
| Foot: 'machines too: host intent, not designed; stop, fusing, 0 V separation being explored (coordinator)'. To fit three lines: dates dropped from the hatch and main notes (25 and 27 December, still in the rows above), 'not built' dropped ('paper only' stays), 'relay type' became 'relays', estimates sentence shortened | D-826 (3); D-795 (hatches motorized, 25 December); D-825 (24 V main, 27 December) |
