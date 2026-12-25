# What the layout needs: quantities

- Every component, for each phase and for each track option. **No prices here.** They come in the price files of this folder.
- Each phase column holds only what that phase **adds**.
- A single number is a count. "15 (12 to 30)" means: use 15, it can be 12 to 30.
- Lengths are in metres; the last column adds feet. Nothing is measured on site: the drawing is good to about 15 %.
- "On record" says what is bought, ordered or approved. **An approval is not a purchase.**
- Made by `build_quantities.py`. Track lengths are read from the map page by `measure_map.py`. All rows, low and high figures and reasons are in `quantities.json`.

## The layout in short

| | Phase 1 | Phase 2 | Phase 3 | All |
|---|---|---|---|---|
| Track on today's map | 20.0 m (66 ft) | 25.9 m (85 ft) | 50.0 m (164 ft) | **95.9 m (315 ft)** |
| Track in the report | 19.8 m (65 ft) | 26.9 m (88 ft) | 44.2 m (145 ft) | 90.9 m (298 ft) |
| Shelf (sidings share a shelf) | 17.9 m (59 ft) | 23.0 m (75 ft) | 33.9 m (111 ft) | 74.8 m (245 ft) |
| Turnouts laid | 6 | 6 | 4 | 16 |
| Turnouts in use at the end of the phase | 2 | 8 | 16 | 16 |
| Named blocks | 5 | 5 | 6 | 16 |
| Lift places | A, B | none | D | 3 |
| Wall hatches with motor | 2 | 0 | 0 | 2 |

- **Map against report:** the map has 5.0 m (16 ft) more track. Phase 1 agrees. Phase 2 is 1.0 m (3 ft) shorter, Phase 3 is 5.8 m (19 ft) longer.
- **Flex track to buy is about the map length:** the turnouts take the place of 8.3 m (27 ft), and 10 % waste puts it back.
- **Controllers can come later.** The table has one for every turnout laid. If only turnouts in use get one, four sets move from Phase 1 to Phase 2 and four from Phase 2 to Phase 3. The total stays the same.

## What each track option changes

- Added to or taken from the layout as drawn. Every turnout comes with its controller, box, clock, signals and feed cable.

| Option | Phase | Track | New shelf | Wider shelf | Turnouts | Detectors | Tag readers | Signal masts | 12 V supplies |
|---|---|---|---|---|---|---|---|---|---|
| Without the passing track at A | 1 | −2.1 m (7 ft) | 0 | −2.1 m (7 ft) | −2 | −1 | −1 | −6 | −1 |
| Without the siding at C | 2 | −2.9 m (10 ft) | 0 | −2.9 m (10 ft) | −2 | −1 | −1 | −6 | −1 |
| Without the north office siding | 3 | −8.2 m (27 ft) | 0 | −8.2 m (27 ft) | −2 | −1 | −1 | −6 | −1 |
| Without the south office siding | 3 | −7.9 m (26 ft) | 0 | −7.9 m (26 ft) | −2 | −1 | −1 | −6 | −1 |
| With the Creston siding | 2 | +2.0 m (7 ft) | 0 | +2.0 m (7 ft) | +2 | +2 (1 to 2) | +1 | +6 | +1 |
| With the Nelson siding | 2 | +2.0 m (7 ft) | 0 | +2.0 m (7 ft) | +2 | +1 (1 to 2) | +1 | +6 | +1 |
| With the south kitchen siding (S2) | 2 | +9.3 m (31 ft) | 0 | +9.3 m (31 ft) | +2 | +1 | +1 | +6 | +1 |
| With the long shortcut past the wellness room (CO) | 2 | +8.3 m (27 ft) | 0 | +8.3 m (27 ft) | +2 | +1 | +1 | +6 | +1 |
| As above, if it needs a shelf and steel of its own | 2 | +8.3 m (27 ft) | +8.3 m (27 ft) | 0 | +2 | +1 | +1 | +6 | +1 |
| With the short new leg beside the wellness room (TB), for the option "both" | 2 | +1.7 m (6 ft) | +1.7 m (6 ft) | 0 | +2 | +2 (1 to 2) | +1 | +6 | +1 |
| With the short leg at the arrival (TS) | 3 | +1.6 m (5 ft) | +1.6 m (5 ft) | 0 | +2 | +1 | +1 | +6 | +1 |
| The whole "New track" proposal: shortcut, kitchen siding S3, straight track at the arrival | 2 and 3 | +26.8 m (88 ft) | +6.0 m (20 ft) | +20.8 m (68 ft) | +6 | +3 | +3 | +18 | +3 |
| The New track proposal, if the shortcut needs a shelf of its own | 2 | +26.8 m (88 ft) | +14.2 m (47 ft) | +12.6 m (41 ft) | +6 | +3 | +3 | +18 | +3 |

