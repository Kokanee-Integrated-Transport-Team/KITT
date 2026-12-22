## A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan

Section A of the first draft of the D-525 stakeholder report (decisions.md:322), 2026-12-22, corrected after an independent check. Under D-550 (decisions.md:347) the owner answers the open question cards and the answers go into the final draft; this draft shows every open card as an open question, with its options, Ron's advice and any part already answered (D-533, decisions.md:330). Paper only: nothing described here is bought for the full layout, built, wired, flashed or powered (D-215 as amended by D-451, decisions.md:85, :248).

Sources, read on 2026-12-22: the coordination branch at d695e1c (decisions.md, questions.md, system-review.md, review/, handoff/); main at 01e24ed, which includes PR #92 (Cirkitt: DCC packets on the scope), merged 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570, decisions.md:367); the dashboard export of the 189 question cards and the owner's answer rows; GitHub pull request states read at 21:14 UTC (14:14 Vancouver, UTC-7). The software statements were read at 8f52c19 and checked against 01e24ed: the #92 merge adds DCC packet decoding to Cirkitt's scope and changes no check verdict on the real files (system-review.md:3643). Times are UTC with Vancouver for reference. Money is in CAD. Anything not checked against its source is marked UNVERIFIED. Ids used: D- (owner decision), Q- (question card), PQ-, PAQ-, JQ- (questions inside a card), P5- (Phase 5 finding), PA- (physical audit finding), P- (audited part), L- (audited link in the physical audit; L1 to L22 without a hyphen are layout rules), J- (item J finding), BC- (beer chain physical check), U- (unverified item), I- (interlock), H- and F- (pinch and fall hazards). SA- numbers are this section's component register (A.4.3).

### Terms used in this section

