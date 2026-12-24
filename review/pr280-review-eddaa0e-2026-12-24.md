**Verdict (Ron XXIII, 20:18 UTC 2026-12-24 (13:18 Vancouver, UTC-7)): changes needed.** 4 BLOCKING, 11 SHOULD, 12 MINOR. The review below was written without a verdict, which was held for Ron.

**Ron's rulings:**

- **B1 accepted.** Every throw takes the turnout's reservation; `<T>` and `<a>` are refused at the port owner.
- **B2 accepted.** A block-clear check in the gate, and after any restart nothing moves until a person has located and registered each train.
- **B3 accepted.** A sticky PI_LOST that only a person clears.
- **B4: one rule for both texts, the oval's.** Lined is proven by the point contacts, fresh. The beams must be clear before and during a throw and before a signal clears, but a train that holds the route does not cancel its own proof by standing in the beam. No PASS. This answers the author's OQ-3; it is Ron's advice until the host has decided it.
- **Kept from the note:** the expiry per turnout, and THROWN as a backstop.
- The note must be rewritten for several trains in both directions (D-692, D-693, D-701, D-702). Draft 2 of the oval logic will be the base, so the author should wait for it before a large rewrite.

# SAFETY review 1 of KITT PR #280, head eddaa0e5621a3271879d00034eab206db63483a8

File reviewed: `docs/turnout-confirmation.md` (535 lines, docs only), author joe-braun-FLOW, committed 2026-12-24 12:37 UTC.
Read only. No repository edit, no checkout, no push, nothing posted, no hardware.
No pass or fail verdict is given here: the verdict is held for Ron.

Counts: 4 BLOCKING, 11 SHOULD, 12 MINOR.

Sources read:
- The note in full (`git show eddaa0e:docs/turnout-confirmation.md`).
- `origin/main` at be6ce10: `services/pi_services/supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py` (header), `throttle_modes.py` (raw command lists), `kitt/ex-csb1/myConfig.h`, `kitt/ex-csb1/myAutomation.ino`, `kitt/layouts/oval-4x8/myAutomation.ino` and `README.md`, `CLAUDE.md` (the cited rules).
- `decisions.md` rows D-001, D-204, D-215, D-249, D-255, D-302, D-317, D-329, D-330, D-395, D-400, D-408, D-412, D-440, D-441, D-451, D-548, D-567, D-587, D-589, D-670, D-692, D-693, D-701, D-702.
- Public DCC-EX CommandStation-EX at tag `v5.6.6-Prod`. The tag exists and points at commit 289a42e5, as the note says (`git ls-remote`). Read by line number: EXRAIL2.cpp, EXRAIL2Parser.cpp, EXRAIL2.h, DCC.cpp, Turnouts.cpp, EXRAILMacros.h (the cited parts only).
- Oval drafts: `multi-train-logic.md` (sections 1, 3, 10.1 to 10.3, 14), `multi-train-firmware-check.md` (change list, sections 2 to 4), `multi-train-attack1.md` (headings), `multi-train-requirements.md` (turnout rows). These are drafts under attack. They were compared, not trusted.

Timing fact that matters: the note was committed about six hours before D-692 (18:33 UTC), D-693, D-701 and D-702. It cites none of them and is written for "the train".

---

## 1. Sections 5.3 and 5.4 stepped by hand

Notation: K = number of live EX-RAIL tasks. One opcode of one task runs per main loop pass (EXRAIL2.cpp:527-535, verified). A new handler task is created at the event and runs in later passes (EXRAIL2.cpp:1612-1626, verified).

### 1.1 What holds