Notes:

- **Without the passing track at A:** Phase 3 needs it for the beer. Its two turnouts are already paid for: without it they are used in Phase 2. A 1.16 m (3 ft 10 in) clear length is drawn; the dead rails at A need 2.00 m (79 in).
- **Without the south office siding:** Place D stands on the main track beside it and stays. If both office sidings go, half of the direction mixes cannot run (layout study).
- **With the Creston siding:** Base counts 2 detectors, because the main track beside it needs its own.
- **With the Nelson siding:** The main track beside it is a block of its own already.
- **With the south kitchen siding (S2):** Shares the shelf of the Nelson Line, 0.25 m (10 in) away on the map. Room not measured.
- **With the long shortcut past the wellness room (CO):** Crosses the short leg TB: one or the other. Counted beside the lounge track; part of it may need its own shelf.
- **As above, if it needs a shelf and steel of its own:** The dearest case: the map draws it 0.33 m (13 in) from the lounge track, and its last curve runs beside no track.
- **With the short new leg beside the wellness room (TB), for the option "both":** Used with the lounge triangle, which is in the layout already. It divides one block in two. It adds no reversing district and no polarity gap.
- **With the short leg at the arrival (TS):** The bend at the arrival is redrawn; that adds 0.16 m (6 in) of track, counted here.
- **The whole "New track" proposal: shortcut, kitchen siding S3, straight track at the arrival:** Four turnouts in Phase 2, two in Phase 3. Redrawing the arrival bend adds 0.5 m of track that the study left out.
- **The New track proposal, if the shortcut needs a shelf of its own:** As above, dearest case.

## What each lift place adds

- An unloading place is far more than its wall lift and unloader. The report prices only those two and the light towers.

| Part | One more unloading place (C or Nelson) | Second loading place (Creston) |
|---|---|---|
| Rail joiner, insulated | +4 | +4 |
| Tag reader (PN532) | 0 | +1 |
| Soft start for the rails of a lift section (resistor, bridged after 0.1 s) | +1 | +1 |
| DCC tap: two flameproof resistors, small fuse and holder | +2 | +2 |
| 12 V supply 40 W, with mains cord and adapter | +1 | +1 |
| 2 A fuse with holder, 12 V feed | +1 | +1 |
| 24 V supply, floating, 3.5 to 4.2 A | +2 | +2 |
| 24 V fuse with holder, 1 to 4 A | +4 | +5 |
| GFCI protection (trips on a small leakage current to ground) | 0 | +1 |
| New 120 V receptacle on its own circuit | 0 | +1 |
| Emergency stop button, 4 contacts | +2 | +1 |
| Push button for reset, home, open and hold | +2 | +2 |
| Safety relay module, two channels | +2 | +2 |
| Force-guided relay, 6 poles, with socket | +2 | +2 |
| Force-guided relay, 4 poles, with socket | +15 | +8 |
| Barrier arm, printed: blade, mast, shield, box, tray edges, sign | +2 | +2 |
| Arm electronics: 5 V converter, two switches, light beam, 4 lamps, two-head signal | +2 | +2 |
| Servo for an arm | +2 | +2 |
| Hardware timer, 47 s | 0 | +1 |
| "Hands out" lamp, sounder and label | +1 | +1 |
| Zone controller: hut electronics without servo and track relays, in a box | +1 | +1 |
| Light beam pair for the car position or a hatch (those of turnouts and arms are in their sets) | +5 | +4 |
| Light beam pair for a can | +2 | +1 |
| Light barrier 24 V, with sender test | +4 | 0 |
| Machine control board (Rev H) | +2 (2 to 4) | +2 |
| Controller module, motor driver, capacitor and sockets for one machine board | +2 (2 to 4) | +2 |
| Machine card, hand-wired: timer, optocouplers, isolated data link, 5 V converter, soft charge for the motor board | +2 | +2 |
| Stepper motor, NEMA 17 | +2 | +2 |
| Brake that holds without power, 24 V | +1 | +2 |
| Position switch on machines and hatches (those of turnouts and arms are in their sets) | +16 | +17 |
| Small fridge, complete unit | 0 | +1 |
| Fridge dispenser: box, ramps, barrel with gear, door, fan, sensors | 0 | +1 |
| Certified relay box for the fridge | 0 | +1 (0 to 1) |
| Loading lift, mechanical parts with lamp strip | 0 | +1 |
| Wall lift, mechanical parts | +1 | 0 |
| Unloader, mechanical parts | +1 | 0 |
| Light and sensor towers | +1 | 0 |
| Floor frame with restraint | +1 | +1 |
| Shaft or tray guard, clear | +2 | +1 |
| Catch tray for a falling can | +2 | +2 |
| 24 V machine feed, 2 x 1.3 mm² (16 AWG) near, 2 x 2.1 mm² (14 AWG) far (m) | +30.0 | +30.0 |
| 12 V feed, 2 x 0.82 mm² (18 AWG) (m) | +15.0 | +15.0 |
| DCC tap, 2 x 0.33 mm² (22 AWG) (m) | +15.0 | +15.0 |
| Stop, reset and motor cable, 2 to 4 x 0.33 mm² (22 AWG) (m) | +38.0 | +8.0 |
| Sensor and control cable, 2 to 6 x 0.20 mm² (24 AWG) (m) | +75.0 | +50.0 |
| Reader cable, shielded, 4 x 0.20 mm² (24 AWG) (m) | 0 | +1.0 |
| Signal and lamp wire, 0.05 to 0.13 mm² (30 to 26 AWG) (m) | +4.0 | +4.0 |
| Brake, magnet and call lamp cable, 2 x 0.52 mm² (20 AWG) (m) | +2.0 | +4.0 |
| Lift cable Cat5e with screw plugs (m) | +12.4 | +12.4 |
| Printing filament (kg) | +2.9 (1.8 to 4) | +3.5 (2 to 5) |

