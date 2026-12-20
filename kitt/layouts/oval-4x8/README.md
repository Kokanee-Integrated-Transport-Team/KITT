# 4' x 8' oval layout

Generated from this description: *an oval on a 4' x 8' table with the curves as separate
blocks. Both straightaways have a pair of turnouts with a bypass. The track inside the
turnouts is isolated on both sides.*

![Track plan](track-plan.svg)

This is a plan, not the flashed configuration. `kitt/ex-csb1/myAutomation.ino` is still the
sketch on the CSB1 and is unchanged.

## Files

| File | What it is |
|---|---|
| `track-plan.svg` | To-scale plan (6 px = 1 inch) with blocks, turnouts, gaps and a signal lamp at each block entrance |
| `myAutomation.ino` | Candidate EX-RAIL definitions: 6 blocks, 4 turnouts, 4 alignment routes |
| `map.toml` | Dispatch map for those blocks, cross-checked against the candidate sketch |
| `diagram.toml` | Text drawing for the KITT Link Monitor's track diagram ([docs](../../../docs/link-monitor.md#locomotives-and-the-path-ahead)) |
| `block_signals.toml` | Draft layout for the block signal controller: how blocks and turnouts join, the signal heads and the drivers. The Link Monitor follows the connections in this file to show a loco's path ahead |

Check the map against the sketch (no hardware):

```bash
python3 -m services.pi_services.dispatch_map --map kitt/layouts/oval-4x8/map.toml --sketch kitt/layouts/oval-4x8/myAutomation.ino
```

## Assumptions

- **HO scale, 22" radius curves** (confirmed 2026-12-09). Curve centres 46" apart, so each
  straight is about 46" long, with roughly 2" between the track centre line and the table edge.

Still to check against the real table and turnouts:

- **Bypasses on the inside** of each straight at 2" track centres. With #4 or #5 turnouts about
  9" long, the isolated sections between the turnouts are about 22" long, enough for one
  short loco or a loco and a car or two. Measure your loco 6313 and train before cutting gaps.
- **"Isolated on both sides"** is read as gaps in **both rails** at **both ends** of the main
  and the bypass between each turnout pair. That isolates both tracks of each straight.
- **Turnouts belong to the curve blocks.** The gaps are just past each turnout frog, on the
  straight side, so each turnout and its short leads are wired with the adjacent curve.

## Blocks

| Block | EX-RAIL alias | ID | Track |
|---|---|---|---|
| B1 | `BLOCK_WEST_CURVE` | 1 | West curve, turnouts T1 and T4 |
| B2 | `BLOCK_EAST_CURVE` | 2 | East curve, turnouts T2 and T3 |
| B3 | `BLOCK_NORTH_MAIN` | 3 | North straight, main track between T1 and T2 |
| B4 | `BLOCK_NORTH_BYPASS` | 4 | North straight, bypass between T1 and T2 |
| B5 | `BLOCK_SOUTH_MAIN` | 5 | South straight, main track between T4 and T3 |
| B6 | `BLOCK_SOUTH_BYPASS` | 6 | South straight, bypass between T4 and T3 |

## Turnouts and routes

| Turnout | ID | Closed | Thrown |
|---|---|---|---|
| T1 north-west | 1 | north main | north bypass |
| T2 north-east | 2 | north main | north bypass |
| T3 south-east | 3 | south main | south bypass |
| T4 south-west | 4 | south main | south bypass |

The routes set both turnouts of one straight together, so a train cannot enter a bypass that
the far turnout does not lead out of:

| Route | Sets |
|---|---|
| 11 | North straight: main (CLOSE T1, T2) |
| 12 | North straight: bypass (THROW T1, T2) |
| 13 | South straight: main (CLOSE T4, T3) |
| 14 | South straight: bypass (THROW T4, T3) |

The turnouts are `VIRTUAL_TURNOUT` placeholders, so flashing this would move nothing. They stay
placeholders until every gate below is built, tested and recorded:

1. **Controller type.** The default turnout controller follows D-330 once the owner confirms it
   (Q-033): one turnout controller per turnout (NODE-TC), with the test oval running first on the
   test-table Mega as hut 0. D-204 still applies to every type. D-329's fail-safe requirement, that
   a failed, hung or lying controller stops trains rather than moving them, is designed, approved
   by the owner and established before further turnout-controller development. Which EX-RAIL
   definition replaces each `VIRTUAL_TURNOUT` follows from that choice; do not assume the CSB1
   drives the points.
2. **IR foul check (CLAUDE.md).** Any code that throws a turnout, or routes a train through one,
   refuses unless that turnout's IR check reports clear. Unknown counts as fouled. Nothing
   automatic ever throws unchecked points. The IR sensors are not built.
3. **Lined confirmation (D-249).** EX-RAIL moves a train through a turnout only after a positive
   "lined" confirmation for that turnout. No confirmation (refused, lost, Pi or gateway down,
   unknown) means the train waits.
4. **Point-position sensor (D-204).** Each turnout has a sensor that reports where its points
   are, and nothing moves at power-up.
5. **South straight (D-323).** No drive or lap runs through the south straight (B5, B6, T3, T4)
   until the M-15 shorts (B5 with T3 and T4 closed, B6 with both thrown) are fixed and the fix is
   recorded. Routes 13 and 14 set T3 and T4; they stay placeholders, and no train is routed
   through T3 or T4, until then. Since the main loop passes the south straight, no drive or lap
   goes round the oval until then either.

Each change to the turnout definitions comes through a PR the owner approves, and flashing the
CSB1 needs the owner's yes in that session; nothing runs before D-215 is met.

## Insulated gaps (16)

Both rails at each position:

| Straight | Track | West end (after T1 or T4) | East end (before T2 or T3) |
|---|---|---|---|
| North | main | 2 gaps | 2 gaps |
| North | bypass | 2 gaps | 2 gaps |
| South | main | 2 gaps | 2 gaps |
| South | bypass | 2 gaps | 2 gaps |

With these 16 gaps the two curve blocks are also separated from each other: every path from
B1 to B2 passes through one of the isolated straight sections.

- Each block gets its own feed from the CSB1 track output. With a detector per block (for
  example an NCE BD20 on one rail's feed), the block shows occupancy.
- With power-routing (live) frogs, gaps just past each frog are needed anyway, so these gaps
  can double as the frog gaps.
- A loco bridging a gap between blocks is normal in DCC: all blocks carry the same DCC signal.
  The gaps are for detection and isolation, not for stopping trains by cutting power.

## Not done yet

- **Occupancy sensors.** No block has a detector VPIN, so the map leaves `occupancy_sensor`
  unset and the dispatcher refuses any live move through these blocks.
- **Targets.** The map has none: the candidate sketch has no route that moves a train.
- **Lap test.** The candidate sketch has no ROUTE 101 / SEQUENCE 201. Merge those in (with
  `BLOCK_MAIN_LOOP` replaced by the blocks a lap passes through) before flashing anything
  built from this file.
- **Programming track.** A 1 ft piece at the exact centre of the table, drawn parallel to the
  straights (orientation assumed). It is not connected to the oval.
- **Signal lamps.** The plan shows where the 12 block-entrance lamps go (grey here; the Link
  Monitor lights them). The lamp hardware is not done. The block signal controller's layout for this
  oval is a draft in `block_signals.toml`, and the Link Monitor reads its connections from there.
- Live tests on the full-size layout need two people and e-stop access; on the test track,
  one person.