| Case | Result | Why |
|---|---|---|
| Latch left set by a crash, an old run or a killed task, then a gate | Not read as lined | The gate clears LINED itself and waits for a new set (5.4 "Confirm"). Holds as long as the Pi is not replaying an old record (S1) |
| `UNLATCH` lost once or many times, Pi alive, state "anything else" | Cleared in at most about 1.1 s | No FRESH is sent in that state, so task 901 times out. ATTIMEOUT polls each 50 ms (EXRAIL2.cpp:740-752, verified) |
| `UNLATCH LINED_N` lost for ever while the Pi sends "lined reverse" with FRESH | LINED_N stays set with LINED_R | Covered only by the rule "both set is not lined" (4.4) and the watch test "other position not set" (5.5). Sound, but the expiry does not cover it; say so |
| Refresh lands between the expiry task's timeout test and its `UNLATCH` opcodes | A good latch is cleared, back at the next refresh | Safe side. The task only clears (5.1), which is right |
| Pi stops, Pi power lost, USB pulled | LINED and PASS clear and `ESTOPALL` within about 1.1 s | Tasks 900 and 901. `ESTOPALL` exists at this tag and sets each slot to e-stop (EXRAIL2.cpp:682-685, DCC.cpp:1203-1213, verified) |
| Node reset | Boot counter changes, Pi clears, new records needed (4.3) | On paper only: no CAN message set exists (P5-105) |
| Node silent, CAN bus-off, gateway lost | Not lined after 1.25 s plus the stop chain of section 9 | Up to 2.7 s by the note's own count. See S9 |
| Points half thrown or moving | `MOVING` or `UNKNOWN`, not lined | Rests on the two contacts (D-395, D-567). Contact adjustment is not in the note |
| Points unpowered | Position proof does not depend on servo power. Node unpowered: silent, expires | |
| Both LINED set | Not lined | 4.4, 5.4 step 6, 5.5 |
| Two gates take the same turnout in the same passes | One wins | `IFRESERVE` tests and takes in one opcode (EXRAIL2.cpp:898-901, verified) |
| Second identical throw event while the handler runs | Dropped, THROWN already set | EXRAIL2.cpp:1612-1622, verified. If the gate's own `UNLATCH(THROWN)` falls between a foreign handler's first step and its end, the gate's own throw event is dropped and step 4 refuses after 1 s. Safe side |
| Expiry task dead at gate time | Refused by step 7 | FRESH stays set because the Pi latches FRESH before LINED. Sound for the gate, says nothing after the gate |

### 1.2 Where "lined" can be read, or a train can move, when it should not

| Case | Can it happen | Finding |
|---|---|---|
| A throw is commanded (Throttle `<T>`, console, another sequence) with a train inside its stopping distance | Yes. THROWN stops the train one watch round later, the points move at once | B1 |
| CSB1 restarts (or is restarted after `KILL ALL`, section 7 rule 3) with a train standing on or fouling points | Yes. Reservations and THROWN are zeroed, the gate tests no occupancy | B2 |
| Pi drops out for a little more than 1.0 s | `ESTOPALL` once, ALIVE back a few passes later, the watch can miss it, the sequence lives on | B3 |
| Train on the points | With IR in LINED and PASS never sent, every train e-stops on the points. With PASS, the begin test is undefined | B4 |
| Record delayed in the gateway, the USB path or the Pi and stamped at arrival | Yes. Reads fresh | S1 |
| Throw commanded shortly before or during a gate, node acts late | Yes. Steps 4 and 5 clear THROWN blind | S2 |
| Throw on a turnout that is not a DCC accessory turnout | Handlers never fire | S3 |
| LINED lost and set again inside one watch round | Yes. Loss is not seen | S7 |
| CSB1 reset not noticed by the Pi | Not specified how the Pi notices | S8 |
| Points moved by hand after the confirmation | Read as lined until the node's report arrives and the chain of section 9 runs. If the "at once" report is lost: up to 2.7 s | S9 |
| Confirmation of another route | LINED is per turnout and position, not per route. The reservation is what ties it to a route. So this rests on B2 | B2 |

### 1.3 Does each latch expire by itself (D-400)

| Flag | Expires alone | Note |
|---|---|---|
| LINED_N, LINED_R, PASS | Yes, about 1.1 s after the last FRESH, if task 90x is alive | Task death after the gate is found only by the Pi's `</>` read "every few seconds" (S4) |
| FRESH, ALIVE_FRESH | No. Used up by the task | A dead task leaves them set. Harmless alone |
| ALIVE, ALIVE_PROOF | Yes, by task 900. But they also return alone | B3 |
| THROWN | No, by design | Set means stop, so not expiring is the safe side. The note's summary line 2 ("each latch lasts about a second") is too wide (m2) |
| Reservations | No. Zeroed at CSB1 start | B2 |

A train already on or approaching the turnout when LINED expires: `ESTOP` to that train (5.6), reservations kept, nothing thrown, alert, a person. A train inside the reaction distance reaches or stops on the points. The note says so (section 9, last paragraph of the distance table). For a coupled train see S6.

### 1.4 Check-then-act gaps