- **D** (in the layout from Phase 3) has the same parts as C, one detector more and longer cables.
- **Creston in place of A:** no new machine. Everything moves, about 9 m (30 ft) more feed cable for each controller and machine.
- **C and Nelson need more length than is drawn:** the dead rails of an unloading place take 2.20 m (87 in), which needs about 2.9 m (9 ft 6 in) between the turnouts. 1.2 m (4 ft) is drawn at each. At A, 2.00 m (79 in) of dead rail against 1.16 m (3 ft 10 in) drawn. About 1.5 to 1.7 m (5 to 6 ft) longer sidings solve it: little track, but the room is not measured.

## Every component, by phase


### A Track

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Flex track, code 100 | m | 18.6 (17.7 to 19.4) | 25.1 (24.0 to 26.2) | 52.7 (50.3 to 55.1) | 96.4 m (316 ft) | 23.8 m (78 ft) bought. About 10 m lies on the test table, about 14 m (46 ft) is left (estimate; count it) |
| Large turnout, code 100, live frog, half right-hand and half left-hand | each | 6 (6 to 7) | 6 | 4 | 16 | 6 bought. 4 of them are laid on the test table, 2 are free |
| Rail joiner, metal | each | 59 (50 to 71) | 74 (61 to 88) | 128 (106 to 154) | 261 | Bought twice with the track; number not recorded |
| Rail joiner, insulated | each | 50 (30 to 50) | 28 (16 to 28) | 26 (18 to 26) | 104 | Not recorded |
| Cork roadbed | m | 21.0 (20.0 to 22.0) | 27.2 (25.9 to 28.5) | 52.5 (50.0 to 55.0) | 100.7 m (330 ft) | None |
| Track glue, pins and gap filler | m of track | 20.0 | 25.9 | 50.0 | 95.9 m (315 ft) | One lot of glue bought |
| Track feeder, pair, 0.52 mm² (20 AWG), under 0.3 m (12 in), soldered | each | 14 (11 to 17) | 18 (13 to 21) | 34 (25 to 40) | 66 | 20 AWG wire bought, length not recorded; some feeders bought ready-made |
| Buffer stop | each | 1 (0 to 2) | 0 | 0 | 1 | 4 bought |
| Programming track, 0.3 m (12 in), with changeover switch | each | 1 | 0 | 0 | 1 | Track piece in hand |

