# Sources: 204-power-24v (24 V Supplies to the Beer-Handling Equipment)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. LH = coordination:review/stakeholder-report-print/study/lift-design/lift-and-hatch-design.md; ES = .../study/stop-design/emergency-stop-design.md.

| Fact on the page | Source |
|---|---|
| One 24 V supply per machine (fridge, track lift, unloader, wall lift) and per hatch; Class 2, floating; model not chosen; PROPOSED | H-69, H-70; LH:495, 714-726; ES:84-85; N-18 |
| Groups: a = fridge, track lift, hatch 1 (K-S1a, K-S2a); b = unloader, wall lift, hatch 2 (K-S1b, K-S2b) | ES:84-85 (3.2 block); LH:495 |
| 4 A fuse at each machine supply, ahead of K-S1 | H-71; LH:360 (W17); ES:84 |
| K-S relays Omron G7SA-3A1B, 24 V coil, force-guided; PROPOSED | H-72; ES:91 |
| W17: 1.31 mm2 (16 AWG) pair, 4 to 8 m | P-44; LH:360 |
| TB with 100 uF 50 V aluminium and a clamp below 38 V; neither chosen | H-73; ES:87, 94 |
| Loads (E): fridge 2.0 A, track lift 3.0 A, unloader 1.6 A, wall lift 2.2 A; loss in 8 m of 16 AWG 1.4 to 2.6 % | P-52; LH:716-724 |
| Rev H board at fridge, track lift, wall lift (J1) | H-74; fact sheet 9.4 diagram (from ES and LH) |
| Unloader board: not Rev H in the fact sheet; second Rev H at the unloader only proposed; BDT-1 open WIP (shown as "board open") | fact sheet 9.4 ("J1[board]"); corrections (D-746); P282 |
| Unloader with no 24 V: plates spring open; wall lift: brake grips | P-46, P-47; ES:84-85; fact sheet 9.4 |
| Fridge and track lift state with no 24 V: not stated in any source read (left "not stated: lift designer") | none |
| W30: two 2-core 0.82 mm2 (18 AWG), 12 m there and back (stop draft) | P-48; LH:420 |
| Hatch: stop draft had 1 A fuse, 0.6 A, hand-pulled hatch; host decided motors from the start; hatch supply and fuse for the motorized hatch not known | corrections (H-70/H-71/P-48/P-49 item); decisions.md D-795 (line 592); LH:716-726 |
| Hatch motor fed through J2 on a Rev H broken by the safety relay; NEMA 17 stepper at or under 1.2 A; spring opens the panel | corrections; PR 290 head b3e1cd3 docs/wall-hatches.md:12-17, 33, 203-206, 234-237 |
| Stop loop supply 24 V 1 A, Class 2, floating, always on, 1 A fuse | H-35, P-50; ES:65, 297 |
| MS1, ES5, MS2, ES6, 2 NC each, two channels into SR-M | H-34, L-23; ES:28-31, 67-68 |
| W80: 4 x 0.33 mm2 (22 AWG), 35 m; broken wire = stop | L-23; ES:309, 12 |
| SR-M contact 1 to coils K-S1a, K-S1b; contact 2 to K-S2a, K-S2b | fact sheet 9.4; ES 3.2 block (lines 66-71) |
| RESET M through the rest contacts of all four K-S; refused if one is welded | fact sheet 9.4; ES:69, 88 ("If a working contact welds, its rest contact cannot close: RESET is refused"); F-18 |
| Opto across K-S1 coils to hut 0, indication only; lit = run, dark = stop | L-26; ES:140-142 |
| Station stop: safety relay opens J2; 5 V buck fed ahead of J2 so logic stays on | P-51, H-75; P160:20; LH:247 |
| Rev H input: J1 screw terminal; F1 3 A slow-blow SMD (Littelfuse 0452003.MRL); D1 reverse-polarity diode; C1 470 uF 35 V; DESIGNED (open PR); 10-board order approved | H-74; P160:7, 11, 19, 67; D-530; D-551 |
| J2 "MOTOR SW": 2-pin JST-XH in series with the motor supply after F1 and D1 | H-75; P160:20 |
| RESET M closes live 24 V onto 4 to 8 m of W17 with J2 open; swing toward twice the supply past the 38 V regulator limit; damping for that | P-57; ES:94 |
| Host: 24 V along the track, one fused pair and its own supply per machine, explore in the report | H-77; decisions.md D-724 (line 521) |
| m to ft conversions; 16 AWG = 1.31 mm2; 18 AWG = 0.82; 22 AWG = 0.33 | standard conversion |

Not sourced, left as not known: 24 V supply models and leakage (lift designer, hatch designer); hatch supply rating and fuse for the motorized hatch (hatch designer); fridge and track lift state with no 24 V (lift designer); unloader board type (lift designer); route of the 24 V cables (host, coordinator).
