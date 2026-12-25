# Hardware check: every part, pin and wire, joined from four areas

2026-12-25, for the owners (D-759). On paper only: nothing was powered, bought, flashed, connected or measured. (E) = estimate. "Solved on paper" means designed, not built and not tested.

**Verdict in five lines**

1. **Does it work on paper as listed: no.** The boards, the pin table of the turnout hut and the 12 V supplies hold. The gaps are in the Phase 1 track feed, small parts of the hut, the machine cards and the parts lists.
2. **1,871 rows have a verdict:** 1,045 work as listed, 396 need a change, 16 cannot work as listed, 414 cannot be judged yet.
3. **The safety findings (14) need no different controller.** The fixes are mostly resistors, fuse values, one USB lead, program changes and tests.
4. **What stops Phase 1 first:** the track feed has no drawing, no program for the command station boards exists, the machine cards have no 5 V source, and the station bus has no parts.
5. **Not everything is checked.** The lifts, hatches, emergency stop and barrier arms are not yet checked wire by wire, and the Phase 1 wiring has no connection list.

**Words used.** *Fuse, hold and trip:* a resettable fuse carries its hold current for ever and opens only at its trip current, about twice as high. *Pull-up, pull-down:* a resistor that gives an input a fixed level when nothing drives it; without one the input "floats" and can read anything. *Floating supply:* one with no connection to earth. *GFCI:* cuts 120 V when 4 to 6 mA leaks to earth. *BD20:* the board that sees a train by the current it draws. *Opto:* passes a signal by light, so two circuits stay apart.

## 1. Counts

Counted again by script from the verdict lines of the four area files. Every row id has exactly one verdict, none is missing, and all sums agree with the area files.

| Area | File | Rows | OK | Change | Not possible | Unverified |
|---|---|---|---|---|---|---|
| Turnout hut | `hut.md` | 446 | 315 | 77 | 5 | 49 |
| Track power and mains | `track.md` | 299 | 113 | 78 | 2 | 106 |
| Control and data | `control.md` | 457 | 344 | 51 | 5 | 57 |
| Test track and stock | `test-track.md` | 669 | 273 | 190 | 4 | 202 |
| **All** | | **1,871** | **1,045** | **396** | **16** | **414** |

| The same rows by kind | Hut | Track | Control | Test track | All |
|---|---|---|---|---|---|
| Parts | 60 | 66 | 54 | 70 | 250 |
| Controller pins | 70 | in connections | in connections | in connections | 70 |
| Connections | 316 | 233 | 403 | 491 | 1,443 |
| Stock lines (inventory, bought, missing) | none | none | none | 108 | 108 |
| **All** | **446** | **299** | **457** | **669** | **1,871** |

- **These are verdicts, not different parts.** The hut is judged in two files (as hut and as test track node), the command station in two, the USB link in three.
- **OK is a paper result:** the row agrees with its sources. It is not a test.
- **The 16 "not possible" rows are 7 things:** the light beam plug (hut H-119, test H60), light P's 0 V in the plug list (test D175, see section 3), the tag reader's cable screen (hut H-161, H-167, H-173), one large hut board (hut H-P54), the relay sockets (test H36, H37), the order station's USB link (control CB19 to CB23) and the two swapping track sections (track T1-37, T1-38).
- Of the 190 changes on the test track, 55 are old pin rows still in the inventory on main. They are a clean-up, not a fault.

## 2. Findings that stop something or concern safety

I checked each one against the project file, sheet text or board file it cites, as far as those are in the local files; section 7 says what I did not reopen. "Needs" says what the fix takes: a **decision**, a **purchase**, a **drawing** (drawing or list change only), a **program** or a **test**.

### 2.1 Safety