1. Step 8 to first watch round: named by the note, one round. Accepted as stated, to be measured.
2. Gate passed, train running toward the turnout: the watch is detection only. Nothing prevents the event that removes the confirmation when that event is a command (B1).
3. Step 5 `UNLATCH(THROWN)` against a throw commanded just before (S2).
4. ALIVE sampled by the watch against a short loss (B3). LINED the same (S7).
5. "Confirm" twice 1.5 s apart against a record limit of 1.25 s: margin 0.25 s, and the Pi to CSB1 delay is not measured (S1).

---

## 2. Findings

### BLOCKING

**B1. A commanded throw in front of a moving train is detected, not prevented (5.3, 5.5, section 8 "A hand throw under a moving train").**
Problem: the design has no approach or route locking. `<T id 0/1/T/C/X>` is on the Throttle's allowed list today (`throttle_modes.py:306` on main). The handler latches THROWN some passes after the accessory packet is already queued (DCC.cpp:394-403), the watch sees it up to 0.2 s later, and the points are already moving. Section 8 names the node's IR refusal as the protection, but the beam is clear until the train is at the points, so a train 100 to 800 mm away at speed has no protection. With a long train the beam is also clear between cars, so the same holds under the train (D-693). D-548 keeps a hand throw allowed "with the node's IR and route-in-use checks", but the note gives the node no way to know that a route is in use.
Evidence: 5.3 lines "What the handlers catch"; section 8; `throttle_modes.py:306`; oval logic 14.1 row 4 and 14.2 row 6 (no `<T>`, a request sequence that must hold the curve).
Fix: every throw, by a person too, goes through an EX-RAIL request sequence that must take the turnout's reservation with `IFRESERVE` and fails if a route holds it. The port owner refuses `<T>` and `<a>` for a turnout id in the id table. Keep THROWN as the backstop for a throw that gets through anyway. State how D-548's "route-in-use" is met.

**B2. The reservation is the only thing that protects a train standing on points, and the note's own recovery wipes it (5.4 step 2, 5.6 steps 2 and 6, section 7 rule 3, section 11 row "CSB1 restarts").**
Problem: all flags are zeroed at EX-RAIL start (EXRAIL2.cpp:195, verified). Section 7 rule 3 requires a CSB1 restart after any `KILL ALL`, and the stop sequence sends `KILL ALL`. So after every stop, and after any CSB1 reset or power loss, every reservation and every THROWN is gone while trains may stand on or foul points. The gate (5.4) has no occupancy test: it needs Pi alive, a free reservation, position, IR clear. A beam can read clear with a train on the turnout (between cars, short of the beam but past the fouling point, on the other leg). A second train's gate then passes. 5.6 step 6 also gives no command for "a person clears the reservations": `</ FREE>` is refused by the Throttle (`throttle_modes.py:278`), so the restart is the only way, and it frees all of them at once.
Evidence: D-001 (never enter an occupied block, unknown is occupied); D-567 JQ-5; oval logic 3.3 R1 (EMPTY_c and EMPTY_s2 required) and 8.3 (after any restart each train is located and registered before arming).
Fix: say in the note that a reservation is a lock, not evidence. Add to the gate a positive "block clear" latch (D-587) for the turnout's block and for each leg up to its fouling point, or "held by this train". Add a recovery state: after any CSB1 start no gate passes until every train's place is proven and its blocks are held again. Name the command a person uses to release one stopped train.

**B3. A Pi dropout just over one second e-stops the trains once and then lets the sequences go on (5.2, 5.5).**
Problem: task 900 clears ALIVE on timeout and latches it again as soon as one ALIVE_FRESH arrives. If the Pi's refresh arrives while the timeout branch runs, ALIVE is clear for about 8 opcodes x K passes, a few milliseconds. The watch tests ALIVE once per round of about 0.2 s and can miss it. The locos are at e-stop, but the driving sequences are alive and their next speed opcode starts the train with no person. The note uses exactly this argument for THROWN ("a watch that looks a few times a second could miss the gap") and not for ALIVE. It contradicts 5.2 ("When the Pi comes back, nothing may move by itself") and D-441.
Evidence: listing 5.2; EXRAIL2.cpp:740-756 and 527-535.
Fix: a sticky flag PI_LOST that task 900 latches in the timeout branch and never clears. The watch stops on it. Only a gate with the train standing, started by a person, clears it. The oval logic does this with flag 202 plus lock and power off.

