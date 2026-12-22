## A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan

Paper only: nothing described here is bought for the full layout, built, wired, flashed or powered (D-215 as amended by D-451, decisions.md:85, :248).

Sources, read on 2026-12-22: the coordination branch at d695e1c (decisions.md, questions.md, system-review.md, review/, handoff/); main at 01e24ed, which includes PR #92 (Cirkitt: DCC packets on the scope), merged 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570, decisions.md:367); the dashboard export of the 189 question cards and the owner's answer rows; GitHub pull request states read at 21:14 UTC (14:14 Vancouver, UTC-7). The software statements were read at 8f52c19 and checked against 01e24ed: the #92 merge adds DCC packet decoding to Cirkitt's scope and changes no check verdict on the real files (system-review.md:3643). Times are UTC with Vancouver for reference. Money is in CAD. Anything not checked against its source is marked UNVERIFIED. SA- numbers are this section's component register (A.4.3).

Draft 2 (revision of this section, 2026-12-22, coordination branch at a380ef0): states that moved after the first draft are taken from decisions.md D-565 to D-573 (decisions.md:362-370, coordination branch at e6ef6a0) and handoff/ron.md:105-109, :127, :129, with the PR states read on GitHub at 22:13 UTC (15:13 Vancouver, UTC-7). PR #92 is merged (D-570); PR #93 was approved by the owner at 0a186a8 (D-573) and merged at 22:09:18 UTC (15:09 Vancouver, UTC-7) together with #245 (approved at 945fc4f, D-572); the two merges are not yet recorded in decisions.md (A.4.4); Q-190 was answered "Wait for stakeholder report" (D-568) and is an open question here under D-533. Every option table, proposal and piece of Ron's advice in this section has been checked for growth beyond the 14-turnout build-out of D-554 (D-569); each has an "Expansion (D-569)" line or column, register entries in A.4.3 have an "Expansion" note where a source states their growth limit (a PROPOSED item without one is covered by its card's line in A.2.7, A.3.5, A.4.6 or A.5.8, or no growth limit is stated for it in the sources), and A.5.7 is the one place that summarises the headroom of the whole full-size design and lists where D-569 changes the advice. The short-form question tables (A.2.7, A.3.5, A.4.6, A.5.8) no longer repeat Ron's advice: each row points to the single entry that holds it.

**Terms.** Every term is defined once, in the glossary at the end of this report. This section relies most on: DCC; CSB1; EX-RAIL; RailSync; District; Block; BD20; Turnout; Frog; Turnout node; CAN; Pi; USB isolator; Rev H, J5; BOS-1; KITT LINK; Cirkitt; E-stop; Cut-out; Siding; Leg; Test oval; Full layout.

### A.1 What KITT is and why

#### A.1.1 Purpose

KITT is a DCC model railway that delivers a can of Kokanee from a cooled compartment to a person in an open office, on a Raspberry Pi 5 with real hardware attached (main CLAUDE.md:8-9; main README.md:6). The owner's work list asks the full-size layout to demonstrate the technology and the safety features and to mimic real railway operation under Canadian operating practice (handoff/owner-work-list-2026-12-20.md:46). The layout must allow future growth in delivery trains, track, lifts and BOS order stations (D-501 (2), decisions.md:298), and this report's proposals are to favour that flexibility (D-569, decisions.md:366).

The design rests on one division of authority, stated once here and used throughout:

1. The command station CSB1 is the only authority for track power and train motion (D-001, decisions.md:23; D-228, decisions.md:96).
2. The Pi decides whether the next step may start, and only after a sensor or a person has confirmed the step before. A train is never kept apart from another train or a machine by timing alone (D-222, decisions.md:92).
3. Every stop that protects a person works without the Pi (D-509, decisions.md:306).
4. A design counts only if every power and data connection it needs is physically possible with the hardware as designed, across the whole system (D-527, decisions.md:324).

Figure A1 shows every component and every link type on one sheet; A.4 describes them, and A.4.1 explains how to read the figure.

![Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22)](fig/A1-system-overview.svg)

*Figure A1. KITT system overview: every component and link type at one level (test oval and full size, paper only, 2026-12-22). File: fig/A1-system-overview.svg.*

#### A.1.2 Two layouts

| | Test oval | Full-size layout |
|---|---|---|
| Where | A 4 ft by 8 ft plywood table (main kitt/layouts/oval-4x8/README.md:1-5) | The new office suite, around the kitchen, lounge, pool table room and wellness room (review/full-size-layout-study-2026-12-22.md section 1) |
| Track | Oval with a bypass pair on each straight, 22 in radius (oval README.md:30) | Combined route revision 2, the study's working drawing; the route is not confirmed (Q-175, D-531 (3)): about 255 ft of main and about 35 ft of passing sidings at full build-out; phase 1 about 121 ft (study 6.3b, 6.3c; D-528, D-554) |
| Turnouts | 4 (T1 to T4, D-405) | 14 at maximum build-out; 6 or 8 in phase 1 (D-554; Q-190 answered "Wait for stakeholder report", D-568, so open here under D-533) |
| Blocks | 6 (oval README) | 10 in phase 1, about 20 at full build-out (system-review.md:3123) |
| Command stations | One command station and one booster CSB1: three districts plus a programming track (D-440, decisions.md:237) | Two CSB1 in phase 1, three at full build-out (proposal, P5-406) |
| Rail height | Table top | About 2.30 m above the floor (D-523, decisions.md:320) |
| Supervision of live tests | One person; main CLAUDE.md:56-57 requires no e-stop on the oval. Ron reads D-441 and D-509 as applying on the oval too (P5-502), to confirm with the owner (system-review.md:4062). Today the only stop independent of the Pi is a hand on the track power cut (docs/supervised-drive.md:230; system-review.md:3637) | Two people and e-stop access for every live run (main CLAUDE.md:56-57; docs/SAFETY.md:61-62) |
| State | Exists; no live drive or lap until the B5 and B6 shorts are fixed and the lap gates are met (D-302, D-323, D-481) | Paper only; the floor plan given is preliminary (D-519); site measurements by joe-braun-FLOW not yet received (system-review.md:3027) |

Figure references: the oval's plan is main kitt/layouts/oval-4x8/track-plan.svg; the full layout is review/full-size-layout-study/fig8-combined.svg (full build-out) and review/full-size-layout-study/fig9-phase1.svg (phase 1).

#### A.1.3 The 2026-12-15 electrical incident and the power ban

On 2026-12-15, while the track was vacuumed with a mains-powered vacuum, a metal part of the wand or brush head touched the rail; there was a spark at the feeder connection to the CSB1 and burn damage on the board (D-206, decisions.md:76; D-319). The Pi and the command station were lost (main CLAUDE.md:12). Since then the power ban stands (D-215, decisions.md:85). Power returns when the USB isolators (CSB1 to Pi, Pi to Mega) are procured (D-451, decisions.md:248). Ron's reading of "procured", bought and fitted in line with each supply's 0 V confirmed floating, was confirmed by the owner's Q-141 row at 00:46:42 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7) (D-451 evidence). The H6 checks of anything from the fault still apply before it is powered again, and each power-on needs a yes from the owner or the person at the hardware (D-451 (2), (3); D-215). GFCI protection is required for the full layout, not before the test oval's first power-on (D-451). The isolators protect the Pi and the boards, not people (Ron's note on D-451, citing P5-24). On the test oval, with no GFCI, the feeders are unplugged at the CSB1 before cleaning (D-327 (3)) and before any mains tool such as a soldering iron, rotary tool or heat gun touches the track (D-436, decisions.md:233); Ron's note on D-451 names this as the protection against a repeat of the D-206 fault. The incident, its causes and the proposed mitigations are treated in full in C.1.

#### A.1.4 Who is involved

People are named by GitHub login only (people.md:10-16).

| Login | Role in KITT |
|---|---|
| matthew-wahl-FLOW | Owner and core user. Makes every decision recorded as a D-id |
| riley316 | Core user. BOS-1 order station (PR #189), the Rev H station board and beer elevator (PR #160), the fridge (#172), Glacier Station unloader and wall lift (#173) |
| BD-FLOW | Core user. Post-incident sessions, O&M material, wiring proposals, the frog modification strategy (people.md:13; owner work list, Cirkitt item 2) |
| flowylinds | Core user. Cirkitt contributor (people.md:15) |
| joe-braun-FLOW | Member. KITT LINK task W-kitt-link-bms (people.md:16); the beer delivery runs design, PR #196 (task G-delivery-runs), merged 16:58 UTC 2026-12-21 (09:58 Vancouver, UTC-7) (D-455), now docs/beer-delivery-runs.md (BDR); and the site material for the full layout (D-525) |

Ron is the coordinating Claude session and Bassam a worker Claude session; neither decides. Four core users exist (D-209; people.md:18). While matthew-wahl-FLOW hosts Ron, the owner's yes authorises a refactor or removal (D-488, decisions.md:285); under another host the 3 of 4 vote of D-209 applies.

#### A.1.5 What exists and what is only designed

| Item | State | Evidence |
|---|---|---|
| Test oval table, track and four turnouts | Exists; the M-15 shorts at B5 and B6 are not fixed | D-323, D-405 |
| Loco 6313 (beer train) | Exists; on the track at the fault and untested since | D-206, D-517 |
| NCE BD20 detectors | 3 owned | handoff/owner-work-list-2026-12-20.md:20 |
| BOS-1 order station perfboard | Works on the bench; not tested with the Pi | PR #189 hardware/bos1/README.md:8 (system-review.md:2661) |
| Replacement Pi 5 and two replacement CSB1 | Purchases approved; arrival not recorded in the sources read (UNVERIFIED) | D-401, D-402 |
| Rev H boards | 10 approved; the order is not confirmed by riley316 | D-530; physical audit re-base (system-review.md:1290) |
| USB isolator for BOS-1 | Purchase decided; not recorded as bought | D-520 |
| RFID bench lot | Decided first, $45.40 CAD; purchase not recorded in the sources read (UNVERIFIED) | D-547 |
| Fridge, Glacier Station, wall lift, hatch concepts | riley316's models and issue threads; no hardware recorded as built | #172, #173 (system-review.md:2640) |
| Code on main (01e24ed) | KITT LINK (viewer and front desk), Cirkitt, order queue (simulator path only), dispatcher (dry run only), supervised lap and drive, programming track reader, hut 0 Mega firmware | system-review.md:3636-3645; system-review.md:2640; D-570 |
| Everything else in this section | Designed or proposed on paper | A.4 |

Nothing in the beer chain can run today: no Pi program exists for any station link, no run service exists, and no leg route is written (system-review.md:2640; P5-102).

#### A.1.6 What this report must do

| Decision | What it asks of the report |
|---|---|
| D-525 (decisions.md:322) | A full summary: basis of design; system overview naming every component not yet defined; communication and power items with a few solutions each; the incident and mitigations; meaningful diagrams; every option with how it works, pros, cons and effect on the rest; the full beer chain; every fail-safe and safety consideration |
| D-526, D-533 (decisions.md:323, :330) | Every card answered "Wait for stakeholder report", alone or with other picks, appears as an open question with its options, Ron's advice and any partial answer |
| D-527 (decisions.md:324) | Physical possibility first; the physical connection audit and its diagrams are part of the report |
| D-550 (decisions.md:347) | This first draft shows open cards as open; the final draft takes the owner's answers |
| D-564 (decisions.md:361) | The system overview covers KITT LINK, Cirkitt and the whole codebase for engineers who read code; parts are written for reuse in one O&M manual for the test oval and the full layout (the one-manual reading is to confirm) |
| D-569 (decisions.md:366) | Proposals and recommendations favour flexibility for future expansion of the full layout, after safety and D-527 |

### A.2 The beer chain end to end

#### A.2.1 In one paragraph

A person orders a beer by tapping a card at BOS-1 or in person at KITT LINK (D-501 (1)). The Pi queues the order, picks the beer train (loco 6313 only, D-517) and checks the pre-run gates. Each move of the train is a short EX-RAIL leg on the command station, which alone drives and stops the train; the Pi starts the next leg only after a sensor or a person confirms the step before (docs/beer-delivery-runs.md:21-25, cited as BDR). At the loading siding the Pi arms the elevator, the fridge releases one can onto the cart, the cart lifts it to the car, and the train stays until the cart is back at the bottom (D-265, D-294). A relay cut-out keeps the loading siding dead while the cart is off the bottom (D-506; its relay and drive are not yet designed, SA-47). At the unloading siding Glacier Station lifts the can off the car and rolls it into the wall lift's gondola, which lowers it to about 1.06 m for a person to take. Until the unloader is commissioned a person takes the can and types TAKEN (D-511 (1)). Every delivery run is a supervised live test (D-518). This summary follows system-review.md:2638.

Figure A2 (fig/A2-beer-chain.svg) shows the chain as eleven plain steps. The detailed hand-off sequence (26 events) is review/phase5-steps-3-5/step3-beer-chain-sequence.svg, and the interlocks and safe states per stage are review/phase5-steps-3-5/step3-beer-chain-safety.svg.

![Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22)](fig/A2-beer-chain.svg)

*Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22). File: fig/A2-beer-chain.svg.*

#### A.2.2 Step by step