### B Turnout control

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Turnout controller set, exactly the parts of the corrected price for one set | set | 6 | 6 | 4 | 16 | Approved, no purchase recorded. Servos and position switches inside the set are partly in hand (see "inside_controller_set") |
| Hut parts that no price covers yet: two DCC inputs (optocoupler, diode), fourth relay, coil transistors, voltage monitor, 6 resettable fuses, reverse-polarity diode, coded plugs | set | 6 | 6 | 4 | 16 | None |
| Hut box with servo and switch brackets, printed | each | 6 | 6 | 4 | 16 | None |
| Clock module with coin cell, switches the street lamps | each | 6 | 6 | 4 | 16 | 1 ordered, for the test table |
| Street lamp | each | 18 (0 to 24) | 18 (0 to 24) | 12 (0 to 16) | 48 | None |
| Wire link and lock for a turnout that is laid but not yet used | each | 4 | 4 | 0 | 8 | None |

### C Signals

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Turnout signal mast, printed, with foot board | each | 18 | 18 | 12 | 48 | None |
| Block light, printed, 6 lights | each | 5 | 5 | 6 | 16 | None |

### D Detection

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Occupancy detector (BD20) | each | 5 (5 to 7) | 6 (5 to 6) | 8 (6 to 8) | 19 | 4 bought, 3 more released, 18 more approved on a condition |
| Tag reader (PN532) | each | 6 | 5 | 6 | 17 | 15 ordered: 2 short of the 17 needed, not 1 as the report says. The order station has its own |
| Tag, 25 mm (1 in) | each | 10 (10 to 11) | 16 (16 to 18) | 17 (17 to 19) | 43 | 50 ordered: enough |

### E Track power and command

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Command station or booster, each with 15 V supply | each | 2 | 0 | 0 (0 to 1) | 2 | 2 ordered. The first one was destroyed |
| Output board (motor shield) for the second reversing district | each | 0 | 0 | 1 (0 to 1) | 1 | 1 motor shield bought, type not recorded: it may be this one |
| Separate automatic reversing unit | each | 0 (0 to 1) | 0 | 0 (0 to 1) | 0 | None |
| Polarity gap, both rails cut and filled | each | 3 | 1 | 3 | 7 | Work only; joiners are counted above |
| Soft start for the rails of a lift section (resistor, bridged after 0.1 s) | each | 2 | 0 | 1 | 3 | None. Not in the report |
| Terminal strips, plug leads, series resistor and adapters at the boards | set | 1 | 0 | 1 | 2 | Plugs come with the boards |
| DCC tap: two flameproof resistors, small fuse and holder | each | 20 | 12 | 10 | 42 | None |

### F Supplies and protection

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| 12 V supply 40 W, with mains cord and adapter | each | 6 | 3 | 3 | 12 | 1 in the turnout order and 1 more approved; no purchase recorded |
| 2 A fuse with holder, 12 V feed | each | 10 | 6 | 5 | 21 | None |
| 24 V supply, floating, 3.5 to 4.2 A | each | 4 | 0 | 2 | 6 | None |
| 24 V supply, floating, 3 A, for a motorized hatch | each | 2 | 0 | 0 | 2 | None |
| 24 V supply, 1 A, for the stop circuit | each | 1 | 0 | 0 | 1 | None |
| 24 V fuse with holder, 1 to 4 A | each | 13 | 0 | 4 | 17 | None |
| GFCI protection (trips on a small leakage current to ground) | each | 3 (2 to 4) | 0 | 0 | 3 | None. Approval needed |
| New 120 V receptacle on its own circuit | each | 1 (1 to 2) | 0 | 0 | 1 | Fridge circuit: not in the fit-out |
| Certified power strip in the enclosure | each | 2 | 0 | 1 (0 to 1) | 3 | 1 in hand, to be checked after the fault |
| USB isolator with cable and cover | each | 5 (4 to 5) | 0 | 0 | 5 | 4 ordered |

### G Control

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Main computer 16 GB with storage board | set | 1 | 0 | 0 | 1 | Approved, no order recorded. The first one was destroyed |
| Computer power supply, memory card, screen cable, powered USB hub, keyboard, two USB leads without 5 V, one USB lead for hut 0 | set | 1 | 0 | 0 | 1 | Old supply and two old hubs, to be checked |
| Storage drive and cooler | set | 1 | 0 | 0 | 1 | In hand, not tested since the fault |
| Screen | each | 1 | 0 | 0 | 1 | In hand, not tested since the fault |
| Hut 0: controller for lamps and stop status, with 9 V supply | set | 1 | 0 | 0 | 1 | Controller in hand; supply to buy |
| Network adapter (CAN) with terminal board and end plugs | set | 1 | 0 | 0 | 1 | In the approved turnout order, no purchase recorded |
| Adapter for the lift cable (RS-485) | each | 1 | 0 | 0 | 1 | None |
| Control enclosure with rails, terminal blocks and duct | each | 1 | 0 | 0 | 1 | None |
| Call card: alarm battery, charger, key switch, two lamps, sounder | set | 1 | 0 | 0 | 1 | None |
| Order station with card reader and supply | each | 1 | 0 | 0 | 1 | Hand-built one in hand; case, data adapter and mounting still to do |