**B4. The mechanism is not defined for a train on the points, and the two documents choose opposite ways (4.2 item 2, 5.5, section 6, OQ-3).**
Problem: LINED needs IR clear, so the route's own train removes its own confirmation. The note's answer is PASS, whose begin test "is not settled" and is left to the unapproved PR #263; "until that exists, PASS is never sent", so 5.5 e-stops every automated train on the points. That is a stop, but it puts a train across a turnout on every run, which is the state B2 fails on. Pushed moves (cars first, D-701, D-702) and long trains whose gaps clear the beam (D-693) are not covered by the PASS rules at all. The oval logic removes IR from LINED and removes PASS (14.2 rows 2 and 3) and accepts that a foul after the gate is not caught.
Evidence: section 6 last two paragraphs; oval logic 14.2 rows 2, 3 and 14.1 row 11.
Fix: Ron and the owner choose one rule before any build: (a) LINED from contacts and freshness only, IR and block occupancy tested at the gate and before a throw, the train's passage told by beam order or block occupancy; or (b) PASS with a written begin test for facing, trailing and pushed moves. The note must not rest on #263 section 3.9 until that is decided.

### SHOULD

**S1. Staleness is bounded from arrival at the Pi, not from the sensing, and the "two different reports" claim has a 0.25 s margin (4.1, 5.4 "Confirm", section 9).**
Problem: a record is stamped "when it arrives". A burst released late by the adapter, the USB isolator path, the kernel queue or a paused Pi loop is stamped fresh, and the sequence numbers advance, so it passes 4.1. On the other side, a `LATCH` can wait in the port buffer while the CSB1 loop is busy; the pause of 1.5 s against a 1.25 s record limit leaves 0.25 s, and the note says the delay is not measured. So summary item 4 ("an old latch can therefore not release a train") is not shown.
Fix: put the node's own uptime in each report and let the Pi refuse when Pi time and node time drift apart by more than a stated limit; use the kernel receive timestamp; probe the CSB1 round trip with a command that answers and stop refreshing when it exceeds a limit; make the pause at least record limit + refresh period + worst measured delay. Bench test: delay the feed by 2 s and show nothing is lined.

**S2. Gate steps 4 and 5 clear THROWN without asking who set it (5.4).**
Problem: if a foreign throw was commanded shortly before, step 5 erases the mark. The settle of 2.0 s plus the double confirm only helps if the node starts to move within about 0.75 s (first confirm) to about 3.5 s (end of the gate) after the command. Section 9 allows 10 s for a throw. A node that acts late, for example one that waits for its beam, moves the points after the gate has passed.
Fix: if THROWN is found set and this gate did not just throw, wait the full longest-throw time before step 6, or refuse. Add a node requirement: a throw not started within a stated time is dropped and reported as refused.

**S3. The THROWN handlers fire only for DCC accessory turnouts (5.3).**
Problem: `VIRTUAL_TURNOUT` is a pin turnout on pin 0 (EXRAILMacros.h:744) and raises only the turnout event (Turnouts.cpp:121), not the accessory event. The oval sketch on main defines T1 to T4 as `VIRTUAL_TURNOUT` (`kitt/layouts/oval-4x8/myAutomation.ino:35-38`). Step 4 would then refuse, which is safe, but a throw in the watch would not be seen. Step 1 of section 13 does not list `ONACTIVATE`, `ONDEACTIVATE`, `ESTOPALL` or `IFRESERVE`, though the design depends on them.
Fix: add `ONTHROW` and `ONCLOSE` handlers for each turnout id beside the accessory handlers; say the turnouts must be `TURNOUT(id, addr, sub)`; add the four opcodes to step 1.

**S4. `KILL ALL` stays in the stop sequence, and the `</>` check has a cost nobody measured (section 7 rules 2 to 4).**
Problem: between `KILL ALL` and power off no expiry exists and every LINED latch stays set (EXRAIL2Parser.cpp:319-322, verified). The oval logic uses no `KILL ALL` anywhere. The `</>` listing is written in one call inside the main loop; the oval firmware check estimates about 0.2 s and could not settle whether the write blocks. If it blocks, each read stalls every watch and expiry, and section 9 does not count it. A task that dies after its gate is found only by this read "every few seconds".
Fix: end sequences by a sticky stop flag that every sequence tests, and drop `KILL ALL` from the stop; measure the loop pass during a listing before relying on rule 4; give the period and the limit a number.

