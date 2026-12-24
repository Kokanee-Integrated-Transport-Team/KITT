> Saved 10:33 UTC 2026-12-24 (03:33 Vancouver 2026-12-24, UTC-7) by Ron XXIII. Design note for D-662 (servo-only zone arms), revision 2. The final Fable check found no BLOCKING, 2 SHOULD and 7 MINOR, listed at the end and not yet worked in. **Not buildable yet:** no scale drawing of the hub, plates and sensors, and the reed positions are unproven.

Status: draft for Ron, revision 2, 10:14 UTC 2026-12-24 (03:14 Vancouver 2026-12-24, UTC-7). First draft 05:34 UTC 2026-12-24; this revision answers two independent checks of that draft (findings Z1 to Z16 and F1 to F15; table in section 17, items not taken as proposed in section 18). Not yet re-checked. Design only: nothing is built, bought or powered (D-215, D-451). Replaces review/zone-barrier-arms-failup-design-2026-12-23.md for the arm, and answers its re-check (N1 to N10).

# Beer zone barrier arms, servo-only (D-662): redesign

Sources read: the fail-up note in full with its re-check; decisions D-320, D-323, D-330, D-397, D-400, D-408, D-409, D-412, D-413, D-439 to D-441, D-506, D-509, D-527, D-539, D-554, D-579, D-581, D-587, D-589, D-626, D-633, D-635, D-639 to D-662, D-669 to D-671, D-685, D-687, D-688; #263 `docs/cror-signals.md` 3.10 at ba2ff405 (the branch head after a git fetch at about 10:00 UTC 2026-12-24; the first draft read 43b769eb, an older commit on the same branch); `hardware/parts/servo-hobby.toml` on main at 6d8c90f (PR #268 merged, D-688; still generic, no model, no rating); `kitt/layouts/oval-4x8/README.md` on main; the item J part sheets (TBD62083APG, G2R-2 DC5, OKI-78SR, GST40A12, TSSP4038, PN532 V3); node-tc-bom, physical-audit L-59 and L-106, route-c-check, dcc-feed-to-nodes. Datasheets are listed in section 16. Every part, pin, connector and current is marked verified (with its source) or UNVERIFIED with what must be checked (D-527).

Short names: ZN = zone node (one Mega per siding, D-652). TN-A, TN-B = the turnout nodes at the two ends of the siding. Arm A, arm B = the arms at those ends (D-651). L = the beer loco the zone is set for; n = its roster slot, 1 to 15 (section 7). 'Entry at an arm' = a train from outside the siding passing that arm inward; 'exit at an arm' = a train from inside passing it outward. Either arm can be used either way.

## 1. What changed from the fail-up note

1. The arm is moved by its servo alone. No holding magnet, no counterweight, no balance mass, no lowering finger, no PARK sensor (D-662).
2. On an e-stop, a power cut or any loss of proof the arm stays where it is. No fault response moves it. So N2 (arm lifted over a live section) cannot happen.
3. The loco identity now reaches both nodes: EX-RAIL sends the roster slot and the direction as the value of an extended accessory packet, and each node checks it against a tag read by its own reader (N1, section 7).
4. The 60 s timer is drawn as a circuit. It is a window relay: the permit chain is closed only during the window after the arm leaves DOWN, so the relay drops and is read back on every cycle (N8).
5. K2 is drawn end to end from a spare turnout Mega pin, behind the turnout node's keep-alive, through a photorelay (N5).
6. The section sense is a slow level made in hardware, read by polling (N6).
7. All four relays per arm are one type, G7SA-2A2B DC12.
8. Zone node pins: 64 of 65 used. Three driver packages. Worst-case power about 15.6 W.

### 1.1 What changed in revision 2

1. The relay rules are written as three lists per node: to raise, to close the relay, to hold it (Z1). The turnout node's reader and approach-block needs are closing needs only; a stated deadline for the zone read takes their place while K2 is held.
2. The section is proven empty over its whole length: a fourth beam per arm runs lengthwise at a shallow diagonal (LB). Every zone node start comes up in FAULT until a person at the zone has looked (Z2, F1). Latched faults are kept in EEPROM.
3. Both section rails are switched: rail R through K1, K2, K3 and rail L through the timer relay's second NO contact (F5).
4. The timer counter is reset only when DOWN is true and the timer relay has really released (F2). The S4 and RESET lines have RC filters; RESET acts on its edge only (Z3, F11). The zone node measures the timer's rate on every window (F10).
5. The Mega reads RESET, so a person can clear a firmware FAULT (Z8).
6. The permit value has the direction; one EX-RAIL sequence per arm sends one value; a node wants two bursts at least 0.5 s apart; value 0 drops both relays at once (F3, F6).
7. The spring window is lowered so the down force is at most 0.5 N at the nearest point a hand, car or can can touch, not only at the tip (Z5). The balance mass is gone (Z7). The proof sensors sit on two flag plates at 34 mm radius, not on an 18 mm tail (Z6).
8. The blade has a root flexure so a train that runs into it along the track is pushed with a stated small force (Z9, F12).
9. New sections: 3.4 (flag plates), 3.5 (blade along the track), 8.2 (#263 3.10 answered line by line), 9.4 (the test oval, D-642).

## 2. Purpose and rules

D-639 (owner): little arms at the beer loading and unloading zones, 'so the wrong train doesn't go into it', with CROR signals, using 'same servos as turnouts'. D-662, in force:

1. Each arm is driven by its servo alone. It moves only on a command and stays where it is on a power cut, an e-stop (D-655) or any loss of power or proof.
2. The dead track section in front of each arm (D-653) is the barrier. It is fed only while the zone is set and locked for the right train, proven in hardware.
3. The D-656 hardware timer allows at most 60 s per raise; on run-out it kills the feed and latches; only a person at the zone resets it, after the arm reads down.
4. An arm's position is never proof of anything by itself (#263 3.10): an arm reading up can be a stale position.

Kept from the earlier notes: the dead section; permit relays K1 (zone node) and K2 (turnout node); K3 (arm position proof); the 60 s timer; the arm signal's yellow lamp fed only through contacts of K1, K2 and K3; arms at both ends (D-651); a zone node per siding on its own GST40A12 (D-652); catch trays (D-641); 61 mm centres (D-643); force limits 0.5 N down and 5 N up (D-646); hand-driven beer runs on the same proof (D-648); a separate arm signal (D-649). D-642 (an arm on the test oval's north bypass) is treated in 9.4.