| # | Finding | Why, and what I read | Smallest fix | Needs |
|---|---|---|---|---|
| S1 | **Each track output trips at 5.0 A as shipped, from a 5 A supply** (track D-03, D-07; test H06) | The published program sets 5000 mA on both outputs. The design needs 3.0 A and 2 x 2.0 A. No KITT build for these boards exists | Write both builds, load them, read the values back. No track feeder is plugged in before that | program |
| S2 | **An ordinary USB lead keeps the command station awake through a stop** (track T1-65, B-27; test H27) | In the board file the USB 5 V feeds the 3.3 V regulator through a diode. Stored speeds can then survive a stop. The cable that was bought is an ordinary one; the lead without a 5 V wire is on no order | Make or buy the lead without the 5 V wire, label it, take the other cable off the layout. Test ST7 | purchase, test |
| S3 | **The stop relays K-T close a live 15 V supply onto about 330 uF** (track T1-17, D-02, D-06) | The board file shows 3 x 100 uF and 3 x 10 uF on that rail. The relay's sheet allows 6 A at most when switching. Nothing limits the surge, so a contact may weld. The second relay in series and the refused RESET still cover one weld | A surge limiter in each 15 V line, or proof by test ST1 before the relay is bought. The same question for K-S and the 100 uF at each machine | test, then drawing and perhaps purchase |
| S4 | **Nobody knows how far a locomotive runs on over dead rails** (track T1-40 to T1-45) | Every dead section at the lifts and hatches is sized with 3 s of run-on (E). No locomotive has a recorded value, current or keep-alive | Test B16 for each locomotive before a dead section is cut | test |
| S5 | **The hut's keep-alive timer can close its relay with no program running** (hut Pin 7, H-039; test H39, D021) | Its sheet: this type can be triggered by the end of a reset. Pin D7 has no pull-down and floats while the controller is in reset. Servo, frog and lights have their own pull-downs, so nothing moves by this fault alone | 10 kohm from D7 to 0 V, input A to 0 V, the unused half tied | drawing |
| S6 | **A cut light beam wire can read "clear"** (hut H-130, H-135, H-140) | No pull-up is recorded for D34 to D36. The receiver has one inside, but it is on the far side of the break. "Clear" is the unsafe side: one of the checks that keep the points from moving under a car is then lost, and nothing shows it | 10 kohm to 5 V at each input. The controller's own pull-up also works, if the program must switch it on | drawing |
| S7 | **The check of the servo relay K-SV on D22 is weak** (hut H-070) | It reads the relay's second contact. This relay has no force-guided contacts, so one contact does not prove the other | Read the servo supply itself behind K-SV, with a resistor that drains it | drawing |
| S8 | **Thin light wires behind a fuse that is too large** (hut H-205, H-284; test D154) | 0.08 and 0.05 mm² (28 and 30 AWG) behind 0.5 A fuses that trip near 1 A. The first check found the light feed; the pair of block light 1 is new | 0.25 A fuse for the light feed (load about 0.1 A). For light 1: put its 470 ohm resistor at the detector end | drawing |
| S9 | **The elevator program can move the motor at power-up** (control RZ07) | The review of that program records it as blocking: the driver is on at start and the cart homes by itself. The stop design forbids both | Driver off until RESET and an order, no homing without a person. Already asked for. The alive pulse must come from the main loop, not from a pulse generator in the chip | program |
| S10 | **A switch lead plugged into J2 bypasses the stop** (control RJ01) | J2 shares its plug with seven other sockets of the machine board. J3 (motor) and J5 (data) share one too | Coloured, labelled housing and a cover on J2; J5 lead fixed in place | drawing |
| S11 | **The hut's data link supply can be too high, and its isolation is weak** (hut H-P07, H-186; test H53) | The converter's sheet allows +15 % at 10 % load: 5.75 V. The data chip takes 5.5 V, 6 V at the very most. The converter is rated 1 kV for one second, beside a chip rated 5,000 V. Losing the link stops trains, it does not start one | Use the version with 3 kV isolation, measure the voltage before the chip is fitted, load it more or regulate it | purchase (choose the version), test |
| S12 | **The motor driver has 4 V of margin** (control RD08, H41) | Its module is rated to 28 V on a 24 V supply. A falling load pushes the voltage up and nothing limits it. Test ST9 of the stop design passes at 29 V, which is above the module's rating | Lower the pass mark of ST9 to 28 V or less; choose supplies that stay under about 25 V unloaded; run ST9 before any loaded run, and add a clamp if it fails | drawing, purchase, test |
| S13 | **Both 15 V supplies are unknown parts** (track T1-06, T1-07) | Maker, mark, plug, behaviour in a short and leakage are unread. If one ties its minus to earth, the two boards' 0 V are joined | Read the labels, meter minus to earth before anything is plugged in (bench step 15) | test |
| S14 | **No GFCI, no mains drawing** (track M-01 to M-39; test, missing row) | D-451 requires GFCI protection for the full layout. No device, cord, strip or terminal is chosen. Known leakage: 1.5 mA in Phase 1, 4.1 mA for the eleven 12 V supplies of the full layout, against a trip of 4 to 6 mA | Accept the four groups of the lift design, choose the devices, measure leakage (B14). Split the electronics group before the full layout | decision, purchase |

