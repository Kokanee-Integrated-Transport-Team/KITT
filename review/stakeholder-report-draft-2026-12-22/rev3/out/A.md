## A. KITT at a glance: purpose, the beer chain, basis of design, system overview and the full-size plan

Paper only: nothing described here is bought for the full layout, built, wired, flashed or powered (D-215 as amended by D-451, decisions.md:85, :248).

Sources, read on 2026-12-22: the coordination branch at d695e1c (decisions.md, questions.md, system-review.md, review/, handoff/); main at 01e24ed, which includes PR #92 (Cirkitt: DCC packets on the scope), merged 20:46:39 UTC (13:46 Vancouver, UTC-7) (D-570, decisions.md:367); the dashboard export of the 189 question cards and the owner's answer rows; GitHub pull request states read at 21:14 UTC (14:14 Vancouver, UTC-7). The software statements were read at 8f52c19 and checked against 01e24ed: the #92 merge adds DCC packet decoding to Cirkitt's scope and changes no check verdict on the real files (system-review.md:3643). Times are UTC with Vancouver for reference. Money is in CAD. Anything not checked against its source is marked UNVERIFIED. SA- numbers are this section's component register (A.4.3; the full register is Appendix 1).

Draft 2 took in D-565 to D-573 and D-575 (decisions.md:362-372), and gave every option table, proposal and piece of Ron's advice an "Expansion (D-569)" line or column; A.5.7 summarises the headroom of the whole full-size design. The short-form question tables (A.2.7, A.3.5, A.4.6, A.5.8) point to the single entry that holds Ron's advice.

Draft 3 (this revision, read 01:36 UTC 2026-12-23 (18:36 Vancouver 2026-12-22, UTC-7)): owner decisions D-574 to D-612 (decisions.md:371-409, coordination branch at cd1548e) and the open-card list at handoff/ron.md:125 are worked into the text where they apply; main was read at 2c4fc6d for the merges since 01e24ed (git diff 01e24ed 2c4fc6d); purchase states are from finances.md (D-596). Draft 3.1 adds D-613 to D-624 (decisions.md:410-421, coordination branch at 7759a92); the merges after 2c4fc6d are listed from their decision rows, not re-read. Points that depend on joe-braun-FLOW's site measurements are marked "Waits on joe-braun-FLOW's site measurements (D-600)". Answered card parts leave the short-form tables and are listed under them with their decision ids.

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
| Command stations | One command station and one booster CSB1: three districts plus a programming track (D-440, decisions.md:237) | Two CSB1 in phase 1, the oval's two moved after its tests pass (D-582, Q-195 PQ-407 (b)); three at full build-out (proposal, P5-406) |
| Rail height | Table top | About 2.30 m above the floor (D-523, decisions.md:320). Waits on joe-braun-FLOW's site measurements (D-600); no height is fixed before them (D-536) |
| Supervision of live tests | One person; main CLAUDE.md:56-57 requires no e-stop on the oval. Ron reads D-441 and D-509 as applying on the oval too (P5-502), to confirm with the owner (system-review.md:4062). Today the only stop independent of the Pi is a hand on the track power cut (docs/supervised-drive.md:230; system-review.md:3637) | One person for any testing (D-580), within reach of a hardwired e-stop; main CLAUDE.md:56-57 still says two people until its wording PR (A.2.4) |
| State | Exists; no live drive or lap until the B5 and B6 shorts are fixed and the lap gates are met (D-302, D-323, D-481) | Paper only; the floor plan given is preliminary (D-519). Waits on joe-braun-FLOW's site measurements (D-600), which arrive 2026-12-23 (Vancouver) at the earliest, before the stakeholder meeting |

Figure references: the oval's plan is main kitt/layouts/oval-4x8/track-plan.svg; the full layout is review/full-size-layout-study/fig8-combined.svg (full build-out) and review/full-size-layout-study/fig9-phase1.svg (phase 1; draws case (a), 6 turnouts, of the open Q-190 only; see List of figures).

#### A.1.3 The 2026-12-15 electrical incident and the power ban

On 2026-12-15, while the track was vacuumed with a mains-powered vacuum, a metal part of the wand or brush head touched the rail; there was a spark at the feeder connection to the CSB1 and burn damage on the board (D-206, decisions.md:76; D-319). The Pi and the command station were lost (main CLAUDE.md:12). Since then the power ban stands (D-215, decisions.md:85). Power returns when the USB isolators (CSB1 to Pi, Pi to Mega) are procured (D-451, decisions.md:248). Ron's reading of "procured", bought and fitted in line with each supply's 0 V confirmed floating, was confirmed by the owner's Q-141 row at 00:46:42 UTC 2026-12-22 (17:46 Vancouver 2026-12-21, UTC-7) (D-451 evidence). Those protection parts are a cost approved on a condition: buying them needs the owner's yes, and no order is recorded (finances.md C-4, :39). The H6 checks of anything from the fault still apply before it is powered again, and each power-on needs a yes from the owner or the person at the hardware (D-451 (2), (3); D-215). GFCI protection is required for the full layout, not before the test oval's first power-on (D-451). The isolators protect the Pi and the boards, not people (Ron's note on D-451, citing P5-24). On the test oval, with no GFCI, the feeders are unplugged at the CSB1 before cleaning (D-327 (3)) and before any mains tool such as a soldering iron, rotary tool or heat gun touches the track (D-436, decisions.md:233); Ron's note on D-451 names this as the protection against a repeat of the D-206 fault. The incident, its causes and the proposed mitigations are treated in full in C.1.

#### A.1.4 Who is involved

People are named by GitHub login only (people.md:10-16).