| # | Step | Station and hardware | Commanded by | Confirmed by | What a person does |
|---|---|---|---|---|---|
| 1 | Order | BOS-1: ESP32-S3-Zero, PN532 13.56 MHz reader, 24-LED ring; or KITT LINK in person | A person | The Pi answers OK, QUEUED or NO within 4 s; no reply and the ring shows red and the tap is forgotten (PR #189 firmware/bos1/BOS1_PROTOCOL.md:42) | Taps a card. There is no remote access to the Pi: no SSH (D-544) and no screen sharing (D-553 (3)) |
| 2 | Queue and gates | Pi: order queue and run service (run service not built) | Pi | Dispatcher live, power known on, blocks empty, turnouts lined, elevator at the bottom with heartbeat, fridge not known empty (BDR:86) | The supervisor answers the run's checklist, ON and GO (D-498) |
| 3 | Leg A to loading | CSB1 command station and booster, loco 6313, stop-spot IR beams | CSB1 (EX-RAIL), started by the Pi | Far stop beam (D-517 DR3 (a)); an outer timeout stops the loco if the beam is missed (BDR:215-216). The beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34; Q-193 PQ-305); until it exists the stop depends on the leg timeout | Watches the train |
| 4 | Arrival check | BD20, RFID reader, stop beam, CSB1 speed report | Pi | Far beam, fresh BD20 reading, RFID tag, speed 0, no unexpected block (BDR:101-116); otherwise HOLD and alert | Looks and decides if the check fails |
| 5 | Arm elevator, release can | Beer elevator (Rev H board 1), fridge (Rev H board 2) | Pi, then the station boards | ACK GO and STATE ARMED, then the beer-on-cart switch | After NOBEER a person decides; no automatic retry (D-517 DR5) |
| 6 | Lift and load | Elevator cart on a GT2 belt; D-506 loading cut-out relay (relay and drive NOT DEFINED, SA-47; the bottom switch cannot drive it, L-67, PA-8) | Elevator firmware; the relay is hardwired | Beer-on-train switch within 10 s, then LOADED and STATE BOTTOM; never restart on LOADED alone (D-265, D-294) | Watches; ES1 is at the loading station |
| 7 | Leg B to unloading | As step 3; wellness room hatches on a routed run | CSB1 (EX-RAIL), started by the Pi | Arrival check as step 4; hatch OPEN proven before entry (#190; not designed, D-502) | ES3 and ES4 at the hatches, ES5 inside the wellness room |
| 8 | Unload | Glacier Station (Rev H), two plates on a rack and pinion | Pi, after it confirms the train stopped (D-425, D-511 (3)) | Plate switches; plates open and clear (S7) before the next leg | Until commissioning, a person takes the can off the car instead (D-511 (1)) |
| 9 | Lower to pickup | Wall lift (Rev H board 4), C-beam and T8 lead screw | Pi, then the lift board | Bottom switch; basket-empty beam; hand-clear sensor S6 still open (I-15) | Lifts the can out at about 1.06 m (#173 body step 6) |
| 10 | Confirm and close | Pi keyboard; BOS-1 ring | A person, then the Pi | Typed TAKEN is logged; the train waits with no timeout until then (BDR:259-261). When BOS-1 is told DONE (after loading or after pickup) is not settled (BODC MAJOR 13) | Types TAKEN at the Pi's own keyboard (D-544, D-497) |
| 11 | Return | As step 3 | CSB1 (EX-RAIL), started by the Pi | Arrival check at the parking siding, whose position is a placeholder (BDR:74) | Watches the train |

Sources: system-review.md:2655-2717 (tables 1 and 2 and the sequence of events); review/delivery-basis-of-design-2026-12-22.md section 3.

#### A.2.3 Who commands what

- The command station runs each leg to its stop. If the Pi stops, the running leg finishes at its stop or its timeout and no new leg starts (BDR:277). The far stop beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34); until it exists the stop depends on the leg timeout.
- The Pi sequences the stations over each machine's own isolated link. Each station board then runs its own step, such as the elevator trip after GO (PR #189 firmware/beer_elevator/PI_PROTOCOL.md:46-54).
- Hardwired devices act without any program: the D-506 loading cut-out, the station e-stops and the master e-stop (D-506, D-509). None is built; the cut-out's relay and drive are not designed (SA-47, L-67).
- People order, answer the run's prompts, decide after a NOBEER, type TAKEN, RESET a machine after looking, and restore track power after a trip (system-review.md:2765-2778; D-441).

#### A.2.4 What a person must confirm

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | Two people for every live run with the train or a lift energised: one at the pickup or station, one with e-stop reach watching KITT LINK; start and end announced | main CLAUDE.md:56-57; docs/SAFETY.md:61-62 |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1); no remote access to the Pi (D-544, D-553 (3)) |
| Start a run | Checklist, ON and GO at the run's terminal (Enter defaults allowed, CHECKED typed) | D-498 |
| Unloading | Types TAKEN until the unloader is commissioned | D-511 (1) |
| Make the unloading siding dead before reaching in | Turns the pickup key switch to PICKUP, if PQ-301 (a) is chosen (proposed, UNVERIFIED) | PQ-301; BC-307 |
| Retry after NOBEER | A person decides | D-517 DR5 |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | BDR:249-250; P5-102 |
| Restore track power after a trip | A person; no automatic retry | D-441 |
| Clear a "needs attention" order; release a train mid-order | A person; typed CONFIRM for a release | BDR:281, :285 |
| Restock count | Open | docs/fridge-research.md:142 |

Source: system-review.md:2765-2778.

#### A.2.5 Test oval and full size

On the test oval the manual pickup is at table height. On the full layout the rail is at about 2.30 m (D-523), so before the unloader is commissioned the person reaches up over the siding, with a second person at the e-stop and KITT LINK (system-review.md:2716; P5-315). The #173 wall lift stays on the full layout but is not integrated until fully tested (D-524). There is no track lift on the full layout (D-524).

#### A.2.6 Where the chain is not yet complete or safe

These are the eleven Phase 5 step 3 conclusions (system-review.md:2643-2653). Items 1 to 10 are gaps or exposures; item 11 is the property that holds as designed. Each gap is treated in C.4 (fail-safes) and, where a card asks for a choice, with its options in E.1.4 (station machines and the beer chain) and D.2.8 (station holds).

1. The Pi-independent train holds meant for the CSB1 have no physical path to it: 6 to 8 inputs (stop beams and station holds) against about 5 free header pins, or none with the 8874 shield, at 3.3 V logic, 9 to 11 m away at full size, with no isolation designed (P5-301, BC-301).
2. A can may fall from rail height at the elevator's top transfer, which has no car-present check, and at the unloader's roll-off, which has no hardwired gondola check (P5-302, PA-10).
3. The wall lift can crush a hand at the pickup opening, and its hand-clear sensor fails "clear" on a broken wire (P5-303, PA-9).
4. The elevator firmware on PR #189 moves the cart without a Pi command after a local reset and at every power-up, and can be built with the local STOP ignored (P5-304, PA-5).
5. "Train stopped" at the unloader has no defined source (P5-306; D-511). A cut-out on the plates contact alone leaves the unloading siding live while a hand is in it during the manual pickup, so a pickup key switch in series with the coil is proposed (P5-315, BC-307, UNVERIFIED).
6. A station e-stop stops that station's motor, not the train. The owner chose station-only stops (D-509) and this is not re-asked. The remaining exposure: a person at a station can be reached by a train that the station e-stop does not stop (finger gaps of 2.5 mm to the gondola and 3.3 mm to the tower legs, H-5); the master e-stop, the reach e-stops ES6 and ES7 and the second person cover it (P5-308).
7. At full size every live run needs two people and e-stop access, and the manual pickup at about 2.30 m is no exception (P5-315; BODC MAJOR 6).
8. The wall lift's power-off hold required by D-540 can keep a trapped hand trapped, the case D-482 names (P5-303; Q-193 PQ-304).
9. Whatever confirms the pickup releases the next leg, and at full size the Pi keyboard may be out of sight of the pickup (P5-307; Q-197 PQ-306).
10. Glacier Station needs at least two Rev H boards (PA-28); riley316's latest tower holds one (P5-309).
11. No stage relies on timing to keep a train and a machine apart, as designed: every release is a sensor or a person, and every timeout ends in HOLD (P5-314).

#### A.2.7 Open questions on the beer chain

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. The "Expansion (D-569)" column gives this section's growth check in short; A.5.7 summarises it for the whole full-size design.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-193 PQ-301 (SAFETY) | Unloading siding cut-out | (a) relay with plates-open, pickup key switch and ES2 contacts in series; (b) plates contact only; (c) no cut-out | E.1.4, entry Q-193 (PQ-301) | No | No effect on growth beyond D-554; advice unchanged, because the cut-out is per siding and needs no CSB1 pin (E.1.4); an added unloading siding takes its own relay, key switch and ES contact |
| Q-193 PQ-303 (SAFETY) | Can-fall protection at the transfer points | (a) catch and a hardwired car or cart check; (b) catch only; (c) Pi checks only | E.1.4, entry Q-193 (PQ-303) | No | No effect on growth beyond D-554; advice unchanged, because the catch and permissive are per transfer point and read by that station's own board (E.1.4); each added station or lift repeats them |
| Q-193 PQ-304 (SAFETY) | Wall lift pinch at the pickup | (a) D-482 detect and release with a hold that cannot trap a hand; (b) guard and hand-clear sensor only | E.1.4, entry Q-193 (PQ-304) | No | No effect on growth beyond D-554; advice unchanged, because the rule is per lift; each added lift (D-501 (2)) needs the same force check, guard and no-trap hold |
| Q-193 PQ-305 (SAFETY) | How station holds and stop beams reach the CSB1 | (a) one isolated input board at the CSB1; (b) relay cut-outs where possible plus (a) for the beams; (c) through the Pi | D.2.8 (entry in E.1.4 points there) | No | Supports the advice: about 5 free CSB1 header pins do not cover growth; (b) needs no pin per station and the expander form of (a) adds inputs without header pins (D.2.8; expander support UNVERIFIED, U-302) |
| Q-196 PQ-502 (SAFETY) | Who watches the train on a full-size run | (a) operator at KITT LINK and an escort with the train; (b) one person walking with the train; (c) operator with wired cameras plus the second person | B.9 (entry in E.1.6 points there) | No | Advice unchanged: under (a) a longer route asks only for more route e-stops within the escort's reach (L5); USB cameras (c) take Pi USB capacity that added stations also need (B.9; PA-15) |
| Q-197 PQ-306 (MAJOR) | Where unloading is confirmed at full size | (a) Pi keyboard within sight of the pickup; (b) BOS-1 card tap; (c) wired CONFIRM button | E.1.4, entry Q-197 (PQ-306) | No | No effect on growth beyond D-554; advice unchanged: (c) takes one input on a pickup-corner board, and the wall-lift board has one spare input, which it competes for (P5-303); each added pickup needs its own input and message class |

All parts named in these options are UNVERIFIED under D-527 until checked (BC-301 to BC-310).

### A.3 The basis of design

A basis of design states what the system must do, the rules it must meet and the figures it is sized on, before parts are chosen. KITT's basis has three parts: the delivery basis of design and its check (A.3.1), the standing owner decisions that bind every design (A.3.2), and the layout rules L1 to L22 for the full-size layout (A.3.3).

#### A.3.1 The delivery basis of design and its check

The delivery basis of design (review/delivery-basis-of-design-2026-12-22.md, cited DBOD) covers one beer order from the card tap to the person lifting the can out, on the test oval first and then the full layout: the delivery path, the route through the building, each station, the interlocks between stations and the train, power, decided and open items, and the test order (DBOD section 2; owner work list item I; D-399). It was written by Bassam for Ron's review and makes no decision. It was written before D-509 to D-554: its track lift section (5.7) is superseded by D-524; its unloader "retracted" text (section 5.5) by D-511; it names no e-stops, which D-509 and D-518 add; and each machine's power-off state is now set by D-540 (table below). Its test order builds up in three stages, each starting only when the one before is recorded as passed: each station alone on its own bench supply (D-264), then the test oval, then the full layout after the floor plan and GFCI (DBOD section 11).

Two independent checks were merged into review/delivery-bod-check-2026-12-22.md (cited BODC): 8 SAFETY, 13 MAJOR and 17 MINOR findings. Most went to the owner as cards Q-151 to Q-158 and were answered. The table gives the SAFETY findings and the MAJOR findings that shaped later decisions.

| BODC finding | Outcome |
|---|---|
| SAFETY 1 to 3: the unloader's safe state conflicts between D-267, D-425 and D-482; "retracted" does not fit the plates; "train stopped" has no source | D-511: plates open and can lowered on link loss, STOP or power loss; "retracted" means open and clear, proven by a sensor that reads not clear on a broken wire; a "not home" hold at the CSB1 or station node. "Train stopped" is still undefined (P5-306; Q-193 PQ-301) |
| SAFETY 4: no e-stop anywhere | D-509: an e-stop at every station and a master e-stop, none through the Pi; D-518 adds one inside the wellness room |
| SAFETY 5: a debug mode may bypass the station interlocks | D-510 (3): a station's debug mode never bypasses the hand and pinch protections |
| SAFETY 6: D-441 not cited | D-441 now applies throughout (A.3.2) |
| SAFETY 8 and MAJOR 3: uncommanded motion at power-up | D-510 (2): no station moves after power-up or RESET until the Pi has confirmed the train state. The PR #189 elevator firmware still breaks it (PA-5, P5-304) |
| MAJOR 6: the full-layout test order lacks the two-person rule and e-stop access | Still open in the test order (system-review.md:2744, I-23) |
| MAJOR 10: DR2 "never unattended" conflicted with the live-test rule | D-518: every delivery run is a supervised live test |
| MAJOR 13: BOS-1 DONE is sent after loading in the firmware but after pickup in the DBOD | Not settled; for riley316 (BODC MAJOR 13) |
| Hatch findings (MAJOR 2, MINOR 1, 2) | D-502: the wall hatches became research task R-wall-hatch; Q-155 and Q-156 wait for it |

#### A.3.2 Standing decisions that shape the design