**S5. The latch ids collide with the oval logic's table (section 3 against oval 10.2).**
Problem: both use 200 to 255 with different meanings. Examples: 204 is T1 THROWN here and part of "as revision 4" there; 206 is T2 LINED_R here and ARMED there; 211 to 224 are lined there; 255 is ALIVE_FRESH here and "head shows proceed" there; the note reserves turnouts on 200, 205, 210, 215, the oval reserves blocks 1 to 6 and never a turnout. The note asks for one table and has none.
Fix: one id table file agreed by Ron before either text is built, checked by the unit test the note already proposes.

**S6. Nothing on several trains, coupled units, long trains or both directions (whole note; D-692, D-693, D-701, D-702).**
Problem: (a) 5.6 step 1 e-stops "the train" with `ESTOP`, which acts on the task's one address. A coupled pair stops as one only through a decoder consist address (oval 6.2, CV19) or a command station consist (DCC.cpp:120-122, verified); otherwise one unit goes on pushing. (b) "Proven clear of it" (5.5) has no definition; a beam is clear between cars. (c) PASS assumes the head of the train is the loco. (d) Two gates that take turnouts in different orders refuse each other for ever. (e) A turnout under a standing train is covered only by the reservation (B2).
Fix: add a section per decision: which address is stopped, what proves the tail clear (block occupancy plus beam, never the beam alone), a fixed order of reservation, and the rules for trailing and pushed moves.

**S7. A short loss of LINED can pass unseen (4.4, 5.5).**
Problem: the Pi clears "at once" and sets again at the next refresh, 0 to 0.3 s later. The watch round is about 0.2 s and reads the pair "once more before stopping". A contact that opens and closes, or a beam that blinks, is then not a stop. For moving points that is the wrong side.
Fix: after any loss the Pi holds that turnout not lined for at least two watch rounds plus margin (for example 1 s), or a sticky per-turnout LOST flag like THROWN.

**S8. How the Pi notices a CSB1 restart is not said (4.2 item 6, 4.3 last bullet).**
Problem: the CSB1 serial is a CH340 bridge (phase 5 step 2 review, port table), so the port stays open over a reset of the ESP32. After a silent reset the Pi's next refresh sets LINED and ALIVE again within 0.3 s, with all reservations and THROWN gone. Whether opening the port resets the board is also not known.
Fix: a session latch the Pi sets once and reads back in `</>`, or the boot banner, with a test. Check on the bench whether a port open resets the board.

**S9. The times of section 9 have no source, and no rule follows from 2.7 s.**
Problem: every time is marked (R). 2.7 s leaves out a loop stall (S4), the packet queue (about 40 ms, an estimate in the oval firmware check) and the decoder. The note states the distance (831 mm at 60 scale mph) and then says only that a closer train "can reach the points". No highest approach speed or stand-off is derived. The oval logic works with 100 ms reports and a 250 ms record limit.
Fix: derive a speed limit by distance to the next turnout from the measured chain, or shorten the chain to the oval's figures. Until measured, state the crawl as the only speed.

**S10. Several tests of section 13 cannot fail, and key cases have none.**
Problem: bench tests 1 and 2 say "record the time" with no limit. Tests 5 and 6 say "it must refuse" without naming the check that must refuse, so a refusal for another reason passes. Test 4 shows only that a good train is not stopped. All bench tests are "with no train", yet the stopping claims need one. Missing: Pi pause of 1.0 to 1.3 s (B3); delayed feed (S1); two gates on one turnout; a throw between step 8 and the first watch round; CSB1 reset with a train on the points (B2); a throw with a train approaching (B1); a long train over the beam (S6); a dropped handler event.
Fix: give each test a limit and the expected reason line, and add the missing cases.

**S11. The claim that a console means the Pi is disconnected rests on the lost board's config (section 8).**
Problem: `kitt/ex-csb1/myConfig.h:21-22` on main has WiFi and Ethernet off, verified. The replacement boards' firmware is unknown (H3). With WiFi on, a phone throttle drives and throws while the Pi refreshes ALIVE, so the once-a-second e-stop never acts.
Fix: add to step 1: prove WiFi and Ethernet off in the flashed build, and record it.

### MINOR