### 2.2 Stops something, or it does not fit

| # | Finding | Why, and what I read | Smallest fix | Needs |
|---|---|---|---|---|
| F1 | **The Phase 1 track feed has no drawing** (track T1-02, B-11 to B-18, T-01) | The lift design feeds the loop from one output, "command station or booster". The stop design counts three outputs from the older plan. The trip is 2.0 or 3.0 A. Rail cuts, feeders and the take-off of the booster signal are on no list | Decide which output feeds the loop and at what trip, then one drawing: output, strip, booster signal, DCC taps, K4, rail cuts | decision, drawing |
| F2 | **The machine cards have no 5 V source** (control H23, RJ03) | Wires W29, W59, W60 and W62 take "5 V of the card". The joined lift design, also in its newest draft, lists a converter only for the FLOW panel. Part 2 of that design still had one on each card | One 24 V to 5 V converter with a fuse on each of the 4 cards | drawing, purchase |
| F3 | **The order station cannot be connected as listed** (control CB19 to CB23) | It needs its own USB isolator. The 4 ordered go to the command station, node bus, station bus and hut 0. D-686 had given one to the order station | (a) a fifth isolator and a serial adapter, or (b) address 7 on the station bus, with a bus part and a program change | decision |
| F4 | **The station bus has no parts** (control H19, H21, H22) | The adapter at the Pi and the isolated part on each card are not chosen. Idle, the line has no defined level | Choose both parts; add two bias resistors at one point or receivers that read an idle line as "high"; output at least 4.0 V into J5 | purchase, drawing |
| F5 | **Two switches on one board input have no proven margin** (control MI04, H42) | I recomputed the levels: 0.60, 1.35, 1.81 and 2.07 V, so the smallest step is 0.26 V. With an opto in place a it shrinks to about 0.2 V. The error is about 0.13 V each way (E). The current, 0.3 mA, is too small for an ordinary 5 A switch | Teach the levels on each board, optos in place b, low-current switches. Tests B2 and B12 first. The locks do not depend on these inputs | test, purchase |
| F6 | **The hut relays fit no socket** (hut H-P16 to H-P18; test H36, H37) | The relay's sheet: no sockets for these types; pins on a 2.5 mm grid in 1.3 mm holes, 20 mm (0.8 in) long | Solder them on a drilled board with the track wires on the relay pins, or choose the plug-in version of the same family with its socket | decision (one type), then purchase |
| F7 | **Light beam plug: 6 contacts for 8 wires** (hut H-119; test D114, D120, D126) | Counted from the oval's plug table. The lift design already uses 8 | 2 x 4 plug and an 8-core cable | drawing |
| F8 | **Detector feed and resistor axles do not match** (track T1-24, T1-30, T1-39; test S2-24) | One truck with two 3.3 kohm axles draws 9.1 mA. The detector's typical trip is 8 mA with one turn of wire through it, 4 mA with two, 1.9 mA with four. The hole size is not published | Measure the hole of a detector in hand. Then decide turns, wire and resistor together, and keep the maker's resistor against false readings on the list | test, decision |
| F9 | **The two swapping sections are shorter than every train that may turn** (track T1-37, T1-38) | 1.7 and 1.45 m (5.6 and 4.8 ft) against 1.84 m (6.0 ft) for the shortest | Cut both rails at both ends when the track is laid; leave the section unfed and its turnouts locked (proposed in D-746) | decision |
| F10 | **The hut's switched 5 V rail and its servo rest on a guess** (hut H-055, H-P26; test D005) | 1.502 A of 1.5 A on paper, about 1.37 A with 470 ohm lights, before street lamps. The servo has no maker's sheet; 1.00 A is assumed | Measure the blocked servo (bench step 10) before the regulator and its fuse are bought | test |
| F11 | **A barrier arm node can take 1.7 A (E) through a 2 A fuse** (track T1-56, N-05 to N-08) | Two blocked servos at once. An open fuse there stops everything | Size the fuse from the same servo test | test |
| F12 | **Hut coil drivers and inputs at the edge** (hut H-052, H-062, H-010 to H-012; test D019, D031) | The small transistor is guaranteed for 75 mA at a 4.5 V gate; the coil takes 106 mA. The regulator's sheet asks for a 10 to 22 uF capacitor at the end of long wiring; none is listed. Both faults leave the hut dark, not live | The low-resistance transistor for all four coils (4 per hut, not 2), able to work from about 4 V at its gate; one capacitor at each regulator | drawing (parts not bought) |
| F13 | **The four turnouts laid but not in use have dead frogs** (track T-27) | No hut, no relay, no feed. A locomotive on the loop can stall there | A wire link from each frog to the rail of its locked route | drawing |