| Decision | Rule | Effect on the design |
|---|---|---|
| D-001 (decisions.md:23) | The CSB1 is the sole authority for track power and motion; dry run by default; unknown counts as occupied; unknown IR counts as fouled; ambiguous sensor state means STOP and alert; KITT LINK is not a safety device | Every move starts in EX-RAIL; every sensor must fail toward "occupied" or "stop" |
| D-215, D-451 (decisions.md:85, :248) | No power until the USB isolators are procured (bought and fitted in line: Ron's reading, confirmed by the owner's Q-141 row); H6 checks of equipment from the fault; GFCI required for the full layout; each power-on needs a yes | All work in this report is paper or bench (D-264) |
| D-222 (decisions.md:92) | No two trains kept apart by timing alone; per-block detection first | One BD20 per block (D-213); no timed separation anywhere in the chain |
| D-228 (decisions.md:96) | With CAN turnout nodes, turnout commands start in EX-RAIL; no node or Pi service throws a turnout on its own; CAN is for feedback only | Nodes take commands from DCC (D-412) and report on CAN; the Pi listens only (D-400) |
| D-242 (decisions.md:435) | Every board on its own supply; USB for data only | No board takes power from the Pi; the BOS-1 board needs its own supply for the whole board (D-311 note; PA-33) |
| D-267 (decisions.md:122) | Nothing on the Pi's header pins; the Pi links only through its USB ports, each behind an isolator | Rev H J5 goes through a USB-to-serial adapter; the elevator must stop by itself on a missed heartbeat |
| D-327 (decisions.md:374) | USB isolators CSB1 to Pi and Pi to Mega, floating supplies, feeders unplugged before cleaning | The isolation domains of review/physical-audit/isolation-domains.svg |
| D-344 (decisions.md:141) | Elevator, fridge and lift: no power from the Pi, USB only, no wireless | Station links are wired USB; radios off (D-553 (1)) |
| D-387, D-395 (decisions.md:184, :192) | One controller per turnout; points proven by two end-of-travel contacts; a district counts as live only on fresh DCC presence | One node per turnout; the node and monitor-node design (A.4) |
| D-400, D-412 (decisions.md:197, :209) | The CAN gateway only listens; the lined latch expires on its own; each node takes DCC from its own district's bus at the far end | A dead district gives no throw and no proceed aspect; the Pi cannot transmit on CAN |
| D-425, D-511 (decisions.md:222, :308) | Unloader interlocks through the Pi; plates move only after the Pi confirms the train stopped; safe state plates open | Steps 8 and 9 of the chain |
| D-436 (decisions.md:233) | The feeders are unplugged at the CSB1 before any mains tool touches the track | On the test oval, with no GFCI, the protection against a repeat of the D-206 fault (D-451, Ron's note) |
| D-441 (decisions.md:238) | District latches off after a trip; latching TRACK POWER STOP; Pi-alive expiry in EX-RAIL | Power returns only on a person's command |
| D-497, D-544, D-545 (decisions.md:294, :341, :342) | Any remote session is view only; Pi on Wi-Fi as a client, no SSH, firewall; fixed USB device names with identity check; a written link spec for every machine and BOS-1 | With no SSH and no screen sharing (D-553 (3)) there is no remote access to the Pi; every station link needs a spec before use |
| D-501 (decisions.md:298) | Ordering from KITT LINK in person or BOS-1 for now; the full layout must allow more trains, track, lifts and BOS stations | Expansion headroom is a design requirement (D-569) |
| D-506, D-510 (decisions.md:303, :307) | Fail-safe loading cut-out; dedicated loading and unloading sidings; no motion after power-up until the Pi confirms; debug never bypasses pinch protection | Station sidings on the full route; the cut-out relay |
| D-509, D-518 (decisions.md:306, :315) | An e-stop at every station and a master e-stop, none through the Pi; every delivery run a supervised live test; an e-stop inside the wellness room | ES1 to ES5 and the master in phase 1 |
| D-517 (decisions.md:314) | Named loading and unloading spots; stop beam through a siding node with a per-beam test; one can per trip; a person decides after NOBEER; 6313 only | The leg design and the stop-beam path (P5-301) |
| D-523, D-524 (decisions.md:320, :321) | Planned for about 237 ft of main plus about 50 ft of sidings; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)); rail at about 2.30 m; no track lift; the #173 wall lift stays, not integrated until tested | Heights, station designs at 2.30 m (#173 drawn at 2.40 m) |
| D-527 (decisions.md:324) | Physical possibility first, for every board, supply, isolator, hub, adapter and cable | The physical audit (system-review.md:1277) and every UNVERIFIED mark |
| D-534 (decisions.md:331) | A commissioning report for the full layout, written later | Commissioning hold points (for example D-535 (3)) are recorded there |
| D-535 (decisions.md:332) | Glacier Station may run without its magnetic release links for bench testing only; the design documents include the links; they are installed before the full-layout commissioning | A hold point for the unloader before full-layout commissioning |
| D-540 (decisions.md:337) | Every machine has a passive safe state, proven with power removed | A brake, spring, weight or self-locking stage on each machine before any motor run |
| D-546, D-552 (decisions.md:343, :349) | No structural engineer for this scope; hangers, bracing and station frames sized per study section 4.6 with a written calculation reviewed by a second engineer; hazardous materials survey of the coffer finish waits for this report | Nothing fixed to the building until the calculation and the survey answer exist |
| D-553 (decisions.md:350) | Radios off on every layout board (CSB1, Rev H, BOS-1), checked at commissioning; the CSB1 KITT build is flashed later, not before first power-on; no screen-sharing server on the Pi; no service on the Pi accepts network connections ("DONT LET THE PI BECOME A SERVER": Ron's reading, to confirm) | No remote viewing; a future web ordering app must not make the Pi a server |
| D-554 (decisions.md:351) | The wellness route is a reversing section with an auto-reverser; W2 opening accepted; kitchen and wellness room first; 14 turnouts maximum | Phase 1 and the build order (A.5) |
| D-567 (decisions.md:364) | Q-188, all (a): JQ-4 point contacts are microswitches on the tie-bar side; JQ-5 a block counts occupied while a turnout in it is not lined, its frog is dead or its node is silent; JQ-7 meter checks on the laid Electrofrogs with the track unpowered, then modify them; JQ-8 rename the command station's districts (for example CS-MAIN, CS-PROG) and put the turnout blocks on the main district | Settled for the test oval; at full size JQ-8 can be followed for at most one district (A.5.4 point 1) |
| D-569 (decisions.md:366) | Proposals favour flexibility for future expansion, after safety and D-527 | A.5.7 |

#### A.3.3 Layout rules L1 to L22

L1 to L12 were confirmed for now by D-522 (decisions.md:319), with later amendments; L13 to L22 are proposed by the layout study (review/full-size-layout-study-2026-12-22.md:187-217) unless a decision names them.

| Rule | Text (short form) | Status |
|---|---|---|
| L1 | No trains over people's desks, except the oval's straight section | Confirmed (D-522), amended by D-528 and D-531. Track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532). The window-row chair zone and the private offices wait for this report (D-532 (2), Q-169) |
| L2 | Room for more delivery trains, track, lifts and BOS stations | Confirmed (D-522; D-501) |
| L3 | About 100 ft now; planned for Phase I plus Phase II, about 237 ft of main plus about 50 ft of sidings | Confirmed, amended by D-523; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)) |
| L4 | Dedicated loading and unloading sidings; fail-safe cut-out at the elevator | Confirmed (D-506; D-510 in principle) |
| L5 | An e-stop at every station and a master e-stop, none through the Pi; a stop within reach from any point on the route | Confirmed (D-509, D-518) |
| L6 | Two motorised hatches where the track passes the wellness room walls | Confirmed; design open (D-502) |
| L7 | GFCI covers the full layout | Confirmed; flexible only on the number of devices (D-522); arrangement open (Q-129) |
| L8 | About 11 turnouts, 4 interlocked pairs and a wye | Confirmed (D-396); the combined route has 14 at maximum build-out (D-554) |
| L9 | No track or support in a door swing, egress route or exit sign, or reducing headroom on a path of travel | Confirmed |
| L10 | No track or support blocks sprinkler discharge or access to serviced ceiling equipment | Confirmed |
| L11 | Every turnout, station, hatch and fixing reachable from a stepladder on open floor | Confirmed; the north passing siding's turnouts over the desks fail it (P5-408, Q-194 PQ-405) |
| L12 | Rail at about 2.30 m; unloader and wall lift to be checked for it | Confirmed, amended by D-523 |
| L13 | Minimum radius 22 in; Peco SL-E88 #5.5 Electrofrog | Proposed; radius and turnouts decided by D-541 (1), (4) |
| L14 | Sprinkler clearances per the NFPA 13 edition VBBL 2025 references | Proposed; sprinkler designer to confirm edition and values |
| L15 | Nothing hung from ducts, sprinkler pipe, light stems, conduit or tray | Proposed |
| L16 | No fixings into the core wall; suite separation and corridor wall only with the coordinating registered professional's agreement | Proposed; the landlord and code consultant part disregarded by the owner (D-546) |
| L17 | Stations that lift a can sit in a coffer, clear of soffits | Proposed |
| L18 | Track crosses beams and duct bands at right angles; never along a band within the sprinkler obstruction distance | Proposed |
| L19 | No new wall openings except the two hatches | Proposed; amended for W2 by D-554 |
| L20 | Earthquake restraint of every KITT element (S2), and of overhead elements over exits and paths (N1), sized per study 4.6 | Proposed; no structural engineer (D-546); written calculation reviewed by a second engineer (D-552) |
| L21 | Pickup, BOS-1 and the KITT LINK screen reachable without entering the wellness room | Proposed |
| L22 | Continuous containment (raised edge or catch tray) wherever track is over occupied floor, food preparation or circulation; a catch under every can lift path | Required over desks (D-531) and over the kitchen island, lounge and pool table (D-532); proposed elsewhere |

**Expansion (D-569).** L2 (D-501, D-522) is the rule that requires growth. None of the proposed rules L13 to L22 sets a numeric ceiling on track, turnouts, districts or stations; they set where and how added track may go. The rules that bear most on growth, in this report's reading: L11 (confirmed) keeps turnouts and fixings off the desks, which is why the north passing siding is in question (PQ-405, A.5.7); L19 allows no new wall opening beyond the two hatches and W2 (D-554 (2)), so a route into another room needs an amendment; L17 puts can-lifting stations in a coffer; L22 adds a catch for every length of track added over occupied floor (D-531, D-532). The proposed rules are kept as written; safety rules come before D-569.

#### A.3.4 Key design figures

| Figure | Value | Basis |
|---|---|---|
| Rail height, full layout | About 2.30 m | D-523 |
| Pickup height | About 1.06 m | #173 body step 6 (DBOD section 1) |
| Minimum radius | 22 in (559 mm) | D-541 (1) |
| Turnouts | Peco SL-E88 and SL-E89 Electrofrog, code 100, soldered joints with joiners | D-541 (4), (5) |
| Main length, full build-out | About 255 ft, plus about 35 ft of passing sidings | Study 6.3b |
| Main length, phase 1 | About 121 ft | Study 6.3c |
| Turnouts, full build-out and phase 1 | 14; 6 or 8 | D-554; Q-190 answered "Wait for stakeholder report" (D-568), open here under D-533 |
| Cans per trip | One | D-517 DR4 |
| Beer train | Loco 6313 only; 3176 not yet | D-517 DR9 |
| CSB1 output limit | MAX_CURRENT 2250 mA or less per output, so both outputs plus logic stay under the 5 A barrel jack | PA-2 |
| Can mass | About 0.37 to 0.39 kg | docs/fridge-research.md:74 (system-review.md:2790) |

#### A.3.5 Open questions on the basis of design

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. The "Expansion (D-569)" column gives this section's growth check in short; A.5.7 summarises it for the whole full-size design.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-169 (SAFETY) | Does L1 cover the chair zone of the window desk row and the private offices; is the wellness room on every lap or on routed runs only | L1: desks and their chairs both count, or desks only. Wellness room on every lap (C1), or on routed runs only when free (C2) | E.1.5, entry Q-169 | Yes: track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532) | Advice unchanged: L1 is a safety rule and comes before D-569. Counting the chair zone narrows where added track may run; its effect on revision 2's north straight is not checked (UNVERIFIED, E.1.5). C2 keeps the hatches closed except on routed runs (E.1.5) and, in this report's reading, does not limit growth |
| Q-175 (SAFETY) | Confirm the combined route as a whole and its turnout count | Confirm the combined route; confirm 12 turnouts (the card's count, amending D-396). Applied to revision 2: confirm revision 2; 14 turnouts as drawn (D-554), or 12 if PQ-405 (b) is chosen (E.1.5) | E.1.5, entry Q-175 (the card's advice and its reading on revision 2) | Yes: the oval may run over desks on its straight, and the L22 catch is required over desks (D-531). The route as a whole and the count wait (D-531 (3)); D-554 has since set 14 as the maximum on revision 2 | Revision 2 is the maximum build-out drawn so far (D-554 (3)); growth beyond it is added at the far ends of the CAN chain and the districts (P5-410; A.5.7). The count of 12 under PQ-405 (b) removes a passing place; that trade-off is under PQ-405 (A.5.7) |
| Q-173 question 10 (SAFETY) | Is there a hazardous materials survey covering the coffer finish, needed before any anchor into the coffer slab | Survey exists (say where); no survey: arrange one before any anchor | E.1.5, entry Q-173 question 10 | Yes: no structural engineer for this scope (question 11, D-546; sizing per study 4.6 with a written calculation reviewed by a second engineer, D-552); question 13 disregarded; question 15 not rated; the base-building sprinkler layout to be obtained through joe-braun-FLOW's site material (D-546) | No effect on growth beyond D-554; advice unchanged, because it is a safety gate: every anchor, including those for later track, waits for the answer (D-546 (1)) |
| Q-178 part 6 (MAJOR) and part 7 = JQ-6 (MINOR, J-38; the card is MAJOR) | Which board reads each BD20; the frog relay rating | 6: the nearest turnout controller, or the hut 0 Mega. 7: a frog relay rated for the district short, or keep the G5V-1 (1 A); item J's options are JQ-6 (a) the G2R-1-E with a switching rule, or (b) a heavier relay | Part 6: E.1.2, entry Q-178 part 6. Part 7: E.1.3, entry Q-178 part 7 = JQ-6 | Yes: parts 1 to 5 decided (D-541) | Part 6: supports the advice; reading by the nearest node grows node by node on CAN, while BD20s read by hut 0 have no full-size form (D.2.1, option (c)). Part 7: no effect on growth beyond D-554; one relay set per turnout node |

### A.4 System overview

This chapter names every component of KITT, grouped as the hardware is grouped, with its status and what is still open. Tables A.4.3 and A.4.5 are written so they can be lifted into the train's O&M manual, one manual for the test oval and the full layout with layout-specific sections (D-564 (4), a reading still to confirm). The software is summarised in A.4.4; the codebase is described in full in Section B (D-564 (2)).

#### A.4.1 How the parts fit together

Figure A1 (fig/A1-system-overview.svg, shown in A.1.1) shows every component and every link type on one sheet, schematic and not to scale. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/power-tree.svg (every supply and fuse), review/physical-audit/data-links.svg (every data link with connector and voltage), review/physical-audit/isolation-domains.svg (where the electrical barriers are), review/physical-audit/mega-node-pinmap.svg (the turnout node's pins) and review/physical-audit/csb1-pins.svg (the command station's spare pins).

The system has six layers. Each layer talks to the next only through the links named.

1. **Authority over the track.** The command station CSB1 runs EX-RAIL and sends DCC on its outputs. A booster CSB1 repeats that signal on more districts, fed by RailSync (D-440, D-412). Each output feeds one district bus, which feeds the rails through short feeders (P5-406; D-566).
2. **Feedback from the track.** One BD20 per block reports occupancy (D-213). Each turnout node proves its points with two microswitches (D-395, D-567), checks its foul sensors (D-416), reads up to three RFID readers (D-409) and reports on a CAN chain over Cat5e. The Pi listens to that chain through a listen-only gateway and never transmits on it (D-400). Each node takes its commands from DCC on its own district's bus, so a dead district gives it no command (D-412).
3. **The Pi and its links.** The Raspberry Pi 5 (D-401) reaches the command station, the CAN gateway, the hut 0 Mega on the oval and BOS-1 over USB, each through its own USB isolator (D-267, D-327, D-400 (3), D-503). It reaches each Rev H station board through a USB-to-serial adapter to the board's isolated J5 connector (D-333, D-545). At full size the stations are 7.7 to 10.9 m from the enclosure by route, beyond one 5 m USB segment, so a station hub with an active repeater or a station bus is needed (PA-16; Q-184).
4. **Delivery stations.** BOS-1, the fridge, the beer elevator, Glacier Station, the wall lift and two wellness room hatches, each on its own 24 V supply (5 V for BOS-1) with its own board (D-242, D-344).
5. **Power.** Mains through GFCI protection on the full layout (D-451) feeds the floating CSB1 supplies, the 12 V node supplies, the 24 V station supplies and the Pi's 27 W supply. No board takes power from the Pi (D-242).
6. **Stops.** The master e-stop drops track and station power; each station e-stop removes that station's motor power through a station relay into the Rev H J2 (motor supply) and J6 (STOP input); none runs through the Pi (D-509, PA-30). The D-506 cut-out keeps the loading siding dead while the elevator cart is off the bottom; it is decided, its relay and drive are not designed, and the elevator bottom switch cannot drive it (SA-47, L-67, PA-8). The latching track power stop and the Pi-alive expiry are decided (D-441) and not built.

The physical audit (system-review.md:1277, 64 parts, 123 links, 60 findings of which 13 SAFETY) found the Pi's isolated USB links, the CAN chain, the turnout node's pin count, the Rev H J5 pinout and the BOS-1 perfboard link physically possible as drawn, and found these not possible as drawn: no servo supply and a keep-alive switch that cannot switch the servo (PA-3); eight unloader inputs on a five-input board (PA-28); the elevator bottom switch driving the D-506 relay (L-67); BOS-1 board v1, whose v1.1 design D-311 approved (PA-33); route c with the 8874 shield fitted (PA-25); USB at full-size distances on one segment (PA-16); a Pi on a 3 A supply and a bus-powered hub (PA-15); a USB-C lead from a Rev H controller to the Pi or a hub (PA-7); and the command station's district detectors, which have no 5 V supply (PA-26). It also found these unsafe as drawn, each needing a change before power: a stop that cuts the CSB1 DC input does not latch (PA-1); the booster can draw about 10 A through a 5 A jack (PA-2); cutting Rev H motor power removes holding torque (PA-4); the elevator firmware moves the cart at every power-up (PA-5); a Rev H J5 lead fits the motor connector J3 (PA-6); and break-beams read clear on a broken wire (PA-9) (system-review.md:1304-1310). Those items appear as NOT DEFINED or PROPOSED below, and the unsafe findings are treated in C.2.7 (power) and C.4 (fail-safes).

#### A.4.2 Status used in this register

| Status | Meaning |
|---|---|
| DECIDED | An owner decision (D-id) fixes the part or arrangement. It may still be unbought, unbuilt and unpowered. For software, the code is on main 01e24ed; that does not mean it is complete or safe to arm |
| PROPOSED | A review or design proposes it; an owner card is open or the item has not yet been put to the owner |
| NOT DEFINED | No part, design or method is chosen. Where a decision requires the item but names no part or method, the item is NOT DEFINED and the decision is given as its basis |