- m1. Line numbers `supervised_lap.py:167-168` and `supervised_drive.py:241` are right at the PR base 6d8c90f; on main be6ce10 they are 177-178 and 241-242. The content is as the note says: `clear = (POWER_OFF, KILL_ALL) + ...`, `stop = (KILL_ALL, ESTOP_ALL, PAUSE, POWER_OFF, ...)`.
- m2. Summary item 2 ("each latch lasts about a second") is true of LINED and PASS only.
- m3. 4.3 clears LINED and PASS "at once" on IR fouled; section 6 sets PASS in that same refresh. Reword one of them.
- m4. Step 1 of the gate proves the ELSE branch of task 900, not its timeout branch.
- m5. OQ-3 says that without PASS "EX-RAIL cannot take a train through a turnout at all". A third way exists (B4 (a)). The question as put leads the owner.
- m6. "That narrows step 5 of the task packet" (section 11) and "whatever is approved there is adopted here" (section 6) settle scope inside the note. Both belong to Ron or the owner.
- m7. The `PAUSE` opcode inside a sequence freezes all other tasks as `</ PAUSE>` does (EXRAIL2.cpp:809-812, verified). Forbid it in the sketch and test for it.
- m8. `FREE` has no owner. "Free those this sequence has just taken" must be shown opcode by opcode (nested `IFRESERVE`, as the oval firmware check did for its own listing).
- m9. Section 11 "CSB1 restarts: track power stays off" is true of the command station's outputs (`myAutomation.ino:206-207`, verified). The booster districts depend on D-440's handler, not named.
- m10. "2.35 s is inside the 2.5 s that #263 section 3.4 proposes": #263 was not read here, and it is not decided.
- m11. Rule 6 of section 7 is right about today's allowlist (`throttle_modes.py:309` accepts `PAUSE`, `KILL ALL`, `KILL n`). The refusal of `LATCH` and `UNLATCH` at line 278 is worded as temporary ("until IR"); the design needs it permanent, as the note says.
- m12. Arithmetic checked and correct: 56 and 237 characters, 7 % and 18 %, 5.13 mm/s per scale mph, 208, 416, 831 mm, 340 mm.

---

## 3. DCC-EX and EX-RAIL facts the note depends on

Verified here at tag v5.6.6-Prod (commit 289a42e5), by line:

| Note's statement | Source read | Result |
|---|---|---|
| `</ LATCH id>`, `</ UNLATCH id>` set and clear one bit | EXRAIL2Parser.cpp:349-353 | True |
| Ids 0 to 255 only | EXRAIL2.h:174-175; EXRAIL2.cpp:1359-1371 | True |
| Success gives no reply | EXRAIL2Parser.cpp:49-51 | True (failure path to `<X>` not read: DCCEXParser.cpp:970-973 UNVERIFIED) |
| Flags zeroed at start | EXRAIL2.cpp:195 | True |
| `IF`/`AT` true on latch or active pin; negative id inverts the pin | EXRAIL2.cpp:457-468 | True |
| `ATTIMEOUT` polls each 50 ms | EXRAIL2.cpp:740-752; macro EXRAILMacros.h:529 | True |
| One opcode of one task per pass | EXRAIL2.cpp:527-535 | True |
| `RESERVE` waits for ever, `IFRESERVE` does not | EXRAIL2.cpp:705-712, 898-901 | True |
| `ESTOPALL` sets each slot to e-stop; lock variant restores speeds on release | EXRAIL2.cpp:682-685; DCC.cpp:1190-1213 | True |
| `ESTOP` (speed 1) skips momentum | DCC.cpp:124-131 | True |
| An accessory command raises the event; "off only" does not | DCC.cpp:394-403 | True |
| A DCC turnout sends an accessory command | Turnouts.cpp:378-387 | True |
| `ONACTIVATE(addr, sub)`, `ONDEACTIVATE` exist | EXRAILMacros.h:634-635, 650-651; EXRAIL2.cpp:1528-1532 | True |
| Second identical event dropped | EXRAIL2.cpp:1612-1622 | True |
| `</ KILL ALL>` deletes every task; e-stop only for a task with a loco | EXRAIL2Parser.cpp:319-322; EXRAIL2.cpp:433-437 | True |
| `</ PAUSE>` freezes all tasks, `</ RESUME>` restores speeds | EXRAIL2Parser.cpp:271-296; EXRAIL2.cpp:518-535 | True |
| `</>` shows no sequence number but shows the id a task waits on | EXRAIL2Parser.cpp:205-227 ("WAIT AT/AFTER id" for `ATTIMEOUT`) | True |
| `AUTOSTART SEQUENCE(n)` starts a task there | EXRAIL2.cpp:360-364, 1284-1288 | True |

UNVERIFIED here, and what depends on each:

