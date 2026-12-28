# 504-signal-wiring: sources

| Fact on the page | Source |
|---|---|
| Masts drawn to scale from the CAD draft: base 2 mm, foot 16 wide x 22 x 15 mm, mast 4.0 mm OD 2.6 mm bore, visible 45 / 45 / 15 mm, head 8.6 mm wide | F022-F025; `turnout_signal_masts.scad` lines 16-30 opened (head_w 8.6, mast_od 4.0, mast_bore 2.6, expo_high 45, expo_low 15, foot 22 x 16 x 15, base_t 2, base_l 38) |
| Head 51.9 mm tall (two sets) | F018; head_h(2) computed here from the scad formula |
| Heights 113.9, 88.8, 58.8 mm | F029; recomputed here from scad echo formulas |
| 5 mm lights at 6.7 mm pitch | F012; scad pitch = led_rim_d 5.8 + 0.9 |
| A plate 8.6 x 8.6 mm on the main mast | F026 |
| Drawn at 439 Stop; colour order green top, red bottom | F032 (PROPOSED) |
| 7 conductors in the entry mast, 0.05 mm² (30 AWG): 1 common +5 V, 6 lamps | F034 |
| Resistor board 12.4 x 18.4 mm, 6 positions at 2.54 mm, 6 x 470 ohm | F027, F033 |
| Cable tie round the flat cable inside the foot cannot pass the slot, takes the pull | F036 (MASTS:7-8, opened) |
| Base 16 x 38 mm, M3 screw holes | F025 |
| Slot 2 x 14 mm; shelf hole 14 mm (9/16 in); flat cable 10 x 0.08 mm² (28 AWG), 1.27 mm pitch | F025, F035 |
| Conductor order entry 1 to 10: +5 V, green main, +5 V, green siding, +5 V, yellow siding, yellow main, +5 V, red main, red siding | F152 (WIRE:40, opened) |
| Main and siding order: +5 V, green, +5 V, yellow, red | F153 (WIRE:42, opened) |
| Each green between two +5 V conductors; subject to testing | F154 (WIRE:43, opened) |
| Lamp circuit: lamp +5 V after K-KA, +5 V conductor, LED anode common, cathode, 470 ohm in foot, own conductor, terminal board, ribbon, TBD62083APG output (on = 0 V), pin 9 GND, hut 0 V | F088 |
| Lamp conductor open: light dark, signal shows less than ordered | F226 |
| No lamp current measured (not sensed) | F231 |
| One +5 V conductor open: others still feed the mast | F227 |
| Green bridged to +5 V: stays dark | F229 |
| +5 V bridged to 0 V: lamp fuse trips, all signals and block lights P and 2 to 4 dark = 439 | F230 |
| Lamp conductor touches 0 V: lamp lights, green included, nothing notices; not covered | F228, F246 |
| LED burnt out: dark, not sensed; CROR 27(b) only if a green or yellow still shows; wholly dark is 439 | F231, F232; cror-signals.md lines 177-183 (PR 263 head c3d0692); F201 (CROR 27(a), wholly dark = 439) |
| Currents at 470 ohm: red 6.3, yellow 5.5, green 3.8 mA; typical Vf; green Vf unverified | F091, F092 |
| Values chosen on the bench per colour | F033 |
| LED model not selected | F030 |
| No plug at the foot; wires go to the hut | F010 (D-725) |
| Masts DESIGNED (draft CAD, not printed); wiring PROPOSED | F018-F025; F034-F036 |

Not sourced, left as not known: LED model; final resistor values (bench test); shelf thickness (not drawn to a dimension).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| Sample p146 "HUH???" (broken picture): replaced by real 3D cut-away pictures | crops of `review/drafts/host-questions-2026-12-25/signal-parts/wiring.png` (WebGL drawing of the mast CAD, the wiring sheet of D-726, WIRE source key): entry mast from behind cut open; inside the foot |
| Labels inside the pictures: lights from behind; +5 V wire shared, 30 AWG; one wire per light ground side, 30 AWG; resistors; 7 wires from the mast 30 AWG; 10 cable wires 28 AWG; cable tie stops a pull; shelf 14 mm hole; flat cable 28 AWG | F034, F035, F036, F025 (WIRE:5, 36-38; MASTS:7-8) |
| 30 AWG = 0.05 mm²; 28 AWG = 0.08 mm²; 1.27 mm pitch | F034, F035 |
| Foot 22 x 16 x 15 mm; board 12.4 x 18.4 mm; six 470 ohm at 2.54 mm | F024, F027, F033 |
| 2D to-scale masts and foot section removed (the heights are on Signals: Where They Stand) | n/a |