### H Stops and safety relays

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Emergency stop button, 4 contacts | each | 3 | 0 | 2 | 5 | None |
| Emergency stop button, 2 contacts | each | 7 | 1 (0 to 2) | 1 (0 to 2) | 9 | None |
| Push button for reset, home, open and hold | each | 10 | 0 | 2 | 12 | None |
| Safety relay module, two channels | each | 8 | 0 | 2 | 10 | None |
| Force-guided relay, 6 poles, with socket | each | 6 | 2 (0 to 4) | 2 | 10 | None |
| Force-guided relay, 4 poles, with socket | each | 25 | 0 | 15 | 40 | None |
| Small relay, "15 V is there" | each | 2 | 0 | 0 (0 to 1) | 2 | None |

### J Barrier arms

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Barrier arm, printed: blade, mast, shield, box, tray edges, sign | each | 4 | 0 | 2 | 6 | None |
| Arm electronics: 5 V converter, two switches, light beam, 4 lamps, two-head signal | set | 4 | 0 | 2 | 6 | None |
| Servo for an arm | each | 4 | 0 | 2 | 6 | 8 servos bought; 4 are on the test table. The 4 others cover the arms of Phase 1 or 4 huts, not both |
| Hardware timer, 47 s | each | 1 | 0 | 0 | 1 | None |
| "Hands out" lamp, sounder and label | set | 2 | 0 | 1 | 3 | None |

### K Lifts, fridge and unloaders

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Zone controller: hut electronics without servo and track relays, in a box | each | 2 | 0 | 1 | 3 | None. Not named in the report table |
| Light beam pair for the car position or a hatch (those of turnouts and arms are in their sets) | each | 13 | 0 | 5 | 18 | One lot of beam sensors bought, type not recorded |
| Light beam pair for a can | each | 3 | 0 | 2 | 5 | Part of the unloader list |
| Light barrier 24 V, with sender test | each | 4 | 0 | 4 | 8 | None |
| Machine control board (Rev H) | each | 6 (6 to 8) | 0 | 2 (2 to 4) | 8 | 10 reported ordered; not in the expense records. Enough for all phases as drawn (8), not for C, Nelson and Creston as well (14) |
| Controller module, motor driver, capacitor and sockets for one machine board | set | 6 (6 to 8) | 0 | 2 (2 to 4) | 8 | Not on either parts list; number in hand not recorded |
| Machine card, hand-wired: timer, optocouplers, isolated data link, 5 V converter, soft charge for the motor board | each | 4 | 0 | 2 | 6 | None |
| Stepper motor, NEMA 17 | each | 6 | 0 | 2 | 8 | Some in hand; number not recorded |
| Brake that holds without power, 24 V | each | 3 | 0 | 1 | 4 | None. Not in the report |
| Position switch on machines and hatches (those of turnouts and arms are in their sets) | each | 43 | 0 | 16 | 59 | 16 bought, 8 needed for the 4 turnouts on the test table (2 each) |
| Small fridge, complete unit | each | 1 | 0 | 0 | 1 | None. Not chosen |
| Fridge dispenser: box, ramps, barrel with gear, door, fan, sensors | set | 1 | 0 | 0 | 1 | Controls and hardware bought for one; gear and box still open |
| Certified relay box for the fridge | each | 1 (0 to 1) | 0 | 0 | 1 | None |
| Loading lift, mechanical parts with lamp strip | set | 1 | 0 | 0 | 1 | One reported constructed by its designer; no cost in the records |
| FLOW light panel with 5 V converter | each | 1 | 0 | 0 | 1 | State not recorded |
| Wall lift, mechanical parts | set | 1 | 0 | 1 | 2 | Approved, no order recorded |
| Unloader, mechanical parts | set | 1 | 0 | 1 | 2 | Approved, no order recorded. Return spring and magnet links are not on its list |
| Light and sensor towers | set | 1 | 0 | 1 | 2 | Approved, no order recorded |
| Floor frame with restraint | each | 2 | 0 | 1 | 3 | None |
| Shaft or tray guard, clear | each | 3 | 0 | 2 | 5 | None |
| Catch tray for a falling can | each | 4 | 0 | 2 | 6 | None |