## 3. Findings I corrected or dropped

| Reported | What holds |
|---|---|
| "No agreed circuit for the stop" (track, finding 1) | **Partly out of date.** The newest draft of the lift design (01:49 Vancouver) has taken over the stop circuit: cut at the 15 V and 24 V outputs, six-pole K4, sockets, status wires. The copy in `review/` is older (01:26) and still shows the 120 V contactors. What remains: no decision adopts it, and F1. The oval keeps its corded switch; that is a different layout |
| "K-R relays: 4 or 6 poles" (track T1-22) | **Settled on paper by the arms design:** 6 poles, 12 V, 41.7 mA, 14-pin socket. Not merged into the lift design yet |
| "Wire numbers W70 and W71 used twice"; "no ES6 in the lift design" (control) | **Dropped.** The stop design now starts at W80, and ES6 is in the newest lift design |
| "The K-SV check proves nothing" (hut) | **Too strong.** A welded contact often holds the second one too. It is weak evidence, not proof. The fix stands |
| "The relays fit neither board nor socket: not possible" (test track) | **Half right.** No socket: confirmed. The board: possible with drilled holes. 20 mm on a 2.54 mm board is 0.3 mm off. The pin distance quoted there (3.5 mm) belongs to another version of the relay |
| "An open track feeder gives a dead block that reads clear" (test track) | **True, but partly covered.** The oval's rules give a block free only when the train is proven in the next one, and stop the route if its block goes clear too early. Not covered: cars standing alone, and no fault row names it. Fix: a fault row, and two feeders per block where they fit |
| "Light P has nowhere to go: not possible" (test track D175) | **A list error.** One +5 V and 16 returns leave three contacts of the 20-pin plug free. One is enough for 0 V in a hut with one block. With two blocks the plug is full |
| "The clock has no place" (control M1) | **Dropped.** It is the hut clock for the street lamps (D-555), planned for the first test track node |

## 4. Conflicts between areas

**Pins, sockets and names**

