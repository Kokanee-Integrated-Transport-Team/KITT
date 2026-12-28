# 506-signal-open: sources

## Failure cases

| Row | Source |
|---|---|
| Hut program hangs or resets: keep-alive times out in about 0.1 s, lamps, servo, frog feed drop together | F220 (OVAL:856, F13) |
| Aspect packets stop: head falls to 439 after 1250 ms (oval draft) | F224 (OVAL:867) |
| K-KA contact welds: hung hut keeps last lamps; found at next start (D29) | F221; F248 |
| Timer input D7 floats in reset; 10 kohm D7 to 0 V advised | F236 (HWC:52; HUT:765, opened as CHANGE H-039) |
| Command station hangs with power on: heads 439 after 1250 ms, trains run on at last speed | F225 (OVAL:868) |
| Lamp conductor touches 0 V: lamp lights, green included, nothing notices | F228 |
| LED burnt out: not sensed, no lamp current measured; automated moves do not read lamps | F231, F233 |
| Wrong code of the same speed passes; each signal and route tested once with the real program | F234 |
| Tap B open: entry head stays at 439 by its own check | F223 (OVAL:866) |
| Next signal drops: signal behind may show 405 or 409 for the progression window (2.5 s staleness) | F235 |
| Lamp +5 V conductor open: P and 2 to 4 dark, P dark means do not trust | F238 |
| Shared 0 V of P and 5 open: both warning lights dark; own 0 V advised | F239 |
| Light 5 conductor open: stopped hut not shown | F240 |
| BD20 of B1 read occupied with no loco 9 and 10 December, cause not found | F244 (M:BL:189-191) |

## Conflicts

| Row | Source |
|---|---|
| Lights per turnout 27 vs 12; document and program not changed | F249, F250, F280 |
| Beam broken by the train: design document 439 vs host rule (train holding the route keeps it; point contacts must still show the turnout set) | F156 item 3; F162; F163 (D-709, decisions.md line 506, opened) |
| Lamp driver: PCA9685 per hut vs TBD62083APG plain pins, working assumption, choice open | F257 (D-320, D-408, D-585 opened) |
| Timing: refresh 1 s, window 2.5 s, output 1.0 s vs oval 500 ms, 1250 ms, 250 ms | F258 |
| Block light colours: 3 white 2 red vs P lunar white, 1, 2 red, 3 white, 4, 5 yellow | F261 (D-731) |
| Track output cuts: host rule (no signal across a cut) and design document (not possible by cuts alone) in the older column; Governs: open, host decides between tap B on each hut (D-581 fallback (a), a second DCC-presence input; drawn on page 503) and the command station proving the next track output (option (b)) | F271; D-581 (decisions.md line 378: the fallback 'comes back as a new card rather than being assumed'); PR 263 head c3d0692 docs/cror-signals.md lines 1059-1076 (Q9, SAFETY, options (a) and (b)); no later decision found in decisions.md |
| Relays G2R-1-E and G2R-2 do not fit the screw sockets of the parts list (found 25 December) | D-735 (decisions.md line 532, opened: "Found: the planned relays (G2R-1-E, G2R-2) do not fit the screw sockets of the parts list") |

## Not known

| Row | Source |
|---|---|
| LED model, voltage, current: host, then coordinator | F272, F273 |
| Lamp fuse part, 0.5 or 0.25 A: host decides | F276 |
| Light 5 LED type, start at 220 ohm: bench test | F274, F109 |
| Resistor value per colour: bench test | F275 |
| Colour and channel per pin; plug pins: coordinator | F277, F278 |
| Terminal board, hut box: coordinator | F289 |
| Driver choice; Mega or Nano; per turnout or per pair: host | F279 (D-539, D-585 opened) |
| Design document and program updated for the new forms: coordinator | F280 |
| DCC-EX version on the new command station: coordinator, bench | F281 |
| Packet burst time, hut window: bench test | F283 |
| Crushed cable false green: bench test | F284 |
| Flash rate and other owner questions: host | F285 |
| Signals at triangle, wye, sidings, arms: coordinator; foot: signals at barrier arms and hatches not designed | F286 (sheet: not designed; coordinator, arm and hatch designers) |
| Mast positions, wire lengths: coordinator, on site | F288 |
| K-KA pole 2 as proof of pole 1 open (G2R-2 not force-guided): coordinator | F290 |
| BD20 fast enough for the 20 ms self-test: bench test | F291 |
| Number of block light fixtures (oval 6 blocks, outputs for 4): host | F292 |
| Light order seen from the aisle: coordinator | F294 |
| No plug at the foot for block lights: host | F293 |
| Data path for lights 3 and 4: host approves | F295 |

Note: the sheet names "arm designers" for arm signals; the report's role list has no arm designer, so the table names the coordinator and the foot says only that arm and hatch signals are not designed. Who designs the barrier arm signals is for the host to confirm.

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| Track output cuts: cuts go where the final layout needs them (host, 27 December) | host marks sample p9 (rail cuts not a decision) |
| Signals at arms and hatches: arm and hatch designers; junction signals proposed on page 507 | F286; page 507 |
| Not known: junction signals, whether a train may stop on a triangle leg (coordinator); 24 V supply and buck converters, models (coordinator) | page 507 foot (G-149 legs 1.56 to 1.97 m; longest Phase 1 train 1.84 m, up to 5.1 m later, turning-design.md lines 190-197); host marks p184, p187 |
| Table spans saying why each table matters | host mark p50 ("DONT ELL US SOMETHING UNLESS WE KNOW WHY IT MATTERS") |

## Revision after the Fable check of 27 December

| Change on the page | Source |
|---|---|
| Failure table replaced by a drawing: each failure written at the element where it occurs (signal path: command station, track outputs, hut program, keep-alive, lamp conductor, LED; block lights: lamp +5 V, shared 0 V, light 5 conductor, BD20 of B1); red bar = not covered or open. Same rows and sources as the failure table above | host marks p47, p48, p41, p42, p44 (host-marks-219.md lines 14, 15); rows F220 to F244 as listed under Failure cases |
| Track output cuts: moved out of "Governs (newer)" into an open item; the host mark of 27 December on rail cuts removed from this row (it is about rail cuts in general) | D-581; cror-signals.md 1059-1076; host-marks-219.md p9 |
| Not known: proof of the next track output, host | D-581; Q9 in cror-signals.md 5.2 |
| Conflicts heading: "except where open" | follows the row above |
