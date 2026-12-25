# BDT-1 delivery sequence and fault cases

Status: proposal for the station firmware. The station firmware is not written. Nothing here has run on hardware. Every time limit is EST.

## Where this text comes from

1. The step list (0 to 11), the eight fault cases and the rules are from the sheet "Train unloader: sequence and checks for the whole delivery" (`pusher_test/draw_train_pusher.py`, tables `SEQ` and `CASES`). That sheet was written for the earlier single pusher bar and a basket that waited at the bottom for a hand.
2. The lifter rows are updated from the two-plate lifter bench script (`bdt1_bench_test_kit/unloader_bench_test.py` and its README).
3. The lift rows are updated from the wall lift bench script (`gondola_lift_test_kit/gondola_lift_test.py` and its README) and from `wall_lift_v2/README.md`.
4. The bottom catcher, the tray and the light bar are from `container_cart_concept/README.md`, `lit_sensor_holders_concept/README.md` and `full_animation_port/README.md`. These are concepts with no script.

Marking used in the tables:

- SHEET: taken from the sheet with no change other than the part names.
- SCRIPT: taken from a bench script or its README. The scripts passed a desktop mock only.
- UNVERIFIED: changed or inferred when this text was written, to fit the two-plate lifter or the bottom catcher. Not reviewed by the owner or the coordinator.
- "not defined yet": the sources do not say.

## Names

The sheet's sensor numbers S1 to S9 belong to the pusher design. The table below maps them to the current parts. The mapping is UNVERIFIED.

| Sheet | Current part | State |
|---|---|---|
| S1 car in position | Car-in-position sensor at the track | Not designed (sheet) |
| S2 can on car | Can-on-car sensor over the track. Break-beam 1 in the bench script, time of flight on the sheet | Sensor type and housing not defined yet |
| S7 pusher HOME | HOME switch on each plate (2 switches) | In the bench set |
| S8 pusher EXTENDED | No switch. CLOSED is reached by step count (29.5 mm). Optional IN switches at 8.5 mm | IN switches off in the bench config |
| S3 can in basket | TOP beam at the top of the rail: can arrived in the cart | Bracket drawn |
| S4, S5 basket top, bottom | Lift top and bottom limit switches | In the wall lift model |
| S6 hand clear at the opening | Replaced by the TRAY beam across the pick-up tray | Concept |
| S9 ramp end (bench jig) | Break-beam 2 at the ramp end, bench only | Optional in the bench script |
| (new) | CART-EMPTY beam on the catcher arms, through holes in the cart end walls | Concept |
| (new) | Light bar on the tray front: dim white idle, red cart moving, green can ready, flashing fault | Concept. Suggested states, not from firmware |

## Rules used in every step (SHEET)

1. A motor never runs without a time limit.
2. A time limit that runs out stops that motor first and reports second.
3. The train is released only with the plates HOME (sheet: only with the pusher HOME).
4. Retries are limited to one, and only where a second try cannot make things worse.
5. Every alarm state holds until the reset button.

## Steps 0 to 11