### L Wall openings and hatches

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Framed wall opening with hatch | each | 2 | 0 | 0 | 2 | Not agreed yet |
| Wall opening without hatch, west wall of the kitchen | each | 0 | 1 | 0 | 1 | Accepted in principle |
| Hatch: frame, sliding panel, spring, guide, damper, seal, magnet | set | 2 | 0 | 0 | 2 | None |
| Hatch drive with slip clutch | set | 2 | 0 | 0 | 2 | None |
| Small light curtain | each | 4 | 0 | 0 | 4 | None. That one this small exists is not proven |
| Contact edge with evaluation unit | each | 2 | 0 | 0 | 2 | None |
| Hatch motor safety parts: two motor relays, close timer, trip latch, lamp, terminals | set | 2 | 0 | 0 | 2 | None |
| Hatch controller: hut electronics without servo and track relays, in a box | each | 2 (0 to 2) | 0 | 0 | 2 | None |
| Cable sleeve through the wall | each | 6 | 0 | 0 | 6 | None |

### N Shelves and supports

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Shelf board 250 mm (10 in) wide with a 100 mm (4 in) edge on both sides, painted | m | 18.8 (17.9 to 19.7) | 24.2 (23.0 to 25.3) | 35.6 (33.9 to 37.3) | 78.6 m (258 ft) | None |
| Shelf 100 mm (4 in) wider, for a second track beside the first | m | 2.2 (2.1 to 2.3) | 3.1 (2.9 to 3.2) | 16.9 (16.1 to 17.7) | 22.2 m (73 ft) | None |
| Two steel carrier rails under the shelf | m of shelf | 17.9 | 23.0 | 33.9 | 74.8 m (245 ft) | None. The steel carrier still needs approval |
| Support type H, hung under a beam, with braces and 8 anchors | each | 3 | 6 | 11 (10 to 12) | 20 | None |
| Support type R, cross rail between two beams, with brace and 4 anchors | each | 10 | 4 | 6 (4 to 8) | 20 | None |
| Anchor in a concrete beam, hole up to 60 mm (2 3/8 in) deep | each | 58 (57 to 60) | 64 | 112 (96 to 128) | 234 | None |
| Shelf piece with plugs and alignment at its end | each | 15 (14 to 15) | 20 | 35 | 70 | None |
| Earth bonding of the steel | phase | 1 | 1 | 1 | 3 | None |
| Clear plastic edge in place of the wooden one, optional | m | 0.0 (0.0 to 35.8) | 0.0 (0.0 to 46.0) | 0.0 (0.0 to 67.8) | 0.0 m (0 ft) | None |
| Cable duct or clips under the shelf | m | 17.9 | 23.0 | 33.9 | 74.8 m (245 ft) | None |