Figure A3 (fig/A3-status-map.svg) shows the 102 register items by status: 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED. SA-01 to SA-92 keep their first-draft numbers; SA-93 to SA-102 were added at the check so that every component in Figure A1 has a row, and sit in their groups.

![Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22)](fig/A3-status-map.svg)

*Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22). File: fig/A3-status-map.svg.*

#### A.4.3 Component register

One row per component or design item shown in Figure A1, grouped as in Figure A1. The basis column gives the decision, finding or card the status rests on; the last column gives what is still open.

**Command and track power**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-01 | EX-CSB1 command station | DECIDED | D-384, D-402, D-440; P-10 | Arrival of the replacement boards not recorded in the sources read (UNVERIFIED); KITT build flashed later (D-553 (2)) |
| SA-02 | EX-CSB1 booster 1 | DECIDED | D-440; P-11 | No KITT booster script; trip not latched, reported or restored (P5-110). Expansion: two districts per board at MAX_CURRENT 2250 mA or less per output (PA-2); every booster district added for growth inherits P5-110 until it is fixed (C.3.4) |
| SA-03 | Booster scheme at full size | PROPOSED | P5-406, P5-407; PQ-402 on Q-195 | CSB1 boosters, 8874 shields or a commercial booster. Expansion: phase 1 uses all four outputs of two CSB1 and full build-out all six of three; D-501 growth needs a fourth CSB1 or an 8874 shield (system-review.md:3102); a booster above 5 A halves the BD20 turns (P5-407). A.5.7 |
| SA-04 | CSB1 DC supplies (floating) | NOT DEFINED | P-13; P5-19; PA-2 | Model, voltage (14 to 16 V advised) and rating not chosen |
| SA-05 | RailSync source output | PROPOSED | D-412; PQ-111 on Q-164; PAQ-2 on Q-183 | Dedicated output or shared with PD-1 |
| SA-06 | Reversing method, wellness route | PROPOSED | D-554; P5-401, P5-402; PQ-401 on Q-194 | MAIN_AUTO output, BOOST_AUTO, or a separate board; bench gate. Expansion: under PQ-401 (a) both command station outputs are in use (A RailSync, B PD-2), so the programming track needs a changeover (P5-413) and a second reversing section would need a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED) |
| SA-07 | Booster trip latch and restore | NOT DEFINED | D-441; P5-110; PQ-104 on Q-164 | Nothing latches, reports or restores a booster trip |
| SA-08 | District presence detectors (CSB1 side) | NOT DEFINED | D-440; P-14; P5-32 | 6N137 per district required; no 5 V source; not on any BOM |
| SA-09 | PROG changeover switch | NOT DEFINED | P5-413; U-417 | Part, DC rating, break-before-make |
| SA-10 | District buses PD-1 to PD-5 | PROPOSED | Step 4 (system-review.md:3086) | 14 AWG unbranched runs; rail resistance UNVERIFIED. Expansion: runs of 12 to 31 m leave a wide coin-test margin, and a 41 m single run (0.68 ohm) still passes at 4.5 A (system-review.md:3104); each added district is one more unbranched run with its taps at the far end (P5-403) |
| SA-11 | Feeders 20 AWG or heavier | DECIDED | D-566 (20 AWG accepted where the check shows WARN, against Ron's advice of 18 AWG) | Real rating from the maker's datasheet (UNVERIFIED) |
| SA-12 | Track: code 100, 22 in radius, SL-E88/89 | DECIDED | D-541 (1), (4), (5); J-39 | Track brand not recorded; expansion gaps (U-424) |
| SA-95 | Track terminal blocks at each CSB1 output | PROPOSED | PA-23; step 4 (TB-1 to TB-3 in phase 1) | CSB1 terminals take 16 to 28 AWG; 14 AWG bus lands on a terminal block. Expansion: TB-1 to TB-5 at full build-out, one per district output (system-review.md:3236); each added district adds one, in the enclosure |
| SA-96 | Insulated gaps; G1 and G2 positions | PROPOSED | D-214 (double gaps at block boundaries); U-422 | G1 does not fit south of the north duct band on the layout study's Figure 8, review/full-size-layout-study/fig8-combined.svg (UNVERIFIED) |

**Turnout nodes and other node boards**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-13 | Mega 2560 + KS0006, test oval | DECIDED | D-408 (working assumption) | KS0002 regulator and switch-over UNVERIFIED |
| SA-14 | Full-size board: Mega or Nano, per turnout or pair | PROPOSED | D-539; Q-183 (PAQ-4); JQ-17, JQ-18 | Owner choice after this report. Expansion: the Mega leaves 15 to 19 pins spare per node; the Nano R4 leaves none; a per-turnout controller adds turnouts one box at a time (E.1.3) |
| SA-15 | CAN interface MCP2515, ISO1042, R1SX | DECIDED | D-397, D-408; P-17 to P-19 | RESET RC and isolated-side preload (J-21); isolated supply choice JQ-16 open on Q-189 (Ron: (a), R1SX with preload). Expansion: the chain allows 300 m less 6 m per node; about 64 to 71 m is installed for 17 to 22 nodes at full build-out against 168 to 198 m allowed (system-review.md:3206; P5-410). The node id straps may allow fewer ids than 17 to 22 nodes (D.2.5, encoding not stated) |
| SA-16 | CAN gateway SH-C30G, listen-only | DECIDED | D-400; P-6 | USB current and isolation rating not published |
| SA-17 | DCC tap 6N137 from own district | DECIDED | D-412; P-24 | Pull-up value not drawn (P-24) |
| SA-18 | Node 12 V supply | PROPOSED | J-10; Q-187 (JQ-1); PQ-406 on Q-195 | GST60A12 count and where the supplies sit. Expansion: two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m; 7 supplies (8 to 9 with hut fans) at full build-out (P5-409); each added supply adds GFCI leakage (P5-415) |
| SA-19 | Servo supply and keep-alive switch | NOT DEFINED | PA-3; J-1, J-5; Q-187 (JQ-2) | 2N7000 cannot switch the servo; no servo regulator chosen |
| SA-20 | Brown-out protection | NOT DEFINED | J-2; JQ-3 on Q-187 | Method not chosen |
| SA-21 | Point contacts: microswitches | DECIDED | D-395; D-567 (JQ-4 (a)) | Part number and mounting detail |
| SA-22 | Frog relays G2R-1-E | PROPOSED | D-541 (7); J-38; Q-178 part 7 | Contact rating against a 6 to 10 A short |
| SA-23 | IR foul sensors TSSP4038, TSAL6200 | DECIDED | D-416; P-22, P-23 | Per-beam gating (P5-113) |
| SA-24 | Lamp drivers TBD62083APG | DECIDED | D-408; P-28 (MAX7219 evaluated, item K) | Pin data from search only (UNVERIFIED); KQ-1 open on Q-165 (Ron: (a), keep the TBD62083APG) |
| SA-25 | Real-time clock for street lamps | DECIDED | D-555 | Module, address and setting method UNVERIFIED |
| SA-26 | Huts, one per node | DECIDED | D-250, D-246 | Bought after all phases; fit of the item J node UNVERIFIED (P5-412) |
| SA-27 | Monitor nodes M-PD2, M-PD1 | PROPOSED | P5-403; PQ-403 on Q-194 | Prove the reversing district (and PD-1 with 6 turnouts) live. Expansion: every district added without a turnout node needs its own monitor node, one more CAN node and about 5.2 W (E.1.1, PQ-403) |
| SA-93 | Hut 0 Mega (test oval only) | DECIDED | D-408, D-248 | Stays on USB to the Pi behind its D-327 isolator; supply choice decides the isolator load (PA-43) |
| SA-94 | CAN terminators, 120 ohm, two ends only | DECIDED | D-397 (3) | Gateway terminator switching not described by the maker (PA-44). Expansion: the E1 end is fixed; the chain is extended only at its far end and the far terminator moves to the new last node at each stage (P5-410) |

**Detection and RFID**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-28 | NCE BD20, one per block | DECIDED | D-213; P-25 | 10 in phase 1, 20 at full build-out. Expansion: 4 turns only on outputs of 5 A or less; 2 turns above 5 A miss a single resistor-wheelset car (P5-407), so added districts stay on 5 A outputs |
| SA-29 | Which board reads each BD20 | PROPOSED | D-541 (6); PQ-115 on Q-163 | Hut 0 Mega or turnout Mega; monitor node at full size |
| SA-30 | PN532 V3 readers, 13.56 MHz | DECIDED | D-409, D-446; D-547 (bench lot first) | Clone boards against the Elechouse V3 (UNVERIFIED) |
| SA-31 | Reader wiring on the oval nodes | PROPOSED | PQ-110 on Q-165; Q-189 (JQ-9, JQ-13) | HSU, pull-ups, reach about 1 m (UNVERIFIED). Expansion: HSU caps each Mega at three readers (every spare UART used), so more readers mean more nodes (D.2.6) |
| SA-32 | Full-size readers and reader nodes | NOT DEFINED | PQ-112 on Q-167 (D-547); JQ-10 | Count 5 to 20 in phase 1; board and position. Expansion: 10 to 40 readers at full build-out (system-review.md:3042); reader nodes grow at the chain's far end, 6 m of CAN allowance each (D.2.6; P5-410) |
| SA-33 | Stop-spot beams via a siding node | DECIDED | D-517 DR3 (a); D-416 | Siding node not designed |
| SA-34 | Stop-beam path to a CSB1 input | NOT DEFINED | P5-301; BC-301; PQ-305 on Q-193 | 6 to 8 inputs against about 5 free pins; no isolation. Expansion: the CSB1 header pins do not grow with the layout; relay cut-outs or an expander on an isolated input board take added inputs (D.2.8; U-302 UNVERIFIED) |
| SA-35 | Block lights 2 to 4 data at full size | NOT DEFINED | P5-420; PQ-408 on Q-195 | Pi cannot send on the CAN chain (D-400 (2)). Expansion: under PQ-408 (a) DCC traffic for more than 20 blocks is not computed (UNVERIFIED); the address plan should reserve addresses for added blocks (D.2.9) |
| SA-36 | Car-present check at the elevator top | NOT DEFINED | P5-302; BC-304; PQ-303 on Q-193 | Input only with the JP3 change or another board |

**Stations and machines**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-37 | BOS-1 perfboard station | DECIDED | D-311; PR #189; P-41 | Not tested with the Pi; no Pi-side owner |
| SA-38 | BOS-1 board v1 (design approved, D-311) | NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED |
| SA-39 | Fridge and can release (Rev H board 2) | DECIDED | D-437; D-377 | Detailed design approved; fridge unit, relay box, refrigerant open (P-44, PA-12, PA-37) |
| SA-40 | Beer elevator (Rev H board 1) | DECIDED | D-333, D-530; P-43 | Firmware stops on link loss not written (P5-13, P5-102) |
| SA-41 | Rev H J5 and J3 share one connector part | PROPOSED | PA-6; PAQ-7 on Q-180 (D-551) | Production state not confirmed by riley316 |
| SA-42 | Glacier Station unloader | DECIDED | D-426, D-480, D-511; P-45 | Passive opening mechanism (D-540) not designed |
| SA-43 | Glacier Station second board | NOT DEFINED | PA-28; BC-310; P5-309 | 8 inputs needed on a 5-input board; tower holds one. Expansion: with this board the chain uses 7 of the 10 Rev H boards approved (BC-310; D-530, order not confirmed by riley316), leaving 3 (computed) for added stations, lifts or hatches; each added board needs a hub port, a J5 adapter, its own 24 V and e-stop contacts (BC-310) |
| SA-44 | Wall lift and pickup (Rev H board 4) | DECIDED | D-426, D-427, D-524; P-46 | Not integrated until fully tested |
| SA-45 | Wall lift hold and hand-clear sensor | NOT DEFINED | P5-303; PQ-304 on Q-193; I-15 | Brake or self-locking stage; S6 fails clear |
| SA-46 | Wellness room hatches 1 and 2 | NOT DEFINED | D-502 (R-wall-hatch); P-47 | Command path, power-loss state, board |
| SA-47 | Loading cut-out relay and its drive (D-506) | NOT DEFINED | D-506; P-48, L-67, L-94, PA-8; BC-306 | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) |
| SA-48 | Unloading siding cut-out | PROPOSED | PQ-301 on Q-193; BC-307 | Plates contact, pickup key switch, ES2 contact in series |
| SA-49 | Can retention on the car | NOT DEFINED | P5-302 | Not designed |
| SA-50 | L22 derailment catch | NOT DEFINED | D-531, D-532; study rule L22 | Required over desks, kitchen island, lounge, pool table; design open |
| SA-51 | Beer train loco 6313 | DECIDED | D-517 (DR9: 3176 not yet) | Train length not recorded (P5-404) |
| SA-97 | Cable route into the wellness room | NOT DEFINED | PA-38; PAQ-8 on Q-184 | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) |

**Pi and its links**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-52 | Raspberry Pi 5 16 GB, M.2 HAT+, 27 W | DECIDED | D-401; P-1 to P-3 | Total 5 A sum with the reused SSD UNVERIFIED |
| SA-53 | USB isolators, four | DECIDED | D-327, D-400 (3), D-503, D-520; P-4 | Not procured; records name the wrong chip (PA-14). Expansion: each BOS unit added on USB needs its own isolator (D-503; D.2.7) |
| SA-54 | Self-powered hub H1, 7 ports or more | PROPOSED | PA-15; L-5 | Model not chosen. Expansion: 9 to 12 USB devices for four Pi ports (PA-15); H1 takes 7 to 10 devices with 7 Rev H boards (U-318), so the port count chosen sets how many stations can be added on USB (D.2.7) |
| SA-55 | USB-to-serial adapters, FTDI or CP2102N | DECIDED | D-545; P-7 | Model not chosen; J5 and BOS-1 wired differently |
| SA-56 | Full-size machine links (H2 or station bus) | NOT DEFINED | PA-16; PAQ-6 on Q-184 | Stations 7.7 to 10.9 m from E1. Expansion: one passive USB segment is about 5 m (U-18); the station bus (PAQ-6 (c)) has room for more stations and BOS units on one cable (D.2.7) |
| SA-57 | BOS-1 by CAN or Cat cable | NOT DEFINED | D-501 (3); PQ-114 (after Phase 5) | Station bus not chosen. Expansion: the layout study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761) |
| SA-58 | Network: Wi-Fi client, no SSH, firewall | DECIDED | D-544; D-553 (3), (4) | Firewall rules to be written; no remote viewing (D-553 (3)); no service on the Pi accepts network connections (D-553 (4), Ron's reading, to confirm) |
| SA-59 | Keyboard wired, Bluetooth off | PROPOSED | PQ-118 on Q-162 (D-544) | Owner choice after this report |
| SA-60 | Link spec per machine and BOS-1 | NOT DEFINED | D-545 (2) requires them | None written |
| SA-61 | Camera stream from the train | NOT DEFINED | P5-111 | Implies a radio link; no decision covers it |

**Enclosures**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-62 | Control enclosure contents | PROPOSED | Step 4 proposal (system-review.md:3236); FSL section 10 | Not put to the owner; layout inside the box not drawn. Expansion: at full build-out it holds three CSB1 with supplies, terminal blocks TB-1 to TB-5, possibly 7 to 9 node supplies and a UPS; heat, ventilation and front access are open (system-review.md:3236); spare space for added boosters, supplies and isolators is not sized (C.3.3; E.1.5, UNVERIFIED) |
| SA-63 | Enclosure position E1, E2 or E3 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report. Expansion: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7) |
| SA-64 | KITT LINK screen position T1 to T4 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-65 | Enclosure heat and ventilation | NOT DEFINED | FSL:393-394; FS:663-664 | Not designed |
| SA-66 | Test oval track boxes | DECIDED | D-456 | One box beside each turnout |