| Step | Action | Proof (sensor) | Time limit (EST) | On failure | Basis |
|---|---|---|---|---|---|
| 0 Ready | Waiting for a train. | Both plate HOME switches made. Cart at the top (top limit switch). TOP beam clear (cart empty) for 1 s. Whether the TRAY beam must also be clear: not defined yet. | Checked all the time | Not ready is reported to the Pi. The Pi does not send a beer train to the station. No alarm unless it lasts longer than 90 s. | SHEET, part names changed. TOP beam 1 s from SCRIPT. TRAY beam UNVERIFIED |
| 1 Train stopped in position | The Pi stops the train with the car at the lifter. | Layout block detection through the Pi (message to the board) and the local car-in-position sensor. Both needed. | 5 s after the Pi reports stopped | No lift cycle. Board reports NOT IN POSITION. The Pi may move the train once to correct. Second failure: alarm, train held for a person. | SHEET |
| 2 Can on the car | Read the can-on-car sensor. | Reads a can, stable for 0.5 s. | 1 s | No can: no lift cycle, train released, NO CAN reported. Not a fault. | SHEET |
| 3 Interlocks before the cycle | Check the station is ready. | Both HOME switches made, cart at the top, TOP beam clear, car still in position. | At once. Waits up to 90 s for the cart to return | Train held. If the cart is not back and empty in 90 s: alarm (sheet name BASKET NOT READY). | SHEET, part names changed |
| 4 Close and lift | Approach: plates close to 8.5 mm at 20 mm/s on the low current. Lift: on to 29.5 mm at 20 mm/s on the lift current. Both edges meet a centred can at 11.0 mm and the can rolls over the wall plate edge at 27.2 mm. | Each HOME switch opens within 4.5 mm of closing, and the two open within 1.0 mm of each other. Travel is by step count; there is no CLOSED switch. With IN switches fitted: both made by 10.0 mm, none before 6.0 mm. | Approach 600 ms. Lift 1300 ms | Stepping stops. Plates reopen at 10 mm/s on the low current (limit 6000 ms). Driver off. Fault latched. The sheet allowed one retry of the push; a retry of the lift cycle is not defined yet. Train held. | SCRIPT. "Train held" from SHEET |
| 5 Can left the car | Plates held closed. | Can-on-car sensor clears. It is read only with the plates at HOME or closed. | Hold 1000 ms with no can sensor. With beams: until the can is seen, 1400 ms at most. Hold limit 1500 ms | Plates return to HOME. Alarm CAN STUCK. The sheet allowed one retry; the bench script has none. Train held. | SCRIPT. "Train held" from SHEET |
| 6 Can arrived in the cart | The can rolls down the wall plate and the land into the cart. | TOP beam blocked, and stays blocked 400 ms. | 3 s | Alarm CAN LOST. No retry: there is nothing left to lift. Train held, because a can on the land can be inside the train outline. A person clears it. | SHEET for the action. 400 ms and 3 s from SCRIPT (bench beam 2). Use of the TOP beam here is UNVERIFIED |
| 7 Plates open | Release: 3.0 mm back at 10 mm/s. Open: to HOME at 40 mm/s. Driver off. | Both HOME switches made. | Release 800 ms. Open 2500 ms | Driver off. Alarm PLATES NOT HOME. Train held: the plates are in the train's path. | SCRIPT. "Train held" from SHEET |
| 8 Train released | Board sends RELEASE to the Pi. | Only with both HOME switches made and the can-on-car sensor clear. Then the car-in-position sensor clears and block detection shows the train gone. | 20 s | Reported only. The lift may go on. | SHEET. The message and the link to the Pi are not defined yet |
| 9 Cart lowers, pegs push the can out | Lift runs down 1350 mm by step count at 30 mm/s with a ramp at each end (about 46 s). Light bar red. The last 18 to 20 mm run slow at low current. Over the last 15 mm two pegs come up through the cart floor and roll the can over the lip into the tray. | Top switch open after 15 mm of travel. No limit switch made on the way. At the bottom: CART-EMPTY beam clear and TRAY beam blocked. The beams are read only with the cart standing at a stop, so the can is not watched on the way down (the sheet asked for it). | Down 62 s. Slow section, peg push and beam times: not defined yet | Motor stops. Alarm LIFT. No retry: a hand or a jam is possible. CART-EMPTY beam still blocked after the push: the can is still aboard; action not defined yet. The cart must not lower the last 15 to 20 mm while the TRAY beam is blocked. | Travel, speed, 62 s and switch checks from SCRIPT. Catcher, slow section and beams UNVERIFIED (concept) |
| 10 Can taken | The can waits in the fixed tray. The cart does not wait. Light bar green once the cart has left. | TRAY beam clear. The lift script (written before the catcher) used: beam blocked 400 ms, then clear for 5 s without a break. | None. Not taken after 120 s: reported, light stays green | Whether a new train is accepted while a can is in the tray, and which side holds that rule (Pi or lift board): not defined yet. | UNVERIFIED. 400 ms, 5 s and 120 s from SCRIPT |
| 11 Cart returns | Lift runs up at 30 mm/s to 20 mm below the top, then 8 mm/s to the top switch, then 3 mm back down. With the catcher this starts as soon as the cart is empty, before step 10 ends. Light bar red until the cart has left. | Top switch found within 2 mm of the step count. TOP beam clear for 1 s. | Up 64 s | Motor stops. Alarm LIFT. Step 0 stays not ready. Top switch more than 2 mm from the count: "steps lost" note. Not found 40 mm past the count: fault. | SCRIPT. Start before step 10 ends is UNVERIFIED |