### P Cables (metres of cable, all estimates)

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Track bus, 2 x 2.1 mm² (14 AWG) | m | 21.7 (15.2 to 30.4) | 35.3 (24.7 to 49.4) | 52.3 (36.6 to 73.2) | 109.3 m (359 ft) | None |
| Detected block wire, 2 x 1.3 mm² (16 AWG) | m | 30.0 (21.0 to 42.0) | 30.0 (21.0 to 42.0) | 36.0 (25.2 to 50.4) | 96.0 m (315 ft) | None |
| 24 V machine feed, 2 x 1.3 mm² (16 AWG) near, 2 x 2.1 mm² (14 AWG) far | m | 24.0 (16.8 to 33.6) | 0 | 40.0 (28.0 to 56.0) | 64.0 m (210 ft) | None |
| 12 V feed, 2 x 0.82 mm² (18 AWG) | m | 120.0 (84.0 to 168.0) | 102.0 (71.4 to 142.8) | 120.0 (84.0 to 168.0) | 342.0 m (1122 ft) | None |
| DCC tap, 2 x 0.33 mm² (22 AWG) | m | 96.0 (67.2 to 134.4) | 102.0 (71.4 to 142.8) | 120.0 (84.0 to 168.0) | 318.0 m (1043 ft) | None |
| Stop, reset and motor cable, 2 to 4 x 0.33 mm² (22 AWG) | m | 117.0 (81.9 to 163.8) | 20.0 (14.0 to 28.0) | 68.0 (47.6 to 95.2) | 205.0 m (673 ft) | None |
| Sensor and control cable, 2 to 6 x 0.20 mm² (24 AWG) | m | 174.0 (121.8 to 243.6) | 18.0 (12.6 to 25.2) | 87.0 (60.9 to 121.8) | 279.0 m (915 ft) | None |
| Reader cable, shielded, 4 x 0.20 mm² (24 AWG) | m | 9.0 (6.3 to 12.6) | 5.0 (3.5 to 7.0) | 6.0 (4.2 to 8.4) | 20.0 m (66 ft) | None |
| Signal and lamp wire, 0.05 to 0.13 mm² (30 to 26 AWG) | m | 31.0 (21.7 to 43.4) | 23.0 (16.1 to 32.2) | 22.0 (15.4 to 30.8) | 76.0 m (249 ft) | None |
| Brake, magnet and call lamp cable, 2 x 0.52 mm² (20 AWG) | m | 32.0 (22.4 to 44.8) | 0 | 2.0 (1.4 to 2.8) | 34.0 m (112 ft) | 20 AWG wire bought, length not recorded |
| Network cable Cat5e with plugs | m | 24.7 (17.3 to 34.6) | 25.3 (17.7 to 35.4) | 37.3 (26.1 to 52.2) | 87.3 m (286 ft) | None |
| Lift cable Cat5e with screw plugs | m | 10.0 (7.0 to 13.9) | 0 | 16.6 (11.6 to 23.2) | 26.6 m (87 ft) | None |
| Plugs, crimps, ferrules, sleeves, heat-shrink, cable labels | lot | 1 | 1 | 1 | 3 | One lot of connectors and solder bought |

### Q Trains

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Locomotive for a beer train | each | 1 | 1 | 0 | 2 | Both in hand |
| Locomotive for FREIGHT-01, with decoder | each | 2 | 0 | 0 | 2 | Both in hand, with 2 decoders |
| Flat car for a can | each | 1 | 1 | 0 | 2 | 3 in hand |
| Can cradle on the flat car, printed | each | 1 | 1 | 0 | 2 | None |
| Box car | each | 6 | 18 (14 to 18) | 0 | 24 | 6 in hand |
| Locomotive for PASS-01 | each | 0 | 0 | 1 | 1 | None |
| Passenger car | each | 0 | 0 | 16 | 16 | None |
| Axle with a detection resistor | axle | 28 | 60 | 64 | 152 | 200 resistors and glue approved, no order recorded |

### R Printing, tools and site work

| Component | Unit | Phase 1 | Phase 2 | Phase 3 | All | On record |
|---|---|---|---|---|---|---|
| Printing filament | kg | 10.7 (6.4 to 16.4) | 2.9 (1.9 to 3.8) | 5 (3.1 to 6.7) | 18.6 | One lot bought, weight not recorded |
| Label maker and embossed tape tool | set | 1 | 0 | 0 | 1 | Label maker approved, model open |
| Crimp tools for plugs, ferrules and network plugs | set | 1 | 0 | 0 | 1 | Not recorded |
| Programmer for the controller settings | each | 1 | 0 | 0 | 1 | Not recorded |
| Force gauge, 24 V bench supply; oscilloscope borrowed | set | 1 | 0 | 0 | 1 | Not recorded |
| Multimeter and wire cutter | set | 1 | 0 | 0 | 1 | In hand. The rail cutter and rerailer came with other invoices |
| Asbestos test of the ceiling finish | each | 1 | 0 | 0 | 1 | None |
| Hire of a hammer drill and a safe platform | phase | 1 | 1 | 1 | 3 | None |
| Concrete scan before drilling | visit | 1 | 1 | 1 | 3 | None |

## Inside one turnout controller

- So that nothing is counted twice or forgotten.