**Power supplies**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-67 | Rev H 24 V supplies, one per board | NOT DEFINED | P-37; D-426, D-427 | Rating follows the motor current, not chosen |
| SA-68 | BOS-1 5 V supply | NOT DEFINED | P-41 | Model not recorded |
| SA-69 | GFCI devices and arrangement | PROPOSED | D-451; L7; Q-129 | Count and type open (owner flexible on the count, D-522). Expansion: 7 to 9 GST supplies alone may leak about 2.6 to 3.4 mA against a Class A trip of about 4 to 6 mA (P5-415, UNVERIFIED); the leakage register sets when a further device is needed (C.3.5) |
| SA-70 | Switched power bar | NOT DEFINED | P-52 | Not chosen |
| SA-71 | Receptacles at enclosure and stations | NOT DEFINED | P5-415, P5-419; D-542 | From the panel schedule and the electrician. Expansion: the study advises a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); D-542 keeps receptacle changes out of the fit-out for now |
| SA-72 | UPS for the Pi (optional) | NOT DEFINED | FSL:353-354 | Not chosen |
| SA-98 | Fridge 120 V relay box | NOT DEFINED | P-44; PA-37; Q-129 | Not chosen; GFCI and outlet open |

**E-stops and stops**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-73 | Station e-stops ES1 to ES5 (ES6, ES7) | DECIDED | D-509, D-518; study 6.6 | Heads and contacts not chosen. Expansion: the loop is about 30 m in phase 1 and about 56 m at full build-out (system-review.md:3215; L-93); a longer route needs more route e-stops within reach (L5; B.9) |
| SA-74 | Master e-stop | DECIDED | D-509 | Drops track and station power |
| SA-75 | Master stop latch method | NOT DEFINED | PA-1; PAQ-1 on Q-181 | Does not latch as drawn. Expansion: one DC contact per CSB1 J201 lead, two in phase 1 and three at full build-out (P5-414); a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| SA-76 | E-stop loop and station relays | PROPOSED | PA-30; L-93 | One relay per station, contacts into J2 and J6. Expansion: the loop is about 30 m in phase 1 and about 56 m of cable (112 m of conductor) at full build-out (system-review.md:3215; L-93); each added station adds a relay and its loop contacts (PA-30) |
| SA-77 | Master stop and the 12 V node supplies | PROPOSED | PQ-404 on Q-194 | Nodes stay powered, or drop with the stop. Expansion: under (b) the master needs one more contact per added supply; under (a) growth adds nothing to the master (C.3.6) |
| SA-78 | Latching track power stop | NOT DEFINED | D-441; PA-1, P5-2 | Decided; design open |
| SA-79 | Pi-alive expiry in EX-RAIL | DECIDED | D-441 | Not built |
| SA-80 | Passive safe state rule | DECIDED | D-540 | Proven with power removed before any motor run |
| SA-81 | Brake, spring or counterweight per machine | NOT DEFINED | D-540; PA-4 | Only riley316's plate study exists |
| SA-82 | Welded-contact detection on relays | NOT DEFINED | BC-306, BC-307; U-308 | Force-guided relay or read-back; UNVERIFIED |