Bound by D-001 (unproven = stop, unknown = occupied), D-215 and D-451 (power ban), D-222 (no timing-only separation), D-228 (no node commands on its own), D-400 (Pi listen-only on CAN), D-412 (each node takes DCC from its own tap), D-441 (a restored feed must not restore stored speeds), D-527, D-626 and D-635, D-670 (signals are indications; the CSB1's own response is what counts) and CLAUDE.md (the EX-CSB1 is the only authority for track power and motion; the Pi authorises and never actuates).

What the arm is for now. Lowered, it is a visible, light barrier (at most about 0.5 N on anything it touches, section 3.2 and 3.5). It is not the stop. The stop is the dead section, with the facing signal, the arm signal and the Pi Throttle cap ahead of it. Because the arm stays put on every fault, after a fault it may be standing up; the section is then dead and the arm signal shows Stop or is dark.

What 'proven in hardware' covers (for the host, section 14 item 1):

| Element | Proven by | Hardware or firmware |
|---|---|---|
| Arm at UP | Reeds S3 and S5 in the K3 coil feed | Hardware |
| Not more than 60 s since the arm left DOWN | Timer window relay contact in the coil feed of K1, K2, K3, and its second contact in rail L of the feed | Hardware |
| 12 V present, zone node alive, zone e-stop not pressed | Fuse, keep-alive contact, e-stop NC contact in the same feed | Hardware (keep-alive needs the node's pulse) |
| No single processor can feed the section | K1 sunk by the zone node, K2 by the turnout node through a photorelay | Hardware arrangement; each decision is firmware |
| The arm cannot be driven while the section is fed | Servo 5 V passes K1 NC and K2 NC contacts | Hardware |
| One closed rail gap cannot feed the section | Both rails switched, through different relays | Hardware |
| Turnout lined for the siding and locked | Turnout node's own point contacts; it alone drives K2 | Firmware in the turnout node |
| Zone set and locked for slot n, and the direction | EX-RAIL permit packet, decoded by each node on its own tap | Firmware in both nodes; one common source (the CSB1) |
| The train is L | Entry: turnout node's own approach reader, then the zone node's own reader at the section. Exit: the zone node's stored read from the entry only | Firmware; two readers on an entry, one stored read on an exit |
| Section empty before it is fed | Four beams per arm, self-tested every scan | Firmware response to hardware senses |
| Section dead when it should be | Section voltage sense SV | Firmware response to a hardware sense |

Identity cannot be proven by a relay contact. It rests on reads by readers in two processors, each compared with the slot the CSB1 sent.

## 3. The arm

### 3.1 Geometry (every figure a parameter until the D-644 measurements)

| Item | Value | Basis |
|---|---|---|
| Pivot (servo shaft) to siding centre | about 70 mm, on the side away from the main | as the fail-up note |
| Blade, pivot to tip | about 95 mm, 1.2 mm PETG, about 1 g, with a root flexure (3.5) | DOWN tip 25 mm past siding centre, so D-643's 61 mm holds |
| DOWN | blade horizontal, underside about 25 mm above the railhead | body heights UNVERIFIED |
| UP | 80 deg from DOWN, commanded; over-travel limit stop at 84 deg | |
| Raised tip offset from siding centre | 70 - 95 cos(angle): 53.5 mm at 80 deg, 45.4 at 75, 40.6 at 72, 37.5 at 70 | arithmetic |
| Loading outline used here | half-width 33 mm (a 66 mm can lying on its side, axis along the track, D-671 (3)); top about 80 mm above the rail (can on a 14 mm deck) | can and car sizes UNVERIFIED (D-644) |
| Nearest touchable radius r_min | 37 mm from the pivot (70 - 33): the cover reaches to this radius, so nothing can touch the blade nearer the pivot | requirement on the cover; UNVERIFIED with the outline |
| Clearance of the raised tip to the outline's side | 20.5 mm at 80 deg, 7.6 mm at 72 deg, 4.5 mm at 70 deg, less car sway | |
| UP proof | S1 made from 77 deg to the stop at 84 deg; both reeds made from 77 deg, both open at or below 72 deg | 3.4; T6 measures |
| Raised tip height | about 119 mm above the rail (25 + 95 sin 80) | soffit about 316 mm |
| Flag plates | two, 100 deg sectors, 37 mm outer radius, on the hub inside the cover (3.4). The 18 mm tail of the first draft is gone | lowest point at UP about 4 mm above railhead level; at least 10 mm to roadbed and baseboard is a requirement (T4) |
| Out of balance | at most 1 mN m at every angle, with no balance mass. Estimate: +0.6 mN m at DOWN (toward down), about 0 at mid stroke, -0.5 mN m at UP (toward up) for a 1 g blade and two solid 1.5 g plates | T2 measures. D-662 says no counterweight, so none is fitted |

The estimate: blade 1 g at 47.5 mm gives 0.47 mN m at DOWN and 0.08 at UP. Two solid plates, 3.0 g together, centroid 21.6 mm from the pivot at 80 deg from the blade: +0.11 mN m at DOWN, -0.60 at UP. The sign at each end is toward the nearer stop. Plate mass and material are UNVERIFIED.

### 3.2 Drive and force limit (D-646)

The servo is fixed in a bracket with its shaft parallel to the track. The arm hub turns freely on the servo horn adapter, on the same axis, so the lever ratio is 1 at every angle.

1. Up direction: a dog on the horn pushes a pin on the hub. Hard drive. The force on anything above the blade is at most the servo's stall torque divided by the contact radius. D-646 allows 5 N: 475 mN m at the tip (95 mm), 185 mN m at r_min (37 mm). Requirement on the servo (D-645): stall torque at its supply at most 185 mN m, or the 5 N limit is read at the tip only (section 14 item 9), or an up-direction limiter is added. Firmware also slews the move over about 1.5 s.
2. Down direction: the horn pulls the hub down only through a preloaded torsion spring between horn and hub. If the blade meets anything, the horn goes on and the spring winds up. Spring window (requirement, T3): torque 6 mN m at preload, at most 17 mN m at 85 deg of lost motion (0.129 mN m per deg). Static force = (spring torque + 0.47 mN m) / contact radius:

| Spring torque | At the tip, 95 mm | At r_min, 37 mm |
|---|---|---|
| 6 mN m (preload) | 0.07 N | 0.17 N |
| 11 mN m (39 deg wound) | 0.12 N | 0.31 N |
| 17 mN m (85 deg wound) | 0.18 N | 0.47 N |

   All at or under 0.5 N at every radius from r_min to the tip. The first draft's 12 to 38 mN m window met 0.5 N only at the tip and gave up to 1.04 N at 37 mm. D-646's words are 'at the arm tip'; this window meets the limit under either reading. The cost is a weaker pull-down: 6 mN m must still make the blade follow the horn and seat on the DOWN stop (hub friction at most 2 mN m is a requirement, T2).
3. A person can lift the blade against the spring at any position (6 mN m and up); it returns when released. Pushing a raised blade down acts on the dog and the gear train (fault 26).
4. At DOWN the hub rests on a fixed DOWN stop with at most 2 deg of horn over-travel, so the spring holds the blade on the stop and the unpowered servo sees about 6.3 mN m. Two resting states are accepted and both are tested (T1, T2): (a) the gear train holds the 6.3 mN m, and the blade is pressed on the stop; (b) the gear train relaxes by the 2 deg, the dog comes back to the pin, and the blade rests on the stop held by gear friction and the +0.6 mN m out of balance alone. S2 and S4 must read DOWN in both.

Unpowered hold. With the servo unpowered nothing but the gear train's friction holds the arm against the out of balance (at most 1 mN m) and against knocks. Requirement: back-drive torque of the unpowered servo at least 10 mN m at every position (10 times the out of balance); at least 13 mN m if state (a) above is to hold. UNVERIFIED until T1 and T2 are run on the servo in hand. This requirement holds under both options of the host card (section 13), because D-662 asks the arm to stay put through a power cut.

The servo in hand (D-687): 8 x Adeept AD002. No maker datasheet was found in text form. Retail listings give a 9 g metal-gear micro servo, stall torque 2.0 kgf cm at 4.8 V, 0.11 s per 60 deg (section 16): about 196 mN m, which is 2.1 N at the tip (inside D-646) and 5.3 N at r_min (6 % over 5 N, if the limit is read there). All UNVERIFIED: listings are not a datasheet (D-645 needs the datasheet read). Not known at all: stall current, supply range, pulse range, unpowered back-drive torque, behaviour at power-on and with no pulses. T1, T2, T3 and T5 are the tests that accept or reject the AD002 for the arm.

Guarding: a cover over the hub, plates, spring, sensors and servo, out to r_min on the track side; only the blade moves outside it (D-535, D-482). Not drawn. Catch tray both sides (D-641).

### 3.3 Along the track, from the turnout toward the zone

Distances x are measured inward from the outer gap. L_sec is the section length (section 9); 450 mm is the working figure.

1. The turnout's fouling point.
2. The arm signal (section 5.8), facing trains coming from outside the siding. This is one section length before the arm; D-649 says 'at the arm'. The difference is put to the host (section 14 item 10) and is not in force until answered.
3. The zone reader antenna, centre about 50 mm before the outer gap.
4. The outer gap (insulated joiners, both rails), x = 0.
5. Cross beam SB1 at x = 47 mm. Cross beam SB2 at x = 230 mm (the cut line of section 9).
6. Lengthwise beam LB: emitter at x = 0 on one side of the track, receiver at x = L_sec + 94 mm on the other side, both about 26 mm from the track centre (outside the clearance outline, UNVERIFIED). A vehicle body 17 mm or more in half-width blocks it wherever it stands between x = 94 mm and the inner gap. SB1 covers the first 94 mm: nothing longer than 47 mm can stand there unseen. Geometry and limits in 5.9.
7. The inner gap (insulated joiners, both rails), x = L_sec.
8. The arm, with the arm-line beam across the track at the blade.
9. On the loading siding the D-506 spot cut-out lies further in.

Arm B is the mirror image at the far end.

### 3.4 Flag plates and sensor places (by numbers; not drawn)

Angles are measured about the pivot from the blade's DOWN direction (0 deg = toward the track, 90 deg = straight up, 180 deg = away from the track). 'Plate angle' is a place on the plate with the arm at DOWN; the plate turns with the hub by the arm angle.

| Part | Place | Works how |
|---|---|---|
| Plate 1 | Sector from plate angle 30 to 130 deg, outer radius 37 mm, sensor line at 34 mm. On the hub, track-side face of the servo bracket | Opaque to 950 nm (material UNVERIFIED, T6) |
| Plate 2 | The same sector, on the hub at least 13 mm along the shaft from plate 1 | Own plate for S4, so the timer's sensor shares no flag with S2 |
| S2 (DOWN, to the Mega) | TCST1103 on plate 1's leading edge, fixed at 132.5 deg | Beam made with the arm at 0 to about 1.7 deg; blocked from about 3.3 deg to 84 deg |
| S4 (DOWN, to the timer) | TCST1103 on plate 2's leading edge, fixed at 132.5 deg | As S2 |
| S1 (UP, to the Mega) | TCST1103 on plate 1's trailing edge, fixed at 107 deg | Blocked from 0 to about 76.2 deg; made from about 77.8 deg to the stop at 84 deg |
| S3 (UP reed, K3 supply side) | Fixed at 180.5 deg beside plate 1's outer face; magnet on plate 1 at plate angle 100 deg, 34 mm radius | Magnet opposite the reed at 80.5 deg of arm travel |
| S5 (UP reed, K3 0 V side) | Fixed at 180.5 deg beside plate 2's outer face, reed axis crossed 90 deg to S3; magnet on plate 2 | As S3 |

Windows in millimetres at the 34 mm sensor line (1 deg = 0.593 mm; at the old 18 mm tail it was 0.314 mm):

1. TCST1103: aperture 1 mm, resolution 0.6 mm (Vishay 83764 p.1 to 3). An edge crossing the aperture gives an uncertain band of about 1 mm, which is 1.7 deg here (3.2 deg at 18 mm). So S2 and S4 may disagree only while the arm is between about 1.7 and 3.3 deg, which a 53 deg/s stroke crosses in about 30 ms. Rule: S2 against S4 disagreeing for more than 300 ms is a FAULT; a shorter disagreement during a commanded move is not. At rest the arm is on the stop (0 deg) in both resting states of 3.2 item 4.
2. S1 has one edge, at 77 deg. Its upper bound is the mechanical stop at 84 deg, not a second edge.
3. Reeds: with the magnet opposite the reed at 80.5 deg, each reed must be made when the magnet is within 3.5 deg = 2.1 mm (so it is made from 77 deg to the stop) and must be open when the magnet is 8.5 deg = 5.0 mm away or more (so it is open at 72 deg). Pass figures for T6, per reed as fitted: operate distance at least 2.1 mm, release distance at most 5.0 mm, measured along the magnet's path. The Littelfuse MDSR-10 has a pull-in range of 10 to 25 AT in three bins; its drop-out is given only as a chart, which was not read (section 16). Whether one bin and one magnet meet 2.1 and 5.0 mm on every unit is UNVERIFIED. This is the tightest window in the design.
4. If T6 shows the reeds cannot meet it, in this order: (a) move the release limit down once D-644 gives the real outline. The 72 deg limit keeps the tip 7.6 mm outside the outline's side at any height. With a can on its side the blade passes over the outline's top corner instead: at 60 deg the blade is about 9 mm above the top corner of an 80 mm outline (25 + 74 sin 60 = 89 mm at the 33 mm line), which would allow release at 60 deg and a release distance of about 12 mm in place of 5.0 mm. Not claimed until the outline is measured. (b) Two lever micro switches on a constant-radius cam in place of the reeds (the host has 16 micro switches, 5 A 250 V, D-687; no part number, so operating force, differential travel and the least load they switch reliably at 12 V 30 mA are UNVERIFIED).
5. Space: each TCST1103 body is 11.9 x 6.3 x 10.8 mm. S1 and S2 are 25.5 deg apart on plate 1, which is 15.1 mm at 34 mm radius against a 6.3 mm body width. S2 and S4 are at the same angle on different plates 13 mm apart, against an 11.9 mm body length across the plate. The reeds are 48 deg (28 mm) from the nearest interrupter. Requirement: a scale drawing of the hub, plates, three interrupters, two reeds, two magnets, spring, stops and cover is made and checked before T6; this table is not that drawing.

### 3.5 The blade along the track

The shaft is parallel to the track, so the spring of 3.2 works only in the plane of swing. A train that runs into a lowered blade pushes it along the track, where the spring does nothing. So the blade has a root flexure: a necked length just outside the cover, thin along the track and full depth in the plane of swing.

1. Requirement: the force on a vehicle from a lowered blade, pushed along the track in either direction until the blade trails beside the vehicle, is at most 0.5 N (the D-646 down figure, used here as a judgement; section 14 item 9); the lightest car is not derailed or tipped; no can is dislodged; the blade springs back and S2 and S4 still read DOWN.
2. Estimate only: flexure 0.5 mm x 8 mm x 15 mm in PETG (E taken as 2.0 GPa, UNVERIFIED). Bent through 90 deg it has about 17.5 N mm, which is about 0.4 N at a contact 45 mm out; strain about 2.6 %. Without the flexure the plain 1.2 mm blade bent to trail gives about 1.3 N sideways at 25 mm height, enough to tip a light car. Fatigue life of the flexure is UNVERIFIED (T18).
3. In the plane of swing the flexure is 8 mm deep and stays stiff, so 3.2 is unchanged.
4. Tested in T3.

## 4. Sequence of a permitted entry and exit

Rest state: arm DOWN (S2 and S4 made, S1 blocked, reeds open); timer window relay TMR released; K1, K2, K3 released; both section rails open; SV dead; all four beams clear; arm signal 439 (R/R); facing signal 439 on the route into the siding (D-669).

Permit values (section 7): 0 = no permit; n (1 to 15) = entry at this arm for slot n; n + 16 (17 to 31) = exit at this arm for slot n; 16 is not used.

### 4.1 Entry at arm A, automatic run

| Step | What happens | Proof at that step |
|---|---|---|
| 1 | L stops at the entrance turnout's facing signal (439). TN-A's approach reader reads L's tag; TN-A reports it on CAN. The Pi hears it. | Tag read by TN-A's own reader, mapped to slot n by TN-A's own table |
| 2 | The Pi authorises: it sets the CSB1's expiring latches (D-400, D-587) for 'lined', 'siding clear' (SI-1) and 'slot n, entry, arm A'. It sets the last one only when the CSB1 reports speed 0 for every loco other than L and the longest momentum ramp has had time to finish (#263 3.10). | Pi-side and CSB1-side; not hardware. Expires on its own if the Pi stops (D-441, D-670). How the end of a ramp is known is UNVERIFIED (#263: `<l>` shows the target speed) |
| 3 | EX-RAIL's beer route for L throws the entrance turnout (DCC to TN-A), waits for 'lined', locks the route. | TN-A point contacts; CSB1 'lined' latch |
| 4 | Arm A's permit sequence in EX-RAIL sends value n to arm A's address every 1 s while the route is locked and the latch holds (section 7). | CSB1 is the only source of the request (D-228) |
| 5 | ZN decodes n on its own tap; TN-A decodes n on its own tap. Each wants the same value in two bursts at least 0.5 s apart. Each puts the value in its CAN frame. | Two decoders, two taps (D-412) |
| 6 | ZN checks its raise list (4.3 R) and runs the servo to UP. K1 and K2 are released, so the servo feed is closed in hardware. The raise waits for the train: need R2 wants TN-A's read of slot n. | K1 NC-b and K2 NC-b in the servo feed |
| 7 | The arm leaves DOWN: S4 breaks, the timer starts and TMR pulls in. The permit chain is closed and rail L of the section is connected. SV must stay dead: rail R is still open at K1, K2, K3. | Hardware, 4060 counter. SV dead here proves the rail R gaps and contacts on every cycle |
| 8 | Arm reaches UP within 2.5 s: S1 makes (ZN), reeds S3 and S5 make and K3 pulls in. ZN turns the servo gate off. | Hardware: two reeds in the K3 coil feed |
| 9 | ZN closes K1 on its close list (4.3 C). K1 NC-b opens: the servo cannot now be powered. ZN's frame shows UP, K3 and K1 closed, the value, no fault. | K1 and K3 read-backs |
| 10 | TN-A closes K2 on its close list (4.4 C). | TN-A's own reader, approach block, point contacts, foul beams, tap |
| 11 | Section fed. ZN sees K1, K2, K3 read-backs closed, the yellow-gate sense high and SV live within 200 ms. ZN lights yellow: arm signal 436 (R/Y). Frame shows 'fed'. | Three NO contacts in series in rail R, TMR in rail L; SV |
| 12 | The facing signal may show 438 if #263's needs and 'section fed and proven' hold (#263 3.10, need 11). EX-RAIL moves L on a fresh proceed (D-626). | #263 |
| 13 | L passes the facing signal and the turnout. Its approach block clears and the foul beams break: neither is a hold need (4.4 H). L passes the arm signal and the zone reader. ZN must read a tag of slot n before SB2 breaks. On a read of any other tag, or no read of n by the time SB2 breaks, ZN drops K1 at once and its frame makes TN-A drop K2: the section is dead and L (or whatever it is) stops in it. If ZN's frame has not shown 'slot n read' within T_in of K2 closing, TN-A drops K2 by itself. | ZN's own reader against the CSB1's n; TN-A's deadline |
| 14 | SB1 breaks: ZN puts the arm signal to 439. | |
| 15 | L passes the arm. When the arm-line beam has been broken and then clear for 1 s, ZN drops K1; TN-A drops K2 on the frame. SV goes dead. If SB1, SB2 or LB is still broken at that moment, something followed L in: FAULT 'follower' (it stands in a dead section). | Beams; SV; K read-backs |
| 16 | ZN lowers the arm: K1 and K2 read back released, SV dead, arm-line beam clear. S1 is blocked, the reeds open, K3 drops. S2 and S4 make within 2.5 s: TMR drops, and only then is the counter cleared. Servo gate off. Rest state. ZN writes the visit record (slot n, arm A) to EEPROM. | TMR read-back released proves both timer contacts opened this cycle |
| 17 | The permit session is spent. Neither node acts on that value again for this arm until it has seen value 0 in two bursts, then a new value. TN-A also needs a new approach read (4.4 C6). | N9 |

T_in = the time for the train to start and run from the facing signal to the zone reader at the entry speed, plus 5 s. Working figure 20 s until D-644 gives the distance. It is a firmware deadline in the turnout node; the 60 s hardware timer is behind it.

The lowering in step 16 is part of the one passage that EX-RAIL asked for; it does not wait for the train to be spotted (N4). The whole cycle, steps 7 to 16, must fit the timer window (section 9.3).

### 4.2 Exit at arm B

L leaves the siding toward the far turnout. EX-RAIL's exit route lines and locks the far turnout for the siding leg, and arm B's permit sequence sends value n + 16.

1. ZN raises arm B on its raise list with the exit needs (4.3 R, items marked 'exit'). K3-B pulls in; ZN closes K1-B.
2. TN-B closes K2-B on its exit close list (4.4 C, exit). TN-B decides 'exit' from the value it decoded itself, not from ZN's frame. It has no reader that L passes before the feed. So on an exit TN-B's identity check rests on ZN's frame ('visit record holds slot n'). This is weaker than an entry and is stated as such (7.2).
3. L leaves at the exit signal's aspect (#263 SI-2, SI-3), passes arm B, then section B (LB, SB2, SB1 in that order), then reader B, then the far turnout.
4. Order rule. On an exit the arm-line beam must break first. If SB1, SB2 or LB of that section breaks before the arm-line beam has broken, something is coming in from outside: ZN drops K1 at once and latches FAULT. A tag other than slot n read at reader B at any time during the permit does the same.
5. When the arm-line beam and all three section beams have been clear for 1 s, ZN drops K1-B, TN-B drops K2-B, and ZN lowers arm B. ZN clears the visit record.
6. A train that reverses out by the arm it entered, or enters at arm B (D-554: the wellness route can enter from the south), uses the same two values at that arm. Nothing in either node ties an arm to one direction.

### 4.3 Zone node lists (all true and fresh; unknown or stale is false)

**R. To raise the arm.**

1. Permit value v (not 0, not 16) for this arm on ZN's own tap, the same in two bursts at least 0.5 s apart, the last within 2.5 s; no other non-zero value seen for this arm since the last 0.
2. The turnout node at this end reports, in a fresh frame (2.5 s): the same v decoded on its tap; its points proven for the siding and locked. Entry: its own approach reader's latest read is a tag of slot n and its approach block is occupied. Exit: its approach block is clear and it has read no tag since the block last cleared.
3. Slot table CRC in that frame equals ZN's own (section 7).
4. Arm DOWN by S2 and by the S4 copy; S1 not made; K1, K2, K3 and TMR read back released; yellow-gate sense low; SV dead; timer not latched; timer rate input not toggling.
5. No FAULT latched on this node, for either arm.
6. Arm-line beam, SB1, SB2 and LB of this arm clear in the present scan, each proven in that scan (made only in its own emitter slot, 5.9). Entry: no tag read at this arm's reader in the last 2 s.
7. Exit only: the visit record holds slot n; the siding's other arm is at rest.
8. District live on decoded DCC at ZN's tap (D-589 PQ-116); permit chain sense and servo rail sense both healthy and agreeing (so the e-stop is not pressed and its poles agree).
9. No servo moving on this node.

**C. To close K1** (after the raise): R1 to R3 and R5 to R8 still true; the raise finished inside 2.5 s; S1 made; K3 and TMR read back pulled in; SV still dead (rail L is connected, rail R is not); K1 and K2 read back released; servo gate off.

**H. To hold K1.** K1 is dropped at once when any of these fails:

1. Permit value v fresh (2.5 s). A 0 in one valid packet, or any other value, drops K1 at once.
2. The turnout node's frame fresh, same v, same CRC, points proven and locked.
3. S1 made; K3 and TMR read back pulled in; chain sense and servo rail sense healthy and agreeing; timer not latched; timer rate inside its band (5.3).
4. K2 read back pulled in within 1 s of K1, and SV live within 200 ms of that; both stay so.
5. District live at ZN's tap.
6. Entry: no tag other than slot n at this arm's reader; slot n read before SB2 breaks. Exit: the order rule of 4.2 item 4.
7. Something enters within T_in. If nothing has broken a beam by then, ZN drops K1, lowers the arm and reports 'permit not used' (no FAULT).
8. Normal end: the tail-clear rule of 4.1 step 15 or 4.2 item 5.

Not hold needs, because the permitted train itself changes them: arm DOWN, relays released, SV dead, beams clear, 'no tag read in 2 s'. They belong to R and C only.

### 4.4 Turnout node lists (its own firmware and inputs)

**C. To close K2.**

1. Permit value v for this arm on its own tap, the same in two bursts at least 0.5 s apart, fresh.
2. Its own point contacts prove the turnout lined for the siding; locked against throws.
3. Its own foul beams clear. District live at its own tap.
4. ZN's frame fresh: this arm UP, K1 and K3 closed, same v, same table CRC, no FAULT.
5. Entry (v = 1 to 15): its own approach reader's latest read is a tag of slot n in its own table, and its approach block has been occupied without a break since that read.
6. Entry: this approach read has not been used for a K2 closing before. A new one needs the approach block to go clear and occupied again with a new read (after a turnout node restart: the first read after a 60 s hold-off). This is something the zone node cannot regenerate (N9).
7. Exit (v = 17 to 31): its approach block is clear and its approach reader has read nothing since the block last cleared; ZN's frame shows 'visit record holds slot n'. One closing per exit permit session.
8. At least 60 s since it last dropped K2 for this arm.

**H. To hold K2.** K2 is dropped at once when any of these fails:

1. Permit value v fresh; a 0 in one valid packet or any other value drops K2 at once.
2. Points proven lined and locked. District live at its own tap.
3. ZN's frame fresh: K1 and K3 closed, same v, same CRC, no FAULT, zone reader result not 'wrong or missing'.
4. Entry: within T_in of closing K2, ZN's frame shows 'slot n read at the zone reader in this feed'.
5. Entry: its approach reader reads no tag that is not slot n while K2 is closed (a second train arriving behind).
6. Exit: its approach block stays clear and its reader silent until ZN's frame shows SB1 broken in the outward order (the train is then in the section and blocks the way in). After that, a read of a tag that is not slot n drops K2.

Not hold needs: C3 (the foul beams break as the train takes the turnout), C5 (the approach block clears as the train leaves it) and C6. Read as hold needs they would cut every permitted train in the section; the first draft read that way.

The turnout node also refuses a throw and holds its signals at 439 while ZN's frame shows the section fed, a section beam broken, or is stale (as the fail-up note's turnout lock rule).

### 4.5 Hand-driven beer run (D-648)

The same sequence. The Pi Throttle drive asks the CSB1 for the beer route for L (#263 3.9); EX-RAIL sends the same permit. UNVERIFIED: no Pi Throttle route request exists yet. The time budget is tighter by the person's reaction time (9.3).

### 4.6 Power-up, e-stop, faults and clearing them

1. Zone node start (power-up, reset, brown-out, watchdog): no motion. ZN comes up with FAULT 'restart: sections not confirmed' latched for both arms, whatever the beams read. It also reloads any FAULT stored in EEPROM. A person at the zone looks, and presses RESET (item 5). Whether a start with every beam clear and both arms down may clear itself is put to the host (section 14 item 4); as drawn it may not.
2. Timer at power-up: arm DOWN, the timer comes up armed; arm not DOWN, it comes up latched (5.3). Jumper JP1 in position B makes it latch on every power-up.
3. Zone e-stop: opens the permit chain (K1, K2, K3 drop, section dead) and the servo supply. The arm stops where it is, even mid-stroke (D-655). After release nothing resumes; a mid-stroke stop or an interrupted passage is a latched FAULT.
4. Master e-stop (D-509): it drops track power, so the sections are dead. The zone node's 12 V may be on the circuit the master e-stop drops: the arms then stay where they are with the servo unpowered in hardware.
5. Any FAULT: ZN drops K1, turns the servo gate off, holds the arm signal at 439, writes the fault to EEPROM, reports on CAN, and does not move the arm. Clearing, by a person at the zone:

| What is latched | What the person does | What must be true for RESET to clear it |
|---|---|---|
| Arm not down (any cause) | Looks; presses LOWER for that arm: one lowering stroke | LOWER acts only with K1 and K2 read back released, SV dead and the arm-line beam clear. Section beams do not block LOWER |
| Timer latched (hardware) | After the arm is down, presses RESET | Hardware: a new press while DOWN is true (5.3). Nothing else clears it |
| Vehicle faults: restart, section entered without permit, follower, missed read, cut passage, order rule | Removes or checks the vehicle by hand. A train stalled in a dead section cannot be driven out; it is moved by hand. Presses RESET | Arm DOWN; all four beams of both arms clear and proven; SV dead; K1, K2, K3, TMR released; timer not latched |
| Hardware disagreements: a read-back, S2 against S4, reed against S1, SV live with a relay out, yellow-gate sense, e-stop senses disagree, timer rate, table CRC, RESET held | Finds and repairs the cause. Presses RESET | The disagreement is gone at the moment of the press, and the vehicle-fault needs above hold. If it returns, it latches again |

   RESET is one button. A press of 0.1 to 5 s counts. Held longer, or found pressed at start, it is FAULT 'RESET held' and clears nothing. The Mega's copy is on D10 (5.3).
6. LOWER is only for an arm that is not down in a FAULT. It never raises.

## 5. Circuit

Per zone node: one board with the Mega, three OKI-78SR, the keep-alive relay, three TBD62083APG, the timer logic and, per arm, four G7SA relays, one photorelay, one section sense. Voltages are DC unless marked.

### 5.1 Supplies and chains

```
GST40A12 12 V -> J1 -> F1 (2 A) -+-> OKI-1 -> 5 V logic rail (Mega 5V pin, CAN, readers, keep-alive coil)
                                 +-> OKI-2 -> 5 V sensor and lamp rail (interrupters, beams, lamps, timer logic, SV output sides)
                                 +-> F2 (0.5 A) -> KA pole 1 (COM 3 -> NO 4) -> P1
                                 +-> F3 (1 A, to be set from the servo's stall current) -> KA pole 2 (COM 6 -> NO 5)
                                        -> J5 e-stop pole 2 (NC) -> OKI-3 -> 5 V servo rail, with 470 uF to 0 V

P1 -+-> (+) TMR-A coil (-) -> Q-TA (2N7000, gate from timer A) -> 0 V          (30 mA)
    +-> (+) TMR-B coil (-) -> Q-TB -> 0 V                                      (30 mA)
    +-> J5 e-stop pole 1 (NC) -> P2 -+-> permit chain sense (15 k / 10 k divider to pin A8)
                                     +-> TMR-A NO-a -> P3A -+-> (+) K1-A coil (-) -> TBD P3 ch1 (Mega D11) -> 0 V
                                     |                      +-> (+) K2-A coil (-) -> TLP241A-A output -> 0 V
                                     |                      +-> J14A reed S3 -> (+) K3-A coil (-) -> J15A reed S5 -> 0 V
                                     +-> TMR-B NO-a -> P3B -> the same three branches for arm B

5 V servo rail -+-> servo rail sense (10 k to pin A9)
                +-> K1-A NC-b -> K2-A NC-b -> gate QS-A (high-side switch, Mega D7) -> J11A V+
                +-> K1-B NC-b -> K2-B NC-b -> gate QS-B (Mega D8) -> J11B V+
```

Each coil draws 30 mA. KA is the Omron G2R-2 DC5 keep-alive relay (5 V, 106 mA coil on the logic rail; pole 1 common 3, NO 4; pole 2 common 6, NO 5; 5 A at 30 VDC resistive, 3 A inductive; item J sheet OM p.4, p.5, p.14; the pin pairs were checked again against the sheet by the first check). Its drive is the J-1 pattern (watchdog pulse from Mega D4, 2N7000 low side); not redrawn here, UNVERIFIED for this node.

Coil polarity. The G7SA coil is polarised: Omron's sheet says 'Wire the terminals correctly with no mistakes in coil polarity, otherwise the G7SA will not operate' (J120-E1-1 p.6). Every coil is drawn with (+) on the P1 or P3 side; for K3, (+) is on the S3 side. Every relay coil has its own 1N4148 directly across it, cathode to (+). Which terminal number is (+) is UNVERIFIED: the terminal drawing in the sheet is an image and was not read (5.2). A coil fitted backwards does not operate (safe); a diode fitted backwards shorts P3 through the driver and blows F2 (safe, found at T7).

The TBD62083APG COMMON pin (pin 10) is left open on package P3 (coils) and tied to the unswitched 5 V lamp rail on P1 and P2 (lamps, emitters), as the fail-up re-check accepted for B4. No coil shares a clamp net with another.

E-stop wiring. Each pole is a pair out to the button and back. The two pairs run in separate cables (requirement), so one crushed cable cannot short both. A short across the pole 1 pair is not seen until the button is next pressed: the servo rail falls (A9) while the chain sense stays up (A8). Rule: A8 and A9 disagreeing for more than 100 ms is a latched FAULT (the first 20 ms after a servo gate turns on are not counted, 5.5). Faults 4 and 52; press test T23.

### 5.2 Relays and every contact

All eight relays (four per arm) are Omron G7SA-2A2B DC12: two NO and two NC forcibly guided contacts, PCB terminals.

Read (section 16): coil 12 VDC, 30 mA, 400 ohm, about 360 mW; must operate at 75 % (9.0 V) or less, must release at 10 % (1.2 V) or more; contacts 6 A at 30 VDC or 250 VAC resistive; failure-rate reference load 5 VDC 1 mA; operate time 20 ms max and release time 20 ms max, contact bounce not included; response time (NO contacts open after the coil is switched off) 10 ms max; contact resistance 100 mohm max; forcibly guided contacts to EN 50205 Class A: 'If an NO contact becomes welded, all NC contacts will maintain a minimum distance of 0.5 mm when the coil is not energized', and the reverse (J120-E1-1 p.1, p.2, p.6); dielectric strength 4,000 VAC between coil and contacts and between different poles, 2,500 VAC between poles 3 and 4 of a 4-pole relay; PCB socket P7SA-10P.

UNVERIFIED: the terminal numbers. The sheet's note says pole 3 is terminals 31-32 or 33-34 and pole 4 is 43-44, and a search summary of the newer sheet gives NO pairs at 33-34 and 43-44 and NC pairs at 11-12 and 21-22; the coil terminals are marked 0 and 1 on the socket drawings by the first check's reading. None of this was read from the drawing itself. Before any layout: read the terminal arrangement (bottom view) in Omron's current G7SA catalogue and record the (+) coil terminal, the two NO pairs and the two NC pairs. Also UNVERIFIED: the release time with a 1N4148 across the coil (T7).

| Relay | Coil fed from | Coil low side | NO-a | NO-b | NC-a | NC-b |
|---|---|---|---|---|---|---|
| K1 | P3 (after KA, e-stop, TMR) | TBD62083APG P3 channel, Mega D11 (A) or D12 (B) | Rail R feed, first in series | Yellow gate, first in series | Read-back to Mega | Servo feed interlock |
| K2 | P3 | TLP241A photorelay output; its LED is driven by the turnout node (5.4) | Rail R feed, second | Yellow gate, second | Read-back | Servo feed interlock |
| K3 | P3 through reed S3 | 0 V through reed S5 | Rail R feed, third | Yellow gate, third | Read-back | spare |
| TMR | P1 (after KA, before the e-stop) | 2N7000 from the timer logic | Permit chain (P2 to P3) | Rail L feed | Read-back to Mega | 'Released' proof to the timer logic (5.3) |

Section feed, both rails switched:

```
district bus rail R -> J10 pin 1 -> FS (2 A fast) -> K1 NO-a -> K2 NO-a -> K3 NO-a -> J10 pin 2 -> section rail R
district bus rail L -> J10 pin 3 -> TMR NO-b                                       -> J10 pin 4 -> section rail L
```

1. Tap point. J10 pins 1 and 3 are taken from the district bus upstream of every BD20, like the node's own DCC tap (J4). So a train on a fed section draws no current through any BD20 and is seen by no block detector; and the SV network's 10.5 to 14.5 mA does not make any block read occupied. The section's occupancy, dead or fed, comes only from the four beams in the zone frame (8.2 item 3). A tap downstream of the siding block's BD20 would show that block occupied whenever a section is fed, which would block #263's need 5.
2. Why both rails. With one rail switched, one closed insulated joiner on that rail (rail creep) or one wheel standing on it made the whole section live with every relay open. Now a closed gap on one rail feeds nothing; it takes a closed gap on each rail. A closed rail R gap is found on every cycle: between steps 7 and 10 rail L is connected and rail R is not, and SV must read dead. A closed rail L gap is not found in service (rail L is never open while rail R is closed): it is latent, and is found by the unpowered meter test in T19, at commissioning and at a period the host sets (section 14 item 8).
3. Voltage: DCC, about 12 to 16 V square wave (the replacement CSB1s were ordered with 15 V 5 A supplies, D-687; the track voltage is UNVERIFIED, ex-csb1.toml). Current: one train, under 1 A in use; the CSB1 output is rated up to 5 A and its DRV8874 trips at 6 A minimum, 10 A typical (ex-csb1.toml, TI 6.5), against the contacts' 6 A. The fuse keeps a soft overload under the contact rating; its I2t against the CSB1 trip is UNVERIFIED.
4. Runs and drop. 18 AWG copper is about 21 mohm per metre, so about 42 mohm per metre of two-wire run: 0.04 V per metre at 1 A, 0.21 V per metre at 5 A. For a run of 2 m, 5 m and 10 m from the bus through the board to the section: 0.08, 0.21 and 0.42 V at 1 A; 0.42, 1.05 and 2.1 V at 5 A. The four contacts add at most 0.4 ohm by the sheet's limit (far less in practice). With more than about 2.5 ohm in the loop a short in the section draws under 6 A and the CSB1 does not trip; FS (2 A fast) then clears it.
5. Where the node stands. One zone node serves both ends of its siding (D-652), so it stands at mid siding and each run is half the siding plus routing. On the test oval the bypass is about 0.56 m, so every run is under 1 m. No full-size siding length exists (D-685: lengths are provisional). Requirement until tested: at most 3 m from the board to each arm for every cable (feed, servo, sensors, reader, K2 link is separate). A siding that needs more is UNVERIFIED for the servo signal, the interrupter lines and above all the PN532 UART (5.9), and comes back as a design change.
6. The feed is in the CSB1's supply domain and touches the node only across relay contacts and the SV optocoupler.

Yellow gate: 5 V lamp rail -> K1 NO-b -> K2 NO-b -> K3 NO-b -> node YG -> 330 ohm -> J18 pin 4 -> yellow LED -> J18 pin 5 -> TBD channel -> 0 V. About 10 mA plus 0.5 mA in a 10 k pull-down on YG; above the relay's 5 V 1 mA reference load. YG is read by a Mega pin through 100 k (A13, A14): it must be low at rest and high when fed.

Read-backs: each NC-a has one side at 0 V and the other at a Mega input with a 1 k pull-up to 5 V (5 mA). Low = released. High = pulled in, or a broken wire, which the node treats as not proven.

### 5.3 The 60 s timer (D-656), per arm

Parts per arm: CD74HC4060 (14-stage counter with RC oscillator, 2 to 6 V; TI SCHS207G), one half of a 74HC74 (latch; one package per arm, the other half tied off), gates from the shared 74HC14, 74HC08 and 74HC132 packages, one 2N7000, one G7SA-2A2B (TMR). All on the 5 V sensor rail; the TMR coil is a 12 V load on P1.

Signals, per arm unless marked shared:

| Signal | Made from | Notes |
|---|---|---|
| DOWN (high = arm down) | S4 collector line (4.7 k pull-up, J13) -> 10 k series -> 100 nF to 0 V -> 74HC14 gate | Filter about 1 to 1.5 ms. A shorter pulse on the cable does nothing |
| nDOWN | DOWN -> 74HC14 gate | Logic use only |
| S4 copy to the Mega | DOWN -> its own 74HC14 gate -> 1 k -> Mega pin (low = down) | A fault on the Mega side cannot change DOWN |
| REL (high = TMR released) | TMR NC-b: one side 0 V, other side a node with 1 k to 5 V (5 mA) -> 74HC14 gate | Forcibly guided: NC-b closed means both NO contacts are open |
| MR, 4060 pin 12, active high | DOWN AND REL (74HC08) | The counter is cleared only when the arm is down and the relay has really dropped |
| nQ14 | 4060 Q14 (pin 3) -> 74HC14 gate | Q14 goes high 8192 oscillator cycles after MR falls |
| RST (shared; high while pressed) | RESET line (J6; 10 k pull-up to 5 V on the board, button to 0 V at the panel) -> 10 k series -> 1 uF to 0 V -> 74HC14 gate | Filter about 10 ms |
| RSTP (a pulse of about 30 to 50 ms at the start of each press) | RST -> 100 nF -> node with 470 k to 0 V -> 10 k -> 74HC132 input | A button stuck closed gives one pulse and no more |
| POR (shared; high for about 100 ms after the rail comes up) | 100 k to 5 V and 1 uF to 0 V -> 74HC14 gate | |
| Latch set (active low) | nQ14 AND NOT(POR AND X) (74HC08 and 74HC132). X = nDOWN with JP1 in position A; X = 5 V in position B | Set at run-out; set at power-up if the arm is not down (A) or always (B) |
| Latch clear (active low) | NOT((RSTP OR PORC) AND DOWN) (74HC132; PORC = POR through a diode with JP1 in position A, absent in position B) | Cleared only by a new RESET press while DOWN, or at power-up with the arm down (A) |
| TMR drive | nDOWN AND latch nQ (74HC08) -> 2N7000 gate, 100 k to 0 V | In only while the arm is not down and the latch is clear |
| Latch status to the Mega | latch Q -> 74HC14 gate -> Mega pin | |
| Timer rate to the Mega | 4060 Q8 (pin 14) -> its own 74HC14 gate -> 1 k -> Mega pin (D14, D15) | Period = 256 oscillator cycles = 1/32 of the window |
| RESET copy to the Mega (shared) | RST -> its own 74HC14 gate -> 1 k -> Mega D10 (low = pressed) | |

1. Set time 55 s: 148.9 Hz. Timing capacitor 100 nF C0G ceramic or polypropylene film (not X7R, which drifts and ages against a window of plus or minus 5.5 %); timing resistor 27 k metal film plus a 5 k trimmer, set on the bench. The oscillator formula and the 4060's stated R and C limits were not read as numbers (UNVERIFIED), so the time is set and measured, not calculated. Pass window 52 to 58 s, never over 60 s (T8).
2. Rate check (F10). During every window the Mega measures the Q8 period: 1.72 s nominal, pass 1.62 to 1.82 s (the same 52 to 58 s). Outside the band, or no edge within 2 s of S4 breaking, or TMR still read back pulled in 60 s after S4 broke by the Mega's own clock: FAULT, K1 dropped. So a stopped or slow oscillator is found in the first seconds of the next window, not at a yearly test. At rest the rate pin must not toggle (R4).
3. Why a short pulse on S4 cannot extend a window (F2). A false DOWN drops the TMR drive, but the counter is cleared only if TMR really releases, and then the permit chain and rail L have opened. The Mega sees TMR released while S1 is made: FAULT. A false DOWN shorter than the 1 ms filter does nothing; one between the filter time and the relay's release time makes the relay chatter or hold and leaves the count alone.
4. Why this cannot be restarted by firmware: nothing from the Mega enters the timer; the three Mega copies each leave through their own gate. A new window needs the arm physically at DOWN, the relay released, and the arm leaving again. What a new window allows is bounded by the turnout node (4.4 C6 to C8).
5. Power-up, RESET and JP1 as in the table and 4.6.
6. Supply loss on the sensor rail: the 2N7000 gate falls, TMR drops, the section is dead.

Gate count for both arms (Z15 c): 74HC14: seven per arm (DOWN, nDOWN, S4 copy, REL, nQ14, latch status, rate) plus three shared (RST, RESET copy, POR) plus two per arm for SV (5.7) = 21 of 24 in four packages. 74HC08: three per arm (MR, latch set, TMR drive) plus four beam enable gates (5.9) = 10 of 12 in three packages. 74HC132: two per arm = 4 of 4 in one package. 74HC74: one per arm. Counted from this table; not laid out.

4060 pins: 12 MR, 11 clock in, 10 and 9 oscillator pins, 3 Q14, 14 Q8, 16 VCC, 8 GND. Pins 12, 11, 10, 9, 3, 16 and 8 are as read from the TI page 1 figure; pin 14 = Q8 is from memory of the 4060 pinout: UNVERIFIED. The text extraction of the figure was ambiguous for pins 6 and 7; neither is used. Re-read the figure before wiring.

### 5.4 K2 from the turnout node (N5)

```
TN keep-alive-switched 5 V accessory rail -> 470 ohm -> TN connector (2-pin) -> cable -> ZN J19 pin 1 -> TLP241A pin 1 (anode)
TLP241A pin 2 (cathode) -> ZN J19 pin 2 -> cable -> TN connector -> 2N7000 drain; source 0 V (TN); gate = one spare TN Mega pin, 100 k to 0 V
1 kohm across J19 pins 1 and 2 at the zone node (across the LED)
TLP241A pins 3, 4 (output) : between the K2 coil's (-) side and ZN 0 V
```

1. Current from the turnout node about 7.9 mA ((5 - 1.3) / 470); the 1 k shunt takes about 1.3 mA, leaving about 6.6 mA in the LED (6.3 mA if the forward voltage is 1.4 V), twice the 3 mA maximum trigger current. The shunt means a stray or coupled current under about 1 mA on a siding-length cable cannot light the LED. The LED forward voltage is UNVERIFIED (1.4 V max is a distributor listing).
2. The LED supply is the turnout node's rail that its own keep-alive relay switches (item J J-1), so a hung turnout node cannot hold K2 on. With the turnout Mega unpowered the gate is held at 0 V by the 100 k. That rail exists only as a proposal today (oval-B-node C-2, physical audit L-53 and L-54): UNVERIFIED as built.
3. The turnout Mega has pins to spare: 49 of 68 used with every proposal (physical-audit L-59); this makes 50. Its two TBD62083APG are full with 16 lamps (node-tc-bom:118-122), which is why a discrete 2N7000 is used. The design needs the Mega: a Nano has no free pin (L-106). D-539 leaves Mega or Nano open, so this is a dependency on that choice.
4. TLP241A: 4-pin DIP photorelay, pins 1 anode, 2 cathode, 3 and 4 output. From Toshiba's product page as returned by search, by the first check and again in this revision: off-state voltage 40 V, on-state current 2.0 A, trigger LED current 3 mA max, on resistance 0.15 ohm max, isolation 5000 Vrms, turn-on 5 ms and turn-off 1 ms max, output capacitance 300 pF typical. These meet the needs (at least 0.1 A, trigger at most 5 mA). Not from the PDF, which did not decode: UNVERIFIED until the electrical characteristics table is read. Still unread: off-state leakage, which must leave the coil far below 1.2 V (at 400 ohm, under 1 mA would be under 0.4 V; photorelay leakage is normally microamps).
5. The two nodes share no ground: the photorelay keeps the D-397 islands apart. The K2 cable is its own two-wire cable, not the Cat5e (D-412).

### 5.5 Servo

Per arm: J11 3-pin 2.54 mm servo header (SIG, V+, GND; the usual servo plug order). V+ as in 5.1. SIG from Mega D5 (A) or D6 (B) through 1 kohm, with 10 k to 0 V at the header. Gate QS is a logic-level P-channel MOSFET high-side switch, off at reset (gate pulled to the rail through 100 k, pulled low by a 2N7000 from Mega D7 or D8 with 100 k to 0 V), with 100 nF from gate to source so it turns on over a few milliseconds. The bulk 470 uF is upstream of QS on the servo rail (5.1); only 10 uF and 100 nF sit at the header. So QS does not switch a discharged 470 uF onto OKI-3 at each move. The OKI-78SR allows up to 3300 uF of load capacitance at an ESR above 0.01 ohm and has a 3.5 A current limit with hiccup (distributor excerpt of the Murata sheet, by the first check; UNVERIFIED against Murata's PDF). QS part not chosen: UNVERIFIED (at least 3 A, on resistance at most 0.1 ohm at 4.5 V gate drive). One move at a time per node.

A move: check K1 and K2 read back released; start pulses at the stored position; gate on; the servo rail sense (A9) is not read for 20 ms; ramp over about 1.5 s; hold 200 ms; gate off; pulses off and SIG low. A9 low must last 50 ms to count as an e-stop. Between moves the servo has no supply (option (a) of section 13). Rail dip at gate-on is measured in T12.

The servo figures (supply range, stall current, pulse timing, SIG input, what it does when powered with no pulses, twitch at power-on) are all UNVERIFIED for the AD002 (3.2).

### 5.6 Position sensors, per arm

| Sensor | Type | Made when | Goes to |
|---|---|---|---|
| S1 UP | Vishay TCST1103 slotted interrupter on plate 1's trailing edge | 77 deg to the stop at 84 deg | Mega |
| S2 DOWN | TCST1103, own body, on plate 1's leading edge | 0 to about 2.5 deg | Mega |
| S4 DOWN | TCST1103, own body, own plate (plate 2), own cable | as S2 | timer logic through the RC filter; buffered copy to the Mega |
| S3 UP | reed switch, NO, own magnet on plate 1 | 77 deg to the stop; open at or below 72 deg | K3 coil, supply side, own cable |
| S5 UP | reed switch, NO, own magnet on plate 2, axis crossed 90 deg to S3 | as S3 | K3 coil, 0 V side, own cable |

Places and windows in 3.4.

TCST1103 (Vishay 83764 Rev. 2.0, p.1 to 3): gap 3.1 mm, aperture 1 mm, emitter 60 mA max, resolution 0.6 mm; collector current 2 mA min at 20 mA as the first draft read it (the first check could not re-extract the table and found 4 mA typical: the 2 mA minimum is UNVERIFIED until re-read). Circuit: LED from 5 V through 180 ohm (about 21 mA); collector pulled up to 5 V with 4.7 k (needs 1.06 mA); low = beam made = at position. A dead LED, a broken wire or lost supply reads not at position.

The S4 cable and the RESET cable (requirement): run at least 50 mm from track feeders and rails, or screened with the screen to ZN 0 V at the board end only. Each has its RC filter at the board (5.3).

Reeds: Littelfuse MDSR-10 class (10 W, 0.5 A DC, 200 Vdc switching, pull-in 10 to 25 AT, per distributor tables as summarised by search; the datasheet was not read: UNVERIFIED). Load: one K3 coil, 30 mA at 12 V, 0.36 W, with the coil's diode. There is no holding magnet now, so the only other field sources are the servo motor and tools (T6). Reeds are kept, not lever switches, because they put no force on an arm that must stay put unpowered; the fallback is in 3.4 item 4.

### 5.7 Section voltage sense SV (N6)

Across the two section rails (J10 pins 2 and 4): 1 kohm 1 W in series with a 6N137 input LED, a 1N4148 anti-parallel (the dcc-feed note's network; about 10.5 to 14.5 mA at 12 to 16 V; about 0.21 W in the resistor at 16 V). 6N137 output with 1 k pull-up -> 74HC14 gate -> 220 ohm and a 1N4148 into 100 nF with 220 k to 0 V -> 74HC14 gate -> Mega pin (A6, A7), low = live. Time constant 22 ms: the pin reads dead about 20 to 30 ms after DCC stops. The Mega polls a level; there are no edge interrupts from SV.

Firmware: live with K1, K2, K3 or TMR read back released, lasting 100 ms or more, is a latched FAULT and an alert; the arm does not move. Dead 200 ms after all four are in is a FAULT (and proves the sense each cycle). SV sees voltage between the two section rails, so it reads live only when both rails are connected by some path; a single closed gap gives no reading by itself (5.2 item 2).

### 5.8 Arm signal (D-649)

Two-head dwarf: top red, bottom red, bottom yellow. 439 = R/R, 436 = R/Y (#263 dwarf forms). Reds from the 5 V lamp rail through 330 ohm to TBD channels; yellow through the gate of 5.2. About 10 mA each (LED forward voltages UNVERIFIED). Dark at power-up, then R/R. Yellow only in the full fed state, and the node also needs a fresh permit value: the permit packet is the arm signal's aspect packet from EX-RAIL (0 = Stop), so D-320 holds. #263 says its table never produces 436; the arm signal is the one exception and needs an arm location kind in #263 and #264 (8.2 item 1). Position: 3.3 item 2 and section 14 item 10.

### 5.9 Beams and readers

Four beam pairs per arm: arm line, SB1, SB2 and LB. TSAL6200 emitter (Vishay 81010 Rev. 2.4 p.1, p.2: 100 mA max, 1.35 V typ at 100 mA, 940 nm, plus or minus 17 deg) through a resistor and a TBD channel; TSSP4038 receiver (item J sheet: active low, 2.0 to 5.5 V).

Scan (time multiplexing). Four enable pins, EM1 to EM4, shared by the two arms (the arms are at opposite ends of the siding and cannot light each other's receivers). Each enable is ANDed with the 38 kHz carrier (Mega D9) in a 74HC08 gate, and the gate drives that beam's TBD input for arm A and for arm B. The scan has five slots of about 10 ms: EM1, EM2, EM3, EM4, none. A receiver is 'clear and proven' in a scan only if it reads made in its own slot and broken in the other four. So a receiver stuck 'made', a receiver lit by another beam's emitter or by reflection off a vehicle, and a lost carrier are each found within one scan (about 50 ms), not only at a self-test before the raise. Anything else reads broken. Slot length against the TSSP4038's response time is UNVERIFIED (not in the item J sheet).

LB geometry. The beam runs from (x = 0, 26 mm one side) to (x = L_sec + 94 mm, 26 mm the other side), 544 mm for a 450 mm section, at about 6 deg to the track. Its offset from the track centre is 26 - 52 x / 544 mm. A vehicle body of half-width b blocks it where that offset is within b: for b = 17 mm, from x = 94 mm to x = 450 mm, the inner gap. General rule: uncovered length at each end = beam length x (w - b) / 2w, with w the emitter and receiver offset. Height: set so the lowest vehicle on the roster (an empty flat car's side sill, about 12 to 14 mm above the rail, UNVERIFIED) blocks it over its whole length; the blade at 25 mm passes above it. The receiver stands 94 mm beyond the inner gap, past the arm, and one of the two ends stands between the siding and the main (a 9 mm strip at 61 mm centres with 26 mm outlines; the TSAL6200 is 5 mm and the TSSP4038 about 5 x 7 mm): UNVERIFIED against D-644.

What LB leaves. (a) A vehicle wholly inside the first 94 mm that also misses SB1 at 47 mm: it must be under 47 mm long. (b) A vehicle narrower than 17 mm half-width or lower than the beam. (c) Scatter: on axis the emitter gives far more light than the receiver needs (from memory, about 40 mW/sr at 100 mA against a threshold under 1 mW/m2: UNVERIFIED), so a vehicle might not darken the receiver unless the emitter current is set low. Requirement: each emitter's resistor is set at commissioning so the receiver has 3 to 5 times its threshold, no more; proved by T21 (every roster vehicle at 25 mm steps along the section must read broken). (d) If T21 fails for LB, the fallback is cross beams at a pitch shorter than the shortest vehicle, read through a shift register; not drawn.

Two PN532 V3 readers per zone node on Serial1 and Serial2 (item J sheet: 5 V TTL on UART; header pad order, shifter and 115200 baud tolerance UNVERIFIED there). 15 PN532 V3 kits and a pack of 50 tags (25 mm, ISO 14443A, S50 1K) are on order (D-687). Reader lead length from the board to each arm is up to 3 m here: UNVERIFIED at that length (D-409 (5) asked for a short lead).

### 5.10 Connectors on the zone node board

Proposed types; none is chosen or checked for mating, current or length (UNVERIFIED): pluggable 3.5 mm screw terminals for power, track, relay and e-stop wiring (the CSB1's own track terminals are this kind, ex-csb1.toml J101); 2.5 mm pitch wire-to-board headers for sensors and lamps; RJ45 for CAN as on the turnout nodes.

| Ref | Pins | Voltage, current | Goes to |
|---|---|---|---|
| J1 | +12 V, 0 V | 12 V, 1.3 A worst | GST40A12 P1J plug through a barrel-to-terminal adapter (adapter rating UNVERIFIED, as item J) |
| J2, J3 | CAN in, CAN out | CAN only; pins 4 and 5 open (D-412) | Cat5e chain, isolated transceiver (ISO1042, D-397); node id and link spec not assigned |
| J4 | DCC A, DCC B | track voltage, about 15 mA | District bus tap, upstream of every BD20 loop |
| J5 | pole 1 in, pole 1 out, pole 2 in, pole 2 out | 12 V; pole 1 0.18 A (six coils; the two TMR coils are fed before it), pole 2 about 0.5 A | Zone e-stop ES1 or ES2, two spare NC poles (UNVERIFIED that they exist); two separate cables |
| J6 | +5 V, 0 V, LOWER A, LOWER B, RESET, fault lamp | 5 V, under 20 mA | Zone panel; RESET wire as 5.6 |
| J10 A, B | bus rail R in, section rail R out, bus rail L in, section rail L out | track voltage, one train | Bus (upstream of every BD20) and section rails, 18 AWG |
| J11 A, B | SIG, V+, GND | 5 V, about 1 A stall (estimate) | Servo, 22 AWG, about 0.2 V drop over 2 m at 1 A |
| J12 A, B | +5 V, 0 V, S1, S2 | 5 V, about 45 mA | Interrupters S1, S2 |
| J13 A, B | +5 V, 0 V, S4 | 5 V, about 22 mA | Interrupter S4, own cable, routed as 5.6 |
| J14 A, B | S3 a, S3 b | 12 V, 30 mA | Reed S3, own cable |
| J15 A, B | S5 a, S5 b | 12 V, 30 mA | Reed S5, own cable |
| J16 A, B | +5 V, 0 V, RX1 to RX4 | 5 V, a few mA | Beam receivers |
| J17 A, B | +5 V, EM1 to EM4 | 5 V, one emitter on at a time | Beam emitters |
| J18 A, B | red +, top red -, bottom red -, yellow + (gated), yellow - | 5 V, 10 mA each | Arm signal |
| J19 A, B | LED +, LED - | 5 V, 8 mA | K2 link from the turnout node |
| J20 A, B | GND, VCC, TX, RX | 5 V, 181 mA worst (item J) | PN532 reader |

### 5.11 Power per zone node (estimates unless a sheet is named)

| Load | Current | At 12 V |
|---|---|---|
| Logic rail: Mega and CAN about 0.3 A, two PN532 at 0.18 A, keep-alive coil 0.106 A (sheet) | 0.77 A at 5 V | 0.38 A, 4.5 W (85 % buck efficiency assumed) |
| Sensor and lamp rail: six interrupters 0.13 A, emitters 0.04 A (one on per arm at a time), lamps 0.04 A, optos, pull-ups and logic | at most about 0.40 A at 5 V | 0.20 A, 2.4 W |
| Servo rail, one stall | about 1.0 A at 5 V (AD002 stall current unknown) | 0.49 A, 5.9 W, brief |
| Relay coils, both arms in a passage at once: 8 x 30 mA (sheet) | 0.24 A at 12 V | 2.9 W |
| Worst case | | 1.30 A, 15.6 W (39 % of the GST40A12's 3.34 A) |
| Idle | | 0.57 A, 6.9 W |

OKI loads against the 1.2 A derated figure: logic 64 %, sensors 33 %, servo 83 %. KA pole 1 has at most 0.24 A of coils (3 A inductive rating); pole 2 about 0.5 A.

## 6. Pin budget per node

Zone node Mega. Not used: D0, D1 (D-439), D13, D20, D21 (part file). 65 usable.

| Pins | Function | Count |
|---|---|---|
| D2 | MCP2515 INT (INT4) | 1 |
| D3 | DCC tap, 6N137 (INT5) | 1 |
| D4 | Keep-alive pulse | 1 |
| D5, D6 | Servo SIG A, B | 2 |
| D7, D8 | Servo gate A, B | 2 |
| D9 | 38 kHz carrier (Timer2B per the part file) | 1 |
| D10 | RESET copy | 1 |
| D11, D12 | K1-A, K1-B drive | 2 |
| D14, D15 | Timer rate A, B (4060 Q8) | 2 |
| D16, D17 | Reader B on Serial2 | 2 |
| D18, D19 | Reader A on Serial1 | 2 |
| D22 to D29 | Arm A: S1, S2, S4 copy, K1, K2, K3, TMR read-backs, timer latched | 8 |
| D30 to D37 | Arm B: the same | 8 |
| D38 to D45 | Beam receivers, four per arm | 8 |
| D46 to D49 | Beam emitter enables EM1 to EM4, shared by both arms | 4 |
| D50 to D53 | SPI to the MCP2515 | 4 |
| A0 to A5 | Arm signal lamps: top red, bottom red, yellow, per arm | 6 |
| A6, A7 | SV-A, SV-B | 2 |
| A8, A9 | Permit chain sense, servo rail sense (together they show the e-stop) | 2 |
| A10, A11 | LOWER A, LOWER B | 2 |
| A12 | Panel fault lamp | 1 |
| A13, A14 | Yellow-gate sense A, B | 2 |
| Used | | 64 of 65 |
| Spare | A15 | 1 |

Against the first draft (61): the receivers go from six to eight, the emitter enables from six to four, and RESET copy and two timer rate pins are added. The D-635 stop-point sensors do not fit here; put them on the turnout nodes. Driver channels: P1 arm A (3 lamps, 4 emitters) and the panel lamp, 8; P2 arm B, 7; P3 K1-A and K1-B, 2; 17 of 24. UNVERIFIED: the Cirkitt check of this map; Servo library timer use (Timer5 from memory, so no clash with Timer2 on D9); NmraDcc on INT5; D2 = INT4, D3 = INT5 and D9 = OC2B are from the part file and memory.

Turnout node Mega (each end): one more output for the K2 link, 50 of 68 (L-59 basis). Its approach reader, approach block BD20, point contacts, foul beams, DCC tap and CAN are already in its plan. UNVERIFIED against the final controller choice (D-539) and against any drawing: none exists for the approach reader's position.

## 7. How the loco identity is proven at both nodes (N1)

### 7.1 The path

1. Roster slots. Each loco allowed on beer runs gets a slot number n from 1 to 15.
2. The packet. EX-RAIL sends `ASPECT(address, value)`, a DCC extended accessory packet. DCC-EX's reference lists `ASPECT( address, aspect )` as the command for extended accessories. DCC-EX sends values 0 to 31 only and adds 3 to the address (DCC.cpp on master, read by the first check; tag 5.6.6 not checked). Value 0 = no permit (Stop, D-320). Value n = entry for slot n. Value n + 16 = exit for slot n. Value 16 is not used. So each node learns the direction from the CSB1, not from the other node (F3).
3. Addresses. Each arm has one address in a block of its own, apart from the signal addresses, so an addressing slip in a signal's aspect packet (codes 1 to 29) does not land on an arm. With 15 slots in two directions the values cannot be kept clear of the aspect codes; the separation is by address. For the P5-128 address plan. The NmraDcc output address against DCC-EX's +3 offset (RCN-213) is a commissioning check (T20).
4. One sequence per arm (F6). Not one per route. The sequence for an arm tests the latches for that arm's (slot, direction) pairs in a fixed order every second. Exactly one set: it sends that value. None set: it sends 0. More than one set: it sends 0. So two beer routes to the same arm can never interleave n and 0. Sketch only, not for flashing (UNVERIFIED on 5.6.6): IF tests on the latches, one `ASPECT(arm_address, value)`, a 1000 ms delay, FOLLOW itself. Each beer route is written for one loco (SENDLOCO), so the values are constants.
5. Decoding. Each node reads the packet on its own 6N137 tap with NmraDcc. Its extended accessory branch needs FLAGS_DCC_ACCESSORY_DECODER set and FLAGS_MY_ADDRESS_ONLY clear, passes the raw third byte as the state to `notifyDccSigOutputState(Addr, State)`, and does not filter duplicates (NmraDcc.cpp on master, read by the first check; NmraDcc.h 2.0.6 read for the first draft).
6. Acceptance. DCC-EX sends each accessory command as a burst of repeats (four by the source, #263 4.4), so 'two packets in a row' is met by one command. A node therefore accepts a value only when it has seen it in two bursts at least 0.5 s apart with no other value between. One valid packet with 0 drops K1 and K2 at once. Any second non-zero value for the arm before a 0 drops the permit and locks out until 0 has been seen in two bursts.
7. The slot table. Each node holds a commissioned table: slot -> DCC address -> tag UIDs. It is written at the bench (D-439). Each node puts the table's CRC in its CAN frame; a mismatch between the nodes, or with the Pi's roster, blocks every raise and is shown on the dashboard.
8. The compare. On an entry the turnout node compares n with the tag its own approach reader read (4.4 C5), and the zone node compares n with the tag its own reader reads at the section (4.1 step 13). Each node also refuses if the other's frame shows a different value.
9. The visit record. When an entry ends (arm back at DOWN) the zone node writes slot n and the arm to EEPROM. An exit needs it (4.3 R7). It is cleared when the exit ends. After a zone node restart it is used as stored, once the person at the zone has cleared the restart FAULT (4.6). It is not proof after a restart: if a train was changed by hand while the node was down, the record is stale and nothing in the node can tell. That is a rule for people handling trains in a zone (section 14 item 11).

The Pi never writes to CAN (D-400). It learns the tag from the turnout node's frame and authorises through the CSB1 latches, as it does for 'lined' (D-587).

### 7.2 What this proves and what it does not

1. A wrong train with a readable tag at an entry: stopped. Its tag is not in slot n at the turnout node (no K2), and not at the zone reader (K1 cut).
2. A wrong train with no tag or an unreadable one at an entry: stopped. No read of n at the turnout node means no K2.
3. One wrong identity at the Pi: stopped by the two node reads, which do not pass through the Pi.
4. A wrong table entry at commissioning: not caught by the nodes if both hold the same wrong table. The CRC only proves the tables are equal. A person checks each tag against its loco at commissioning (T14).
5. A permit for slot n from the CSB1 with no route locked (N7): see section 8, N7.
6. Between leaving the approach block and the zone read. Once L has left TN-A's approach block (on the turnout, before the arm signal), the turnout node has no reading that ties the feed to the loco it read. During that stretch K2 is held on: permit fresh, points lined and locked, district live, ZN's frame good, T_in not run out, and no other tag at the approach reader. What ties the feed to L there is that TN-A let one train past a locked turnout, and then the zone node's own read of slot n before SB2. That second read is one reader in one processor. If it fails or is wrong, K1 opens at the SB2 line; if the zone node says 'read' falsely (a zone node fault), the turnout node believes it. So for that stretch the identity proof is one read, not two, and the two-relay independence is against a node fault only before the train moves. Stated for the host (section 14 item 1).
7. Exits: the turnout node has no read of its own at all (4.2 item 2). What it has of its own: the exit value decoded on its own tap, its points, and its approach block clear with its reader silent (nothing is coming in). A train coming in from outside during an exit permit is cut by the order rule and by the turnout node's hold need H6.
8. A zone node restart loses nothing that the design leans on: the restart FAULT blocks every raise until a person has looked; the visit record is the one stored item, with the limit in 7.1 item 9.

UNVERIFIED, to check before any build: that EX-RAIL on 5.6.6 can repeat an ASPECT in a loop at 1 s beside normal traffic, and its repeat count; the expiring latch (route-c-check: LATCH has no expiry, a pattern must be written and bench-tested); the CSB1's firmware version (H3); tags in the roster (none today, roster.toml) and KITT LINK's tag field; that a turnout-node approach reader stands where a train waits at each facing signal on the full layout (no full-size reader plan exists).

## 8. The earlier findings and #263

### 8.1 N2 to N10, answered by id

- **N2 (arm lifted over a live section).** Gone under D-662: no fault response moves the arm. 'Section live with a relay open' and 'section beam broken with no permit' latch a FAULT and an alert and leave the arm where it is. SV has 22 ms of hardware smoothing and the firmware wants 100 ms before it latches, so one wheel crossing a joiner does not latch. What stays true: the node cannot kill the district; the alert goes to the Pi, which can ask the CSB1 to stop (firmware path, section 14 item 3).
- **N3 (stay-alive limited the wrong locos).** The section is sized for every vehicle that can reach an arm, at the highest speed it can have there, not for beer locos at the cap (9.2). A loco whose measured run-on does not fit does not run on the full layout, or has its stay-alive limited.
- **N4 (60 s must include the lowering).** The lowering starts when the tail has cleared the arm line, and the whole cycle from the arm leaving DOWN to the arm back at DOWN must fit a 52 s minimum window. Section 9.3 gives the budget: about 39 s of travel on an automatic run, about 31 s on a hand drive. At creep (5 scale mph, 25.7 mm/s) 39 s is only 1.0 m. So either the entry up to the arm is made at about 10 scale mph with creep only after the arm, or the 60 s goes back to the owner (D-656). To settle from the D-644 measurements.
- **N5 (turnout node has no free driver channel).** Drawn in 5.4. It needs the Mega (D-539 dependency). Districts: the siding, both arm sections, both end turnouts and the zone node's tap must be in one district (D-581 pattern); the tap then proves the district that feeds both sections. If a layout cannot place its gaps that way, the zone node needs a second tap on its one spare pin (whether NmraDcc can take a second input is UNVERIFIED): open until the district plans exist (9.4 for the oval).
- **N6 (edge counting beside DCC decoding).** SV is a level made in hardware (5.7) and polled. No pin-change interrupts. T20 still counts DCC packet errors with both readers running.
- **N7 (both permits act on the same DCC request).** True and stated: K1 and K2 are independent against a fault in either node, not against a wrong command from the command station side. Each node also needs its own reader's tag to match the commanded slot on an entry. So a stray or wrong entry permit for slot n feeds the section only if the loco standing at the facing signal really is slot n's loco, with the turnout already lined and locked at the turnout node. The residual is 'the right loco admitted without a locked route'. Fault row 33. A stray exit permit has less behind it (7.2 item 7).
- **N8 (timer status contact proves nothing unless force-guided).** The timer relay is a G7SA-2A2B, forcibly guided to EN 50205 Class A, and it drops at the end of every cycle, so its NC read-back proves both its NO contacts opened each time; a weld is found before the next raise. S4 stuck made: TMR never pulls in, so the permit chain never closes. A short false DOWN in a window cannot clear the count (5.3 item 3). The timer's rate is checked on every window (5.3 item 2).
- **N9 (feed, lower, feed again without end).** The bound is in the turnout node and rests on things the zone node cannot make: one K2 closing per approach read on an entry, one per permit session on an exit, and 60 s between closings (4.4 C6 to C8). A gap in the Pi's latch refresh (0, then n again) starts a new session but not a new approach read. Each feed is bounded by the timer; the number of feeds is bounded by the turnout node.
- **N10 (small errors).** (a) No magnet chain is left. Where a driver is named it is on the (-) side of its coil. (b) Timer logic on the 5 V sensor rail; TMR coil on 12 V; both in 5.11. (c) No counterweight and no balance mass; plate clearance in 3.1 and T4. (d) Wording is 'no single fault can light yellow'. A short across all three gate contacts is found by the yellow-gate sense (5.2), which must read low at rest on every cycle.

### 8.2 #263 3.10 at ba2ff405: each line left for the arm design note

1. **Arm location kind.** Needed in #263 and #264: a signal with no turnout, aspects 439 and 436 only, driven by the zone node. Its address is in the arm address block (7.1 item 3).
2. **Controller backstop for a beer siding off a second turnout (a throat, a back-to-back pair).** Not covered here. This design assumes one turnout at each end, each with its own node and approach reader.
3. **How need 5 treats the far dead section.** The arm section is not on any BD20 (5.2 item 1). Its occupancy is a field in the zone frame per arm: EMPTY (all four beams clear and proven in the present scan), OCCUPIED, or UNKNOWN (frame stale, node restarting, a beam not proven); only EMPTY counts as clear (D-001). Entry at arm A: the route's block set is section A (EMPTY before the feed, then 'fed' under need 11) and the siding body (its BD20, read live; the siding body is always live). Section B is not in the entry's block set: the train stops at its spot inside arm B. Section B is the overlap beyond the stop: arm B down, K relays released, SV-B dead. It still has to be EMPTY in practice, because a broken beam there is a latched FAULT and any FAULT on the node blocks every raise (4.3 R5). Exit at arm B: the block set is section B (EMPTY, then fed) and the blocks beyond the far turnout; section A is not in it. The same holds with A and B swapped.
4. **Dead section against D-589 PQ-117.** An arm section is a switched part of a live district, not a dead district: PQ-117's e-stop of every loco does not apply to it. Its own rule is item 3.
5. **Side and length of the section; a barrier for a leaving train only if the section lies between the spot and the exit arm.** Side: outside the arm, between the arm and the turnout, at each end (3.3). For a leaving train the order is arm first, then the section: the section stops it before the turnout, but does not protect the blade (3.5, fault 49). Length: 9.2. The oval: 9.4.
6. **A sensor that proves the section empty.** Four beams per arm: need no track current; cover the whole length (LB with SB1; limits in 5.9); read broken on any failure (scan rule); see a vehicle with no tag. And the speed-0 condition for every loco not authorised for the zone is in 4.1 step 2, as a Pi-side and CSB1-side condition; it is not something a node can prove.
7. **Who lowers the arm after a run-out.** A person at the zone, with the LOWER button, then RESET (4.6 item 5). The node does not lower it by itself in a FAULT.
8. **Whether the raise waits until the train stands in the approach block.** Yes: raise need R2 wants the turnout node's read of slot n with its approach block occupied. So the window does not run while the train is still on its way to the facing signal.
9. **Hand-driven runs.** 4.5; time budget in 9.3.

## 9. Keep-alive and momentum run-in length

### 9.1 What the dead section can and cannot stop

A vehicle loses track power only when every one of its linked pickups is inside the section. Until then it feeds itself, and the section rails, from the live side (SV reads live). So:

1. Run-in starts when the last linked pickup of the last bridging vehicle crosses the outer gap. A lit car, a sound car or a tender with pickups on both trucks bridges the gap in the same way as a loco, and while it straddles the gap it feeds the section rails and so the loco ahead of it.
2. A train with a powered unit or a bridging car behind the head is not stopped until that vehicle is in the section. A loco pushing cars from outside will push them past the arm before it reaches the gap. The dead section stops head-end single-unit trains with no bridging car behind the loco. For anything else only the signals, the Pi cap and the lowered blade remain. This is a limit of the D-653 pattern, not of this drawing; it is stated for the host (section 14 item 2).
3. For a train moving out of the siding the arm comes first and the section second (3.5, fault 49).

### 9.2 Length

L_sec >= P + R(v_max) + M, and L_sec >= x_cut + R(v_entry) + M, where:

- P = the longest span between linked pickups of any vehicle that can reach the arm: locos, tenders, and lit or sound cars with pickups on more than one truck (UNVERIFIED, D-644);
- R(v) = run-on distance on dead track from speed v, measured in T15 for each loco. With a stay-alive of t seconds it is about v x t plus the plain coast;
- M = 50 mm margin plus 30 mm for the plain coast until T15 gives figures;
- x_cut = 230 mm, the SB2 line: an assumed longest loco of 250 mm, plus 30 mm, less the 50 mm the reader stands before the gap (250 + 30 - 50);
- v_max = the highest speed any train can have at the outer gap, not the cap on the beer route. A train that has passed a 439 is not obeying a cap. v_max is the line speed on the approach, or what the lined turnout allows, whichever is lower; it is not known (UNVERIFIED);
- v_entry = the permitted train's entry speed. HO at 1:87.1: 1 scale mph = 5.13 mm/s, so 5, 10, 15, 25 and 40 scale mph are 25.7, 51.3, 77.0, 128.3 and 205.3 mm/s.

Run-on from stay-alive alone (mm):

| Speed | 0 s | 1 s | 2 s | 5 s |
|---|---|---|---|---|
| 5 scale mph | 0 | 26 | 51 | 128 |
| 10 scale mph | 0 | 51 | 103 | 257 |
| 15 scale mph | 0 | 77 | 154 | 385 |
| 25 scale mph | 0 | 128 | 257 | 642 |
| 40 scale mph | 0 | 205 | 411 | 1026 |

Section length P + v x t + 80 (mm), for a 200 mm pickup span:

| v_max | no stay-alive | 1 s | 2 s | 5 s |
|---|---|---|---|---|
| 15 scale mph | 280 | 357 | 434 | 665 |
| 25 scale mph | 280 | 408 | 537 | 922 |
| 40 scale mph | 280 | 485 | 691 | 1306 |

For a 150 mm span subtract 50; for 250 mm add 50. The right train, cut for a missed read while entering at 10 scale mph: 230 + 103 + 80 = 413 mm with a 2 s stay-alive, 310 mm with none.

Working figure: 450 mm. It covers a 200 mm span with a 2 s stay-alive only up to 15 scale mph. It does not cover a train arriving faster with a stay-alive: at 25 scale mph that train needs 537 mm. So one of these has to hold, and none is decided (section 14 item 7): (a) the section is made as long as v_max needs; (b) no vehicle with a stay-alive over a stated time runs on the layout; (c) v_max is held down by something other than a signal. The fail-up note read about 1 ft between the loading entrance turnout and T-E from a schematic that is not to scale; whether even 450 mm plus the fouling distance, the signal and the arm fits there is UNVERIFIED and may decide the design at that end. Rule for the roster: a loco whose measured run-on at v_max exceeds L_sec - P - 50 mm does not run on the layout, or its stay-alive time is limited in the decoder (some decoders have a CV for this; not read for any KITT decoder, UNVERIFIED). No record shows which locos have a stay-alive.

### 9.3 The 60 s window (N4)

| Part of the cycle | Automatic run | Hand drive |
|---|---|---|
| Raise, K3 in, K1, frame to the turnout node, K2, SV live | about 3 s | about 3 s |
| Frame 'fed' to the Pi, latch, EX-RAIL, proceed at the facing signal | about 3.5 s (UNVERIFIED; #263 4.4 refresh 1 to 2 s) | about 3.5 s |
| A person sees the aspect and opens the throttle | none | about 8 s (assumed) |
| Tail clear of the arm line, 1 s hold, K1 and K2 out, lowering, DOWN | about 3.5 s | about 3.5 s |
| Margin | 3 s | 3 s |
| Left for travel from a 52 s window | about 39 s | about 31 s |

Permit decoding (two bursts, 1 s or more) and the wait for the train to reach the facing signal come before the raise and are not in the window (8.2 item 8).

Travel distance D = facing signal to the arm line, plus the train. Minimum mean speed: automatic, D / 39 s: 1.25 m needs 32 mm/s (6.2 scale mph); 1.75 m needs 45 mm/s (8.7); 2.5 m needs 64 mm/s (12.5). Hand drive, D / 31 s: 40 mm/s (7.9), 56 mm/s (11.0), 81 mm/s (15.7, over a 15 scale mph cap). At 5 scale mph the same distances take 49, 68 and 97 s. D and the creep speed (D-517 DR6) are not measured. A run-out needs a person at the zone and, if the train is in the section, a train moved by hand (fault 6), so on hand drives run-outs must be rare, not routine: the 60 s goes back to the host with these figures (section 14 item 5).

### 9.4 The test oval's north bypass (D-642, D-685)

D-642 puts an arm on the oval's north bypass once the spots are chosen, and D-685 says the oval's system is perfected first, so this is where the design would be built first. As drawn in sections 3 to 9 it does not fit there.

1. Room. The layout README gives 'about 22"' (559 mm) between the bypass turnouts, from assumed #4 or #5 turnouts; it is not measured. Two sections at the shortest tabled length (230 mm: 150 mm span, no stay-alive) take 460 mm and leave 99 mm between the arms for the spot and the train. Two at 450 mm do not fit at all. One section of 280 mm (200 mm span, no stay-alive) leaves 279 mm inside the arm; one of 450 mm leaves 109 mm. The reader 50 mm outside the outer gap and the arm signal would stand on the turnout's diverging leg, and LB's receiver 94 mm inside the arm.
2. So two arms with sections cannot be built on the north bypass as it is (rule 4a). One arm with one section fits only with a short section, which means no stay-alive on any loco that can reach it and a short pickup span, and it leaves room for about one short loco and a car. D-651 leaves the oval's arm count to D-642.
3. Choice for the host (section 14 item 12): (a) one arm, at one end, with a section sized from measured locos, the far end closed by its turnout held against the bypass and the signals alone; (b) no oval arm until a longer siding exists, and the zone node, timer, relays, beams and permit path are proven on the bench and on a test length of track instead; (c) lengthen the bypass. Putting the sections outside the turnouts, with the turnouts inside them, is not offered: the turnout's rails are shared with the main, so a dead section there cuts the main too.
4. Districts (D-440: B2 on the command station; A1 and A2 on the booster, split at block gaps). The README puts T1 in the west curve block and T2 in the east curve block, with the bypass a block of its own. The one-district rule of N5 needs the bypass, both turnouts (so both curve blocks) and the zone node's tap in one district. No record read here says which blocks are in A1, A2 or B2: UNVERIFIED. If the curves are in different districts the rule cannot be met on the oval and the second tap comes back as a card (D-581).
5. The south bypass is barred (D-323) and gets no arm (D-642).

## 10. Fault table

Told: ZF = zone frame on CAN (the turnout nodes act on it; the Pi hears it and the dashboard alerts). PL = zone panel fault lamp. AS = arm signal 439 or dark. FS = facing signal 439. 'Latched' means a person at the zone clears it (4.6 item 5). Rows 1 to 48 keep their numbers from the first draft; rows 49 to 61 are new.

| No. | Single fault | Arm | Feed | Train | Who is told |
|---|---|---|---|---|---|
| 1 | 12 V to the zone node lost | stays | dead (all coils off, both rails open) | stops in the section if in it; else held at FS | frames stop: turnout nodes and Pi see stale in 2.5 s; AS dark. On return: restart FAULT (row 55) |
| 2 | Zone node hang, reset or brown-out | stays (servo feed opened by keep-alive) | dead (keep-alive opens the chain) | as 1 | as 1 |
| 3 | Zone node hang with the keep-alive contact welded | stays | K1 may stay on; K2 dropped by the turnout node on the stale frame; timer ends the window in 60 s | stops in the section | stale frame; found by T7 and a periodic keep-alive test |
| 4 | Zone e-stop pressed | stays, even mid-stroke | dead | stops in the section | ZF (chain and servo rail sense both low), PL, AS; latched if a move or passage was cut |
| 5 | Master e-stop | stays | dead (track power off) | stops | CSB1; ZF if the node is still powered |
| 6 | Timer runs out at 60 s (slow train, stall) | stays up | dead, latched in hardware | stops in the section if still in it. It cannot be driven out of a dead section: a person moves it by hand | ZF, PL, AS. Person: train clear of the arm line, LOWER, RESET; the firmware FAULT clears only with the section empty |
| 7 | Timer runs out early | stays up | dead, latched | as 6 | as 6; the rate check names it (nuisance) |
| 8 | Timer contact welded (TMR NO-a or NO-b) | normal | bounded only by K1, K2 firmware until found | normal | TMR read-back stays 'pulled in' at rest, and the counter is not cleared (REL false): FAULT before the next raise, ZF, PL |
| 9 | Timer oscillator dead, slow or fast (resistor open or drifted, leaky capacitor) | normal | window not bounded by the hardware timer in that cycle; K1 dropped by the rate check | cut in the section if it had started | Rate pin: no edge in 2 s, or period outside 1.62 to 1.82 s: FAULT in the first seconds of the window, ZF, PL. Also T8 |
| 10 | S4 stuck made (reads DOWN) | will rise | never fed (TMR never pulls in) | waits at FS | ZN: S4 copy against S2 for over 300 ms, FAULT, ZF, PL |
| 11 | S4 dead (reads not DOWN) | stays | timer runs and latches after 60 s | waits | ZF, PL |
| 12 | S1 or S2 stuck, dead or plate lost | stays | not fed: S1 made at rest refuses the raise (R4); S2 lost refuses it; S1 dead gives no K1 | waits at FS | ZF, PL, AS |
| 13 | One reed welded or held by a stray magnet | normal | the other reed still opens K3 | normal | K3 read-back against S1: FAULT when they disagree |
| 14 | Both reeds closed by one field (tool, servo motor) with the arm down | down | K3 in only if TMR is in (arm left DOWN), so not at rest; then K1, K2 still needed | waits | K3 closed with S1 not made: FAULT, ZF |
| 15 | K1 welded | cannot move (NC-b open) | K2, K3 and TMR still open it | waits | K1 read-back: FAULT, ZF, PL. Not cleared by RESET until repaired |
| 16 | K2 welded, or the turnout node or its 2N7000 holds K2 on | cannot move (NC-b open) once K2 is in | K1, K3 and TMR still open it | waits | K2 read-back in before K1: FAULT, ZF |
| 17 | K3 welded | normal | K1, K2 and TMR still open it | waits | K3 read-back with S1 not made: FAULT |
| 18 | TBD package P3 fails on (both K1 driven) | cannot move | K2, K3 and TMR still open it | waits | read-backs: FAULT |
| 19 | Zone node firmware runaway, keep-alive still pulsing: raises, drives K1, repeats | moves as commanded, only while K1 and K2 are out | Entry: fed only if the turnout node's own close needs are met (its own decode, its own tag read with the approach block occupied, points), once per approach read, 60 s apart, each feed at most 60 s; then held only until T_in unless the zone node also claims the read. Exit: fed on the CSB1's exit value as the turnout node decodes it, its points, and its approach block clear; the identity part rests on the zone node's word | Entry: the right loco may be admitted without the zone node's checks. Exit: whatever stands in the siding may be let out | turnout node sees inconsistent frames; Pi sees arm moves with no permit: alert |
| 20 | Turnout node firmware runaway (K2 on) | normal | K1, K3 and TMR still needed | normal | ZN: K2 in when not expected, FAULT |
| 21 | Servo signal broken, shorted or noisy | may not move, or stops part-way; cannot move while fed | not fed (no UP proof) or already dead | waits | move time-out 2.5 s: FAULT, ZF, PL |
| 22 | Servo gate stuck on | powered whenever K1 and K2 are out and the rail is up; holds or twitches; at most 0.47 N down at 37 mm | no effect (cannot be powered while fed) | none | servo rail current not sensed: found only if the arm leaves a window (S1, S2), FAULT. Latent |
| 23 | Servo power lost mid-stroke (fuse, OKI-3, gate) | stops part-way and stays | dead | waits | time-out: FAULT, ZF, PL; a blown F3 also shows as A9 low with A8 high (row 52's rule) |
| 24 | Unpowered servo does not hold: arm drifts from UP while fed | drifts | reeds open, K3 drops: dead | stops in the section | S1 lost without a command: FAULT, ZF |
| 25 | Arm drifts from DOWN at rest | drifts | S4 breaks: timer window opens, runs out, latches; never fed without K1 and K2 | none | S2 lost without a command: FAULT, ZF, PL |
| 26 | A person pushes a raised arm down, or lifts a lowered one | moves; a lifted blade returns | as 24 or 25 | stops if in the section | as 24 or 25 |
| 27 | A hand, car or can under the blade as it lowers | stops on it, at most 0.47 N at 37 mm and 0.18 N at the tip; stays there | dead (lowering only with the feed off) | none | S2 not made in 2.5 s: FAULT, ZF, PL |
| 28 | Torsion spring broken | will not follow the horn down; stays up, or settles by its out of balance | dead when the reeds open | none | as 27 |
| 29 | CAN lost | stays | route set: K1 dropped by ZN, K2 by the turnout node, within 2.5 s. Idle: stays dead | stops in the section, or waits | both ends see stale frames; FS 439 |
| 30 | DCC tap dead at either node | stays | that node's relay drops or never closes | stops or waits | that node reports district dead |
| 31 | Corrupted permit packet (wrong value) | stays | two bursts 0.5 s apart needed; a wrong n matches no tag read | waits | ZF: value mismatch |
| 32 | Wrong identity from the Pi | may rise | the turnout node's own read does not match: no K2 | waits | ZF |
| 33 | Permit for slot n sent with no route locked (console command, other throttle, Pi-side fault) (N7) | rises | Entry: fed only if slot n's own loco is at the facing signal and the turnout node holds the points lined and locked. Exit: fed if the visit record holds n and the points are lined | the right loco may be admitted, or let out, without a locked route | Pi sees a feed with no route: alert. Not prevented in hardware |
| 34 | Missed read at the zone reader | stays up | cut at the SB2 line | the right train stops in the section | FAULT latched, ZF, PL (nuisance; rate from T14) |
| 35 | Wrong train passes the signals into a dead section | stays down | dead | stops in the section if its run-on from its real speed fits and it is a head-end single unit (9.1, 9.2) | a beam broken with no permit: FAULT latched and kept in EEPROM, alert; SV may read live while it bridges |
| 36 | Wrong train propelling cars, or with a rear powered unit or a bridging car | stays down; the blade is pushed along the track and trails: at most 0.5 N on the vehicle by requirement (3.5), not yet shown | dead | cars pass the arm; the loco stops when it is in the section | as 35. Not stopped by this design (9.1) |
| 37 | Follower enters behind L while the section is fed | stays up until the tail-clear cut | cut when L's tail clears the arm line, or at once if its tag is read at either reader | follower stops in the section | FAULT 'follower', ZF |
| 38 | One rail gap closed (joiner creep, a wheel standing on it, a feeder short on one rail) | stays | dead: the other rail is still open | not fed | Rail R: SV live between steps 7 and 10 of the next cycle, FAULT. Rail L: not seen in service; found by the meter test in T19 (latent) |
| 39 | SV sense dead | stays | normal | normal | found at the next feed (dead with all four in); between feeds row 57 would not be seen |
| 40 | Yellow driver stuck on | stays | normal | normal | yellow can still light only while the three gate contacts are closed; AS may show 436 after L enters until the cut; FS is at 439 |
| 41 | Wiring short across the three yellow gate contacts | stays | normal | a false 436 is possible only with the driver also on | yellow-gate sense high at rest: FAULT (found each cycle) |
| 42 | Arm signal lamp failed | stays | normal | dark or one red = Stop (CROR 27(a)) | not sensed (no lamp current sense) |
| 43 | District dead (D-589) | stays | dead | e-stopped by the CSB1 | both nodes |
| 44 | Stored-speed loco standing in the dead section when a permit comes for L | stays down | raise refused: one of SB1, SB2, LB or the arm-line beam is broken, and 'section entered without permit' is latched and in EEPROM | waits | ZF, PL. Also: other locos at speed 0 before the permit (4.1 step 2). Not seen: a vehicle under 47 mm in the first 94 mm, or lower or narrower than LB (5.9); T21, T22 |
| 45 | K2 link cable: wires shorted together, or open | stays | K2 never closes | waits | ZN: K2 not in after K1, FAULT |
| 46 | K2 link cable: return shorted to the turnout node's 0 V | stays | K2 in whenever the chain is closed (as fault 16) | waits | as 16 |
| 47 | Slot tables differ between nodes | stays | no raise | waits | CRC mismatch on the dashboard |
| 48 | Power cut with the arm up and a train in the section | stays up | dead | stopped | on return: timer latched, restart FAULT; person |
| 49 | A train from inside the siding meets a lowered arm (overruns its spot, misses the D-506 cut-out, hand-driven toward the exit) | stays down; pushed along the track and trails (3.5) | dead | on live track when it hits the blade; it then runs into the dead section beyond the arm and stops there if its run-on fits, before the turnout | arm-line beam, then section beams, broken with no permit: FAULT, alert. The section does not protect the blade from the inside |
| 50 | A pulse on the S4 cable during a window (chafed wire, loose connector, coupled noise) | stays up | under 1 ms: nothing. Longer: TMR may drop, the feed opens; the count is not cleared unless TMR really released | may be cut in the section | TMR read back released with S1 made, or S4 copy against S2: FAULT, ZF, PL. T8 |
| 51 | RESET button or wire stuck closed | stays | no effect; the hardware latch gets one clear pulse at most, and only with DOWN true | none | Mega: RESET held over 5 s or at start: FAULT 'RESET held', PL |
| 52 | Zone e-stop pole shorted in its cable | stays | pole 1 shorted: a press no longer opens the chain in hardware; ZN drops K1 on the servo rail sense. Pole 2 shorted: a press no longer cuts the servo rail | as 4, by firmware, for a pole 1 short | not seen until the next press: A8 and A9 disagree, latched FAULT. Latent between presses; press test T23 |
| 53 | Sensor and lamp rail (OKI-2) lost | stays | dead: timer logic unpowered, TMR drops | stops in the section | every beam and interrupter reads not proven, SV pin reads live with relays out: FAULT; lamps dark |
| 54 | 38 kHz carrier lost | stays | K1 dropped | stops in the section | every beam reads broken in its own slot: FAULT |
| 55 | Zone node restarts with a vehicle in a section, or one entered while the node was down | stays | dead; no raise | waits | restart FAULT at every start, whatever the beams read; a person looks. A stored 'section entered' fault is reloaded |
| 56 | A beam receiver stuck 'made', or lit by another emitter or by reflection | stays; if it is the arm-line beam, the blade may lower onto a train at up to 0.47 N and stop on it (row 27) | no raise while it is not proven | waits | found within one scan: made outside its own slot, FAULT |
| 57 | Section live when it should be dead: gaps closed on both rails, or a bridging vehicle standing across a gap | stays | live through the fault | a train in it is not stopped | SV live with a relay out for 100 ms: FAULT, alert to the Pi; the node cannot cut the district |
| 58 | A lit or sound car with pickups on both trucks in a wrong train | stays down | the section is live while the car straddles the outer gap | the loco is fed until that car is inside; it may pass the arm | as 35 and 36. Not stopped by this design (9.1) |
| 59 | Turnout node restart during a feed | stays up | K2 drops (its keep-alive rail falls) | stops in the section | ZN: K2 out, FAULT. The turnout node closes K2 again only after its 60 s hold-off and a new approach read |
| 60 | Visit record stale (a train changed by hand while the zone node was down) | rises for an exit permit | fed for the exit | what stands in the siding is let out as slot n | not seen by the nodes; rule for people (section 14 item 11) |
| 61 | Wrong train arriving faster than the section was sized for | stays down | dead | runs through the section and reaches the arm and the zone | beams broken with no permit: FAULT, alert. Sizing and v_max are open (9.2, section 14 item 7) |

## 11. Bench tests with pass figures

T1 to T4 need no track power; T1 and T2 need no power at all and come first (D-540 as amended by D-671 (2): required before the node is connected to the Pi and before live testing). Parts need purchase approval first (D-596). Every powered test waits for D-215 and D-451 and a person at the hardware.

| No. | Test | Pass |
|---|---|---|
| T1 | Unpowered hold, AD002. Servo unplugged. Arm at UP, at DOWN (in both resting states of 3.2 item 4) and at five angles between. Apply 10 mN m downward and 5 mN m upward at the hub; tap the bracket; run a train past 20 times. Repeat after T18. | Arm stays within 1 deg; S1 made at UP, S2 and S4 made at DOWN in both resting states; reeds stay made at UP. If it fails, the servo is rejected for the arm |
| T2 | Balance and friction, no power. Back-drive torque of the unpowered servo at each position; hub friction on the adapter; out of balance at every 10 deg. | Out of balance at most 1 mN m; back-drive torque at least 10 mN m (state (b)) and recorded against 13 mN m (state (a)); hub friction at most 2 mN m |
| T3 | Forces. Spring line over 85 deg. Lowering onto a gauge with the blade blocked at 10, 30, 45, 60 and 80 deg, at the tip and at 37 mm from the pivot; onto a can on a car at the can's near edge; a car at creep; a finger-sized dowel, 10 each. Raise against a gauge at the tip and at 37 mm. Along the track: a loco and the lightest car through a lowered blade at the approach speed, both directions, 10 each, with a can on the car. | Spring 6 to 17 mN m; static down force at most 0.5 N at every angle and at both radii; raise force at most 5 N at the tip, and the 37 mm figure recorded (D-646, section 14 item 9); along the track at most 0.5 N on the vehicle, no derailment, no can moved, blade and flexure undamaged and back at DOWN |
| T4 | Clearance gauge. Blade at 80 deg, at 72 deg and at the reeds' release angle, and at DOWN; plates through the whole swing. | Raised blade clear of the measured outline with sway inside the whole UP proof span; DOWN tip clear of the main at 61 mm centres; plates at least 10 mm from roadbed and baseboard |
| T5 | Servo behaviour, AD002: powered with no pulses; power-on and power-off twitch at UP and DOWN; SIG pulsing with V+ off. | Twitch stays inside the S1 and S2 spans and the reeds stay made; no motion through SIG alone; behaviour recorded |
| T6 | Proof sensors, on the scale drawing's layout. Unplug and jumper each of S1, S2, S4; remove a plate; check each plate blocks 950 nm; a magnet near each reed in turn; one magnet placed to act on both; run the servo beside the reeds. Measure each interrupter's edge angles and each reed's operate and release distance along the magnet's path. | Each fault reads not proven or FAULT; no single field closes both reeds; S2 and S4 edges inside 1.7 to 3.3 deg; S1 edge inside 76.2 to 77.8 deg; each reed operates at 2.1 mm or more and releases at 5.0 mm or less (made from 77 deg, open at 72 deg) |
| T7 | Relay chain. Each relay's coil polarity marked from Omron's drawing before fitting; each pulls in at 9.0 V. Weld (jumper) K1, K2, K3, TMR NO-a and TMR NO-b one at a time; press the e-stop; drop the keep-alive; try to power the servo with K1 in, then with K2 in. With K1 and K2 driven, open the e-stop and measure all coil voltages and the release time with the diode fitted. | Section dead each time, on both rails; read-back lock-out; servo V+ at 0 V with K1 or K2 in; every coil at 0.5 V or less with the chain open (release is guaranteed only at 1.2 V); release time recorded (100 ms is about 8 mm at 77 mm/s) |
| T8 | Timer. Time 20 windows; hold a raise past run-out; cycle lower and raise from test firmware; press RESET with the arm up; hold RESET down while the arm comes down; power-cycle with the arm up and with it down; stick S4 made. During a window: 1 ms and 10 ms low pulses on the S4 line, then repeated every second; DCC-edge noise coupled onto the S4 and RESET cables (a track feeder laid beside each for 2 m). Stop the oscillator (short the capacitor); fit a resistor 20 % high. | Each window 52 to 58 s, never over 60 s; latch at run-out, TMR out, coils at 0 V; RESET refused unless DOWN and only on a new press; comes up latched with the arm up and armed with it down (or latched always with JP1 in B); S4 stuck gives no window; no pulse or noise makes any window end later than 58 s from the arm leaving DOWN; the stopped and the slow oscillator each give a FAULT inside 5 s |
| T9 | Firmware halt and runaway on the zone node: halt mid-raise, at UP, mid-lowering, at DOWN; run test firmware that raises and drives K1 in a loop with the turnout node's needs not met, then met, for an entry and for an exit. | Arm stays where the halt left it; section dead whenever the turnout node's needs are not met; with them met, one feed per approach read (entry) or per session (exit), 60 s apart, none over 60 s |
| T10 | K2 link. Unpower the turnout Mega with its accessory rail up; hang the turnout node; open and short the cable; inject 1 mA into the cable. Measure LED current and K2 coil voltage on and off. | K2 out in every fault case and with 1 mA injected; LED about 6.6 mA on; coil at least 10.8 V on and 0.5 V or less off |
| T11 | Power-up and reset. | No motion; restart FAULT every time; arm down comes up with the timer armed; arm up comes up latched |
| T12 | Currents on each rail and at 12 V against 5.11. Servo stall current. Servo rail dip at gate-on. | Each OKI at most 1.2 A; total at most 1.5 A; F3 set from the stall current; no e-stop reading from a gate-on |
| T13 | Truth table in dry run, for an entry and an exit: remove each need of 4.3 R, C and H and 4.4 C and H in turn, each at the moment it applies; let the approach block clear and the foul beams break after K2 closes; run T_in out; age the permit and each frame past 2.5 s; send 0 once; force each row of section 10. | R and C needs block the raise or the closing; each H need drops its relay within 100 ms; the approach block clearing and the foul beams breaking do not drop K2; section dead and 439 for each; yellow never lit unless K1, K2, K3 are in |
| T14 | Readers. 100 static reads and 100 passes per tag at the entry speed at each reader; wrong tag; no tag; both zone readers and the nearest approach reader running. Each tag checked against its loco and slot by a person. | A read of n before the SB2 line on every pass; a wrong or missing tag cuts the section before the loco reaches the inner gap; no read lost |
| T15 | Track power, staffed. Run-on on dead track for every loco that can reach an arm, at v_max and at the entry speed, with its stay-alive as fitted; longest linked pickup span of every loco, tender and lit car. | Sets L_sec (9.2). Every loco stops with at least 50 mm left before the inner gap |
| T16 | Track power, staffed. Loco at v_max toward a lowered arm and toward an arm left up by a fault, section dead. Then a loco parked beyond SB2, the zone node power-cycled, and a permit given. | Stops inside the section both times; after the power cycle no raise until a person has cleared the restart FAULT with the section empty |
| T17 | Timing, staffed. A full entry and a full exit with the longest beer train, automatic and by hand. | Arm back at DOWN with at least 5 s of the window left |
| T18 | 5000 raise and lower cycles with the proofs checked each cycle, and 500 along-track pushes of the blade; then T1 to T3 again. | No FAULT; T1 to T3 still pass; flexure not cracked |
| T19 | SV and gaps. Unpowered, with a meter: each of the four joiners of each section open, and bus rail to section rail open on each rail with the relays released. Staffed, powered: jumper each K contact and TMR NO-b; bridge the outer gap on one rail, then on both, with a wire and with a vehicle; unplug SV; roll single wheelsets across each gap. | Every gap open; one rail bridged: section dead, and a rail R bridge gives FAULT at step 7 of the next cycle; both bridged with a relay out gives FAULT within 150 ms; a wheelset crossing does not latch; SV unplugged is found at the next feed |
| T20 | DCC, staffed. Permit packets from EX-RAIL at 1 s; stop them; send 0 once; send a second value; two routes to one arm armed at once; a single console command; a permit from the console with no route; address offset check; packet error count with both readers and both sections fed. | Both nodes decode the value and direction on their own taps; one command (one burst) is not accepted; two routes armed give 0; expiry at 2.5 s and a single 0 each drop K1 and K2; a second value locks out; the console permit feeds nothing unless slot n's loco is at the reader; no packet errors added |
| T21 | Beam walk test, no track power. Every roster vehicle, and the shortest and lowest, stood at 25 mm steps from 50 mm outside the outer gap to 100 mm inside the arm; emitter currents as set. Cover each receiver; light each receiver with a second emitter. | At every step inside the section at least one of SB1, SB2, LB reads broken; LB alone reads broken from 94 mm to the inner gap; a covered receiver reads broken; a receiver lit outside its slot is a FAULT |
| T22 | Stored speed, staffed. A loco with a speed left set in the CSB1 stands in the dead section, at five places including beyond SB2; a permit for L is given. Repeat with the zone node restarted first. | No raise and no feed; the loco does not move |
| T23 | E-stop press test, at commissioning and at the period the host sets. Press and release; then with each pole's pair shorted in turn. | Both senses fall together on a good press; a shorted pole gives the 'senses disagree' FAULT at the press |

## 12. Parts list per zone node (two arms)

Prices only where a repo record has one; nothing is bought for this design (D-215).

| Part | Qty | Recorded price | Status |
|---|---|---|---|
| Servo: Adeept AD002 (D-687, 8 in hand; the turnout servo, D-645) | 2 | none | Candidate. Listing figures only, no datasheet; accepted or rejected by T1, T2, T3, T5 |
| Omron G7SA-2A2B DC12, with P7SA-10P sockets if socketed | 8 | none | Coil, contact, timing and guidance read; terminal numbers and coil (+) terminal UNVERIFIED |
| Toshiba TLP241A photorelay | 2 | none | Main ratings from the product page by search; leakage and forward voltage UNVERIFIED |
| CD74HC4060, 74HC74, 74HC14, 74HC08, 74HC132 | 2, 2, 4, 3, 1 (counted in 5.3) | none | 4060 read in part; others not read |
| Timing parts: 100 nF C0G or film, 27 k 1 %, 5 k trimmer | 2 sets | none | Not chosen |
| 2N7000 | about 8 (two more on the turnout nodes) | none | Not read; item J J-1 uses it |
| Vishay TCST1103 | 6 | none | Read; 2 mA minimum to re-read |
| Reed switch, Littelfuse MDSR-10 class, with magnets | 4 | none | Not read; bin and magnet not chosen. Fallback: micro switches in hand (D-687), part unknown |
| 6N137 with 1 k 1 W and 1N4148 | 3 (two SV, one tap) | none | Part file on main; maker not chosen |
| Vishay TSAL6200 and TSSP4038 | 8 pairs | none | Read; TSSP4038 response time and threshold not read |
| Elechouse PN532 V3 | 2 | 15 kits on order in three 5-packs; two of them $88.12 (D-687) | On order; 50 tags on order, $28.22 |
| Toshiba TBD62083APG | 3 | $4.41 CAD each (DigiKey, read 2026-12-21) | Sheet read (item J) |
| Omron G2R-2 DC5 | 1 | $10.90 CAD (DigiKey, read 2026-12-20) | Sheet read (item J) |
| Murata OKI-78SR-5/1.5-W36-C | 3 | $8.52 CAD each (DigiKey, read 2026-12-20) | Sheet read (item J) |
| MEAN WELL GST40A12-P1J | 1 | $26.94 CAD (DigiKey, read 2026-12-20) | Sheet read (item J) |
| Arduino Mega 2560 Rev3, MCP2515, ISO1042 | 1 each | as the turnout node BOM | Part file on main |
| Logic-level P-channel MOSFET (servo gate) | 2 | none | Not chosen |
| Fuses F1 to F3, FS-A, FS-B and holders | 5 | none | Not chosen |
| Arm: PETG blade with root flexure, hub, horn adapter, torsion spring (6 to 17 mN m), stops, two flag plates, cover, bracket | 2 sets | none | Not drawn |
| Arm signal dwarf heads, 3 LEDs each | 2 | none | Not chosen |
| Zone panel: two LOWER buttons, RESET, fault lamp | 1 | none | Not chosen |
| Insulated joiners, feeders, connectors, wire, screened S4 and RESET cable, K2 cables | set | none | Not chosen |

## 13. Open choice for the host (card draft)

Group "Beer zones (D-639)". SAFETY. blocks "zone arm servo supply (D-662 open point)".

text:
SAFETY. Should each zone arm's servo be powered only while it moves, or held powered all the time?

What is the same either way:
- D-662 says the arm stays where it is through a power cut. So with either choice the unpowered servo must be shown on the bench to hold the arm (test T1). If it cannot, the servo model is not usable for the arm.
- The dead track section is the barrier with either choice.

options:
- (a) Powered only during a move. The servo's supply passes contacts of both feed relays, so the arm cannot be driven while the track section is fed. Between moves the gear train holds position.
- (b) Held powered. The servo actively holds position while the node is on. The relay contacts in its supply are removed, or the servo loses power during every feed anyway.
- Wait for stakeholder report
- Not yet

ron_note (advice): **(a)**.

Why:
- It keeps a hardware rule that (b) gives up: no arm motion while the section is fed, whatever the firmware or the signal wire does.
- A stuck or noisy signal, or a servo that twitches at power-on, can only act during the second or two of a commanded move.
- It matches the turnouts (D-579): no standing current, no heat in the cover, no buzzing.
- (b) does not remove the bench proof: the arm still has to stay put with no power.
- Cost of (a): an arm nudged between moves is not pushed back. The sensors see it, the section stays dead or goes dead, and a person clears it.

Basis: D-579, D-645, D-655, D-662; this note 3.2, 5.5, faults 22 to 26, T1, T5.

## 14. Other points that need the host or another PR (not cards yet)

1. The reading of 'proven in hardware' in section 2: identity is reads in firmware against the CSB1's slot; two readers before the train moves on an entry, one read while it runs from the turnout to the zone reader (7.2 item 6), one stored read on an exit (7.2 item 7). Was Q-new-5.
2. The dead section stops only head-end single-unit trains with no bridging car behind the loco (9.1). Accept, or restrict propelling moves, rear power and lit or sound cars with two-truck pickups on the approach to a zone. And it does not protect the blade from a train coming from inside (3.5, fault 49).
3. CSB1 authority: nodes close a section feed on a CSB1 permit; the lowering is part of the commanded passage; a person's LOWER button makes one stroke after a fault; and on 'section live when it should be dead' the node can only alert, so the Pi asks the CSB1 to stop. Was Q-new-6.
4. Zone node start. As drawn, every start needs a person at the zone to look and press RESET, even with all beams clear and the arms down. The other choice: a start with every beam clear and proven, both arms down and nothing stored clears itself. And the timer at power-up: armed if the arm is down (JP1 A, as drawn), or latched always (JP1 B).
5. The 60 s against the entry speed and against hand drives (N4, 9.3), once D-644 gives the distances.
6. #263 and #264: the items of 8.2, by name: an arm location kind with aspects 439 and 436 in its own address block; 'section fed and proven' as need 11; the section occupancy field (EMPTY, OCCUPIED, UNKNOWN) from the zone frame as the section's only occupancy source, and which sections are in an entry's and an exit's block set; the turnout node's throw refusal on the zone frame; the speed-0 condition before a permit, which stops every other loco on the layout while a beer train enters or leaves a zone.
7. Section length and stay-alive (N3, 9.2): the 450 mm working figure covers 15 scale mph only. Choose between a longer section, a stay-alive limit on every loco, and a real limit on v_max. Was Q-new-4.
8. Zone e-stop: two spare NC poles at ES1 and ES2 (D-509 loop not designed); how often the press test T23 and the rail L gap meter test T19 are done.
9. D-646's reading. Its words are 'at the arm tip'. This note holds the 0.5 N down limit at the nearest touchable point (37 mm), by a weaker spring. The 5 N raise limit at 37 mm needs a servo of at most 185 mN m; the AD002's listing figure is 196 mN m (5.3 N). Either the raise limit is read at the tip only (2.1 N for the AD002), or T3 decides, or a limiter is added. Also: 0.5 N is used here as the limit for a blade pushed along the track (3.5), which D-646 does not cover.
10. Arm signal position. D-649 says each arm gets a signal 'at the arm ... beside the arm'. This note draws it one section length earlier, before the reader and the outer gap, because a signal beside the arm is passed only after the train is already in the dead section. That departs from D-649's words and is not in force until the host says so. If D-649 is held as worded, the signal moves beside the arm: a longer J18 cable, no circuit change. (The fail-up note asked this on card Q-new-2, which was superseded.)
11. Trains changed by hand in a zone while its node is down: the visit record cannot tell (7.1 item 9, fault 60). A rule for people, or accept.
12. The test oval (9.4): one arm with a short section, no oval arm until a longer siding exists, or a longer bypass; and which blocks are in which district.
13. Release angle of the UP proof (3.4 item 4): 72 deg as drawn; about 60 deg may be enough for a can on its side once D-644 gives the outline, and would make the reed window easy.

## 15. UNVERIFIED

1. Servo (Adeept AD002): every figure. No datasheet; listings only (stall torque 2.0 kgf cm at 4.8 V). Most of all whether it holds the arm unpowered (T1, T2), its stall torque against 185 and 475 mN m, its stall current, and its behaviour at power-on and with no pulses (T5).
2. G7SA-2A2B: the terminal number of each contact and which coil terminal is (+) (read Omron's terminal arrangement drawing); release time with a diode across the coil.
3. TLP241A: every figure against the PDF's tables; off-state leakage; LED forward voltage.
4. Reed switches and magnets: part, bin, magnet, rating with the coil load, operate and release distances against 2.1 and 5.0 mm, whether one field can close both. Micro switch fallback: part and every figure.
5. Timer: the 4060 oscillator formula and R, C limits; pin 14 = Q8; pins 6 and 7 of the figure; whether MR also stops the oscillator; 74HC74, 74HC14, 74HC08, 74HC132, 2N7000, 6N137 and 1N4148 sheets not read. The whole circuit is drawn here and has not been built or simulated.
6. Servo gate MOSFET, fuses, connectors, cable types and lengths, the barrel adapter rating; the OKI-78SR capacitive load and current limit figures against Murata's PDF.
7. PN532 at up to 3 m of lead; header order; baud tolerance; read range through roadbed; field interaction between readers.
8. Torsion spring: rate and preload; the 6 to 17 mN m window; whether 6 mN m seats the blade. Blade flexure: size, force, fatigue; PETG modulus.
9. Geometry: every figure in 3.1 and 3.4; can, car and loco outlines; sway; roadbed height; room for the plates and cover; room at each siding end for the fouling point, signal, reader, section, arm and LB's ends (D-644). No scale drawing exists.
10. Section length: pickup spans including lit cars, run-on of every loco, which locos have a stay-alive, v_max, the 450 mm working figure, the entry speed and creep speed, T_in.
11. EX-RAIL: ASPECT in a 1 s loop on 5.6.6, its repeat count, the per-arm sequence, the expiring latch, traffic load, the speed-0 condition and how a finished ramp is known; the CSB1's firmware version (H3); the address plan (P5-128) and the +3 address offset.
12. NmraDcc: checked on master only; INT5 on the Mega, timer use; Servo library timer use; packet errors with two UARTs at 115200 (T20).
13. Turnout node: final controller (D-539), the spare pin, its keep-alive-switched rail as built, an approach reader and an approach block BD20 at each facing signal, firmware for the K2 lists.
14. Districts: siding, both sections, both end turnouts and the zone node tap in one district, on the oval (which blocks are in A1, A2, B2) and on the full layout; phase at the loading entrance beside the reversing section.
15. Zone e-stop poles; whether the zone node's 12 V is on the master e-stop circuit.
16. Roster tags, the slot table format, KITT LINK's tag field, the Pi Throttle route request (#263 3.9).
17. Track voltage of the replacement CSB1; the section fuse against the CSB1 trip.
18. Power figures in 5.11 other than the coil and keep-alive currents.
19. Beams: LB at 0.55 m and 6 deg (range, scatter, emitter current setting, height against the lowest vehicle, mounting between the tracks); TSSP4038 response time against a 10 ms slot; TSAL6200 intensity and TSSP4038 threshold (from memory); a parted train is not fully covered.
20. LED forward voltages; arm signal head parts; no lamp current sense.
21. The oval: the 559 mm between turnouts is from the README's assumptions, not a measurement.
22. Decisions were read as rows; D-639's and D-440's tails beyond what the rows show, system-review.md and the fail-down note (review/zone-barrier-arms-design-2026-12-23.md) were not re-read for this revision.

## 16. Datasheets and references

Read for this revision (2026-12-24 UTC):

- Omron G7SA catalogue, Cat. No. J120-E1-1 (https://media.onlinecomponents.com/productfiles/mf-omi/58g7sa.pdf; text streams decoded locally; drawings are images and were not read): p.1 'EN50205 Class A, approved by VDE', models and the P7SA-10P PCB socket; p.2 ratings table (this edition lists the 24 VDC coil only), contact resistance, operating time 20 ms max, response time 10 ms max, release time 20 ms max, dielectric strength, note 3 on pole terminal numbers; p.6 Precautions: coil polarity, and 'Forcibly Guided Contacts (from EN50205)'.
- Toshiba TLP241A product page as returned by search (https://toshiba.semicon-storage.com/eu/product/opto/photocoupler/detail.TLP241A.html): 40 V, 2.0 A, trigger LED current 3 mA max, output capacitance 300 pF typ. The PDF (https://toshiba.semicon-storage.com/info/datasheet_en_20240628.pdf?did=13997) was fetched but did not decode.
- Adeept AD002 retail listings as returned by search (https://eu.robotshop.com/products/adeept-ad002-servo-motor-rc-robot-car-8x: 'Stall Torque: 2 kg / cm'; a desertcart.nz listing: 9 g, metal gears, 2.0 kg/cm, 0.11 s per 60 deg at 4.8 V). No maker datasheet found.
- Littelfuse MDSR-10 as summarised by search from distributor tables (TTI, Digi-Key): 10 W, 200 Vdc, 0.5 A DC, pull-in 10 to 25 AT in bins, drop-out as a chart only. The datasheet page returned an error.
- #263 `docs/cror-signals.md` 3.10 at ba2ff405; decisions.md rows; `kitt/layouts/oval-4x8/README.md` and `hardware/parts/servo-hobby.toml` on main at 6d8c90f.

Confirmed by the first check (its sources): TLP241A on resistance, isolation and switching times (Toshiba product page via search); G2R-2 pins 3-4 and 6-5 (item J sheet); OKI-78SR capacitive load and current limit (distributor excerpt, https://www.digikey.ca/en/resources/datasheets/murata-power-solutions-inc/oki-78sr-series); NmraDcc.cpp and DCC-EX DCC.cpp on master; G7SA polarity note (https://www.manualslib.com/manual/346843/Omron-G7sa.html).

Read for the first draft (2026-12-23 and 24 UTC):

- Omron G7SA-2A2B DC12 item page, 'As of July 16, 2020' (copy at https://media.onlinecomponents.com/productfiles/mf-omi/pgurl_8709019608455254.pdf, p.1 Ratings and Performance): coil 12 VDC 30 mA, 400 ohm, operate 75 % max, release 10 % min, 360 mW; 30 VDC 6 A and 250 VAC 6 A resistive; failure rate 5 VDC 1 mA; operate and reset 20 ms max; DPST-NO/DPST-NC; PCB terminal.
- Vishay TCST1103, document 83764 Rev. 2.0 (https://www.vishay.com/docs/83764/tcst1103.pdf), p.1 product summary, p.2 ratings and coupler table.
- Vishay TSAL6200, document 81010 Rev. 2.4 (https://www.vishay.com/docs/81010/tsal6200.pdf), p.1 ratings, p.2 basic characteristics.
- TI CD74HC4060, SCHS207G (https://www.ti.com/lit/ds/symlink/cd74hc4060.pdf), p.1 features and pinout figure (text extraction; pins 6 and 7 ambiguous).
- NmraDcc.h, version 2.0.6 (https://raw.githubusercontent.com/mrrwa/NmraDcc/master/NmraDcc.h): notifyDccSigOutputState comment and declaration.
- DCC-EX EX-RAIL command reference (https://dcc-ex.com/exrail/exrail-command-reference.html): ASPECT, LATCH (ids 0 to 255), IF, DELAY, FOLLOW, ATTIMEOUT entries.

## 17. Findings table

Z = first check, F = second check. 'Accepted' means the design or the text was changed as the finding asked, unless the answer says otherwise.

| Id | Severity | Answer | Section |
|---|---|---|---|
| Z1 | BLOCKING | Accepted. Three lists per node (raise, close, hold). The turnout node's reader, approach block, foul beam and once-only needs are closing needs. Hold need H4 (zone read inside T_in) replaces the approach need. What identity proof remains on that stretch is stated. T13 has a step per hold need. | 4.3, 4.4, 7.2 item 6, T13 |
| Z2 | SHOULD | Accepted. Lengthwise beam LB with SB1 at 47 mm covers the whole section; restart FAULT at every start; faults kept in EEPROM; speed-0 condition in step 2; power-cycle test in T16. | 3.3, 5.9, 4.6, 4.1 step 2, T16, T21 |
| Z3 | SHOULD | Accepted. RC filters on S4 (1 ms) and RESET (10 ms) ahead of Schmitt gates, defined pull-up on RESET, RESET edge-only, cable routing rule, noise step in T8. | 5.3, 5.6, T8 |
| Z4 | SHOULD | Accepted. Polarity note read in Omron's sheet; coils drawn with (+); diode cathode to (+); terminal numbers and the (+) terminal stay UNVERIFIED because the drawing is an image; T7 step. | 5.1, 5.2, 15 item 2, T7 |
| Z5 | SHOULD | Accepted. Force stated at the tip and at 37 mm; spring window lowered to 6 to 17 mN m (0.47 N at 37 mm); cover reaches to 37 mm; T3 measures at the real contact point; the raise limit at 37 mm and D-646's wording go to the host. | 3.1, 3.2, T3, 14 item 9 |
| Z6 | SHOULD | Accepted in part. Windows derived in mm; sensors moved to two flag plates at 34 mm (1.9 times the lever); S2 against S4 band of 300 ms; S1 has one edge and the stop. The reed window (2.1 mm and 5.0 mm) is still unproven; fallbacks stated. Sensor places are given by numbers; the scale drawing is a requirement before T6, not done here. | 3.4, 5.6, T6, 18 |
| Z7 | SHOULD | Accepted. No balance mass. Out of balance at most 1 mN m, estimated 0.6. | 3.1, 3.2 |
| Z8 | SHOULD | Accepted. RESET copy on D10; table of what must be true per FAULT class; pin count now 64 of 65 (not 62: other findings took two more). | 4.6 item 5, 5.3, 6 |
| Z9 | SHOULD | Accepted. Fault 49 added; blade root flexure with an along-track force requirement and T3 step; fault 36 corrected; host told. | 3.5, faults 36 and 49, T3, 14 item 2 |
| Z10 | SHOULD | Accepted. Block sets for entry and exit stated; the far section is not in the set; its beams give its occupancy; held to #263 and #264. | 8.2 item 3, 14 item 6 |
| Z11 | SHOULD | Accepted. Feed tapped from the bus upstream of every BD20, with the consequence stated; node at mid siding; drop per metre at 1 A and 5 A; 3 m limit until tested. Full-size run lengths do not exist (D-685). | 5.2 items 1, 4, 5 |
| Z12 | MINOR | Accepted. Two resting states named and both tested; T2 figures set against the 6.3 mN m reaction. | 3.2 item 4, T1, T2 |
| Z13 | MINOR | Accepted. Bulk capacitor moved upstream of QS, slowed gate, 20 ms blanking and 50 ms persistence on A9, measured in T12. | 5.1, 5.5, T12 |
| Z14 | MINOR | Accepted. 3.10 re-read at ba2ff405 after a fetch; each 'arm design note' line answered by name. | Sources, 8.2 |
| Z15 | MINOR | Accepted. (a) x_cut wording; (b) J5 pole 1 is 0.18 A; (c) gates counted: 74HC14 x4, 74HC08 x3, 74HC132 x1 in place of the 74HC00; (d) C0G or film timing capacitor; (e) 1 k across the photorelay LED, current re-checked. | 9.2, 5.10, 5.3, 12, 5.4 |
| Z16 | MINOR | Accepted. Fault 52, press test T23, senses disagreeing is a latched FAULT, poles in separate cables. | 5.1, fault 52, T23, 14 item 8 |
| F1 | BLOCKING | Accepted. As Z2, plus: FAULT and 'section entered' stored in EEPROM; every start is 'not confirmed'; pins recounted with shared emitter enables; row 44 rewritten; T22 added. The speed-0 step is a Pi and CSB1 condition and is UNVERIFIED. | 3.3, 5.9, 4.6, 6, fault 44, T22 |
| F2 | SHOULD | Accepted. MR = DOWN AND TMR released, through TMR NC-b; fault 50; T8 pulse steps. | 5.3, fault 50, T8 |
| F3 | SHOULD | Accepted. Direction is in the packet value; either arm works either way; order rule and turnout node approach needs on an exit; row 19 corrected; visit record in EEPROM with its limit stated. | 4.2, 4.3, 4.4, 7.1 items 2 and 9, fault 19, fault 60 |
| F4 | SHOULD | Accepted. Sizing and tests at v_max; P covers every vehicle with linked pickups; tables to 40 scale mph. The 450 mm figure is shown not to cover a fast train with a stay-alive, and the choice is put to the host; v_max is not known. | 9.1, 9.2, T15, T16, fault 61, 14 item 7 |
| F5 | SHOULD | Accepted. Rail L through TMR NO-b. A rail R gap closure is found each cycle; a rail L gap closure is latent and found by a meter test. | 5.2, 5.7, faults 38, 39, 57, T19 |
| F6 | SHOULD | Accepted. One sequence per arm sending one value; two bursts 0.5 s apart; a single 0 drops both relays; K2 bounded by the approach read and a 60 s hold-off; T20 step with two routes. | 7.1 items 4 and 6, 4.4 C6 to C8, T20 |
| F7 | SHOULD | Accepted, except one option (section 18). New section on the oval: two arms do not fit; choices for the host; districts UNVERIFIED. | 9.4, 14 item 12 |
| F8 | SHOULD | Accepted. AD002 named as the candidate with listing figures as UNVERIFIED; T1, T2, T3, T5 accept or reject it; reader and tag lines updated. No maker sheet was found. | 3.2, 5.5, 12, 15 item 1 |
| F9 | SHOULD | Accepted. Put to the host with the reason and D-649's words; not in force until answered. | 3.3 item 2, 14 item 10 |
| F10 | SHOULD | Accepted. Q8 to a Mega pin through its own gate; rate checked on every window; the Mega's own 60 s check. Two pins used. | 5.3 item 2, 6, fault 9 |
| F11 | MINOR | Accepted. RESET to the Mega; LOWER no longer blocked by section beams, only by the arm-line beam; row 6 says the train is moved by hand; RESET stuck is fault 51 and the hardware takes one edge only. | 4.6 item 5, 5.3, faults 6 and 51 |
| F12 | MINOR | Accepted. As Z9. | 3.5, fault 36, T3 |
| F13 | MINOR | Accepted in part. References updated. Arms get their own address block. Slot values cannot be kept clear of aspect codes (section 18). | Sources, 7.1 item 3, 18 |
| F14 | MINOR | Accepted. Hand-drive column in the budget; to the host with the 60 s. | 9.3, 14 item 5 |
| F15 | MINOR | Accepted. Rows 50 to 56 added; 'S1 not made' is in raise need R4. | 10, 4.3 R4 |

## 18. Findings not accepted, or accepted only in part

1. **F7, the option 'sections placed outside the turnouts with the turnouts inside the section'.** Not offered to the host. A turnout's rails are common to its main route and its diverging route, so a dead section that contains the turnout is dead for trains on the main as well. It would stop the main line whenever the zone is not set. The other two options are offered, and a third (lengthen the bypass).
2. **F13, 'keep commissioned slot numbers away from codes in use'.** Not possible together with F3's fix: 15 slots in two directions use values 1 to 15 and 17 to 31, and aspect codes use 1 to 29. The separation is made by address instead (arms in their own block), with the tag match and the two-burst rule behind it. Recorded for P5-128.
3. **Z6, 'use a geared or cam flag' and 'draw the sensor layout to scale'.** The lever was lengthened (two plates at 34 mm) instead of geared, because a gear adds backlash to a position proof. The reed window is tighter than a reed is known to meet, and that is left as an open risk with two fallbacks, not closed. The scale drawing is not in this note: it is set as a requirement before T6. Until it exists the arm is not buildable as drawn (rule 4a), and the note says so here.
4. **Z2 and F1, 'beams spaced closer than the shortest vehicle'.** The other offered fix, one lengthwise beam, was taken, because cross beams at a 50 mm pitch need about eight receivers per arm and the Mega has no pins for them without a shift register. The cross-beam version is kept as the fallback if T21 fails. Whether a lengthwise beam at 0.55 m works with these parts is UNVERIFIED.
5. **F1 fix (3), the speed-0 step, and F4, the sizing speed.** Taken into the design as conditions, but neither is something this note can close: speed 0 for every other loco is a Pi and CSB1 condition with no hardware behind it, and v_max is not known. Both are with the host (section 14 items 6 and 7). Until they are settled the BLOCKING path in F1 is closed by the beams and the restart FAULT, not by the speed-0 step.
6. **Z5, D-646 at the contact radius.** Met for the down stroke. For the raise it is not met by the AD002's listing figure (5.3 N at 37 mm). Not changed in the design: put to the host and to T3.

# Final check of revision 2 (Fable)

Final check of %USERPROFILE%/Ron/out-2026-12-23/zone-arms-servo-design.md, revision 2 (last written 10:23 UTC 2026-12-24; not edited, nothing written anywhere).

Verdict: no BLOCKING. 2 SHOULD, 7 MINOR. All 31 earlier findings (Z1 to Z16, F1 to F15) are answered in the text, and the note's own section 18 is honest about the six it took only in part.

Earlier findings, confirmed answered:
- Z1: the raise, close and hold lists (4.3, 4.4) no longer contradict. I walked an entry and an exit through every hold need; none is broken by the permitted train itself.
- Z2 and F1: the lengthwise beam LB with SB1 at 47 mm covers the section (the 94 mm figure and the 17 mm half-width check out). Every start comes up in FAULT, and faults are kept in EEPROM.
- F5: both rails are switched, but the "one closed gap feeds nothing" claim holds only while the timer relay is out (R2).
- F2: the counter reset now needs the timer relay released, but a longer false DOWN still restarts the window (R1).
- Arithmetic re-done and correct: pin count 64 of 65, gate counts, spring forces (0.07 to 0.47 N), plate balance, flexure (17.5 N mm, 2.6 % strain), Q8 period 1.72 s, LED current 6.6 mA, the 9.3 budget and the 9.4 oval figures.

Hunt for a feed path when the section should be dead:
- No single relay weld, driver short, node hang, e-stop, keep-alive, CAN or DCC fault closes rail R. It still needs K1 (zone node), K2 (turnout node) and K3 (two reeds), all fed through the timer relay.
- A zone node reset mid-window does not restart the timer: the counter keeps counting while the keep-alive is out.
- Three weaker spots remain:
  - R1: the hardware 60 s bound can be restarted by an S4 line fault.
  - R2: rail L is connected for the whole window, and the gaps are not staggered.
  - R3: a close follower is not stopped as fault row 37 says.

One source is stale again: #263's branch head is now c3d06925, not ba2ff405. Section 3.10 is identical at both commits (64 lines, no difference), so nothing in 8.2 changes.

- **R1** (reviewer SHOULD) Section 5.3 table (MR, TMR drive; lines 355, 362), 5.3 items 3 and 4 (lines 369, 370), N8 answer (line 551), fault 50 (line 690), T8 (line 716)
  - Problem: The F2 fix is only partial. A false DOWN on the S4 line that lasts longer than the timer relay's release time (20 ms max, more with the coil diode) drops the TMR drive, the relay releases, REL goes true, and MR = DOWN AND REL clears the counter. When the false DOWN ends, nDOWN AND latch-clear drives TMR again and a full new 55 s window starts, with the arm up the whole time. So one intermittent S4 fault (chafed wire touching 0 V, loose connector) repeated inside each 55 s gives a hardware window with no end. The feed opens for each pulse, but K3 re-closes by its reeds and only firmware (K1, K2) stands behind it. Item 4's claim 'A new window needs the arm physically at DOWN' is not true: it needs only the S4 line to read DOWN for a few tens of ms. The firmware does catch it (TMR released with S1 made; its own 60 s clock; the Q8 rate), so this is a single fault that removes D-656's firmware-independent bound, not an unbounded feed by itself. T8 tests only 1 ms and 10 ms pulses, which the relay rides through; a 100 ms pulse would fail T8's own pass line in hardware. The same loss follows a drain-to-source short of the TMR 2N7000 (Q-TA): TMR stays in, same as fault 8, but it has no row.
  - Evidence: Line 355: 'MR, 4060 pin 12, active high | DOWN AND REL'. Line 362: 'TMR drive | nDOWN AND latch nQ'. Line 369: 'one between the filter time and the relay's release time makes the relay chatter or hold and leaves the count alone' (nothing is said for a longer pulse). Line 370: 'A new window needs the arm physically at DOWN, the relay released, and the arm leaving again.' Line 716 pass: 'no pulse or noise makes any window end later than 58 s from the arm leaving DOWN'. D-656: 'A hardware timer, not restartable by firmware, allows each arm at most 60 s up per raise'.
  - Fix: Make any release of TMR during a window end it for good in hardware: set the latch when REL AND nDOWN is true for longer than the relay's operate time (an RC of about 100 ms into a spare gate; two 74HC08 gates are spare by the note's own count). A false DOWN long enough to drop the relay then latches, and only a person clears it. Correct item 4 and the N8 answer. Add 50 ms, 200 ms and 1 s pulses to T8, run with the Mega held in reset so the hardware alone is tested. Add a fault row for Q-TA shorted. State the Mega's poll period for the read-backs (5 ms or less).
- **R2** (reviewer SHOULD) Section 5.2 item 2 (line 333), section 2 table (line 56), 3.3 items 4 and 7 (lines 116, 119), faults 38 and 57, T19 (line 727)
  - Problem: The 'one closed rail gap cannot feed the section' claim holds in fewer states than stated, in two ways. (a) Rail L is switched only by TMR NO-b, and TMR is in for the whole window. So rail L is connected in every state where the arm is up and the section should be dead: after a cut for a wrong or missing read (up to about 50 s with the stopped vehicle standing in the section), after an e-stop (TMR is fed before the e-stop), between tail-clear and DOWN, and for 55 s after an arm drifts off DOWN (fault 25). In those states a rail R gap closure alone makes the section live with K1, K2 and K3 open. (b) The gaps are drawn at the same place on both rails ('insulated joiners, both rails, x = 0'). A metal wheelset has a wheel on each rail at the same x, so one axle standing on the gap bridges both rails at once, whatever the relays do. Line 333 and fault 38 count 'a wheel standing on it' as a single-rail fault; as drawn it is not. A stopped train's trailing car has a few per cent chance of resting an axle there, and each metal axle that rolls across gives a short live pulse to whatever stands in the section.
  - Evidence: Line 333: 'Now a closed gap on one rail feeds nothing; it takes a closed gap on each rail.' Line 116: 'The outer gap (insulated joiners, both rails), x = 0.' Line 323: TMR 'Coil fed from P1 (after KA, before the e-stop) ... NO-b Rail L feed'. Line 178 (step 13): on a wrong read 'ZN drops K1 at once and its frame makes TN-A drop K2' (TMR stays in until run-out). Line 678 (fault 38): 'One rail gap closed (joiner creep, a wheel standing on it ...) | dead: the other rail is still open'.
  - Fix: Stagger the two rails' gaps at each end by more than a wheel's bridging length and less than the shortest axle spacing (for example 6 to 10 mm; measure and put it in T19), so no single axle bridges both. Say in 5.2 item 2, the section 2 table and fault 38 that rail L is open only while TMR is out, and list the states where rail R's gap is the only barrier. If the host wants two rails open after a cut, rail L needs a contact that the cut opens (a fifth relay per arm driven with K1, or K1 changed to a four-pole type); put that choice in section 14. Add to T19: a metal wheelset parked on each gap with the relays out and with TMR in, SV read each time.
- **R3** (reviewer MINOR) Fault 37 (line 677), 4.1 step 15 (line 180), 9.2
  - Problem: Fault row 37 says a follower 'stops in the section'. The cut comes only when L's tail has cleared the arm line and the beam has stayed clear for 1 s (or on a tag read, which an untagged follower does not give). The arm is up. By the note's own speeds, a follower whose front is within about 115 mm of L's tail (no stay-alive) or about 270 mm (2 s stay-alive) at 15 scale mph is at or past the arm line when it stops: 77 mm in the 1 s hold, about 8 mm for relay and frame time, 30 mm coast, 154 mm stay-alive. The length rule in 9.2 sizes for a vehicle cut at the outer gap or at SB2, not for one cut deep in the section.
  - Evidence: Line 677: 'cut when L's tail clears the arm line, or at once if its tag is read at either reader | follower stops in the section'. Line 180: 'When the arm-line beam has been broken and then clear for 1 s, ZN drops K1'. Line 586: 15 scale mph = 77.0 mm/s.
  - Fix: Correct row 37: a follower closer than the stated distance behind L is not stopped before the arm. Either accept it as a residual in section 14 item 2, or add a cut rule: SB1 clear for longer than a coupler gap at the entry speed and then broken again while fed drops K1 at once. Add the case to T16.
- **R4** (reviewer MINOR) Section 4.2 items 3 and 4 (lines 194, 195), 4.1 step 2 (line 167), 4.4 C7 (line 238)
  - Problem: Three loose ends on an exit. (a) Item 3 gives the order LB, SB2, SB1, but the order rule in item 4 tests only 'arm-line beam first'. Once L has broken the arm-line beam, SB1 breaking before SB2 (something coming in from outside toward L) is not a cut unless it has a tag. (b) The speed-0 condition for every other loco is written only for the entry latch in 4.1 step 2; 4.2 does not say the exit latch needs it. (c) The stretch between the turnout's fouling point and the outer gap (arm signal, reader) is in no list: the turnout node's exit needs look at its approach block, reader, points and foul beams only, so a vehicle standing on that stretch is not seen by either node. It is seen only if that stretch is part of a detected block that #263's need 5 includes, and the note does not say which block feeds it.
  - Evidence: Line 195: 'On an exit the arm-line beam must break first. If SB1, SB2 or LB of that section breaks before the arm-line beam has broken, something is coming in from outside'. Line 167: 'It sets the last one only when the CSB1 reports speed 0 for every loco other than L' ('slot n, entry, arm A'). Line 238: 'Exit (v = 17 to 31): its approach block is clear and its approach reader has read nothing since the block last cleared'.
  - Fix: Make the order rule strict on an exit: arm line, then LB, then SB2, then SB1; SB1 before SB2 drops K1 at once. Repeat the speed-0 condition in 4.2. Name the block that feeds the stretch between the fouling point and the outer gap and add 'that block clear' to the raise needs or to 8.2 item 3.
- **R5** (reviewer MINOR) Section 3.4 table (lines 133 to 137), 3.4 item 5 (line 145)
  - Problem: By the note's own numbers the reed magnets cannot be where they are placed. Each magnet is on its plate at plate angle 100 deg on the 34 mm line, the same radius as the interrupter sensor line. As the arm rises the magnet on plate 1 passes through the S1 slot (fixed at 107 deg) at 7 deg of travel and through the S2 slot (132.5 deg) at 32.5 deg; the magnet on plate 2 passes through the S4 slot at 32.5 deg. The TCST1103 gap is 3.1 mm, so plate plus magnet must be under about 2.5 mm thick and flush on both faces, or the magnet strikes the sensor body. The note asks for a scale drawing before T6 and says the arm is not buildable until then (section 18 item 3), so this is a point for that drawing, not a new gap in honesty.
  - Evidence: Line 136: 'magnet on plate 1 at plate angle 100 deg, 34 mm radius'. Line 131: 'outer radius 37 mm, sensor line at 34 mm'. Line 135: S1 'fixed at 107 deg'. Line 413: 'gap 3.1 mm'.
  - Fix: Put the magnets at a radius the interrupter bodies do not reach (for example 24 to 26 mm, which shortens the reed windows to about 1.5 and 3.6 mm and makes that window tighter), or on a separate arm of the hub outside the 30 to 130 deg sector, or state a flush magnet of 2 mm or less. Redo the 2.1 mm and 5.0 mm figures for the radius chosen.
- **R6** (reviewer MINOR) Section 5.3 table, POR row (line 359); fault 48; UNVERIFIED 5
  - Problem: The timer latch has no proven behaviour on a short dip of the 5 V sensor rail. POR is 100 k and 1 uF into a Schmitt gate with no discharge path of its own. After a dip to 1 to 2 V and back, the capacitor may still sit above the gate's lower threshold, so no POR pulse comes, while the 74HC74 may have lost its state. A latched run-out could then come back clear with the arm up, and the TMR drive (nDOWN AND latch clear) pulls the relay in again. Firmware still holds (the fault is in EEPROM), so this is the hardware latch only.
  - Evidence: Line 359: 'POR (shared; high for about 100 ms after the rail comes up) | 100 k to 5 V and 1 uF to 0 V -> 74HC14 gate'. Line 688: 'on return: timer latched, restart FAULT'. D-656: 'on run-out it latches and only a person at the zone resets it'.
  - Fix: Use a voltage supervisor (reset IC with a fixed threshold near 4.4 V) for POR in place of the RC, or add a diode across the 100 k and a brown-out test to T8: dip the sensor rail to 1, 2 and 3 V for 1, 10 and 100 ms with the latch set and the arm up; the latch must stay set every time. UNVERIFIED until tested.
- **R7** (reviewer MINOR) Header line 5, section 8.2 heading (line 555), section 16 (line 839), section 17 rows Z14 and F13
  - Problem: The #263 reference is stale again. The branch head is c3d06925 (committed 03:11 -07:00, which is 10:11 UTC, after the note's 'about 10:00 UTC' fetch). The note cites ba2ff405 as 'the branch head'. I compared section 3.10 at both commits: 64 lines each, no difference, so every answer in 8.2 still stands.
  - Evidence: git ls-remote origin member/matthew-wahl-FLOW/cror-signals-design = c3d06925a0aa910e12f79ad251d4ba5763752066; git log ba2ff405..c3d06925 lists 54d44161 and c3d06925 ('hold every turnout, throw only on four proofs'). Line 5: '3.10 at ba2ff405 (the branch head after a git fetch at about 10:00 UTC 2026-12-24'.
  - Fix: Cite c3d06925 and note that 3.10 is unchanged from ba2ff405. The two new commits change turnout holding and throw proofs elsewhere in the file; check them against 4.4's throw refusal before the note is filed (not read here).
- **R8** (reviewer MINOR) Section 3.2 item 4 and 'Unpowered hold' (lines 101, 103), T2 (line 710), section 17 row Z12
  - Problem: A leftover figure from the old spring. The spring reaction on the unpowered servo at DOWN is now 6.3 mN m, and row Z12 says 'T2 figures set against the 6.3 mN m reaction'. But 3.2 and T2 still give 13 mN m as the figure for resting state (a), which was the old spring's reaction (12.6). If 13 is meant as twice 6.3 it is not said.
  - Evidence: Line 101: 'the unpowered servo sees about 6.3 mN m'. Line 103: 'at least 13 mN m if state (a) above is to hold'. Line 710: 'recorded against 13 mN m (state (a))'.
  - Fix: State the state (a) figure as 6.3 mN m times a named margin, and make 3.2, T2 and row Z12 agree.
- **R9** (reviewer MINOR) Section 4.1 note on T_in (line 184), 4.4 H4 (line 246), 9.3 (lines 612 to 619)
  - Problem: T_in runs from K2 closing, and its 20 s working figure does not hold the hand-drive case that 9.3 budgets. After K2 closes, 9.3 allows about 3.5 s for the proceed to show and about 8 s for the person, leaving about 8.5 s to start and run from the facing signal to the zone reader: about 430 mm at 10 scale mph. A longer run cuts the right train in the section (K2 dropped by the turnout node), and that train is then moved by hand. Safe side, but it would be routine on hand drives.
  - Evidence: Line 184: 'T_in = the time for the train to start and run from the facing signal to the zone reader at the entry speed, plus 5 s. Working figure 20 s'. Line 616: 'A person sees the aspect and opens the throttle | none | about 8 s (assumed)'.
  - Fix: Give T_in separately for automatic and hand runs (the permit value or the Pi's latch can tell which), built from the 9.3 rows, and add it to section 14 item 5 and T17.
