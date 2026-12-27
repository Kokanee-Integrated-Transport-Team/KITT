# Sensor brackets checked against wall lift v2

Date: 2026-12-23. Result: **pass, no change needed.** Print `SENSOR_BRACKETS_PRINT_THIS_FIXED.3mf` as it is. No V2 print file was made. Computed on the models with `check_vs_wall_lift_v2.py` (10 of 10 pass, numbers in `check_vs_wall_lift_v2.json`); nothing has been fitted. Dimensions in mm. "s" is measured up from the rail bottom end.

| Check | Top pair | Pick-up pair |
|---|---|---|
| Pad on the rail | s 1425.3 to 1478.8 | s 75.3 to 128.8 |
| Nearest end mount | 1.2 to the top mount cheek | 2.0 to the bottom mount cheek |
| Limit switch and lever, anywhere in its slots | 20.0 | 20.0 |
| Stop pads | 28.1 | 26.3 |
| Magnet catch screw and nut (nose is part of the top mount) | 31.4 | not near |
| Motor cover | not near | 83.6 |
| Nearest wall bracket | 66.8 | 12.7 |
| Cart plate, full travel and both hard stops | 20.5 | 20.5 |
| Hanger with magnet bosses, full travel | 26.4 | 26.4 |
| Gondola, full travel (rule 3) | 7.0 | 7.0 |
| Beam to can axis | 0.0 | 0.0 |
| Length of beam inside the can | 123 | 123 |
| Beam with an empty gondola | clear, 8.1 to the nearest part | clear, 8.1 to the nearest part |

## Notes for fitting

1. The top pair can move up only 1.2 before it meets the top mount. If the top position is set higher than drawn, the beam will sit low on the can. That is acceptable: the empty gondola stays clear of the beam with the bracket up to 6.5 too low.
2. Fit order: end mount and limit switch first, sensor bracket second. The switch nuts cannot be reached from the wall side with the sensor bracket on. The end mount and sensor bracket M5 screws can be reached with everything on.
3. Top switch lead: the 1.2 slit above the pad is too small for a wire. Run the lead down the front part of the rail side face and into the rear slot below the pad (below s 1425).

Not in the check: T-nuts, wires, the slot covers, print tolerance, and the real C-beam and sensor sizes.
