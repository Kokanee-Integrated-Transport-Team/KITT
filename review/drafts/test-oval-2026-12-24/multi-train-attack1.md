# Attack 1 on the KITT multi-train logic (draft 1)

Written 2026-12-24. Paper only. Target: `multi-train-logic-draft1.md`. Used: the brief, the firmware check, revision 4 appendix A and sections 7.4 to 7.7 and 9. Model: `multi_train_attack.py` in this folder, run with Python 3.11. Lengths, stand sizes, speeds and times are left out on purpose. "Model" after a finding means the script shows it. "Argued" means I traced it by hand from the text.

## Verdict

**Not ready. Three BLOCKING findings, eleven SHOULD, seven MINOR.**

The core idea holds up: a route task with no loco that owns the blocks, `IFRESERVE` that never waits, and a driver that only sets speed. With an honest broker and at most one fault the model found, inside its search limit, no two trains in one block and no throw under or in front of a train. What breaks is at the edges of that core:

1. The run-through hand-over lets the onward route free the stand **in front of** the running train on one stale sensor frame.
2. After any train stop, **resume can never work** for an automatic train. The only way back is a command station restart, which makes every train lose its proof.
3. The coupling procedure of 6.3 **cannot be done in the order written**: once CV19 is set on both units, no command moves one unit alone.

None of the three needs a behaviour to be cut. Each has a small fix, given below. The model was re-run with the fixes for 1 and 2 and no longer shows them.

## What the model covers, and what it does not

**Covers.** Route task states R0, R1 (gate and throws as one step), R3, cancel, A, B, C, A', B', C' with retry. Driver start, body, run-through hand-over, halt, arrive, resume. Timer as "alive while DRVON_c is set, or until T_end; then END_c". Reservations of blocks, DRV, TMR, CLAIM. Latches HELD, READY, DRVON, HALT, LINK, THRU, END, RETRY. The block guard. The Pi's EMPTY latches as a function of where trains really are. Two or three trains on the oval, one way round or opposite ways, all 16 legs. Every reservation opcode of the route and the driver is its own step, and steps of different tasks are interleaved in any order. That is more orders than the firmware's strict round robin allows, so part 2 of the script checks the one race where the difference matters with the opcode counts of the listing.

Requests: route starts and cancels at any moment (honest mode), and in nonsense mode also a driver start for any train on any ready leg, a second task for an address, THRU at any time, retry and resume at any time.

Faults, at most one per run: an EMPTY latch that reads clear when it should be set (stale node, late frame, detector stuck occupied, lost LATCH); an EMPTY latch that reads set when it should be clear (lost UNLATCH, detector stuck clear, with the end beams still working); lined or head proof lost on a curve (node restart); a train that stalls; a Pi train stop whose HALT latch is lost; an operator full stop. Free events: a Pi train stop, the 10 s self-cancel, T_end.

Checks: two trains in one block; a throw with a train in the curve or moving toward it from the next stand; a train in an unreserved block; a block freed ahead of a train whose driver is alive; a driver alive with no route task; a train moving again after a train stop with no resume; reservations, DRV, TMR, CLAIM or the latches DRVON, LINK, READY left over with no task alive; and, from every stopped state, whether any order of retry and resume gets the train moving again.