**Software (state on main 01e24ed)**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-83 | KITT LINK viewer and front desk | DECIDED | system-review.md:3646; U-12 | Nine Phase 2 safety fixes not on main (P5-503). On main the System page's track:main text shows a stale current as current, and link_system.py:350, :397 read a negative age as OK (review/pr93-245-review-2026-12-22.md:53; follow-up item, handoff/ron.md:128). Expansion: it knows two links today (system-review.md:3638); B.9 (PQ-503) asks for a link registry read from data, so added stations and BOS units need a data change, not a code change |
| SA-84 | Cirkitt design and check tool | DECIDED | D-537; system-review.md:3759 | Reads the pre-fault model; D-527 checks not built (P5-511); Cirkitt SAFETY PRs #242 (S58), #244 (S59), #250 (S61) open, each ready for the owner's approval at its head (388ef24, 08a9ec9, 0425bd6; handoff/ron.md:127; still open on GitHub at 22:13 UTC); #93 (LIVE panel) approved at 0a186a8 (D-573) and merged at 22:09:18 UTC (GitHub) (A.4.4) |
| SA-85 | EX-RAIL leg routes and booster script | NOT DEFINED | BDR:144-151; P5-110 | Not written |
| SA-86 | Dispatcher (dry run only) | DECIDED | docs/dispatch-design.md:3 | Not armed |
| SA-87 | Run service | PROPOSED | BDR:150 (#196, D-455) | Designed in BDR; not built |
| SA-88 | Pi owners for station and BOS-1 links | NOT DEFINED | P5-102; D-545 | None exist |
| SA-89 | Turnout node firmware | NOT DEFINED | item J; D-395, D-409 | None on main. Expansion: the node id check uses four straps on A8 to A11 (J-6); if binary-coded they give 16 ids, fewer than 17 to 22 nodes (computed; encoding not stated, UNVERIFIED), so the link spec should reserve strap pins for the full count plus growth (D.2.5) |
| SA-90 | Elevator (Rev G) and BOS-1 firmware (PR #189) | PROPOSED | PR #189 head 681375a | Open PR at 681375a; the elevator firmware is written for Rev G and no Rev H firmware exists; it homes at power-up (PA-5) and can be built with the local STOP ignored (P5-304) |
| SA-91 | Fridge, unloader, wall lift firmware | NOT DEFINED | P5-42 | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe |
| SA-92 | Occupancy engine as its own service | PROPOSED | P5-107, P5-509 | Runs inside the viewer today |
| SA-99 | Web ordering app | NOT DEFINED | D-501 (1) (later) | Not designed; must meet D-553 (4): no service on the Pi accepts network connections |
| SA-100 | Supervised lap and drive (port owners) | DECIDED | D-317, D-323, D-302, D-481 | Code on main; no lap or drive until the B5 and B6 shorts are fixed and the lap gates are met |
| SA-101 | Hut 0 Mega firmware (kitt_mega) | DECIDED | D-248, D-429 | Code on main; flashing needs the owner's yes and a saved backup (D-248) |
| SA-102 | Programming track reader (prog_reader) | DECIDED | D-432, D-472 | Code on main; leaves the port alone while a supervised drive runs (D-472) |

#### A.4.4 Software at a glance

The software runs in three places. The table gives, for each, the code on main and its safety role.

| Where it runs | What | Code on main 01e24ed | Safety role |
|---|---|---|---|
| Command station CSB1 (ESP32) | DCC-EX CommandStation firmware with KITT's EX-RAIL sketch: legs, routes, turnout commands, stop beams, timeouts, latch expiry, Pi-alive expiry | kitt/ex-csb1/myAutomation.ino, myConfig.h; candidate oval sketch kitt/layouts/oval-4x8/myAutomation.ino | The only authority for motion (D-001). Leg routes, the booster script and the D-441 expiry are not written (BDR:144-151; P5-110) |
| Raspberry Pi | KITT LINK (viewer, orders, users, Cirkitt tab), the port owners (supervised lap and drive, dispatcher, programming reader), the order queue, the occupancy engine, Cirkitt | services/pi_services/ (link_*.py, kitt_*.py, supervised_*.py, dispatcher.py, beer_orders.py, cirkitt_*.py); data in services/data/, never in git (D-005) | Decides when the next step may start; never a stop path (D-509; CLAUDE.md:75). There is no remote access to the Pi (D-544, D-553 (3)); a remote session, if one were opened, is view only (D-497; remote_session.py). One owner per serial port (D-002) |
| Boards | Hut 0 Mega (firmware/arduino/kitt_mega); elevator firmware written for Rev G and BOS-1 firmware (PR #189, open at 681375a), with no Rev H firmware; turnout node firmware (none); old drafts on main for the elevator, the fridge, an RFID reader and the dropped track lift (firmware/elevator_controller, fridge_controller, rfid_reader, lift_controller) | As listed | Each board must reach its own safe state when the Pi falls silent (D-545 (2)). No turnout node firmware exists. The old elevator and fridge drafts on main fail unsafe and the fridge draft names Wi-Fi (P5-42); the old track lift controller fails unsafe (D-435) and the track lift is dropped (D-524) |

KITT LINK on main is a read-only window with a front desk: it shows the CSB1 and hut 0 Mega traffic, the track plan, sensors, occupancy and the HALT latch; it places orders, keeps users, totals and backups, starts and stops the supervised lap and opens the Throttle window; it never opens a serial port (system-review.md:3636). It knows two links, the CSB1 and the hut 0 Mega, and cannot yet show the CAN gateway, the Rev H links, BOS-1, any lined latch, any district state or any e-stop (system-review.md:3638; P5-504, P5-506, P5-507). Nine Phase 2 KITT LINK safety fixes are not on main and must land before the Throttle is armed or any live run starts (P5-503; Q-197 PQ-503).

Cirkitt on main reads the pre-fault single-CSB1 test track and cannot check any part of the decided test oval; its D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (system-review.md:3643; P5-511, P5-512). The open Cirkitt PR stack is managed under D-537. PR #92 (DCC packets on the scope), approved by the owner at d9681d9 (D-565), merged as 01e24ed at 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570) and changes no check verdict on the real files (system-review.md:3643). The Cirkitt SAFETY fixes S58, S59 and S61 are open as #242 (head 388ef24), #244 (08a9ec9) and #250 (0425bd6) on GitHub at 21:14 UTC (14:14 Vancouver, UTC-7); together they add five CANNOT CHECK rows that name missing facts (system-review.md:3643). Ron's review records each as ready at that head (handoff/ron.md:105, :107, :127) and each waits for the owner's approval row at its head (all three still open at those heads on GitHub at 22:13 UTC (15:13 Vancouver, UTC-7)); #250 is ready after round 4, and its approval also approves the threshold ranges asked on Q-192 (D-557; handoff/ron.md:127). PR #93 (Cirkitt Designer LIVE panel, read only) was retargeted to main after the #92 merge (D-570). Ron's re-check at 04cee58 found changes needed (N1, a SAFETY blocker: a stale current shown green on the wires and the track box; N2, SHOULD, SAFETY: a frozen view) (handoff/ron.md:108; review/pr93-245-review-2026-12-22.md:49-50). Round 2 at 0a186a8 fixes both (review/pr93-245-review-2026-12-22.md:59-60; N2's GUI side UNVERIFIED at runtime there), and Ron recorded #93 ready at 0a186a8 at 21:31 UTC (14:31 Vancouver, UTC-7) (commit 8471f6d; Bassam II's commit bb059d9 "#93 ready"; handoff/ron.md:109). The owner approved #93 at 0a186a8 at 22:05 UTC (15:05 Vancouver, UTC-7) and it was queued at 22:07:28 UTC, after #245 (approved at 945fc4f, D-572) (D-573). GitHub, read at 22:13 UTC (15:13 Vancouver, UTC-7), shows both merged at 22:09:18 UTC (15:09 Vancouver, UTC-7): #245 as 2fb7d2f and #93 as c5683a6; the merges are not yet recorded in decisions.md. The order in which the ready PRs go to the owner, in Bassam II's list: #245 945fc4f, #93 0a186a8, #243 5253c24, #242 388ef24, #244 08a9ec9, #250 0425bd6, #248 ce5f6d7, #251 4115f84; #246 52da1c5 and #247 91d4124 ready later (handoff/ron.md:127); the first two are now merged. meta/prs itself was not read for this section (D-379), so the ready states are as the handoff records them and are UNVERIFIED against meta/prs; the heads named were checked on GitHub. Q-192 (SAFETY, open) asks whether #250 refuses or only flags a check setting looser than its recommended range; it is set out in B.5.5.

The repository layout, for orientation: services/ (Pi programs), kitt/ (command station sketch, layouts, locos, routes), firmware/ (board firmware), hardware/ (parts, wiring files, bills of materials, 3D models), docs/ (design and safety documents), tests/, webapp/ and deploy/. Section B explains each part, how they talk and how to run and test them.

#### A.4.5 Every component not yet defined (D-525)

The register items with status NOT DEFINED are listed here in one place, as D-525 asks.

| # | SA | Component | Group | What must be defined | Basis |
|---|---|---|---|---|---|
| 1 | SA-04 | CSB1 DC supplies (floating) | Command and track power | Model, voltage (14 to 16 V advised) and rating not chosen | P-13; P5-19; PA-2 |
| 2 | SA-07 | Booster trip latch and restore | Command and track power | Nothing latches, reports or restores a booster trip | D-441; P5-110; PQ-104 on Q-164 |
| 3 | SA-08 | District presence detectors (CSB1 side) | Command and track power | 6N137 per district required; no 5 V source; not on any BOM | D-440; P-14; P5-32 |
| 4 | SA-09 | PROG changeover switch | Command and track power | Part, DC rating, break-before-make | P5-413; U-417 |
| 5 | SA-19 | Servo supply and keep-alive switch | Turnout nodes and other node boards | 2N7000 cannot switch the servo; no servo regulator chosen | PA-3; J-1, J-5; Q-187 (JQ-2) |
| 6 | SA-20 | Brown-out protection | Turnout nodes and other node boards | Method not chosen | J-2; JQ-3 on Q-187 |
| 7 | SA-32 | Full-size readers and reader nodes | Detection and RFID | Count 5 to 20 in phase 1; board and position | PQ-112 on Q-167 (D-547); JQ-10 |
| 8 | SA-34 | Stop-beam path to a CSB1 input | Detection and RFID | 6 to 8 inputs against about 5 free pins; no isolation | P5-301; BC-301; PQ-305 on Q-193 |
| 9 | SA-35 | Block lights 2 to 4 data at full size | Detection and RFID | Pi cannot send on the CAN chain (D-400 (2)) | P5-420; PQ-408 on Q-195 |
| 10 | SA-36 | Car-present check at the elevator top | Detection and RFID | Input only with the JP3 change or another board | P5-302; BC-304; PQ-303 on Q-193 |
| 11 | SA-38 | BOS-1 board v1 (design approved, D-311) | Stations and machines | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 |
| 12 | SA-43 | Glacier Station second board | Stations and machines | 8 inputs needed on a 5-input board; tower holds one | PA-28; BC-310; P5-309 |
| 13 | SA-45 | Wall lift hold and hand-clear sensor | Stations and machines | Brake or self-locking stage; S6 fails clear | P5-303; PQ-304 on Q-193; I-15 |
| 14 | SA-46 | Wellness room hatches 1 and 2 | Stations and machines | Command path, power-loss state, board | D-502 (R-wall-hatch); P-47 |
| 15 | SA-47 | Loading cut-out relay and its drive (D-506) | Stations and machines | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) | D-506; P-48, L-67, L-94, PA-8; BC-306 |
| 16 | SA-49 | Can retention on the car | Stations and machines | Not designed | P5-302 |
| 17 | SA-50 | L22 derailment catch | Stations and machines | Required over desks, kitchen island, lounge, pool table; design open | D-531, D-532; study rule L22 |
| 18 | SA-56 | Full-size machine links (H2 or station bus) | Pi and its links | Stations 7.7 to 10.9 m from E1 | PA-16; PAQ-6 on Q-184 |
| 19 | SA-57 | BOS-1 by CAN or Cat cable | Pi and its links | Station bus not chosen | D-501 (3); PQ-114 (after Phase 5) |
| 20 | SA-60 | Link spec per machine and BOS-1 | Pi and its links | None written | D-545 (2) requires them |
| 21 | SA-61 | Camera stream from the train | Pi and its links | Implies a radio link; no decision covers it | P5-111 |
| 22 | SA-65 | Enclosure heat and ventilation | Enclosures | Not designed | FSL:393-394; FS:663-664 |
| 23 | SA-67 | Rev H 24 V supplies, one per board | Power supplies | Rating follows the motor current, not chosen | P-37; D-426, D-427 |
| 24 | SA-68 | BOS-1 5 V supply | Power supplies | Model not recorded | P-41 |
| 25 | SA-70 | Switched power bar | Power supplies | Not chosen | P-52 |
| 26 | SA-71 | Receptacles at enclosure and stations | Power supplies | From the panel schedule and the electrician | P5-415, P5-419; D-542 |
| 27 | SA-72 | UPS for the Pi (optional) | Power supplies | Not chosen | FSL:353-354 |
| 28 | SA-75 | Master stop latch method | E-stops and stops | Does not latch as drawn | PA-1; PAQ-1 on Q-181 |
| 29 | SA-78 | Latching track power stop | E-stops and stops | Decided; design open | D-441; PA-1, P5-2 |
| 30 | SA-81 | Brake, spring or counterweight per machine | E-stops and stops | Only riley316's plate study exists | D-540; PA-4 |
| 31 | SA-82 | Welded-contact detection on relays | E-stops and stops | Force-guided relay or read-back; UNVERIFIED | BC-306, BC-307; U-308 |
| 32 | SA-85 | EX-RAIL leg routes and booster script | Software | Not written | BDR:144-151; P5-110 |
| 33 | SA-88 | Pi owners for station and BOS-1 links | Software | None exist | P5-102; D-545 |
| 34 | SA-89 | Turnout node firmware | Software | None on main | item J; D-395, D-409 |
| 35 | SA-91 | Fridge, unloader, wall lift firmware | Software | None for Rev H; the old fridge draft on main names Wi-Fi and fails unsafe | P5-42 |
| 36 | SA-97 | Cable route into the wellness room | Stations and machines | ES5, hatch devices, WR2 feeders and BD20 sense; no route other than the hatch frames (L19) | PA-38; PAQ-8 on Q-184 |
| 37 | SA-98 | Fridge 120 V relay box | Power supplies | Not chosen; GFCI and outlet open | P-44; PA-37; Q-129 |
| 38 | SA-99 | Web ordering app | Software | Not designed; must meet D-553 (4): no service on the Pi accepts network connections | D-501 (1) (later) |

Parts not yet chosen inside items that are DECIDED or PROPOSED (the decision fixes the item; the part is open):

1. USB hub H1 model, 7 ports or more, self-powered (SA-54; PA-15).
2. USB-to-serial adapter model with a serial number (SA-55; D-545).
3. Fridge unit and refrigerant (SA-39; P-44, PA-12, PA-37); the 120 V relay box is SA-98.
4. The siding node that reads the stop beams (SA-33; D-517 DR3 (a)).
5. Point contact microswitch part number and mounting (SA-21; D-567).
6. Real-time clock module per node (SA-25; D-555).
7. E-stop heads and their contacts (SA-73; PA-30, P5-414).
8. Station relays, de-energised for stop (SA-76; PA-30).
9. Node 12 V supplies, count and position (SA-18; Q-187, Q-195 PQ-406).
10. Huts sized for the item J node (SA-26; P5-412), bought after all phases (D-246).
11. The NEMA 17 motors on hand: model, rated current and coil pairing unknown (P-38).
12. The reversing district's equipment, if the bench race fails and a separate auto-reverser board is needed (SA-06; U-404).

**Expansion (D-569).** Where the size of a part not yet chosen sets the growth headroom (hub H1 ports, the number and position of node supplies, the master relay's DC contacts, the enclosure's space and heat allowance), the limit is in the register note of that item (A.4.3) and in A.5.7. Choosing these parts with spare capacity is the expansion-friendly form; none of them is priced in the sources read.

#### A.4.6 Open questions on the components

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. The "Expansion (D-569)" column gives this section's growth check in short; A.5.7 summarises it for the whole full-size design. The first draft's note on PQ-111 and PQ-110 (the card's first advice against the current advice) is kept in the entries named.

| Card | Question | Options (short) | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-162 PQ-118 (SAFETY) | Wired keyboard and mouse at the Pi, Pi Bluetooth off | (a) wired, Bluetooth off (about $20 to $30 CAD); or (b) a wireless set | E.1.6, entry Q-162 (PQ-118) | Yes: Wi-Fi client only, no SSH (D-544); radios off on every layout board, no screen sharing and no network listener on the Pi (D-553 (1), (3), (4)) | No effect on growth beyond D-554; advice unchanged: one keyboard and mouse at the Pi, on the hub whose port budget is PA-15 |
| Q-163 PQ-103, PQ-115 (SAFETY) | Which way for "lined", and how block occupancy reaches EX-RAIL | PQ-103 (A) no route c, (B) adapter on Serial2, (C) adapter over the CSB1's Wi-Fi, (D) LCC or CBUS to a third-party adapter; PQ-115 (a) BD20s on the turnout Megas, (b) also wired to CSB1 inputs, (c) BD20s on hut 0 | PQ-103: D.2.2; PQ-115: D.2.1 (entries in E.1.2 point there) | No | Advice unchanged: PQ-103 (A) uses no CSB1 header pin (D.2.2); PQ-115 (a) grows node by node on CAN, while (b) takes CSB1 inputs from a fixed pool of about ten header pins (UNVERIFIED, U-301) (D.2.1) |
| Q-164 (SAFETY; PQ-111 MAJOR, PQ-123 MINOR) | How districts are fed, proven live, stopped and restored (PQ-104, PQ-111, PQ-116, PQ-117, PQ-123) | Per part | PQ-104: C.3.7; PQ-111: D.2.3; PQ-116: D.2.12; PQ-117 and PQ-123: E.1.1 (entries in E.1.1 point to the tables) | No. PQ-123 (district names) is settled in substance by D-567 (JQ-8 (a): the command station's districts are renamed, for example CS-MAIN, CS-PROG); Ron's reading, to confirm (E.1.1) | Advice unchanged on every part: PQ-104 (C.3.7); PQ-111 supports PAQ-2 (b) on the oval, and at full size the booster scheme and detector inputs set the pin plan (D.2.3); PQ-116 adds nothing per node, one CSB1-side detector per added district (D.2.12); PQ-117 and PQ-123 are EX-RAIL behaviour and names, no new connection per added district (E.1.1; this report's reading) |
| Q-165 (SAFETY; PQ-110 and PQ-121 MAJOR) | IR emitters, readers and lamps on each turnout Mega (PQ-108, PQ-110, PQ-121, KQ-1) | Per part; KQ-1 includes keeping the TBD62083APG or a MAX7219 or MAX7221 | PQ-108, PQ-121, KQ-1: E.1.3, entry Q-165 (PQ-108, PQ-121, KQ-1); PQ-110: D.2.6 (entry in E.1.3 points there) | No | No effect on growth beyond D-554 for PQ-108, PQ-121 and KQ-1 (per node). PQ-110: HSU caps each oval Mega at three readers, so more readers mean more nodes (D.2.6); advice unchanged |
| Q-166 PQ-120 (MAJOR) | Signal heads that lead into another district can show proceed when the district ahead is dead | (a) a second DCC-presence input per node; (b) place district gaps so no head leads across a boundary; (c) no change | E.1.2, entry Q-166 (PQ-120) | Yes: PQ-109 (D-548) and PQ-119 (D-555) decided. The owner asked whether the signal heads are real or physical (D-555). The card's text answers it: the heads are physical model signals beside the track, driven by the turnout node; trains do not obey them, people do (Q-166 card, updated 07:57 UTC (00:57 Vancouver, UTC-7)). The fuller answer in elaborations/Q-166 was not read for this section (UNVERIFIED) | Advice unchanged: (b) constrains gap positions (E.1.2), so each district boundary added for growth must be placed to suit the heads; where it cannot, (a) adds one input and lead per node at that boundary and works with any district plan |
| Q-167 PQ-112 (MAJOR) | Full-layout readers: reader controllers on CAN, or readers on the nearest turnout node | (a) reader nodes on CAN; (b) nearest turnout node | D.2.6 (entry in E.1.3 points there) | Yes: RFID bench lot first (D-547); PQ-114 after Phase 5 | Supports the advice: reader nodes grow at the chain's far end, 6 m of CAN allowance each; 10 to 40 readers at full build-out (D.2.6; system-review.md:3042) |
| Q-180 (SAFETY, urgent) | Rev H J5 and J3 are the same connector part (PA-6) | (a) change J5 if the order can still change; (b) keep the boards and control the leads; (c) as (b) plus the station hub behind one more isolator | E.1.4, entry Q-180 (PAQ-7) | No (D-551) | No effect on growth beyond D-554 under (a) or (b); (c) adds one USB hub tier (E.1.4), against a five-tier limit (U-18, UNVERIFIED) that also bounds added stations on USB. Advice unchanged |
| Q-181 (SAFETY) | How the track power stop latches; as drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1) | (a) latching relay with a DC contact in each CSB1 J201 lead, manual reset, VBUS-open USB lead, KITT firmware build with no retry after overload; (b) as (a) with stock firmware; (c) cut the rail feeds instead | C.3.1 (PAQ-1, system-review.md:1800; entry in E.1.1 points there) | No | Advice unchanged: one DC contact per CSB1, two in phase 1 and three at full build-out; a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| Q-183 (MAJOR; JQ-18 SAFETY) | RailSync source, turnout readers, Mega or Nano, per turnout or per pair | PAQ-2, PAQ-3, PAQ-4; JQ-17, JQ-18 | PAQ-2: D.2.3; PAQ-3: D.2.6; PAQ-4 = JQ-17 and JQ-18: E.1.3, entry Q-183 (PAQ-4) = JQ-17, and JQ-18 | No. D-539 asks this report for the Nano against Mega evaluation (requirements and cost) and for one controller per turnout against one per pair, each with its D-527 check. Item J sets these out as JQ-17 (Mega; Nano R4, about $17 CAD less per node, 21 of 21 pins, libraries UNVERIFIED; classic Nano with reader nodes, about +$379 CAD on the oval) and JQ-18 (one per pair saves about $120 CAD on the oval and $255 to $300 CAD at full size, estimates, but reverses D-387 (SAFETY) and does not fit as drawn) (system-review.md:2534-2550). D-408 stays the working assumption | Advice unchanged: the Mega leaves 15 to 19 pins spare per node and the Nano R4 none; one controller per turnout adds turnouts one box at a time (E.1.3). PAQ-2 and PAQ-3 as Q-164 PQ-111 and Q-165 PQ-110 above |
| Q-184 (MAJOR) | Full-size machine links and the cable route into the wellness room | Links (a) hub H2 and repeater, (b) enclosure in the pool table room (E2), (c) station bus, (d) enclosure in the arrival area (E3); wellness (a) through the hatch frames, (b) a sealed sleeve, (c) no device inside | Links (PAQ-6): D.2.7; wellness (PAQ-8): E.1.4, entry Q-184 (PAQ-6, PAQ-8) | No | Advice unchanged (E.1.4): the station bus (c) has room for more stations and BOS units on one cable; (a) is bounded by hub ports and tiers, and each BOS unit on USB needs its own isolator (D.2.7; D-503). D-569 adds a provision: keep the raceway route along the track for the station bus (study section 8 item 7, study:761); see A.5.7 |
| Q-187 (SAFETY) | Turnout node supply, servo and brown-out (JQ-1 to JQ-3) | Per part | JQ-1: C.3.2; JQ-2 and JQ-3: E.1.3, entry Q-187 (JQ-1, JQ-2, JQ-3) | No | Advice unchanged: on the oval growth favours JQ-1 (b) or (c) over (a), which matches the advice (C.3.2); JQ-2 and JQ-3 are per node and do not affect growth |
| Q-189 (MAJOR) | Readers and the CAN link on the turnout nodes (six parts) | Per part | JQ-14: D.2.4; JQ-15: D.2.5; JQ-11 to JQ-13 and JQ-16: E.1.3, entry Q-189 (JQ-11 to JQ-16) | No | Choice unchanged; D-569 adds a requirement to JQ-15: the node id straps must cover the full node count plus growth (four straps give 16 ids if binary-coded, fewer than 17 to 22 nodes; encoding not stated) (D.2.5). The CAN chain is extended only at its far end (D.2.4; P5-410) |

Q-170 (screen and enclosure positions), Q-190, Q-194 and Q-195 are in A.5.8. Q-193, Q-196 and Q-197 are in A.2.7. Q-192 (SAFETY, Cirkitt check settings, #250) is in B.5.5. The power and communication options are set out with their pros, cons and effects in C.3 (power) and D.2 (communications). Every open card is in the register, E.1, and in the one-line summary, E.2. The cards still open on the dashboard are SAFETY Q-163, Q-164, Q-165, Q-187, Q-192, Q-193, Q-194, Q-196 and MAJOR Q-166, Q-189, Q-195, Q-197 (handoff/ron.md:129); the cards answered "Wait for stakeholder report" (Q-162, Q-167, Q-169, Q-170, Q-173, Q-175, Q-178, Q-180, Q-181, Q-183, Q-184 and, since D-568, Q-190) are shown here as open questions with their partial answers (D-526, D-533).

### A.5 The full-size layout and the build order

#### A.5.1 The route

The study's working drawing is the combined route, revision 2 (review/full-size-layout-study-2026-12-22.md section 6.3b; D-528). The owner has not confirmed the route as a whole (D-531 (3); Q-175, A.3.5); D-554 settled the reversing section, the W2 opening, the 14-turnout maximum and the kitchen and wellness room part first. The route joins the inner loop of candidate C2, the wellness room route and the pool table room stations to an oval drawn like the owner's sketch:

- a north straight running east to the east wall, over the south desk row of the workstation pods between grids 2 and 5, which the owner allows on the straight section with the L22 catch (D-531);
- an east leg about 1.4 ft inside the east wall, with the loading and unloading sidings on its room side in the pool table room;
- a south leg west through a new opening in the kitchen wall W2 (accepted, D-554 (2)) to the arrival leg, and an inner west leg on the kitchen side of W2;
- the arrival leg, the sketch's south straight and a U-turn at the west end;
- the wellness room route, which leaves the north straight, passes through hatch 1 and the wellness room and hatch 2, and joins the east leg. Its junction faces westbound, so the route is a reversing section with an auto-reverser (D-554 (1)).

About 255 ft of main, about 35 ft of passing sidings, and 14 turnouts at maximum build-out: six junctions (T-A, T-W, T-L, T-E, T-S, T-J), two for the loading siding, two for the unloading siding and four for two passing sidings (study 6.3b). Figure: review/full-size-layout-study/fig8-combined.svg. The study's other candidates (S, the sketch shifted off the desks; C1; C2; C3) stay in the study as options for this report, compared in study section 6.4a.

The stations stand in the pool table room: loading (fridge and elevator) on the east leg, and unloading (Glacier Station, the #173 wall lift, the pickup and BOS-1) beside it. With the main about 1.4 ft from the east wall, the stations stand on the room side of their sidings or reach across the main; the station designs (#172, #173) set which (study 6.3b; P5-309).

#### A.5.2 What changes from the test oval

| Item | Test oval | Phase 1 (kitchen and wellness room) | Full build-out |
|---|---|---|---|
| Main track | 4 ft by 8 ft oval | About 121 ft | About 255 ft, plus about 35 ft of passing sidings |
| Turnouts | 4 | 6, or 8 with T-W and T-S laid (Q-190, open) | 14 maximum |
| Reversing sections | None | 1 (wellness route) | 1 |
| Power districts | 3 plus PROG | 3 (PD-1, PD-2, PD-3) | 5 |
| CSB1 boards | 2 | 2 | 3 |
| Blocks and BD20 | 6 | 10 | 20 |
| RFID readers | 12 | 5 to 20 | 10 to 40 |
| CAN nodes in all | 4 | 8 to 11 | 17 to 22 |
| CAN chain, installed | 5 to 7 m | About 28 m | About 64 to 71 m |
| 12 V node load, worst case | About 58.7 W | About 99 to 133 W | About 221 to 247 W |
| E-stops | None required by main CLAUDE.md:56-57; Ron reads D-441 and D-509 as applying on the oval (P5-502), to confirm with the owner; today the only stop independent of the Pi is a hand on the track power cut | ES1 to ES5 and the master | ES1 to ES7 or more and the master |
| GFCI | Not required before first power | Required | Required |
| Pi to machines | Within about 2 m | 7.7 to 10.9 m by route | Same |
| Supervision | One person | Two people, e-stop access, announced live tests | Same |

Source: system-review.md:3051-3074 (step 4, "What changes from the test oval"), with its bases.

#### A.5.3 Phase 1 first

The owner set the kitchen and wellness room part as the first build and 14 turnouts as the maximum (D-554 (3), decisions.md:351). Phase 1 is the inner loop (about 76 ft) and the wellness route (about 46 ft), about 121 ft of main, with the loading and unloading sidings, both stations, both hatches and ES1 to ES5 with the master e-stop. No track passes over desks in phase 1 (study 6.3c). Figure: review/full-size-layout-study/fig9-phase1.svg; phase 1 wiring with the reversing section: review/phase5-steps-3-5/step4-phase1-wiring.svg.

Open question, Q-190 (MAJOR): lay 6 turnouts or 8 in phase 1.

- (a) 6 turnouts: T-L, T-E and the four station siding turnouts. T-W and T-S, where the later main joins the inner loop, are added later by cutting into soldered track. With 6, three phase 1 BD20s have no reading node and a monitor node M-PD1 is needed (system-review.md:3152).
- (b) 8 turnouts: T-W and T-S laid now, held fixed in one position with the frog isolated and dead until each has its own node (D-387), so they cannot be thrown and cannot feed a short. Adds two turnouts now; their nodes can wait.
- Ron's advice: (b), because cutting two turnouts into a laid, soldered loop later is more work and more risk than laying them now. The full entry is E.1.5, entry Q-190.
- **Expansion (D-569).** Supports the advice. Under (b) the two junctions where stages A and B join the inner loop (T-W, T-S) are already in the track, so growth starts from the ends without lifting the soldered loop (E.1.5; questions.md:20). Under (a) three phase 1 BD20s need the monitor node M-PD1 (about $94.66 CAD, system-review.md:3268), and T-W and T-S are cut into the soldered loop when stage A or B starts. Advice unchanged.
- State: Q-190 is an open question in this report under D-533. The owner answered the card "Wait for stakeholder report", confirmed in Ron XVIII's session ("Wait for the report") at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568, decisions.md:365). The owner's earlier dashboard row at 20:14:24 UTC (13:14 Vancouver, UTC-7) chose (b); the owner then typed "actually, wait until the stakeholder report" in Bassam II's session, and the 20:42 confirmation settles it (D-568). D-568 supersedes the 20:14 row, which is shown only as a partial lean to (b). Phase 5 step 4 keeps both cases.

The order of the later stages is not recorded: stage A (north straight west of T-W, T-A, the north passing siding, the U-turn) and stage B (the arrival leg, the W2 opening, T-J, the south straight and the south passing siding). Stage B depends on the W2 opening, settled at the design stage (D-554 (2); system-review.md:3076-3084).

#### A.5.4 Power districts

The test oval's arrangement scales to five power districts, each gapped in both rails, each fed by one unbranched 14 AWG bus with every DCC tap at its far end (D-412; P5-403). This is a first-pass proposal from Phase 5 step 4 (system-review.md:3086-3109). Figure: review/phase5-steps-3-5/step4-districts-and-buses.svg.

| District | CSB1 output | Extent | Phase |
|---|---|---|---|
| PD-1 | Booster 1, output A | Inner loop except the station segment | 1 |
| PD-2 | Command station, output B, in MAIN_AUTO (reverses itself) | Wellness route between gaps G1 and G2, about 34 ft | 1 |
| PD-3 | Booster 1, output B | East leg station segment, both station sidings, the D-506 cut-out | 1 |
| PD-4 | Booster 2, output A | North straight west of T-W, T-A, north passing siding, U-turn | A |
| PD-5 | Booster 2, output B | Arrival leg, south straight, south passing siding, south leg west of T-S | B |
| RailSync | Command station, output A (never auto-reversing) | Feed to every booster inside the enclosure | 1 |

In this plan every turnout block is on a booster output, which departs from D-567 JQ-8 (a) at full size (point 1).

Points from step 4 that bear on the whole plan:

1. Every turnout is on a booster output. Under J-7 no turnout block is powered in a booster district until the booster trip is latched, reported and restored (P5-110), because the DRV8874 retries a frog short every 2 ms. The P5-110 fix is a gate before any turnout block is powered (P5-406). D-567 (JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7)) puts the test oval's turnout blocks on the command station's main district. At full size this can be followed for at most one district (PD-1 or PD-3 on the command station, and only with PAQ-2 (b) at the P5-127 cost); every other turnout stays on a booster output behind the P5-110 gate (system-review.md:3037, :3108). The owner is asked to accept this departure or choose another district plan (A.5.8).
2. A CSB1 output can reverse its own polarity in CommandStation-EX 5.6.6 (MAIN_AUTO), but the whole output inverts, the firmware boots that output as PROG, and the reversal must beat the neighbouring district's 5 ms trip. A bench gate comes before any train enters the wellness route (P5-401, P5-402; Q-194 PQ-401).
3. The reversing section has no turnout node, so nothing proves PD-2 live; a dead PD-2 reads clear with a train standing in a hatch opening. A monitor node at the far end of its unbranched bus is proposed (P5-403; Q-194 PQ-403).
4. The section is about 34 ft (10.4 m) between gaps. No train length is recorded, so whether every train fits is UNVERIFIED (P5-404); the position of gap G1 under the north duct band is UNVERIFIED (U-422).
5. Phase 1 uses all four outputs of two CSB1 boards; full build-out uses all six of three. Growth beyond that (D-501) needs a fourth CSB1 or an 8874 shield (P5-406; Q-195 PQ-402).
6. Cable lengths fit every bus except USB to the stations: CAN about 28 m in phase 1 and 64 to 71 m at full build-out against 168 m or more allowed; district buses 12 to 31 m on 14 AWG; USB to the stations 7.7 to 10.9 m against one 5 m segment (system-review.md:3200-3218; Q-184).

**Expansion (D-569).** The district plan is the step 4 proposal for D-554's 14 turnouts; growth beyond it is checked as follows. Outputs: none spare at full build-out (point 5); each further pair of districts needs one more CSB1 booster with its supply, terminal blocks and one more master relay contact (C.3.1, C.3.4). Each added district is a new unbranched bus with its taps at its own far end (D-412; P5-403); a district with no turnout node needs a monitor node (PQ-403). Bus lengths leave margin: a 41 m single run still passes the coin test (system-review.md:3104). Track current for D-501 growth on the 255 ft route is not estimated, and measured loco draw is still required (system-review.md:3103, UNVERIFIED). The plan keeps every district on a 5 A or smaller output so the BD20 keeps 4 turns (P5-407). Growth does not change the plan; the headroom of the whole design is in A.5.7.

#### A.5.5 Build order

Proposed by Phase 5 step 4 within D-554 (system-review.md:3240-3252):

1. Gates before anything is ordered for the full layout: this report and the owner's answers on it (D-550); joe-braun-FLOW's site material and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish answered before any hanger is drilled (D-546 (1)); the written calculation for hangers, bracing and station frames per study 4.6, reviewed by a second engineer (D-552); the test oval's bench checks and first power-on under D-451 (D-395); Q-190; the P5-110 fix designed; the boot-mode and mode-lock change in the KITT build (P5-401); the RFID bench lot (D-547).
2. Phase 1 structure: hangers and shelves for the inner loop and the wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor, both hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and the station relays (D-509, D-518, PA-30).
4. Phase 1 track: the inner loop with T-W and T-S laid fixed and dead (Ron's advice on Q-190, which is open under D-568; with 6 turnouts they are cut in at stage A or B, and M-PD1 is added in step 5); the PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20s; unpowered meter checks per turnout, then the laid Electrofrogs modified (J-3, J-26; D-567 JQ-7 (a)). The turnout blocks are on booster outputs, a departure from D-567 JQ-8 (a) to be accepted by the owner (A.5.4 point 1). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes and M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; temporary boxes as on the oval (D-456) until huts are allowed (D-246).
6. Phase 1 commissioning, with two people and e-stop access (docs/SAFETY.md:61-62): the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back after a VBUS-open reboot (U-419); coin test per block; bus break test per district; shared booster supply test; the reversal bench gate with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after Q-194 PQ-405; booster 2 added here if stage A comes first (system-review.md:3250).
8. Stage B (PD-5, the W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

The first-pass bill of quantities for phase 1 and full build-out is at system-review.md:3254-3297. Nothing is to be bought from it (D-215, D-246).

**Expansion (D-569).** The build order covers D-554's 14 turnouts; the sources give no stage after stage B (system-review.md:3242-3252), so growth beyond D-554 would follow step 9 as further stages. Three points in the order bear on growth: the enclosure in step 3 is where space, heat and master relay contacts for later boosters and supplies are set (A.5.7); the CAN chain's E1 end is fixed in step 5 and the chain is only ever extended at its far end, the terminator moving to the new last node at each stage (P5-410); and huts and the final shopping list come after all phases (D-246), so their count follows the final layout. The order is unchanged by D-569.

#### A.5.6 What joe-braun-FLOW's site material must settle

joe-braun-FLOW's site material had not arrived when step 4 was written; items that depend on it are marked PENDING SITE there (system-review.md:3027). The site sheet is review/full-size-layout-study/site-visit-sheet.pdf (items M1 to M15 and P1 to P14), with the list in study section 10.

| Must settle | Site items | What waits on it |
|---|---|---|
| Heights: beam and duct band soffits, coffer ceiling, rail at about 2.30 m, hatch 1 under the grid 8 beam (220 mm needed) | M1 to M7, M14; study item 19 | Rail height; hatch 1 fit (PA-35); hut height; gap G1 under or beside the north duct band; the south straight against the south duct band; the #173 check for 2.30 m |
| Structure: beam positions against walls W1 and W2, coffers lined or open, coffer finish (photograph only), north windows and the grid 8 pier | M1 to M3, M8, P6, P11 | Hanger points, so hut, node and feeder positions; the D-552 calculation inputs |
| Sprinkler heads in every bay and under both duct bands; the base-building sprinkler drawing | M15, P4, P5; D-546 | Track, hanger and hut positions (L14); duct band crossings; cable raceway route |
| Walls: demising wall and corridor wall construction, door DE01 | M9, M10, P7, P8 | Station frames; ES1, ES2, ES4 mounting; enclosure option E2 |
| Floor: walkerduct covers in the station area | P12 | Station frame anchors |
| Routes and lengths: overall dimensions, a video along the planned track, the west wall doors and dampers | M11, M12, P1 to P3, P10, P14 | Every length in the bus table and the bill of quantities |
| Exit signs, emergency lights, pendants, existing conduit | M13, P9, P13 | Raceway route; L9 checks at T-J and the arrival leg |

What the site material cannot settle (system-review.md:3313-3317):

1. The receptacles. The new receptacles are on drawing E3.0 only; the KITT circuit's breaker, whether any receptacle is GFCI, and any receptacle at the enclosure come from the panel schedule and the electrician (P5-419).
2. The cable route into the wellness room, which is a design item (PAQ-8, Q-184).
3. The hazardous materials question on the sprayed coffer finish. The site sheet asks for photographs only and says not to touch, scrape or drill it (items M3 and P11). No hanger is drilled into a coffer or beam before it is answered (Q-173 question 10).

#### A.5.7 Flexibility for future expansion (D-569)

D-569 (owner, about 20:43 UTC (13:43 Vancouver, UTC-7), decisions.md:366) asks that the report's proposals and recommendations emphasise flexibility for future expansion of the full-size layout. Ron's reading, to confirm with a dashboard row: every proposal and recommendation, and Ron's advice on each open card, is checked for how easily the full layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)): spare outputs and inputs, bus length and node count headroom, supply margin, enclosure space, routes that extend at the far end, and options that do not lock in a ceiling. Safety rules and D-527 come first: an option that relaxes a safety rule, or whose connections are not shown physically possible, is not advised for the sake of growth.

The first draft recorded that the revision pass over every recommendation was still to be done (handoff/ron.md:107). Draft 2 makes that pass for this section (handoff/ron.md:110): each item has an "Expansion (D-569)" line or column (A.2.7, A.3.3, A.3.5, A.4.3, A.4.5, A.4.6, A.5.3, A.5.4, A.5.5, A.5.8), and Sections B.9, C.3, D.2 and E.1 have their own lines for the items they hold. This chapter is the one place in the report that summarises the headroom of the whole full-size design, and the one list of where D-569 changes the advice.

**Headroom of the full-size design at the 14-turnout build-out**

| Item | At full build-out (D-554) | Headroom beyond D-554 | What keeps growth open, and its cost | Source |
|---|---|---|---|---|
| CSB1 outputs and boosters | All six outputs of three CSB1 used: RailSync and PD-2 on the command station, PD-1, PD-3, PD-4 and PD-5 on two boosters; phase 1 uses all four outputs of two boards | None spare. D-501 growth needs a fourth CSB1 or an 8874 shield | Under PQ-402 (a): a fourth CSB1 with its own floating supply (not chosen) and its own master relay contact, about $164 to $190 CAD per board before tax, duty and shipping (TI:127, :260 in PQ-407, system-review.md:3541-3554; D-384: $380.85 CAD for two). Under (b): 8874 shields give four districts per board, about $57.70 CAD per shield (Q-164 card), with one more supply per shield; header access, jack rating and BOOST on tracks C and D are UNVERIFIED. Under (c): one commercial booster with per-district breakers, but the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407). Every added booster district inherits P5-110 until it is fixed | system-review.md:3102, :3463-3477; P5-406; C.3.4 |
| Command station outputs | A is the RailSync feed (never auto-reversing); B feeds PD-2 in MAIN_AUTO; the programming track needs a changeover | None spare | A second reversing section needs a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED); the PROG changeover switch is not chosen (P5-413) | P5-401; P5-413 |
| Track current | MAX_CURRENT 2250 mA or less per output, both outputs plus logic under the 5 A jack | D-501 growth on the 255 ft route is not estimated; measured draw per loco is still required (UNVERIFIED) | Size districts from measured draw; keep every output at 5 A or less so the BD20 keeps 4 turns (P5-407) | PA-2; system-review.md:3103 |
| CSB1 header inputs | About 5 free without the 8874 shield, none with it, against 6 to 8 wanted on the oval for stop beams and holds; 3.3 V logic, no isolation designed | None for growth. Each added district needs one more CSB1-side detector input under D-440 (D.2.12) | Relay cut-outs (PQ-305 (b)) need no pin; an I2C expander on an isolated input board adds inputs without header pins (U-302, UNVERIFIED) (D.2.8); not priced | BC-301, P5-301; D.2.8; D.3.6 |
| District buses | Five unbranched 14 AWG runs of 12 to 31 m from E1, taps at the far end | Wide coin-test margin: a 41 m single run (0.68 ohm) still passes at 4.5 A; rail resistance UNVERIFIED | Each added district is one more unbranched run from a terminal block, with its taps at its own far end (D-412, P5-403); a district with no turnout node needs a monitor node (PQ-403) | system-review.md:3104, :3208; P5-406 |
| CAN chain | About 64 to 71 m installed for 17 to 22 nodes (about 28 m for 8 to 11 nodes in phase 1) | 168 to 198 m allowed at full build-out (300 m less 6 m per node); each added node uses 6 m of allowance plus its run | Extend only at the far end; the E1 breakout and terminator stay fixed and the far terminator moves to the new last node at each stage (P5-410); bit timing and any count beyond 22 to be confirmed on the bench at the installed length (L-117) | system-review.md:3206; P5-410; E.1.3 |
| Node ids on CAN | Four straps on A8 to A11 checked at boot (J-6) | 16 ids if binary-coded (computed; the encoding is not stated, UNVERIFIED), fewer than 17 to 22 nodes | The JQ-15 link spec reserves strap pins for the full count plus growth; the item J pin map uses 49 of the 68 Mega pins | D.2.5; E.1.3 |
| Turnout, monitor and reader nodes | 14 turnout nodes, 3 to 8 monitor and reader nodes | The Mega leaves 15 to 19 pins spare per node; the Nano R4 none; one controller per turnout adds turnouts one box at a time | Each added turnout node about $237.64 CAD before item J's additions; each monitor or reader node about $94.66 CAD (Mega design) | system-review.md:3267-3268; E.1.3 |
| 12 V node supplies | 7 GST60A12 (8 to 9 with hut fans) for 17 to 22 nodes, about 221 to 247 W worst case; phase 1: 4 supplies (5 with hut fans) for 8 to 11 nodes | Two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m, so each added pair of nodes needs a supply and a zone run | Under PQ-406 (a) each added supply goes in the enclosure (space and heat, SA-65); under (b) it needs a receptacle near the new node group, which D-542 keeps out of the fit-out for now. GST60A12 price not read (system-review.md:2593) | system-review.md:3043, :3186, :3188; P5-409; C.3.3 |
| GFCI leakage | The GST supplies alone may leak about 2.6 to 3.4 mA (UNVERIFIED) | Against a Class A trip of about 4 to 6 mA (UNVERIFIED); each added supply adds leakage | A 120 V leakage register and a further GFCI device when it calls for one (Q-129 (c)); a plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (system-review.md:226) | P5-415; C.3.5 |
| Control enclosure | Pi and its supply, isolators, hub H1, gateway, three CSB1 with supplies, master relay, TB-1 to TB-5, RailSync pairs, PROG changeover, the node supplies under PQ-406 (a), GFCI devices, a UPS if chosen | Not designed: space, heat, ventilation and front access are open (SA-62, SA-65) | Space and a heat allowance for more boosters, supplies and isolators than the build-out's; not sized or priced (UNVERIFIED) | system-review.md:3236; C.3.3; E.1.5 (Q-170) |
| Rev H station boards | 7 of the 10 approved used by the chain (elevator, fridge, unloader 2, wall lift, hatches 2) | 3 boards left (computed), if the order of 10 is placed as approved; the order is not confirmed by riley316 | Each added board needs a hub port, a J5 adapter, its own 24 V supply and e-stop contacts on its station relay | BC-310; D-530 |
| Pi USB and hub H1 | 9 to 12 USB devices on four Pi ports; H1 takes 7 to 10 devices with 7 Rev H boards | Set by the H1 port count, model not chosen | A self-powered hub of 7 ports or more is required (PA-15); one with spare ports keeps growth open; not priced | PA-15; U-318 |
| Machine links and BOS units | Stations 7.7 to 10.9 m from E1, beyond one 5 m USB segment | USB through H2 and repeaters is bounded by hub ports and tiers (five-tier limit, U-18, UNVERIFIED); each BOS unit on USB needs its own isolator (about $51 CAD, D-503) | The station bus (PAQ-6 (c)) takes more stations and BOS units on one cable with one barrier at the Pi (D.2.7); the study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761); not priced | D.2.7; PA-16; D-501 (2), (3) |
| Detection and readers | 20 BD20; 10 to 40 readers | BD20 at 4 turns only on 5 A or smaller outputs; HSU caps each oval Mega at three readers | Reader nodes on CAN at the chain's far end (PQ-112 (a)); districts kept on 5 A outputs | P5-407; D.2.6; system-review.md:3042 |
| Block lights | 20 fixtures, 100 LEDs | Under PQ-408 (a) DCC traffic beyond 20 blocks is not computed (UNVERIFIED) | The accessory address plan reserves addresses for added blocks; no cost | D.2.9; system-review.md:3273 |
| E-stops and the master relay | ES1 to ES7 or more and the master; loop about 56 m of cable; master opens one DC contact per CSB1 (three) | Route e-stops within reach of any point (L5); one contact per added CSB1 | A master relay or contactor with a spare DC pole (C.3.1), not chosen or priced; under PQ-404 (a) node supplies add nothing to the master (C.3.6) | L-93; P5-414; C.3.1; C.3.6 |
| Route, far-end extension and stages | Revision 2: about 255 ft of main, about 35 ft of passing sidings, 14 turnouts, the maximum drawn (D-554 (3)); stage order A and B not recorded | L2 requires room for more trains, track, lifts and BOS stations (D-501 (2), D-522) | Extend at the far ends: the CAN chain from its last node (T-S in phase 1; T-A if stage B is built first, T-J if stage A is built first, system-review.md:3207), district buses as new runs; booster 2 added at stage A if it comes first (system-review.md:3250); a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); the north passing siding under PQ-405, below | D-554; study 6.3b; P5-410 |
| Huts | One per turnout controller, bought after all phases | Count follows the final layout; the PR #122 hut is not sized for the D-408 node (fit UNVERIFIED) | Size the hut from the node drawing (P5-412); buy after all phases (D-246) | D-246, D-250; P5-412 |
| KITT LINK | Knows two links today (the CSB1 and the hut 0 Mega) | A fixed list in code would need a code change per added station | A link registry read from data, so added Rev H stations and BOS units need a data change (B.9, PQ-503); cost not estimated | system-review.md:3638; B.9 |

**Where D-569 changes the advice**

1. **Q-194 PQ-405, the north passing siding's turnouts over the desks (SAFETY).** D-569 names this case. Ron's first-draft advice was (b), delete the siding (12 turnouts, two fewer nodes), unless a scale drawing shows (a) fits; (b) removes a passing place, which limits running more than one train (E.1.5). The options that keep it: (a) move both turnouts to open floor, at the cost of redrawing the U-turn and the PD-4 block plan, with the U-turn moving over or against pod 1 (geometry UNVERIFIED, U-425); or (c) keep them over the desks and amend L11, at the cost of maintenance at height over furniture with the desks cleared and a platform ladder, logged, and a conflict between node access and the L22 catch. Both keep the two turnouts and two nodes of D-554's 14 (about $475 CAD for the two nodes at about $237.64 CAD each before item J's additions, computed from system-review.md:3267; turnout price and the cost of the redraw not estimated) (system-review.md:3510-3524). Revised advice under D-569 (Ron's reading, to confirm with the D-569 dashboard row): the order changes. The rule for choosing between (a) and (b) is the same as before; what changes is that the U-425 scale drawing is made before the owner answers PQ-405, and (a), which keeps the passing place, is the preferred outcome if it fits; (b) only if it does not. (c) is not advised for growth, because it relaxes L11, a safety rule, and safety comes before D-569. Under D-527, (a) is not put as workable until the drawing shows it fits. The full entry is E.1.5, entry Q-194 (PQ-405).
2. **Q-195 PQ-402, the booster scheme (MAJOR).** The recommended option is unchanged: (a) CSB1 boosters, with the P5-110 fix as a gate, because (a) is the growth path whose D-527 status is possible with stated changes; (b) is cheaper per district only if its UNVERIFIED points pass a bench check, and (c) fails the 4-turn BD20 rule (C.3.4). D-569 adds a provision for growth: the master relay with a spare DC pole and an enclosure with space and a supply position for a fourth CSB1. Cost: a fourth CSB1 about $164 to $190 CAD before tax, duty and shipping (PQ-407; D-384); the relay, the supply and the enclosure space are not chosen or priced (C.3.1, C.3.4).
3. **Q-195 PQ-406, where the node supplies sit (MAJOR).** The recommended option is unchanged: (a) for phase 1, (b) revisited for PD-4 and PD-5 once receptacles can change (C.3.3). D-569 adds a provision: the enclosure is designed with space and a heat allowance for more supplies than the seven of the build-out (C.3.3), and the study's K receptacle near the west end of the open band for Phase II (study:756) keeps (b) open for the far end; D-542 keeps receptacle changes out of the fit-out for now. Cost not estimated: the GST60A12 price was not read (system-review.md:2593) and the enclosure is not designed.
4. **Q-184 PAQ-6, full-size machine links (MAJOR).** The recommended option is unchanged: decide the enclosure first, links (a) for the first runs and (c) as the long-term path (D.2.7, E.1.4). D-569 adds a provision: keep the raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761), so that (c) can take added stations and BOS units. Cost not estimated.
5. **Q-189 JQ-15, the CAN turnout link spec (MAJOR).** The choice (a) is unchanged; D-569 adds a requirement: the node id straps cover the full node count plus growth (D.2.5). No added part; pins come from the Mega's spare pins.
6. **Q-195 PQ-408, block light data (MAJOR).** The choice (a) is unchanged; D-569 adds a requirement: the accessory address plan reserves addresses for added blocks (D.2.9). No cost.
7. **The JQ-8 departure at full size (no card yet, A.5.8).** No advice was given and none is given here. D-569 result: growth favours (a) or (c) over (b). Under (b) command station output A feeds both RailSync and PD-1 (or PD-3), so a short in that district drops every booster district after 100 ms (P5-127; system-review.md:3106); in this report's reading, the number of districts so dropped rises with each booster added.

Every other proposal and piece of advice in this section was checked and is unchanged by D-569; the reason is in its own line.

#### A.5.8 Open questions on the full-size layout

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. The "Expansion (D-569)" column gives this section's growth check in short; A.5.7 summarises it for the whole full-size design.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-190 (MAJOR) | Phase 1: 6 turnouts or 8 | (a) 6; (b) 8 with T-W and T-S fixed and dead | E.1.5, entry Q-190 (narrative in A.5.3) | Answered "Wait for stakeholder report" (D-568), so an open question here (D-533). The owner's earlier row for (b) at 20:14 UTC (13:14 Vancouver, UTC-7) is superseded and shown only as a partial lean to (b) | Supports the advice: under (b) the junctions to stages A and B are already in the track (A.5.3) |
| Q-194 PQ-401 (SAFETY) | How the wellness route reverses | (a) command station output B in MAIN_AUTO, bench-gated; (b) a booster output in BOOST_AUTO; (c) a separate auto-reverser board | E.1.1, entry Q-194 (PQ-401) | No | Advice unchanged: (a) uses both command station outputs, so a second reversing section would need a booster output or a separate board (E.1.1, UNVERIFIED); (b) leaves PD-2 trips invisible to EX-RAIL and booster trips are not yet latched (P5-110), so safety keeps (a) first |
| Q-194 PQ-403 (SAFETY) | Proving the wellness district live | (a) monitor node on CAN at the far end of one unbranched bus; (b) a detector at the command station; (c) both | E.1.1, entry Q-194 (PQ-403) | No | Advice unchanged: each added district without a turnout node needs its own monitor node, one more CAN node, about 5.2 W and about $94.66 CAD (E.1.1; system-review.md:3268); (b) uses CSB1 header pins, none free with the 8874 shield (PA-25) |
| Q-194 PQ-404 (SAFETY) | Does the master e-stop also drop the 12 V node supplies | (a) nodes stay powered; (b) nodes off too | C.3.6 (entry in E.1.1 points there) | No | Advice unchanged: under (a) growth adds nothing to the master; under (b) one more contact per added supply (C.3.6) |
| Q-194 PQ-405 (SAFETY) | The north passing siding's turnouts over the desks (L11) | (a) move them to open floor (geometry UNVERIFIED); (b) delete the siding; (c) keep them and amend L11 | E.1.5, entry Q-194 (PQ-405) | No | D-569 changes the order of the advice: the scale drawing (U-425) first, then (a) if it fits, (b) if not; (c) not advised because it relaxes L11. Costs and reasons: A.5.7, item 1 |
| Q-195 PQ-402 (MAJOR) | Boosters at full size | (a) CSB1 boards, one per two districts; (b) 8874 shields on booster CSB1s; (c) a commercial booster above 5 A | C.3.4 (entry in E.1.1 points there) | No | Option unchanged; D-569 adds a spare master relay pole and enclosure space for a fourth CSB1, about $164 to $190 CAD per board (A.5.7, item 2) |
| Q-195 PQ-406 (MAJOR) | Where the 12 V node supplies sit | (a) central at the enclosure with 14 AWG zone runs; (b) at receptacles near node groups | C.3.3 (entry in E.1.1 points there) | No | Option unchanged; D-569 adds enclosure space and heat allowance for more than seven supplies, and the study's west-end receptacle for Phase II (A.5.7, item 3); cost not estimated |
| Q-195 PQ-407 (MINOR part of the MAJOR card Q-195) | The test oval's boards when phase 1 is built | (a) keep the oval as the bench and buy new boards; (b) move the oval's boards after its tests pass | E.1.1, entry Q-195 (PQ-407) | No | No effect on growth beyond D-554; advice unchanged: under (a) the oval stays the bench where firmware changes and bench gates are tried first (system-review.md:3541-3554), which also serves later boosters and districts; its cost is new boards for phase 1 (CSB1 about $164.00 to $173.11 CAD each; nodes about $237.64 CAD each) |
| Q-195 PQ-408 (MAJOR) | Block lights 2 to 4 at full size | (a) DCC accessory commands decoded by each node; (b) light controllers on USB; (c) the Pi transmits on CAN for lights only; (d) lights 1 and 5 only | D.2.9 (entry in E.1.2 points there) | No | Option unchanged; D-569 adds a reserved accessory address range for added blocks; DCC traffic beyond 20 blocks UNVERIFIED (D.2.9; A.5.7, item 6) |
| Q-170 (MAJOR) | KITT LINK screen and control enclosure positions | Screen T1 to T4; enclosure E1 to E3 (study 6.7) | E.1.5, entry Q-170 | Yes: two more locations each and the effects were asked for (D-543); they are in study 6.7 | Advice unchanged: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7). Enclosure space for growth is not sized (UNVERIFIED, E.1.5) |
| Q-184 (MAJOR) | Full-size machine links; cable route into the wellness room | See A.4.6 | D.2.7 (links) and E.1.4, entry Q-184 (wellness); short form in A.4.6 | No | See A.4.6 and A.5.7, item 4 |
| No card yet (raised by this report) | D-567 JQ-8 (a) puts turnout blocks on the command station's main district; the full-size plan can follow it for at most one district | (a) accept the departure: turnouts on booster outputs behind the P5-110 gate; (b) move PD-1 or PD-3 to the command station with PAQ-2 (b), at the P5-127 cost, the rest on boosters; (c) another district plan | None given yet; this table is the only place the item is set out | No | Growth favours (a) or (c) over (b): under (b) a short in the district on output A drops every booster district (P5-127), more of them as boosters are added (A.5.7, item 7) |

Q-169, Q-173 and Q-175 (route scope, building questions, the combined route) are in A.3.5.