| Part | For each turnout | In the corrected price of one set | Note |
|---|---|---|---|
| Controller board and sensor shield | 1 | yes |  |
| CAN controller, crystal, capacitors | 1 | yes |  |
| Isolated CAN chip, isolated 5 V supply, adapters | 1 | yes |  |
| Network sockets | 2 | yes | the listed socket does not fit the board |
| 5 V regulators | 3 | yes |  |
| Frog relays, 16 A | 2 | yes |  |
| Relays for keep-alive and servo supply | 2 | one of two | the second is in "hut_extra_set" |
| Servo | 1 | yes | 8 already bought |
| Position switches | 2 | yes | 16 already bought |
| Light beam pairs | 3 | yes |  |
| Keep-alive timer parts | 1 | yes |  |
| Small transistors | 6 | yes |  |
| Lamp driver chips | 2 | yes |  |
| Signal and block light LEDs with resistors | 16 | yes | so a hut allowance must not count lamps again |
| Board, terminals, standoffs | 1 | yes |  |
| DCC inputs with optocoupler | 2 | no |  |
| Coil transistors | 2 | no |  |
| Voltage monitor | 1 | no |  |
| Resettable fuses | 6 | no |  |
| Reverse-polarity diode | 1 | no |  |
| Coded plugs | 16 | no |  |
| Clock with coin cell | 1 | no | "hut_clock" |
| Street lamps | 3 | no | "street_lamp" |
| 12 V supply, cord, adapter | 0.5 | no | "supply_12v" |
| 2 A fuse and holder | 1 | no | "fuse_2a" |
| Printed box and brackets | 1 | no | "hut_box" |

## Where the old estimate counted wrongly

**Too much:**

- **Shelf of a siding:** charged as a full shelf of its own. A siding lies on the same shelf and needs only about 100 mm (4 in) more width.
- **Lamps:** 16 lights with resistors are in the controller price already, and were charged again in the hut allowance.
- **Supplies:** one 12 V supply feeds two huts. It was in the controller price and in the hut allowance.
- **Cable of a siding:** charged for each metre of siding. What really counts is the feed to its two huts and one block wire.
- **Separate reversing units:** one in Phase 1 and one in Phase 2. The newest design needs none: the boards reverse by themselves.
- **Third command station in Phase 3:** the newest design uses a small output board instead. One motor shield is bought already; whether it is the right type is not recorded.
- **Bought parts charged again:** 8 servos and 16 position switches are bought and are also in the price of every controller set.

**Too little or missing:**

- **Hut parts in no price:** two DCC inputs, the fourth relay, resettable fuses, voltage monitor, coil transistors, plugs, clock.
- **Zone controllers** at A, B and D, and two hatch controllers. The report does not list them.
- **Safety parts of the lifts:** 10 safety relay modules, 50 force-guided relays, 4 brakes and 6 machine cards. The 14 stop buttons and 12 push buttons sit in a lump sum.
- **24 V supplies:** 6 for the machines, 2 for the hatches, 1 for the stop circuit.
- **Barrier arms:** 6, each with its own signal, servo, supply and light beam.
- **Hatches with motors:** motor, control board, two light curtains, contact edge and clutch for each.
- **Tag readers:** 17 are needed, not 16, because each loading place has an entry reader. 15 are ordered.
- **Servos:** 22 are needed for huts and arms, 8 are bought, and 4 of those are on the test table.
- **From Phase 2:** the hatches need a rail section of their own, with up to 4 more relays, so that the kitchen can run while a hatch is shut.
- **Two relays more for each lift place beyond B,** because the first four supply relays are full with six supplies.
- **"New track" proposal:** 26.8 m (88 ft) of track, not 26.3 m (86 ft). Redrawing the arrival bend was left out.
- **Supports:** 20 hangers and 20 cross rails with 234 anchors, and steel rails under all 75 m (245 ft) of shelf. The report has a rate for each metre that covers little more than the board.

## Not settled

- **Room and heights:** no site measurement exists. Shelf, supports, openings and all cable lengths depend on it. The supports are a draft: not approved, not checked by a second engineer.
- **Lounge triangle in Phase 1:** 3.5 m (12 ft) of track and shelf and one of its turnouts are needed there only if trains turn in Phase 1. Else they can wait for Phase 2.
- **Hatch controllers:** the machine board of a motorized hatch may take over their job. Then two fall away.
- **Third turnout of the wye:** counted in Phase 2 as decided. It joins two Phase 3 tracks, so it can wait for Phase 3.
- **Machine boards:** 10 are reported ordered, 8 are needed as drawn. With C, Nelson and Creston it would be 14. If the shared inputs fail their test, each unloading place needs 2 more.
- **Curves:** the map draws several corners at about 410 mm (16 in) radius. The limit is 559 mm (22 in). That hardly changes the track length, but it needs room.
- **Street lamps:** 48, decoration only, no type chosen.
- **Test table:** 4 of the 6 turnouts and about 10 m (33 ft) of the bought track lie on it. This page counts the need of the big layout; whether the table is taken apart decides how much must be bought.