## Fault cases

| Case | How it is seen | What the machine does | Basis |
|---|---|---|---|
| 1 No can on the car | Can-on-car sensor reads no can at step 2. | No lift cycle. Train released. Reported as NO CAN, not a fault. | SHEET |
| 2 Two cans | A second can cannot be on one car. A can already in the cart: TOP beam blocked at step 3. A can still in the tray when the next cart arrives: TRAY beam blocked at step 9. | No lift cycle while the TOP beam is blocked; the train waits up to 90 s, then alarm. Tray full: the cart does not lower the last 15 to 20 mm. With rigid pegs the second can is lifted to the cart roof 0.5 mm before the bottom stop and the motor stalls on it (EST); sprung pegs limit this to about 20 N (EST). What the cart does next (hold the can, report "waiting"): not defined yet. | First part SHEET. Tray-full part UNVERIFIED, from the catcher concept |
| 3 Can jams on the wall plate or the land | Can-on-car sensor clear, TOP beam not blocked in 3 s (step 6). | Alarm CAN LOST. Plates go HOME. Train held until a person resets: the can may be inside the train outline. | SHEET, part names changed |
| 4 Can misses the cart | Same as a jam: TOP beam not blocked in 3 s. | Same. The sensors cannot tell a jam from a miss. At the bottom: a can that does not leave the cart shows as CART-EMPTY beam blocked; a can that leaves the cart and misses the tray shows as both beams clear. Action for both: not defined yet. | First part SHEET. Bottom part UNVERIFIED |
| 5 Power loss mid-cycle | At power-up the board does not know the step. | Lifter: no move toward the track. Read all switches. If a HOME switch is not made, open slowly on the low current until both are made (limit 6000 ms); never close to find HOME. Tell the Pi NOT READY until both are made. Lift: the position is not trusted; the script homes upward at 10 mm/s to the top switch. With a can aboard at power-up (TOP or CART-EMPTY beam blocked): whether to deliver or return is not defined yet. Hold of a loaded cart with the power off is an estimate and is the open item under rule D-540 (see README). A can left on the car is lifted only on a new request from the Pi. | Lifter and lift homing from SCRIPT. Last sentence SHEET. Rest UNVERIFIED |
| 6 Train moves during a cycle | Car-in-position sensor clears, or the Pi reports movement, while a HOME switch is not made. | Plates to HOME at once. STOP to the Pi. Alarm. The sheet proposed a second HOME contact in the feed of the station block; the pinch study records the coordinator's requirement that the second HOME contact reports "not home" and does not cut track power. The train side of this interlock is not designed (D-481). | SHEET, part names changed |
| 7 Stepper loses steps | Lifter: a HOME switch still made after 4.5 mm of closing, or the two HOME switches opening more than 1.0 mm apart. Lost steps later in the lift are not seen without IN switches; with the beams fitted they show as CAN STUCK. Lift: top switch found more than 2 mm from the count on the way back. | Lifter: as step 4. Lift: note at 2 mm, fault at 40 mm. | SCRIPT |
| 8 Switch fails | Lifter: an IN switch made before 6.0 mm. Lift: both limit switches made, a limit switch made where it should not be, or the top switch not found. A broken top switch lead reads "not made": homing then runs the cart onto the top pad and the motor stalls there for up to about 137 s (EST). | Motor off. Alarm. No retry. The fix for the broken top lead (normally closed wiring, or a shorter homing limit) is not defined yet. | SCRIPT. "No retry" from SHEET |

## Not covered by any source

1. The messages between the station boards and the Pi, and the link they use.
2. Behaviour on a missed Pi heartbeat or a lost link.
3. The STOP button at the station: the bench scripts turn the driver off and do not reopen the plates. Whether STOP on the lift turns the driver off or stops and holds with a can aboard is an open question in `gondola_lift_test_kit/README.md`.
4. The split of inputs between the two Rev H boards for the full station.