| # | What | Who claims it | Settle by |
|---|---|---|---|
| C1 | **Same controller, three pin plans.** D4: detector self-test (old node file), stop relay contact (hatch), rail relay contact (lift spot). D5: self-test, magnet present, arm servo. D8: frog in the hut, second arm servo at a lift. D9: servo signal in the hut, servo power gate at a lift. D12: self-test in the hut, second gate at a lift | hut, lift, arms | One pin table for each kind of box, and a program that reads its box number **before** it switches any pin to output. Otherwise the wrong program drives a contact or opens a servo gate. Drawing and program |
| C2 | **D22:** K-SV check (hut), RESET button (lift spot), "supply present" (hatch), street lamp (first check) | hut, lift | Street lamps on A3 to A5, in the hut only |
| C3 | **D24, D27, D33, D36** have one use at A and another at B | lift, arms | Mark both in the table |
| C4 | **The fourth USB isolator:** order station (D-686) or hut 0 | control, test track | F3 |
| C5 | **USB socket 4 of the Pi:** hub, keyboard, hut 0, order station; hub and its supply not chosen | control, test track | A self-powered hub proven not to feed back into the Pi. Purchase |
| C6 | **Hut 0:** two stop inputs have no pin. D24 to D29 are still listed for detectors that moved to the turnout nodes, and the program still reads the old tag reader on D17 | stop, control, test track | Choose two free pins in the pin map; retire the old rows |
| C7 | **Machine board output J9:** brake (lift design), shaft lamps (program) | lift, control | Brake, as the lift design has it. Take the lamps out of the program |
| C8 | **Machine board output J7:** alive pulse (lift design), fan (as made) | lift, control | Alive pulse. No fan on that board |

**Supplies and rules**

| # | What | Settle by |
|---|---|---|
| C9 | **DCC taps:** the oval puts a fuse and resistors at each hut on both taps; the lift design puts tap 1 parts in the cupboard and no fuse on tap 2 | One rule for all taps, each taken ahead of the detector. The fuse type is still open (U-46) |
| C10 | **12 V to the huts:** 18 AWG to 3, 12 or 17 m, or 16 AWG to 20 or 27 m, by file | The 8 % rule: 0.82 mm² (18 AWG) to 17 m (56 ft), 1.3 mm² (16 AWG) to 27 m (89 ft) |
| C11 | **"The 15 V leads are never cut"** (oval) against relays in them (stop design). The adapter and plug lead, 4.15 A, are on no parts list | Accept the cut for the full layout; name parts rated 5 A or more |
| C12 | **Resistor axles:** 3.3 kohm on four axles (D-386), 10 kohm in the full-size draft | F8 |
| C13 | **Fuse of the clear lines at A:** 144 mA of 250 mA with arms, 204 mA with the wired latch the stop design recommends | Fits. Add it to the power table |

**The same stock counted by more than one area.** The oval's boards move to Phase 1 only when its tests are done (D-582), so until then both columns are needed at once.

| Part | Oval | Phase 1 | In hand or ordered | Approved or on a list | Result |
|---|---|---|---|---|---|
| Node controllers with data link set | 4 and a bench set | 6: 2 huts, 2 lift spots, 2 hatches | none | 4 controllers, 5 link sets | 2 controllers short, even if the oval is taken apart |
| Turnout servos | 4 | 6: 2 turnouts, 4 arms | 8 | | enough only one after the other |
| Small switches | 8 | about 55 (E): 4 turnouts, 43 lifts and hatches, 8 arms | 16 | | far too few, and wrong type for the board inputs |
| BD20 detectors | 6 | 5 to 7 | 4 | 3 | enough only one after the other |
| Tag readers | 12 | 6: one per block and one at the arm at A | 15 | | enough only one after the other |
| Relay G2R-2, 5 V | 8 | 12: 4 huts, 8 lift spots and hatches | none | none | on no order list |
| Light driver chip | 8 | 10: 6 huts with street lamps, 4 arms | none | 10 | exactly enough for Phase 1 alone |
| 5 V regulators, 1.5 A | 12 and a spare | 6 for the 2 huts; other nodes not stated | none | 5 | short |
| 12 V supplies | 2 | 4 | none | 2 | 2 short |
| USB isolators | 3 | 4, or 5 with F3 (a) | 4 | | see F3 |
| Hut clock | 1 | 2, one per hut | 1 | | 1 short |

## 5. Parts on no list, parts with no use

**Needed and on no parts or order list**

