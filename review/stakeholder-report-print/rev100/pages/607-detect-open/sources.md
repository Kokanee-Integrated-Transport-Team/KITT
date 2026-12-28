# 607 Detection and Stopping: Failures, Conflicts, Not Known: sources

Fact sheet = rev100/facts/D-detection.md (row ids F, C, N); corrections = D-detection.corrections.md.

## Failure cases

| Row | Source |
|---|---|
| BD20 lead cut, merged hut 0 wiring: steady clear | F01 |
| BD20 lead cut, oval node: self-test fails, unproven, occupied | F02 |
| Rails dead under a train: clear, block unknown | F03 |
| Clear under a train reported stopped: HALT latched until an administrator acknowledges | F04 |
| BD20 false occupied 9 and 10 Dec. on B1, no locomotive; long blocks, rail capacitance | F06 (INV:375; BDP:14) |
| Car without current draw: seen by no detector; oval runs the locomotive alone | F07 |
| Reader lost or hung: identity unknown for that pass; turnout, frog, lamps unaffected | F11 |
| Pair reads a train the other way: HALT everything | F14 |
| Oval stop beam stuck at "seen": per-beam test in the siding node, timeout | F15 (D-517) |
| Lift beam wire cut, node in reset: reads blocked, no "car at spot"; stuck receiver found in the dark slot | F22, F23 |
| Pulled: inner beam dies, car overruns: up to 30 mm not seen, two faults, found at departure | F25 |
| Pushed: stop beam blocked by a hand: up to 30 mm short, found by the proving move | F24 |
| Zone node frozen or 12 V lost: rails dead and permission off within 250 ms | F20 |
| Design column (merged, proposed, designed, observed) | status of the cited source on the fact sheet (OCC and INS on main; TOS, LHD, BKD proposed; BDR designed with D-517) |

## Conflicts

| Row | Source |
|---|---|
| BD20 in hand 3 (20 Dec.) vs 4 (25 Dec.); 3 more decided 24 Dec., no purchase line | C02 |
| B1 detector: not wired (11 Dec.) vs wired to the rails in the 15 Dec. fault; DCC test to do | corrections H04 (inventory.toml:369-376) |
| Feeder turns: one turn 8 mA vs two turns 4 mA, single axle | C14 |
| BD20 lead: 4-core 24 AWG 1.1 m vs 3 wires to 2 m (phase 1 draft) | C12 |
| Readers full size: 24 vs 16 | C05 |
| Tags per vehicle: one vs two, about 40 more | C32 |
| Tag number: Pi 10 hex digits vs PN532 4 or 7 bytes; Pi must change | C29 |
| Beams per lift spot: two vs four deck beams and two arm beams | C22 |
| Overrun cut: 20 to 40 ms vs up to 70 ms; 70 ms for the report, not measured | C16 (D-822) |
| Stop authority: oval command station input vs lifts zone node | C24 |
| Pushed cars at B: none pushed through B vs backing both ways, guard beams | corrections (second MISSING item: BAD:325; BKD:12-13; D-764, D-774) |
| Tag readers as detectors: asked by the host; coordinator: interim only, failing toward occupied; not decided | C31 (D-696) |

## Not known (role mapping noted)

The fact sheet names "detection designer" for many items; that role is not one of the roles allowed on the page, so those items show "coordinator" (who runs the test oval bench steps in the test oval draft). "riley316" items show "lift designer".

