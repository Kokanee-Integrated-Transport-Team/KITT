# 983-not-known: sources

Fact sheets: `rev100/facts/<X>.md` (section 8 rows); corrections: `rev100/facts/<X>.corrections.md`.
Role mapping: "hut designer (Ron)" and "stop designer" = coordinator (C F277; E N9 "done on paper by the coordinator"); "hatch designer (riley316)" for door, motor and mechanics = lift designer (G G-012, D-536); "track supports designer" = hatch designer (PR 289 and PR 290 have the same author; host-preferences "Respect scopes"); "detection designer" = not assigned to a person in any sheet.

| Row | Source |
|---|---|
| **Host** 15 V supplies maker, mark, earthing, short behaviour; booster identity, firmware | A N-01, N-02; H N9 |
| Isolator arrival; replacement main computer and supply order | A N-25; H N1 |
| Breaker of N17 and what it feeds | A N-17 |
| BD20 count: 4 by invoice, 3 more decided, purchase not recorded | D N05, C02 |
| Models of parts in hand: IR beam sensors $55.17, servo controller, 5 mm LEDs | D N26; B TN-29; C F272, F273 |
| Peco model per oval turnout; frog polarity, metered unpowered | B TN-08, TN-09 |
| Can size; loaded car height 80 or 137 mm; car length 225 or 200 mm; tallest locomotive | E N30, E 2.4 row "Can" (D-644); D N22; G G-299 |
| Rail height (planning about 2.30 m), ceiling, studs, services at B; before the C-beam is cut | F N16, N17; F corrections (D-523, site measurement before the C-beam is cut) |
| Order station place at B, cable route (5 m); stop pod place | F N24, N20 |
| **Lift designer** loading lift motor type, current; height and travel | E N1, N2 |
| Brake part, ratings, mounting, output | E N3; F N9 |
| 24 V supply model and rating of each machine; load current of each machine | E N4; A N-18 |
| Host: whether the machines are fed from the 24 V main or each from its own 24 V supply | decisions.md D-825 (1) names only the 12 V supplies; A P-44 to P-49 (own 24 V supply per machine) |
| Title 'Unknown Items and Responsible Roles' (noun title) | rev100/host-marks-219.md p3, p13 "NO QUESTIONS" |
| Rev H programs: loading lift (heartbeat, latch, no motion at power-up), both boards at B | E N5; F N4 |
| Rev H production start, delivery; socket legs against 0.8 mm holes | E N7, N8; E corrections (U2 socket holes) |
| Switch types; two switches per Rev H input | E N11, N12 |
| Car-in-position and can-on-car sensors at B; 11 and 7 signals against 5 inputs | F N6, N7; D N23 |
| Spring for the plates; catch under the transfer; hand sensor at the wall lift | F N8, N12, N13 |
| Allowed stop error; beams at 10 mm see coupler heads | D N19, N18 |
| Fridge cooling unit, refrigerant, mains, barrel hold, stalled-can sensor, relay box | E N18, N19, N20, N22 |
| Hatch door type, motor, belt, tensioner, magnet; how the panel passes the rails | G G-293, G-294, G-296, G-301 |
| Order station serial adapter, 5 V supply, user tag type | F N22, N23, N27 |
| **Hatch designer** headroom at hatch 1 (191 or 291 mm) and hatch 2 | G G-297, G-281 |
| Studs, pipes, wires, ducts; track centres from walls and beams | G G-298 |
| Anchor 4 kN pull, 2 kN shear at 60 mm; strut ratings; seismic value (second engineer) | G G-316, G-318 |
| Pool table, lights, sprinklers under the 2a leg; access to beam 9 | G G-314, G-317 |
| **Coordinator** safety relay, buttons, loop supply, K-V relays, optos, damping | A N-07; H N10; G G-305 |
| Hatch motor card, close timer, motor wire and fuse; light curtain; supply of curtains and edges | G G-306, G-303, G-307, G-285 |
| Phase 1 track feed: output for the loop; where RailSync and taps leave | A N-09 |
| Hut parts: coil transistor, resettable fuses, diode, plugs, tap fuse, timer values; relay mounting | B TN-11, TN-12, TN-13; A N-16 |
| Hut fit; node ids 15 from four straps, about 20 needed | B TN-15, TN-23 |
| Full-size 12 V supplies, wire per hut, mains outlet | B TN-24; D N01 |
| Swap section at triangle and wye, output, frog feed | B TN-26; G G-315; A N-28 |
| Main computer programs: card taps, broker, CAN reader, station bus | H N20; F N21 |
| Station messages; TRAIN OK and plates-home loop; rail cut at B | F N5, N10, N11; D N24 |
| Run-on and creep speed per locomotive | D N20, N21; E N15 |
| Servo stall, travel time; switch force; Peco spring holds the blade | B TN-01 to TN-04 (hut designer = coordinator) |
| **Bench** BD20 hole size, supply current, release time | A N-15; D N02, N03, N04 |
| Tag read range, 30 mm zone, cross-reads, tag number length | D N10, N11, N13 |
| Locomotive currents; rail resistance; track voltage against supply voltage | A N-13, N-14, N-04 |

## Revision of 27 December after the host's marks

| Change | Source |
|---|---|
| Replacement main computer ordered; its supply not known | rev100/host-marks-219.md p13 |
| Geometry of the south and hatch 2 triangles; new line names (host) | rev100/host-marks-219.md cover, p17 |
| 24 V main and bucks: rating, model, place, fusing (coordinator); the earlier row "machine load currents set the 24 V main rating" removed, since machines on the 24 V main is not decided | rev100/host-marks-219.md p184, p187; E corrections (LH sums 3.0 A and 1.6 A, not checked) |

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Host row "Geometry of the south triangle and the hatch 2 triangle (sketch read, to be confirmed); new line names" split by role: Host row "New line names (the coordinator suggests names to the host)" (D-826 item (5): the host decides, the coordinator suggests); Coordinator row "Geometry of the south and hatch 2 triangles (places confirmed; drawing proposed, not measured)" (D-826 item (1): places confirmed, geometry is the coordinator's drawing).
- Host row "Whether the machines are fed from the 24 V main supply or each from its own 24 V supply" removed and replaced by the Coordinator row "24 V main for every machine (host's intent): stop, fusing, 0 V separation; being explored". Source: D-826 item (3): "that would be the intent. nned to explore this." Intended by the host, not designed.
- Lift designer row "24 V supply model and rating of each machine; load current of each machine" (needed for: supply purchase) changed to "Load current of each machine; 24 V supply model and rating of each, if kept (host intends the main)" (needed for: supply design). Source: D-826 item (3): the host intends the 24 V main to replace each machine's own 24 V supply; not designed. The load currents are needed either way; the per-machine supplies are needed only if they are kept, so nothing is to be bought for them yet (Fable check of 28 December).
- No KITT name row on this page; nothing to change for D-826 item (4).
- Foot sources: "host answers of 28 December" added. Source: D-826.


## Host answers of 28 December (D-827)

- Line names: the coordinator's suggestions were not accepted ('no. names pending'); the names of D-728 stay.
- Orders for a later time in 15-minute steps through KITT LINK: added to the scope (D-827 (2)); the open design questions are listed as coordinator items.
