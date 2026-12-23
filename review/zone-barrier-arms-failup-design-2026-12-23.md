Superseded in part by D-662 (08:40 UTC 2026-12-23): servo-only arms that stay where they are on a power cut; no magnet or counterweight. The dead section, permit relays, timer, signals and fault analysis here are the starting point for the redesign.

Status: Ron XXII, 08:31 UTC 2026-12-23 (01:31 Vancouver, UTC-7). Workflow wf_c51ea3db-f55: draft, Fable D-527 check (workable with corrections: 4 BLOCKING, 12 SHOULD, 3 MINOR), one revision applying them (sections 10 and 11). The revision is not yet re-checked: a focused Fable re-check runs next; the section 9 questions go to the owner as cards after it. Replaces review/zone-barrier-arms-design-2026-12-23.md (fail-down) for design work.

# Beer zone barrier arms, fail-up (D-639 as amended by D-654 and D-657): revised design note

Ron XXII workflow, 2026-12-23, final after the Fable D-527 check (section 11). Design only: nothing is built, bought or powered (D-215, D-451). Every part, pin, connector, current and power path is marked verified (from a datasheet, a repo part file or a recorded check) or UNVERIFIED (D-527). This note replaces the fail-down note `review/zone-barrier-arms-design-2026-12-23.md` section by section; its numbering is kept where it still holds.

KITT repo references are to `origin/main` unless a PR head is named. The fail-down note cited PR #263 at e4df88a and PR #268 at 550d2a6; current heads are #263 dac323c and #268 d253a56. `hardware/parts/servo-hobby.toml` is not on origin/main; it exists only at the PR #268 head d253a56 (generic, no model, no rating), and every servo figure here is read from that head. `docs/cror-signals.md` at dac323c has no arm or zone text yet. Owner questions are drafted as cards Q-new-1 to Q-new-7 in section 9 (Bassam II assigns the real ids; Q-new-1 to Q-new-4 replace the draft's Q-227 to Q-230).

## What changed from the fail-down note