| Where | Parts |
|---|---|
| Hut | G2R-2 relays; DCC input chips with resistors and tap fuses; timer and voltage monitor with their capacitors; coil transistors; resettable fuses; input capacitors for the regulators; third light driver; street lamps with fuse and plug; coin cell for the clock; plugs; data sockets that fit the board; about 4 to 10 more 10 kohm resistors and 3 more 0.1 uF capacitors than listed |
| Track and stop | USB lead without 5 V; 15 V adapter and plug lead; GFCI devices, strips and cords; terminal blocks between the relays and the 2.1 mm² (14 AWG) bus; wire joints, tap strips, feeders and rail cuts of the ordinary blocks; surge limiter (if S3 asks for one); both programs for the command station boards |
| Control and machines | 5 V converter for each card; both station bus parts, end and bias resistors; serial adapter and fifth isolator for the order station; self-powered hub; controller modules for the machine boards; resistors for the 16 shared inputs; nylon fixings; terminal board at hut 0 |
| Listed in a design, type not chosen | Safety relays, 24 V supplies, brakes, magnets, stop buttons, K-V relays, clamps, optos, hut 0's 9 V supply, 5 V supply of the light bar |

**In hand or bought, no use in the design**

- Motor shield, type not recorded. If it is the type with two more track outputs, it could feed the swapping sections later.
- The earlier infrared beam sensors. Usable at turnouts only if they are the 38 kHz kind; the other kind reads "clear" on a cut wire.
- Servo controller, 125 kHz tag reader, old 12 V supply, old power bar, both USB hubs, old USB and HDMI cables.
- The ordinary USB cable for the command station (S2): not on the layout.
- A "power cord for the command station": read its label, then decide.

## 6. What stays unverified, and what settles it

Test numbers: B and ST from the lift and stop designs, T from the arms design, "step" and U from the oval.

| Open | Settled by |
|---|---|
| Servo: blocked current, voltage range, holds without power | step 10, T1 |
| Locomotives: current, run-on, setting for plain DC, behaviour when power returns | B16, ST4, U-7 |
| 15 V supplies: label, floating output, behaviour in a short | steps 15 and 20 |
| BD20: hole size, self-test frequency, false readings on long blocks | measure one in hand, step 19a |
| Hut data link supply; hot relay at the lowest voltage; timer width | U-34, step 12, step 14 |
| Contacts of K-T and K-S: resistance and surge | ST1 |
| Command station: dead with 15 V cut; USB works without 5 V; starts stopped; starts reliably (one boot pin has little margin, failure is safe) | ST7, ST2, ST4 |
| Loop and booster signal at the real trip current | ST3 and the oval's step 21 |
| Shared switch inputs; small switches at 0.3 mA | B2, B12 |
| Motor driver voltage with a falling load; board with J2 open | ST9, ST6 |
| Node bus adapter: listen-only mode, own current, terminal order, end resistor | U-17, on arrival |
| Leakage and switch-on surge of all supplies | B14 |
| Position switches in hand: maker and contact material | step 3 |
| Tag readers: original or copy, levels, reading distance under a can | steps 13 and 14, B17 |
| Sheets to read: motor driver chip, USB isolator chip, tap fuse, coil transistor, the six-pole relay's coil polarity on its drawing | the makers' sheets. The sites did not answer or the text could not be read |
| Lengths, breaker of circuit N17, depth of the hut's board stack | tape, label and one trial stack on site |

## 7. What nobody checked

- **Lifts, hatches, emergency stop and barrier arms, wire by wire.** Their wires W1 to W100 were used here only where they touch another area. D-759 plans that check when the designs are finished. The arms are not merged into the lift design yet.
- **Phase 1 as a connection list.** It exists for the lifts (W1 to W90), not for the ordinary blocks, the feed or the four unused turnouts.
- **The machine board's own files and the elevator program.** They are not in the local copy. Rows about them rest on two earlier reviews.
- **Programs.** No program for hut, lift spot or hatch exists. Timer use and pin modes were judged without code.
- **The report's drawings against the lists.** Only single points were compared.
- **Mechanical fit, heat in the closed hut, crimp ranges of the plugs, Canadian marks, the electrical code and the building wiring.**
- **Parts not yet chosen.** Rows marked OK for them are judged on the values in the row.
- **By me:** I read again the text of the sheets for the timer, voltage monitor, G2R, hut data chip and converter, regulator, small transistor, BD20 and 12 V supply, plus the command station's board file and source. I did not reopen the other sheets, and I did not repeat every one of the 1,871 rows. The fuse table in my copy was not readable; its values are the hut check's.

