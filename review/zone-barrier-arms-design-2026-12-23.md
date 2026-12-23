# Beer zone barrier arms and zone-entrance signals (D-639): design note

Ron XXI workflow, 06:52 UTC 2026-12-23 (23:52 Vancouver 2026-12-22, UTC-7). Design only: nothing is built, bought or powered (D-215, D-451). Every part, pin, connector, current and power path is marked verified (from a datasheet or a recorded check) or UNVERIFIED (D-527, decisions.md:324). Three proposals (A, B, C) were written and ranked by a Fable D-527 check (D-637, decisions.md:434); this note gives the recommended design, which is Proposal C with the fixes and grafts that check asked for. Owner choices are on cards Q-208 to Q-222 in `review/drafts/cards-d639-2026-12-23.md`.

KITT repo references are to `origin/main` unless a PR head is named (PR #263 head e4df88a, PR #264 head 4138887, PR #267 head 062b4a4, PR #268 head 550d2a6).

## 1. Purpose and D-639

D-639 (decisions.md:436), owner's words: 'need to design little arms that go down on the beer loading and unloading zones that are down by default so the wrong train doesn't go into it. ADD CROR signals.' Owner, same session: 'use same servos as turnouts'.

Ron's reading recorded in D-639:

1. At the entrance of every beer loading zone (Creston end) and unloading zone (Glacier Station / Vancouver end), a small barrier arm across the track.
2. The arm is down (closed) by default and whenever power or proof is lost; it is raised only for the train that zone is set for (identity by RFID, route set and locked).
3. A CROR signal at each zone entrance shows Stop (439) while the arm is down, and a proceed aspect only when the arm is proven up for that train.
4. The arms use the turnout hobby servo (`hardware/parts/servo-hobby.toml`, PR #268 550d2a6:1-30), powered only during a move (D-579, decisions.md:376), and the arm falls to down by itself when power is lost (D-540, decisions.md:337).

Bound by D-001 (decisions.md:23, unproven = stop), D-215 and D-451 (power ban), D-527 (physical possibility first), D-540 (passive safe state proven with power removed, before any motor run), D-583 (decisions.md:380, catches under transfer points), D-535 (decisions.md:332) and D-482 (decisions.md:279) on pinch, D-626 (decisions.md:423) and D-635 (decisions.md:432) on signals obeyed, hand driving only from the Pi Throttle with a cap, and block detection that cannot see a stop point.

What this note is for: a barrier arm on its own does not stop a train. In this design the arm is a visible barrier, a proof device and the switch for a short dead track section in front of it; the stop itself comes from the signal (D-626), the Pi Throttle cap (D-635) and that dead section.

## 2. Where the zones are

'Creston end' and 'Vancouver end' are theme names from the street lamp sun times (U-11, decisions.md:567; D-243, decisions.md:499 makes the place a per-hut setting). 'Glacier Station' is riley316's name for the #173 unloader. On the full layout both zones are on the same east leg, so the names do not mark two far ends of the layout (full-size-layout-study-2026-12-22.md:588).

| Layout | Loading zone (Creston end) | Unloading zone (Glacier Station / Vancouver end) | Status |
|---|---|---|---|
| Test oval | Assumed `north_bypass` (B4, ex_id 4), between T1.diverging (A end) and T2.diverging (B end), route 12 (map.toml:31-32; block_signals.toml:38-39, :61-64; oval README.md:50, :58-59, :66-73) | Assumed `south_bypass` (B6, ex_id 6), between T4.diverging and T3.diverging, route 14 (map.toml:37-38; block_signals.toml:42-43) | Not decided: D-517 DR1 (decisions.md:314) makes the spots parameters; test-track-sensors open question 7 (docs/test-track-sensors/README.md:20). The south straight is barred by D-323 (decisions.md:446) until the M-15 shorts are fixed; no fix is recorded. automation.toml:19: 'the test lap has no loading points'. |
| Full size (combined route rev 2, D-549, decisions.md:346) | Siding on the room side of the east leg, pool table room 719. Turnouts at about Y 20.8 (north) and Y 26.2 (south), siding at about X 76.1 to 76.3 (fig8-combined.svg; study :895-897) | Turnouts at about Y 26.6 (north) and Y 30.0 (south), siding at about X 76.3 (same sources) | Read from a schematic labelled 'not to scale for construction'. No turnout names, block names or IDs exist; no full-size map.toml. UNVERIFIED. |

Points that bear on the arms:

1. Entrance end. Normal running on the east leg is southbound (study :561-566), so the north turnout is each zone's entrance. Trains can also enter from the south turnout after reversing up the east leg for the wellness route (D-554, decisions.md:351). On the oval no direction of running is recorded for beer runs (block_signals.toml:11-16). Which ends need an arm is card Q-211.
2. Space at the loading entrance. The loading zone's north turnout is about 1 ft south of T-E (about Y 19.8) in the schematic, with the reversing-section gap between hatch 2 and T-E. The arm, its signal and the dead section must fit in that undimensioned length (fig8-combined.svg; study :565-568). UNVERIFIED.
3. Overhead. Rail at about 2300 mm (D-523), soffits at 2616 mm, about 316 mm above the rail; the south duct enclosure band spans about Y 24.9 to 27.3, over the loading zone's south turnout and the unloading zone's north (entrance) turnout (study :59-62, :89-93, :720-726, :882; band overlap derived). A raised arm reaches about 100 mm above the rail, so it is clear of the soffit; sprinkler head positions in suite 710 are unknown (L14).
4. Track centres. On the oval the bypasses are on the inside of each straight at an assumed 2 in (50.8 mm) centres (oval README.md:35). Full-size siding-to-main centres are not recorded. See section 3.7.
5. Loading cut-out. D-506 (decisions.md:303) puts the loading spot in its own dead section, fed only through the cart-at-bottom switch, with the two siding turnouts and their fouling points outside it. The arm stands between the entrance turnout's fouling point and that gap (inferred; study :708-714). The unloading cut-out (PQ-301) waits on the stakeholder report (D-583).
6. E-stops. ES1 (loading) and ES2 (unloading) are at about 1.2 m AFF, positions written for the earlier route (study :413-420, :698-702).

## 3. Recommended design

Gravity drop arm, magnet clutch, pull-only thread drive, a dead 'arm section' in front of each arm, and one zone node per beer siding. It is the only one of the three proposals in which the arm reaches DOWN with no power whatever state the servo is in, and the only one that meets D-579 as written (servo powered for the raise stroke only).

### 3.1 Mechanism

Level-crossing style drop arm on a pivot bracket beside the siding, on the side away from the main: inside the oval on the test track, the room side of the siding on the full layout (D-549). Pivot axis horizontal and parallel to the track. DOWN puts the blade horizontal across the siding; UP is 75 deg from DOWN, short of vertical, so gravity always returns the blade toward DOWN.

First-cut HO geometry (derived from Proposal C; every figure is a parameter until outlines and centres are measured):

| Item | Value | Basis |
|---|---|---|
| Pivot to siding centre | about 56 mm | sized to clear a 66 mm can when UP |
| Blade length, pivot to tip | about 81 mm | DOWN tip about 25 mm past siding centre |
| UP angle | 75 deg, fixed stop | never past vertical; rule: x_p(1 - cos theta_up) >= W/2 + margin + overhang x cos theta_up (graft from A) |
| Raised tip offset from centre | 56 - 81 cos 75 = about 35.0 mm | 2 mm clear of a 66 mm can half-width (33 mm); car outline 45 x 80 mm assumed (D-511 (3), decisions.md:308); can size not recorded in KITT, UNVERIFIED |
| Blade underside at DOWN | about 25 mm above the railhead | across the loco and car front; body heights not recorded, UNVERIFIED |
| Blade | 0.3 mm spring steel or 1.2 mm PETG strip | stiff in its plane of swing, compliant along the track, so a car it lands on or brushes bends it rather than being levered off the rails |
| Hub balance mass | about 20 g at 20 mm, blade side | net down torque about 1.0 mN m at UP, about 3.9 mN m at DOWN (estimate) |
| Tip force resting on an object | about 0.05 N | estimate; measured in T3 |

Drive (changed from Proposal C, see 3.3 fix 1). The hub has a sector of about 10 mm radius. A Kevlar thread runs from the sector to a small steel armature puck that slides in a horizontal channel. The 12 V holding electromagnet sits on a carriage in the same channel, moved along it by the servo horn through a short push rod. Raise: the servo moves the carriage to HOME (magnet face against the puck, which rests on its channel stop when the arm is DOWN), the magnet is energised, then the servo draws the carriage away from the hub; the thread winds the sector and raises the arm. The thread can only pull, so neither the servo nor the carriage can drive the arm down, and nothing can raise the arm without the magnet energised. The carriage and magnet weight rest on the horizontal channel, not on the arm.

Stops and guarding. Fixed DOWN and UP stops on the bracket, a silicone bumper at DOWN to damp the drop. A cover encloses the pivot, sector, thread, channel, magnet and sensors; only the blade moves outside it, with no slot edge to pinch against (D-535, D-482). The cover is not yet drawn.

Placement along the track:

1. Past the entrance turnout's fouling point, where the siding and main have reached full centres.
2. Past the zone-entrance signal by at least the measured stopping distance from creep (P5-34, test T15), because a late signal drop can let a train pass at 439 (#263 cror-signals.md:443-447) (graft from B).
3. On the loading siding, upstream of the D-506 cut-out gap.
4. The arm section (a gapped dead section) lies immediately on the approach side of the arm; its length comes from the stopping distance and the longest loco pickup span (T15).

### 3.2 Servo use

Same part as the turnouts (D-639): `servo-hobby.toml`, generic, no model chosen, no datasheet read, no supply, stall current or pulse timing recorded (PR #268 550d2a6:4-6). Every figure below is a requirement.

Duty per raise:

1. Servo gate on.
2. Command HOME; wait for the travel time.
3. Energise the magnet (permit relays K1 and K2 on).
4. Command RAISE (about 10 mm of carriage travel for 75 deg of arm at a 10 mm sector).
5. UP must be proven and DOWN not made within 2 s (proposed), else FAULT.
6. Servo gate off, SIG held low through a series resistor (graft from A).

From then on the magnet alone holds the arm UP and the servo is unpowered. Normal lowering does not use the servo: the node drops the magnet permit and the arm falls. The servo is powered again only to return the carriage to HOME before the next raise.

Requirements on the chosen model: torque at least 2 x (thread tension needed at UP x horn lever); travel enough for the carriage stroke; no back-drive requirement, because the servo's state does not affect the fall. If the unpowered servo slips at the RAISE angle the carriage moves back, the puck stays gripped, the thread slackens only if the arm also falls, so the only result is UP lost and a FAULT (safe direction).

D-579 is met as written: the servo is powered only during the raise and return strokes, with no standing stall (decisions.md:376). The standing load is the magnet (3.4).

### 3.3 Fail-safe

DOWN is the passive state with no power: gravity on the blade and hub mass, with nothing able to hold the arm up except the energised magnet.

Magnet permit chain, in series: +12 V, fuse, zone e-stop NC contact (if card Q-215 is yes; D-509, decisions.md:306, does not list arms today), node keep-alive contact (G2R-2, fails off; J-1, system-review.md:2028-2034), hardware timer output contact (3.5), K1 pole 1, K2 pole 1 (force-guided, read back; wall-hatches V-hazard-14 pattern, review/pr267-review-2026-12-23.md:24), magnet coil with diode and zener for fast release. Loss of 12 V, an e-stop, a dropped keep-alive (hang, watchdog, brown-out at BOD 4.3 V per D-633, decisions.md:430), a timer run-out, or either permit pin going low removes magnet power and the arm falls from UP or from any point part-way.

Fixes to Proposal C from the Fable D-527 check, now part of the design:

1. Magnet weight. As C drew it, the magnet hung from the arm tail and its own weight (roughly 25 g, an estimate) acted in the raise direction, so residual magnetism only had to hold the magnet's weight to keep the arm up. The horizontal channel and thread drive above put the magnet's weight on the channel. T1 and T5 are run with the real magnet and carriage fitted.
2. DOWN sensing force. Gravity gives about 3.9 mN m at DOWN, about 0.26 N at a 15 mm cam, which is less than ordinary lever microswitches need (no model chosen). No contact is worked by gravity in this design: both DOWN sensors are slotted optical interrupters (3.4). The force rule from Proposal A stands for any later change: a gravity-worked switch needs operating force no more than half the force gravity gives at its cam.
3. Time bound. C had none: a firmware runaway that keeps kicking the keep-alive with K1 and K2 on would hold the arm up without limit. A non-retriggerable hardware timer is added to the permit chain (3.5).
4. Force-limit claim. C claimed the magnet limits raise force. A 20 mm holding magnet holds tens of newtons (estimate), more than the servo can pull, so the claim is withdrawn. The raise is bounded by servo stall, about 2 N at the blade tip by lever ratio (estimate), with the 2 s travel time-out; the raise moves the blade away from the track toward open space, about 316 mm below the soffits. The magnet is sized from a datasheet with hold force about 3 x the required thread tension at UP, and no more than needed, so residual force stays low (UNVERIFIED).
5. Measurements. Can, car and loco outlines, can height, track centres and the space at the loading entrance are taken before any drawing (card Q-219).

Residual magnetism countermeasures: a 0.1 mm non-magnetic shim on the magnet face; net down torque at UP at least 3 x the measured residual torque (T5); if the arm still stays up, the arm section is dead anyway (K1, K2 and K3 open with the permit chain), the node reads UP against a DOWN command and latches FAULT, and the signal stays at 439.

Pinch (D-482, D-535): the only closing force is the arm's weight, about 0.05 N at the tip (estimate), far under the hatch note's 20 N figure, which is a judgement and not a standard (wall-hatches.md:83-86). A free blade lifts by hand, so nothing stays trapped with power cut. The hatch note's power-loss table accepts a closure that 'closes by its own weight' only if the weight alone is under the force figure (wall-hatches.md:104-113); T3 proves it. The force figure is card Q-217.

Signal: dark or 439 on the same losses (cror-signals.md:165-173, :556-558).

### 3.4 Proof

Per arm, five sensors, each on its own body so no two circuits share a contact or an output (PA-42, review/pr267-review-2026-12-23.md:18):

| Sensor | Type | Made when | Feeds |
|---|---|---|---|
| S1 UP | slotted optical interrupter, flag sector on the hub | beam made only within about 2 deg of the UP stop | node input |
| S2 DOWN | slotted optical interrupter | beam made only within about 2 deg of the DOWN stop | node input |
| S4 DOWN | slotted optical interrupter, separate body | as S2 | hardware timer trigger and reset |
| S3 UP | lever microswitch, NO | at the UP stop | K3 coil chain |
| S5 UP | lever microswitch, NO, separate body and cam | at the UP stop | K3 coil chain, in series with S3 |

Reading the optical sensors as 'beam made = position' means a dead LED, a broken wire or lost sensor power reads NOT AT POSITION (D-265 pattern, decisions.md:120; D-001). A flag broken off the hub reads 'made' at every angle; that shows as S1 and S2 both made (FAULT) or as no DOWN break on the next raise. The microswitches at UP are worked by the arm against the magnet; their spring reaction pushes toward DOWN, so it aids release.

Node states:

| S1 UP | S2 DOWN | Magnet commanded | State | Signal |
|---|---|---|---|---|
| no | yes | off | DOWN | 439 |
| yes | no | on | UP | 438 only if every need in 3.5 is met |
| no | no | on, within 2 s of RAISE | RAISING | 439 |
| no | no | off, within 1 s of release | FALLING | 439 |
| no | no | any, past the time | UNKNOWN, FAULT | 439 |
| yes | yes | any | FAULT | 439 |
| yes | no | off, more than 1 s after release | FAULT (stuck magnet or binding) | 439 |
| yes | any | no raise commanded since DOWN | FAULT (lifted by hand or stuck; graft from A) | 439 |
| any | any | any read-back mismatch or timer latched | FAULT | 439 |

Plausibility on every move (16 CFR 1211.7(b)(7)(i) principle, wall-hatches.md:146-148): one sensor must break and the other make within 2 s (raise) or 1 s (fall). The two-switch rule matches Cirkitt (cirkitt_turnout.py:12-16 at 550d2a6).

Hardware proof: K3 (force-guided relay) has its coil fed from the permit chain through S3 and S5 in series. Its contact is in series with K1 pole 2 and K2 pole 2 in the DCC feed to the arm section. The arm section is live only when the permit chain is closed and both UP switches are made. A single stuck-made UP switch cannot feed the section with the arm part-way. This replaces the hatch pattern's DOWN-NC element (wall-hatches.md:144-148, :277-278) because no DOWN contact is worked by gravity here (3.3 fix 2). K1, K2 and K3 each have a force-guided read-back contact to its own node input; a relay found closed when commanded open is a weld: FAULT and lock-out.

The zone node sends a CAN frame to the entrance turnout's node about every 0.5 s: arm state, authorised route id and loco address, K3 read-back. A frame older than 2.5 s counts as not proven (#263 3.4 freshness for 438, cror-signals.md:332).

Power-up: no movement; UNKNOWN until S1 and S2 are read; DOWN proven before any raise; no raise until the Pi has confirmed train state (D-510 (2), decisions.md:307; wall-hatches.md:190-191, :217-221).

### 3.5 Interlock

Command path. EX-RAIL requests the raise as a step of the beer route for loco L, sent as a DCC accessory command on the zone node's own district bus (D-228, decisions.md:96; D-412, decisions.md:209). No EX-RAIL path for a non-turnout accessory on a node exists yet: UNVERIFIED.

Raise needs, all true, fresh and from commissioned sources; unknown or stale counts as false (D-001):

1. RAISE request for this arm from the route whose SENDLOCO is L (myAutomation.ino:108-119; link_routes.py:154-176).
2. Pi identity latch 'zone Z set for L, L at the approach' over CAN, refreshed at least every 1 s, expiring at 2.5 s. The Pi asserts it only if: a commissioned reader at the approach has read L's own tag (the occupancy.py rule, occupancy.py:35-52; not link_layout's inferred label copying, link_layout.py:505-525); the approach block is occupied by exactly that one labelled train; the roster tag maps to the same loco as the route's SENDLOCO; the beer run for L is in progress.
3. Route into the siding set and locked; the entrance turnout proven DIVERGING and locked by a fresh frame from its node (#263 3.5, cror-signals.md:339-353, :552).
4. Siding beyond the arm known clear per SI-1 (cror-signals.md:367-370): siding BD20 fresh and CLEAR from a commissioned detector (D-587, decisions.md:384), spot IRs clear after their per-beam tests (D-517 DR3 (a)); for loading, elevator BOTTOM and its cut-out powered (D-265, D-506); for unloading, plates open and proven clear and the not-home hold clear (D-511 (2) to (4)).
5. Arm path beam (across the track at the arm line) CLEAR after this cycle's self-test (emitter off must read broken; 16 CFR 1211.8(c), wall-hatches.md:73, :82); arm-section beam CLEAR after its test.
6. Arm DOWN proven, K1, K2, K3 read-backs open, timer armed and not latched, no FAULT latched.
7. District live on decoded DCC (D-589, decisions.md:386), permit chain sense healthy, keep-alive healthy.
8. The other arm's servo not moving (one servo at a time per node).
9. Not a hand drive: a hand drive sets no route, so no raise (D-635; card Q-213).

Turnout lock both ways (graft from B): the entrance turnout's node refuses a throw while the zone frame does not show the arm proven DOWN, and the zone node refuses a raise unless the turnout frame shows DIVERGING and locked.

Sequence:

1. Signal at 439. Raise; prove UP within 2 s.
2. Zone node reports UP-authorised; the turnout node may show 438 if its own needs are met (3.6).
3. EX-RAIL moves the train only on a fresh 438 report (D-626); entry at creep (D-517 DR6).
4. Signal returns to 439 under approach locking.
5. Normal lowering (magnet release only) after all of: approach locking released (train known past, approach block clear, or the approach time, proposed 30 s, Q5; cror-signals.md:345-351); train spotted (far IR FOULED, BD20 OCCUPIED, own tag read, speed 0; beer-delivery-runs.md:102-116); arm path beam CLEAR and arm-section beam CLEAR, each held clear for T_CLEAR. T_CLEAR is a firmware time check, not proof (D-222; wall-hatches.md:125-127).

Zone reader check (changed from C). A zone PN532 under the arm section reads tags as the loco passes. A read of any tag other than L while the arm is UP drops the arm at once. A missing read of L does not drop the arm under the train: C's rule would drop it on the right train when cars lead (northbound entry after reversing, D-554) or a read is missed (P5-148, system-review.md:844). Instead, if no read of L was seen by the time the arm-section beam has been clear for T_CLEAR after the passage, the zone latches FAULT and locks out. Beer routes into a zone are loco-first; a pushed entry is refused by route design.

Immediate drop (permit pins low, servo gate off) from any state: identity latch or turnout frame stale beyond 2.5 s or contradicting; route cancelled or unlocked; district dead; e-stop; sensor contradiction or travel time-out; read-back mismatch; a wrong tag at the arm reader; the node's watchdog. A drop with the right train under the arm lands the 0.05 N flexible blade on it (as D-639 reads; card Q-212).

Fault handling: on FAULT the node drops the arm, holds the signal at 439, reports on CAN, refuses every raise and does not resume by itself, by power cycle or from the dashboard; a person clears it at the zone after looking at the arm (graft from B; D-413 no automatic resume, decisions.md:210).

### 3.6 Zone-entrance signal

The zone-entrance signal is the existing facing signal at the siding entrance turnout, on that turnout's node. A separate signal at the arm would stand where there is no turnout, which #263 does not allow (cror-signals.md:186-195, :299-301; Q10). Proposed changes to #263 and #264 (card Q-214):

1. Add need 11: 'arm proven UP and authorised for this route and loco, by a fresh zone frame (2.5 s) with K3 read-back closed', to SI-1 and SI-3 (cror-signals.md:367-375) and to the node checks in 4.3 (cror-signals.md:536-552). Today #263 has no arm input.
2. A signal into a beer siding shows only 439 or 438. The 435 dead-end row (cror-signals.md:305-316) is struck for these signals: as written it gives a non-beer train 435 toward a down arm.

| Arm and interlock state | Aspect |
|---|---|
| DOWN, no request | 439 (R/R/R; R/R under Q1 (b)) |
| Request present, any need 1 to 9 of 3.5 missing or stale | 439; arm stays DOWN |
| RAISING | 439 |
| UP proven, frame fresh, identity matched, #263 needs 1 to 8, SI-1 and need 11 met | 438 Take Siding (R/R/fR; R/fR two-head under Q1 (b); cror-signals.md:110-114, :211-251); enter at Restricted (creep), stop at the spot marker |
| Train entered the approach or passed | 439 first; arm stays up until the lowering conditions of 3.5 hold |
| UP, then any need lost | 439 at once; arm dropped |
| FALLING | 439 |
| UNKNOWN or FAULT | 439, alert, latched |
| Node or lamp power lost | dark = Stop (CROR 27(a), cror-signals.md:165-173); arm falls |

431, 434, 405, 409 and 411 cannot appear into a stub siding on a diverging route (cror-signals.md:545-546, :551). Exit signal (SI-2, SI-3, cror-signals.md:371-375): 439 while loading or unloading; 438 Leave Siding only with the exit-side arm (or the same arm, for a stub) proven UP again for the same train. Hand drive (D-635): the Pi Throttle cap is zero in the approach block of a 439 signal (cror-signals.md:456-471), and the arm never rises for a hand drive.

Independence: the zone node alone cannot produce a proceed aspect. The turnout node shows 438 only with its own checks and the Pi's beer-run (SI-1) latch as well as the zone frame, so a lying zone node needs a second fault to clear the signal.

### 3.7 Track centres

At 2 in centres the DOWN tip (25 mm past siding centre) is about 3.3 mm short of the main's 45 mm outline, but a 66 mm can on a car on the main reaches to about 17.8 mm from the siding centre, so the DOWN blade would foul it by about 7 mm unless the blade is below the can bottom; and a 66 mm can on the siding overlaps the main's 45 mm outline by about 4.7 mm (Fable check, derived from oval README.md:35). This is a zone track-centre question, not only an arm question. A rule for sizing: centres at least blade reach past siding centre + can half-width on the main + 3 mm margin, about 61 mm for a 25 mm reach and a 66 mm can (derived). Card Q-220.

### 3.8 What was taken from the other proposals

| From | Item |
|---|---|
| A | The no-over-centre rule and formula for the UP angle |
| A | The force rule for any gravity-worked switch, and the optical DOWN sensor read as 'beam made = DOWN' (here used for both DOWN sensors and for UP) |
| A | 'UP made with no raise command = FAULT' |
| A | SIG held low through a series resistor whenever the servo gate is off, with a back-feed test |
| A | The non-retriggerable hardware timer, armed when DOWN breaks, now in the magnet permit chain |
| A | The free arm liftable by hand, with nothing but its own weight closing it (C had this; kept) |
| B | The turnout node refuses a throw while the arm is not proven DOWN, as well as the reverse |
| B | The arm stands past the signal by at least the measured stopping distance from creep (P5-34) |
| B | FAULT cleared only by a person at the zone |
| B | The state table format for the node spec |
| B | A catch or raised edge at each arm in case a can is knocked (D-583, L22; card Q-222) |
| B | T_CLEAR marked as a firmware time check only |
| All three | Zone-entrance signal is the existing facing signal; 439 or 438 only; 'arm proven UP for this train' added to #263; no raise for a hand drive; one servo moving at a time |

Not taken: B's commit rule (arm held UP after proof is lost), which contradicts D-639 and is put to the owner as card Q-212; B's servo-model rule (servo must back-drive easily), which this design does not need.

## 4. Parts, pins and power per zone

One zone node per beer siding, serving the arm at its entrance turnout (arm A) and, if card Q-211 chooses both ends, the arm at its far turnout (arm B), plus one zone reader. The zone node does not depend on the CROR Q1 answer: under Q1 (a) a turnout node has no free pins (review/cror-263-265-review-2026-12-23.md:36, :199), a turnout node cannot take another reader (three HSU ports, D-585, decisions.md:382), and the D-633 supplies have no room for an arm (system-review.md:2009, :2020). The shared-node alternative is card Q-210.

### 4.1 Parts per arm and per zone node

| Part | Qty | Role | D-527 status | Check needed |
|---|---|---|---|---|
| Hobby servo, three-wire (servo-hobby.toml, PR #268 550d2a6) | 1 per arm | Moves the magnet carriage; raise and return strokes only | UNVERIFIED | Model, supply, stall current, pulse timing, torque, body size, SIG input type (servo-hobby.toml:4-6) |
| 12 V holding electromagnet, about 20 mm, model not chosen | 1 per arm | Only grip between drive and arm | UNVERIFIED | Hold force about 3 x required tension, coil current, continuous duty, residual force with 0.1 mm shim, release time with suppression |
| Steel armature puck, 0.1 mm non-magnetic shim | 1 per arm | Magnet target; limits residual stick | UNVERIFIED | Material, flatness; residual force measured (T5) |
| Kevlar thread, hub sector, horizontal channel and carriage, push rod | 1 set per arm | Pull-only drive; magnet weight on the channel | UNVERIFIED | Channel friction on the puck well under the down torque at UP (T2); fatigue (T17) |
| Blade, hub with balance mass, pivot bracket, 2 mm brass pin and bushing, UP and DOWN stops, silicone bumper, guard cover (printed PETG) | 1 set per arm | Arm, gravity bias, damping, pinch guard | UNVERIFIED | Drawn from measured outlines (card Q-219); pivot friction (T1, T2); blade compliance (T3) |
| Slotted optical interrupter (S1, S2, S4), model not chosen | 3 per arm | UP and DOWN proof to the node; DOWN to the timer | UNVERIFIED | LED current, output type, slot width for the flag, response; 'beam made = position' wiring |
| Microswitch SPDT (microswitch-spdt.toml, PR #268, generic) (S3, S5) | 2 per arm | UP proof in the K3 coil chain | UNVERIFIED | Contact rating at the K3 coil current at 12 V; operating force within the magnet hold; travel within 2 deg |
| Force-guided relays K1, K2, two-pole, 12 V coil (for example the Omron G7SA family) | 2 per arm | Magnet permit (pole 1) and arm-section DCC feed (pole 2), NC read-back | UNVERIFIED | Coil voltage and current; contact rating above the district short-circuit current (6 to 10 A noted, system-review.md:1358); read-back contact |
| Force-guided relay K3 | 1 per arm | Arm-section feed live only with the arm physically UP | UNVERIFIED | Contact rating as K1; coil current within S3 and S5 rating |
| Non-retriggerable hardware timer with latching output and manual reset, circuit not designed | 1 per arm | Bounds the magnet hold to T_max whatever the firmware does (wall-hatches.md:266-269 pattern) | UNVERIFIED | Triggered by S4 leaving DOWN; ignores command edges; latches open on run-out until a person resets it and S4 shows DOWN; output contact rating at the magnet current; status read-back |
| Servo power gate, high-side switch | 1 per arm | D-579 per-move supply | UNVERIFIED | SWITCH_PARTS is empty (cirkitt_turnout.py:71 at 550d2a6); logic-level drive, off at reset with a pull-down |
| Coil drivers (TBD62083APG channels or logic MOSFETs), 1N4148 and zener suppression | per coil | Drive K1, K2, keep-alive coil | UNVERIFIED | TBD62083APG input side checked (K-9, system-review.md:1185-1190); output current for 12 V coils and the diode pulse rating against the magnet coil not checked |
| Arm path beam: TSSP4038 receiver and TSAL6200 emitter (D-416) | 1 pair per arm | Nothing under the arm; emitter between the rails, receiver on a cantilever above the can | UNVERIFIED | 38 kHz carrier source on the Mega not named; mounting; per-cycle test |
| Arm-section beam pair (same parts) | 1 pair per arm section | Presence in the dead section | UNVERIFIED | As above |
| Elechouse PN532 V3 zone reader on Serial1 (HSU) | 1 per zone | Identity check under the arm section | UNVERIFIED | 181 mA worst case taken; HSU baud tolerance; header order (part-sheets-item-j/elechouse-pn532-v3.toml:14, :39, :87); read range through roadbed; bench lot first (D-547, D-584) |
| Arduino Mega 2560 | 1 per zone | Zone node | verified (part file `hardware/parts/arduino-mega-2560.toml` on main); pin map UNVERIFIED | Zone-node pin map and Cirkitt check; BOD 4.3 V fuse (D-633) |
| MCP2515 and ISO1042 CAN interface | 1 per zone | Frames to the turnout node and the Pi | UNVERIFIED for this node | Same parts as the turnout node (JQ-10 (a), system-review.md:2473-2481); node id (J-6) and link spec (D-545) not assigned |
| Omron G2R-2 keep-alive relay | 1 per zone | Drops the permit chains and accessory rail when the node stops | verified rating 5 A at 30 VDC (J-1, system-review.md:2028-2034) | Watchdog drive not drawn for this node |
| Murata OKI-78SR-5/1.5 | 2 per zone | 5 V logic rail; 5 V servo rail behind keep-alive | verified 1.5 A rated, 1.2 A derated (system-review.md:1361, :1994-2003) | Budget below is an estimate |
| MEAN WELL GST40A12-P1J (or larger) | see 4.3 | Zone node 12 V | verified datasheet read (system-review.md:1399) | Not in any 12 V plan (PA-40); purchase needs a card (D-596) |
| Zone e-stop contact (ES1, ES2) | 1 per zone | NC in each permit chain | UNVERIFIED | Only if card Q-215 is yes; spare pole and rating |
| Rail gaps and feeders for each arm section | 1 set per arm | Dead section in front of the arm | UNVERIFIED | Length from T15; track wiring change needing owner approval (D-506; card Q-209) |
| Connectors and wire (servo lead, sensor leads, relay and magnet leads, feeder) | all | Arm housing to zone node | UNVERIFIED | None chosen; mating, current and length end to end |

### 4.2 Pins per zone node

Avoid D0 and D1 (reserved, D-439), D13 (bootloader-driven, K-9, UNVERIFIED), D20 and D21 (10 kohm pull-ups, arduino-mega-2560.toml:23; D-555 RTC), D18 and D19 (Serial1 for the reader), and the SPI pins for the MCP2515.

| Function | Per arm | Two-arm zone |
|---|---|---|
| Servo SIG (Servo library) | 1 | 2 |
| Servo gate | 1 | 2 |
| K1 drive, K2 drive | 2 | 4 |
| S1 UP, S2 DOWN inputs | 2 | 4 |
| K1, K2, K3 read-back inputs | 3 | 6 |
| Timer status read-back | 1 | 2 |
| Arm path beam: receiver in, emitter enable | 2 | 4 |
| Arm-section beam: receiver in, emitter enable | 2 | 4 |
| Node: permit-chain sense, keep-alive watchdog out | | 2 |
| Node: zone reader Serial1 (D18, D19) | | 2 |
| Node: CAN (SPI D50 to D53, plus INT) | | 5 |
| Total | 14 | 37 of 68 usable |

The servo count per timer in the Servo library and the 38 kHz carrier pin are UNVERIFIED. The pin map is drawn and checked in Cirkitt before any build.

### 4.3 Power per zone node (estimates; no model chosen, all UNVERIFIED)

| Load | Current | Power at 12 V |
|---|---|---|
| Logic rail: Mega and CAN about 0.3 A, reader 0.18 A, beams about 0.1 A, six optical sensors about 0.12 A, all at 5 V | about 0.7 A at 5 V | about 4.1 W (85 % buck efficiency assumed, system-review.md:2009) |
| Servo rail: one stall at a time, about 1.0 A estimate (one secondary source 0.55 A; system-review.md:1998) | 1.0 A at 5 V | about 5.9 W, brief |
| Magnets, two arms UP, about 0.2 A each at 12 V | 0.4 A | 4.8 W |
| Relay coils: K1, K2, K3 per arm plus keep-alive, about 40 mA each | about 0.28 A | 3.4 W |
| Worst case | about 1.5 A at 12 V | about 18 W |

Two servo stalls at once would exceed the 1.2 A derated servo rail, so firmware moves one servo at a time; the turnout servo is on another node, so the arm and turnout servo cannot share a rail. Two zone nodes on one GST40A12 would be about 36 W, 90 % of 40 W: too close to the 105 % hiccup band (system-review.md:2018-2020). Use one GST40A12 per zone node, or one larger supply for both, in the full-size 12 V plan (PA-40). Purchase is a separate card when the parts are checked.

DCC path per arm: district feeder, K1 pole 2, K2 pole 2, K3 contact, arm section. The pole count (one or both rails) is set by the track wiring design under D-506. The arm section is beyond the district BD20, so its occupancy comes from the arm-section beam and the zone reader (D-506 design points).

## 5. Single faults and how each is caught

| No. | Fault | Effect | Caught by, and result |
|---|---|---|---|
| 1 | 12 V lost, node crash, watchdog reset, brown-out | Permit chain opens | Arm falls; K1, K2, K3 open; arm section dead; turnout node sees a stale frame and shows 439. Safe. |
| 2 | Keep-alive contact welded, firmware running | None at once | K1 and K2 still drop on command; the timer still bounds the hold. Found by commissioning test T7 (J-1 residual). |
| 3 | K1 or K2 welded | One permit element stuck | The other relay drops magnet and section; read-back FAULT, lock-out. |
| 4 | K3 welded | Section feed stuck closed | K1 and K2 open with the arm down, so the section stays dead; read-back FAULT. |
| 5 | Firmware runaway holding K1, K2 on and kicking the keep-alive | Arm held up | Hardware timer opens the permit at T_max and latches until a person resets it. |
| 6 | Timer output welded | No time bound | K1, K2 and the keep-alive still work; timer status read-back shows it at the next cycle: FAULT. Two faults to hold the arm indefinitely. |
| 7 | Residual magnetism or debris holding the puck | Arm stays UP after release | K3 coil loses the permit chain: section dead. Node reads UP against command: FAULT, 439. Visible barrier lost, stop kept. Mitigated by the shim and T5 margin. |
| 8 | Pivot binding, thread snag in the channel | Arm stays UP or part-way | As 7. |
| 9 | Thread breaks | No raise, or arm falls if UP | FAULT on the next raise; safe. |
| 10 | Servo dead or gate failed off | No UP within 2 s | FAULT; arm stays down. |
| 11 | Servo gate stuck on or servo runaway | Carriage moves | Thread cannot push and the arm cannot rise without the magnet; only servo heating. Firmware time-out and fuse. |
| 12 | Unpowered servo slips at RAISE angle | Carriage creeps back | Arm sinks, UP lost: FAULT, drop. Safe direction. |
| 13 | S1 or S2 output stuck made (sensor or flag broken off) | False position | Both made: FAULT; or no break on the next move: FAULT. |
| 14 | S1 or S2 dead LED, broken wire, lost supply | Reads not at position | UNKNOWN, no raise, 439. |
| 15 | S3 or S5 stuck made | One UP element stuck | The other UP switch is open unless the arm is UP: section stays dead. Found by T6 and periodic check. |
| 16 | S4 dead or stuck | Timer not armed, or never resets | Stuck not-DOWN: timer runs out at T_max and latches; stuck DOWN: timer not started. Timer status read-back against S2 at each cycle: FAULT on mismatch. |
| 17 | Arm lifted by hand | UP without command | FAULT, alert; 439 unchanged; section dead (permit off). |
| 18 | Blade broken off or bent | Visual barrier lost | Not sensed: hub sensors still read correctly. Arm-section cut-out still stops trains. Daily visual check; an added blade-present sensor is an option. |
| 19 | Wrong identity from the Pi (misread, inferred label) | Raise for a wrong train | Pi latch needs a direct commissioned read and the SENDLOCO match; the arm reader drops the arm on a wrong tag. Two faults needed. |
| 20 | Missed read at the arm reader | Right train not confirmed | No drop under the train; FAULT and lock-out after the passage. Nuisance, safe. |
| 21 | CAN loss to the turnout node or the Pi | Stale frames | Signal 439 within 2.5 s; Pi latch stale: arm drops. |
| 22 | District dead | Trains e-stopped (D-589) | Node drops the arm. |
| 23 | Proof lost while the right train passes under the arm | Blade lands on the train | 0.05 N flexible blade; T3 proves it does not derail or tip a can. Card Q-212. |
| 24 | Late signal drop within stopping distance, or another throttle used against D-635 | Train passes a 439 toward a DOWN arm | Arm section dead in front of the arm; flexible blade; alert. Stay-alive decoders may coast (UNVERIFIED, T15). |
| 25 | Arm section re-powered with a stopped loco that has a stored speed | Loco may restart | Node refuses a raise while the arm-section beam or reader shows a vehicle there other than L at speed 0 (D-441 principle, wall-hatches.md:201-213). Firmware only. |
| 26 | Hand throw or `<T>` command of the entrance turnout with the arm UP | Route changes under the train | Turnout node refuses throws while its signal is off 439 and while the arm is not proven DOWN (cror-signals.md:339-353); the zone node drops the arm on loss of the DIVERGING frame. A command reaching the node anyway is #263 Q11. |
| 27 | Zone node lies (firmware fault) and reports UP-authorised | False need 11 | Turnout node also needs #263 needs 1 to 8 and the Pi's SI-1 latch: a second fault is needed for 438. |
| 28 | Parted train: tail cars left under or behind the arm | Arm may drop between cars | Arm path beam and arm-section beam must be clear for T_CLEAR; a BD20 does not see unpowered cars (wall-hatches.md:122-124). Not fully covered: section 8. |

## 6. Bench tests in order

Tests 1 to 4 need no power and come first (D-540 order: passive state proven with power removed before any powered run). Every later test waits for the owner's release under D-215 and D-451 and a person at the hardware.

| No. | Test | Pass |
|---|---|---|
| T1 | D-540 passive drop, no power connected. Real magnet, carriage, puck and thread fitted. Lift the blade by hand to UP and to five part-way angles, with the servo linked and unpowered at each of its angles; release 100 times at each. Record fall time. | Arm reaches the DOWN stop every time; S2 and S4 flags at the DOWN window |
| T2 | Moments and friction, no power. Measure down torque at UP and at DOWN, pivot friction, channel friction on the puck. | Down torque at UP at least 10 x pivot plus channel friction |
| T3 | Drop force, no power. Tip force on a gauge at DOWN; drop the blade by hand from UP onto a can on a car, a stationary car, and a car pushed by hand at creep speed, 10 each. | Tip force at or below the owner's figure (card Q-217); no can moved, no derailment, no snag |
| T4 | Clearance gauge, no power. Blade UP and DOWN against measured car, loco and can outlines and the adjacent main. | Raised blade clear of the can; DOWN tip clear of the main's outline and its can, or card Q-220 resolved |
| T5 | Residual magnetism. Energise, then cut the permit; 1000 cycles with and without the shim; measure residual pull. | DOWN within 300 ms every time; down torque at UP at least 3 x residual torque |
| T6 | Proof sensors. Unplug each of S1 to S5 in turn; jumper each; cover the S1 and S2 slots together; remove a flag. Check K3 is fed only at full UP. | Each reads not proven or FAULT and never allows a raise or a live section |
| T7 | Relay chain. Simulate a weld of K1, K2, K3 one at a time; press the zone e-stop if fitted; drop the keep-alive. | Arm falls each time, section dead, read-back lock-out |
| T8 | Hardware timer. Bridge K1 and K2; hold UP past T_max; send RAISE repeatedly from firmware. | Arm drops at T_max, timer latches, repeated commands do not restart it, reset only by hand with DOWN shown |
| T9 | Firmware halt and runaway: halt mid-raise, while UP, mid-fall; force a watchdog reset with the arm UP. | Arm ends DOWN, section dead, no further raise |
| T10 | Servo gate stuck on, and SIG pulsing with V+ off. | Arm stays down and falls from UP; no servo motion or hold through SIG |
| T11 | Power-up and reset. | No motion; UNKNOWN until S1 and S2 read; DOWN before the first frame |
| T12 | Currents: servo stall and stroke current, magnet hold current, coil currents; sum against the rail and 12 V budget. | Within 1.2 A on the servo rail and the supply budget of 4.3 |
| T13 | Interlock truth table, signals in dry run: remove each raise need 1 to 9 in turn; age the identity and turnout frames past 2.5 s; check every aspect in 3.6, 439 before release on lowering, and that 435 never appears into a zone. | Arm stays or goes DOWN and the signal shows 439 for each; 438 only in the full state |
| T14 | Zone reader: 100 static reads and 100 creep passes per tag; inject a wrong tag; suppress a read. | Wrong tag drops the arm at once; missing read gives FAULT after the passage, not a drop under the train |
| T15 | Track power, staffed: stopping distance from creep and approach speed into the dead arm section, with and without stay-alive decoders; longest pickup span. Sets the arm-section length and the arm offset past the signal (P5-34). | Loco stops inside the section with margin |
| T16 | Track power, staffed: loco at creep into a DOWN arm with its section dead. | Loco stops before the arm or the blade bends with no derailment |
| T17 | 5000 raise and fall cycles, every lowering by magnet release, with plausibility checked each cycle; then repeat T1, T2 and T5. | No FAULT; friction and residual within margin |

## 7. The other two proposals in brief

Proposal A (gravity arm with one-way finger and horn return spring; Fable score 5.5 of 10). A free arm falls by weight; the servo lifts it through a finger that can only push up; a spring on the horn back-drives the unpowered servo to PARK so the finger drops away. Good arm mechanics and the fewest pins (5 per arm, fits a shared turnout node under Q1 (b)). Not recommended because the D-540 fall still depends on the spring back-driving the unpowered servo gear train: a jammed gear train or a broken horn spring leaves the arm up with no power, found only at the next lowering. The spring window (at least 2 x back-drive torque and at most 0.5 x rated torque) may not exist for any hobby servo, and no back-drive figure is recorded (servo-hobby.toml:4). The servo stays powered for the whole raised period against the spring, which D-579 does not cover, on a rail already at 1.27 A of 1.5 A (system-review.md:1994-2003). As drawn the raised blade and housing foul a 66 mm can. Fallback if the owner refuses the arm section and the zone node: A with a fail-to-release hold magnet instead of servo hold.

Proposal B (crossing-gate arm fixed to the servo spline with a return spring; score 3.5). Clearest interlock text, state table and beam self-test, several of which are taken into the design. Not recommended because the arm has no path to DOWN that avoids the gear train: a jammed servo or a broken spring holds the under-1 g arm up with power off; the spring must hold at least 2 x back-drive torque, so the servo holds a near-stall load for the whole raised period (D-579 not met as written); a servo driver fault can drive the rigid arm down at stall torque, prevented by firmware only; its commit rule keeps the arm up after proof is lost, against D-639; as dimensioned it does not clear a can; no hardware proof chain.

## 8. What is UNVERIFIED

1. Every new part in 4.1 except the Mega, G2R-2, OKI and GST40A12 ratings already recorded: servo model, magnet, puck and shim, thread drive, optical interrupters, microswitches, K1 to K3, timer circuit, servo gate, coil drivers and suppression, beam pairs and their 38 kHz source, PN532 zone reader, CAN parts for a new node type, e-stop contacts, rail gaps, connectors and wire.
2. All geometry and force figures (pivot 56 mm, blade 81 mm, torques 1.0 and 3.9 mN m, tip 0.05 N, magnet about 25 g, raise force about 2 N): estimates until T1 to T4.
3. Car outline (45 x 80 mm assumed), can diameter (66 mm assumed) and height on the car, loco and car body heights, longest train.
4. Siding-to-main centres at both zones on both layouts; turnout fouling points; full-size siding positions (schematic only); the length between T-E and the loading entrance turnout.
5. Direction of running into each zone and therefore which ends need arms.
6. The identity path: no PN532 node firmware, no tags in the roster (roster.toml:15-16), KITT LINK accepts only 10 hex digits (link_layout.py:54), no Pi CAN owner (system-review.md:697), no EX-RAIL accessory path from a route step to a zone node, no latch expiry design. Until these exist the arm never rises, which is the correct D-001 state.
7. Whether DCC-EX 5.6.6 EX-RAIL has any opcode that checks a loco id or RFID read: not established.
8. Zone-node pin map, Servo library timer count, 38 kHz carrier pin.
9. Power figures in 4.3 and the full-size 12 V plan (PA-40).
10. Stopping distance from creep, stay-alive coast, pickup span (P5-34).
11. Tail-clear proof: one beam line plus a time check; a BD20 does not see unpowered cars or a train in a dead section; a parted train is not fully covered.
12. Re-powered section restart of a stored-speed loco: firmware only.
13. Lost or bent blade: not sensed.
14. How other hand throttles are kept out while signals are lit (D-635, #263 Q13).
15. Standards: no barrier-arm or small-closure force standard has been read; the 20 N figure is a judgement (wall-hatches.md:83-86); 16 CFR 1211 and EN 12453 were used for principles only (wall-hatches.md:68-69).
16. Sprinkler head positions over the zones (L14) and site measurements due after 2026-12-23 (D-600).

## 9. Owner questions (cards in review/drafts/cards-d639-2026-12-23.md)

| Card | Question | Ron's advice |
|---|---|---|
| Q-208 | How the arm is held up: magnet clutch with the servo off after the raise, or the servo powered for the whole raised period | Magnet clutch |
| Q-209 | Dead 'arm section' in front of each arm, live only with the arm proven UP | Both zones, loading first; unloading wiring designed now, built after PQ-301 |
| Q-210 | Controller: own zone node per siding, or the siding turnout's node | Own zone node |
| Q-211 | Arms at the entrance end only, or both ends of each siding | Both ends |
| Q-212 | Proof lost with the right train under the arm: drop at once, or hold until clear | Drop at once (D-639 as written), subject to T3 |
| Q-213 | Hand driving: arm never rises, or a supervised raise for maintenance | Never rises |
| Q-214 | Signals: facing signal, 439 or 438 only, need 11 added to #263 | Yes |
| Q-215 | E-stops ES1 and ES2 drop the arms directly | Yes |
| Q-216 | Hardware timer T_max and its reset | 60 s, latched, reset by a person at the zone |
| Q-217 | Force figure for the blade on a hand, car or can | 0.5 N static at the tip |
| Q-218 | Servo model: arm requirements added to the turnout servo choice | Add them; choose once |
| Q-219 | Measurements needed before drawing, who and when | Site visit after 2026-12-23 plus a bench measurement of cars and cans |
| Q-220 | Track centres at the zones | Widen at the zones to the derived figure |
| Q-221 | Test oval: build an arm there | Bench only, on loose track |
| Q-222 | Catch or raised edge at each arm | Yes |