| Login | Role in KITT |
|---|---|
| matthew-wahl-FLOW | Owner and core user. Makes every decision recorded as a D-id |
| riley316 | Core user. BOS-1 order station (PR #189), the Rev H station board and beer elevator (PR #160), the fridge (#172), Glacier Station unloader and wall lift (#173) |
| BD-FLOW | Core user. Post-incident sessions, O&M material, wiring proposals, the frog modification strategy (people.md:13; owner work list, Cirkitt item 2) |
| flowylinds | Core user. Cirkitt contributor (people.md:15) |
| joe-braun-FLOW | Member. KITT LINK task W-kitt-link-bms (people.md:16); the beer delivery runs design, PR #196 (task G-delivery-runs), merged 16:58 UTC 2026-12-21 (09:58 Vancouver, UTC-7) (D-455), now docs/beer-delivery-runs.md (BDR); and the site measurements for the full layout (D-525, D-600) |

Ron is the coordinating Claude session and Bassam II a worker Claude session; neither makes the owner's decisions. Bassam II keeps the dashboard (D-598) and queues a PR once Ron's review is ready and the approval exists at that head (D-599, which drops the owner's separate queue go of D-590). Ron keeps the decision record and approves PRs for the owner except SAFETY or MAJOR PRs and any touching `CLAUDE.md`, power, hardware actions or GitHub settings, which need the owner's own approval (D-605). Nothing is posted under the owner's login before the owner has seen the full text and said yes (D-608). Four core users exist (D-209; people.md:18). While matthew-wahl-FLOW hosts Ron, the owner's yes authorises a refactor or removal (D-488, decisions.md:285); under another host the 3 of 4 vote of D-209 applies.

#### A.1.5 What exists and what is only designed

| Item | State | Evidence |
|---|---|---|
| Test oval table, track and four turnouts | Exists; the M-15 shorts at B5 and B6 are not fixed | D-323, D-405 |
| Loco 6313 (beer train) | Exists; on the track at the fault and untested since | D-206, D-517 |
| NCE BD20 detectors | 3 owned | handoff/owner-work-list-2026-12-20.md:20 |
| BOS-1 order station perfboard | Works on the bench; not tested with the Pi | PR #189 hardware/bos1/README.md:8 (system-review.md:2661) |
| Replacement Pi 5 and two replacement CSB1 | Purchases approved; no order recorded | D-401, D-402; finances.md F-1, F-2, :39 |
| Rev H boards | 10 approved; no order recorded, and the order is not confirmed by riley316 | D-530; finances.md F-9; physical audit re-base (system-review.md:1290) |
| USB isolator for BOS-1 | Purchase decided; not ordered | D-520; finances.md F-10 |
| RFID bench lot | Decided first, $45.40 CAD; no order recorded. Widened by one pack of anti-metal tags and real-height tests, price to be shown to the owner before any order (D-584, JQ-11 (a)) | D-547; finances.md F-4, F-5 |
| Fridge, Glacier Station, wall lift, hatch concepts | riley316's models and issue threads; no hardware recorded as built | #172, #173 (system-review.md:2640) |
| Code on main (01e24ed; main now at 2c4fc6d, A.4.4) | KITT LINK (viewer and front desk), Cirkitt, order queue (simulator path only), dispatcher (dry run only), supervised lap and drive, programming track reader, hut 0 Mega firmware | system-review.md:3636-3645; system-review.md:2640; D-570 |
| Everything else in this section | Designed or proposed on paper | A.4 |

Nothing in the beer chain can run today: no Pi program exists for any station link, no run service exists, and no leg route is written (system-review.md:2640; P5-102). Approved purchases, conditional costs and actual spending are tracked in finances.md, kept by Ron (D-596).

#### A.1.6 What this report must do

| Decision | What it asks of the report |
|---|---|
| D-525 (decisions.md:322) | A full summary: basis of design; system overview naming every component not yet defined; communication and power items with a few solutions each; the incident and mitigations; meaningful diagrams; every option with how it works, pros, cons and effect on the rest; the full beer chain; every fail-safe and safety consideration |
| D-526, D-533 (decisions.md:323, :330) | Every card answered "Wait for stakeholder report", alone or with other picks, appears as an open question with its options, Ron's advice and any partial answer |
| D-527 (decisions.md:324) | Physical possibility first; the physical connection audit and its diagrams are part of the report |
| D-550 (decisions.md:347) | The final draft takes the owner's answers; open cards stay open |
| D-564 (decisions.md:361) | The system overview covers KITT LINK, Cirkitt and the whole codebase for engineers who read code; parts are written for reuse in one O&M manual for the test oval and the full layout (Ron's reading; E, "Owner to confirm") |
| D-569 (decisions.md:366) | Proposals and recommendations favour flexibility for future expansion of the full layout, after safety and D-527 |
| D-586 (decisions.md:383) | Draft 2 is kept with the owner and not shared with the stakeholders |
| D-600 (decisions.md:397) | joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and the report then. Points that depend on them are marked as waiting on them, not as gaps |

### A.2 The beer chain end to end

#### A.2.1 In one paragraph

A person orders a beer by tapping a card at BOS-1 or in person at KITT LINK (D-501 (1)). The Pi queues the order, picks the beer train (loco 6313 only, D-517) and checks the pre-run gates. Each move of the train is a short EX-RAIL leg on the command station, which alone drives and stops the train; the Pi starts the next leg only after a sensor or a person confirms the step before (docs/beer-delivery-runs.md:21-25, cited as BDR). At the loading siding the Pi arms the elevator, the fridge releases one can onto the cart, the cart lifts it to the car, and the train stays until the cart is back at the bottom (D-265, D-294). A relay cut-out keeps the loading siding dead while the cart is off the bottom (D-506; its relay and drive are not yet designed, SA-47). A catch sits under every transfer point, with a hardwired check that the car or cart is in place (D-583, Q-193 PQ-303 (a)). At the unloading siding Glacier Station lifts the can off the car and rolls it into the wall lift's gondola, which lowers it to about 1.06 m for a person to take. Until the unloader is commissioned a person takes the can and types TAKEN (D-511 (1)); at full size TAKEN is typed on the Pi keyboard placed within sight of the pickup (D-574, Q-197 PQ-306 (a)). Every delivery run is a supervised live test (D-518). This summary follows system-review.md:2638.

Figure A2 (fig/A2-beer-chain.svg) shows the chain as eleven plain steps. The detailed hand-off sequence (26 events) is review/phase5-steps-3-5/step3-beer-chain-sequence.svg (OUT OF DATE in part, see List of figures), and the interlocks and safe states per stage are review/phase5-steps-3-5/step3-beer-chain-safety.svg (OUT OF DATE in part, see List of figures).

![Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22)](fig/A2-beer-chain.svg)

*Figure A2. The beer chain in plain steps: from order to pickup and return (paper only, 2026-12-22). File: fig/A2-beer-chain.svg.*

#### A.2.2 Step by step

| # | Step | Station and hardware | Commanded by | Confirmed by | What a person does |
|---|---|---|---|---|---|
| 1 | Order | BOS-1: ESP32-S3-Zero, PN532 13.56 MHz reader, 24-LED ring; or KITT LINK in person | A person | The Pi answers OK, QUEUED or NO within 4 s; no reply and the ring shows red and the tap is forgotten (PR #189 firmware/bos1/BOS1_PROTOCOL.md:42) | Taps a card. There is no remote access to the Pi: no SSH (D-544) and no screen sharing (D-553 (3)) |
| 2 | Queue and gates | Pi: order queue and run service (run service not built) | Pi | Dispatcher live, power known on, blocks empty, turnouts lined, elevator at the bottom with heartbeat, fridge not known empty (BDR:86) | The supervisor answers the run's checklist, ON and GO (D-498) |
| 3 | Leg A to loading | CSB1 command station and booster, loco 6313, stop-spot IR beams | CSB1 (EX-RAIL), started by the Pi | Far stop beam (D-517 DR3 (a)); an outer timeout stops the loco if the beam is missed (BDR:215-216). The beam reaches the CSB1 only through an input that is not designed (P5-301, SA-34; Q-193 PQ-305, answered "Wait for stakeholder report", D-583); until it exists the stop depends on the leg timeout | Watches the train |
| 4 | Arrival check | BD20, RFID reader, stop beam, CSB1 speed report | Pi | Far beam, fresh BD20 reading, RFID tag, speed 0, no unexpected block (BDR:101-116); otherwise HOLD and alert | Looks and decides if the check fails |
| 5 | Arm elevator, release can | Beer elevator (Rev H board 1), fridge (Rev H board 2) | Pi, then the station boards | ACK GO and STATE ARMED, then the beer-on-cart switch | After NOBEER a person decides; no automatic retry (D-517 DR5) |
| 6 | Lift and load | Elevator cart on a GT2 belt; D-506 loading cut-out relay (relay and drive NOT DEFINED, SA-47; the bottom switch cannot drive it, L-67, PA-8); a catch under the top transfer and a hardwired car-in-place check (D-583 PQ-303 (a); not designed, SA-36) | Elevator firmware; the relay is hardwired | Beer-on-train switch within 10 s, then LOADED and STATE BOTTOM; never restart on LOADED alone (D-265, D-294) | Watches; ES1 is at the loading station |
| 7 | Leg B to unloading | As step 3; wellness room hatches on a routed run | CSB1 (EX-RAIL), started by the Pi | Arrival check as step 4; hatch OPEN proven before entry (#190; not designed, D-502). Hatch positions wait on joe-braun-FLOW's site measurements (D-600) | ES3 and ES4 at the hatches, ES5 inside the wellness room |
| 8 | Unload | Glacier Station (Rev H), two plates on a rack and pinion; a catch under the roll-off and a hardwired gondola check (D-583 PQ-303 (a); not designed) | Pi, after it confirms the train stopped (D-425, D-511 (3)) | Plate switches; plates open and clear (S7) before the next leg | Until commissioning, a person takes the can off the car instead (D-511 (1)) |
| 9 | Lower to pickup | Wall lift (Rev H board 4), C-beam and T8 lead screw; D-482 detect and release with a hold that cannot trap a hand (D-583 PQ-304 (a); not designed, SA-45) | Pi, then the lift board | Bottom switch; basket-empty beam; hand-clear sensor S6 still open (I-15) | Lifts the can out at about 1.06 m (#173 body step 6) |
| 10 | Confirm and close | Pi keyboard; BOS-1 ring | A person, then the Pi | Typed TAKEN is logged; the train waits with no timeout until then (BDR:259-261). When BOS-1 is told DONE (after loading or after pickup) is not settled (BODC MAJOR 13) | Types TAKEN at the Pi's own keyboard (D-544, D-497), at full size placed within sight of the pickup (D-574 PQ-306 (a)); its USB run is UNVERIFIED (D-527: within USB limits or a powered extension, never wireless). Waits on joe-braun-FLOW's site measurements (D-600) |
| 11 | Return | As step 3 | CSB1 (EX-RAIL), started by the Pi | Arrival check at the parking siding, whose position is a placeholder (BDR:74) | Watches the train |

Sources: system-review.md:2655-2717 (tables 1 and 2 and the sequence of events); review/delivery-basis-of-design-2026-12-22.md section 3; D-574 and D-583 (decisions.md:371, :380). Every part named for PQ-303 and PQ-304 (the catch, the in-place sensors and their hardwired path, the lift's release path) is UNVERIFIED under D-527 until checked from datasheets or the parts (BC-301 to BC-310; Ron's note on D-583).

#### A.2.3 Who commands what

- The command station runs each leg to its stop. If the Pi stops, the running leg finishes at its stop or its timeout and no new leg starts (BDR:277). Until the stop beam's input exists the stop depends on the leg timeout (A.2.2 step 3).
- The Pi sequences the stations over each machine's own isolated link. Each station board then runs its own step, such as the elevator trip after GO (PR #189 firmware/beer_elevator/PI_PROTOCOL.md:46-54).
- Hardwired devices act without any program: the D-506 loading cut-out, the transfer-point in-place checks (D-583), the station e-stops and the master e-stop (D-506, D-509). None is built; the cut-out's relay and drive are not designed (SA-47, L-67). KITT LINK shows the e-stop states for indication only, never as a stop path (D-574 PQ-501 (a); A.4.1).
- People order, answer the run's prompts, decide after a NOBEER, type TAKEN, RESET a machine after looking, and restore track power after a trip (system-review.md:2765-2778; D-441). After a booster trip a person restores the district at the booster's own reset button (D-589 PQ-104 (b)).

#### A.2.4 What a person must confirm

| Confirmation | Who and where | Rule |
|---|---|---|
| Staffing of a live run on the full layout | One person for any testing (owner's answer on Q-196, against Ron's advice (a) operator and escort; D-580). That person must be within reach of a hardwired e-stop for the whole run (station e-stops and the master, none through the Pi, D-509); on the full layout the person starts the run from KITT LINK and then walks with the train; a camera is not a stop. Open: whether the one-person rule also covers supervised delivery runs that are not tests (D-518 makes every delivery run a supervised live test). Ron's reading of D-580 (to confirm with the owner), Ron's notes and the scope options: E.1.6, entry Q-196. Start and end announced | D-580; main CLAUDE.md:56-57 and docs/SAFETY.md:61-62 still say two people (unchanged on main at 2c4fc6d) until a wording PR is approved by the owner at its head; it can join the P5-502 wording PR (D-580) |
| Place an order | Card tap at BOS-1, or in person at KITT LINK | D-501 (1); no remote access to the Pi (D-544, D-553 (3)) |
| Start a run | Checklist, ON and GO at the run's terminal (Enter defaults allowed, CHECKED typed) | D-498 |
| Unloading | Types TAKEN until the unloader is commissioned; at full size on the Pi keyboard within sight of the pickup, which releases the next leg | D-511 (1); D-574 PQ-306 (a) |
| Make the unloading siding dead before reaching in | Turns the pickup key switch to PICKUP, if PQ-301 (a) is chosen (proposed, UNVERIFIED; PQ-301 answered "Wait for stakeholder report", D-583) | PQ-301; BC-307 |
| Retry after NOBEER | A person decides | D-517 DR5 |
| RESET a machine after STOPPED or FAULT | A person at the Pi's own screen, after looking; the run never sends RESET | BDR:249-250; P5-102 |
| Restore track power after a trip | A person; no automatic retry. After a booster trip, at the booster's own reset button, with the booster script holding its outputs off until then; a bench check must show the booster holds them off, otherwise PQ-104 (a) | D-441; D-589 PQ-104 (b) |
| Clear a "needs attention" order; release a train mid-order | A person; typed CONFIRM for a release | BDR:281, :285 |
| Restock count | Open | docs/fridge-research.md:142 |

Source: system-review.md:2765-2778.

#### A.2.5 Test oval and full size

On the test oval the manual pickup is at table height. On the full layout the rail is at about 2.30 m (D-523), so before the unloader is commissioned the person reaches up over the siding (system-review.md:2716; P5-315). Those sources assume a second person at the e-stop and KITT LINK; under D-580 one person does the run, within reach of a hardwired e-stop (A.2.4). The #173 wall lift stays on the full layout but is not integrated until fully tested (D-524). There is no track lift on the full layout (D-524).

#### A.2.6 Where the chain is not yet complete or safe

These are the eleven Phase 5 step 3 conclusions (system-review.md:2643-2653), with the answers since. Items 1 to 10 are gaps or exposures; item 11 is the property that holds as designed. Each gap is treated in C.4 (fail-safes) and, where a card asks for a choice, with its options in E.1.4 (station machines and the beer chain) and D.2.8 (station holds).

1. The Pi-independent train holds meant for the CSB1 have no physical path to it: 6 to 8 inputs (stop beams and station holds) against about 5 free header pins, or none with the 8874 shield, at 3.3 V logic, 9 to 11 m away at full size, with no isolation designed (P5-301, BC-301). The count of about 5 assumed route c's two pins; D-587 chose no route c (PQ-103 (A)) and puts no BD20 on CSB1 inputs (PQ-115 (a)), so the free count is to recompute (about 7, computed: about ten less the three district detector pins; the count of about ten is UNVERIFIED, U-301). PQ-305 is answered "Wait for stakeholder report" (D-583).
2. A can may fall from rail height at the elevator's top transfer, which has no car-present check, and at the unloader's roll-off, which has no hardwired gondola check (P5-302, PA-10). PQ-303 (a) is chosen (D-583; A.2.2 steps 6 and 8): not designed, parts UNVERIFIED.
3. The wall lift can crush a hand at the pickup opening, and its hand-clear sensor fails "clear" on a broken wire (P5-303, PA-9).
4. The elevator firmware on PR #189 moves the cart without a Pi command after a local reset and at every power-up, and can be built with the local STOP ignored (P5-304, PA-5).
5. "Train stopped" at the unloader has no defined source (P5-306; D-511). A cut-out on the plates contact alone leaves the unloading siding live while a hand is in it during the manual pickup, so a pickup key switch in series with the coil is proposed (P5-315, BC-307, UNVERIFIED). PQ-301 is answered "Wait for stakeholder report" (D-583).
6. A station e-stop stops that station's motor, not the train. The owner chose station-only stops (D-509) and this is not re-asked. The remaining exposure: a person at a station can be reached by a train that the station e-stop does not stop (finger gaps of 2.5 mm to the gondola and 3.3 mm to the tower legs, H-5). P5-308 covers it with the master e-stop, the reach e-stops ES6 and ES7 and a second person; under D-580, one person within reach of a hardwired e-stop (A.2.4).
7. At full size every live run needs e-stop access, the manual pickup at about 2.30 m included (P5-315; BODC MAJOR 6); staffing as A.2.4 (D-580).
8. The wall lift's power-off hold required by D-540 can keep a trapped hand trapped, the case D-482 names (P5-303). PQ-304 (a) is chosen: D-482's detect-and-release rule with a hold that cannot trap a hand (a no-trap guard, a liftable counterweight or a release path) (D-583); not designed, parts UNVERIFIED.
9. Whatever confirms the pickup releases the next leg (P5-307). PQ-306 (a) is chosen, against Ron's advice (c) a wired CONFIRM button: the Pi keyboard, placed with a clear view of the pickup (D-574); its cable run is in A.2.2 step 10.
10. Glacier Station needs at least two Rev H boards (PA-28); riley316's latest tower holds one (P5-309).
11. No stage relies on timing to keep a train and a machine apart, as designed: every release is a sensor or a person, and every timeout ends in HOLD (P5-314).

#### A.2.7 Open questions on the beer chain

Short form. Ron's advice on each card part is given once, in the entry named in the "Advice and full entry" column, with how each option works, its pros, cons, effect on the rest of the design and D-527 status; E.2 gives one line per item. A.5.7 summarises growth for the whole full-size design.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-193 PQ-301 (SAFETY) | Unloading siding cut-out | (a) relay with plates-open, pickup key switch and ES2 contacts in series; (b) plates contact only; (c) no cut-out | E.1.4, entry Q-193 (PQ-301) | Answered "Wait for stakeholder report" (D-583); PQ-303 (a) and PQ-304 (a) chosen on the same card | No effect; the advice stands (E.1.4) |
| Q-193 PQ-305 (SAFETY) | How station holds and stop beams reach the CSB1 | (a) one isolated input board at the CSB1; (b) relay cut-outs where possible plus (a) for the beams; (c) through the Pi | D.2.8 (entry in E.1.4 points there) | Answered "Wait for stakeholder report" (D-583) | Supports the advice (D.2.8; expander support UNVERIFIED, U-302) |
| Q-196 PQ-502 (SAFETY), scope of the answer | Does D-580's one person for any testing also cover supervised delivery runs that are not tests | Not set out on a card; Ron's reading, to confirm with the owner (D-580) | A.2.4 (Ron's notes on D-580); E.1.6, entry Q-196 | Yes: one person for any testing (D-580), against Ron's advice (a) | No effect assessed: L5 already requires a stop within reach from any point on the route, added track included |

All parts named in these options are UNVERIFIED under D-527 until checked (BC-301 to BC-310).

Answered since draft 2 (no longer open): Q-193 PQ-303 (a) and PQ-304 (a), as Ron advised (D-583, decisions.md:380); Q-197 PQ-306 (a), against Ron's advice (c) (D-574, decisions.md:371); Q-196 PQ-502, one person for any testing, against Ron's advice (a) (D-580, decisions.md:377). Their effect is worked into A.2.1 to A.2.6.

### A.3 The basis of design

A basis of design states what the system must do, the rules it must meet and the figures it is sized on, before parts are chosen. KITT's basis has three parts: the delivery basis of design and its check (A.3.1), the standing owner decisions that bind every design (A.3.2), and the layout rules L1 to L22 for the full-size layout (A.3.3).

#### A.3.1 The delivery basis of design and its check

The delivery basis of design (review/delivery-basis-of-design-2026-12-22.md, cited DBOD) covers one beer order from the card tap to the person lifting the can out, on the test oval first and then the full layout: the delivery path, the route through the building, each station, the interlocks between stations and the train, power, decided and open items, and the test order (DBOD section 2; owner work list item I; D-399). It was written by Bassam for Ron's review and makes no decision. It was written before D-509 to D-554: its track lift section (5.7) is superseded by D-524; its unloader "retracted" text (section 5.5) by D-511; it names no e-stops, which D-509 and D-518 add; and each machine's power-off state is now set by D-540 (table below). Its test order builds up in three stages, each starting only when the one before is recorded as passed: each station alone on its own bench supply (D-264), then the test oval, then the full layout after the floor plan and GFCI (DBOD section 11).

Two independent checks were merged into review/delivery-bod-check-2026-12-22.md (cited BODC): 8 SAFETY, 13 MAJOR and 17 MINOR findings. Most went to the owner as cards Q-151 to Q-158 and were answered. The table gives the SAFETY findings and the MAJOR findings that shaped later decisions.

| BODC finding | Outcome |
|---|---|
| SAFETY 1 to 3: the unloader's safe state conflicts between D-267, D-425 and D-482; "retracted" does not fit the plates; "train stopped" has no source | D-511: plates open and can lowered on link loss, STOP or power loss; "retracted" means open and clear, proven by a sensor that reads not clear on a broken wire; a "not home" hold at the CSB1 or station node. "Train stopped" is still undefined (P5-306; Q-193 PQ-301, answered "Wait for stakeholder report", D-583) |
| SAFETY 4: no e-stop anywhere | D-509: an e-stop at every station and a master e-stop, none through the Pi; D-518 adds one inside the wellness room |
| SAFETY 5: a debug mode may bypass the station interlocks | D-510 (3): a station's debug mode never bypasses the hand and pinch protections |
| SAFETY 6: D-441 not cited | D-441 now applies throughout (A.3.2) |
| SAFETY 8 and MAJOR 3: uncommanded motion at power-up | D-510 (2): no station moves after power-up or RESET until the Pi has confirmed the train state. The PR #189 elevator firmware still breaks it (PA-5, P5-304) |
| MAJOR 6: the full-layout test order lacks the two-person rule and e-stop access | Still open in the test order (system-review.md:2744, I-23). The staffing rule is now one person for any testing, within reach of a hardwired e-stop (D-580; A.2.4) |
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
| D-523, D-524 (decisions.md:320, :321) | Planned for about 237 ft of main plus about 50 ft of sidings; the 237 ft is the sketch's route, not a target (owner, 03:35 UTC 2026-12-22 (20:35 Vancouver 2026-12-21, UTC-7)); rail at about 2.30 m; no track lift; the #173 wall lift stays, not integrated until tested | Heights, station designs at 2.30 m (#173 drawn at 2.40 m). Headroom is evaluated after joe-braun-FLOW's site measurements; no height is fixed before them (D-536, D-600) |
| D-527 (decisions.md:324) | Physical possibility first, for every board, supply, isolator, hub, adapter and cable | The physical audit (system-review.md:1277) and every UNVERIFIED mark |
| D-534 (decisions.md:331) | A commissioning report for the full layout, written later | Commissioning hold points (for example D-535 (3)) are recorded there |
| D-535 (decisions.md:332) | Glacier Station may run without its magnetic release links for bench testing only; the design documents include the links; they are installed before the full-layout commissioning | A hold point for the unloader before full-layout commissioning |
| D-540 (decisions.md:337) | Every machine has a passive safe state, proven with power removed | A brake, spring, weight or self-locking stage on each machine before any motor run |
| D-546, D-552 (decisions.md:343, :349) | No structural engineer for this scope; hangers, bracing and station frames sized per study section 4.6 with a written calculation reviewed by a second engineer; hazardous materials survey of the coffer finish waits for this report | Nothing fixed to the building until the calculation and the survey answer exist |
| D-553 (decisions.md:350) | Radios off on every layout board (CSB1, Rev H, BOS-1), checked at commissioning; the CSB1 KITT build is flashed later, not before first power-on; no screen-sharing server on the Pi; no service on the Pi accepts network connections ("DONT LET THE PI BECOME A SERVER": Ron's reading, to confirm) | No remote viewing; a future web ordering app must not make the Pi a server |
| D-554 (decisions.md:351) | The wellness route is a reversing section with an auto-reverser; W2 opening accepted; kitchen and wellness room first; 14 turnouts maximum | Phase 1 and the build order (A.5) |
| D-567, D-589 (decisions.md:364, :386) | Q-188, all (a): JQ-4 point contacts are microswitches on the tie-bar side; JQ-5 a block counts occupied while a turnout in it is not lined, its frog is dead or its node is silent; JQ-7 meter checks on the laid Electrofrogs with the track unpowered, then modify them; JQ-8 rename the command station's districts (for example CS-MAIN, CS-PROG) and put the turnout blocks on the main district, confirmed by Q-164 PQ-123 (a) (D-589) | Settled for the test oval; at full size JQ-8 can be followed for at most one district (A.5.4 point 1) |
| D-569 (decisions.md:366) | Proposals favour flexibility for future expansion, after safety and D-527 | A.5.7 |
| D-577 (decisions.md:374) | Q-194 answered "Wait for stakeholder report" on every part; no full-size wiring, reversing hardware or turnout placement is fixed until the report's answers | A.5.1, A.5.4, A.5.5, A.5.8 |
| D-580 (decisions.md:377) | One person for any testing (owner's words: 'revise rule to only one person required for any testing'); main CLAUDE.md changes by a wording PR approved by the owner | A.2.4; scope for supervised delivery runs to confirm |
| D-582 (decisions.md:379) | Q-195 PQ-407 (b): the test oval's boards move to phase 1 after the oval's tests pass; no new CSB1 boards are bought for phase 1 by this answer | Bench tests done before the move, or a bench board then (A.5.5 step 1) |
| D-574, D-579, D-583, D-587, D-589 (decisions.md:371, :376, :380, :384, :386) | Card answers since draft 2 on KITT LINK and unloading (Q-197), the node servo (Q-187 JQ-2), the transfer points and the wall lift (Q-193), "lined" and occupancy (Q-163), and the districts (Q-164) | Worked into A.2.2 to A.2.6, A.4.1, A.4.4 and A.4.5 |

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
| L9 | No track or support in a door swing, egress route or exit sign, or reducing headroom on a path of travel | Confirmed. Headroom waits on joe-braun-FLOW's site measurements (D-600; D-536) |
| L10 | No track or support blocks sprinkler discharge or access to serviced ceiling equipment | Confirmed |
| L11 | Every turnout, station, hatch and fixing reachable from a stepladder on open floor | Confirmed; the north passing siding's turnouts over the desks fail it (P5-408, Q-194 PQ-405) |
| L12 | Rail at about 2.30 m; unloader and wall lift to be checked for it | Confirmed, amended by D-523. The rail height check waits on joe-braun-FLOW's site measurements (D-600) |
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
| Rail height, full layout | About 2.30 m; waits on joe-braun-FLOW's site measurements (D-600) | D-523; D-536 |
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

Short form, read as A.2.7. All four cards were answered "Wait for stakeholder report" (D-533 list); no answer since draft 2 changes them.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-169 (SAFETY) | Does L1 cover the chair zone of the window desk row and the private offices; is the wellness room on every lap or on routed runs only | L1: desks and their chairs both count, or desks only. Wellness room on every lap (C1), or on routed runs only when free (C2) | E.1.5, entry Q-169 | Yes: track over the kitchen island, lounge and pool table accepted with N1 restraint and the L22 catch (D-532) | Advice unchanged: L1 is a safety rule and comes before D-569; the chair zone's effect on revision 2's north straight is UNVERIFIED; C2 does not limit growth, in this report's reading (E.1.5) |
| Q-175 (SAFETY) | Confirm the combined route as a whole and its turnout count | Confirm the combined route; confirm 12 turnouts (the card's count, amending D-396). Applied to revision 2: confirm revision 2; 14 turnouts as drawn (D-554), or 12 if PQ-405 (b) is chosen (E.1.5) | E.1.5, entry Q-175 (the card's advice and its reading on revision 2) | Yes: the oval may run over desks on its straight, and the L22 catch is required over desks (D-531). The route as a whole and the count wait (D-531 (3)); D-554 has since set 14 as the maximum on revision 2 | Revision 2 is the maximum drawn (D-554 (3)); growth is added at the far ends of the CAN chain and the districts (P5-410). The 12 of PQ-405 (b) removes a passing place (A.5.7, item 1) |
| Q-173 question 10 (SAFETY) | Is there a hazardous materials survey covering the coffer finish, needed before any anchor into the coffer slab | Survey exists (say where); no survey: arrange one before any anchor | E.1.5, entry Q-173 question 10 | Yes: no structural engineer for this scope (question 11, D-546; sizing per study 4.6 with a written calculation reviewed by a second engineer, D-552); question 13 disregarded; question 15 not rated; the base-building sprinkler layout to be obtained through joe-braun-FLOW's site material (D-546) | No effect; the advice stands (E.1.5). It is a safety gate: every anchor, later track included, waits for the answer (D-546 (1)) |
| Q-178 part 6 (MAJOR) and part 7 = JQ-6 (MINOR, J-38; the card is MAJOR) | Which board reads each BD20; the frog relay rating | 6: the nearest turnout controller, or the hut 0 Mega. 7: a frog relay rated for the district short, or keep the G5V-1 (1 A); item J's options are JQ-6 (a) the G2R-1-E with a switching rule, or (b) a heavier relay | Part 6: E.1.2, entry Q-178 part 6. Part 7: E.1.3, entry Q-178 part 7 = JQ-6 | Yes: parts 1 to 5 decided (D-541). Part 6 is consistent with Q-163 PQ-115 (a), BD20s on the turnout Megas (D-587), and settled by it in substance (this report's reading); part 6 stays open until answered (E.1.2) | Part 6: supports the advice (D.2.1, option (c)). Part 7: no effect; the advice stands (E.1.3) |

### A.4 System overview

This chapter names every component of KITT, grouped as the hardware is grouped, with its status and what is still open. Tables A.4.3 (Appendix 1) and A.4.5 are written so they can be lifted into the train's O&M manual, one manual for the test oval and the full layout with layout-specific sections (D-564 (4); Ron's reading, E, "Owner to confirm"). The software is summarised in A.4.4; the codebase is described in full in Section B (D-564 (2)).

#### A.4.1 How the parts fit together

Figure A1 (fig/A1-system-overview.svg, shown in A.1.1) shows every component and every link type on one sheet, schematic and not to scale. The physical audit's figures show the same system in more detail and are not redrawn here: review/physical-audit/power-tree.svg (OUT OF DATE in part, see List of figures) (every supply and fuse), review/physical-audit/data-links.svg (OUT OF DATE in part, see List of figures) (every data link with connector and voltage), review/physical-audit/isolation-domains.svg (where the electrical barriers are), review/physical-audit/mega-node-pinmap.svg (OUT OF DATE in part, see List of figures) (the turnout node's pins) and review/physical-audit/csb1-pins.svg (OUT OF DATE in part, see List of figures) (the command station's spare pins).

The system has six layers. Each layer talks to the next only through the links named.

1. **Authority over the track.** The command station CSB1 runs EX-RAIL and sends DCC on its outputs. A booster CSB1 repeats that signal on more districts, fed by RailSync (D-440, D-412). Each output feeds one district bus, which feeds the rails through short feeders (P5-406; D-566). The Pi sets "lined" with the D-400 expiry; there is no route c, so runs through turnouts stay supervised until a Pi-independent source exists (D-587 PQ-103 (A)).
2. **Feedback from the track.** One BD20 per block reports occupancy (D-213), read by the turnout Megas and reported on CAN, with an expiring "block clear" latch per block set by the Pi; with the Pi offline every block counts occupied and nothing runs (D-587 PQ-115 (a)). Each turnout node proves its points with two microswitches (D-395, D-567), checks its foul sensors (D-416), reads up to three RFID readers on its Serial1 to Serial3 (D-409; D-585 PQ-110 (a)) and reports on a CAN chain over Cat5e. The Pi listens to that chain through a listen-only gateway and never transmits on it (D-400). Each node takes its commands from DCC on its own district's bus, so a dead district gives it no command (D-412); a district counts live only on valid decoded DCC packets (D-589 PQ-116 (a)), and on a dead district every loco is e-stopped and that output powered off until EX-RAIL knows which loco is in which district (D-589 PQ-117 (b)). The node keeps the Peco over-centre spring and powers its servo only during a move (D-579 JQ-2 (a)).
3. **The Pi and its links.** The Raspberry Pi 5 (D-401) reaches the command station, the CAN gateway, the hut 0 Mega on the oval and BOS-1 over USB, each through its own USB isolator (D-267, D-327, D-400 (3), D-503). It reaches each Rev H station board through a USB-to-serial adapter to the board's isolated J5 connector (D-333, D-545). At full size the stations are 7.7 to 10.9 m from the enclosure by route, beyond one 5 m USB segment, so a station hub with an active repeater or a station bus is needed (PA-16; Q-184). Those distances wait on joe-braun-FLOW's site measurements (D-600).
4. **Delivery stations.** BOS-1, the fridge, the beer elevator, Glacier Station, the wall lift and two wellness room hatches, each on its own 24 V supply (5 V for BOS-1) with its own board (D-242, D-344).
5. **Power.** Mains through GFCI protection on the full layout (D-451) feeds the floating CSB1 supplies, the 12 V node supplies, the 24 V station supplies and the Pi's 27 W supply. No board takes power from the Pi (D-242).
6. **Stops.** The master e-stop drops track and station power; each station e-stop removes that station's motor power through a station relay into the Rev H J2 (motor supply) and J6 (STOP input); none runs through the Pi (D-509, PA-30). KITT LINK shows the e-stop states for indication only: station states from each Rev H's existing J6 input over J5, and a status contact on the master stop and on the track power stop (D-574 PQ-501 (a); status contact parts UNVERIFIED, HW-6). The D-506 cut-out keeps the loading siding dead while the elevator cart is off the bottom; it is decided, its relay and drive are not designed, and the elevator bottom switch cannot drive it (SA-47, L-67, PA-8). The latching track power stop and the Pi-alive expiry are decided (D-441) and not built.

The physical audit (system-review.md:1277, 64 parts, 123 links, 60 findings of which 13 SAFETY) found the Pi's isolated USB links, the CAN chain, the turnout node's pin count, the Rev H J5 pinout and the BOS-1 perfboard link physically possible as drawn, and found these not possible as drawn: no servo supply and a keep-alive switch that cannot switch the servo (PA-3; D-579 now needs the servo supply switched per move); eight unloader inputs on a five-input board (PA-28); the elevator bottom switch driving the D-506 relay (L-67); BOS-1 board v1, whose v1.1 design D-311 approved (PA-33); route c with the 8874 shield fitted (PA-25; route c is not used, D-587); USB at full-size distances on one segment (PA-16); a Pi on a 3 A supply and a bus-powered hub (PA-15); a USB-C lead from a Rev H controller to the Pi or a hub (PA-7); and the command station's district detectors, which have no 5 V supply (PA-26). It also found these unsafe as drawn, each needing a change before power: a stop that cuts the CSB1 DC input does not latch (PA-1); the booster can draw about 10 A through a 5 A jack (PA-2); cutting Rev H motor power removes holding torque (PA-4); the elevator firmware moves the cart at every power-up (PA-5); a Rev H J5 lead fits the motor connector J3 (PA-6); and break-beams read clear on a broken wire (PA-9) (system-review.md:1304-1310). Those items appear as NOT DEFINED or PROPOSED below, and the unsafe findings are treated in C.2.7 (power) and C.4 (fail-safes).

#### A.4.2 Status used in this register

| Status | Meaning |
|---|---|
| DECIDED | An owner decision (D-id) fixes the part or arrangement. It may still be unbought, unbuilt and unpowered. For software, the code is on main 01e24ed; that does not mean it is complete or safe to arm |
| PROPOSED | A review or design proposes it; an owner card is open or the item has not yet been put to the owner |
| NOT DEFINED | No part, design or method is chosen. Where a decision requires the item but names no part or method, the item is NOT DEFINED and the decision is given as its basis |

The 102 register items by status, from the rows of Appendix 1: 41 DECIDED, 23 PROPOSED, 38 NOT DEFINED. Figure A3 (fig/A3-status-map.svg) is drawn at draft 2's counts (39, 25, 38; OUT OF DATE in part, see List of figures); since then SA-29 (D-587) and SA-31 (D-585, D-584) are DECIDED, because the answer fixes the arrangement. SA-01 to SA-92 keep their first-draft numbers; SA-93 to SA-102 were added at the check so that every component in Figure A1 has a row, and sit in their groups. Where an owner answer since draft 2 chooses a method for a NOT DEFINED item (SA-07, SA-19, SA-36, SA-45), A.4.5 names the decision and the item stays NOT DEFINED until its part or design is chosen.

![Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22)](fig/A3-status-map.svg)

*Figure A3. Status map: every KITT component by DECIDED, PROPOSED or NOT DEFINED (test oval and full size, paper only, 2026-12-22). File: fig/A3-status-map.svg.*

#### A.4.3 Component register

The full register is Appendix 1: 102 rows (SA-01 to SA-102), one per component or design item shown in Figure A1, grouped as in Figure A1, each with its status, the decision, finding or card the status rests on, and what is still open. Register entries whose growth limit is stated in a source have an "Expansion" note there; A.5.7 summarises those limits for the whole full-size design. The counts below are taken from the rows of Appendix 1.

| Group in Appendix 1 | DECIDED | PROPOSED | NOT DEFINED | Rows |
|---|---|---|---|---|
| Command and track power | 4 | 6 | 4 | 14 |
| Turnout nodes and other node boards | 11 | 4 | 2 | 17 |
| Detection and RFID | 5 | 0 | 4 | 9 |
| Stations and machines | 6 | 2 | 8 | 16 |
| Pi and its links | 4 | 2 | 4 | 10 |
| Enclosures | 1 | 3 | 1 | 5 |
| Power supplies | 0 | 1 | 6 | 7 |
| E-stops and stops | 4 | 2 | 4 | 10 |
| Software (state on main 01e24ed) | 6 | 3 | 5 | 14 |
| Total | 41 | 23 | 38 | 102 |

What the reader needs from the register (computed from the rows):

1. The NOT DEFINED items are concentrated in the power supplies (6 of 7 rows) and the stations and machines (8 of 16 rows). All 38 are listed in the body, with what must be defined, in A.4.5.
2. The open questions on the components are in A.4.6 (short form) and in the register E.1.
3. A DECIDED status means an owner decision fixes the part or arrangement; it may still be unbought, unbuilt and unpowered (A.4.2).

#### A.4.4 Software at a glance

The software runs in three places. The table gives, for each, the code on main and its safety role. The table was read at 01e24ed; main is now at 2c4fc6d after the Cirkitt and data merges listed below. Between the two, the KITT LINK files change only for Cirkitt: link_admin.py and link_monitor_gui.py show the Cirkitt tab in developer mode and refuse its file output in a remote session (#252), link_monitor.py changes the help text of `--cirkitt-preview`, and link_system.py adds two Cirkitt data fields (#242) (git diff 01e24ed 2c4fc6d), so the KITT LINK statements stand; whether the Cirkitt statements still hold at 2c4fc6d is UNVERIFIED (settled by reading Cirkitt on main against system-review.md:3643).

| Where it runs | What | Code on main 01e24ed | Safety role |
|---|---|---|---|
| Command station CSB1 (ESP32) | DCC-EX CommandStation firmware with KITT's EX-RAIL sketch: legs, routes, turnout commands, stop beams, timeouts, latch expiry, Pi-alive expiry | kitt/ex-csb1/myAutomation.ino, myConfig.h; candidate oval sketch kitt/layouts/oval-4x8/myAutomation.ino | The only authority for motion (D-001). Leg routes, the booster script and the D-441 expiry are not written (BDR:144-151; P5-110) |
| Raspberry Pi | KITT LINK (viewer, orders, users, Cirkitt tab, in developer mode only since #252, D-604), the port owners (supervised lap and drive, dispatcher, programming reader), the order queue, the occupancy engine, Cirkitt | services/pi_services/ (link_*.py, kitt_*.py, supervised_*.py, dispatcher.py, beer_orders.py, cirkitt_*.py); data in services/data/, never in git (D-005) | Decides when the next step may start; never a stop path (D-509; CLAUDE.md:75). There is no remote access to the Pi (D-544, D-553 (3)); a remote session, if one were opened, is view only (D-497; remote_session.py). One owner per serial port (D-002) |
| Boards | Hut 0 Mega (firmware/arduino/kitt_mega); elevator firmware written for Rev G and BOS-1 firmware (PR #189, open at 681375a), with no Rev H firmware; turnout node firmware (none); old drafts on main for the elevator, the fridge, an RFID reader and the dropped track lift (firmware/elevator_controller, fridge_controller, rfid_reader, lift_controller) | As listed | Each board must reach its own safe state when the Pi falls silent (D-545 (2)). No turnout node firmware exists. The old elevator and fridge drafts on main fail unsafe and the fridge draft names Wi-Fi (P5-42); the old track lift controller fails unsafe (D-435) and the track lift is dropped (D-524) |

KITT LINK on main is a read-only window with a front desk: it shows the CSB1 and hut 0 Mega traffic, the track plan, sensors, occupancy and the HALT latch; it places orders, keeps users, totals and backups, starts and stops the supervised lap and opens the Throttle window; it never opens a serial port (system-review.md:3636). It knows two links, the CSB1 and the hut 0 Mega, and cannot yet show the CAN gateway, the Rev H links, BOS-1, any lined latch, any district state or any e-stop (system-review.md:3638; P5-504, P5-506, P5-507). The owner decided the work before the test oval's first live run (D-574 PQ-503 (a)): the nine Phase 2 KITT LINK safety fixes (S39, S46 to S50, S54 to S56), none of them on main, plus the link registry, the latch display and the core Alarms tab; and KITT LINK shows e-stop states for indication only (PQ-501 (a); A.4.1 layer 6). The Throttle is not armed and no live run starts before that work lands (P5-503).

Cirkitt on main, as read at 01e24ed, reads the pre-fault single-CSB1 test track and cannot check any part of the decided test oval; its D-527 checks (connectors, logic levels, isolation, port budgets, bus lengths) are not built (system-review.md:3643; P5-511, P5-512). The open Cirkitt PR stack is managed under D-537. Since draft 2 the Cirkitt PRs of the D-537 approval order have merged (D-603), and #252, #246 and #247 after them, each at the head the owner approved, or for #246 Ron approved under D-605 (D-606): #243 S60 and #242 S58 (D-591); #248 C45 (D-595); #251, a Pi USB path shares the Pi ground, and #244 S59 (D-597); #250 S61, check thresholds as settings with the loose-side hard limits of Q-192 (a) and the ranges of D-557 (D-578; B.5.5) (D-603); #252 C49, the Cirkitt tab only in developer mode (D-574 PQ-504 (a)), with remote sessions refused Save, Export patch and Build Export (D-604); #246 C46 (D-607); #247 C52 (D-610). #92, #93 and #245 merged earlier (D-570, D-575); #93 (Cirkitt Designer LIVE panel, read only) merged from head 0a186a8 as c5683a6 after its round 2 fixed N1 (a stale current shown green) and N2 (a frozen view), with N2's GUI side UNVERIFIED at runtime (review/pr93-245-review-2026-12-22.md:59-60). Each merge was checked on GitHub, as its decision row records. S58, S59 and S61 add five CANNOT CHECK rows that name missing facts (system-review.md:3643). #249 (C48) conflicts with main and is being rebuilt as a new PR from main (D-607). The owner asked for as much Cirkitt work as possible (D-612): follow-up PRs for mains identification and an ERC voltage-domain check (from the #244 record), the C48 rebuild, the #94 Test panel rework, the #96, #98 and #120 salvage into two PRs, and the encoding fix for two link_admin tests that fail on Windows (D-604), each through review and approval under D-605 (the owner's for SAFETY and MAJOR) and Bassam II's queue (D-599); #127 (KITT LINK System tab) and #97 stay as D-537 set them. Merged after 2c4fc6d (listed, not re-read; B.5.4): #257, the SAFETY regulator heat and back-feed check (D-618); #266, docs (D-619); #260, the wiring data salvaged from #96 and #98 (D-620); #255, the C48 rebuild (D-621); #262, three small fixes (D-622); #258, SAFETY, R-12, the Mega's port from one by-id setting, the name UNVERIFIED until read on the new Pi (D-623); #259, the encoding fix (D-624). #96 and #98 are closed (D-617).

Signals: the CROR signals task (T-cror-signals, D-245) runs in a dedicated session from the 01:30 UTC 2026-12-23 (18:30 Vancouver 2026-12-22, UTC-7) usage reset (D-611): the CROR 400-series summary, one light configuration per signal location, the aspect logic (stale or unknown is Stop; D-228; route locking), aspects sent as DCC signal packets from the CSB1 to the turnout controller (D-320), then code and tests in small PRs. The work cites the CROR, version of January 28, 2025 (D-614, which amends D-245's 2022-2023 edition). Its PRs are open and in review: #263 (MAJOR, docs), #264 (SAFETY, aspect model) and #265 (layout). Ron XXI's review found the first Q1 premise wrong: the CROR has one-lamp short-mast forms of 431, 435 and 438, so the lamp count question is D-245's 27 lamps per turnout against D-396's 12, with each one-head signal needing an A plate. Q9 (SAFETY): D-581 (b) cannot be met with a signal on every turnout leg; the options are a second DCC-presence input per controller (UNVERIFIED) or EX-RAIL proving the far district from D-440's CSB1-side district detectors. The owner questions Q1 to Q12 are in #263 section 5.5 (E.3 item 17). It touches no power or hardware (D-215). The lamp driver (KQ-1) waits for this report (D-585), so the signal pins and drivers stay open; installation follows the layouts (D-611).

The repository layout, for orientation: services/ (Pi programs), kitt/ (command station sketch, layouts, locos, routes), firmware/ (board firmware), hardware/ (parts, wiring files, bills of materials, 3D models), docs/ (design and safety documents), tests/, webapp/ and deploy/. Section B explains each part, how they talk and how to run and test them.

#### A.4.5 Every component not yet defined (D-525)

The register items with status NOT DEFINED are listed here in one place, as D-525 asks. Where an owner answer since draft 2 chooses the method, the Basis column names it; the part or design is still to be chosen.

| # | SA | Component | Group | What must be defined | Basis |
|---|---|---|---|---|---|
| 1 | SA-04 | CSB1 DC supplies (floating) | Command and track power | Model, voltage (14 to 16 V advised) and rating not chosen | P-13; P5-19; PA-2 |
| 2 | SA-07 | Booster trip latch and restore | Command and track power | Nothing latches or reports a booster trip yet. Restore is chosen: the booster's own reset button, the script holding outputs off until then (bench check, else (a); A.2.4) | D-441; P5-110; Q-164 PQ-104 (b) (D-589) |
| 3 | SA-08 | District presence detectors (CSB1 side) | Command and track power | 6N137 per district required; no 5 V source; not on any BOM. A district counts live only on valid decoded DCC packets (PQ-116 (a)) | D-440; P-14; P5-32; D-589 |
| 4 | SA-09 | PROG changeover switch | Command and track power | Part, DC rating, break-before-make | P5-413; U-417 |
| 5 | SA-19 | Servo supply and keep-alive switch | Turnout nodes and other node boards | 2N7000 cannot switch the servo; no servo regulator chosen. JQ-2 (a): the Peco spring holds the blades and the servo supply is switched per move; the switching part and its pin are UNVERIFIED (D-527 check before the build) | PA-3; J-1, J-5; Q-187 JQ-2 (a) (D-579) |
| 6 | SA-20 | Brown-out protection | Turnout nodes and other node boards | Method not chosen | J-2; JQ-3 on Q-187 (card open) |
| 7 | SA-32 | Full-size readers and reader nodes | Detection and RFID | Count 5 to 20 in phase 1; board and position | PQ-112 on Q-167 (D-547); JQ-10 |
| 8 | SA-34 | Stop-beam path to a CSB1 input | Detection and RFID | 6 to 8 inputs against about 5 free pins (to recompute after D-587, A.2.6 item 1); no isolation | P5-301; BC-301; PQ-305 on Q-193 (Wait, D-583) |
| 9 | SA-35 | Block lights 2 to 4 data at full size | Detection and RFID | Pi cannot send on the CAN chain (D-400 (2)) | P5-420; PQ-408 on Q-195 (Wait, D-582) |
| 10 | SA-36 | Car-present check at the elevator top | Detection and RFID | Input only with the JP3 change or another board. PQ-303 (a): a hardwired in-place check and a catch; parts UNVERIFIED | P5-302; BC-304; Q-193 PQ-303 (a) (D-583) |
| 11 | SA-38 | BOS-1 board v1 (design approved, D-311) | Stations and machines | Design approved but not physically possible as drawn: sockets mirrored, cannot run behind its isolator (PA-33, audited on the PR #189 pcb_v1 files; that these are the v1.1 revision is UNVERIFIED); a corrected board is NOT DEFINED | D-311 (v1.1 design approved, not ordered); PA-33 |
| 12 | SA-43 | Glacier Station second board | Stations and machines | 8 inputs needed on a 5-input board; tower holds one | PA-28; BC-310; P5-309 |
| 13 | SA-45 | Wall lift hold and hand-clear sensor | Stations and machines | Brake or self-locking stage; S6 fails clear. PQ-304 (a): D-482 detect and release, with a hold that cannot trap a hand; parts UNVERIFIED | P5-303; Q-193 PQ-304 (a) (D-583); I-15 |
| 14 | SA-46 | Wellness room hatches 1 and 2 | Stations and machines | Command path, power-loss state, board. Positions wait on joe-braun-FLOW's site measurements (D-600) | D-502 (R-wall-hatch); P-47 |
| 15 | SA-47 | Loading cut-out relay and its drive (D-506) | Stations and machines | Cut-out decided; relay, coil supply, second pole and welded-contact detection not chosen; drive from the elevator bottom switch not possible as drawn (L-67) and a common cause with IN1 (PA-8) | D-506; P-48, L-67, L-94, PA-8; BC-306 |
| 16 | SA-49 | Can retention on the car | Stations and machines | Not designed | P5-302 |
| 17 | SA-50 | L22 derailment catch | Stations and machines | Required over desks, kitchen island, lounge, pool table; design open | D-531, D-532; study rule L22 |
| 18 | SA-56 | Full-size machine links (H2 or station bus) | Pi and its links | Stations 7.7 to 10.9 m from E1; waits on joe-braun-FLOW's site measurements (D-600) | PA-16; PAQ-6 on Q-184 |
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
9. Node 12 V supplies, count and position (SA-18; Q-187 JQ-1, Q-195 PQ-406).
10. Huts sized for the item J node (SA-26; P5-412), bought after all phases (D-246).
11. The NEMA 17 motors on hand: model, rated current and coil pairing unknown (P-38).
12. The reversing district's equipment, if the bench race fails and a separate auto-reverser board is needed (SA-06; U-404).
13. Status contacts on the master stop and the track power stop for KITT LINK's e-stop indication (D-574 PQ-501 (a); HW-6, UNVERIFIED).
14. The Pi keyboard's USB run to the pickup at full size, within USB limits or with a powered extension, never wireless (D-574 PQ-306 (a); UNVERIFIED; waits on joe-braun-FLOW's site measurements, D-600).

**Expansion (D-569).** Where the size of a part not yet chosen sets the growth headroom (hub H1 ports, the number and position of node supplies, the master relay's DC contacts, the enclosure's space and heat allowance), the limit is in the register note of that item (A.4.3, Appendix 1) and in A.5.7. Choosing these parts with spare capacity is the expansion-friendly form; none of them is priced in the sources read.

#### A.4.6 Open questions on the components

Short form, read as A.2.7. The first draft's note on PQ-111 and PQ-110 (the card's first advice against the current advice) is kept in the entries named. Only the parts still open are listed; the parts answered since draft 2 follow the table.

| Card | Question | Options (short) | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-162 PQ-118 (SAFETY) | Wired keyboard and mouse at the Pi, Pi Bluetooth off | (a) wired, Bluetooth off (about $20 to $30 CAD); or (b) a wireless set | E.1.6, entry Q-162 (PQ-118) | Yes: Wi-Fi client only, no SSH (D-544); radios off on every layout board, no screen sharing and no network listener on the Pi (D-553 (1), (3), (4)). At full size the keyboard also confirms unloading (D-574 PQ-306 (a); A.2.2 step 10) | No effect; the advice stands (E.1.6) |
| Q-164 PQ-111 (MAJOR) | Where RailSync comes from | As Q-183 PAQ-2 | D.2.3 (entry in E.1.1 points there) | Yes: answered "Wait for stakeholder report" (D-589); PQ-104 (b), PQ-116 (a), PQ-117 (b) and PQ-123 (a) chosen on the same card | Supports PAQ-2 (b) on the oval; at full size grow by an added CSB1 booster per two districts, not PAQ-2 (b) (D.2.3) |
| Q-165 KQ-1 (SAFETY card) | Lamp driver on each turnout Mega (item K) | Keep the TBD62083APG, or a MAX7219 or MAX7221 | E.1.3, entry Q-165 (PQ-108, PQ-121, KQ-1) | Yes: answered "Wait for stakeholder report" (D-585); PQ-108 (a), PQ-110 (a) and PQ-121 (a) chosen. The CROR signals task leaves pins and drivers open until KQ-1 (D-611) | No effect; the advice stands (E.1.3) |
| Q-167 PQ-112 (MAJOR) | Full-layout readers: reader controllers on CAN, or readers on the nearest turnout node | (a) reader nodes on CAN; (b) nearest turnout node | D.2.6 (entry in E.1.3 points there) | Yes: RFID bench lot first (D-547), widened by D-584 (JQ-11 (a)); PQ-114 after Phase 5 | Supports the advice (D.2.6) |
| Q-180 (SAFETY, urgent) | Rev H J5 and J3 are the same connector part (PA-6) | (a) change J5 if the order can still change; (b) keep the boards and control the leads; (c) as (b) plus the station hub behind one more isolator | E.1.4, entry Q-180 (PAQ-7) | No (D-551). No Rev H order is recorded (finances.md F-9) | Advice unchanged (E.1.4); (c) adds a hub tier against the five-tier limit (U-18, UNVERIFIED) |
| Q-181 (SAFETY) | How the track power stop latches; as drawn, cutting a CSB1's DC input does not keep track power off on release (PA-1) | (a) latching relay with a DC contact in each CSB1 J201 lead, manual reset, VBUS-open USB lead, KITT firmware build with no retry after overload; (b) as (a) with stock firmware; (c) cut the rail feeds instead | C.3.1 (PAQ-1, system-review.md:1800; entry in E.1.1 points there) | No | Advice unchanged; a relay with a spare DC pole leaves room for a fourth CSB1 (C.3.1) |
| Q-183 (MAJOR; JQ-18 SAFETY) | RailSync source, turnout readers, Mega or Nano, per turnout or per pair | PAQ-2, PAQ-3, PAQ-4; JQ-17, JQ-18 | PAQ-2: D.2.3; PAQ-3: D.2.6; PAQ-4 = JQ-17 and JQ-18: E.1.3, entry Q-183 (PAQ-4) = JQ-17, and JQ-18 | Yes: PAQ-3 (oval readers) is settled in substance by Q-165 PQ-110 (a) (D-585; this report's reading, not confirmed by the owner, D.2.6); the full-size readers are Q-167 PQ-112. D-539 asks for the Nano against Mega evaluation and one controller per turnout against one per pair, each with its D-527 check; item J's JQ-17 and JQ-18, with costs and the Nano R4's UNVERIFIED libraries, are in E.1.3 (system-review.md:2534-2550). D-408 stays the working assumption | Advice unchanged: the Mega leaves 15 to 19 pins spare per node and the Nano R4 none (E.1.3) |
| Q-184 (MAJOR) | Full-size machine links and the cable route into the wellness room | Links (a) hub H2 and repeater, (b) enclosure in the pool table room (E2), (c) station bus, (d) enclosure in the arrival area (E3); wellness (a) through the hatch frames, (b) a sealed sleeve, (c) no device inside | Links (PAQ-6): D.2.7; wellness (PAQ-8): E.1.4, entry Q-184 (PAQ-6, PAQ-8) | No. Link lengths wait on joe-braun-FLOW's site measurements (D-600) | Advice unchanged; D-569 adds a provision: keep the raceway route along the track for the station bus (study section 8 item 7, study:761; A.5.7, item 4) |
| Q-187 JQ-1, JQ-3 (SAFETY, card open) | Turnout node supply and brown-out | Per part | JQ-1: C.3.2; JQ-3: E.1.3, entry Q-187 (JQ-1, JQ-2, JQ-3) | Yes: JQ-2 (a), as Ron advised (D-579); JQ-1 and JQ-3 not picked, so the card stays open for them (handoff/ron.md:125) | Advice unchanged: on the oval growth favours JQ-1 (b) or (c) over (a) (C.3.2); JQ-3 is per node |
| Q-189 JQ-14, JQ-15, JQ-16 (MAJOR) | CAN cable pinout, CAN link spec, isolated CAN supply | Per part | JQ-14: D.2.4; JQ-15: D.2.5; JQ-16: E.1.3, entry Q-189 (JQ-11 to JQ-16) | Yes: answered "Wait for stakeholder report" (D-584); JQ-11 (a) and JQ-13 (a) as Ron advised, JQ-12 (b) against Ron's advice (a) | JQ-15: the node id field uses six straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), sized in D.2.5 from the CAN length-limited node count, for 17 to 22 nodes plus growth; the six Mega pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn. The chain is extended only at its far end (D.2.4; P5-410) |

Answered since draft 2 (no longer open): Q-163 PQ-103 (A) and PQ-115 (a), as Ron advised; Q-163 fully answered (D-587, decisions.md:384). Q-164 PQ-104 (b), PQ-116 (a), PQ-117 (b), PQ-123 (a), as Ron advised (D-589, decisions.md:386); PQ-123 (a) confirms D-567 JQ-8 (a). Q-165 PQ-108 (a), PQ-110 (a), PQ-121 (a), as Ron advised (D-585, decisions.md:382); PQ-110 (a) limits a node to three readers and no other serial device, its Serial1 to Serial3 pins are UNVERIFIED free until mega-node-pinmap is redrawn, and the TBD62083 pull-down check stays open until its datasheet is read. Q-166 PQ-120 (b), as Ron advised, so Q-166 is fully answered (PQ-109 D-548, PQ-119 D-555, PQ-120 D-581); the signal heads are physical model signals beside the track, driven by the turnout node, which people obey and trains do not (Q-166 card, updated 07:57 UTC (00:57 Vancouver, UTC-7)), in answer to the owner's question (D-555); the fuller answer in elaborations/Q-166 was not read for this section (UNVERIFIED); fallback (a) comes back as a new card where a gap cannot be placed so; each new full-size district boundary is placed against its heads the same way (D-581, decisions.md:378). Q-187 JQ-2 (a) (D-579). Q-189 JQ-11 (a), JQ-12 (b) against Ron's advice (a), and JQ-13 (a) (D-584, decisions.md:381; Ron's notes on JQ-12 (b) in E.1.3).

Q-170 (screen and enclosure positions), Q-190, Q-194 and Q-195 are in A.5.8. Q-193 and Q-196 are in A.2.7. Q-192 (SAFETY, Cirkitt check settings) was answered (a) (D-578) and #250 has merged (D-603); it is set out in B.5.5. The power and communication options are set out with their pros, cons and effects in C.3 (power) and D.2 (communications). The only card still open on the dashboard is SAFETY Q-187, for JQ-1 and JQ-3 (handoff/ron.md:125). Every card and part answered "Wait for stakeholder report" is shown as an open question with its partial answers in the short-form tables of this section, in the register E.1 and in the one-line summary E.2 (D-526, D-533); the scope of D-580 (Q-196) is also open (A.2.4).

### A.5 The full-size layout and the build order

#### A.5.1 The route

The study's working drawing is the combined route, revision 2 (review/full-size-layout-study-2026-12-22.md section 6.3b; D-528). The owner has not confirmed the route as a whole (D-531 (3); Q-175, A.3.5); D-554 settled the reversing section, the W2 opening, the 14-turnout maximum and the kitchen and wellness room part first. No full-size wiring, reversing hardware or turnout placement is fixed until this report's answers (D-577). The route joins the inner loop of candidate C2, the wellness room route and the pool table room stations to an oval drawn like the owner's sketch:

- a north straight running east to the east wall, over the south desk row of the workstation pods between grids 2 and 5, which the owner allows on the straight section with the L22 catch (D-531);
- an east leg about 1.4 ft inside the east wall, with the loading and unloading sidings on its room side in the pool table room;
- a south leg west through a new opening in the kitchen wall W2 (accepted, D-554 (2)) to the arrival leg, and an inner west leg on the kitchen side of W2;
- the arrival leg, the sketch's south straight and a U-turn at the west end;
- the wellness room route, which leaves the north straight, passes through hatch 1 and the wellness room and hatch 2, and joins the east leg. Its junction faces westbound, so the route is a reversing section with an auto-reverser (D-554 (1)).

About 255 ft of main, about 35 ft of passing sidings, and 14 turnouts at maximum build-out: six junctions (T-A, T-W, T-L, T-E, T-S, T-J), two for the loading siding, two for the unloading siding and four for two passing sidings (study 6.3b). Figure: review/full-size-layout-study/fig8-combined.svg. The study's other candidates (S, the sketch shifted off the desks; C1; C2; C3) stay in the study as options for this report, compared in study section 6.4a. The lengths are from the preliminary floor plan (D-519) and wait on joe-braun-FLOW's site measurements (D-600).

The stations stand in the pool table room: loading (fridge and elevator) on the east leg, and unloading (Glacier Station, the #173 wall lift, the pickup and BOS-1) beside it. With the main about 1.4 ft from the east wall, the stations stand on the room side of their sidings or reach across the main; the station designs (#172, #173) set which (study 6.3b; P5-309). Station and hatch positions wait on joe-braun-FLOW's site measurements (D-600).

#### A.5.2 What changes from the test oval

| Item | Test oval | Phase 1 (kitchen and wellness room) | Full build-out |
|---|---|---|---|
| Main track | 4 ft by 8 ft oval | About 121 ft | About 255 ft, plus about 35 ft of passing sidings |
| Turnouts | 4 | 6, or 8 with T-W and T-S laid (Q-190, open) | 14 maximum |
| Reversing sections | None | 1 (wellness route) | 1 |
| Power districts | 3 plus PROG | 3 (PD-1, PD-2, PD-3) | 5 |
| CSB1 boards | 2 | 2, the oval's two, moved after the oval's tests pass (D-582 PQ-407 (b)) | 3 |
| Blocks and BD20 | 6 | 10 | 20 |
| RFID readers | 12 | 5 to 20 | 10 to 40 |
| CAN nodes in all | 4 | 8 to 11; the oval's 4 node Megas move under PQ-407 (b) (D-582) | 17 to 22 |
| CAN chain, installed | 5 to 7 m | About 28 m | About 64 to 71 m |
| 12 V node load, worst case | About 58.7 W | About 99 to 133 W | About 221 to 247 W |
| E-stops | None required (A.1.2) | ES1 to ES5 and the master | ES1 to ES7 or more and the master |
| GFCI | Not required before first power | Required | Required |
| Pi to machines | Within about 2 m | 7.7 to 10.9 m by route | Same |
| Supervision | One person | One person for any testing (D-580), within reach of a hardwired e-stop, announced live tests (A.2.4) | Same |

Source: system-review.md:3051-3074 (step 4, "What changes from the test oval"), with its bases, and the decisions named. The full-size lengths and distances wait on joe-braun-FLOW's site measurements (D-600).

#### A.5.3 Phase 1 first

The owner set the kitchen and wellness room part as the first build and 14 turnouts as the maximum (D-554 (3), decisions.md:351). Phase 1 is the inner loop (about 76 ft) and the wellness route (about 46 ft), about 121 ft of main, with the loading and unloading sidings, both stations, both hatches and ES1 to ES5 with the master e-stop. No track passes over desks in phase 1 (study 6.3c). Figure: review/full-size-layout-study/fig9-phase1.svg (draws case (a), 6 turnouts, of the open Q-190 only; see List of figures); phase 1 wiring with the reversing section: review/phase5-steps-3-5/step4-phase1-wiring.svg.

Open question, Q-190 (MAJOR): lay 6 turnouts or 8 in phase 1.

- (a) 6 turnouts: T-L, T-E and the four station siding turnouts. T-W and T-S, where the later main joins the inner loop, are added later by cutting into soldered track. With 6, three phase 1 BD20s have no reading node and a monitor node M-PD1 is needed (system-review.md:3152).
- (b) 8 turnouts: T-W and T-S laid now, held fixed in one position with the frog isolated and dead until each has its own node (D-387), so they cannot be thrown and cannot feed a short. Adds two turnouts now; their nodes can wait.
- Ron's advice: (b), because cutting two turnouts into a laid, soldered loop later is more work and more risk than laying them now. The full entry is E.1.5, entry Q-190.
- **Expansion (D-569).** Supports the advice: under (b) T-W and T-S are already in the track, so growth starts from the ends without lifting the soldered loop; under (a) M-PD1 costs about $94.66 CAD (system-review.md:3268) and T-W and T-S are cut in when stage A or B starts (E.1.5; questions.md:20).
- State: answered "Wait for stakeholder report", confirmed at 20:42 UTC (13:42 Vancouver, UTC-7) (D-568, decisions.md:365), so an open question here under D-533. The owner's earlier row for (b) at 20:14:24 UTC (13:14 Vancouver, UTC-7) is superseded and shown only as a partial lean to (b). Phase 5 step 4 keeps both cases.

The order of the later stages is not recorded: stage A (north straight west of T-W, T-A, the north passing siding, the U-turn) and stage B (the arrival leg, the W2 opening, T-J, the south straight and the south passing siding). Stage B depends on the W2 opening, settled at the design stage (D-554 (2); system-review.md:3076-3084).

#### A.5.4 Power districts

The test oval's arrangement scales to five power districts, each gapped in both rails, each fed by one unbranched 14 AWG bus with every DCC tap at its far end (D-412; P5-403). This is a first-pass proposal from Phase 5 step 4 (system-review.md:3086-3109); no full-size wiring is fixed until this report's answers (D-577). Figure: review/phase5-steps-3-5/step4-districts-and-buses.svg.

| District | CSB1 output | Extent | Phase |
|---|---|---|---|
| PD-1 | Booster 1, output A | Inner loop except the station segment | 1 |
| PD-2 | Command station, output B, in MAIN_AUTO (reverses itself) | Wellness route between gaps G1 and G2, about 34 ft | 1 |
| PD-3 | Booster 1, output B | East leg station segment, both station sidings, the D-506 cut-out | 1 |
| PD-4 | Booster 2, output A | North straight west of T-W, T-A, north passing siding, U-turn | A |
| PD-5 | Booster 2, output B | Arrival leg, south straight, south passing siding, south leg west of T-S | B |
| RailSync | Command station, output A (never auto-reversing) | Feed to every booster inside the enclosure | 1 |

Points from step 4 that bear on the whole plan:

1. Every turnout is on a booster output. Under J-7 no turnout block is powered in a booster district until the booster trip is latched, reported and restored (P5-110), because the DRV8874 retries a frog short every 2 ms. The P5-110 fix is a gate before any turnout block is powered (P5-406). D-567 (JQ-8 (a), 20:17 UTC (13:17 Vancouver, UTC-7)), confirmed by Q-164 PQ-123 (a) (D-589), puts the test oval's turnout blocks on the command station's main district. At full size this can be followed for at most one district (PD-1 or PD-3 on the command station, and only with PAQ-2 (b) at the P5-127 cost); every other turnout stays on a booster output behind the P5-110 gate (system-review.md:3037, :3108). The owner is asked to accept this departure or choose another district plan (A.5.8).
2. A CSB1 output can reverse its own polarity in CommandStation-EX 5.6.6 (MAIN_AUTO), but the whole output inverts, the firmware boots that output as PROG, and the reversal must beat the neighbouring district's 5 ms trip. A bench gate comes before any train enters the wellness route (P5-401, P5-402; Q-194 PQ-401, answered "Wait for stakeholder report", D-577).
3. The reversing section has no turnout node, so nothing proves PD-2 live; a dead PD-2 reads clear with a train standing in a hatch opening. A monitor node at the far end of its unbranched bus is proposed (P5-403; Q-194 PQ-403, Wait, D-577).
4. The section is about 34 ft (10.4 m) between gaps. No train length is recorded, so whether every train fits is UNVERIFIED (P5-404); the position of gap G1 under the north duct band is UNVERIFIED (U-422) and waits on joe-braun-FLOW's site measurements (D-600).
5. Phase 1 uses all four outputs of two CSB1 boards; full build-out uses all six of three. Growth beyond that (D-501) needs a fourth CSB1 or an 8874 shield (P5-406; Q-195 PQ-402, Wait, D-582).
6. Cable lengths fit every bus except USB to the stations: CAN about 28 m in phase 1 and 64 to 71 m at full build-out against 168 m or more allowed; district buses 12 to 31 m on 14 AWG; USB to the stations 7.7 to 10.9 m against one 5 m segment (system-review.md:3200-3218; Q-184). The cable runs at full size wait on joe-braun-FLOW's site measurements (D-600).

**Expansion (D-569).** Growth does not change the plan. Spare outputs, added district buses and monitor nodes, the 41 m coin-test margin, track current (UNVERIFIED) and the 5 A rule for the BD20 are set out once, in A.5.7.

#### A.5.5 Build order

Proposed by Phase 5 step 4 within D-554 (system-review.md:3240-3252), with the owner's answers since:

1. Gates before anything is ordered for the full layout: this report and the owner's answers on it (D-550; no full-size wiring, reversing hardware or turnout placement fixed before them, D-577); joe-braun-FLOW's site measurements (D-600) and the base-building sprinkler drawing (D-546); the hazardous materials question on the coffer finish answered before any hanger is drilled (D-546 (1)); the written calculation for hangers, bracing and station frames per study 4.6, reviewed by a second engineer (D-552); the test oval's bench checks and first power-on under D-451 (D-395); Q-190; the P5-110 fix designed; the boot-mode and mode-lock change in the KITT build (P5-401); the RFID bench lot (D-547, widened by D-584). Because the oval's boards move to phase 1 after its tests pass (D-582 PQ-407 (b)), the firmware gates and later bench tests (for example the D-216 watchdog test and the P5-110 booster trip fix) are done on the oval before the move, or need a bench board then (Ron's note on D-582).
2. Phase 1 structure: hangers and shelves for the inner loop and the wellness route, the L22 catch over the kitchen and lounge (D-532), station frames on the floor, both hatch frames with their cable route (PAQ-8).
3. Phase 1 enclosure and protection: enclosure, GFCI, master e-stop relay, the two CSB1 moved from the test oval (D-582) with supplies and MAX_CURRENT set, terminal blocks, ES1 to ES5 and the station relays (D-509, D-518, PA-30), and the status contacts for KITT LINK's e-stop indication (D-574 PQ-501 (a)).
4. Phase 1 track: the inner loop with T-W and T-S laid fixed and dead (Ron's advice on Q-190, which is open under D-568; with 6 turnouts they are cut in at stage A or B, and M-PD1 is added in step 5); the PD-3 station segment with the D-506 cut-out; PD-2 with gaps G1 and G2 and both BD20s; unpowered meter checks per turnout, then the laid Electrofrogs modified (J-3, J-26; D-567 JQ-7 (a)). The turnout blocks are on booster outputs, a departure from D-567 JQ-8 (a) to be accepted by the owner (A.5.4 point 1). No turnout block is powered in this step.
5. Phase 1 nodes: turnout nodes (the oval's 4 node Megas among them, D-582) and M-PD2 (and M-PD1 if Q-190 is 6) on CAN, BD20s, readers per the bench lot result; temporary boxes as on the oval (D-456) until huts are allowed (D-246).
6. Phase 1 commissioning, with one person for any testing within reach of a hardwired e-stop (D-580; A.2.4) and e-stop access: the P5-110 fix proved on the bench before any turnout block on a booster is powered; boot modes read back after a VBUS-open reboot (U-419); coin test per block; bus break test per district; shared booster supply test; the reversal bench gate with PD-1 never reaching OVERLOAD; PD-2 presence proof; hatch interlock; the commissioning report for the full layout (D-534).
7. Stage A (PD-4, T-A, north passing siding) after Q-194 PQ-405; booster 2 added here if stage A comes first (system-review.md:3250).
8. Stage B (PD-5, the W2 opening, T-J, south straight, south passing siding) after the W2 design (D-554 (2)).
9. Huts and the final shopping list with confidence levels after all phases (D-246).

The first-pass bill of quantities for phase 1 and full build-out is at system-review.md:3254-3297. Nothing is to be bought from it (D-215, D-246). Under PQ-407 (b) it is less 2 CSB1 and 4 nodes (E.1.1). Approved purchases are recorded in finances.md when the owner approves them (D-596).

**Expansion (D-569).** The order is unchanged by D-569. Growth beyond D-554 follows step 9 as further stages (the sources give none after stage B, system-review.md:3242-3252); the enclosure in step 3 is sized for it (A.5.7), the CAN chain is extended only at its far end with the terminator moved to the new last node (P5-410), and huts follow the final layout (D-246).

#### A.5.6 What joe-braun-FLOW's site material must settle

joe-braun-FLOW's site measurements arrive 2026-12-23 (Vancouver) at the earliest and before the stakeholder meeting; they go into the Phase 5 evaluation and this report then (D-600, decisions.md:397). Every item in the table below waits on joe-braun-FLOW's site measurements (D-600), and headroom is evaluated after them, with no height fixed before then (D-536). Step 4 marks the items that depend on them PENDING SITE (system-review.md:3027). The site sheet is review/full-size-layout-study/site-visit-sheet.pdf (items M1 to M15 and P1 to P14), with the list in study section 10.

| Must settle | Site items | What waits on it |
|---|---|---|
| Heights: beam and duct band soffits, coffer ceiling, rail at about 2.30 m, hatch 1 under the grid 8 beam (220 mm needed) | M1 to M7, M14; study item 19 | Rail height; hatch 1 fit (PA-35); hut height; gap G1 under or beside the north duct band; the south straight against the south duct band; the #173 check for 2.30 m; headroom (D-536) |
| Structure: beam positions against walls W1 and W2, coffers lined or open, coffer finish (photograph only), north windows and the grid 8 pier | M1 to M3, M8, P6, P11 | Hanger points, so hut, node and feeder positions; the D-552 calculation inputs |
| Sprinkler heads in every bay and under both duct bands; the base-building sprinkler drawing | M15, P4, P5; D-546 | Track, hanger and hut positions (L14); duct band crossings; cable raceway route |
| Walls: demising wall and corridor wall construction, door DE01 | M9, M10, P7, P8 | Station frames; ES1, ES2, ES4 mounting; enclosure option E2 |
| Floor: walkerduct covers in the station area | P12 | Station frame anchors |
| Routes and lengths: overall dimensions, a video along the planned track, the west wall doors and dampers | M11, M12, P1 to P3, P10, P14 | Every length in the bus table and the bill of quantities; station and hatch positions; the Pi keyboard's USB run to the pickup (D-574 PQ-306 (a)); the PQ-405 scale drawing (U-425) |
| Exit signs, emergency lights, pendants, existing conduit | M13, P9, P13 | Raceway route; L9 checks at T-J and the arrival leg |

What the site material cannot settle (system-review.md:3313-3317):

1. The receptacles. The new receptacles are on drawing E3.0 only; the KITT circuit's breaker, whether any receptacle is GFCI, and any receptacle at the enclosure come from the panel schedule and the electrician (P5-419).
2. The cable route into the wellness room, which is a design item (PAQ-8, Q-184).
3. The hazardous materials question on the sprayed coffer finish. The site sheet asks for photographs only and says not to touch, scrape or drill it (items M3 and P11). No hanger is drilled into a coffer or beam before it is answered (Q-173 question 10).

#### A.5.7 Flexibility for future expansion (D-569)

D-569 (owner, about 20:43 UTC (13:43 Vancouver, UTC-7), decisions.md:366) asks that the report's proposals and recommendations emphasise flexibility for future expansion of the full-size layout. Ron's reading (E, "Owner to confirm"): every proposal and recommendation, and Ron's advice on each open card, is checked for how easily the full layout can grow beyond the 14-turnout build-out of D-554 (more track, turnouts, districts, stations and BOS units, D-501 (2)): spare outputs and inputs, bus length and node count headroom, supply margin, enclosure space, routes that extend at the far end, and options that do not lock in a ceiling. Safety rules and D-527 come first: an option that relaxes a safety rule, or whose connections are not shown physically possible, is not advised for the sake of growth.

Each item in this section has an "Expansion (D-569)" line or column, as do B.9, C.3, D.2 and E.1. This chapter is the one summary of the headroom of the whole full-size design and the one list of where D-569 changes the advice. Lengths and positions in the table are from the preliminary floor plan and wait on joe-braun-FLOW's site measurements (D-600).

**Headroom of the full-size design at the 14-turnout build-out**

| Item | At full build-out (D-554) | Headroom beyond D-554 | What keeps growth open, and its cost | Source |
|---|---|---|---|---|
| CSB1 outputs and boosters | All six outputs of three CSB1 used: RailSync and PD-2 on the command station, PD-1, PD-3, PD-4 and PD-5 on two boosters; phase 1 uses all four outputs of two boards, the oval's two moved after its tests (D-582) | None spare. D-501 growth needs a fourth CSB1 or an 8874 shield (PQ-402, Wait, D-582). Effect of PQ-407 (b): item 2 below | Under PQ-402 (a): a fourth CSB1 with its own floating supply (not chosen) and master relay contact, about $164 to $190 CAD per board before tax, duty and shipping (system-review.md:3541-3554; D-384: $380.85 CAD for two). Under (b): 8874 shields, four districts per board, about $57.70 CAD each (Q-164 card); header access, jack rating and BOOST on tracks C and D UNVERIFIED. Under (c): the BD20 drops to 2 turns and misses single resistor-wheelset cars (P5-407). Details in C.3.4. Every added booster district inherits P5-110 until it is fixed | system-review.md:3102, :3463-3477; P5-406; C.3.4 |
| Command station outputs | A is the RailSync feed (never auto-reversing); B feeds PD-2 in MAIN_AUTO; the programming track needs a changeover | None spare | A second reversing section needs a booster output or a separate reverser board (E.1.1, Ron's reading, UNVERIFIED); the PROG changeover switch is not chosen (P5-413) | P5-401; P5-413 |
| Track current | MAX_CURRENT 2250 mA or less per output, both outputs plus logic under the 5 A jack | D-501 growth on the 255 ft route is not estimated; measured draw per loco is still required (UNVERIFIED) | Size districts from measured draw; keep every output at 5 A or less so the BD20 keeps 4 turns (P5-407) | PA-2; system-review.md:3103 |
| CSB1 header inputs | About 5 free without the 8874 shield, none with it, against 6 to 8 wanted on the oval for stop beams and holds; 3.3 V logic, no isolation designed. The count of about 5 assumed route c's two pins; D-587 uses no route c and no CSB1 inputs for BD20s, so about 7 (computed: about ten less the three district detector pins; the count of about ten is UNVERIFIED, U-301) | None for growth. Each added district needs one more CSB1-side detector input under D-440 (D.2.12) | Relay cut-outs (PQ-305 (b), Wait, D-583) need no pin; an I2C expander on an isolated input board adds inputs without header pins (U-302, UNVERIFIED) (D.2.8); not priced | BC-301, P5-301; D.2.8; D.3.6; D-587 |
| District buses | Five unbranched 14 AWG runs of 12 to 31 m from E1, taps at the far end | Wide coin-test margin: a 41 m single run (0.68 ohm) still passes at 4.5 A; rail resistance UNVERIFIED | Each added district is one more unbranched run from a terminal block, with its taps at its own far end (D-412, P5-403); a district with no turnout node needs a monitor node (PQ-403) | system-review.md:3104, :3208; P5-406 |
| CAN chain | About 64 to 71 m installed for 17 to 22 nodes (about 28 m for 8 to 11 nodes in phase 1) | 168 to 198 m allowed at full build-out (300 m less 6 m per node); each added node uses 6 m of allowance plus its run | Extend only at the far end; the E1 breakout and terminator stay fixed and the far terminator moves to the new last node at each stage (P5-410); bit timing and any count beyond 22 to be confirmed on the bench at the installed length (L-117) | system-review.md:3206; P5-410; E.1.3 |
| Node ids on CAN | Six straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), the value computed in D.2.5 from the CAN length-limited node count (about 30 to 32 nodes at the build-out's spacing, about 38 at most; computed in D.2.5); J-6 as drawn has four on A8 to A11 | Six straps cover 17 to 22 nodes now plus growth to the length limit (D-569) | Under JQ-15 (Wait, D-584) the link spec reserves six strap pins per node and an id range for monitor and reader nodes (D.2.5). The six Mega pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn; the item J pin map uses 49 of the 68 Mega pins. Cost: two more pins per node than J-6 and the strap parts, not priced | D.2.5; J-6; E.1.3 |
| Turnout, monitor and reader nodes | 14 turnout nodes, 3 to 8 monitor and reader nodes | The Mega leaves 15 to 19 pins spare per node; the Nano R4 none; one controller per turnout adds turnouts one box at a time. The oval's 4 nodes move to phase 1 (D-582; item 2) | Each added turnout node about $237.64 CAD before item J's additions; each monitor or reader node about $94.66 CAD (Mega design) | system-review.md:3267-3268; E.1.3 |
| 12 V node supplies | 7 GST60A12 (8 to 9 with hut fans) for 17 to 22 nodes, about 221 to 247 W worst case; phase 1: 4 supplies (5 with hut fans) for 8 to 11 nodes | Two worst-case nodes per GST60A12 on a shared 14 AWG run beyond about 15 m, so each added pair of nodes needs a supply and a zone run | Under PQ-406 (a) (Wait, D-582) each added supply goes in the enclosure (space and heat, SA-65); under (b) it needs a receptacle near the new node group, which D-542 keeps out of the fit-out for now. GST60A12 price not read (system-review.md:2593) | system-review.md:3043, :3186, :3188; P5-409; C.3.3 |
| GFCI leakage | The GST supplies alone may leak about 2.6 to 3.4 mA (UNVERIFIED) | Against a Class A trip of about 4 to 6 mA (UNVERIFIED); each added supply adds leakage | A 120 V leakage register and a further GFCI device when it calls for one (Q-129 (c)); a plug-in GFCI adapter was listed at $26.99 to $45.98 CAD on 2026-12-19, certification mark not confirmed (system-review.md:226) | P5-415; C.3.5 |
| Control enclosure | Pi and its supply, isolators, hub H1, gateway, three CSB1 with supplies, master relay, TB-1 to TB-5, RailSync pairs, PROG changeover, the node supplies under PQ-406 (a), GFCI devices, a UPS if chosen | Not designed: space, heat, ventilation and front access are open (SA-62, SA-65); position open (Q-170, Wait) | Space and a heat allowance for more boosters, supplies and isolators than the build-out's; not sized or priced (UNVERIFIED) | system-review.md:3236; C.3.3; E.1.5 (Q-170) |
| Rev H station boards | 7 of the 10 approved used by the chain (elevator, fridge, unloader 2, wall lift, hatches 2) | 3 boards left (computed), if the order of 10 is placed as approved; no order is recorded (finances.md F-9) and the order is not confirmed by riley316 | Each added board needs a hub port, a J5 adapter, its own 24 V supply and e-stop contacts on its station relay | BC-310; D-530 |
| Pi USB and hub H1 | 9 to 12 USB devices on four Pi ports; H1 takes 7 to 10 devices with 7 Rev H boards | Set by the H1 port count, model not chosen | A self-powered hub of 7 ports or more is required (PA-15); one with spare ports keeps growth open; not priced | PA-15; U-318 |
| Machine links and BOS units | Stations 7.7 to 10.9 m from E1, beyond one 5 m USB segment | USB through H2 and repeaters is bounded by hub ports and tiers (five-tier limit, U-18, UNVERIFIED); each BOS unit on USB needs its own isolator (about $51 CAD, D-503) | The station bus (PAQ-6 (c)) takes more stations and BOS units on one cable with one barrier at the Pi (D.2.7); the study asks for a raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761); not priced | D.2.7; PA-16; D-501 (2), (3) |
| Detection and readers | 20 BD20, read by the turnout Megas (D-587); 10 to 40 readers | BD20 at 4 turns only on 5 A or smaller outputs; three readers per Mega on Serial1 to Serial3, no other serial device (D-585) | Reader nodes on CAN at the chain's far end (PQ-112 (a), Wait); districts kept on 5 A outputs | P5-407; D.2.6; system-review.md:3042 |
| Block lights | 20 fixtures, 100 LEDs | Under PQ-408 (a) (Wait, D-582) DCC traffic beyond 20 blocks is not computed (UNVERIFIED) | The accessory address plan reserves addresses for added blocks; no cost | D.2.9; system-review.md:3273 |
| E-stops and the master relay | ES1 to ES7 or more and the master; loop about 56 m of cable; master opens one DC contact per CSB1 (three); a status contact on the master and the track power stop for KITT LINK's indication (D-574) | Route e-stops within reach of any point (L5); one contact per added CSB1 | A master relay or contactor with a spare DC pole (C.3.1), not chosen or priced; under PQ-404 (a) node supplies add nothing to the master (C.3.6). Each added Rev H station reports its e-stop over its own J5 link with no new hardware (D-574 PQ-501 (a); E.1.6) | L-93; P5-414; C.3.1; C.3.6 |
| Route, far-end extension and stages | Revision 2: about 255 ft of main, about 35 ft of passing sidings, 14 turnouts, the maximum drawn (D-554 (3)); stage order A and B not recorded | L2 requires room for more trains, track, lifts and BOS stations (D-501 (2), D-522) | Extend at the far ends: the CAN chain from its last node (T-S in phase 1; T-A if stage B is built first, T-J if stage A is built first, system-review.md:3207), district buses as new runs; booster 2 added at stage A if it comes first (system-review.md:3250); a K receptacle near the west end of the open band for Phase II (study section 8 item 5, study:756); the north passing siding under PQ-405, below. No turnout placement is fixed until this report's answers (D-577) | D-554; study 6.3b; P5-410 |
| Huts | One per turnout controller, bought after all phases | Count follows the final layout; the PR #122 hut is not sized for the D-408 node (fit UNVERIFIED) | Size the hut from the node drawing (P5-412); buy after all phases (D-246) | D-246, D-250; P5-412 |
| KITT LINK | Knows two links today (the CSB1 and the hut 0 Mega) | A fixed list in code would need a code change per added station | A link registry read from data, decided before the test oval's first live run (D-574 PQ-503 (a)), so added Rev H stations and BOS units need a data change (B.9); cost not estimated | system-review.md:3638; B.9 |

**Where D-569 changes the advice**

1. **Q-194 PQ-405, the north passing siding's turnouts over the desks (SAFETY; answered "Wait for stakeholder report", D-577, which keeps this note in the report).** D-569 names this case. The advice changes in order: the U-425 scale drawing first (geometry UNVERIFIED); (a), both turnouts on open floor with the moved U-turn clear of pod 1 (D-531 (1)), which keeps the passing place; (b), delete the siding, only if (a) does not fit; (c) not advised, because it relaxes L11, a safety rule. Under D-527, (a) is not put as workable until the drawing shows it fits; its inputs wait on joe-braun-FLOW's site measurements (D-600). Cost of keeping the siding against (b): two Peco turnouts (price not in the record) and two nodes, about $475.28 CAD (computed, system-review.md:3267); under (a) also the redrawn U-turn and PD-4 block plan (not costed) (system-review.md:3510-3524). Full entry: E.1.5, entry Q-194 (PQ-405).
2. **Q-195 PQ-402, the booster scheme (MAJOR; answered "Wait for stakeholder report", D-582).** The recommended option is unchanged: (a) CSB1 boosters, with the P5-110 fix as a gate, the growth path that is possible with stated changes under D-527; (b) is cheaper per district only if its UNVERIFIED points pass a bench check, and (c) fails the 4-turn BD20 rule (C.3.4). D-569 adds a provision: the master relay with a spare DC pole and an enclosure with space and a supply position for a fourth CSB1 within 0.5 m RailSync reach of CS A, with sixth and seventh terminal block positions (C.3.4). Cost: a fourth CSB1 about $164 to $190 CAD before tax, duty and shipping (PQ-407; D-384); the relay, the supply and the enclosure space are not chosen or priced (C.3.1, C.3.4). Beside it, the expansion effect of PQ-407 (b), chosen against Ron's advice (a) (D-582): the oval's two CSB1 and four node Megas become phase 1's, so fewer spare boards are kept for growth, and no bench remains for firmware changes and bench gates once they move unless a bench board is kept; no new CSB1 boards are bought for phase 1 by that answer (Ron's notes on D-582; E.1.1).
3. **Q-195 PQ-406, where the node supplies sit (MAJOR; answered "Wait for stakeholder report", D-582).** The recommended option is unchanged: (a) for phase 1, (b) revisited for PD-4 and PD-5 once receptacles can change (C.3.3). D-569 adds a provision: enclosure space, a heat allowance and GFCI leakage margin (Q-129) for more node supplies than the 7 to 9 of the build-out (C.3.3), and, when receptacle changes are next possible (Q-172; D-542 keeps them out of the fit-out for now), the layout study's Phase II receptacles (FS:746, :756-757, including the K receptacle near the west end of the open band), which keeps (b) open for the far end. Cost not estimated: the GST60A12 price was not read (system-review.md:2593) and the enclosure is not designed.
4. **Q-184 PAQ-6, full-size machine links (MAJOR; "Wait for stakeholder report").** The recommended option is unchanged: decide the enclosure first, links (a) for the first runs and (c) as the long-term path (D.2.7, E.1.4). D-569 adds a provision: keep the raceway route along the track for the station bus and the e-stop loop (study section 8 item 7, study:761), so that (c) can take added stations and BOS units. Cost not estimated.
5. **Q-189 JQ-15, the CAN turnout link spec (MAJOR; answered "Wait for stakeholder report", D-584).** The choice (a) is unchanged; D-569 adds a requirement: six node id straps read as a binary id, 64 ids (J-6 as drawn does not state its encoding, UNVERIFIED), the value computed in D.2.5 from the CAN length-limited node count, covering 17 to 22 nodes now plus growth, with an id range for monitor and reader nodes (D.2.5). Cost: two Mega pins per node more than J-6's four and the strap parts, not priced; the six pins per node are UNVERIFIED against each node's pin budget (D-527) until the node pin map is drawn.
6. **Q-195 PQ-408, block light data (MAJOR; answered "Wait for stakeholder report", D-582).** The choice (a) is unchanged; D-569 adds a requirement: the accessory address plan reserves addresses for added blocks (D.2.9). No cost.
7. **The JQ-8 departure at full size (no card yet, A.5.8).** No advice was given and none is given here. D-569 result: growth favours (a) or (c) over (b). Under (b) command station output A feeds both RailSync and PD-1 (or PD-3), so a short in that district drops every booster district after 100 ms (P5-127; system-review.md:3106); in this report's reading, the number of districts so dropped rises with each booster added.

Every other proposal and piece of advice in this section was checked and is unchanged by D-569; the reason is in its own line.

#### A.5.8 Open questions on the full-size layout

Short form, read as A.2.7.

| Card | Question | Options | Advice and full entry | Partly answered | Expansion (D-569) |
|---|---|---|---|---|---|
| Q-190 (MAJOR) | Phase 1: 6 turnouts or 8 | (a) 6; (b) 8 with T-W and T-S fixed and dead | E.1.5, entry Q-190 (narrative in A.5.3) | Answered "Wait for stakeholder report" (D-568), so an open question here (D-533). The owner's earlier row for (b) at 20:14 UTC (13:14 Vancouver, UTC-7) is superseded and shown only as a partial lean to (b) | Supports the advice (A.5.3) |
| Q-194 PQ-401 (SAFETY) | How the wellness route reverses | (a) command station output B in MAIN_AUTO, bench-gated; (b) a booster output in BOOST_AUTO; (c) a separate auto-reverser board | E.1.1, entry Q-194 (PQ-401) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged; a second reversing section would need a booster output or a separate board (E.1.1, UNVERIFIED). Safety keeps (a) first: under (b) PD-2 trips are invisible to EX-RAIL and booster trips are not yet latched (P5-110) |
| Q-194 PQ-403 (SAFETY) | Proving the wellness district live | (a) monitor node on CAN at the far end of one unbranched bus; (b) a detector at the command station; (c) both | E.1.1, entry Q-194 (PQ-403) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged; each added district without a turnout node needs its own monitor node, about 5.2 W and about $94.66 CAD (E.1.1; system-review.md:3268); (b) uses CSB1 header pins, none free with the 8874 shield (PA-25) |
| Q-194 PQ-404 (SAFETY) | Does the master e-stop also drop the 12 V node supplies | (a) nodes stay powered; (b) nodes off too | C.3.6 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-577) | Advice unchanged (C.3.6) |
| Q-194 PQ-405 (SAFETY) | The north passing siding's turnouts over the desks (L11) | (a) move them to open floor (geometry UNVERIFIED); (b) delete the siding; (c) keep them and amend L11 | E.1.5, entry Q-194 (PQ-405) | Answered "Wait for stakeholder report" (D-577); the report keeps the D-569 note (D-577) | D-569 changes the order of the advice (A.5.7, item 1) |
| Q-195 PQ-402 (MAJOR) | Boosters at full size | (a) CSB1 boards, one per two districts; (b) 8874 shields on booster CSB1s; (c) a commercial booster above 5 A | C.3.4 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-582); PQ-407 (b) chosen on the same card | Option unchanged; provision for a fourth CSB1, and the effect of PQ-407 (b) (A.5.7, item 2) |
| Q-195 PQ-406 (MAJOR) | Where the 12 V node supplies sit | (a) central at the enclosure with 14 AWG zone runs; (b) at receptacles near node groups | C.3.3 (entry in E.1.1 points there) | Answered "Wait for stakeholder report" (D-582) | Option unchanged; provision for more supplies (A.5.7, item 3) |
| Q-195 PQ-408 (MAJOR) | Block lights 2 to 4 at full size | (a) DCC accessory commands decoded by each node; (b) light controllers on USB; (c) the Pi transmits on CAN for lights only; (d) lights 1 and 5 only | D.2.9 (entry in E.1.2 points there) | Answered "Wait for stakeholder report" (D-582) | Option unchanged; reserved addresses (A.5.7, item 6) |
| Q-170 (MAJOR) | KITT LINK screen and control enclosure positions | Screen T1 to T4; enclosure E1 to E3 (study 6.7) | E.1.5, entry Q-170 | Yes: two more locations each and the effects were asked for (D-543); they are in study 6.7. Positions wait on joe-braun-FLOW's site measurements (D-600) | Advice unchanged: E1 keeps track feeds short both ways; E2 shortens the machine links and lengthens the district runs by about 7 to 8 m; E3 the reverse (study 6.7). Enclosure space for growth is not sized (UNVERIFIED, E.1.5) |
| Q-184 (MAJOR) | Full-size machine links; cable route into the wellness room | See A.4.6 | D.2.7 (links) and E.1.4, entry Q-184 (wellness); short form in A.4.6 | No | A.5.7, item 4 |
| No card yet (raised by this report) | D-567 JQ-8 (a), confirmed by PQ-123 (a) (D-589), puts turnout blocks on the command station's main district; the full-size plan can follow it for at most one district | (a) accept the departure: turnouts on booster outputs behind the P5-110 gate; (b) move PD-1 or PD-3 to the command station with PAQ-2 (b), at the P5-127 cost, the rest on boosters; (c) another district plan | None given yet; this table is the only place the item is set out | No | Growth favours (a) or (c) over (b): under (b) a short in the district on output A drops every booster district (P5-127), more of them as boosters are added (A.5.7, item 7) |

Answered since draft 2: Q-195 PQ-407 (b), move the test oval's boards to phase 1 after the oval's tests pass, against Ron's advice (a) (D-582, decisions.md:379); its effect is in A.5.5 step 1 and A.5.7, item 2. Q-169, Q-173 and Q-175 (route scope, building questions, the combined route) are in A.3.5.
