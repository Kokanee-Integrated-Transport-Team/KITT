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
| One fused branch per machine through K-S1 and K-S2; groups a (fridge, track lift, hatch 1) and b (unloader, wall lift, hatch 2) | A P-44 to P-49 (ES:84-85; LH:360), H-72; brought forward from six supplies to branches of one main (coordinator, PROPOSED) |
| K-S: Omron G7SA-3A1B, 24 V coil, force-guided | A H-72 (ES:91) |
| W17: 1.31 mm2 (16 AWG) pair, 4 to 8 m | A P-44 (LH:360) |
| TB: 100 uF 50 V and clamp below 38 V; RESET M swing toward twice the supply past the 38 V limit | A H-73, P-57 (ES:87, 94) |
| Loads (E): fridge 2.0 A, track lift 3.0 A, unloader 1.6 A, wall lift 2.2 A; sum 8.8 A | A P-52 (LH:716-724) |
| Hatch: motorized, stepper up to 1.2 A through Rev H J2; 24 V load and fuse not known | corrections (D-795; PR 290 docs/wall-hatches.md) |
| With no 24 V: unloader plates spring open; wall lift brake grips; hatch spring opens the panel | A P-46, P-47; corrections (PR 290: spring opens the panel) |
| Fridge and track lift with no 24 V: "motor stops" | Rev H J2 motor feed opened (A P-51); no holding device stated for these two |
| Stop loop supply 24 V 1 A floating, always on; MS1, ES5, MS2, ES6, 2 NC, 2 channels; SR-M; broken wire = stop | A H-34, H-35, L-23, P-50 |
| RESET M through rest contacts of all four K-S; refused if one welded | A F-18 (ES:274); old page 204 |
| Class 2: about 100 W limit; the stop design had one supply per machine so a fault stops one machine | review/drafts/host-questions-2026-12-25/signal-parts/power24_part.html (track-electrics.md section 3); A H-69 |
| One main above 100 W is not Class 2; each branch then depends on its fuse | follows from the 100 W limit above; fuse ratings not set |
| Track supplies (two 15 V 5 A) apart from the 24 V | A H-15, H-16 |
| Not known: main model; buck model and place; fuse ratings; stop loop supply from the main or not; whether the oval changes from PSU-A, PSU-B | no source settles these |