**Does not cover.** Lengths, beams inside a block, speeds and all times. The limit latches V1 to V3 as separate per-curve latches (the honest Pi's limit is folded into "stop when wholly in the destination"). Hand driving and request latches. The recovery crawl. The register and arm sequences. Locate moves. CV19 and tags. A Pi or command station restart (both end in a full stop with flags at zero). Detectors on a dead district. A train that parts, runs on or is moved by hand. The dispatcher's planning rule (the coordinator's `leg_model.py` covers that). Those were attacked by hand.

**Limits of the search.** No run finished: each was cut at 800,000 states (run 0 at 60,000), breadth first, so every sequence up to about 30 steps was tried and longer ones only in part. "None found" below means none inside that limit, not a proof. States are stored by a 64-bit hash. At most two route tasks are alive at once. The runs:

| Run | Set-up | Result |
|---|---|---|
| 0 | draft, tasks in any order, no fault | driver alive on a cancelled route, 19 steps (S1) |
| 1 | draft, honest broker, 2 trains one way, one fault, one train stop | stand freed ahead of a through train after one stale EMPTY, 30 steps, found by the search unaided (B1); a Pi e-stop undone by a live driver when HALT is lost, 16 steps (S3); resume check (B2) |
| 2 | draft, honest broker, 2 trains, no fault | nothing |
| 3 | draft, honest broker, 3 trains, no fault | nothing |
| 4 | draft, one train each way, 16 legs, EMPTY faults | B1 again, 30 steps |
| 5 | draft, nonsense requests, no fault | resume during a cancel, 16 steps (S2); a driver for a train that is not on the leg, 13 steps (the Pi-alone match the draft admits, and M3) |
| 6 | fixes for B1, B2 and S1 switched on, as run 1 | B1 gone; resume works from all 82 stopped states; the lost-HALT case stays (S3 is not fixed in the model) |
| part 2 | driver start against cancel, strict round robin | safe with 3 or more opcodes in the gap; the listing has 7 |
| part 3 | fixed scenarios 1, 1b, 2, 3, each with and without its fix | as B1, S2, B2 below |

---

## BLOCKING

### B1. Run-through: the onward route frees the stand in front of the train on one stale frame

Breaks: 3.3 state A, 3.4, and 3.2 "why a reservation is never freed under a train" point (2). Shown by the model (part 3, scenarios 1 and 1b).

The release test of state A is "EMPTY_s1 set and EMPTY_c clear". It was written for a train that stands in s1 when the driver takes the leg: EMPTY_s1 is then clear and can only become set by the train leaving. In a run-through the driver takes the onward leg L2 while the train is still one block back. L2's origin (the stand s2) is empty then, as L's own gate required. So the whole protection is that EMPTY_o, the latch of the next curve, stays set. But "EMPTY clear" is also what every stale, late or unknown reading gives (D-395). The test reads the fail-safe side of a latch as proof that a train is there.

Sequence (train in B3 runs L01 to B5 and through on L06 to B4):

1. Route L01 ready, driver starts, train leaves B3.
2. Route L06 (B5, B1, B4) is started for the run-through. Its R0 passes because HELD_B5 was set by L01. It becomes ready. The Pi sets THRU_L06.
3. The driver takes DRV_1, TMR_1, CLAIM_L06, sets LINK_1 and DRVON_1. Route L06 goes to state A. The train is in B2.
4. One fault: a node that reports for B1 misses two frames (250 ms), or restarts, or D-B1 flickers. The Pi clears EMPTY_B1, as it must.
5. Route L06, state A: EMPTY_B5 set, EMPTY_B1 clear. It runs `UNLATCH(HELD_5) FREE(5)`, sets head Ho to Stop and goes to state B. `FREE` has no owner check (firmware check section 3), so the reservation L01 took is gone.
6. B5 is now unreserved and unheld with the train about to enter it at leg speed. On the oval no other route can take B5 at this moment (every leg into B5 needs B1 or B2, both held), so the result is: the train enters B5, the block guard finds B5 not empty and not held, full stop with power off. Route L06 sits in B for ever waiting for B4 to become occupied, so B1 and B4 stay reserved until the command station is restarted.
7. With a node restart instead of a late frame (scenario 1b): L06 goes to A', the train is e-stopped in B2 (a train stop, cause 10), and the loop of A' frees B5 the same way. After retry and resume the train enters an unheld B5: full stop.

On a layout where a stand can be reached over a third running block, or on the oval once "each turnout is its own section", step 6 lets a second route take the freed stand while the first train runs toward it: two trains for one stand with one fault. That is why this is BLOCKING and not SHOULD.

The same test is hit without any sensor fault when the Pi stops: the guard clears the Pi-set latches one opcode per pass in id order, EMPTY_B1 and EMPTY_B2 (231, 232) before the stands (233 to 236), so for a few passes every onward route in A or A' sees "stand empty, curve not empty". Argued.

Smallest fix, behaviour kept:
- The Pi sets a second latch per block, OCC_b: detector occupied, proven, fresh. Stale or unknown sets neither EMPTY_b nor OCC_b.
- State A and A' release on "EMPTY_s1 and OCC_c". State B goes to C on OCC_s2, not on "EMPTY_s2 clear".
- With that the model shows no early release (scenario 1 with the fix). Six more latch ids; ids are free.

### B2. After a train stop, resume never works for an automatic train

Breaks: 5.3 step 4, 8.5, 4.7, 10.5 (timer 702), 10.6 (resume), 10.4 (sequence 1302), section 12 row L7. Brief item 9 (recovery) cannot work. Shown by the model (resume check, and part 3 scenario 3).

1. A driver starts on curve c. It takes TMR_c and starts the timer. The timer ends only when DRVON_c clears or T_end (40 s) has passed (4.7).
2. Train stop. The driver runs 561 and ends. DRVON_c stays set: only the route task clears it, at release. So the timer lives on and holds TMR_c.
3. The person gives retry (HALT_c cleared, READY set), then resume. Resume 521 passes READY, HALT, CLAIM and DRV and fails at `IFRESERVE(TMR_c)`. Refused.
4. At T_end the timer runs `IFNOT(HAND_c) LATCH(END_c)` and ends. TMR_c is free now, but END_c is set. Nothing clears END_c except a route task "at ready" (10.2), that is R3 of a new route. The retry path (1302) clears only HALT_c.
5. Resume again: passes every test, `FOLLOW(441)`, first round `IF(END_2)`: halt, HALT_c set again. Retry clears HALT_c, END_c stays. For ever.

Model: of 92 states with a train stopped by a train stop and its driver ended, resume set the train moving again from none, in any order of retry, resume, task steps and timer events. With the fix below: from all 82.

So every train stop of an automatic train ends in "press the stop": a command station restart and the locate move for all trains (8.3). The two stop levels then give nothing over revision 4. A hand movement fares better: no END_c for it, so resume works once T_end has passed, with SLOW_c set.

Smallest fix:
- A latch DLIVE_c set by the driver at entry and cleared at every driver exit (561, 581, the through hand-over). The timer polls DLIVE_c in place of DRVON_c, so it ends within 0.5 s of its driver.
- Retry (1302 and the B', C' twins) also clears SLOW_c and END_c.
- The broker sends resume only after `</>` shows TMR_c free.

### B3. The coupling steps of 6.3 cannot be done in the order written

Breaks: 6.3 steps 3, 4, 5; 6.2 (the reason for CV19); R-85, R-86. Argued.

6.2 rests on this: with CV19 set, a unit obeys the consist address and ignores its own. Then:

1. Step 3 writes CV19 on both units.
2. Step 4 says "each unit alone on the consist address ... pulsed at the crawl". Both units are on live track and both now answer the consist address. The pulse moves **both** at once. Nothing can move one alone. Under the exclusive crawl ("one address at a time") two vehicles move with one person watching. If they stand in one block and one has the wrong bit 7 they close on each other, which is the very fight step 4 is meant to find with the units apart.
3. Step 5 says a person drives one unit up to the other. The only address either obeys is the shared one. If the facings are right they move the same way at the same speed and the gap never closes. If own addresses still work with CV19 set, 6.2's premise and row L11 are false. Either way the step fails.
4. Coupling by hand needs the stop pressed, which restarts the command station and voids the step 1 proofs (8.3, 8.4).

Smallest fix (order only, no new part):
1. Unit B first: write CV19 on B, pulse the consist address. Only B moves (A still has CV19 = 0). B proven apart.
2. Write CV19 = 0 on B again (programming track, or on the main if T7 shows the decoder takes a write on its own address while in a consist). Prove it: B moves on its own address.
3. Write CV19 on A, pulse the consist address: only A moves. A proven apart.
4. Coupling move: B on its own address, at the crawl, up to A. A holds still, because the consist address has a stored stop.
5. Write CV19 on B (the value already proven in 1). Then step 6 as written (first coupled move at the crawl, tag order).
Add to T7: a write on the main to a unit's own address while CV19 is set.

---

## SHOULD

### S1. A driver cannot take a cancelled route only because the cancel happens to be nine opcodes long

Breaks: 3.3 cancel, 10.4 (1361), 10.5 (401, and the through branch of 441). Model: run 0 (any order) shows a driver alive with no route task and its blocks freed; part 2 shows strict round robin hides it while the cancel keeps three or more opcodes between `UNLATCH(READY)` and `FREE(CLAIM)`. The listing has seven.

Sequence in any-order scheduling: the driver's `IFNOT(READY_1)` passes; the route's cancel takes CLAIM, clears READY, frees c, s2 and CLAIM and ends; the driver then takes DRV, TMR and CLAIM and runs with no reservation, points unlocked and heads at Stop.

Why it matters now: the firmware check (change 1) tells the generator to shrink the listing with shared parts and `CALL`. Nothing in the draft says the opcode count of the cancel is a safety property. A generator that folds the cancel into `CALL`s with fewer than three opcodes in that gap opens the race.

Fix: in 401 and in the through branch, test READY_L again in the opcode after `IFRESERVE(CLAIM_L)` succeeded; if clear, free CLAIM, TMR, DRV and refuse. Then no order of opcodes can do it (model: fix_claim).

### S2. A resume sent while a ready route cancels itself is accepted

Breaks: 9.1 ("any of these in any order is safe or refused in EX-RAIL"), 10.6. Model: run 5 and part 3 scenario 2, in strict round-robin order.

1. Route L is ready and no driver has taken it. Its 10 s run out. 1361 runs `IFRESERVE(CLAIM_L)`: taken by the route itself.
2. In the same round a resume for L arrives (a broker fault, a stale or repeated message, or a dispatcher that sends resume in place of start). Resume tests READY_L: still set, the route clears it one opcode later.
3. Resume tests "CLAIM_L is held": true, the cancelling route holds it. Resume cannot tell a driver's claim from the route's own.
4. Resume takes DRV_c and TMR_c and follows 441. The route frees c, s2 and CLAIM and ends.
5. The train leaves its stand into a curve nobody holds. The block guard gives the full stop about 0.5 s after it enters. If another route has just taken that curve, the guard is silent and that route may be moving the points.

The window is about two rounds in every self-cancel. It needs a wrong request, so SHOULD.

Fix: resume also needs DRVON_c set (only a driver that took the leg sets it; a cancel never does). Model: refused with the fix.

### S3. The per-curve keys outlive the curve's holder

Breaks: 3.1 ("a curve has one holder, so two sets of latches serve any number of trains"), 3.3 state C, 10.2. Argued.

A driver reads HALT_c, END_c, SLOW_c, V1_c to V3_c, HAND_c and RQ_c by curve key until it ends. The route frees the curve at EMPTY_c, which comes before the train is berthed (the rear still has to clear the entry beam) and 3 s before the driver frees DRV_c. In that time:

1. A new route L' takes c. At R3 it runs `UNLATCH(HALT_c) UNLATCH(SLOW_c) UNLATCH(END_c)`. A train stop just latched for the old train (overrun beam, cause 7, or "stop train k") is wiped before the old driver's round reads it. The old driver then sends its crawl speed again and overrides the Pi's own e-stop.
2. The Pi must set V1_c for the new train before its driver starts (441 ends at once on V1_c clear). The old driver reads the same V1_c and does not stop at its berth.
3. The other way round: HALT_c left set for the old train stops the new train at its first round.

Also inside one route: the release in C runs `UNLATCH(HALT_c)`. A HALT_c latched by the Pi between the route's `IF(HALT_2)` and that opcode is lost, while the driver is still crawling into the stand.

The model shows the building block: a Pi e-stop with no HALT seen by a live driver is undone at the driver's next round (run 1, "motion after train stop", 16 steps). 5.4 (a) catches it if the Pi is healthy, by a full stop.

Fix: (a) R3 becomes ready only after `IFRESERVE(DRV_c)` and `IFRESERVE(TMR_c)` both succeed (freed again at once): no driver and no timer of an earlier movement is alive on the key. (b) The release in C does not clear HALT_c; the next R3 does. (c) The Pi re-latches HALT_c every pass until event 44. For a larger layout, key these latches by movement slot, not by curve.

### S4. "EMPTY clear" used as proof of a train at B to C, and EMPTY on a dead district

Breaks: 3.2 point (2), 3.3 states B and C, 8.4. Argued.

1. State B goes to C when EMPTY_s2 clears. One stale frame from a node of s2 does that with the train still in the curve. The route sets Hf to Stop in front of the train and stops watching Hf and To. The train passes a head at Stop with its route intact. No collision follows by itself, but a head is wrong and state C's release then rests on EMPTY_c alone.
2. EMPTY_b as defined (3.2) is "detector clear and proven by loop-back, beams clear, 0.3 s, fresh". A current detector reads clear when the district is dead. After any full stop with the Pi alive (causes 12, 13, 14, 16, 19) every train that stands between beams reads EMPTY. A train stopped with its head in s2 and its tail on the destination turnout between the toe beam and the leg beam (the blind length of revision 4 7.5) gives EMPTY_c: state C, or C', frees the curve, clears HALT_c and HELD_c and ends, with the tail still on the points. After power-on the curve is occupied and unheld; arming is refused; a person must use the crawl. No route can throw there meanwhile (the node's own beam holds). The draft does not say EMPTY needs the district live. If the broker already does this, the point falls.

Fix: OCC latches as in B1; EMPTY_b is set only while the district latch of that block is set; no release test runs while 202 is set.

### S5. Head Hf shows "through" for a train that must stop

Breaks: 3.3 state A, 10.4 (341), 14.1. Argued.

341 sends the through aspect on Hf when READY of any onward leg is set. Train Z leaves B5 by L05; READY_L05 stays set until Z arrives. Train W follows into B5 by L01 (2.5). L01's route sees READY_5 and shows W the through aspect, while B1 beyond is occupied by Z and W has no onward leg. Speed is still capped by the limit latches, so nothing collides, but the head tells a hand driver and PR #263's rules something false.

Fix: `IF(LINK_o) IF(READY_L2)`: LINK_o is set only by this route's own driver at its through hand-over.

### S6. A hand movement turns automatic at a through hand-over

Breaks: 7.1, 3.4, 10.5 (481). Argued.

481 is "441 with the speed lines replaced", so it keeps the through branch, which follows the automatic body of L2 on the other key. 11.1 rule 19 mirrors only the limit latches to that key. If HAND_o, RQ_o and HALIVE_o are not set there, the driver runs at the limit whatever the person asks, and a closed Throttle no longer stops it. The Throttle's stop request then does nothing; only the red button does.

Fix: the hand body has no through branch (a hand movement is one leg). If run-through by hand is wanted later, the hand-over must follow the hand body of L2 and the broker must set HAND, RQ and HALIVE on both keys before THRU.

### S7. The recovery crawl checks no reservation, no claim and not ARMED

Breaks: 7.3, 10.6 (621), section 12 row L5. Argued.

621 needs the token, 202 clear, HALT_c, HAND_c, DRV_c free and the leg's turnouts lined "as they lie". HALT_c can be left over from an earlier stop (it is cleared only at the next R3 or release), and the broker may latch it (allowlist). So a recovery crawl is accepted for any address with no stopped route on c, with c held by another train's route that is still throwing, or unarmed, when the block guard is off and "if it leaves them, the block guard gives the full stop" is not true.

Fix: 621 also requires ARMED, HELD_c, DRVON_c, and `IFRESERVE(CLAIM_L)` to fail (as resume does). The route task then exists and holds the points.

### S8. A claimed leg cannot be given up, and a stand cannot be un-registered

Breaks: 3.2 "why a reservation is never left held", N3, N5, 8.4 step 3. Argued.

A train that never leaves its stand (dead decoder, "departure not proven") leaves its route in A' holding c and s2 for ever. Cancel works only before a driver took the leg. A stand registered for a train that the commissioning crawl then moves away stays held. In both cases the only release is a command station restart, and that costs every train its proof.

Fix: in A', on a person's "abandon", if EMPTY_c and EMPTY_s2 are set and OCC_s1 is set: Stop to the heads, free c, s2 and CLAIM, keep s1, end. And an un-register sequence, unarmed, for a stand that reads EMPTY.

### S9. A stale RETRY latch, and who may send retry and resume

Breaks: 5.3 step 4 ("nothing moves again by itself"), 9.1, 10.2. Argued.

RETRY_c is cleared only by a stopped route task. A retry sent when no route on c is stopped stays latched. The next train stop on c is then "proven again" by the route with no person looking: HALT_c is cleared about 250 ms after it was set. And 9.1 lists retry and resume among the dispatcher's requests. EX-RAIL cannot tell a person from the dispatcher, so "a person's act" after a train stop is the Pi alone and is not in section 12.

Fix: the Pi clears RETRY_c in the next pass, as CANCEL_c; every R3 entry runs `UNLATCH(RETRY_c)`; the broker takes retry and resume only from the screen; add the row to section 12.

### S10. The timer of an onward leg starts at the claim, not when the train enters the leg

Breaks: 4.7, 3.4. Argued. The size of the effect depends on times, so this needs the measurements.

At the hand-over the driver starts the timer of o while the train is still in c. SLOW_o is set T_slow after the claim, so a through train loses leg speed for most of L2. END_o comes T_end after the claim and must cover the rest of L plus all of L2. The 6 s check reads V2_o, which is only right if the Pi mirrors it. Continuous laps then run at stand speed, or stop "late" with nothing wrong.

Fix: the timer of o waits for OCC_o (with its own longer limit) before it starts T_dep, T_slow and T_end.

### S11. Uncoupling has no proof, and a consist address can be used again

Breaks: 6.3 (uncoupling), 6.2. Argued.

`<w addr 19 0>` has no acknowledgement (firmware check U11). If the write fails for one unit, that unit still obeys 100 + n and ignores its own address. If a later coupled train gets the same number, the parked unit drives off with it: a train moving with no authority. The block guard stops it once it leaves its stand.

Fix: after the write, each unit must move on its own address in a watched pulse before the uncouple entry is accepted; a consist address is not used again until every unit that had it has passed that test.

---

## MINOR

- **M1.** CANCEL_c is set for one broker pass (100 ms). R3 reads it once per 500 ms round. Most cancels are missed; the route then waits out its 10 s. Let the route task clear CANCEL_c, as it does RETRY_c. (3.3, 10.2. Argued.)
- **M2.** THRU set late, after L's route has ended, leaves LINK_o set with nobody to clear it. Later drivers on o then also obey HALT_c of another train: over-stopping, on the safe side. Clear LINK_o in R3 of every route on o. (3.4. Argued.)
- **M3.** Row L10 and F44 say a second start for an address fails at DRV or CLAIM. True for the same leg. A start on another ready leg over the other curve is accepted (model, run 5: "driver alive for a train not on its leg"). Only broker rule 14 stops it. Say so in section 12. (Model.)
- **M4.** A Pi full stop is one `</ START 967>`. One lost line loses it. State that it is sent every pass until 202 is read back, with `<0>` after it as revision 4 does for the operator stop. (5.4, 11.1 rule 17. Argued.)
- **M5.** Firmware check change 2: the `</>` listing can hold the loop for 0.2 s. The 0.3 s read-back of 5.4 (a) and the "fresh `</>` within 300 ms" of rule 14 then fail by themselves: full stops and refused starts with nothing wrong. Do not send a listing while a train stop is being proven. (Argued.)
- **M6.** The hand-alive guard line uses DRVON_c, which stays set while a route rests in C. Closing the Throttle after arrival latches HALT_c on a train at rest and forces a retry. Use the DLIVE_c latch of B2. (10.3. Argued.)
- **M7.** R3 does not test EMPTY_c or EMPTY_s2 again during its 10 s. An intruder into a ready route's blocks is then seen by the Pi alone (cause 14). Two more `IFNOT` lines in the R3 round give EX-RAIL its own check. (3.3. Argued.)

---

## Tried and not broken

- Two route starts in one pass for legs that share a curve, a stand, or both: `IFRESERVE` gives one winner in every interleaving (model).
- Two driver starts for one leg, and a repeated start line inside the token window: the second fails at DRV_c or CLAIM_L and sends no speed (model; token race as the firmware check says).
- A driver start against a cancel under strict round robin with the listing's opcode counts: refused (part 2). See S1 for the margin.
- A throw under a train or in front of a train leaving the next stand, honest broker, any single fault of the model: none found. The curve's reservation and the EMPTY gate hold.
- Two trains in one block, honest broker: none found with any single fault of the model for two trains (one way and opposite ways), and none with no fault for three trains. All inside the search limit.
- A stale or late THRU: the driver can only take a route that is ready and unclaimed, and such a route always belongs to the stand it is running into. CLAIM stops every other case.
- A route start repeated late, or for a stand whose train has left by another leg: it holds real blocks, throws only in an empty held curve and cancels itself. Wasteful, not unsafe.
- Leaks after cancel, after a refused start, after a normal arrival and after a run-through: no reservation or DRV, TMR, CLAIM left with no task (model).
- A stale SLOW_c or END_c from the old timer against the next route's R3: the old timer ends within 0.5 s of release and R3 cannot come that soon.
- The HELD mirror against the block guard in the passes between `IFRESERVE` and `LATCH(HELD)`, and at release: the block is EMPTY at each of those moments.
- A full stop in every route state: reservations kept, nothing thrown, drivers end (model, operator stop as the fault).
- A command station restart at any step: flags zero, power off, 8.3. A Pi stop: 964, except the sweep order noted in B1.
- An EMPTY latch stuck set on the origin, curve or destination with the end beams working: no release under a train found (model).
- Deadlock inside the mechanism: no wait is unbounded except the release waits; the stuck cases are B1 step 6, B2 and S8.

Known and stated by the draft, so not counted: the address-to-stand match is the Pi alone (L1; model run 5 shows it); a decoder that ignores commands (O2); every sensor through the Pi (O3).