## 8. Compared with the first check (122 connections, D-746)

Of its 16 points, 6 are solved on paper, 6 partly, 4 remain. None is built or decided as a whole.

| # | Point of the first check | Now |
|---|---|---|
| 1 | No controller for the lift spots | **Solved on paper:** a zone node at A and at B with pin tables |
| 2 | Hatches not designed | **Solved on paper:** circuit, wires and sleeves through the fixed frame. Magnet and safety relay not chosen; headroom not measured (B23) |
| 3 | Too few inputs on the machine board | **Partly:** two switches per input; margin not proven (F5) |
| 4 | Only 15 node numbers | **Partly:** fifth strap on A13 in the lift spot and hatch tables, not yet in the hut's table |
| 5 | Swapping sections too short | **Remains** (F9) |
| 6 | No brake that holds without power | **Solved on paper;** required for both lifts and the fridge barrel (D-754). Brake not chosen |
| 7 | Station bridge would join all 0 V | **Partly:** isolated bus part with its own supply; not chosen, and the card has no 5 V (F2, F4) |
| 8 | Rail-cut relays | **Solved on paper:** two force-guided relays in series, own switches, a tap behind them |
| 9 | "At top" and "empty" of the wall lift | **Solved on paper:** two top switches, a lever and a beam that must agree |
| 10 | Light feed fuse too large | **Remains,** confirmed twice; the list still says 0.5 A (S8) |
| 11 | Station stop buttons and J2 | **Partly:** 4 contacts per button and a safety relay on paper; the program still homes by itself (S9) |
| 12 | 12 V supplies and wire | **Partly:** Phase 1 has four supplies in the cupboard; the files still disagree (C10) |
| 13 | One GFCI for everything | **Remains:** four groups proposed, nothing chosen (S14) |
| 14 | Detected wire along each block | **Remains** (F8) |
| 15 | Stop loop on one pair | **Solved on paper:** two channels on four cores, safety relay that finds a short between them |
| 16 | Small hut and track changes | **Partly:** open are the beam plug, street lamps, two-block hut, hub, fifth isolator, keyboard lead (3 m, 10 ft at most) and the scale drawing of A |

- **Its question about the barrier arms is answered:** they are in Phase 1 (D-758). Their design needs 64 and 63 of 65 usable pins at A and B. That leaves one spare at A and two at B, too few to add much.
- **Its missing start-up order is solved on paper:** RESET M for the machines, then the hatches, then RESET T for the track.
- **Its warning on standing current remains:** with 3.3 kohm axles, 0.13 A in Phase 1 and 0.69 A at full size, plus 0.17 and 0.56 A for the DCC taps, before any locomotive moves.
- **Not in the first check:** S1 to S3, S5 to S7, S11, S12, F2, F12, F13 and C1. S1, S2 and S12 were already known in other papers.

## 9. What the owners need to decide

1. **Track feed of Phase 1:** which output feeds the loop, and a trip of 2.0 or 3.0 A (F1). *Advice: one output, 2.0 A if the measured locomotives allow it.*
2. **The stop circuit** of the stop design as the one that counts (section 3). *Advice: yes; the later check still reads it wire by wire.*
3. **Order station:** a fifth isolator, or a place on the station bus (F3). *Advice: the isolator; no program change.*
4. **Hut relays:** soldered, or the plug-in version (F6). *Advice: plug-in, if its sheet confirms coil and contact. A failed relay is then changed without soldering.*
5. **Swapping sections:** cut, unfed and locked from the first day (F9). *Advice: yes.*
6. **GFCI:** the four groups of the lift design (S14). *Advice: yes, and a circuit of its own.*

Everything else in section 2 is a drawing change, a program, a purchase that follows from a test, or a test.