| Row | Source |
|---|---|
| Outlet and breaker for each 12 V supply | N01 |
| BD20 hole: four turns and feeder fit | N02 |
| BD20 release time and V+ current | N03, N04 |
| Presence wire: circuit and pin | N06 |
| PN532 boards: 5 V serial safe | N09, C08 |
| Read range under track with metal behind | N10 |
| Read zone at a lift, 30 mm along track | N10, H47 (BKD T11) |
| UID length of the ordered stickers | N13 |
| Reader wire size and core colours | N12 |
| Reader read time; speed over it | N14 |
| Beams see coupler heads at 10 mm | N18 |
| Stop error allowed by lift and unloader | N19 |
| Run-on of each locomotive | N21 |
| Car lengths in service, 225 or 200 mm | N22 |
| "Car in position" sensor at B | N23 |
| Model of the IR beam sensors bought | N26 |
| Command station inputs for the oval beams | N29 |
| Rail cut on the main beside A | N30 |

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| New failure row: unexpected tag on a live route: full stop | fact sheet L28, F12 (TOS:752); host mark p81 "DESIGN IT" (unexpected RFID tag) |
| New failure row: car detached: a car counts only when its first and last axles draw current; last car not read: track behind stays reserved | fact sheet F07 (TOS:58; PR263 cror-signals 3.9); rfid sheet of 25 December, failure response row (build_rfid.py); host mark p81 "DESIGN IT" (detached car) |
| Conflicts table: older and newer source merged into one column; new column "What it decides" | host mark p50 "DONT ELL US SOMETHING UNLESS WE KNOW WHY IT MATTERS"; each entry is the consequence of the conflict row in fact sheet section 7 (C02, H04 correction, C14, C12, C05, C32, C29, C22, C16, C24, corrections note on BAD:325, C31); first lap: S96 (TOS:958) |
| Not-known list: rows merged to fit (same items, same owners) | fact sheet section 8 |

## Fable check of 27 December

| Change | Source |
|---|---|
| Pushed cars at B: sources "none pushed through B (arms design); backing both ways (host, 25 Dec.)"; holds "host decision"; decides "arms design line to change; guard beams at B (proposed) needed before a car leads through B" (was "not reconciled") | decisions.md D-764, D-774; BKD:8-13 (beer trains arrive either side, car or locomotive leading; guard beams 0.90 m at B); BAD:325; corrections MISSING item on BAD:325 |
| Read zone at a lift, 30 mm: who "coordinator" (was "lift designer"); N10 gives the detection designer, H47 names no owner | facts N10, H47; role mapping above |
| Not-known table: one table with a column "What it decides" | host mark p50 (host-marks-219.md line 13) |
| Outlet and breaker: mains overcurrent protection of each supply; no source names it | N01; fact sheet section 3 head (line 195) |
| BD20 hole fit, release time, V+ current: self-test turns fit the hole; once-a-second test window under 100 ms | N02, N03; TOS:715, 945 (step 19a) |
| Presence wire: until built, no BD20 clear is trusted and no detector is commissioned | M:docs/om/installation.md:84-88; M:services/pi_services/occupancy.py:113-119 |
| PN532 5 V safe; UID length: whether the reader takes 5 V serial; tag number format for the Pi | N09 (shifter, pull-ups), N13; C29 |
| Read range: whether readers can sit under cork, tie and rail (21.5 mm) | TOS:933 (step 13) |
| Reader wire, read time, speed: 30 scale mph until the read time is measured | TOS:809 |
| Read zone at a lift: whether the spot reader identifies the car at the lift spot | H47 (must read over less than about 30 mm); BKD:443 (T11) |
| Coupler heads at 10 mm: four-beam stop scheme stands on it; else posts follow the sensed length | BKD:127-128 |
| Lift stop error: stop accuracy the beams must reach (±8 mm at B, from an older unloader) | BKD:171 |
| Run-on: dead rail length | N21 |
| Car lengths: beam post positions; wrong length stops 10 mm past or 15 mm short | BKD:116, 131 |
| Command station inputs: whether the oval stop beams can be wired to the command station | M:docs/beer-delivery-runs.md:208-209, 355 (N29) |
| Rail cut beside A: dead section on the main beside A; needed before the track is laid | LHD:469 (N30) |
| Row removed: model of the IR beam sensors bought (N26, host). No source says what it decides (FIN:68 gives only the price) | host mark p50: a row that decides nothing goes |
| Table font 11.9 px on this page so the wider table fits | layout only |