1. The arm's safe state is UP, not DOWN (D-654, confirmed D-657; amends D-639 and D-650). A 12 V holding magnet holds the arm DOWN while powered and the zone is not set; a counterweight raises it on any loss of magnet current. This replaces the gravity drop arm and the magnet-clutch raise (3.1).
2. The barrier is the dead arm section in front of each arm (D-653, D-657), fed only through K1 and K2 (permit) and K3 (up-proof), each closed only while its coil is energised (3.3). K1 is driven by the zone node; K2 is driven by the turnout node at that end of the siding, through an isolating optocoupler, on that node's own checks, so no single processor can feed a section (3.3, B1).
3. The servo now makes the lowering stroke only, through a one-way, spring-limited finger, then parks against a hard stop clear of the arm. It has no part in the rise or in holding the arm (D-579, D-639, D-645) (3.1, 3.2).
4. The D-646 force limits are applied: rise at most 5 N (the counterweight gives about 0.12 N at the tip) and the down stroke at most 0.5 N static at the tip at every arm angle (set by a preloaded torsion-spring limiter in the finger) (3.1, 3.3).
5. Hardware UP proof uses two reed switches in the K3 coil feed, on opposite sides of the hub with crossed axes, one on the supply side and one on the ground side of the coil; a finger PARK sensor S6 is added (3.4).
6. Each arm's servo 5 V feed passes a normally closed contact of that arm's K1, so an arm's servo cannot be powered, and the arm cannot be lowered, while its section is fed (3.3).
7. D-656 timer: started when the arm leaves DOWN; a run-out opens the permit chain (section dead) and latches; the arm stays up and is not forced down; a person at the zone presses LOWER, then RESET, which the timer accepts only with the arm reading DOWN (3.5).
8. D-655 e-stop: the zone e-stop does not touch the holding magnet, and the node holds the magnet state while the e-stop status shows pressed or the district has gone dead, so the arm stays where it is; the e-stop opens the section permit chain and the servo supply (Ron's reading of D-509 with D-655; card Q-new-3) (3.5).
9. D-648: a hand-driven beer run from the Pi Throttle raises the arm on the same proof; the fail-down need 9 ('not a hand drive') is removed (3.5).
10. D-649: each arm has its own signal, a two-head dwarf showing 439 (R/R) or 436 Restricting (R/Y), with the yellow lamp fed only through contacts of K1, K2 and K3, so a fault can never show proceed (3.6; card Q-new-2).
11. The turnout lock keys on 'arm section dead, no section beam broken, zone frame fresh and no zone route', not on 'arm DOWN' (3.5).
12. D-651: arms at both ends of each siding, with a zone reader in each arm section (second PN532 on Serial2) (4).
13. D-652: one zone node per siding on its own GST40A12. Pins rise from the recorded 37 to 60 of 65 usable (64 with the D-635 stop-point sensors); worst case about 21 W at 12 V; the magnets are energised whenever the zone is idle (4).
14. D-641 (catch tray), D-642 (oval north bypass), D-643 (61 mm centres), D-644 (owner measures) and D-645 (one servo model) are recorded (2, 3.1, 3.7).
15. The fault table, bench tests, UNVERIFIED list and owner questions are redone for fail-up (5, 6, 8, 9).
16. After the D-527 check: the Pi identity latch reaches the zone node by EX-RAIL and DCC, not by a Pi CAN frame (D-400); the zone node has its own 6N137 DCC tap (D-412); the driver clamp net is defined so the timer and e-stop contacts always drop the coils; each section has a track-voltage sense; the geometry is enlarged so the raised blade clears the can inside the UP proof window; the zone reader now cuts the section on a missing read (sections 3 to 6, 10, 11).

## 1. Purpose and the decisions in force

D-639, owner's words: 'need to design little arms that go down on the beer loading and unloading zones that are down by default so the wrong train doesn't go into it. ADD CROR signals.' and 'use same servos as turnouts'. D-654, owner's words: 'arm to fail up. ok with dead track behind it'. D-657 puts Ron's reading in force:

1. Each zone arm is held DOWN while powered and the zone is not set, rises for the right train, and goes UP on any loss of power or proof.
2. The dead section in front of each arm (D-653, the D-506 cut-out pattern) is the barrier, fed only while the zone is set and locked for the right train, proven in hardware.
3. On a zone e-stop the arm stays where it is (D-655). A power cut sends it up.
4. A D-656 timer run-out sends the arm up (it is already up during a raise) and keeps the dead section dead.

Also in force for the arms: D-641 (catch tray both sides), D-642 (an arm on the oval's north bypass once the spots are chosen), D-643 (centres widened to about 61 mm), D-644 (the owner takes the measurements), D-645 (one servo model for turnouts and arms, datasheet read before any order), D-646 (at most 0.5 N static at the tip on the down stroke, 5 N on the raise), D-648 (hand-driven beer runs), D-649 (a separate signal at each arm), D-651 (both ends of each siding), D-652 (zone node per siding, own 12 V), D-653 (arm sections; loading built first, unloading after PQ-301).

Bound by D-001 (unproven = stop; unknown = occupied), D-215 and D-451 (power ban), D-222 (no timing-only separation), D-228 (no node commands on its own), D-400 (Pi listen-only on CAN), D-412 (DCC through each node's own optocoupler tap), D-527 (physical possibility first), D-540 (passive safe state proven with power removed, before any motor run), D-583 (catches under transfer points), D-535 and D-482 (pinch), D-626 (signals obeyed by trains and hand drives) and D-635 (hand driving only from the Pi Throttle with a cap). KITT CLAUDE.md (origin/main): the EX-CSB1 is the only authority for track power and motion, Pi services authorise and never actuate, and these rules are not relaxed without the owner's explicit OK.

How this design reads the CSB1 rule, and why it goes to the owner. The zone node never generates track power; it interrupts a CSB1 district feed to a short section, and K1 (zone node) and K2 (turnout node) close it only after EX-RAIL on the CSB1 has requested the raise for that route and loco, as the D-506 cut-out does. In normal running the lowering stroke is started by an EX-RAIL accessory command after the route releases (3.5). Two things are still a node's or a person's own action: closing the feed is a node decision on proof, and after a fault or a run-out a person at the zone starts a lowering with the local LOWER button. D-653 approves the dead section but does not record that a node may close the feed or that a local button may start a motion. Card Q-new-6 asks the owner for the explicit OK.

What this note is for: under fail-up the arm is a visible barrier while the zone is idle and a proof device during a raise. It is not the stop. The stop is the dead arm section, with the facing signal, the arm signal (D-626, D-649) and the Pi Throttle cap (D-635) ahead of it. On any fault the arm goes up, so the visible barrier is absent when something is wrong; the owner accepted this in D-654.

What 'proven in hardware' covers in this design (D-657; card Q-new-5):

| Element of 'set and locked for the right train' | Proven by | Hardware or firmware |
|---|---|---|
| Arm at UP | Reeds S3 and S5 in the K3 coil feed | Hardware |
| Permit healthy: 12 V, node alive, e-stop not pressed, 60 s not exceeded | Keep-alive contact, e-stop NC contact, timer relay contact in the coil feed of K1, K2 and K3 | Hardware (the keep-alive needs the node's watchdog pulse) |
| No single processor can feed the section | K1 coil sunk by the zone node, K2 coil sunk by the turnout node at that end, through separate hardware | Hardware arrangement; each decision is firmware |
| Turnout at this end lined for the siding | Turnout node point contacts, read by the turnout node, which alone drives K2 | Firmware in the turnout node, on its own contacts |
| Raise requested by EX-RAIL for loco L | DCC accessory packets, read on each node's own 6N137 tap | Firmware in both nodes |
| Identity of the train is L | Pi approach read (through the CSB1 latch and EX-RAIL), then the zone node's own reader in the section, which cuts K1 and, through the zone frame, K2 on a missing or wrong read | Firmware, in the Pi and the zone node |
| Section really dead when it should be | Track-voltage sense per section | Firmware response to a hardware sense |

Identity cannot be proven by a relay contact with the parts in this design. It rests on two reads by two readers in two processors, and on EX-RAIL's route for L. Q-new-5 asks the owner to accept this reading of 'proven in hardware' or to name what more is wanted.

## 2. Where the zones are

| Layout | Loading zone (Creston end) | Unloading zone (Glacier Station / Vancouver end) | Status |
|---|---|---|---|
| Test oval | Assumed `north_bypass` (B4), between T1.diverging and T2.diverging, route 12 (map.toml:31-32; block_signals.toml:38-39) | Assumed `south_bypass` (B6), barred by D-323 until the M-15 shorts are fixed | D-642: an arm on the north bypass once the spots are chosen (D-517 DR1); arm count per D-651 then follows. automation.toml:19: the test lap has no loading points. |
| Full size (combined route rev 2, D-549) | Siding on the room side of the east leg; turnouts at about Y 20.8 and Y 26.2 (fig8-combined.svg) | Turnouts at about Y 26.6 and Y 30.0 (same source) | Schematic 'not to scale for construction'. No turnout names, block names or IDs; no full-size map.toml. UNVERIFIED. |

Points that bear on the arms:

1. Both ends. D-651 puts an arm at each end of each siding: four on the full layout, two per zone node. Each arm protects against a train coming from outside the siding at its end; normal running enters at the north turnout (southbound), and the wellness route can enter from the south after reversing (D-554).
2. Space at each end. Each end needs, from the turnout outward to the zone: the turnout's fouling point, the arm signal, the arm section (length from T15) and the arm. The loading zone's north turnout is about 1 ft south of T-E in the schematic, with the reversing-section gap between hatch 2 and T-E (study :565-568). Whether that length fits is UNVERIFIED until the D-644 measurements. The arm bracket now stands about 70 mm from the siding centre (3.1), on the side away from the main; that space is UNVERIFIED too.
3. Overhead. Soffits about 316 mm above the rail; a raised arm now reaches about 117 mm above the rail (3.1). Sprinkler heads in suite 710 unknown (L14).
4. Track centres widened to about 61 mm at both zones (D-643), checked against the D-644 measurements before track is laid.
5. Cut-outs. The loading spot has its own D-506 cut-out, live only with the cart at the bottom. The arm sections are separate gapped sections between each end's fouling point and its arm (D-653). Loading sections are built first; unloading sections are designed now and built after PQ-301.
6. E-stops ES1 (loading) and ES2 (unloading) at about 1.2 m AFF, positions written for the earlier route (study :413-420).

## 3. Recommended design

Counterweight-up arm, holding magnet to keep it down, a one-way, spring-limited lowering finger on the turnout servo, a dead arm section in front of each arm fed through K1 (zone node), K2 (turnout node) and K3 (reeds), and one zone node per siding. This is the fail-down note's Proposal A arm with the fail-to-release hold magnet that note named as A's fallback (section 7), turned over so that the weight raises the arm and the magnet holds it down.

### 3.1 Mechanism

Level-crossing style arm on a pivot bracket beside the siding, on the side away from the main. Pivot axis horizontal and parallel to the track. DOWN puts the blade horizontal across the siding; UP is 75 deg from DOWN.

Up bias. A counterweight sits on a short tail on the opposite side of the pivot from the blade, inside the cover. The combined centre of mass of blade, hub and counterweight lies on the tail side of the pivot at every angle from DOWN to the UP stop, so gravity always turns the arm toward UP. The UP stop at 75 deg is short of 90 deg, where the combined centre of mass would pass under the pivot and the up torque would fall to zero. The counterweight is brass (non-magnetic, so the reed magnets and the holding magnet do not pull on it), moulded or pinned into the hub so it cannot come off on its own (fault 14). A weight is used rather than a spring because gravity has no fatigue or breakage; D-540 accepts either. A spring is kept as an option only if T2 or T5 shows the weight's margin too small, and then beside the weight, not in place of it.

First-cut HO geometry (every figure is a parameter until the D-644 measurements; revised after check finding S8):

| Item | Value | Basis |
|---|---|---|
| Pivot to siding centre | about 70 mm | moved out from 56 mm so the raised blade clears the can inside the UP proof window |
| Blade length, pivot to tip | about 95 mm | DOWN tip about 25 mm past siding centre (unchanged reach, so D-643's 61 mm centres hold) |
| UP angle | 75 deg, fixed stop | short of 90 deg (above); raised-tip rule: x_p - L cos theta >= W/2 + margin |
| Raised tip offset from centre | 70 - 95 cos theta: 45.4 mm at 75 deg, 42.2 mm at 73 deg, 37.5 mm at 70 deg | clear of a 66 mm can half-width (33 mm) by 12.4, 9.2 and 4.5 mm; zero clearance at about 67 deg. Car sway, can and car sizes UNVERIFIED (D-644) |
| UP proof window | S1 within about 2 deg of the UP stop; both reeds must release at or above 70 deg (requirement; operate and release angles measured in T6) | so every angle that proves UP clears the can by at least 4.5 mm less sway |
| Raised tip height | about 117 mm above the rail (pivot about 25 mm above the railhead plus 95 sin 75) | soffit about 316 mm; a can on a car is below this, so the clearance is the sideways offset above |
| Blade underside at DOWN | about 25 mm above the railhead | across the loco and car front; body heights UNVERIFIED |
| Blade | 1.2 mm PETG strip, about 1 g (the 0.3 mm spring-steel option is dropped: steel near the reed magnets) | stiff in its plane of swing, compliant along the track |
| Counterweight | about 50 g brass at 25 mm on the tail | 12.3 mN m; less about 0.5 mN m for the blade (1 g at 47.5 mm): net up torque about 11.8 mN m at DOWN, about 3.05 mN m at UP (11.8 x cos 75). Hub, armature lever, pin, flags and reed magnets are omitted: estimate, UNVERIFIED (T2) |
| Tail swing | tail end about 24 mm below the pivot at UP (25 sin 75) | inside the cover; cover depth UNVERIFIED |
| Rise force at the tip | about 0.12 N at DOWN (11.8 mN m / 95 mm) | D-646 limit 5 N; T3 |
| Holding magnet lever | steel armature on a hub lever at about 15 mm | hold needed about 0.8 N (11.8 / 15); magnet chosen for about 3 x, about 2.4 N at contact through the shim (estimate) |
| Lowering finger limiter | preloaded torsion spring at the horn-lever pivot; torque at the hub about 30 mN m at preload, rising to about 36 mN m at 80 deg of lost motion | window below; T3 |

Hold down. A 12 V holding electromagnet is fixed to the bracket; the steel armature on the hub lever meets its face at DOWN. Energised, it holds the arm at DOWN against the counterweight. With no current nothing holds the arm down, and the counterweight raises it from DOWN or from any angle part-way. The magnet face has a non-magnetic shim (start at 0.1 to 0.3 mm; thickness from T5). A holding magnet's pull falls steeply with gap (general property; the chosen model's force at gap is UNVERIFIED), so the node energises it only after S2 shows DOWN, and an object under the blade that keeps the arm off its DOWN stop is not clamped by the magnet.

Lowering drive. The servo horn has a lever with a one-way finger. The finger can only push the hub pin in the down direction; it cannot pull the arm up or hold it up. At PARK the finger lever rests against a fixed PARK hard stop on the bracket, and the lever is oriented so that gravity holds it against that stop with the servo unpowered; at PARK it is clear of the pin's whole path from DOWN to UP (check finding S3). The finger is coupled to the horn lever through a preloaded torsion spring, so the force the arm puts on anything under the blade is set by the spring, not by the servo's torque.

Limiter requirement (check finding S9). Let T(d) be the spring torque at the hub at lost motion d (the servo's travel beyond the point where the arm stopped), and C(theta) = 11.8 cos theta mN m the counterweight's up torque with the arm theta deg above DOWN. Then:

1. Free lowering: T at preload at least 2 x C(0), about 24 mN m, so the arm reaches DOWN reliably.
2. Blocked lowering at any angle: tip force (T(d) - C(theta)) / 95 mm at most 0.5 N, so T at most C(theta) + 47.5 mN m. The tightest point is a blade blocked near UP, where the servo completes its whole stroke: T at most about 50.5 mN m at up to 80 deg lost motion (75 deg plus about 5 deg overtravel, estimate).

A leaf on a short horn lever would need a near-flat force over 80 deg of deflection, so the element is a preloaded torsion spring with a low rate. Target line (figures to be met by the spring drawing and measured in T3, UNVERIFIED):

| Arm blocked at theta | Lost motion | T at the hub | C(theta) | Static tip force |
|---|---|---|---|---|
| reaches DOWN freely | about 5 deg | about 30.4 mN m | 11.8 | none (blade at its stop) |
| 10 deg | about 15 deg | about 31.1 mN m | 11.6 | about 0.21 N |
| 30 deg | about 35 deg | about 32.6 mN m | 10.2 | about 0.24 N |
| 45 deg | about 50 deg | about 33.8 mN m | 8.3 | about 0.27 N |
| 60 deg | about 65 deg | about 34.9 mN m | 5.9 | about 0.31 N |
| 75 deg (blocked at UP) | about 80 deg | about 36.0 mN m | 3.05 | about 0.35 N |

The line assumes the finger-to-pin lever ratio is constant over the stroke; the real ratio depends on the lever drawing (UNVERIFIED). If T3 shows a spring cannot meet the line, a slipping coupling set to the same window is the alternative.

What the turnout servo can and cannot do unpowered (`servo-hobby.toml` at d253a56 only: generic, no model chosen, no datasheet read, no supply, stall current or pulse timing recorded):

1. It cannot be relied on to hold any position. No holding or detent torque is recorded; what remains is gear-train friction, which is not rated. The design therefore does not rely on it at PARK: the PARK hard stop and gravity hold the finger lever there (above).
2. It cannot be relied on to be turned back by the arm. No back-drive torque is recorded, and a hobby servo gear train is not designed to be driven from the output. An arm fixed to the spline would fail up only if the gear train's back-drive torque were below the counterweight torque; that figure is unknown, and a counterweight large enough to be sure of it would approach the D-646 5 N raise limit. Rejected.
3. Powered with SIG low or absent, its behaviour depends on the model (many analog servos go limp; some digital servos keep the last position): UNVERIFIED. The design does not depend on it, because the servo is powered only for the lowering stroke and the return to PARK.
4. So the servo is never in the load path while the arm is held down or rising. It is in the path only during the lowering stroke (about 1 s), and at PARK it touches nothing.

Residuals where the arm does not go up on a loss of power (check finding S11; card Q-new-7):

1. Power lost during the lowering stroke. The finger stops where it is. If the unpowered servo is not turned back by the counterweight through the limiter (UNVERIFIED), the arm stays part-way down until a person clears it. Exposure about 1 to 2 s per cycle. The section is dead throughout every lowering (K1 open, and that arm's servo feed passes K1's NC contact), the arm signal shows Stop or is dark, and S6 not at PARK latches FAULT. T1 records where the arm stops with the finger at each angle. A design that removes this case (the finger engaged to the horn only while 12 V is present, for example by a small spring-return solenoid latch; parts and force UNVERIFIED) is offered on Q-new-7.
2. Counterweight lost. The arm does not rise; on a power cut it stays down. Not sensed between raises; the section stays dead regardless. Fixing in the hub, T18 cycles and a daily look.
3. Finger jammed out of PARK. The rise is blocked part-way; S6 latches FAULT while powered; during a power cut nothing senses it. The PARK hard stop and gravity orientation reduce drift; T1 tests it.

Stops and guarding. Fixed DOWN and UP stops on the bracket; a silicone bumper at UP to damp the free rise and one at DOWN for the lowering; the PARK hard stop for the finger lever. A cover encloses the pivot, tail, counterweight, magnet, finger and sensors; only the blade moves outside it, with no slot edge to pinch against (D-535, D-482). The cover is not yet drawn. A raised edge or catch tray on both sides of the siding at each arm (D-641).

Placement, from each end's turnout toward the zone:

1. The turnout's fouling point, where siding and main have reached full centres.
2. The arm signal (3.6), at the approach end of the arm section, facing trains coming from outside the siding. D-649 says 'at the arm ... beside the arm'; this design puts it a section length before the arm so a train obeying it stops before the dead section. The difference is on card Q-new-2.
3. The arm section, both rails gapped at both ends with insulated rail joiners (no air gaps). Its length comes from T15: the read and cut time of the zone reader (3.5), the stopping distance from the approach speed cap, any stay-alive coast (card Q-new-4) and the longest pickup span, so that a loco that passes the arm signal stops inside the section and never reaches the live track beyond the arm. The zone reader sits near the outer (approach) end of the section.
4. The arm, immediately beyond the section.
5. On the loading siding, the D-506 spot cut-out lies further in.

The exit-end arm is the mirror image: its section lies outside it, between the far turnout's fouling point and the arm.

A train stopped by the barrier stands with its loco in the dead section. A train longer than the section then has its tail back past the fouling point, across the turnout and possibly the main (check finding S5). The section cannot be made long enough for the longest train at the loading entrance (section 2, item 2), so this case is detected, not prevented: the turnout's IR foul check (CLAUDE.md, unknown = fouled) sees cars at the fouling point, and the turnout node treats a broken section beam or a stale zone frame as the section occupied (3.5). Whether the foul beams cover the clearance point toward the main for every car is UNVERIFIED.

### 3.2 Servo use

Same part as the turnouts; one model chosen for both (D-645). Every figure below is a requirement.

Duty per lowering:

1. Lowering conditions met (3.5); K1, K2 and K3 open by read-back; section voltage sense reads dead.
2. Servo gate on for this arm (the arm's servo feed also passes its own K1 NC contact, and the servo rail passes the keep-alive and the zone e-stop; 3.3).
3. Command LOWER; S1 breaks and S2 makes within 2 s, else FAULT.
4. Energise the magnet; wait 200 ms.
5. Command PARK; S6 makes within 1 s; S2 still made 500 ms after S6 (the magnet is holding), else FAULT.
6. Servo gate off; SIG held low through a series resistor.

A raise uses no servo: the node removes magnet current and the counterweight lifts the arm.

Requirements on the chosen model: torque at least 2 x the limiter's maximum force at the horn lever; travel for the finger stroke from PARK to LOWER plus about 5 deg overtravel; body size for the cover; stall current within the servo rail and through the K1 NC contact (4.3). There is no back-drive and no holding requirement.

D-579 is met: the servo is powered for the lowering stroke and the return only, about 1 to 2 s per cycle, with no standing load. The standing load is now the holding magnet, energised whenever the zone is idle (4.3).

### 3.3 Fail-safe

There are two safe states, kept separate:

1. The arm: UP (D-657). With no magnet current the counterweight raises it from DOWN or any angle part-way, with the finger at PARK. Nothing can drive the arm down unless its servo is powered, and an arm's servo can be powered only while that arm's K1 is open, the keep-alive is made and the zone e-stop is not pressed. Proven with power removed by T1 (D-540). Residuals in 3.1.
2. The track: the arm section dead is the barrier (D-653, D-657). It is dead unless every element in its feed is energised for the right train.

Arm section feed. Both rails of the section are gapped. One rail is fed, in series: district feeder (a CSB1 output, live by decoded DCC per D-589), section fuse (rated below the relay contact rating, so a district short through the section cannot exceed the K contacts' rating; value UNVERIFIED), K1 NO pole 1, K2 NO pole 1, K3 NO pole 1, section rail. The other rail is joined to the matching district rail feeder. Every contact is normally open and closes only while its coil is energised. The feed district and its phase against the track on both sides of each section are UNVERIFIED; the loading entrance lies beside the reversing-section gap between hatch 2 and T-E, so the phase there must be checked against the reversing section's own switching.

Permit chain (feeds the K1, K2 and K3 coils), in series: +12 V, fuse, keep-alive G2R-2 pole 1 (fails off; J-1, system-review.md:2028-2034), zone e-stop NC pole 1 (3.5; card Q-new-3), then per arm the arm's hardware timer relay contact (3.5), then three branches:

1. K1 coil, low side to its own driver channel in package P3 (zone node pin).
2. K2 coil, low side to the output of an isolating optocoupler at the zone node board. The optocoupler's LED is driven over its own two-wire cable by a driver channel of the turnout node at that end of the siding (arm A: the entrance turnout's node; arm B: the far turnout's node). The two nodes share no ground: the opto keeps the turnout node's supply domain apart from the zone node's 12 V (D-397 islands). Opto part not chosen: output rated for the K2 coil current (about 40 mA, estimate) at 12 V, UNVERIFIED.
3. K3 coil between reed S3 (supply side) and reed S5 (ground side), each made only near the UP stop, with no node pin and no driver. S3 and S5 run in separate cables (check finding M2), so one short to ground or to +12 V bypasses one reed only.

Suppression (check finding B4). Each relay coil has its own diode directly across the coil at the coil. The magnet coil has a diode plus a zener in series directly across it for fast release (zener chosen so the driver output sees at most about 40 V, under the TBD62083APG's 50 V VOUT; part UNVERIFIED). The TBD62083APG COMMON pin (pin 10, the clamp-diode common) is left open on the coil packages P3 and P4, so no current can flow from one coil through a driver's internal clamp diode into another coil; on the lamp and emitter packages P1 and P2 COMMON is tied only to the unswitched 5 V lamp rail (part sheet: 'keep it at the lamp supply until checked'). COMMON is never tied to a switched node such as the permit chain after the timer or e-stop contact. Magnet and relay coils never share a package or a clamp net. Without this, with HOLD off and K1, K2 on (the state during every raise), current could flow from the magnet supply through the magnet coil, the HOLD output's clamp diode and COMMON into the K1 and K2 coils, and hold them at about 8 V after the timer or e-stop contact opened. T7 and T8 measure the K1, K2 and K3 coil voltages at zero in that state.

Driver packages (TBD62083APG, P-DIP18; four per zone node):

| Package | Channels used | COMMON |
|---|---|---|
| P1 | arm A: top red, bottom red, yellow lamps; three emitter enables; panel fault lamp (7) | 5 V lamp rail |
| P2 | arm B: three lamps; three emitter enables (6) | 5 V lamp rail |
| P3 | K1-A, K1-B coils (2) | open |
| P4 | HOLD-A, HOLD-B magnet coils (2, each about 0.2 A continuous) | open |

K1, K2 and HOLD are in three separate places (P3, the turnout node's driver, P4), so no single package fault holds all three. P4 runs two channels at about 0.2 A continuously; the part sheet gives 400 mA with one channel on at 25 C and 170 mA per channel with eight on at 50 % duty, and no figure for two on at 100 %. At R_on 3.25 ohm max, each channel dissipates about 0.13 W, against 1.47 W for the package at 25 C (TO p.3, p.5). Continuous rating with two on: UNVERIFIED; a discrete logic-level MOSFET per magnet is the fallback.

Magnet chain, separate: +12 V, fuse, keep-alive pole 1 (branched ahead of the e-stop), HOLD driver channel in P4 (node pin), magnet coil. It does not pass the zone e-stop (D-655) or the timer (the arm is already up when the timer runs, and the timer must not stop a person lowering it after a run-out).

Servo supply (check finding S2): +12 V, keep-alive pole 2, zone e-stop NC pole 2, servo rail regulator (one OKI-78SR per node), then per arm: that arm's K1 NC pole 2, that arm's high-side servo gate, that arm's servo. K1 NC2 is open whenever that arm's K1 is energised, and as a force-guided contact it cannot close while K1's NO poles are welded (true only for a relay built to the force-guided standard; family UNVERIFIED). The contact sees up to the servo's stall current, about 1 A at 5 V (estimate); its rating is UNVERIFIED. Arm A's section being fed does not block lowering arm B.

| Loss | Arm | Section |
|---|---|---|
| 12 V gone | rises (no magnet current) | dead (all coils off) |
| Node crash, hang, watchdog reset, brown-out at BOD 4.3 V (D-633) | rises (keep-alive opens the magnet chain) | dead (keep-alive opens the permit chain) |
| Zone e-stop | stays where it is (D-655) | dead; servo unpowered |
| Timer run-out | stays up (already up; not forced down) | dead, latched |
| Loss of a permission with a route set (frame stale, route cancelled, wrong or missing tag) | rises or stays up | dead |
| District dead (D-589), arm DOWN and no K relay closed | stays DOWN (magnet state held, D-655 precedence) | dead |
| Sensor contradiction, travel time-out, read-back mismatch, section live with any K open | rises or stays up | dead, FAULT latched |

Why each element can only kill the section. K1 and K2 are driven by two different processors through separate hardware, so one welded relay or one processor fault leaves the other to open the feed. K3 is fed only through two reeds made near UP, so the section cannot be fed with the arm away from UP unless both reeds fail made. The timer, keep-alive and e-stop open the coil feed of all three, and the open COMMON pins mean no coil can be fed by a sneak path around them. Each of K1, K2 and K3 has a force-guided NC read-back contact to its own zone node input; a relay found closed when commanded open is a weld: FAULT and lock-out. The section voltage sense (3.4) shows a section live with any K open, whatever the cause.

Relay form: force-guided (for example the Omron G7SA family; UNVERIFIED). K1 needs two NO and two NC (NO1 section feed, NO2 arm signal yellow lamp gate, NC1 read-back, NC2 servo supply interlock); K2 and K3 need at least two NO and one NC (NO1 section, NO2 yellow gate, NC1 read-back). The checker recalls the G7SA as 2a2b with a 6 A contact rating, which is below the DRV8874's 6 A minimum, 10 A typical trip (ex-csb1.toml); not verified. The section fuse above, or a family rated above 10 A, is required.

Pinch (D-482, D-535, D-646). The only closing motion is the lowering stroke: powered, at most 0.5 N static at the tip at every arm angle through the spring limiter, with the magnet energised only after DOWN is reached. A lowering that does not reach DOWN in 2 s faults; the finger returns to PARK and the counterweight lifts the blade off whatever is under it. With power cut the arm opens (residual 3.1 item 1 mid-stroke). The rise force is about 0.12 N, under the 5 N limit. T3 proves both.

Residual magnetism acts to keep the arm DOWN after release. The arm does not rise, there is no UP proof, K3 cannot be fed, and the section stays dead; the node sees S2 made 2 s after release and latches FAULT. The right train stops at the 439 or in the dead section; the cost is a nuisance stop. Countermeasures: the shim, and up torque at DOWN at least 3 x the measured residual torque (T5).

Signals on the same losses: the arm signal and the facing signal show 439 or are dark (3.6).

### 3.4 Proof

Per arm, six position sensors, each on its own body so no two circuits share a contact or an output (PA-42):

| Sensor | Type | Made when | Feeds |
|---|---|---|---|
| S1 UP | slotted optical interrupter, flag on the hub | beam made only within about 2 deg of the UP stop | node input |
| S2 DOWN | slotted optical interrupter | beam made only within about 2 deg of the DOWN stop | node input; the magnet is energised only with S2 made |
| S4 DOWN | slotted optical interrupter, separate body | as S2 | hardware timer trigger and reset gate; a separate Schmitt buffer gate in the timer circuit gives the node a copy, so a fault on the node side cannot change the timer's input |
| S3 UP | reed switch, NO, worked by its own small permanent magnet on the hub | near the UP stop; release at or above 70 deg (requirement; T6) | K3 coil, supply side |
| S5 UP | reed switch, NO, separate body and its own magnet, on the opposite side of the hub from S3, axis crossed at 90 deg to S3's | as S3 | K3 coil, ground side |
| S6 PARK | slotted optical interrupter, flag on the servo lever | finger lever against the PARK hard stop, clear of the hub pin's path | node input |

Plus per arm: an arm path beam across the track at the arm line, two arm-section beams spaced closer than the shortest vehicle (vehicle lengths UNVERIFIED), so no vehicle can stand in the section unseen, and a section voltage sense SV (check finding S6): a 6N137 with the same input network as the DCC tap (1 kohm 1 W series resistor, anti-parallel 1N4148; review/dcc-feed-to-nodes-2026-12-21.md item 6), across the two section rails, its output to a node pin-change input. The node counts DCC edges on SV: live with any of K1, K2, K3 read back open, or with the arm not authorised, is a latched FAULT and an alert; dead with all three closed is a FAULT too (the feed has failed). The sense draws about 11 to 15 mA from the section only when it is fed; the section is not in any BD20 loop (4.3), so this does not hold a detector at occupied.

Why reeds for K3. At UP the counterweight gives about 3.05 mN m, about 0.2 N at a 15 mm cam, less than a lever microswitch needs. The fail-down note's force rule stands: a gravity-worked switch needs operating force no more than half the force gravity gives at its cam. A reed switch needs no contact force from the arm, but each actuating magnet attracts nearby steel (the armature, the magnet core); the counterweight is brass and the blade PETG for this reason, and T2 measures the torque from the reed magnets and the holding magnet at every angle (UNVERIFIED). Reed contacts can stick made; there are two, and the node checks every cycle that K3's read-back is open whenever S1 shows not UP, and T6 tests each. Two reeds on one small hub could both be closed by one field source (the energised holding magnet at DOWN, the servo motor, a tool), so they are placed on opposite sides of the hub with crossed axes and separate magnets; whether one external magnet can still close both is UNVERIFIED and is tested in T6. A reed closes over a range of angle with hysteresis, so K3 proves 'near UP' within the reeds' measured window; S1 gives the 2 deg proof in firmware, and the reed window is required to lie above 70 deg, where the blade still clears the can (3.1).

The optical sensors are read as 'beam made = position', so a dead LED, a broken wire or lost sensor power reads NOT AT POSITION (D-265 pattern; D-001).

Node states:

| S1 UP | S2 DOWN | S6 PARK | Magnet | State | Arm signal |
|---|---|---|---|---|---|
| no | yes | yes | on | DOWN (held) | 439 |
| no | no | yes | off, within 2 s of release | RISING | 439 |
| yes | no | yes | off | UP | 436 only with every need in 3.5 met and K1, K2, K3 closed; else 439 |
| any | no | no | off, within 2 s of LOWER | LOWERING | 439 |
| no | yes | no | on, within 1 s of PARK | PARKING | 439 |
| no | no | any | any, past the time | UNKNOWN, FAULT | 439 |
| yes | yes | any | any | FAULT | 439 |
| any | yes | yes | off, more than 2 s after release | FAULT (failed to rise: residual, binding, counterweight, a hand) | 439 |
| yes | no | any | on, or no release since DOWN | FAULT (magnet failed, or lifted by hand) | 439 |
| any | any | no | outside a lowering | FAULT (finger out of PARK) | 439 |
| any | any | any | read-back mismatch, S2 and S4 copy disagree, SV mismatch, timer latched | FAULT | 439 |
| any | any | any | e-stop status pressed, or district dead, during a lowering or with the arm DOWN | E-STOP HOLD: magnet state held as it is, servo unpowered by hardware; FAULT latched if it was during a lowering | 439 |

On FAULT the node keeps K1 off (and its frame shows FAULT, on which the turnout node drops K2), then:

1. If the e-stop status shows pressed, or the district went dead with the arm DOWN and no K relay closed, it holds the magnet state as it is (D-655 precedence) and does not try the servo.
2. Otherwise it removes magnet current (arm up), turns the arm's servo gate on once only to return the finger to PARK if S6 is not made (a release movement), then gate off; if S6 still is not made it alerts that the arm may be held part-way.

Plausibility on every move (16 CFR 1211.7(b)(7)(i) principle, wall-hatches.md:146-148): on a rise S2 breaks and S1 makes within 2 s of release; on a lowering S1 breaks and S2 makes within 2 s; on parking S6 makes within 1 s.

Hardware proof. The section is fed only when K1, K2 and K3 are all closed, which needs: the permit chain healthy (12 V, keep-alive made, e-stop not pressed, timer not run out); the zone node sinking K1; the turnout node at that end sinking K2 through the opto on its own checks (3.5); and both reeds S3 and S5 made near UP. The zone node drives K1 only with S1 showing UP, S2 and the S4 copy not DOWN, S6 at PARK, SV dead before the feed, and every raise need in 3.5 met.

The zone node sends a CAN frame about every 0.5 s to the turnout nodes (the Pi listens; D-400): per arm the state, section fed (K1, K2, K3 read-back closed and SV live), section beams state, zone reader result, authorised route id and loco address, timer state and FAULT. A frame older than 2.5 s counts as not proven (#263 3.4 freshness).

Power-up: no motion. Every arm is up (it rose when power was lost). Each timer comes up latched. The zone stays in a latched 'power-up' FAULT until a person at the zone looks at each arm and presses LOWER, then RESET (3.5; card Q-new-1). No raise until the Pi has confirmed train state (D-510 (2)).

### 3.5 Interlock

Command path. EX-RAIL requests the raise as a step of the beer route for loco L, as a DCC accessory command on the district bus, received by the zone node on its own 6N137 tap (D-228, D-412; 4.1) and by the turnout node at that end on its tap. In normal running the lowering is also started by EX-RAIL, as a LOWER accessory command after the route releases; the node makes the stroke only if the lowering conditions below hold. For a hand-driven beer run (D-648) the Pi Throttle drive asks the CSB1 to set and lock the beer route for L, and the raise request still comes from EX-RAIL on the CSB1 (the Pi authorises and never actuates, CLAUDE.md). No EX-RAIL path for a non-turnout accessory on a node exists yet, and no Pi Throttle route request exists (#263 3.9): both UNVERIFIED.

Identity path (check finding B2). The Pi does not write CAN frames (D-400 (2), (3); system-review.md:697). The Pi's identity confirmation reaches the nodes the way 'lined' does (D-249, D-587): the Pi sets an EX-RAIL latch on the CSB1 ('zone Z, arm A, L at the approach'), which expires on its own (D-400 (1)); while the latch is set and the route for L is set and locked, EX-RAIL sends an identity accessory packet for that arm at least every 1 s; the zone node and the turnout node each treat it as expired 2.5 s after the last packet. UNVERIFIED: the EX-RAIL opcodes for a latch with expiry and for a repeated accessory packet; the refresh rate DCC-EX can sustain beside normal traffic; and the expiry logic at the node.

Raise needs at the zone node (drive K1), all true, fresh and from commissioned sources; unknown or stale counts as false (D-001):

1. RAISE request for this arm, received on the node's own DCC tap, from a route set and locked for loco L: an EX-RAIL beer route whose SENDLOCO is L (myAutomation.ino:108-119; link_routes.py:154-176), or the beer route set for a Pi Throttle drive of L (D-648).
2. Identity packet for this arm fresh (refreshed at least every 1 s, expiring at 2.5 s), sent by EX-RAIL only while the Pi's CSB1 latch holds. The Pi sets the latch only if a commissioned reader at the approach has read L's own tag (occupancy.py:35-52; not inferred label copying, link_layout.py:505-525), the approach block is occupied by exactly that one labelled train, the roster tag maps to the route's loco, and the beer run for L is in progress.
3. Route through this arm set and locked; the turnout at this end proven and locked by a fresh CAN frame from its node (#263 3.5).
4. Siding beyond the arm known clear per SI-1 (cror-signals.md:367-370): siding BD20 fresh and CLEAR (D-587), spot IRs clear after their per-beam tests (D-517 DR3 (a)); for loading, elevator BOTTOM and its cut-out powered (D-265, D-506); for unloading, plates open and proven clear and the not-home hold clear (D-511). For a departure through the exit-end arm: the siding occupied only by L, and the block beyond the arm clear.
5. Arm path beam CLEAR and both arm-section beams CLEAR after this cycle's self-test (emitter off must read broken; 16 CFR 1211.8(c), wall-hatches.md:73, :82); the arm's zone reader has read no tag in the last 2 s; SV reads the section dead. No vehicle may stand in a section that is about to be fed (fault 24).
6. Arm DOWN proven (S2 and the S4 copy), S6 at PARK, K1, K2 and K3 read-backs open, timer armed and not latched, no FAULT latched.
7. District live on decoded DCC at the node's own tap (D-412, D-589), permit chain sense healthy, keep-alive healthy, zone e-stop not pressed.
8. No servo moving on this node.
9. For a hand-driven run: the Pi Throttle is the only throttle driving L (D-635) and its cap for the approach block is in force (D-626).

K2 needs at the turnout node at that end (check finding B1), all true and fresh; the turnout node's firmware decides on its own inputs:

1. RAISE request and identity packet for this arm fresh on the turnout node's own DCC tap (same packets as needs 1 and 2, read by separate hardware).
2. Its own point contacts prove the turnout lined for the siding, and the turnout is locked against throws.
3. Its own foul IR beams clear.
4. District live at its own tap.
5. Zone frame fresh, showing this arm UP, K3 read back closed, no FAULT and the zone reader result not 'wrong or missing'.

The turnout node drops K2 at once if any of these fails. Turnout node pins, driver channel, cable and firmware for K2 are not designed: UNVERIFIED (the item J turnout node pin budget must be checked).

Turnout lock both ways (check finding S5). The turnout node refuses a throw, and holds its signals at 439, while the zone frame shows the arm section fed, a section beam broken, a zone route set or locked through that turnout, or while the zone frame is stale (unknown counts as occupied, D-001), in addition to its own IR foul check. The zone node refuses a raise unless the turnout frame shows the turnout proven and locked. The lock does not key on 'arm DOWN' as the fail-down note did: an arm up from a fault leaves its section dead and, with the section beams clear, must not block the turnout, which is on the main. This rule is a change to #263's turnout checks.

Sequence:

1. Arm DOWN, section dead, arm signal 439, facing signal 439.
2. All needs met: the zone node removes magnet current; the arm rises; S1 UP within 2 s; the reeds feed K3. The timer starts when S4 leaves DOWN.
3. The zone node energises K1; the turnout node, seeing the zone frame show UP and its own needs met, energises K2; read-backs show K1, K2 and K3 closed and SV shows the section live: the section is fed.
4. The zone node lights yellow (arm signal 436) and reports UP-authorised; the turnout node may show 438 if its own needs are met (3.6).
5. The train moves only on a fresh proceed (D-626), at creep (D-517 DR6), or by hand under the cap (D-635).
6. When the train enters the arm section (first section beam broken), the zone node puts the arm signal to 439 and opens the read window.
7. Zone reader check (check finding S10). The zone reader, near the outer end of the section, must read L within the read window (until the second section beam breaks, or T_READ from the first beam break, whichever is first; T_READ from T14 and T15). A read of L confirms the train: K1 and K2 stay closed until it is past the arm. A read of any other tag, or no read of L within the window, makes the section dead at once (the zone node drops K1; its frame shows 'wrong or missing', on which the turnout node drops K2), leaves the arm up and latches FAULT; the train stops in the section. So the section stays fed past the reader only after two separate reads of L, the Pi-side approach read and the zone node's own. The right train with a missed read is stopped in the section: a nuisance, not a hazard. The section length must cover the read window plus the stopping distance (T15).
8. Section dead (K1, K2 off) after the train is past the arm: arm path beam broken then clear, both section beams clear, each held clear for T_CLEAR. T_CLEAR is a firmware time check, not proof (D-222; wall-hatches.md:125-127).
9. Lowering (3.2), on EX-RAIL's LOWER command, after all of: section dead by read-back and by SV; approach locking released (cror-signals.md:345-351); train spotted (far IR FOULED, BD20 OCCUPIED, own tag read, speed 0; beer-delivery-runs.md:102-116); arm path beam and section beams clear for T_CLEAR.

D-656 timer under fail-up. The timer starts when S4 leaves DOWN (step 2) and re-arms by itself only when S4 shows DOWN again before run-out. 60 s must cover steps 2 to 8 for the longest beer train at creep, checked against the D-644 measurements. If the arm is not back at DOWN by 60 s, the timer opens its relay contact in the permit chain: K1, K2 and K3 drop, the section dies, and the timer latches. A firmware that lowers and raises again to re-arm the timer cannot keep a section fed: each lowering needs K1 open (the K1 NC interlock in the servo feed), and each new feed needs K2 from the turnout node on fresh EX-RAIL packets. Because the arm fails up, a run-out cannot force the arm down and does not try to: the arm stays up, and the run-out's effect is the dead section and the latch. A train still in the section at run-out stops there (a nuisance, prevented by sizing T_max). After a run-out the node refuses every raise and every lowering until a person at the zone:

1. Checks the arm and the arm section by eye.
2. Presses LOWER, a node input. The node then makes one lowering stroke, only with the section dead by read-back and by SV and the arm path and section beams clear. (A local motion command by a person: card Q-new-6.)
3. Presses RESET, wired to the timer circuit, which accepts it only with S4 showing DOWN.

This meets D-656 as written ('after checking the arm reads down').

Timer circuit levels (check finding M3 (d)). The timer logic runs on the 5 V sensor rail and takes S4 (a 5 V output) through a Schmitt buffer gate. Its output is a small relay whose coil the timer holds energised while armed and not run out; the relay's NO contact is the timer contact in the 12 V permit chain, so loss of the timer's supply opens the chain. A second contact of the same relay, with a pull-up to 5 V, is the status read-back to a 5 V node pin. The latch powers up in the run-out state. Circuit, relay and levels UNVERIFIED (not designed).

D-655 e-stop (check finding S4). The zone e-stop (ES1, ES2) opens the permit chain and the servo supply, not the magnet chain. While the e-stop status input shows pressed, or the district went dead with the arm DOWN and no K relay closed, the node holds the magnet state as it is and makes no move. A raised arm stays up (no magnet current, and the servo cannot run); a lowered arm stays down (the magnet is still fed); an arm already rising when the e-stop is pressed continues to UP (no magnet current; the counterweight is not stopped by the e-stop); an arm part-way through a lowering stops with the servo unpowered (residual, 3.1). The section goes dead. After release the node does not resume: the zone needs a fresh set with every raise need, and a lowering interrupted by the e-stop is a latched FAULT. Opening the section on a zone e-stop is Ron's reading of D-509 (each station's e-stop removes that station's power) with D-655 (the arm does not move): card Q-new-3.

Master e-stop. D-509: the master e-stop drops track and station power. If the zone node's GST40A12 is on a circuit the master e-stop drops, every arm goes up on the master e-stop, against D-655. Requirement: the zone node's 12 V is not switched by the master e-stop; the master e-stop makes the arm sections dead by dropping track power, and the node holds each arm where it is (district dead, above). Whether the D-509 loop allows this is not designed: card Q-new-3.

D-648 hand-driven run. A hand-driven beer run raises the arm on needs 1 to 9 above and the K2 needs, the same proof as an automatic run. The Pi caps the speed to zero approaching a 439 at the facing signal or the arm signal (D-635, cror-signals.md:456-471); the Pi reads the arm signal's aspect from the zone frame it hears on CAN (listen-only; UNVERIFIED path, #263 3.9). A hand drive that passes a 439 meets the dead section.

Immediate stop with a route requested or set: section dead (K1 off; K2 off by the turnout node on the zone frame or on its own needs), magnet current removed (the arm rises or stays up), servo gate off after one PARK return if needed. Causes: identity packet or turnout frame stale beyond 2.5 s or contradicting; route cancelled or unlocked; sensor contradiction or travel time-out; read-back mismatch; SV mismatch; a wrong or missing tag in the read window; the watchdog. Exception (D-655 precedence): with the e-stop status pressed, or the district dead with the arm DOWN and no K relay closed, the magnet state is held. A loss with the right train under the arm leaves the arm up and the train stopped in or past the section; nothing lands on it (D-657 amends D-650).

Idle zone and CAN. With no route requested, the arm DOWN and the section dead, a stale frame is not a loss of any proof the idle zone relies on: the arm stays down, the section stays dead, and no raise is possible until frames are fresh. This is Ron's reading of D-657 'any loss of power or proof'; card Q-new-1 asks the owner to confirm it.

Fault handling. On FAULT the node makes the section dead, lets the arm rise (except under the e-stop hold above), holds both signals at 439, reports on CAN, refuses every raise and lowering, and does not resume by itself, by power cycle or from the dashboard. A person clears it at the zone after looking at the arm: LOWER, then RESET if the timer latched (D-413 no automatic resume).

### 3.6 Zone-entrance signal and arm signal

The facing signal at each siding turnout stays the zone-entrance signal and shows only 439 or 438 (D-649). Changes to #263 and #264:

1. Need 11, revised for fail-up: 'arm section fed for this route and loco with the arm proven UP, by a fresh zone frame (2.5 s) showing K1, K2 and K3 read-back closed, SV live and S1 UP', added to SI-1 and SI-3 (cror-signals.md:367-375) and to the node checks in 4.3 (cror-signals.md:536-552). The turnout node that checks need 11 is the same node that drives K2.
2. The turnout lock rule of 3.5 (refuse a throw and hold 439 while a section beam is broken or the zone frame is stale).
3. The 435 dead-end row (cror-signals.md:305-316) is struck for signals into a beer siding.

Arm signal (D-649). One per arm, at the approach end of its arm section, facing trains approaching that arm from outside the siding; driven by the zone node. D-649 reads 'at the arm ... beside the arm'; the position here differs (3.1) and is on card Q-new-2. Form: a two-head dwarf, heads in line, using #263's CROR dwarf forms: 439 Stop = R/R, 436 Restricting = R/Y (cror-signals.md:111, :114). Three LEDs: top red, bottom red, bottom yellow.

Hardware gate on proceed. The yellow LED is fed: +5 V, K1 NO pole 2, K2 NO pole 2, K3 NO pole 2, resistor, LED, driver channel in P1 or P2 (node pin). Yellow can light only while the section is fed with the arm near UP and both nodes agreeing. Every fault opens at least one of K1, K2 and K3 (most open all three through the permit chain), which darkens yellow whatever the zone node's pins do. The node also turns yellow off whenever it is not in the full UP-authorised state.

| Arm and interlock state | Arm | Section | Arm signal | Facing signal |
|---|---|---|---|---|
| Idle, no request | DOWN | dead | 439 (R/R) | 439 |
| Request, any need missing or stale | DOWN | dead | 439 | 439 |
| RISING, or UP before K1, K2, K3 read back closed | rising or UP | dead | 439 | 439 |
| UP-authorised: every need met, K1, K2, K3 closed, SV live | UP | fed | 436 (R/Y) | 438 if #263 needs 1 to 8, SI-1 and need 11 are met |
| Train entered the section, L read | UP | fed | 439 | 439 (approach locking) |
| Train entered, wrong or missing read | UP | dead | 439 | 439 |
| Train past; section dead; lowering | lowering | dead | 439 | 439 |
| UP from a fault: FAULT, timer run-out, e-stop with the arm up | UP | dead | 439 (R/R); yellow dark by hardware | 439 (frame shows FAULT, or stale) |
| Node or lamp power lost | UP | dead | dark = Stop (CROR 27(a), cror-signals.md:165-173) | 439 (stale frame) |

Up for the right train against up from a fault: up for the right train shows R/Y only while the section is fed for it; up from a fault shows R/R or is dark, never yellow. A person at the zone tells them apart by the aspect and the fault lamp on the zone panel (4.1); the dashboard shows the zone frame. CROR has no fault aspect, so the signal itself shows none.

Why 436 and not 438 at the arm. 438 on a dwarf is R/fR, which differs from 439 only by flashing, and a relay gate on a flashing lamp is harder to make fail-safe; 436's yellow lamp is a separate lamp gated by contacts. 436 means proceed at Restricted speed, which fits a creep entry to the spot marker (D-517 DR6). #263 says its table never produces 436 (cror-signals.md:316); the arm signal needs that exception. Card Q-new-2.

Exit moves. A train leaving through an arm passes it from inside, behind the arm signal, and is governed by #263's siding-leg (exit) signal at that turnout (SI-2, SI-3, cror-signals.md:371-375): 439 while loading or unloading, and 438 Leave Siding only with the exit-side arm UP-authorised and its section fed for the same train.

Independence. The zone node alone cannot produce 438 at the facing signal: the turnout node needs its own checks and the Pi's SI-1 latch as well as the zone frame. The zone node alone cannot feed a section: K2 needs the turnout node. The arm signal's yellow needs the zone node and all three relays.

431, 434, 405, 409 and 411 cannot appear into a stub siding on a diverging route (cror-signals.md:545-546, :551).

### 3.7 Track centres

Decided by D-643: about 61 mm at both zones, from the fail-down note's rule (blade reach past siding centre + can half-width on the main + 3 mm margin, for a 25 mm reach and a 66 mm can), checked against the D-644 measurements before track is laid. Fail-up and the longer blade do not change the DOWN reach (95 - 70 = 25 mm). The counterweight tail swings on the far side of the pivot, away from the main, inside the cover.

### 3.8 What was taken from the earlier proposals

| From | Item |
|---|---|
| A | One-way finger that can only push, now the lowering drive (spring-limited); fail-to-release hold magnet (A's named fallback), now holding DOWN |
| A | The force rule for any gravity-worked switch (here met by reeds and optical sensors) |
| A | SIG held low through a series resistor whenever the servo gate is off, with a back-feed test |
| A | The non-retriggerable hardware timer armed when DOWN breaks, now in the permit chain |
| B | Turnout lock both ways (now keyed on section dead, section beams clear, fresh frame and no zone route) |
| B | FAULT cleared only by a person at the zone |
| B | State table format; T_CLEAR marked as a firmware time check only |
| B | Catch or raised edge at each arm (D-641) |
| C | Dead arm section with K1, K2 and K3; zone node per siding; zone reader at the arm section |

Not taken: an arm fixed to the servo spline (needs unrecorded back-drive to fail up); a servo powered for the whole idle period to hold the arm down (a standing load against D-579, and no fail-up without back-drive).

## 4. Parts, pins and power per zone node

One zone node per beer siding (D-652), serving arm A (entrance end) and arm B (far end) (D-651), with a zone reader in each arm section. Under D-642 the oval's north bypass gets the same node once its spots are chosen.

### 4.1 Parts per arm and per zone node

| Part | Qty | Role | D-527 status | Check needed |
|---|---|---|---|---|
| Hobby servo, three-wire (servo-hobby.toml, PR #268 head d253a56 only; not on main) | 1 per arm | Lowering stroke and return to PARK only | UNVERIFIED | Model (D-645), supply, stall current, pulse timing, torque at the horn lever, body size, SIG input type, behaviour powered without pulses, unpowered back-drive |
| 12 V holding electromagnet, model not chosen | 1 per arm | Holds the arm DOWN while energised | UNVERIFIED | Hold about 2.4 N at contact through the shim; coil current (0.2 A assumed); continuous duty rating; coil and cover temperature; residual force; release time with diode and zener; force at small gaps |
| Steel armature on hub lever, non-magnetic shim | 1 per arm | Magnet target; limits residual stick | UNVERIFIED | Material, flatness, shim thickness (T5) |
| Counterweight, about 50 g, brass, fixed in the hub | 1 per arm | Raises the arm with no power | UNVERIFIED | Mass and radius from T2; fixing that cannot come apart on its own |
| Blade (PETG), hub, pivot bracket, 2 mm brass pin and bushing, UP, DOWN and PARK stops, two silicone bumpers, guard cover (printed PETG) | 1 set per arm | Arm, damping, pinch guard | UNVERIFIED | Drawn from the D-644 measurements; pivot friction (T2); blade compliance (T3); PETG near a continuously energised coil |
| Lowering finger: horn lever, preloaded torsion spring limiter, hub pin | 1 set per arm | One-way, force-limited lowering | UNVERIFIED | Spring torque at the hub about 30 to 36 mN m over 80 deg; tip force at most 0.5 N at every blocked angle (T3) |
| Slotted optical interrupter (S1, S2, S4, S6), model not chosen | 4 per arm | UP, DOWN and PARK to the node; DOWN to the timer | UNVERIFIED | LED current, output type, slot width for the flag, response; 'beam made = position' wiring |
| Reed switch, NO, with actuating magnet (S3, S5), model not chosen | 2 per arm | UP proof in the K3 coil feed, opposite sides of the hub, crossed axes | UNVERIFIED | Contact rating at the K3 coil current at 12 V with diode suppression; operate and release angles (release at or above 70 deg); weld behaviour; clear of the holding magnet's field; torque from the magnets on nearby steel |
| Force-guided relay K1, 2 NO + 2 NC, 12 V coil (for example the Omron G7SA family) | 1 per arm | Section feed, yellow gate, read-back, servo interlock | UNVERIFIED | Form available in the family; coil current; contact rating against the district short-circuit current (DRV8874 trip 6 A min, 10 A typ, ex-csb1.toml) or the section fuse; minimum switching load for the yellow lamp circuit (about 15 mA at 5 V) on power contacts; NC2 rating at about 1 A servo stall |
| Force-guided relays K2, K3, at least 2 NO + 1 NC, 12 V coil | 2 per arm | Section feed, yellow gate, read-back | UNVERIFIED | As K1; K3 coil current within the reed rating |
| Isolating optocoupler for the K2 coil (LED side from the turnout node, output side sinks the K2 coil), model not chosen | 1 per arm | Lets the turnout node drive K2 across supply domains | UNVERIFIED | Output current at least the K2 coil current at 12 V; LED current from a turnout node driver channel; isolation; cable and connector to the turnout node |
| Section fuse | 1 per arm | Limits district short current through K1 to K3 contacts | UNVERIFIED | Rating below the K contact rating and above the section's running current |
| Section voltage sense SV: 6N137, 1 kohm 1 W resistor, anti-parallel 1N4148, 1 kohm pull-up, 0.1 uF (hardware/parts/optocoupler-6n137.toml; review/dcc-feed-to-nodes-2026-12-21.md item 6) | 1 per arm | Section live or dead to the node | 6N137 part file on main (candidate); circuit UNVERIFIED | Maker; VCC 4.5 to 5.5 V; input current 11 to 15 mA at the track voltage; isolation from node ground; edge counting on a pin-change input |
| DCC tap: 6N137 with the same input network | 1 per zone node | RAISE, LOWER and identity packets; district live (D-412, D-589) | as SV | Tap on the district bus upstream of every BD20 sense loop, at the far end of the bus; track side kept apart from node, CAN and 12 V grounds (dcc-feed note items 33 and 36); phase check; NmraDcc library and its timer and interrupt use on the Mega |
| Non-retriggerable hardware timer, latching, relay output, manual reset gated by S4, comes up latched at power-up; circuit not designed | 1 per arm | Bounds each raise to 60 s (D-656) | UNVERIFIED | Trigger on S4 leaving DOWN through a Schmitt buffer; ignores command edges; relay contact rating at the permit chain current (about 0.12 A per arm); status contact to a 5 V pin |
| Schmitt buffer for the S4 copy (hex buffer, model not chosen) | 1 gate per arm | S4 to the node without loading the timer input | UNVERIFIED | Part, 5 V supply |
| AND gates for the 38 kHz carrier (quad 2-input AND, model not chosen) | 2 packages per zone node (6 gates used) | Each emitter's driver input = carrier AND enable | UNVERIFIED | Part, propagation delay, 5 V supply |
| Zone panel: LOWER push-button, RESET push-button, fault lamp | 1 per zone node | Person's clearing at the zone (3.5) | UNVERIFIED | Parts not chosen; RESET wired to both timers, each gated by its own S4 |
| Servo power gate, high-side switch | 1 per arm | D-579 per-move supply, after that arm's K1 NC2 | UNVERIFIED | SWITCH_PARTS empty (cirkitt_turnout.py:71 at 550d2a6); logic-level drive; off at reset with a pull-down |
| Coil, lamp and emitter drivers: TBD62083APG (P-DIP18), four packages P1 to P4 (17 channels used of 32) | 4 per zone node | 3.3 table | input side and pins verified (review/part-sheets-item-j/toshiba-tbd62083apg.toml); loads UNVERIFIED | COMMON open on P3 and P4, at the 5 V lamp rail on P1 and P2; continuous current with two magnet channels on in P4; external diode at every coil |
| Arm path beam: TSSP4038 receiver and TSAL6200 emitter (D-416) | 1 pair per arm | Nothing under the arm | UNVERIFIED | No TSAL6200 part sheet in the repo; 20 mA each is an estimate; mounting; per-cycle test |
| Arm-section beams, same parts | 2 pairs per arm | No vehicle in the section, spaced closer than the shortest vehicle | UNVERIFIED | Vehicle lengths (D-644); mounting |
| Elechouse PN532 V3 zone readers on Serial1 and Serial2 (HSU) | 2 per zone node | Identity in each arm section | UNVERIFIED | 181 mA worst case each; VCC 3.3 to 5 V and 5 V TTL on UART (part sheet, EH p.2, p.3; shifter schematic not read); HSU baud tolerance at 115200 (Mega 117,647 baud, bench check); header order from the silkscreen (review/part-sheets-item-j/elechouse-pn532-v3.toml); read range through roadbed; fields alternated on this node and checked against nearby approach readers on the turnout nodes (D-409 (1)) |
| Arm signal: two-head dwarf, top red, bottom red, bottom yellow LEDs | 1 per arm | 439 and 436 (3.6) | UNVERIFIED | Head parts (the turnout-signal 3D parts in hardware/3d/turnout-signal may adapt, not checked); LED forward voltage and current |
| Arduino Mega 2560 Rev3 | 1 per zone node | Zone node | verified part file (`hardware/parts/arduino-mega-2560.toml` on main: 20 mA per pin, port-group limits, D9 TIMER2B, D10 TIMER2A, D16 to D19 Serial2 and Serial1, D50 to D53 SPI, 5V pin fed directly bypasses the LD1117); pin map UNVERIFIED | Zone-node pin map and Cirkitt check; BOD 4.3 V fuse (D-633); logic OKI feeds the 5V pin (so the LD1117 is bypassed); flashed on the bench only with 12 V, DCC tap, SV inputs and CAN unplugged (D-439), since 5 V on the 5V pin with USB plugged in runs in parallel with the USB 5 V (part file note) |
| MCP2515 and ISO1042 CAN interface | 1 per zone node | Frames to the turnout nodes; the Pi listens | UNVERIFIED for this node | Same parts as the turnout node (JQ-10 (a)); node id (J-6) and link spec (D-545) not assigned |
| Omron G2R-2 DC5 keep-alive relay | 1 per zone node | Opens the magnet chain, the permit chain (pole 1) and the servo supply (pole 2) when the node stops | verified (review/part-sheets-item-j/omron-g2r-2-dc5.toml): 5 V coil, 106 mA, on the logic rail; contacts 5 A at 30 VDC resistive, 3 A at 30 VDC inductive (L/R 7 ms) | Pole 1 switches magnet and relay coils, so the inductive figure applies; watchdog drive not drawn for this node (J-1 pattern, 2N7000 low side) |
| Murata OKI-78SR-5/1.5 | 3 per zone node | Logic rail; sensor and lamp rail; servo rail behind keep-alive and e-stop | verified 1.5 A rated, 1.2 A derated (system-review.md:1361, :1994-2003) | Budget below is an estimate |
| MEAN WELL GST40A12-P1J | 1 per zone node | Zone node 12 V (D-652) | verified datasheet read (system-review.md:1399) | Not in any 12 V plan (PA-40); not on a circuit the master e-stop drops (card Q-new-3); purchase needs a card when priced (D-596, D-652) |
| Zone e-stop contacts (ES1, ES2) | 2 NC poles per zone, plus a status contact | Permit chain, servo supply, node status input (3.5) | UNVERIFIED | Spare poles and rating; D-509 loop not designed; card Q-new-3 |
| Rail gaps (insulated joiners, both rails, both ends) and feeders for each arm section | 1 set per arm | Dead section in front of the arm | UNVERIFIED | Length from T15; feed district and phase; owner approval of the track wiring (D-506, D-653) |
| Connectors and wire (servo, sensor, relay, magnet, lamp leads, feeders, K2 cable to each turnout node) | all | Arm housings, panel and turnout nodes to zone node | UNVERIFIED | None chosen; mating, current and length end to end; the K2 cable is separate from the Cat5e (D-412: the Cat5e is for CAN only) |

### 4.2 Pins per zone node

Avoid D0 and D1 (reserved, D-439), D13 (LED buffer, arduino-mega-2560.toml:23; bootloader use per K-9, UNVERIFIED), D20 and D21 (10 kohm pull-ups, arduino-mega-2560.toml:23). That leaves 65 of the Mega's 70 pins (D0 to D53, A0 to A15).

| Function | Per arm | Two-arm zone |
|---|---|---|
| Servo SIG (Servo library) | 1 | 2 |
| Servo gate | 1 | 2 |
| HOLD (magnet driver, P4) | 1 | 2 |
| K1 drive (P3); K2 is driven by the turnout node | 1 | 2 |
| S1 UP, S2 DOWN, S6 PARK inputs | 3 | 6 |
| S4 copy from the timer circuit's buffer | 1 | 2 |
| K1, K2, K3 read-back inputs | 3 | 6 |
| Timer status read-back | 1 | 2 |
| Arm path beam and two section beams: receivers in | 3 | 6 |
| Arm path beam and two section beams: emitter enables (to the AND gates) | 3 | 6 |
| Arm signal drivers: top red, bottom red, bottom yellow | 3 | 6 |
| Section voltage sense SV (pin-change input; A8 and A9, PCINT16 and PCINT17, proposed) | 1 | 2 |
| Node: zone readers on Serial1 (D18, D19) and Serial2 (D16, D17) | | 4 |
| Node: CAN (SPI D50 to D53, plus MCP2515 INT on D2, INT4) | | 5 |
| Node: DCC tap input on D3 (INT5) | | 1 |
| Node: keep-alive watchdog out, permit-chain sense, e-stop status | | 3 |
| Node: LOWER button in, panel fault lamp out | | 2 |
| Node: 38 kHz carrier (D9 or D10, Timer2 per the part file) | | 1 |
| Total | 22 | 60 of 65 |

Five pins spare. The D-635 stop-point sensors before each arm signal would need about two more per arm (64 of 65, one spare); the margin is thin, so the D-635 design may place them on the turnout node instead. D13, D20 and D21 are not needed. D2 and D3 are the only free external-interrupt pins (D18 and D19 are Serial1, D20 and D21 avoided); whether NmraDcc on the Mega works on INT5 is UNVERIFIED. All lamp, coil and emitter loads go through driver channels, so no pin approaches the 20 mA per-pin or port-group limits in the part file. The Servo library's timer use on the Mega was not read (general knowledge: Timer5 first, which disables PWM on D44 to D46 and leaves Timer2 on D9 and D10 free): UNVERIFIED. The pin map is drawn and checked in Cirkitt before any build. The turnout node needs one more output and one more driver channel per arm it serves, for the K2 opto LED: UNVERIFIED against its pin budget.

Driver channels: per arm K1 (P3), HOLD (P4), three lamps and three emitter enables (P1 or P2); plus the panel fault lamp: 17 channels in four packages (3.3 table). The 38 kHz carrier from D9 or D10 and each emitter enable pin go to a 2-input AND gate whose output drives that emitter's driver channel input, so an emitter is on only with the carrier running and its enable high, and the self-test turns one emitter off by its enable.

### 4.3 Power per zone node (estimates; no model chosen, all UNVERIFIED except where a part sheet is named)

| Load | Current | Power at 12 V |
|---|---|---|
| Logic rail (OKI 1): Mega and CAN about 0.3 A, two PN532 at 0.18 A each, keep-alive G2R-2 coil 0.106 A (part sheet) | about 0.77 A at 5 V | about 4.5 W (85 % buck efficiency assumed, system-review.md:2009) |
| Sensor and lamp rail (OKI 2): 8 optical interrupters about 0.16 A, 6 IR emitters about 0.12 A, receivers, 2 lit LEDs per arm signal about 0.06 A, panel lamp, three 6N137 output sides about 0.06 A, buffers and gates | about 0.42 A at 5 V | about 2.5 W |
| Servo rail (OKI 3): one stall at a time, about 1.0 A estimate | 1.0 A at 5 V | about 5.9 W, brief |
| Holding magnets, two arms, about 0.2 A each at 12 V | 0.4 A | 4.8 W, standing whenever the zone is idle |
| Relay coils: K1, K2, K3 per arm about 40 mA each (both arms at once, worst case; K2 coils are in the zone node's permit chain, sunk by the turnout node's opto) | about 0.24 A | 2.9 W (only during a passage) |
| Two timer circuits including their output relays | about 0.04 A | 0.5 W |
| Worst case | about 1.75 A at 12 V | about 21 W |
| Idle (arms held down, no passage, no stroke) | about 1.0 A at 12 V | about 12 W |

The GST40A12 (40 W, 3.34 A) runs at about 53 % worst case. Two zone nodes on one GST40A12 would be about 42 W, over its rating: one per node (D-652). OKI loads: logic about 64 %, sensors about 35 %, servo about 83 % of the 1.2 A derated figure; two servo stalls at once would exceed the servo rail, so the firmware moves one servo at a time (need 8). G2R-2 pole currents: pole 1 about 0.7 A (magnets, coils, timers), an inductive load against the 3 A at 30 VDC (L/R 7 ms) inductive rating; pole 2 about 0.5 A (servo regulator input), against 5 A resistive. The section feed current passes the K contacts and the section fuse, not the zone node's supply.

The magnets are the main change: in the fail-down note they were energised only while an arm was up; now they are energised whenever a zone is idle, which is most of the day. Their continuous duty rating and the temperature inside the PETG cover are checks before a model is chosen (T5, T12). The hold needed is small (about 0.8 N), so a magnet well below the fail-down note's 20 mm size may suit and draw less.

DCC path per arm: district feeder, section fuse, K1 NO1, K2 NO1, K3 NO1, arm section (one rail; the other rail joined to the district). The arm section is outside every BD20 loop, so its occupancy comes from the two section beams, the zone reader and the turnout node's stale-frame rule (D-506 design points). A BD20 loop on the section is not used (section 10, S5).

## 5. Single faults and how each is caught

| No. | Fault | Effect | Caught by, and result |
|---|---|---|---|
| 1 | 12 V to the zone node lost (supply, fuse, connector) | Magnets, coils, servo and logic unpowered | Arms rise (counterweight); K1, K2, K3 open: sections dead; arm signals dark; facing signals 439 on stale frames within 2.5 s. On return: power-up latched (3.4). Safe. |
| 2 | Servo power lost (servo regulator, gate failed off, K1 NC, e-stop) while idle or while UP | None at once | The servo has no part in the hold or the rise. The next lowering does not reach DOWN in 2 s: FAULT, arm up, section dead. Safe. |
| 3 | Servo power lost during a lowering stroke | Finger stops part-way | The arm stays part-way if the counterweight cannot turn the unpowered servo back (UNVERIFIED), otherwise it rises. S6 not at PARK: FAULT. Section dead throughout (K1 open). The arm is not fully up until a person clears it: residual 3.1 item 1, T1, T9; card Q-new-7. |
| 4 | Servo signal wire broken, shorted or noisy | No pulses or wrong pulses during a stroke | Lowering fails: FAULT, arm up. Outside a stroke the servo is unpowered and SIG is held low through a resistor (back-feed test T10). A signal fault cannot raise the arm (the servo never raises it) and cannot lower it while the section is fed (K1 NC in that arm's feed). |
| 5 | Zone node crash, hang, watchdog reset, brown-out | Outputs undefined | Keep-alive drops: magnet chain and permit chain open, servo supply off: arms up, sections dead. Frames stop: facing signals 439; turnout nodes drop K2 on the stale frame. Safe. |
| 6 | Zone node crash with the keep-alive contact welded | Outputs may stay as they were | K1 left on: K2 is dropped by the turnout node on the stale frame, so the section is dead; the timer also bounds any feed to 60 s and latches. HOLD left on: arm stays down, no UP proof, section dead. Keep-alive weld found by T7 and a periodic test (J-1 residual). |
| 7 | CAN loss (bus, transceiver, or a turnout node silent) | Stale frames | Route requested or set: within 2.5 s section dead (the zone node drops K1 on a stale turnout frame; the turnout node drops K2 on a stale zone frame), arm up, FAULT latched; facing signal 439. Idle zone: arm stays down, section stays dead, no raise until frames are fresh (card Q-new-1). The Pi only listens, so its loss is a loss of the CSB1 latch (fault 53), not of CAN. |
| 8 | K1 or K2 welded | One feed element stuck | The other relay opens the section; read-back mismatch: FAULT, arm up. A welded K1 also holds its NC servo interlock open: no lowering of that arm until repaired, so the arm stays up. |
| 9 | K3 welded | Up-proof element stuck closed | K1 and K2 are off unless authorised: section dead. K3 read-back closed with S1 not UP: FAULT. |
| 10 | Keep-alive contact welded, firmware healthy | None at once | Firmware still drops K1 and HOLD; the turnout node still controls K2; the timer still bounds. Found by T7. |
| 11 | Magnet driver shorted on (HOLD stuck on) | Arm cannot rise for a raise | No UP proof, K3 not fed, section dead; the right train stops at the 439 or in the dead section; S2 made 2 s after release: FAULT. On power loss the arm still rises (no 12 V, no magnet current). Nuisance only. |
| 12 | Magnet open circuit or driver failed off | Arm rises while the zone is idle | UP with no release: FAULT; section dead (no permit). Visible barrier lost; stop kept. |
| 13 | Residual magnetism, debris, pivot binding | Arm does not rise, or rises part-way | No UP proof, section dead, FAULT. Safe for trains. Shim and T5 margin. |
| 14 | Counterweight lost | Arm does not rise; on a power cut it stays down (fail-up lost) | As 13 at the next raise; between raises not sensed. The section is dead regardless (no permit). Counterweight fixed in the hub; T18 cycles; daily visual check. Residual 3.1 item 2; card Q-new-7. |
| 15 | Finger jammed out of PARK | Rise blocked part-way | S6 not at PARK: FAULT; no UP: section dead. During a power cut not sensed: residual 3.1 item 3; card Q-new-7. |
| 16 | Servo gate stuck on, or servo runaway | Finger moves when not commanded | That arm's supply exists only with its K1 open and the e-stop not pressed, so the servo cannot lower the arm while its section is fed. The limiter caps force on anything under the blade at 0.5 N static at every angle. The finger cannot lift or hold the arm up. Firmware time-out and fuse. |
| 17 | Timer runs out early | Section dies under the right train | Train stops in or past the section; the arm stays up and nothing lands on the train; FAULT latched; a person clears it. Nuisance. |
| 18 | Timer never runs out (output relay welded, or S4 stuck made so it never starts) | No time bound | K1, K2 and the keep-alive still work. The node reads the S4 copy and the timer status every cycle against S2: S4 copy DOWN with S2 not DOWN, or status 'armed' with S4 not DOWN past 60 s, is a FAULT. Two faults to feed a section without limit. |
| 19 | Timer stuck latched | No raise possible | Nuisance; FAULT; a person checks. |
| 20 | S1 or S2 output stuck made, or flag broken off | False position | Both made: FAULT; or no change on the next move: FAULT. |
| 21 | S1 or S2 dead LED, broken wire, lost supply | Reads not at position | UNKNOWN: no raise, FAULT, arm up, section dead. |
| 22 | S3 or S5 stuck made (reed weld) or a stray magnet acting on one reed | One UP element stuck | The other reed is open unless the arm is near UP: K3 not fed. Node check: K3 read-back closed with S1 not UP: FAULT. A field that closes both is the fault in row 47. T6. |
| 23 | S6 stuck made | Node believes the finger is at PARK when it is not | Rise blocked, no UP within 2 s: FAULT; section dead. |
| 24 | A vehicle already in the arm section when the arm rises for L (stopped there earlier, unpowered car or loco with a stored speed) | Feeding the section could restart a loco or let it move into the zone | Raise need 5: both section beams clear, spaced closer than the shortest vehicle, and no tag read in 2 s. A loco with a stored speed restarting when power returns is caught only by firmware (D-441 principle, wall-hatches.md:201-213). Residual: section 8. |
| 25 | A train in the arm section when the arm rises from a fault | Arm moves away from the train | Section stays dead; nothing lands on the train; the train stays stopped. Safe. |
| 26 | The right train stopped short in the dead section before the raise (overran a 439) | It restarts at its stored speed when the section is fed | Stored speed is creep (D-517 DR6) or within the Pi cap; the node logs an overrun alert (section beam broken before the raise). Need 5 refuses the raise while a section beam is broken, so the train is moved back by a person first. |
| 27 | A person's hand under the blade during a lowering | Blade presses the hand | At most about 0.35 N static through the limiter at any angle (D-646 0.5 N); S2 not made in 2 s: FAULT; finger to PARK; the counterweight lifts the blade off. The magnet is not energised without S2. |
| 28 | A person's hand in the arm's path as it rises | Blade lifts against the hand | About 0.12 N; it stops on the hand; no UP within 2 s: FAULT; section dead. |
| 29 | A person holds the arm down, or lifts it off the magnet | Position against command | Held down during a raise: no UP, section dead, FAULT. Lifted from DOWN: UP with no release: FAULT; section dead. |
| 30 | A person's fingers inside the cover (pivot, tail, finger) | Pinch at the finger or tail | Cover; the limiter caps finger force; the tail moves with about 12 mN m. Not sensed; cover design UNVERIFIED. |
| 31 | A wrong train arriving while the arm is up from a fault | No visible barrier | Section dead (permit chain off, or K1 off in FAULT and K2 off on the frame); arm signal R/R or dark; facing signal 439; EX-RAIL does not pass it (D-626); Pi cap zero (D-635). If driven anyway (another throttle, a late signal drop), it stops in the dead section provided T15 sizing holds; stay-alive coast UNVERIFIED (card Q-new-4). At loading, the D-506 spot cut-out lies beyond. |
| 32 | Wrong identity from the Pi (misread, inferred label) | Raise for a wrong train | The CSB1 latch needs a direct commissioned read and the route match; the zone reader must then read L in the read window, or the section is cut at once (wrong tag, no tag or unreadable tag alike); the train stops in the section with the arm up. Two faults to admit it, whether or not the wrong train has a readable tag. |
| 33 | Missed read at the zone reader | Right train not confirmed in the window | Section cut under the train; it stops in the section; FAULT and lock-out. Nuisance, safe. T14 sets the miss rate. |
| 34 | District dead | Trains e-stopped (D-589) | Raise need 7 false at both nodes' taps; with a route set: section dead; arm up if it was rising or UP; an arm DOWN with no K closed stays DOWN (D-655 precedence). |
| 35 | Late signal drop within stopping distance, or another throttle against D-635 | Train passes a 439 toward an arm | The arm section is dead unless set for that train; with the arm DOWN the flexible blade is also there; alert. Stay-alive coast UNVERIFIED (T15). |
| 36 | Hand throw or `<T>` command of the turnout at an arm with a zone route set | Route changes under the train | Turnout node refuses throws while the zone frame shows the section fed, a section beam broken, a zone route set, or is stale; the zone node kills K1 on loss of the turnout frame; the turnout node drops K2 when its point contacts leave 'lined'. A command reaching the node anyway is #263 Q11. |
| 37 | Zone node reports UP-authorised falsely on CAN (firmware fault) | False need 11 | The turnout node also needs #263 needs 1 to 8, the Pi's SI-1 latch and its own K2 needs; the arm signal's yellow needs K1, K2, K3 closed. A second fault is needed for 438. |
| 38 | Parted train: tail cars behind the arm when it lowers | Blade lowered onto a car | Lowering at most 0.5 N; arm path and section beams must be clear for T_CLEAR; a lowering that does not reach DOWN faults and the blade lifts off. A BD20 does not see unpowered cars (wall-hatches.md:122-124). Not fully covered: section 8. |
| 39 | Zone e-stop during a lowering | Servo unpowered mid-stroke | E-stop hold: magnet state held (off during a lowering), no servo attempt; arm part-way until a person; section dead; FAULT latched. |
| 40 | Arm signal yellow driver shorted on | Node cannot turn yellow off | Yellow still needs K1, K2, K3 closed, so it lights only while the section is fed for L; after L enters, the arm signal may show 436 instead of 439 until the section goes dead. The facing signal is at 439 under approach locking, so a following train is held there. Two faults to admit a second train. No lamp current sense is designed: section 8. |
| 41 | A yellow gate contact (K1, K2 or K3 NO2) welded | Gate element stuck | Force-guided: the relay's NC read-back stays open with the coil off: FAULT. |
| 42 | Zone node firmware runaway with the keep-alive still pulsing: HOLD off, K1 on, raise and lower repeated (check finding B1) | Arm rises; K3 closes through the reeds; K1 closed | K2 is not closed unless the turnout node has fresh EX-RAIL RAISE and identity packets on its own tap, its own point contacts lined and its own foul beams clear, so the section is fed only when EX-RAIL has set and locked a route for a loco the Pi has read at the approach. Each lowering needs K1 open (NC interlock), so a lower-and-raise cycle cannot keep the section fed; each feed is bounded to 60 s by the timer. Residual: with a zone runaway the zone reader check is lost, so the identity proof falls to the Pi read alone (two faults for a wrong train: Pi identity plus zone runaway). T9. Card Q-new-5. |
| 43 | Turnout node fault leaves K2 driven on | One feed element stuck | K1 (zone node) and K3 (reeds) still open the feed; K2 read-back closed with K2 not expected: FAULT. |
| 44 | One TBD62083APG package fails (outputs stuck on or COMMON fault) | Up to all channels of one package | P3 (K1): K2 and K3 still open the feed; read-back mismatch. P4 (HOLD): arm held down, no UP proof, section dead; or released, arm up, FAULT. P1 or P2 (lamps, emitters): yellow still gated by K1 to K3; an emitter stuck on fails its self-test. No package holds K1, K2 and HOLD together. |
| 45 | Driver clamp sneak path (COMMON tied to a switched node) | Coils held on after the timer or e-stop contact opens | Prevented by design: COMMON open on P3 and P4, a diode at every coil, magnet and relay coils in separate packages (3.3). T7 and T8 measure the coil voltages at zero. |
| 46 | Arm section live while it should be dead: rail gap closed by creep or debris, a feeder shorted to the district bus, or a vehicle with linked pickups standing across the outer gap (check finding S6) | Section fed for any train with K1 to K3 open | SV sees DCC edges with a K open: latched FAULT and alert; arm signal and facing signal 439; turnout throws refused. A bridging vehicle can still feed itself from the live side; the section length exceeds the longest pickup span (T15). Insulated joiners, not air gaps. The node cannot remove district power itself; the alert asks a person to stop the district. |
| 47 | One field source closes both reeds (holding magnet, servo motor, a tool) | Hardware UP proof defeated | Reeds on opposite sides of the hub with crossed axes and separate magnets; K3 read-back closed with S1 not UP: FAULT. T6 tests one magnet placed to act on both and the holding magnet energised at DOWN. UNVERIFIED until T6. |
| 48 | Finger drifts from PARK into the pin path during a power cut (gravity, vibration) | Passive rise blocked | PARK hard stop and gravity-held lever orientation (3.1). Not sensed while unpowered; on power-up S6 shows not at PARK: FAULT. T1. |
| 49 | Section fed, train longer than the section stopped by a cut, tail across the turnout | Main fouled | Turnout IR foul beams (unknown = fouled) and the turnout node's section-beam and stale-frame rule: no throw, signals 439, main routes through the turnout refused. Foul beam coverage of the clearance point UNVERIFIED. |
| 50 | DCC tap fault at the zone node (opto dead, wire broken) | No RAISE, LOWER or identity packets; district reads dead | No raise; with a route set the section is cut; an arm DOWN stays DOWN (district-dead hold). Safe; nuisance. |
| 51 | SV sense dead (opto failed, wire broken) | Section always reads dead | Detected at the next feed: all of K1 to K3 closed with SV dead is a FAULT. Between feeds a live-when-dead section is not seen until then: residual, T19 and a per-cycle check. |
| 52 | Turnout node and zone node both receive a corrupt or stale identity packet | False identity | DCC packet checksum (NmraDcc), expiry at 2.5 s; and the zone reader check in the section. UNVERIFIED until the EX-RAIL path exists. |
| 53 | Pi stops or CSB1 latch stuck set | Identity packets keep coming | The CSB1 latch expires on its own (D-400 (1)); the zone reader check still requires a read of L in the section. Latch expiry design UNVERIFIED. |

## 6. Bench tests in order

Tests T1 to T4 need no power and come first (D-540: passive safe state proven with power removed, before any powered run). They need built and bought parts (servo, magnet, spring, sensors); buying them needs the owner's purchase approval recorded in finances.md (D-596), and that approval has not been asked for. Every later test waits for the owner's release under D-215 and D-451 and a person at the hardware.

| No. | Test | Pass |
|---|---|---|
| T1 | D-540 passive rise, no power. Real magnet (unpowered), armature, counterweight, finger and servo fitted, servo unpowered. Push the blade by hand to DOWN and to five part-way angles; release 100 times at each, finger at PARK. Repeat with the finger left at each of five angles along its stroke. Then release the finger lever from PARK by hand and by vibration (servo unpowered), 100 times, and do 100 rises after each. | With the finger at PARK the arm reaches the UP stop every time; S1 flag in its window; rise time recorded. With the finger part-way, where the arm stops is recorded (residual 3.1). The finger lever returns to and stays on the PARK stop every time and never blocks a rise |
| T2 | Moments and friction, no power. Up torque at DOWN and at UP, pivot friction, finger and pin friction, and the torque from the reed magnets and the holding magnet core on the hub at every 5 deg from DOWN to UP. | Up torque at UP at least 10 x (pivot friction plus the largest magnetic torque toward DOWN) |
| T3 | Forces, no power. Rise force at the tip on a gauge at DOWN. Limiter force-deflection line over the full stroke. Lowering by hand through the finger onto a gauge with the arm blocked at 10, 30, 45, 60 and 75 deg; onto a can on a car, a stationary car, a car moving at creep and a finger-sized dowel, 10 each. | Rise force at most 5 N (D-646); limiter line within the 3.1 window; static down force at the tip at most 0.5 N at every blocked angle; no can moved, no derailment, no snag |
| T4 | Clearance gauge, no power. Blade UP, at 73 deg and at the reeds' release angle, and DOWN, and the tail swing, against measured car, loco and can outlines with sway and the adjacent main at 61 mm centres (D-643). | Raised blade clear of the can at every angle inside the UP proof window, with sway; DOWN tip clear of the main's outline and its can; tail inside the cover |
| T5 | Magnet hold and residual. Energise, then remove current; 1000 cycles with each shim thickness; measure hold force at contact and residual pull. Then 8 h energised in the closed cover. | Arm leaves DOWN within 300 ms every time; up torque at DOWN at least 3 x residual torque; hold at least 3 x the required force; coil and cover temperatures within ratings |
| T6 | Proof sensors. Unplug each of S1 to S6 in turn; jumper each; cover the S1 and S2 slots together; remove a flag; bring a magnet near each reed in turn; place one magnet to act on both reeds; energise the holding magnet with the arm at DOWN; run the servo near the reeds. Measure each reed's operate and release angles and hysteresis. Check K3 is fed only near full UP. | Each reads not proven or FAULT, never allows a raise or a live section; no single field source closes both reeds; both reeds release at or above 70 deg |
| T7 | Relay chain. Simulate a weld of K1, K2, K3 one at a time; press the zone e-stop; drop the keep-alive; try to power each arm's servo with that arm's K1 energised; with HOLD off and K1 and K2 driven on, open the e-stop contact and measure the K1, K2 and K3 coil voltages; with arm A's K1 energised, lower arm B. | Section dead each time, read-back lock-out; arm rises on keep-alive drop and stays where it is on the e-stop; an arm's servo unpowered while its own K1 is energised; coil voltages zero with the e-stop open; arm B lowers with arm A's section fed |
| T8 | Hardware timer. Hold a raise past 60 s; send RAISE repeatedly from firmware; lower and raise again repeatedly; try RESET with the arm up; power-cycle; with HOLD off and K1 and K2 driven on, let the timer run out and measure the coil voltages. | Section dead at 60 s, timer latched, arm stays up; repeated commands do not restart it; RESET refused until LOWER has brought the arm to DOWN; timer comes up latched after power-up; K1, K2, K3 coil voltages zero after run-out |
| T9 | Firmware halt and runaway: halt mid-rise, while UP, mid-lowering, while DOWN; force a watchdog reset with the section fed; run a test firmware that keeps the keep-alive pulsing with HOLD off and K1 on, and repeats lower and raise, with the turnout node's K2 needs not met, then met. | Section dead every time the turnout node's needs are not met; with them met, the feed never exceeds 60 s per raise and is dead during each lowering; arm ends up (or part-way mid-lowering, as recorded in T1) |
| T10 | Servo: gate stuck on; SIG pulsing with V+ off (back-feed); servo powered with no pulses (record the model's behaviour). | No lowering while that arm's K1 is energised; no servo motion or hold through SIG |
| T11 | Power-up and reset. | No motion; arms up; timers latched; LOWER then RESET by a person brings each arm DOWN and armed |
| T12 | Currents: servo stall and stroke, magnet hold (continuous, two P4 channels on), relay and timer coils, sensor and lamp rail, readers, optos; sum against each rail and the 12 V budget of 4.3. | Each rail within 1.2 A; total within the GST40A12 rating with margin; P4 package temperature within rating |
| T13 | Interlock truth table, signals in dry run: remove each zone raise need 1 to 9 and each turnout K2 need 1 to 5 in turn; age the identity packets and the turnout and zone frames past 2.5 s; check every row of 3.6; force each fault in 5 and watch the arm signal. | Section dead and 439 for each; yellow never lit unless K1, K2, K3 are closed; 435 never into a zone; 438 at the facing signal only in the full state |
| T14 | Zone readers: 100 static reads and 100 creep passes per tag at each arm section; inject a wrong tag; pass an untagged car and loco; suppress a read; run both zone readers and the nearest approach reader together. | Read of L within the read window on every creep pass (sets T_READ); wrong tag, no tag or a suppressed read cuts the section within the window with the arm up; no read lost with all readers running |
| T15 | Track power, staffed: stopping distance from the approach speed cap into a dead arm section, with and without stay-alive decoders; longest pickup span; distance run during the read window. | Sets the section length and the signal offset (P5-34); loco stops inside the section, short of the live track beyond the arm, with margin, after a cut at the end of the read window |
| T16 | Track power, staffed: loco at creep toward an arm up from a fault (section dead), and toward an arm DOWN (section dead). | Loco stops inside the section both times |
| T17 | Track power, staffed: loco stopped in the dead section with a stored speed; attempt a raise for another loco; then re-feed the section by hand. | Raise refused while a section beam is broken; restart behaviour recorded for the firmware rule |
| T18 | 5000 lower and rise cycles with plausibility checked each cycle; then repeat T1, T2, T3 and T5. | No FAULT; friction, limiter force and residual within margin |
| T19 | Section voltage sense, staffed track power: jumper each K open contact in turn; bridge each outer gap with a wire and with a vehicle with linked pickups; short the section feeder to the district bus; unplug SV. | Section live with a K open gives a latched FAULT and alert every time; SV unplugged is found at the next feed |
| T20 | DCC tap and identity path, staffed: RAISE, LOWER and identity packets from EX-RAIL at the refresh rate; stop the refresh; kill the district; reverse the tap phase. | Both nodes see the packets on their own taps; expiry at 2.5 s drops K1 and K2; district dead read within the window; phase rule met |

## 7. The other proposals, for fail-up

The fail-down ranking (A 5.5, B 3.5, C chosen) was made for an arm that falls down. Under fail-up:

1. B (arm fixed to the servo spline with a return spring) would fail up only by turning the unpowered gear train back, which no record supports, and a servo driver fault could still drive the rigid arm down at stall torque. Still rejected.
2. A's one-way finger is now the lowering drive, with a torsion-spring limiter, and its named fallback (a fail-to-release hold magnet) is now the DOWN hold. A's horn return spring is not needed: the finger parks under servo power against a hard stop, held there by gravity when unpowered.
3. C's magnet clutch and pull-only thread raised the arm against gravity; under fail-up the rise is free, so the thread, channel and carriage are dropped. C's arm section, K1 to K3 chain, zone node and zone reader are kept, with K2 moved to the turnout node.

## 8. What is UNVERIFIED

1. Servo model and every figure (D-645): torque, stroke, stall current, pulse timing, body size, SIG input type, behaviour when powered without pulses, unpowered back-drive under the counterweight (residual 3.1). servo-hobby.toml is at PR #268 head d253a56 only, not on main.
2. Holding magnet: model, hold at contact through the shim, coil current, continuous duty rating, coil and cover temperature, residual force, release time with diode and zener, force at small gaps.
3. Armature and shim: material, flatness, thickness.
4. Counterweight mass and fixing, and the figures from it (11.8 and 3.05 mN m, 0.12 N rise force, rise time): estimates that omit the hub, armature lever, pin, flags and reed magnets, until T1 to T3.
5. Lowering finger limiter: torsion spring rate and preload, the 30 to 36 mN m line, the finger-to-pin lever ratio over the stroke, static tip force at most 0.5 N at every angle.
6. Optical interrupters S1, S2, S4, S6: model, LED current, output type, slot width, response.
7. Reed switches S3, S5 and their magnets: model, contact rating at the K3 coil current with suppression, operate and release angles and hysteresis (release at or above 70 deg required), weld behaviour, whether one field can close both, magnetic torque on nearby steel.
8. Force-guided relays K1 to K3: family and forms (2 NO + 2 NC for K1), coil voltage and current, contact rating against the district short-circuit current (DRV8874 trip 6 A min, 10 A typ) or the section fuse, minimum switching load for the yellow gate, NC2 rating at about 1 A servo stall. That a force-guided NC cannot close while an NO is welded holds only for a relay built to the force-guided standard.
9. Hardware timer circuit: not designed (trigger on S4 through a buffer, non-retriggerable, relay output, latched output, reset gated by S4, latched at power-up, 5 V logic with a 12 V contact, status contact to a 5 V pin).
10. Zone panel LOWER and RESET buttons and fault lamp: not chosen.
11. Servo power gates (SWITCH_PARTS empty) and each arm's K1 NC interlock in its servo feed.
12. Coil, lamp and emitter drivers: TBD62083APG continuous current with two magnet channels on in P4 (part sheet gives one on at 400 mA and eight on at 170 mA, 50 % duty), COMMON open on the coil packages, zener choice for the magnet.
13. Beam pairs (TSSP4038, TSAL6200): no TSAL6200 part sheet in the repo; 20 mA each is an estimate; mounting; per-cycle self-test; 38 kHz carrier on D9 or D10 (Timer2 per the part file) combined with each enable in an AND gate (part not chosen); section beam spacing against vehicle lengths not yet measured.
14. PN532 readers, two per node: HSU baud tolerance on Serial1 and Serial2, level shifter schematic, header order, read range through roadbed, 181 mA each, field interaction with each other and with nearby approach readers (D-409 (1)), read window T_READ.
15. Arm signal: dwarf head parts, LEDs, forward voltages and currents; position against D-649 (card Q-new-2).
16. Zone e-stop contacts: two spare NC poles and a status contact at ES1 and ES2 and their rating; D-509 loop not designed; whether the zone node's GST40A12 is kept off the master e-stop circuit (card Q-new-3).
17. Rail gaps (insulated joiners, both rails), feeders, section fuse; feed district and phase against the adjacent track and the reversing section at the loading entrance; section lengths from T15; room at each siding end for the fouling point, arm signal, section and arm, and for the bracket at 70 mm from the siding centre (the loading entrance is already short, section 2).
18. Connectors and wire end to end, including the K2 cable from each turnout node.
19. Zone-node pin map (60 of 65; 64 with the D-635 stop-point sensors), Cirkitt check, Servo library timer use (general knowledge: Timer5 first), NmraDcc on INT5, pin-change counting on A8 and A9.
20. Power figures in 4.3; three OKI per node; one GST40A12 per node (purchase card when priced, D-652).
21. Geometry: pivot 70 mm, blade 95 mm, can 66 mm, car 45 x 80 mm, body and can heights, car sway, tail swing, raised tip about 117 mm against the soffit; 61 mm centres (D-643) against the D-644 measurements.
22. Identity path: no PN532 node firmware, no tags in the roster (roster.toml:15-16), KITT LINK accepts only 10 hex digits (link_layout.py:54), no Pi CAN reader (system-review.md:697; the Pi only listens, D-400), no EX-RAIL latch per zone and arm, no EX-RAIL accessory path from a route step to a zone node, no repeated identity packet or its refresh rate, no expiry design at the nodes, no Pi Throttle route request for a hand-driven run (D-648, #263 3.9). Until these exist the arm never rises, which is the correct D-001 state.
23. Whether DCC-EX 5.6.6 EX-RAIL has any opcode that checks a loco id or RFID read, or sends a repeated accessory packet while a latch holds: not established.
24. Stopping distance from the approach cap, stay-alive coast and pickup span (P5-34, T15; card Q-new-4). Under fail-up the dead section is the only physical stop when the arm is up from a fault, so this figure decides whether the design works at each siding end.
25. Tail-clear proof: beams plus a time check; a parted train is not fully covered.
26. Restart of a stored-speed loco when a section is fed: firmware only; sending speed 0 to every known address in the district before a feed is not designed.
27. A train moving inside the siding toward a DOWN arm is not stopped by that arm's section, which lies outside it; only the exit signal, the Pi cap and (at loading) the D-506 spot cut-out govern it. Whether an inside section is needed comes back with the track wiring design under D-506 and D-653.
28. How other hand throttles are kept out while signals are lit (D-635, #263 Q13).
29. Standards: no small-closure force standard has been read; the D-646 limits are the owner's judgement; 16 CFR 1211 and EN 12453 used for principles only.
30. Sprinkler head positions over the zones (L14) and the site measurements (D-600, D-644).
31. The CSB1-authority reading: a node closing a section feed on proof, and a person's local LOWER button starting a motion (card Q-new-6).
32. Arm signal lamp failure detection: no lamp current sense is designed (fault 40).
33. Turnout node changes: one output, one driver channel and a cable per arm for K2, the K2 needs in firmware, the section-beam and stale-frame throw refusal, against the item J pin budget and #263.
34. K2 isolating optocoupler: part, output rating at the K2 coil current, LED drive.
35. DCC tap and SV inputs: maker of the 6N137, tap point upstream of every BD20 loop, isolation from node ground, NmraDcc timer use.
36. Turnout foul beam coverage of the clearance point toward the main for a train stopped with its tail across the turnout (fault 49).
37. Fail-up residuals with no power: mid-lowering stop, lost counterweight, jammed finger (3.1; card Q-new-7), and the 12 V finger engagement option.
38. Mega supply: logic OKI into the 5V pin (LD1117 bypassed); bench-only flashing (D-439) with 12 V, DCC tap, SV and CAN unplugged.

## 9. Owner questions (card drafts for Bassam II)

Each card: who `matthew-wahl-FLOW`, since 2026-12-23, status `open`, group "Beer zones (D-639)", multi: false. Every card offers "Wait for stakeholder report" (D-526) and "Not yet". Nothing on these cards powers, builds or buys anything (D-215, D-451); every part named is UNVERIFIED under D-527. Ids Q-new-1 to Q-new-7 are placeholders; Bassam II assigns. Q-new-1 to Q-new-4 replace the draft's Q-227 to Q-230.

### Q-new-1 (SAFETY)

blocks "zone node power-up and fault clearing (fail-up design 3.4, 3.5)"

text:
SAFETY. After a zone arm has gone up from a power cut or a fault, who may lower it again?

What fail-up means here:
- Every power cut leaves every arm up (D-657). The D-656 timer comes up latched, and only a person at the zone may reset it.
- So as designed a person goes to each zone after every power-up and every latched fault, looks at the arm, presses LOWER, then RESET.
- Ron reads 'any loss of proof' so that a lost CAN frame on an idle zone (no route, arm down, track section dead) leaves the arm down. With a route set, a lost frame sends the arm up and latches.

options:
- (a) As designed: a person at the zone after every power-up and latched fault; an idle arm stays down on a lost frame
- (b) As (a), but an idle arm also goes up on any lost frame, and a person lowers it
- (c) A person at the zone after faults; after a plain power cut, an admin may lower the arms from the dashboard once the beams are clear (amends D-656 so the timer may come up armed)
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- It follows D-656 and D-413 as written
- Full-layout runs need two people (CLAUDE.md), so someone is present to clear the zones
- (b) adds trips with no safety gain: the idle section is dead either way
- (c) adds a remote motion path near people and changes a SAFETY decision for convenience

Basis: D-413, D-656, D-657; design note 3.4, 3.5.

### Q-new-2 (SAFETY, MAJOR)

blocks "arm signal design (D-649); #263 and #264 changes"

text:
SAFETY. MAJOR. What may each arm's own signal (D-649) show, and where does it stand?

Proposed:
- A two-head dwarf at the start of each arm's dead section, facing trains coming from outside the siding. D-649 says 'beside the arm'; this puts it one section length before the arm, so a train obeying it stops before the dead section.
- R/R = 439 Stop. R/Y = 436 Restricting, only while the section is fed for the right train with the arm proven up. Dark = Stop.
- The yellow lamp is wired through contacts of all three section relays, so no fault can light it.
- An arm up from a fault shows R/R or is dark, never yellow; the zone panel lamp and the dashboard show the fault.
- #263 says KITT never shows 436; the arm signal would be the one exception.
- Not decided here: bench tests T1 to T4 need parts bought first, which comes to the owner as a purchase card (D-596) once priced.

options:
- (a) As proposed: at the start of the dead section, 439 (R/R) or 436 (R/Y), yellow gated by the three relays
- (b) As (a), but the signal stands beside the arm as D-649 reads
- (c) 439 (R/R) or 438 Take Siding (R/fR), to match the facing signal, with the flashing gated in hardware (more parts; circuit not designed)
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- A signal beside the arm is passed only after the train is already in the dead section
- A separate yellow lamp can be cut by relay contacts; a flashing red differs from Stop only by flashing, which is harder to make fail-safe
- 436 means proceed at Restricted speed, which matches a creep entry to the spot marker

Basis: D-596, D-626, D-635, D-649, D-657; cror-signals.md (#263) 2 and 3; design note 3.1, 3.6, 6.

### Q-new-3 (SAFETY)

blocks "zone e-stop and master e-stop wiring at the arms (D-509, D-655)"

text:
SAFETY. Should a zone e-stop (ES1, ES2) also make the arm track sections dead and stop the arm servos, with the arms staying where they are? And should the zone node's own 12 V stay on through the master e-stop?

Context:
- D-655: on e-stop the arm stays where it is; the holding magnet is not cut.
- D-509: each station's e-stop removes that station's power; the master drops track and station power. Neither mentions the arm sections or the zone node.
- Proposed: the zone e-stop opens the section relays' feed and the servo supply, and leaves the magnet alone; the node holds every arm where it is while the e-stop is pressed or the district is dead.
- If the master e-stop also cut the zone node's 12 V, every arm would go up on the master e-stop (fail-up), against D-655. Proposed: the zone node's 12 V is not on the master e-stop; the master still kills the sections by dropping track power.
- Effects: a train in an arm section stops; a raised arm stays up; a lowered arm stays down; an arm already rising goes on up; an arm part-way through lowering stops there until a person clears it.

options:
- (a) Yes to both, as proposed
- (b) Zone e-stop as proposed; the master e-stop also cuts the zone node, so the arms go up on the master e-stop
- (c) The zone e-stop stops the servos only; the sections follow the master e-stop
- (d) The zone e-stop does nothing at the arms
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- A dead section is the safe state of the track and moves nothing, so it fits D-655
- Keeping the zone node on through the master e-stop is the only way the arms stay where they are on the master e-stop
- (c) and (d) leave a section live under a pressed zone e-stop until the master e-stop is used

Basis: D-509, D-655, D-657; design note 3.3, 3.5.

### Q-new-4 (SAFETY, MAJOR)

blocks "arm section lengths (T15); beer-route loco list"

text:
SAFETY. MAJOR. How are stay-alive (keep-alive) decoders handled, now that the dead section is the only physical stop when an arm is up from a fault?

Context:
- A loco with a stay-alive capacitor keeps moving for a time after its track power is cut. No record shows which roster locos have one or how far they coast (UNVERIFIED).
- Each arm section must be long enough for a loco to stop inside it after a cut at the end of the zone reader's read window (bench tests T14, T15).
- Longer sections need more room at each siding end, and the loading entrance is already short.

options:
- (a) Size each section from T15 with the worst stay-alive loco at the capped approach speed; a loco whose coast does not fit does not run beer routes
- (b) No stay-alive on any loco that runs on the full layout (disabled or removed)
- (c) Sections sized from T15 without stay-alive, and stay-alive disabled on every beer-route loco
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- It keeps the stop in hardware and sizes it from a measurement, not a roster rule
- It limits only locos whose coast is too long, found by T15 before any build

Basis: D-506, D-626, D-635, D-653, D-654, D-657; design note 3.1, 3.5, 5 (fault 31), 6 (T14, T15).

### Q-new-5 (SAFETY, MAJOR)

blocks "zone arm section feed design (3.3, 3.5); turnout node K2 output"

text:
SAFETY. MAJOR. D-657 says the dead section is fed only for the right train, 'proven in hardware'. What does that need to cover?

What the design can prove in hardware:
- The arm is up (two reed switches in a relay coil feed).
- 12 V, node alive, e-stop not pressed, and not more than 60 s since the arm left down (contacts in the relay coil feed).
- No single processor can feed the section: one relay is driven by the zone node and a second by the turnout node at that end, each on its own checks.

What stays in firmware:
- That the train is the right loco. This rests on two tag reads by two readers (the Pi's approach reader, then the zone node's reader in the section, which cuts the section on a wrong or missing read) and on EX-RAIL's route for that loco.
- Residual: if the zone node's firmware runs away, only the Pi's read is left, so a wrong train needs two faults (a wrong identity plus a runaway).

options:
- (a) Accept: hardware proof of arm up, permit and two-processor feed; identity by two reads in firmware
- (b) Also put the turnout's own point contact in the section relay coil feed (more wiring; contact and wiring UNVERIFIED)
- (c) Do not build the arm sections until identity can be proven by a hardware element
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- No relay contact can read a tag; the two reads are in two processors from two readers
- Every element the hardware can prove is in the relay coil feed
- (c) stops the zones with no known way to meet it

Basis: D-001, D-228, D-653, D-657; design note 1, 3.3, 3.5, 5 (faults 32, 42).

### Q-new-6 (SAFETY)

blocks "zone node firmware authority (CLAUDE.md CSB1 rule)"

text:
SAFETY. May the zone node and the turnout node close an arm section's track feed, and may a person at the zone start an arm lowering with a local button?

Context:
- CLAUDE.md: the EX-CSB1 is the only authority for track power and motion; not relaxed without the owner's explicit OK. D-228: no node commands on its own.
- As designed, the nodes never make track power. They close a section's feed (from a CSB1 district) only after EX-RAIL on the CSB1 has asked for the raise for that route and loco, like the D-506 cut-out.
- In normal running the lowering is started by an EX-RAIL command after the train has passed.
- After a fault or a 60 s timer run-out, a person at the zone presses LOWER, and the node makes one lowering stroke on its own checks (D-656 needs the arm down before reset).
- D-653 approved the dead section but did not record either point.

options:
- (a) Yes to both, as designed
- (b) Yes to the section feed; after a fault the lowering also needs an EX-RAIL command as well as the local button
- (c) No: Ron redesigns so only the CSB1 switches the sections
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- The nodes only interrupt CSB1 power and restore it on a CSB1 request; they never make power or start a train
- A person at the arm, looking at it, is the check D-656 asks for
- (c) needs track power switching inside the CSB1 that does not exist

Basis: CLAUDE.md safety rules; D-228, D-413, D-506, D-653, D-656; design note 1, 3.5.

### Q-new-7 (SAFETY)

blocks "fail-up arm mechanism (3.1); bench test T1"

text:
SAFETY. Three cases leave a zone arm not up after a power loss. Accept them, or add a part to remove the first?

The cases (section dead in every one):
- Power lost during the lowering stroke (about 1 to 2 s per cycle): the arm may stay part-way if the servo is not turned back.
- Counterweight lost: the arm stays down on a power cut. Not sensed between raises.
- Finger jammed out of its park position during a power cut: the rise is blocked part-way.

options:
- (a) Accept all three as residuals: section dead, fault latched, a person clears the arm; T1 and a daily look
- (b) As (a), and add a 12 V latch so the finger lets go of the arm whenever power is lost (removes the first case; parts and force UNVERIFIED)
- Wait for stakeholder report
- Not yet

ron_note:
Ron advises **(a)**.

Why:
- The track section, which is the barrier, is dead in all three cases
- (b) adds a moving part and a coil to the mechanism for a 1 to 2 s exposure per cycle

Basis: D-540, D-654, D-657; design note 3.1, 5 (faults 3, 14, 15, 48).

## 10. Check findings not applied

1. S5, last part (feed the section through a BD20 loop): not applied. The section voltage sense required by S6 draws about 11 to 15 mA from the fed section, 6 to 8 times a BD20's 1.9 mA trip, so a BD20 on the section would read occupied whenever the section is fed (review/dcc-feed-to-nodes-2026-12-21.md item 33). A dead section draws nothing, so a BD20 sees no train there in the case that matters. Occupancy of the section comes from the two section beams, the zone reader and the turnout node's rule that a broken section beam or a stale zone frame counts as occupied. The other parts of S5 (throw refusal and 439 on a broken beam or stale frame, the fouled-turnout case stated and detected) are applied.
2. S5, sizing the distance from the fouling point to the outer gap for the longest train: not applied as a sizing rule. There is no room at the loading entrance (section 2, item 2). The note states that a barrier stop can leave the turnout fouled and how that is detected (3.1, fault 49), which S5 allows as the alternative.
3. S10 (make a positive read of L by the zone reader a raise need, with the reader ahead of the outer gap): applied in a changed form. In the sequence the raise happens while the train waits at the facing signal, before it reaches the arm section, so a reader ahead of the outer gap is not passed before the raise. The zone reader instead sits near the outer end of the section and must read L within a read window after the first section beam breaks, or the section is cut under the train. This gives the two separate reads of L that S10 asks for before the train reaches the live track beyond the arm, and treats an unknown identity as unsafe (D-001), at the cost of section length (T14, T15).
4. B1, alternative K2 source on the zone node's DCC decoder path through separate hardware: not used. The turnout node at that end is a separate processor with its own DCC tap, its own point contacts and its own foul beams, so it gives more independence than a second decoder on the zone node board.

## 11. D-527 check

Checker: Fable D-527 physical-possibility check of the draft (`zone-arms-failup-draft.md`), verdict **workable with corrections**. Four BLOCKING, twelve SHOULD and three MINOR findings, and ten decision conflicts. The checker confirmed the draft's arithmetic (pin sum 57, 65 usable pins, power table, OKI loadings, counterweight torques, CROR dwarf forms 439 R/R and 436 R/Y at dac323c) and found no conflict with D-222, D-215, D-451, D-579, D-641 to D-646, D-648, D-651 or D-653.

Corrected in this final note:

1. B1 (single processor could feed the section): K2 now driven by the turnout node at that end through an isolating opto, on its own checks; K1, K2 and HOLD in three separate places; what is proven in hardware and what in firmware is stated (section 1) and put on Q-new-5; firmware-runaway row added (fault 42) and T9 extended.
2. B2 (Pi CAN writer against D-400): identity now goes Pi to CSB1 latch to EX-RAIL to a repeated DCC accessory packet, expiring at the nodes; path marked UNVERIFIED (3.5).
3. B3 (no DCC input on the zone node): 6N137 DCC tap added on D3 (INT5), tapped upstream of every BD20 loop and isolated per the dcc-feed note; NmraDcc timer use UNVERIFIED (4.1, 4.2).
4. B4 (driver COMMON sneak path): a diode at every coil, COMMON open on the coil packages and at the unswitched lamp rail on the lamp packages, magnet and relay coils in separate packages; T7 and T8 measure coil voltages at zero (3.3).
5. S1: pin table redone (60 of 65; 64 with D-635 sensors), S4 read through a buffer, DCC and SV pins added; driver count 17 channels in four packages; carrier combined with each enable in an AND gate (4.2).
6. S2: each arm's K1 NC2 in that arm's own 5 V servo feed after the regulator (3.3, T7).
7. S3: PARK hard stop with the finger lever held there by gravity; T1 extended (3.1).
8. S4: e-stop and district-dead hold of the magnet state; arm already rising continues up; zone node 12 V kept off the master e-stop, on Q-new-3 (3.4, 3.5).
9. S5: turnout throw refusal and 439 on a broken section beam or stale zone frame; fouled-turnout case stated and detected (3.1, 3.5, fault 49); BD20 loop not applied (section 10).
10. S6: section voltage sense per arm, insulated joiners on both rails, fault rows for a closed gap, a shorted feeder and a bridging vehicle; feed district and phase UNVERIFIED (3.3, 3.4, fault 46, T19).
11. S7: reeds on opposite sides with crossed axes and separate magnets, release angle required at or above 70 deg, brass counterweight and PETG blade, magnetic torque in T2 and one-magnet test in T6; all UNVERIFIED (3.4).
12. S8: pivot moved to 70 mm and blade to 95 mm; tip clear of the can by 4.5 to 12.4 mm from 70 to 75 deg; counterweight, hold, limiter window and raised height recalculated (3.1).
13. S9: leaf replaced by a preloaded torsion-spring limiter with a stated force-deflection line and tip force at each angle (3.1, T3).
14. S10: zone reader now cuts the section on a missing read within a read window (changed form, section 10).
15. S11: the three no-power residuals put on Q-new-7, with a design option for the first.
16. S12: the CSB1-authority reading put on Q-new-6; normal lowering now started by an EX-RAIL command.
17. M1: keep-alive coil corrected to 5 V, 106 mA on the logic rail (rail about 0.77 A, 64 %); inductive rating 3 A at 30 VDC cited for pole 1.
18. M2: reeds on opposite sides of the K3 coil in separate cables.
19. M3: servo-hobby.toml stated as at d253a56 only; arm signal position against D-649 on Q-new-2; purchase approval for T1 to T4 parts stated (section 6, Q-new-2); timer levels stated (3.5).
20. The checker's unverified list is folded into section 8 (items 1, 4, 5, 7, 8, 12 to 19, 21, 22, 33 to 38).

Open after this revision: every part model; the EX-RAIL identity and accessory path; the turnout node's K2 output against its pin budget; the timer circuit; the limiter spring; the section lengths from T15; and the seven owner cards.

## 12. Fable re-check of the revision (Ron XXII, 08:39 UTC 2026-12-23 (01:39 Vancouver, UTC-7))

Workflow wf_e4ad66fb-26b, one Fable re-checker. **Verdict: workable with corrections.** One BLOCKING left: N1 (neither node is told which loco is the right one: a basic DCC accessory packet has no loco number, so the zone reader can only tell a tag from no tag). SHOULD: N2 (a live section with a relay open is a FAULT, and on FAULT the magnet releases, so the arm rises over a live section), N3 (the stay-alive card limited the wrong locos), N4 (the 60 s must include the lowering), N5 (the turnout node has no free driver channel for K2), N6 (edge counting beside DCC decoding on one Mega), N7 (both permits act on the same DCC request). The section 9 cards are reworded below in review/drafts/cards-arms-failup-2026-12-23.md. The next revision (N1 to N10) runs after the weekly usage reset unless the owner asks sooner.

Corrections from the first check:
- **B1: partly fixed.** K1 (zone node, P3), K2 (turnout node through an opto) and K3 (reeds) are now in three places, so one welded relay, one driver package or one processor cannot feed a section by itself. D-400 and D-412 are not broken: the turnout node uses its own D-412 tap, the K2 cable is separate from the Cat5e, and nothing depends on the Pi gateway. Not finished: (1) the turnout side is not designed, and the turnout Mega's two TBD62083APG are fully used (16 lamps on 16 channels, node-tc-bom-4-turnouts:118-122), so 'a driver channel of the turnout node' does not exist; a spare Mega pin does (49 of 68 used, physical-audit L-59), but D-539 leaves Mega or Nano and per-turnout or per-pair open, and a Nano has no free pins (L-106). (2) Both nodes take the request and identity from the same DCC packets, so they are not independent against a wrong command from the CSB1 side (N7). (3) The nodes are not told which loco L is (N1). See N5.
- **B2: partly fixed.** The path Pi to CSB1 latch to EX-RAIL to DCC accessory packet agrees with D-400, D-249 and D-587; no Pi CAN frame is left in the note. Feasibility: route-c-check-2026-12-22.md:52-54 shows LATCH has no expiry in 5.6.6 and that an expiry pattern must be written and bench-tested; EX-RAIL has ACTIVATE (layouts-exrail.md:229), and from memory a loop of IF(latch), ACTIVATE, DELAY, FOLLOW can repeat an accessory packet about every second (UNVERIFIED, not read in the 5.6.6 source here). Node expiry at 2.5 s is plain firmware. Not fixed: an accessory packet for 'this arm' holds no loco identity, and the note never says how L reaches either node (N1).
- **B3: fixed.** 6N137 tap added in 4.1 with the dcc-feed note item 6 network; D2 = INT4 for the MCP2515 and D3 = INT5 for DCC are both free external interrupts on the Mega (part file; dcc-feed note line 37 names D3). Timers do not clash on paper: Timer2 for the 38 kHz carrier, Timer5 for Servo (memory), Timer0 for millis. NmraDcc timer and interrupt use on the Mega is correctly marked UNVERIFIED. New load concern from the SV edge counting on the same Mega: N6.
- **B4: fixed.** With COMMON open on P3 and P4 the internal clamp diodes of two outputs sit cathode to cathode, so no current passes from one output to another; a diode at each coil takes the turn-off energy; magnet (P4) and relay coils (P3, opto) share no clamp net; P1 and P2 COMMON is on the unswitched 5 V lamp rail. I found no remaining path that holds K1, K2 or K3 after the timer or e-stop contact opens. T7 and T8 measure it. Wording slip only: the magnet chain lists the HOLD driver before the coil, but the TBD62083APG is a sink, so the coil is on the supply side (N10).
- **S1: fixed.** Pin table recounted: 22 per arm, 44 for two arms, 16 node pins, total 60 of 65. Driver channels 17 in four packages. A8 and A9 are PCINT16 and PCINT17. S4 copy through a buffer has its own pins.
- **S2: fixed.** Each arm's K1 NC2 is now in that arm's own 5 V servo feed after the regulator; arm A fed does not block arm B. Contact rating at servo stall stays UNVERIFIED, as marked.
- **S3: fixed.** PARK hard stop with gravity holding the lever; T1 extended. Whether it holds is UNVERIFIED until T1, as marked.
- **S4: partly fixed.** The e-stop and district-dead hold of the magnet state is stated and the master e-stop case is on Q-new-3. Gap: with the zone node's 12 V kept on through the master e-stop, the servo rail (behind the zone e-stop only) is also still powered after a master e-stop, so only firmware stops a lowering stroke then. The note and the card do not say this (see Q-new-3 rewording).
- **S5: partly fixed.** Throw refusal and 439 on a broken section beam or stale zone frame are in 3.5; the fouled-turnout case is stated. The BD20 part is declined with a sound reason (SV draw). Result: a loco in a fed section is not seen by any BD20, so the Pi's block picture relies on two beams and the reader. Acceptable as stated, UNVERIFIED until beam spacing is set from D-644.
- **S6: partly fixed.** SV sense, insulated joiners and fault rows 46 and 51 are added. Two problems made by the fix: the FAULT response to 'section live with a K open' releases the magnet, so the arm goes up while the section is live (N2); and counting DCC edges on two pin-change inputs adds a heavy interrupt load on the Mega that also decodes DCC (N6).
- **S7: fixed.** Opposite sides, crossed axes, separate magnets, brass weight, PETG blade, release at or above 70 deg as a requirement, T2 and T6 extended, all marked UNVERIFIED.
- **S8: fixed.** Arithmetic checked: 70 - 95 cos 75 = 45.4 mm, 42.2 mm at 73 deg, 37.5 mm at 70 deg, zero clearance at 67.1 deg, tip height 116.8 mm, net torque 11.8 and 3.05 mN m, hold 0.79 N. New clash to check: the 50 g brass weight on a 25 mm tail swings to about the railhead level or below at UP with the pivot only 25 mm above the rail (N10).
- **S9: fixed.** Torsion-spring line given; each tip force checked, for example (36.0 - 3.05)/95 = 0.35 N and (31.1 - 11.6)/95 = 0.21 N; all under 0.5 N. Spring itself UNVERIFIED until T3, as marked.
- **S10: partly fixed.** A missing or wrong read now cuts the section, which treats unknown as unsafe. It works only if the zone node knows which loco L is, and nothing in the note gives it L (N1). Until then the reader can only tell 'some tag' from 'no tag'.
- **S11: fixed.** The three residuals are on Q-new-7 with the exposure and an option.
- **S12: fixed.** The CSB1-authority reading is on Q-new-6 and the normal lowering is started by an EX-RAIL command.
- **M1: fixed.** Keep-alive at 5 V, 106 mA on the logic rail; sums check (21.1 W worst, 12.3 W idle, pole 1 about 0.68 A). Small mismatch left: 3.5 puts the timer on the 5 V sensor rail, 4.3 counts it as a 12 V load.
- **M2: fixed.** S3 on the supply side and S5 on the ground side of the K3 coil, in separate cables.
- **M3: fixed.** All four points are stated. The purchase line placed on Q-new-2 does not belong to that question (see rewording).

New findings:
- **N1 (BLOCKING, 3.5 identity path, raise needs 1 and 2, sequence step 7, 3.4 zone frame).** Neither node is told which loco L is. The RAISE and identity packets are DCC accessory packets 'for this arm'; a basic accessory packet holds an address and an on or off state, no loco number. The zone reader check ('must read L') and the zone frame field 'authorised loco address' need L at the zone node, and no path for it is drawn. As written the reader can only tell a tag from no tag, so a wrong train with any roster tag passes, and the 'two separate reads of L' that S10, fault 32 and Q-new-5 rely on do not exist. Evidence: Note 3.5: 'EX-RAIL sends an identity accessory packet for that arm'; step 7: 'must read L'; 3.4: frame holds 'authorised route id and loco address'. Search of the note for how the loco address reaches the node finds only that frame line. D-400: the Pi cannot send it on CAN. Correction: Define how L reaches both nodes on DCC and mark it UNVERIFIED: for example one accessory address per arm and roster loco, or an extended accessory packet whose value is a roster index (EX-RAIL and NmraDcc support in 5.6.6 not checked), and a commissioned tag-to-loco table in the zone node. The zone node compares its own read with the L in the packet; the turnout node puts the L it decoded in its frame and the zone node refuses a mismatch. Add a fault row and a T20 step. Correct Q-new-5 to match.
- **N2 (SHOULD, 3.4 FAULT handling, 3.5 immediate stop, 5 fault 46, 26, 35).** Single fault where the section is live and the arm is lifted. 'Section live with any K open' (a closed gap, a shorted feeder, or a vehicle with pickups across the outer gap) is a latched FAULT, and on FAULT the node removes magnet current, so the arm rises. The node cannot kill the district, so the result is a live section, the arm up and only the 439 left. The same happens when a wrong train overruns the arm signal: its wheels bridge the outer gap, SV sees edges, and the arm rises in front of it. Evidence: 3.4: 'On FAULT ... removes magnet current (arm up)'; fault 46: 'latched FAULT and alert ... The node cannot remove district power itself'; 3.4 SV text. Correction: For SV live with a K open, and for a section beam broken with no authorisation, hold the magnet state (arm stays DOWN), as in the D-655 hold, and alert. D-657 reads 'UP on any loss of power or proof', so this exception needs the owner: add it to Q-new-1 (wording below). Also give SV a short persistence time so one wheel crossing a joiner does not latch.
- **N3 (SHOULD, 9 Q-new-4, 5 fault 31, 8 item 24).** The stay-alive card limits the wrong locos. The dead section exists to stop a wrong train, which is by definition not the beer-route loco. Options (a) and (c) restrict or modify only beer-route locos, so a non-beer loco with a stay-alive capacitor can still coast through a section sized without it. Evidence: Q-new-4 option (a): 'a loco whose coast does not fit does not run beer routes'; option (c): 'stay-alive disabled on every beer-route loco'. D-654: the dead track is what stops a wrong train. Correction: Size and restrict for every loco that can reach an arm on the full layout, not for beer-route locos. Rewording given under Q-new-4.
- **N4 (SHOULD, 3.5 D-656 timer, sequence step 9).** The 60 s is checked against steps 2 to 8 only, but the timer latches unless the arm is back at DOWN within 60 s, and the lowering (step 9) waits for 'train spotted, speed 0' and approach locking released. A train at creep from the facing signal to the spot, or a hand drive, may not finish in 60 s, so the timer would latch on ordinary runs and a person would be needed at the zone each time. Evidence: 3.5: '60 s must cover steps 2 to 8'; 'If the arm is not back at DOWN by 60 s ... latches'; step 9 conditions. Correction: State that 60 s must cover steps 2 to 9, or let the lowering start once the train is past the arm and the beams are clear, without waiting for the spot. Check against the D-644 train length and creep speed; if it does not fit, put the 60 s figure back to the owner (D-656).
- **N5 (SHOULD, 3.3 branch 2, 3.5 K2 needs, 4.1, 8 items 33 and 34).** The turnout-node end of K2 is assumed, not checked. (a) Its two TBD62083APG are full with 16 lamps, so there is no free driver channel. (b) A spare Mega pin exists, but D-539 leaves Mega or Nano, and one controller per turnout or per pair, open; a Nano has no free pin. (c) An ordinary phototransistor opto does not sink a 40 mA coil at a sensible LED current; a photo-MOS relay or a darlington type is needed. (d) The LED supply is not said to be behind the turnout node's own keep-alive, so a hung turnout node with the pin left high holds K2 on. (e) The zone node has one DCC tap, but the two arm sections and the two turnout nodes may sit in different districts, one beside the reversing section. Evidence: node-tc-bom-4-turnouts-2026-12-21.md:118-122 (16 lamps, 2 drivers per Mega); physical-audit-2026-12-22.md L-59 (49 of 68), L-106 (Nano, no pins free); decisions.md D-539, D-387; note 3.3 and 4.2. Correction: State the K2 drive as: one spare turnout Mega pin, a discrete driver or direct drive within the 20 mA pin limit, LED fed from the turnout node's keep-alive-switched rail, a photo-MOS or darlington output rated above the coil current, and a note that the design needs the Mega (ties to D-539). State which district each tap proves and mark it UNVERIFIED.
- **N6 (SHOULD, 3.4 SV, 4.2).** SV edge counting may not be workable beside DCC decoding. Each fed section gives up to about 17,000 edges per second on a pin-change interrupt, at the same instants as the DCC tap edges on INT5, with two UARTs at 115200, Servo and the MCP2515 also interrupting. NmraDcc measures bit times of 58 and 100 microseconds, so added interrupt delay can corrupt packets, including the identity packets. UNVERIFIED either way. Evidence: Note 3.4: 'The node counts DCC edges on SV'; 4.2: SV on PCINT16 and PCINT17, DCC on INT5. Correction: Turn each SV output into a slow level in hardware (for example a retriggerable one-shot or an RC envelope on the opto output) and read it by polling. Add a T20 step: packet error count with both sections fed and both readers running.
- **N7 (SHOULD, 1 hardware table, 3.5, 5 faults 42 and 52).** K1 and K2 are separate hardware but share one cause: both act on the same RAISE and identity packets. Any source of DCC accessory commands (a console or serial accessory command to the CSB1, another throttle, a Pi-side software fault) meets need 1 and 2 at both nodes with no EX-RAIL route locked. The nodes cannot tell an EX-RAIL route step from a bare accessory command. The fault table has no row for it. Evidence: Note 3.5 K2 need 1: 'same packets as needs 1 and 2, read by separate hardware'; fault 36 already admits direct turnout commands reach a node (#263 Q11); D-635 leaves 'how other hand throttles are kept out' UNVERIFIED. Correction: Add the fault row and say plainly in section 1 and on Q-new-5 that the two processors are independent against a node fault, not against a wrong command from the command station side. With N1 fixed the zone reader still limits this to a loco whose tag matches the commanded L.
- **N8 (MINOR, 3.5 timer circuit levels, 5 fault 18).** The timer's output relay is 'a small relay' with a second contact as status. Unless that relay is force-guided, the status contact does not prove the permit contact has opened, so a welded timer contact is not found by the node as fault 18 claims. S4 stuck made is a single fault that stops the timer from starting; it is found only by the zone firmware. Evidence: 3.5: 'A second contact of the same relay ... is the status read-back'; fault 18. Correction: Specify a force-guided relay for the timer output, or state the weld as a latent fault found only by a periodic T8.
- **N9 (MINOR, 3.5 D-656 timer, fault 42).** 'A firmware that lowers and raises again cannot keep a section fed' is too strong. While EX-RAIL keeps the request and identity fresh, a runaway zone node can feed for about 59 s, lower for about 2 s and feed again without end. Each feed is bounded; the total is not. Evidence: 3.5 timer paragraph; K2 needs have no 'one feed per request' rule. Correction: Have the turnout node allow K2 once per RAISE request and need a new request after any drop, and correct the sentence.
- **N10 (MINOR, 3.1, 3.3, 3.5, 4.3).** Small errors. (a) Magnet chain order lists the driver before the coil; the driver is a sink. (b) The timer is on the 5 V sensor rail in 3.5 and a 12 V load in 4.3. (c) The counterweight body at UP hangs at or below railhead level beside the roadbed (tail end 24 mm below a pivot 25 mm above the rail); clearance to the baseboard is not shown. (d) 'So no fault can light it' on Q-new-2 should read 'no single fault': a wiring short across the three gate contacts is latent and unsensed. Evidence: 3.3 'Magnet chain'; 3.5 'Timer circuit levels' against 4.3 table; 3.1 tail swing row; Q-new-2 text. Correction: Correct each line; add the counterweight clearance to T4 and to the UNVERIFIED list; add a periodic yellow gate test.

Re-checker notes: Read: the revised note in full, the first check (B1 to B4, S1 to S12, M1 to M3, decision conflicts), the listed decisions, KITT CLAUDE.md on origin/main, the 6N137, Mega and ex-csb1 part files on main, the TBD62083APG and G2R-2 item J sheets, dcc-feed-to-nodes, route-c-check, node-tc-bom and the physical audit pin lines. No file was changed.

Task 2, single faults.
1. Section fed for a wrong train: (a) a closed gap, shorted feeder or bridging vehicle feeds the section with every relay open; it is sensed only, and the FAULT response then lifts the arm (N2). (b) Until L reaches the nodes (N1) one wrong identity at the Pi, or one stray accessory command (N7), admits any tagged train. With N1 and N2 corrected I found no other single fault; welds of K1, K2, K3, one driver package, one reed and one node fault each leave another element open.
2. Proceed shown with the arm up from a fault: none found. Yellow needs K1, K2 and K3 closed, which is the fed state. A short across all three gate contacts is latent and unsensed, so 'no fault' should read 'no single fault' (N10).
3. Timer unable to latch: S4 stuck made stops it from starting, and a welded timer contact is not proven by a status contact on a relay that is not force-guided (N8); both are found only by zone firmware. The 60 s also has to include the lowering (N4). The B4 sneak path that defeated the timer is closed.

UNVERIFIED by me: EX-RAIL ACTIVATE in a repeating loop and any extended accessory support in 5.6.6 (memory, source not read); Servo library Timer5 on the Mega (memory); NmraDcc interrupt and timer use; Omron G7SA 2a2b form, 12 V coil and 6 A rating (memory); whether a 12 V photo-MOS or darlington opto suits the K2 coil; the interrupt load figure in N6 (reasoned from DCC bit times, not measured); the siding length read from the schematic.

Decision check: no conflict with D-400 or D-412 from the K2 change. D-539 (controller board not final) bears on K2 and is not cited in the note. Q-new-6 and Q-new-7 are fair as written; Q-new-6 could add that K2 is driven by the turnout node, which its first line already implies.
