# Sources, page 901 Wall Hatch: Hardware, Power and Logic

Fact sheet rev100/facts/G-hatches-layout.md (G-nnn); corrections file (correction 3: hatch node pins, K4 rest contacts, opto tap behind K-S2) checked. Command stations: finances.md row F-1 (two EX-CSB1 ordered by the host) on the coordination branch.

| Element on the drawing | Fact | Source |
|---|---|---|
| 120 V circuit N17 (15 A), GFCI group G3 machines | hatch 24 V supply on G3 machine strip; N17 shared, breaker not read | G-192; G-193 |
| 24 V hatch supply n | GST90A24-P1M candidate, 24 V 90 W; floating; 1 A now, 3 A with motor; one per hatch; not chosen (PROPOSED) | G-051; G-193 |
| 1 A fuse, W84 16 AWG 1.3 mm2 0.5 m | 1 A fuse at the supply; W84 supply to K-S 16 AWG 1.3 mm2 0.5 m | G-193 |
| K-S1, K-S2 contacts | G7SA-3A1B 24 V, PROPOSED; contacts in series; coils from SR-M | G-061; G-193; G-060 |
| W30 | two 2-core 18 AWG (0.82 mm2 AWG table), 12 m there and back, sleeve L | G-193 |
| ES3 or ES4 | latching, 2 NC; candidate set XB5AS8442 (1 NC) + ZBE102 (second NC) + XALK01H7 box; one pole in plus, one in minus; not chosen | G-047; G-193; PR #290 docs/wall-hatches/materials-and-prices.md b3e1cd34 L40 (Fable check, 27 December: XB5AS8442 alone has 1 NC) |
| Hatch 24 V behind the stop | feeds SR, magnet path, K4 coils (hatch 1) | G-194; G-195; G-196; section 9.1 |
| OPEN-A, OPEN-B (2 contacts each), CLOSED (1 contact at hard stop), D2F-01L candidate, DESIGNED | | G-038; G-024 |
| W31 4-core 22 AWG contact 1 to SR channels 1, 2 | | G-205; G-206 |
| W35 24 AWG contact 2 and CLOSED to D30, D31, D28 | W35 6-core 24 AWG | G-207 |
| RESET 1 or 2, 1 NO, XB5AA31 candidate; W36 22 AWG to SR start | | G-048; G-208 |
| SR1 or SR2 | 2 channels, cross-fault detection, monitored manual reset; candidate G9SA-501; not chosen | G-046; G-018 |
| W32 SR contact 3 to D4 | W32 5-core 24 AWG | G-212 |
| Stop optos 1, 2, 3, FOD817D300 candidate, 15 V zeners (1N4744A) | optos 1, 2 on the stop poles, opto 3 supply present, to D23, D24, D22; tap behind K-S2 | G-053; G-054; G-213; corrections (lift-and-hatch-design.md:301) |
| OPEN button NC, XB5AA42 | | G-049; G-194 |
| K-MAG G2R-2 DC5 (and K-KA) on the hatch node | PROPOSED | G-045; G-215 |
| W34 to magnet | 2-core 20 AWG | G-194 |
| Holding magnet 24 V, 0.25 A or less, diode across; no model | | G-037; G-194 |
| Magnet opto to D5 | | G-214 |
| D6 drives K-MAG coil via K-KA | | G-215; G-194 |
| SR1-1, SR2-1 in series to K4a; SR1-2, SR2-2 to K4b; from hatch 1's 24 V; W33 20 AWG | | G-196; G-209 |
| K4a, K4b G7SA-3A3B DC24, 20.8 mA each, PROPOSED | | G-057; G-196 |
| Motor feed: fuse, wire, motor card not designed | | G-197; G-043; G-306 |
| J2 feed, J3 motor | | G-042; G-197 |
| Rev H, one per stepper, 10 on order (lift designer's word), BOUGHT | | G-041 |
| NEMA 17, no model named, 1.2 A or less (A), DESIGNED (A); printed "1.2 A or less, assumed" (a limit, not a rating) | | G-032; G-197; PR #290 docs/wall-hatches.md L235 to L236 ("current at or under 1.2 A (A)") |
| Belt or cord, 20 N slip; spring 10 N revision 9 only | | G-033; G-034; G-035; section 9.1 |
| 2 light curtains Type 4, YBB-14K4-0250-G012 candidate, Dold LG5925 controller | | G-028; G-030 |
| Contact edge unit, jamb, 150 to 200 mm, part not known | | G-027 |
| Close timer 6.6 s (hatch 1), 10.4 s (hatch 2), latches, circuit not designed | | G-040 |
| Safety outputs open the motor feed, latched until a reset (W1, W4); enable 1.5 s after K4a, K4b, SR-T at rest (W3) | | G-197; G-224; G-225 |
| Hatch node 17 or 18, Arduino Mega 2560 Rev3 A000067, PROPOSED, K-MAG and K-KA on it | | G-044; G-045; G-218 |
| 12 V supply GST40A12-P1J, both nodes, group G1; type decided, no order (shown "designed, type") | | G-059; G-199 |
| 2 A fuse; W7 18 AWG (0.82 mm2) | | G-199 |
| 2 light beams 38 kHz, TSOP38238 + TSAL6200 candidate, W12 to D10, D25, D26, D34, D35 | | G-052; G-217 |
| Lamp "may close" (source name "you may close"), node 5 V, 220 ohm, 15 mA, D8, W65; part not known | | G-050; G-204; G-216 |
| CAN W9 Cat5e, sleeve D, 25 m chain, status to R.O.N.A.L.D. | | G-219 |
| DCC address 117 / 118, HOLD or must open / RELEASE or may close | | G-220 |
| Command station and booster: 2 EX-CSB1, BOUGHT; 15 V DCC; trip 2.0 or 3.0 A not settled | two EX-CSB1 ordered by the host | finances.md F-1; G-200; G-310 |
| W1 16 AWG; K4a contacts 1, 2 and K4b contacts 1, 2 in both rails; W2 14 AWG (2.08 mm2 AWG table), 10 m, sleeve T | | G-200; G-210 |
| Taps: tap 1 ahead of K4a to D3 (W4 22 AWG, 2 x 510 ohm, 32 mA fuse); tap 2 behind K4b to A12 (W5) | | G-202 |
| K4a, K4b contacts 3 open SR-T: command station and booster off | | G-211; G-201 |
| Nothing built | | G-006 |
| Hatch 1 and hatch 2 same parts | | section 2.2 heading |
| Curtain and contact edge controller supply and wiring not designed | | G-198; G-307 |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| "24 V main supply, one for the layout; rating and model not known yet; host decision" replaces the per-hatch candidate GST90A24-P1M | host decision of 27 December (host marks p184 "24v MAIN ???? BUCK CONVERTOR", p187 "24V MAIN AND BUCK CONVERTOR"), as given in the chapter task |
| "12 V buck converter from the 24 V main, both nodes; rating not known" replaces GST40A12-P1J | same host decision; G-059 (the replaced supply) |
| 120 V label: GFCI group G3 dropped (groups were per supply in the coordinator's design and are not set for one main) | G-192 (groups G1 to G4 tied to separate supplies) |
| 1 A fuse kept as the hatch branch fuse; floating branch not set | G-193 (1 A fuse, floating supply); G-213 (stop optos prove both poles); coordinator to settle (G-306, G-307 role) |
| Drive text: design closes through a 20 N slip clutch, 10 N spring opens; lift designer belt both ways, slips at 20 N, no spring (open) | G-033; G-035; G-015; G-034; G-271 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added.

| Change | Source |
|---|---|
| Foot: '24 V main and buck converter (host decision of 27 December) replace the per-hatch 24 V and the 12 V node supplies' corrected: the 27 December decision named only the 12 V supplies; the per-hatch 24 V from the main is host intent, not designed; stop, fusing and 0 V separation (hatch branch floating, as the two-pole stop assumes) being explored (coordinator) | D-825 (1); D-826 (3) |
| Foot: 'K-S1, K-S2, 1 A branch fuse: drawn for one supply per machine; to be revised for the 24 V main.' (the left column shows the main through the 1 A fuse and K-S1, K-S2) | D-826 (3); fact sheet A H-70, H-71, H-72 |
| Foot shortened to fit: 'hatch design rev. 10 (27 December)'; 'lift and hatch, stop designs of 25 December (proposed)'; 'expense record' (was 'project expense record (command stations)') | layout |
| 24 V main supply box: status line 'host decision' replaced by 'hatch feed: host intent' (new status key 'intent', same colour as 'decided'); the box is drawn feeding the 1 A hatch branch fuse and K-S1, K-S2, and the 27 December decision named only the 12 V supplies. The 12 V buck converter box keeps 'host decision'. No geometry change (Fable check of p24) | D-825 (1); D-826 (3) |