| Term | Meaning |
|---|---|
| DCC | Digital Command Control. The rails supply a square-wave power signal that also encodes commands; each locomotive's decoder obeys only commands addressed to it. DCC is one-way: a command sent is not a command confirmed |
| EX-CSB1 (CSB1) | The DCC-EX command station board. KITT uses two: the command station, which runs the layout's program, and a booster, which repeats the command station's signal on more track |
| EX-RAIL | The automation language that runs inside the command station. KITT's train moves are short EX-RAIL routines ("legs") |
| RailSync | The wire pair that takes the command station's DCC signal to a booster's input |
| District | A length of track fed by one CSB1 output. A short trips that output; where two districts share one booster supply, whether the other stays up is UNVERIFIED (U-420) |
| Block | A length of track with its own occupancy detector. "Unknown" counts as occupied (D-001) |
| BD20 | NCE BD20, a current-sensing block detector: it reports a block occupied when current flows to a locomotive or lit car in it |
| Turnout, frog | A turnout is a track switch. The frog is the crossing piece where two rails meet; on Peco Electrofrog turnouts it is metal and must be switched to the correct polarity |
| Turnout node | The small controller beside each turnout (an Arduino Mega 2560 on the test oval, D-408) that drives the turnout's servo, reads its position contacts and foul sensors, switches its frog and lamps, and reports on CAN |
| CAN | Controller Area Network, a two-wire data bus made for electrically noisy places. KITT's turnout nodes talk on one CAN chain over Cat5e cable |
| Raspberry Pi (Pi) | The Linux computer that runs KITT LINK, takes orders and decides when the next delivery step may start. It is not a safety device (D-001) |
| USB isolator | A small board that passes USB data across an electrical barrier, so a fault on the layout side cannot reach the Pi (D-327) |
| Rev H, J5 | riley316's station control board (PR #160), one per machine; Glacier Station needs two (PA-28) and each hatch one (PA-34). J5 is its isolated serial connector to the Pi, reached through a USB-to-serial adapter |
| BOS-1 | The order station: an ESP32-S3 board with a 13.56 MHz card reader and an LED ring (PR #189) |
| KITT LINK | The program on the Pi that shows the layout's state, takes orders and starts supervised tests. It never opens a serial port itself and is not a safety device (main CLAUDE.md:22-26, :75) |
| Cirkitt | The design and check tool for KITT's wiring and track, part of the KITT code on the Pi |
| E-stop | Emergency stop button. Every KITT e-stop is hardwired; none runs through the Pi (D-509) |
| Cut-out | A relay in a track feed that makes a section of track dead unless a stated condition holds (D-506) |
| Siding, leg | A siding is a side track off the main line. A leg is one short move of the train from one stopping place to the next |
| Test oval, full layout | The 4 ft by 8 ft table layout that exists now (not run since 2026-12-15, D-215); the layout planned for the new office |

### A.1 What KITT is and why

#### A.1.1 Purpose

KITT is a DCC model railway that delivers a can of Kokanee from a cooled compartment to a person in an open office, on a Raspberry Pi 5 with real hardware attached (main CLAUDE.md:8-9; main README.md:6). The owner's work list asks the full-size layout to demonstrate the technology and the safety features and to mimic real railway operation under Canadian operating practice (handoff/owner-work-list-2026-12-20.md:46). The layout must allow future growth in delivery trains, track, lifts and BOS order stations (D-501 (2), decisions.md:298), and this report's proposals are to favour that flexibility (D-569, decisions.md:366).

The design rests on one division of authority, stated once here and used throughout:

1. The command station CSB1 is the only authority for track power and train motion (D-001, decisions.md:23; D-228, decisions.md:96).
2. The Pi decides whether the next step may start, and only after a sensor or a person has confirmed the step before. A train is never kept apart from another train or a machine by timing alone (D-222, decisions.md:92).
3. Every stop that protects a person works without the Pi (D-509, decisions.md:306).
4. A design counts only if every power and data connection it needs is physically possible with the hardware as designed, across the whole system (D-527, decisions.md:324).

#### A.1.2 Two layouts

| | Test oval | Full-size layout |
|---|---|---|
| Where | A 4 ft by 8 ft plywood table (main kitt/layouts/oval-4x8/README.md:1-5) | The new office suite, around the kitchen, lounge, pool table room and wellness room (review/full-size-layout-study-2026-12-22.md section 1) |
| Track | Oval with a bypass pair on each straight, 22 in radius (oval README.md:30) | Combined route revision 2, the study's working drawing; the route is not confirmed (Q-175, D-531 (3)): about 255 ft of main and about 35 ft of passing sidings at full build-out; phase 1 about 121 ft (study 6.3b, 6.3c; D-528, D-554) |
| Turnouts | 4 (T1 to T4, D-405) | 14 at maximum build-out; 6 or 8 in phase 1 (D-554; Q-190 open, D-568) |
| Blocks | 6 (oval README) | 10 in phase 1, about 20 at full build-out (system-review.md:3123) |
| Command stations | One command station and one booster CSB1: three districts plus a programming track (D-440, decisions.md:237) | Two CSB1 in phase 1, three at full build-out (proposal, P5-406) |
| Rail height | Table top | About 2.30 m above the floor (D-523, decisions.md:320) |
| Supervision of live tests | One person; main CLAUDE.md:56-57 requires no e-stop on the oval. Ron reads D-441 and D-509 as applying on the oval too (P5-502), to confirm with the owner (system-review.md:4062). Today the only stop independent of the Pi is a hand on the track power cut (docs/supervised-drive.md:230; system-review.md:3637) | Two people and e-stop access for every live run (main CLAUDE.md:56-57; docs/SAFETY.md:61-62) |
| State | Exists; no live drive or lap until the B5 and B6 shorts are fixed and the lap gates are met (D-302, D-323, D-481) | Paper only; the floor plan given is preliminary (D-519); site measurements by joe-braun-FLOW not yet received (system-review.md:3027) |

Figure references: the oval's plan is main kitt/layouts/oval-4x8/track-plan.svg; the full layout is review/full-size-layout-study/fig8-combined.svg (full build-out) and fig9-phase1.svg (phase 1).

#### A.1.3 The 2026-12-15 electrical incident and the power ban

On 2026-12-15, while the track was vacuumed with a mains-powered vacuum, a metal part of the wand or brush head touched the rail; there was a spark at the feeder connection to the CSB1 and burn damage on the board (D-206, decisions.md:76; D-319). The Pi and the command station were lost (main CLAUDE.md:12). Since then the power ban stands (D-215, decisions.md:85). Power returns when the USB isolators (CSB1 to Pi, Pi to Mega) are procured (D-451, decisions.md:248). Ron's reading of "procured", bought and fitted in line with each supply's 0 V confirmed floating, was confirmed by the owner's Q-141 row at 00:46:42 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7) (D-451 evidence). The H6 checks of anything from the fault still apply before it is powered again, and each power-on needs a yes from the owner or the person at the hardware (D-451 (2), (3); D-215). GFCI protection is required for the full layout, not before the test oval's first power-on (D-451). The isolators protect the Pi and the boards, not people (Ron's note on D-451, citing P5-24). On the test oval, with no GFCI, the feeders are unplugged at the CSB1 before cleaning (D-327 (3)) and before any mains tool such as a soldering iron, rotary tool or heat gun touches the track (D-436, decisions.md:233); Ron's note on D-451 names this as the protection against a repeat of the D-206 fault. The incident, its causes and the proposed mitigations are treated in full in the incident section of this report.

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

These are the eleven Phase 5 step 3 conclusions (system-review.md:2643-2653). Items 1 to 10 are gaps or exposures; item 11 is the property that holds as designed. Each gap is treated with its options in the safety section of this report.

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

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-193 PQ-301 (SAFETY) | Unloading siding cut-out | (a) relay with plates-open, pickup key switch and ES2 contacts in series; (b) plates contact only; (c) no cut-out | (a) | No |
| Q-193 PQ-303 (SAFETY) | Can-fall protection at the transfer points | (a) catch and a hardwired car or cart check; (b) catch only; (c) Pi checks only | (a) | No |
| Q-193 PQ-304 (SAFETY) | Wall lift pinch at the pickup | (a) D-482 detect and release with a hold that cannot trap a hand; (b) guard and hand-clear sensor only | (a) | No |
| Q-193 PQ-305 (SAFETY) | How station holds and stop beams reach the CSB1 | (a) one isolated input board at the CSB1; (b) relay cut-outs where possible plus (a) for the beams; (c) through the Pi | (b) | No |
| Q-196 PQ-502 (SAFETY) | Who watches the train on a full-size run | (a) operator at KITT LINK and an escort with the train; (b) one person walking with the train; (c) operator with wired cameras plus the second person | (a) | No |
| Q-197 PQ-306 (MAJOR) | Where unloading is confirmed at full size | (a) Pi keyboard within sight of the pickup; (b) BOS-1 card tap; (c) wired CONFIRM button | (c) if an input is free, otherwise wait with Q-170 | No |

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

#### A.3.4 Key design figures

| Figure | Value | Basis |
|---|---|---|
| Rail height, full layout | About 2.30 m | D-523 |
| Pickup height | About 1.06 m | #173 body step 6 (DBOD section 1) |
| Minimum radius | 22 in (559 mm) | D-541 (1) |
| Turnouts | Peco SL-E88 and SL-E89 Electrofrog, code 100, soldered joints with joiners | D-541 (4), (5) |
| Main length, full build-out | About 255 ft, plus about 35 ft of passing sidings | Study 6.3b |
| Main length, phase 1 | About 121 ft | Study 6.3c |
| Turnouts, full build-out and phase 1 | 14; 6 or 8 | D-554; Q-190 open (D-568) |
| Cans per trip | One | D-517 DR4 |
| Beer train | Loco 6313 only; 3176 not yet | D-517 DR9 |
| CSB1 output limit | MAX_CURRENT 2250 mA or less per output, so both outputs plus logic stay under the 5 A barrel jack | PA-2 |
| Can mass | About 0.37 to 0.39 kg | docs/fridge-research.md:74 (system-review.md:2790) |

#### A.3.5 Open questions on the basis of design

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-169 (SAFETY) | Does L1 cover the chair zone of the window desk row and the private offices; is the wellness room on every lap or on routed runs only | L1: desks and their chairs both count, or desks only. Wellness room on every lap (C1), or on routed runs only when free (C2) | Desks and chairs both count (the study's advice); routed runs only for the wellness room (Ron) | Yes: track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532) |
| Q-175 (SAFETY) | Confirm the combined route as a whole and its turnout count | Confirm the combined route; confirm 12 turnouts (the card's count, amending D-396) | Confirm all, with the L22 catch over desks | Yes: the oval may run over desks on its straight, and the L22 catch is required over desks (D-531). The route as a whole and the count wait (D-531 (3)); D-554 has since set 14 as the maximum on revision 2 |
| Q-173 question 10 (SAFETY) | Is there a hazardous materials survey covering the coffer finish, needed before any anchor into the coffer slab | Survey exists (say where); no survey: arrange one before any anchor | No anchor of any kind until answered; the survey before any drilling | Yes: no structural engineer for this scope (question 11, D-546; sizing per study 4.6 with a written calculation reviewed by a second engineer, D-552); question 13 disregarded; question 15 not rated; the base-building sprinkler layout to be obtained through joe-braun-FLOW's site material (D-546) |
| Q-178 parts 6 and 7 (MAJOR) | Which board reads each BD20; the frog relay rating | 6: the nearest turnout controller, or the hut 0 Mega. 7: a frog relay rated for the district short, or keep the G5V-1 (1 A) | 6: the nearest turnout controller. 7: a frog relay rated for the district short (item J proposes the G2R-1-E, J-38, JQ-6 (a)); the G5V-1 (1 A) welds or burns on a 5 A short | Yes: parts 1 to 5 decided (D-541) |

### A.4 System overview

This chapter names every component of KITT, grouped as the hardware is grouped, with its status and what is still open. Tables A.4.3 and A.4.5 are written so they can be lifted into the train's O&M manual, one manual for the test oval and the full layout with layout-specific sections (D-564 (4), a reading still to confirm). The software is summarised in A.4.4; the codebase is described in full in the software section of this report (D-564 (2)).

#### A.4.1 How the parts fit together

Figure A1 (fig/A1-system-overview.svg) shows every component and every link type on one sheet, schematic and not to scale. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/power-tree.svg (every supply and fuse), review/physical-audit/data-links.svg (every data link with connector and voltage), review/physical-audit/isolation-domains.svg (where the electrical barriers are), review/physical-audit/mega-node-pinmap.svg (the turnout node's pins) and review/physical-audit/csb1-pins.svg (the command station's spare pins).

The system has six layers. Each layer talks to the next only through the links named.

1. **Authority over the track.** The command station CSB1 runs EX-RAIL and sends DCC on its outputs. A booster CSB1 repeats that signal on more districts, fed by RailSync (D-440, D-412). Each output feeds one district bus, which feeds the rails through short feeders (P5-406; D-566).
2. **Feedback from the track.** One BD20 per block reports occupancy (D-213). Each turnout node proves its points with two microswitches (D-395, D-567), checks its foul sensors (D-416), reads up to three RFID readers (D-409) and reports on a CAN chain over Cat5e. The Pi listens to that chain through a listen-only gateway and never transmits on it (D-400). Each node takes its commands from DCC on its own district's bus, so a dead district gives it no command (D-412).
3. **The Pi and its links.** The Raspberry Pi 5 (D-401) reaches the command station, the CAN gateway, the hut 0 Mega on the oval and BOS-1 over USB, each through its own USB isolator (D-267, D-327, D-400 (3), D-503). It reaches each Rev H station board through a USB-to-serial adapter to the board's isolated J5 connector (D-333, D-545). At full size the stations are 7.7 to 10.9 m from the enclosure by route, beyond one 5 m USB segment, so a station hub with an active repeater or a station bus is needed (PA-16; Q-184).
4. **Delivery stations.** BOS-1, the fridge, the beer elevator, Glacier Station, the wall lift and two wellness room hatches, each on its own 24 V supply (5 V for BOS-1) with its own board (D-242, D-344).
5. **Power.** Mains through GFCI protection on the full layout (D-451) feeds the floating CSB1 supplies, the 12 V node supplies, the 24 V station supplies and the Pi's 27 W supply. No board takes power from the Pi (D-242).
6. **Stops.** The master e-stop drops track and station power; each station e-stop removes that station's motor power through a station relay into the Rev H J2 (motor supply) and J6 (STOP input); none runs through the Pi (D-509, PA-30). The D-506 cut-out keeps the loading siding dead while the elevator cart is off the bottom; it is decided, its relay and drive are not designed, and the elevator bottom switch cannot drive it (SA-47, L-67, PA-8). The latching track power stop and the Pi-alive expiry are decided (D-441) and not built.

The physical audit (system-review.md:1277, 64 parts, 123 links, 60 findings of which 13 SAFETY) found the Pi's isolated USB links, the CAN chain, the turnout node's pin count, the Rev H J5 pinout and the BOS-1 perfboard link physically possible as drawn, and found these not possible as drawn: no servo supply and a keep-alive switch that cannot switch the servo (PA-3); eight unloader inputs on a five-input board (PA-28); the elevator bottom switch driving the D-506 relay (L-67); BOS-1 board v1, whose v1.1 design D-311 approved (PA-33); route c with the 8874 shield fitted (PA-25); USB at full-size distances on one segment (PA-16); a Pi on a 3 A supply and a bus-powered hub (PA-15); a USB-C lead from a Rev H controller to the Pi or a hub (PA-7); and the command station's district detectors, which have no 5 V supply (PA-26). It also found these unsafe as drawn, each needing a change before power: a stop that cuts the CSB1 DC input does not latch (PA-1); the booster can draw about 10 A through a 5 A jack (PA-2); cutting Rev H motor power removes holding torque (PA-4); the elevator firmware moves the cart at every power-up (PA-5); a Rev H J5 lead fits the motor connector J3 (PA-6); and break-beams read clear on a broken wire (PA-9) (system-review.md:1304-1310). Those items appear as NOT DEFINED or PROPOSED below, and the unsafe findings are treated in the safety section of this report.

#### A.4.2 Status used in this register

| Status | Meaning |
|---|---|
| DECIDED | An owner decision (D-id) fixes the part or arrangement. It may still be unbought, unbuilt and unpowered. For software, the code is on main 01e24ed; that does not mean it is complete or safe to arm |
| PROPOSED | A review or design proposes it; an owner card is open or the item has not yet been put to the owner |
| NOT DEFINED | No part, design or method is chosen. Where a decision requires the item but names no part or method, the item is NOT DEFINED and the decision is given as its basis |

Figure A3 (fig/A3-status-map.svg) shows the 102 register items by status: 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED. SA-01 to SA-92 keep their first-draft numbers; SA-93 to SA-102 were added at the check so that every component in Figure A1 has a row, and sit in their groups.

#### A.4.3 Component register

One row per component or design item shown in Figure A1, grouped as in Figure A1. The basis column gives the decision, finding or card the status rests on; the last column gives what is still open.

**Command and track power**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-01 | EX-CSB1 command station | DECIDED | D-384, D-402, D-440; P-10 | Arrival of the replacement boards not recorded in the sources read (UNVERIFIED); KITT build flashed later (D-553 (2)) |
| SA-02 | EX-CSB1 booster 1 | DECIDED | D-440; P-11 | No KITT booster script; trip not latched, reported or restored (P5-110) |
| SA-03 | Booster scheme at full size | PROPOSED | P5-406, P5-407; PQ-402 on Q-195 | CSB1 boosters, 8874 shields or a commercial booster |
| SA-04 | CSB1 DC supplies (floating) | NOT DEFINED | P-13; P5-19; PA-2 | Model, voltage (14 to 16 V advised) and rating not chosen |
| SA-05 | RailSync source output | PROPOSED | D-412; PQ-111 on Q-164; PAQ-2 on Q-183 | Dedicated output or shared with PD-1 |
| SA-06 | Reversing method, wellness route | PROPOSED | D-554; P5-401, P5-402; PQ-401 on Q-194 | MAIN_AUTO output, BOOST_AUTO, or a separate board; bench gate |
| SA-07 | Booster trip latch and restore | NOT DEFINED | D-441; P5-110; PQ-104 on Q-164 | Nothing latches, reports or restores a booster trip |
| SA-08 | District presence detectors (CSB1 side) | NOT DEFINED | D-440; P-14; P5-32 | 6N137 per district required; no 5 V source; not on any BOM |
| SA-09 | PROG changeover switch | NOT DEFINED | P5-413; U-417 | Part, DC rating, break-before-make |
| SA-10 | District buses PD-1 to PD-5 | PROPOSED | Step 4 (system-review.md:3086) | 14 AWG unbranched runs; rail resistance UNVERIFIED |
| SA-11 | Feeders 20 AWG or heavier | DECIDED | D-566 | Real rating from the maker's datasheet (UNVERIFIED) |
| SA-12 | Track: code 100, 22 in radius, SL-E88/89 | DECIDED | D-541 (1), (4), (5); J-39 | Track brand not recorded; expansion gaps (U-424) |
| SA-95 | Track terminal blocks at each CSB1 output | PROPOSED | PA-23; step 4 (TB-1 to TB-3 in phase 1) | CSB1 terminals take 16 to 28 AWG; 14 AWG bus lands on a terminal block |
| SA-96 | Insulated gaps; G1 and G2 positions | PROPOSED | D-214 (double gaps at block boundaries); U-422 | G1 does not fit south of the north duct band on Figure 8 (UNVERIFIED) |

**Turnout nodes and other node boards**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-13 | Mega 2560 + KS0006, test oval | DECIDED | D-408 (working assumption) | KS0002 regulator and switch-over UNVERIFIED |
| SA-14 | Full-size board: Mega or Nano, per turnout or pair | PROPOSED | D-539; Q-183 (PAQ-4); JQ-17, JQ-18 | Owner choice after this report |
| SA-15 | CAN interface MCP2515, ISO1042, R1SX | DECIDED | D-397, D-408; P-17 to P-19 | RESET RC and isolated-side preload (J-21); isolated supply choice JQ-16 open on Q-189 (Ron: (a), R1SX with preload) |
| SA-16 | CAN gateway SH-C30G, listen-only | DECIDED | D-400; P-6 | USB current and isolation rating not published |
| SA-17 | DCC tap 6N137 from own district | DECIDED | D-412; P-24 | Pull-up value not drawn (P-24) |
| SA-18 | Node 12 V supply | PROPOSED | J-10; Q-187 (JQ-1); PQ-406 on Q-195 | GST60A12 count and where the supplies sit |
| SA-19 | Servo supply and keep-alive switch | NOT DEFINED | PA-3; J-1, J-5; Q-187 (JQ-2) | 2N7000 cannot switch the servo; no servo regulator chosen |
| SA-20 | Brown-out protection | NOT DEFINED | J-2; JQ-3 on Q-187 | Method not chosen |
| SA-21 | Point contacts: microswitches | DECIDED | D-395; D-567 (JQ-4 (a)) | Part number and mounting detail |
| SA-22 | Frog relays G2R-1-E | PROPOSED | D-541 (7); J-38; Q-178 part 7 | Contact rating against a 6 to 10 A short |
| SA-23 | IR foul sensors TSSP4038, TSAL6200 | DECIDED | D-416; P-22, P-23 | Per-beam gating (P5-113) |
| SA-24 | Lamp drivers TBD62083APG | DECIDED | D-408; P-28 (MAX7219 evaluated, item K) | Pin data from search only (UNVERIFIED); KQ-1 open on Q-165 (Ron: (a), keep the TBD62083APG) |
| SA-25 | Real-time clock for street lamps | DECIDED | D-555 | Module, address and setting method UNVERIFIED |
| SA-26 | Huts, one per node | DECIDED | D-250, D-246 | Bought after all phases; fit of the item J node UNVERIFIED (P5-412) |
| SA-27 | Monitor nodes M-PD2, M-PD1 | PROPOSED | P5-403; PQ-403 on Q-194 | Prove the reversing district (and PD-1 with 6 turnouts) live |
| SA-93 | Hut 0 Mega (test oval only) | DECIDED | D-408, D-248 | Stays on USB to the Pi behind its D-327 isolator; supply choice decides the isolator load (PA-43) |
| SA-94 | CAN terminators, 120 ohm, two ends only | DECIDED | D-397 (3) | Gateway terminator switching not described by the maker (PA-44) |

**Detection and RFID**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-28 | NCE BD20, one per block | DECIDED | D-213; P-25 | 10 in phase 1, 20 at full build-out |
| SA-29 | Which board reads each BD20 | PROPOSED | D-541 (6); PQ-115 on Q-163 | Hut 0 Mega or turnout Mega; monitor node at full size |
| SA-30 | PN532 V3 readers, 13.56 MHz | DECIDED | D-409, D-446; D-547 (bench lot first) | Clone boards against the Elechouse V3 (UNVERIFIED) |
| SA-31 | Reader wiring on the oval nodes | PROPOSED | PQ-110 on Q-165; Q-189 (JQ-9, JQ-13) | HSU, pull-ups, reach about 1 m (UNVERIFIED) |
| SA-32 | Full-size readers and reader nodes | NOT DEFINED | PQ-112 on Q-167 (D-547); JQ-10 | Count 5 to 20 in phase 1; board and position |
| SA-33 | Stop-spot beams via a siding node | DECIDED | D-517 DR3 (a); D-416 | Siding node not designed |
| SA-34 | Stop-beam path to a CSB1 input | NOT DEFINED | P5-301; BC-301; PQ-305 on Q-193 | 6 to 8 inputs against about 5 free pins; no isolation |
| SA-35 | Block lights 2 to 4 data at full size | NOT DEFINED | P5-420; PQ-408 on Q-195 | Pi cannot send on the CAN chain (D-400 (2)) |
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
| SA-43 | Glacier Station second board | NOT DEFINED | PA-28; BC-310; P5-309 | 8 inputs needed on a 5-input board; tower holds one |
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
| SA-53 | USB isolators, four | DECIDED | D-327, D-400 (3), D-503, D-520; P-4 | Not procured; records name the wrong chip (PA-14) |
| SA-54 | Self-powered hub H1, 7 ports or more | PROPOSED | PA-15; L-5 | Model not chosen |
| SA-55 | USB-to-serial adapters, FTDI or CP2102N | DECIDED | D-545; P-7 | Model not chosen; J5 and BOS-1 wired differently |
| SA-56 | Full-size machine links (H2 or station bus) | NOT DEFINED | PA-16; PAQ-6 on Q-184 | Stations 7.7 to 10.9 m from E1 |
| SA-57 | BOS-1 by CAN or Cat cable | NOT DEFINED | D-501 (3); PQ-114 (after Phase 5) | Station bus not chosen |
| SA-58 | Network: Wi-Fi client, no SSH, firewall | DECIDED | D-544; D-553 (3), (4) | Firewall rules to be written; no remote viewing (D-553 (3)); no service on the Pi accepts network connections (D-553 (4), Ron's reading, to confirm) |
| SA-59 | Keyboard wired, Bluetooth off | PROPOSED | PQ-118 on Q-162 (D-544) | Owner choice after this report |
| SA-60 | Link spec per machine and BOS-1 | NOT DEFINED | D-545 (2) requires them | None written |
| SA-61 | Camera stream from the train | NOT DEFINED | P5-111 | Implies a radio link; no decision covers it |

**Enclosures**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-62 | Control enclosure contents | PROPOSED | Step 4 proposal (system-review.md:3236); FSL section 10 | Not put to the owner; layout inside the box not drawn |
| SA-63 | Enclosure position E1, E2 or E3 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-64 | KITT LINK screen position T1 to T4 | PROPOSED | D-543 on Q-170; study 6.7 | Owner choice after this report |
| SA-65 | Enclosure heat and ventilation | NOT DEFINED | FSL:393-394; FS:663-664 | Not designed |
| SA-66 | Test oval track boxes | DECIDED | D-456 | One box beside each turnout |

**Power supplies**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-67 | Rev H 24 V supplies, one per board | NOT DEFINED | P-37; D-426, D-427 | Rating follows the motor current, not chosen |
| SA-68 | BOS-1 5 V supply | NOT DEFINED | P-41 | Model not recorded |
| SA-69 | GFCI devices and arrangement | PROPOSED | D-451; L7; Q-129 | Count and type open (owner flexible on the count, D-522) |
| SA-70 | Switched power bar | NOT DEFINED | P-52 | Not chosen |
| SA-71 | Receptacles at enclosure and stations | NOT DEFINED | P5-415, P5-419; D-542 | From the panel schedule and the electrician |
| SA-72 | UPS for the Pi (optional) | NOT DEFINED | FSL:353-354 | Not chosen |
| SA-98 | Fridge 120 V relay box | NOT DEFINED | P-44; PA-37; Q-129 | Not chosen; GFCI and outlet open |

**E-stops and stops**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-73 | Station e-stops ES1 to ES5 (ES6, ES7) | DECIDED | D-509, D-518; study 6.6 | Heads and contacts not chosen |
| SA-74 | Master e-stop | DECIDED | D-509 | Drops track and station power |
| SA-75 | Master stop latch method | NOT DEFINED | PA-1; PAQ-1 on Q-181 | Does not latch as drawn |
| SA-76 | E-stop loop and station relays | PROPOSED | PA-30; L-93 | One relay per station, contacts into J2 and J6 |
| SA-77 | Master stop and the 12 V node supplies | PROPOSED | PQ-404 on Q-194 | Nodes stay powered, or drop with the stop |
| SA-78 | Latching track power stop | NOT DEFINED | D-441; PA-1, P5-2 | Decided; design open |
| SA-79 | Pi-alive expiry in EX-RAIL | DECIDED | D-441 | Not built |
| SA-80 | Passive safe state rule | DECIDED | D-540 | Proven with power removed before any motor run |
| SA-81 | Brake, spring or counterweight per machine | NOT DEFINED | D-540; PA-4 | Only riley316's plate study exists |
| SA-82 | Welded-contact detection on relays | NOT DEFINED | BC-306, BC-307; U-308 | Force-guided relay or read-back; UNVERIFIED |

**Software (state on main 01e24ed)**

| SA | Component | Status | Basis | What is open |
|---|---|---|---|---|
| SA-83 | KITT LINK viewer and front desk | DECIDED | system-review.md:3646; U-12 | Nine Phase 2 safety fixes not on main (P5-503) |
| SA-84 | Cirkitt design and check tool | DECIDED | D-537; system-review.md:3759 | Reads the pre-fault model; D-527 checks not built (P5-511); Cirkitt SAFETY PRs #242 (S58), #244 (S59), #250 (S61) open |
| SA-85 | EX-RAIL leg routes and booster script | NOT DEFINED | BDR:144-151; P5-110 | Not written |
| SA-86 | Dispatcher (dry run only) | DECIDED | docs/dispatch-design.md:3 | Not armed |
| SA-87 | Run service | PROPOSED | BDR:150 (#196, D-455) | Designed in BDR; not built |
| SA-88 | Pi owners for station and BOS-1 links | NOT DEFINED | P5-102; D-545 | None exist |
| SA-89 | Turnout node firmware | NOT DEFINED | item J; D-395, D-409 | None on main |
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

Cirkitt on main reads the pre-fault single-CSB1 test track and cannot check any part of the decided test oval; its D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (system-review.md:3643; P5-511, P5-512). The open Cirkitt PR stack is managed under D-537. PR #92 (DCC packets on the scope) merged as 01e24ed at 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570) and changes no check verdict on the real files (system-review.md:3643). The Cirkitt SAFETY fixes S58, S59 and S61 are open as #242 (head 388ef24), #244 (08a9ec9) and #250 (0425bd6) on GitHub at 21:14 UTC (14:14 Vancouver, UTC-7); together they add five CANNOT CHECK rows that name missing facts (system-review.md:3643). Ron's review records each as ready at that head (handoff/ron.md:105, :107, :135) and each waits for the owner's approval. meta/prs was not readable for this section, so its state is UNVERIFIED here (D-379). Q-192 (SAFETY, open) asks whether #250 refuses or only flags a check setting looser than its recommended range; it is set out in the software section.

The repository layout, for orientation: services/ (Pi programs), kitt/ (command station sketch, layouts, locos, routes), firmware/ (board firmware), hardware/ (parts, wiring files, bills of materials, 3D models), docs/ (design and safety documents), tests/, webapp/ and deploy/. The software section of this report explains each part, how they talk and how to run and test them.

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

#### A.4.6 Open questions on the components

| Card | Question | Options (short) | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-162 PQ-118 (SAFETY) | Wired keyboard and mouse at the Pi, Pi Bluetooth off | (a) wired, Bluetooth off; or a wireless set | (a): the keyboard gives the lap's ON and GO; a wireless set works out of sight of the track and can be paired by mistake; a wired set costs about $20 to $30 CAD (D-544 (4)) | Yes: Wi-Fi client only, no SSH (D-544); radios off on every layout board, no screen sharing and no network listener on the Pi (D-553 (1), (3), (4)) |
| Q-163 PQ-103, PQ-115 (SAFETY) | Which way for "lined", and how block occupancy reaches EX-RAIL | PQ-103 (A), (B) route c, (C); PQ-115 (a) and others | PQ-103 (A) now, (B) re-studied later; PQ-115 (a) | No |
| Q-164 (SAFETY) | How districts are fed, proven live, stopped and restored (PQ-104, PQ-111, PQ-116, PQ-117, PQ-123) | Per part | PQ-104 (b) after a bench check, PQ-111 (a) if the shield passes, PQ-116 (a), PQ-117 (b), PQ-123 (a) | No |
| Q-165 (SAFETY) | IR emitters, readers and lamps on each turnout Mega (PQ-108, PQ-110, PQ-121, KQ-1) | Per part | PQ-108 (a), PQ-110 (c) if the loop budget holds, PQ-121 (a), KQ-1 (a) (TBD62083APG, not MAX7219) | No |
| Q-166 PQ-120 (MAJOR) | Signal heads that lead into another district can show proceed when the district ahead is dead | (a) a second DCC-presence input per node; (b) place district gaps so no head leads across a boundary; (c) no change | (b) where the gaps allow, otherwise (a) | Yes: PQ-109 (D-548) and PQ-119 (D-555) decided. The owner asked whether the signal heads are real or physical (D-555). The card's text answers it: the heads are physical model signals beside the track, driven by the turnout node; trains do not obey them, people do (Q-166 card, updated 07:57 UTC (00:57 Vancouver, UTC-7)). The fuller answer in elaborations/Q-166 was not read for this section (UNVERIFIED) |
| Q-167 PQ-112 (MAJOR) | Full-layout readers: reader controllers on CAN, or readers on the nearest turnout node | (a) reader nodes on CAN; (b) nearest turnout node | (a) | Yes: RFID bench lot first (D-547); PQ-114 after Phase 5 |
| Q-180 (SAFETY, urgent) | Rev H J5 and J3 are the same connector part (PA-6) | (a) change J5 if the order can still change; (b) keep the boards and control the leads; (c) as (b) plus the station hub behind one more isolator | (a) if the order can still change, otherwise (c) | No (D-551) |
| Q-181 (SAFETY) | How the track power stop latches; as drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1) | (a) latching relay with a DC contact in each CSB1 J201 lead, manual reset, VBUS-open USB lead, KITT firmware build with no retry after overload; (b) as (a) with stock firmware; (c) cut the rail feeds instead | (a) (PAQ-1, system-review.md:1800) | No |
| Q-183 (MAJOR) | RailSync source, turnout readers, Mega or Nano, per turnout or per pair | PAQ-2, PAQ-3, PAQ-4; JQ-17, JQ-18 | RailSync (b) for the oval; readers (a); controller (a), one Mega per turnout (JQ-17 (a), JQ-18 (a)) | No. D-539 asks this report for the Nano against Mega evaluation (requirements and cost) and for one controller per turnout against one per pair, each with its D-527 check. Item J sets these out as JQ-17 (Mega; Nano R4, about $17 CAD less per node, 21 of 21 pins, libraries UNVERIFIED; classic Nano with reader nodes, about +$379 CAD on the oval) and JQ-18 (one per pair saves about $120 CAD on the oval and $255 to $300 CAD at full size, estimates, but reverses D-387 (SAFETY) and does not fit as drawn) (system-review.md:2534-2550). D-408 stays the working assumption |
| Q-184 (MAJOR) | Full-size machine links and the cable route into the wellness room | Links (a) hub H2 and repeater, (b) enclosure in the pool table room, (c) station bus; wellness (a) through the hatch frames, (b) a sealed sleeve, (c) no device inside | Decide the enclosure first; links (a) for the first runs and (c) long term; wellness (a) | No |
| Q-187 (SAFETY) | Turnout node supply, servo and brown-out (JQ-1 to JQ-3) | Per part | JQ-1 (b) unless the measured worst case is under about 48 W; JQ-2 (a); JQ-3 (a) | No |
| Q-189 (MAJOR) | Readers and the CAN link on the turnout nodes (six parts) | Per part | (a) on all six | No |

Q-170 (screen and enclosure positions), Q-190, Q-194 and Q-195 are in A.5.8. Q-193, Q-196 and Q-197 are in A.2.7. Q-192 (SAFETY, Cirkitt check settings, #250) is in the software section. The power and communication options are set out with their pros, cons and effects in the power and communication sections of this report.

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
- Ron's advice: (b), because cutting two turnouts into a laid, soldered loop later is more work and more risk than laying them now.
- State: the owner's dashboard row at 20:14:24 UTC (13:14 Vancouver, UTC-7) chose (b); the owner then typed "actually, wait until the stakeholder report" in another session, and confirmed "Wait for the report" at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568, decisions.md:365). The card is open, with (b) as the partial lean. Phase 5 step 4 keeps both cases.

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

#### A.5.5 Build order

Proposed by Phase 5 step 4 within D-554 (system-review.md:3240-3252):

1. Gates before anything is ordered for the full layout: this report and the owner's answers on it (D-550); joe-braun-FLOW's site material and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish answered before any hanger is drilled (D-546 (1)); the written calculation for hangers, bracing and station frames per study 4.6, reviewed by a second engineer (D-552); the test oval's bench checks and first power-on under D-451 (D-395); Q-190; the P5-110 fix designed; the boot-mode and mode-lock change in the KITT build (P5-401); the RFID bench lot (D-547).
2. Phase 1 structure: hangers and shelves for the inner loop and the wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor, both hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and the station relays (D-509, D-518, PA-30).
4. Phase 1 track: the inner loop with T-W and T-S laid fixed and dead (Q-190 advice); the PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20s; unpowered meter checks per turnout, then the laid Electrofrogs modified (J-3, J-26; D-567 JQ-7 (a)). The turnout blocks are on booster outputs, a departure from D-567 JQ-8 (a) to be accepted by the owner (A.5.4 point 1). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes and M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; temporary boxes as on the oval (D-456) until huts are allowed (D-246).
6. Phase 1 commissioning, with two people and e-stop access (docs/SAFETY.md:61-62): the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back; coin test per block; bus break test per district; shared booster supply test; the reversal bench gate with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after Q-194 PQ-405.
8. Stage B (PD-5, the W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

The first-pass bill of quantities for phase 1 and full build-out is at system-review.md:3254-3297. Nothing is to be bought from it (D-215, D-246).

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

D-569 asks every proposal and recommendation to be checked for how easily the full layout can grow beyond the 14-turnout build-out: spare outputs, inputs, bus length and node headroom, supply margin, enclosure space, routes that extend at the far end. The revision pass over every recommendation is still to be done (handoff/ron.md:107). Facts already on record that bear on it:

| Item | Headroom at full build-out | Source |
|---|---|---|
| CAN chain | About 64 to 71 m installed against 168 to 198 m allowed for 17 to 22 nodes | system-review.md:3206 |
| CSB1 outputs | All six outputs of three boards used. Growth under PQ-402 (a): a fourth CSB1 with its own supply and master relay contact. Under (b): 8874 shields give four districts per board, with one more supply per shield; header access, jack rating and BOOST on tracks C and D are UNVERIFIED. Under (c): one commercial booster with per-district breakers, but the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407) | P5-406; Q-195 PQ-402 (system-review.md:3470-3477) |
| CSB1 header inputs | About 5 free without the 8874 shield, none with it, against 6 to 8 wanted for stop beams and holds | BC-301, P5-301 |
| Rev H boards | 7 needed for the chain (unloader 2, hatches 2) of the 10 approved | BC-310; D-530 |
| Pi USB | 9 to 12 USB devices for four Pi ports; a hub of 7 ports or more is required | PA-15 |
| Node supplies | Two worst-case nodes per GST60A12 on a shared run beyond about 15 m: 4 supplies (5 with hut fans) for 8 to 11 nodes in phase 1, 7 (8 to 9 with fans) for 17 to 22 at full build-out. Growth under PQ-406 (a) adds supplies in the enclosure (space and heat, SA-65); under (b) it needs receptacles near the new node groups (D-542) | system-review.md:3043, :3188; Q-195 PQ-406 |
| North passing siding | Ron's advice PQ-405 (b) deletes the siding (12 turnouts, two fewer nodes), which removes a passing place. The options that keep it: (a) move both turnouts to open floor, at the cost of redrawing the U-turn and the PD-4 block plan, with the U-turn moving over or against pod 1 (geometry UNVERIFIED, U-425); or (c) keep them over the desks and amend L11, at the cost of maintenance at height over furniture with the desks cleared and a platform ladder, logged, and a conflict between node access and the L22 catch. Both keep the two turnouts and two nodes of D-554's 14. No dollar cost is estimated in the sources | D-569; Q-194 PQ-405 (system-review.md:3510-3524) |

#### A.5.8 Open questions on the full-size layout

| Card | Question | Options | Ron's advice | Partly answered |
|---|---|---|---|---|
| Q-190 (MAJOR) | Phase 1: 6 turnouts or 8 | (a) 6; (b) 8 with T-W and T-S fixed and dead | (b) | Owner's row chose (b), then deferred to this report (D-568) |
| Q-194 PQ-401 (SAFETY) | How the wellness route reverses | (a) command station output B in MAIN_AUTO, bench-gated; (b) a booster output in BOOST_AUTO; (c) a separate auto-reverser board | (a), with (c) as the fallback if the bench race fails | No |
| Q-194 PQ-403 (SAFETY) | Proving the wellness district live | (a) monitor node on CAN at the far end of one unbranched bus; (b) a detector at the command station; (c) both | (a) | No |
| Q-194 PQ-404 (SAFETY) | Does the master e-stop also drop the 12 V node supplies | (a) nodes stay powered; (b) nodes off too | (a) | No |
| Q-194 PQ-405 (SAFETY) | The north passing siding's turnouts over the desks (L11) | (a) move them to open floor (geometry UNVERIFIED); (b) delete the siding; (c) keep them and amend L11 | (b), unless a scale drawing shows (a) fits. Under D-569, (a) and (c) keep the passing place; their costs are in A.5.7 | No |
| Q-195 PQ-402 (MAJOR) | Boosters at full size | (a) CSB1 boards, one per two districts; (b) 8874 shields on booster CSB1s; (c) a commercial booster above 5 A | (a) | No |
| Q-195 PQ-406 (MAJOR) | Where the 12 V node supplies sit | (a) central at the enclosure with 14 AWG zone runs; (b) at receptacles near node groups | (a) | No |
| Q-195 PQ-407 (MAJOR) | The test oval's boards when phase 1 is built | (a) keep the oval as the bench and buy new boards; (b) move the oval's boards after its tests pass | (a) for the CSB1 boards | No |
| Q-195 PQ-408 (MAJOR) | Block lights 2 to 4 at full size | (a) DCC accessory commands decoded by each node; (b) light controllers on USB; (c) the Pi transmits on CAN for lights only; (d) lights 1 and 5 only | (a) | No |
| Q-170 (MAJOR) | KITT LINK screen and control enclosure positions | Screen T1 to T4; enclosure E1 to E3 (study 6.7) | TV on the W2 west face (T1) and enclosure in the print area (E1), subject to D-527 | Yes: two more locations each and the effects were asked for (D-543); they are in study 6.7 |
| Q-184 (MAJOR) | Full-size machine links; cable route into the wellness room | See A.4.6 | See A.4.6 | No |
| No card yet (raised by this report) | D-567 JQ-8 (a) puts turnout blocks on the command station's main district; the full-size plan can follow it for at most one district | (a) accept the departure: turnouts on booster outputs behind the P5-110 gate; (b) move PD-1 or PD-3 to the command station with PAQ-2 (b), at the P5-127 cost, the rest on boosters; (c) another district plan | None given yet | No |

Q-169, Q-173 and Q-175 (route scope, building questions, the combined route) are in A.3.5.