| Item | Depends on it |
|---|---|
| Firmware version of the replacement CSB1 (H3) | Every row above |
| IODevice.cpp:54, 80-97 (default devices on 100 to 131, 164 to 195), the ESP32 pin count, `<D HAL SHOW>` | That no device sits on 196 to 255, and on 55 to 99 and 132 to 163 for the block latches. A device there reads as "lined" |
| IO_Bitmap.h:26-41 | The growth path above 255 only |
| SerialManager.cpp:143-148, CommandStation-EX.ino:189, 208 (one command per pass), the receive buffer size | The serial load paragraph, S1 |
| Whether `</>` and `PRINT` block the loop on the ESP32 core | Section 7 rule 4, every time in section 9 |
| Whether a throw to the present position still sends the packet | Step 4 "THROWN must come back within 1 s" |
| Loop pass time with all tasks | Watch round, handler delay, B3's window |
| All statements about PR #263 at c3d06925 and its sections 3.4, 3.5, 3.9 | Section 6, section 9 |
| `questions.md` on Q-033 and Q-044, D-408 "working assumption", P5-105 and P5-106 wording | Section 12 |

---

## 4. Note against the oval multi-train logic

The oval draft's own table (its 14.2) was used as a start and checked against both texts. "Safer" is this reviewer's reading, for Ron to rule on.

| # | Clause | Note (PR #280) says | Oval logic says | Safer |
|---|---|---|---|---|
| 1 | Who holds the lock | The driving sequence reserves each turnout (base id 200 and up) and the blocks, 5.4 step 2 | A route task with no loco reserves the curve block and the destination stand; mirror latches HELD; the Pi audits `</>` each second (3.1, 3.2) | Oval. Both lose every lock at a CSB1 start; only the oval has a recovery (8.3) |
| 2 | Who may throw | The gate; also the Pi, the Throttle (`<T>`) and a console, caught afterwards by THROWN (5.3) | Only a route task or a person's request sequence that holds the curve; `<T>`, `<a>` off the allowlist; no THROWN (14.2 row 6) | Oval for prevention. Safest is both: oval's rule plus THROWN as backstop. D-548 must be read against either |
| 3 | What must be empty | Nothing tested at the gate beyond the beam inside LINED; block latches left to D-587 | EMPTY_c and EMPTY_s2 before the throw and again after lined; curve "proven empty with no exception" (3.3 R1) | Oval |
| 4 | What LINED means | Position, IR clear, district live, fresh, expected node (4.2) | Contacts and freshness only (14.2 row 2) | Note before the train reaches the points (a foul after the gate stops the train); not runnable without PASS. Open (B4) |
| 5 | The train's own passage | PASS latch, begin test from #263, not yet sent | None; beam order | Open (B4) |
| 6 | Expiry of LINED | Per turnout task on FRESH, 1.0 s | Whole state each 300 ms, guard clears all Pi latches on Pi-alive expiry, `</>` each second; no per turnout task | Note. D-400 names the Pi stopping, which both meet |
| 7 | Pi-alive loss | `ESTOPALL` repeated each second, no lock, power on, ALIVE returns alone | Full stop: sticky 202, `ESTOPALL`, lock, 100 ms, power off; command station reset by the broker at restart | Oval (see B3) |
| 8 | Confirmations at the gate | Twice, 1.5 s apart, settle 2.0 s, record limit 1.25 s, report 0.5 s | Once after the wait; record limit 250 ms, report 100 ms | Mixed: note in count, oval in age. Safest: twice with the oval's ages. The oval text is not consistent with itself: 3.3 R1 says once, its step table and 14.1 row 1 say "confirmed twice" |
| 9 | Wait limits | 30 s per turnout; 10 s for the points; 1 s for THROWN | 5 s for lined after a throw, 1 s for the confirm; a ready route cancels after 10 s | Oval (shorter exposure), if 5 s exceeds the slowest throw |
| 10 | Stop on a lost confirmation | E-stop that train, keep reservations, throw nothing, alert, a person | The same, plus a full stop if the train stop is not proven in 1.5 s | Oval |
| 11 | After the stop | Sequence ended for good; a person clears train and reservations; no command named | Route task stays in A', B', C'; a person's RETRY proves again and resumes | Note in principle (no resume), but it has no release path (B2). The oval's resume is under attack (attack1 B2, S2, S9) |
| 12 | `KILL ALL`, `PAUSE` | `KILL ALL` kept in the stop, with rules; restart after it | Never, anywhere | Oval |
| 13 | Watch round, reaction | 0.2 s round; 2.7 s worst chain | 100 ms round; about 0.45 s to a full stop (estimate) | Oval, if its pass count holds (firmware check item 3 says 15 passes per round, not 10) |
| 14 | Console with the Pi off | E-stop each second (OQ-1) | Command station starts stopped and locked; no console has the port | Oval |
| 15 | Hand driving | `<t>` is unchecked; the drive process must check the same records | No `<t>`; request latches, EX-RAIL sends the lower of request and limit | Oval |
| 16 | Names and ids | 196, 199, 200 to 219, 255; names LINED_N, LINED_R, PASS, FRESH, THROWN, ALIVE | 60 to 95, 132 to 159, 200 to 255; lined closed 211 to 214, lined thrown 221 to 224; 200 Pi-alive, 202 stop | Neither. One table (S5). "Normal/reverse" against "closed/thrown" must be mapped once |
| 17 | Coupled units | Not mentioned | One decoder consist address (CV19), facing proven (6.2, 6.3) | Oval (note silent) |

Gaps between the two that neither closes: flank and overlap protection past the stopping point (oval O2); an object or foreign train that fouls the points after the gate (oval 14.1 row 8, note only with IR in LINED); every sensor reaches EX-RAIL through the Pi (oval O3, note section 8).

---

## 5. Claims, citations, numbers, questions

Covered above: B3 (5.2's "nothing may move by itself" not met), S1 (summary item 4), S9 (numbers), S10 (tests), S11 (console claim), m1, m2, m4, m5, m6, m10.

Citations of decisions checked and found to match the rows in `decisions.md`: D-001, D-204, D-215 with D-451, D-249, D-302, D-317, D-329, D-395, D-400, D-412, D-440, D-441, D-548, D-567 JQ-5, D-587, D-589 PQ-117 (b), D-670. D-255 is about developer mode widening and fits loosely. D-330 and D-408 as described in section 12 were not checked in full.

Code claims checked on main and true: `KILL ALL` in both the clear and the stop sequence of the lap; the drive reuses both; the Throttle refuses `<a`, `<A`, `<M`, `<P`, `LATCH`, `UNLATCH`, `FREE` and accepts `PAUSE`, `KILL ALL`, `KILL n`, `<T id state>`; WiFi and Ethernet off in `myConfig.h`; `AUTOSTART POWEROFF` in the sketch; `ROUTE(101)` closes turnout 1 with no gate; the oval straight is about 46 in.

Questions the note answers by itself: m5 (OQ-3 framed as two-way), m6 (scope of step 5; adoption of #263), the per-turnout expiry in place of P5-103's stop-all (put to Ron, which is right), the rollout order (marked (R)), and the rule "a train that waits for a turnout must stop at least that far before it" (a new operating rule with no decision behind it).

---

## 6. What was not checked. None of this reads as safe (D-001)

- PR #263 at c3d06925 was not opened. Every statement about it is unverified.
- `review/phase5-step2-communications-2026-12-22.md` was read only at the P5-103 and P5-104 headlines. P5-105, P5-106, P5-123 not read.
- `review/q033-open-facts-2026-12-19.md` (fact 4) and `questions.md` not read.
- The node firmware and the CAN message set do not exist; no claim about node behaviour (report "at once", boot counter, refusal, IR check, late throws, bus-off recovery, a listen-only gateway with a single node) could be checked against code.
- `link_monitor.py`, `cirkitt_turnout.py` and `drive_guardian.py` were not read beyond the guardian's header. The claim that the guardian reuses the stop sequence rests on its docstring.
- DCC-EX files not opened: IODevice.cpp, IO_Bitmap.h, SerialManager.cpp, CommandStation-EX.ino, DCCEXParser.cpp, DCCQueue.cpp, the ESP32 waveform code. The DCC-EX documentation pages were not read; the source at the tag was preferred.
- The listings in 5.1 and 5.2 were read against the opcodes, not compiled. The gate and the watch have no listing, so they could not be stepped opcode by opcode; the step-through above is at the level of the prose.
- Beam geometry (where the beam sits against the fouling points of each leg), contact adjustment, servo and frog behaviour, decoder behaviour on e-stop, and stopping distances: nothing measured exists.
- The ESP32 behaviour when the main loop hangs with the DCC signal still running was not examined.
- The oval drafts were read in part (see the source list). Their own correctness was not reviewed.
- No hardware, no bench, no power. The power ban (D-215, D-451) stands.
