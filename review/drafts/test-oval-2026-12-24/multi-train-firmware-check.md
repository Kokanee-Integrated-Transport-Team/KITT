# KITT test oval: firmware check of the multi-train logic

Checked: `multi-train-logic.md` sections 3.1 to 3.5, 5.3, 5.4, 6.2, 10, 11.2 against DCC-EX CommandStation-EX at tag v5.6.6-Prod. Date 2026-12-24.

How it was done. Each file was fetched as raw text from `raw.githubusercontent.com/DCC-EX/CommandStation-EX/v5.6.6-Prod/<file>` and read by line number. Read whole: EXRAIL2.cpp, EXRAIL2.h, EXRAIL2Parser.cpp, EXRAILAsserts.h, DCCConsist.cpp, DCCConsist.h, LocoSlot.cpp, LocoSlot.h, DCCQueue.cpp, SerialManager.cpp. Read in the parts quoted: EXRAILMacros.h (60 to 389, 500 to 783), DCC.cpp (60 to 479, 960 to 1242), DCCEXParser.cpp (262 to 391, 500 to 579, 695 to 819), IODevice.cpp (44 to 113 and a search), CommandStation-EX.ino (70 to 241), CommandDistributor.cpp (228 to 307), DCCWaveformRMT.cpp (60 to 109), DCCRMT.cpp (200 to 269), DCCRMT.h (38 to 49), MotorDrivers.h (100 to 129), SerialManager.h (30 to 44), defines.h (search only). `LocoTable.cpp` does not exist at this tag (404); the consist code is `DCCConsist.cpp` and `LocoSlot.h`. Not in this repository, so not read: the ESP32 Arduino core (serial write and receive buffers, `NUM_DIGITAL_PINS`), the compiler's limits, and every decoder behaviour. Rows of appendix A were not redone; where this check touched the same lines they agreed.

(E) marks an estimate of mine. "Pass" is one pass of the main loop.

## What the design must change, most serious first

1. **The compiled script is too big for the sequence lookup.** The start of every `SEQUENCE` is stored as a signed 16 bit number (EXRAIL2.h:191-192, EXRAIL2.cpp:126-131, 183). A sequence that starts at byte 32,768 or later gets a negative position; `FOLLOW` and `CALL` to it kill the task ("FOLLOW unknown", EXRAIL2.cpp:1033-1034, 1043-1044) and `START` and `</ START>` do nothing, silently (EXRAIL2.cpp:1127-1128; EXRAIL2Parser.cpp:308-309). The compile-time checks do not catch it. Each opcode is 3 bytes, so the limit is about 10,900 opcodes before the last sequence start. The listing of 10.4 and 10.5, with its rounds written out 5, 8 and 20 times, is about 1,300 to 1,400 opcodes per leg (E), about 60,000 bytes for 16 legs (E). Change: cut the size to under half (shared parts by `CALL`, waits by `ATTIMEOUT` in place of written-out rounds, only the legs of the stage in the build), have the generator compute every sequence's byte offset and refuse a build where any start is at or above 32,768, and read the size line `EXRAIL <n>b, fl=256` printed at start (EXRAIL2.cpp:373).
2. **The `</>` listing and every `PRINT` are written inside the main loop with no buffering in this source.** The listing is one call that writes every task and every flag (EXRAIL2Parser.cpp:201-269); with about 110 flags set and 12 tasks it is about 2,500 characters (E), which is about 0.2 s at 115,200 baud (SerialManager.cpp:55). If the ESP32 core's serial write waits for room (not in this source), the loop stands still for that time once a second: no opcode runs, no new packet is chosen, a driver's `FWD(1)` waits. CANNOT BE SETTLED FROM SOURCE. Change: measure the pass time during a listing before anything else (add to T3); do not take a listing within the reaction time of a moving train unless that test passes; prefer the event lines to the listing for the leak check.
3. **A driver round is 15 passes of its own, not "about 10".** `FOLLOW` costs a pass and does not skip on (EXRAIL2.cpp:1032-1035), the `SEQUENCE` header it lands on costs a pass (1284-1288), and an `ELSE` or `ENDIF` reached from a true branch costs a pass (866-868, 946-947). Counted on 10.5's body with no through leg: 15. With K tasks a round is 15 x K passes: 180 at K = 12. Section 10.7 and the 100 ms of section 4 must be redone with this count; the route watch round and guard 901 grow the same way.
4. **EX-RAIL has no labels.** `FOLLOW(1301_gate)` and `FOLLOW(1321_loop)` must each be a `SEQUENCE` with its own number, and 1301 is already the stopped state A'. If the generator were to write the gate "as the lines below" in the same sequence, a successful double reservation would fall through `ENDIF` into `FREE(2)`. A duplicate number stops the compile (EXRAILAsserts.h:158-160), so this fails safe, but the numbering table of 10.2 needs the extra rows.
5. **`ASPECT(address, value)` keeps only 5 bits of the value and checks nothing** (EXRAILMacros.h:525; the assert at EXRAILAsserts.h:94-96 tests the address only). A code above 31 becomes another aspect without any message. The text of 10.4 names 405, 409, 411, 431, 434, 435; if those are rule numbers they must be mapped to values 0 to 31 by the generator, with its own range check.
6. **A stored e-stop is sent again, five times, at every speed reminder of that slot** for as long as the slot holds code 1 (DCC.cpp:1114, 138-143, 190; DCCQueue.cpp:132-149, 195-198). It works while other locos run, and it is the safe side, but each repeat block puts about five packet times in front of the other trains' packets. Change: once the stop is proven, the Pi writes `<t addr 0 dir>` so the slot holds stop. Also write the halt as `ESTOP` (`SPEED(1)`, EXRAILMacros.h:558), which keeps the stored direction; `FWD(1)` stores "forward" even for a train that was running in reverse.
7. **Message forms, now read.** M1b: `<t addr -1 dir>`; the direction is required (DCCEXParser.cpp:355-381). Read-back `<t addr>` answers `<l addr 0 byte fnmap>` where byte is the stored target: 129 or 1 e-stop, 128 or 0 stop (DCCEXParser.cpp:337-346; CommandDistributor.cpp:256-259). It shows what is stored, not what reached the rails. M20b: `<w addr 19 value>` (DCCEXParser.cpp:508-512), five copies, no acknowledgement. On the programming track there is `<W CONSIST id [REVERSE]>` (DCCEXParser.cpp:570-572; DCC.cpp:973-991).
8. **Keep CV19; reword reason (2) of 6.2.** A command-station consist exists at this tag (`<^ ...>`, section 2 below). It does send every unit its packet from one command, so the design's reason (2) does not describe it. The choice still stands for other reasons: section 2.
9. **Small wording.** 3.5 (a): the command station takes one serial command per pass, not several "between passes" (SerialManager.cpp:143-148); the trace is still right. The token 210 is tested and cleared by two opcodes, so two starts can both pass it; only the `IFRESERVE` lines serialise, as the design already relies on.
10. **Things the build must hold to.** No `HAL(...)` line and no `myHal.cpp` device on ids 60 to 95, 132 to 159, 200 to 255; no `<m>` or `MOMENTUM`; no more sequences than the compiler's constexpr depth allows (the duplicate check recurses once per sequence, EXRAILAsserts.h:40-43; about 400 sequences here (E); the compiler's limit is not in this source).

## 1. Every item marked UNVERIFIED

| # | Where | The design needs | The source does | File: line | Verdict | Consequence |
|---|---|---|---|---|---|---|
| U1 | 10.1 (1) | A false `IF` skips to its `ELSE` or `ENDIF` in the same pass | The test sets `skipIf`; in the same call `skipIfBlock()` walks to the matching `ELSE` or `ENDIF`, counting nested IF-type opcodes, and execution goes on after it | EXRAIL2.cpp:470-497, 862-864, 1350-1351 | MATCHES | A skipped block costs no pass. The `IF` itself costs one |
| U2 | 10.1 (2) | A task in `DELAY` still uses its turn | Each pass moves to the next task in the ring and calls it; a delayed task returns at once | EXRAIL2.cpp:527-540 | MATCHES | K in 10.7 counts every live task, waiting or not |
| U3 | 10.1 (3) | `FOLLOW` out of an `IF` block is legal | There is no block stack. `FOLLOW` only sets the program counter. `IF` state is one static flag used inside a single call | EXRAIL2.cpp:537, 563, 1032-1035 | MATCHES | Same for `RETURN` and `DONE` inside a block |
| U4 | 10.1 (4) | `</>` lets the Pi tell which sequence a task is in | It prints `ID=,PC=,LOCO=` and a wait note. PC is a byte offset into the compiled script, not a sequence number | EXRAIL2Parser.cpp:201-243 | DOES NOT MATCH as written | The generator must also emit a table of byte offset to sequence. Without it the leak check of 3.2 (4) cannot name a route task |
| U5 | 10.1 (5) | `IFRESERVE` may be nested and followed by `ELSE` | `IFRESERVE` is in the IF-type group, so nesting and `ELSE` work as for `IF`. If free it takes the flag and runs the block; if taken it skips | EXRAIL2.h:98-113; EXRAIL2.cpp:898-901 | MATCHES | The three-sequence fallback of 10.5 is not needed |
| U6 | 10.1 (6) | The same `FWD` every round does no harm to the queue | `setThrottle` returns before queuing anything when the stored target already equals the new code | DCC.cpp:115-116 | MATCHES | No packet, no queue entry, no `<l>` line |
| U7 | 10.1 table, U-15 | Latch ids 60 to 95, 132 to 159, 200 to 255 are free of devices | Default devices: board pins 2 to `NUM_DIGITAL_PINS`-1, PCA9685 on 100 to 131, MCP23017 on 164 to 195. Nothing else is created by default. At start every `IF`, `IFNOT`, `AT`, `ATTIMEOUT` id is configured as an input with pull-up if a device owns it | IODevice.cpp:52-98; EXRAIL2.cpp:259-269 | MATCHES for the HAL defaults. CANNOT BE SETTLED FROM SOURCE for `NUM_DIGITAL_PINS` (ESP32 core) | Ids are clear if the core's pin count is 60 or less and the build adds no HAL device. Never use a latch id below 60: it would set a real pin to input at start |
| U8 | 6.2 | Whether a command-station consist exists | It does | DCCEXParser.cpp:809-811; DCCConsist.cpp | Settled | Section 2 |
| U9 | 6.2, 12 L11 | A decoder ignores speed on its own address while CV19 is set | Decoder behaviour | none | CANNOT BE SETTLED FROM SOURCE | T7 stays |
| U10 | 11.2 M1b | An e-stop form of `<t>` for one address, "speed -1" | `<t cab -1 dir>` becomes code 1. Three parameters are required | DCCEXParser.cpp:355-381 | MATCHES | Change 7 |
| U11 | 11.2 M20b | A write-on-main command for CV19 | `<w cab cv value>`, queued low priority with repeat 4, no reply | DCCEXParser.cpp:508-512; DCC.cpp:462-474 | MATCHES | Change 7. The write cannot be confirmed by the command station; 6.3 step 4 remains the proof |
| U12 | 5.4 (a) | `<t addr>` answers the stop or e-stop byte within 0.3 s | Answer is written in the same call as the command is parsed | DCCEXParser.cpp:337-346; CommandDistributor.cpp:256-259 | MATCHES for the form; the time depends on change 2 | It proves the store only |

## 2. Consists

**The command.** `<^ lead f1 f2 ...>`, up to 9 addresses (10 parameters is refused, DCCEXParser.cpp:314; DCCEXParser.h:42). A minus sign before an address means that unit is reversed in the train; the lead may be negative too. `<^>` lists consists. `<^ lead>` alone deletes that consist. A unit already in another consist is refused with a message (DCCConsist.cpp:6-62). EX-RAIL has `BUILD_CONSIST(addloco)` (negative for reversed; adds to the task's loco) and `BREAK_CONSIST` (EXRAILMacros.h:533-534; EXRAIL2.cpp:694-699).

| Subject | What the source does | File: line |
|---|---|---|
| Speed table | One slot per unit. Followers are chained from the lead's slot; each has a "reversed" flag. Held in RAM only | LocoSlot.h:42-43, 54, 97-104; DCCConsist.cpp:51-60 |
| A speed to the lead | Target copied to every follower (direction bit flipped if reversed), then one packet per unit to that unit's own address, queued in the same call | DCC.cpp:119-122, 138-150 |
| Reminders | A follower is not reminded by itself; the lead's reminder sends to every unit | DCC.cpp:1083, 1114 |
| `<t follower s d>`, `XFWD`, any speed to a follower | Dropped without error. This includes the e-stop form | DCC.cpp:112-113 |
| `<t lead>` read | One `<l>` line for the lead and one for each follower | CommandDistributor.cpp:256-260 |
| `ESTOPALL`, `<!>` | Broadcast e-stop; every slot, followers too, set to e-stop | DCC.cpp:1203-1214 |
| Task with `SETLOCO(lead)`: `FWD`, `REV`, `STOP`, `SPEED` | Act on the whole consist. The task's end e-stops the whole consist | EXRAIL2.cpp:591-601, 437 |
| Task with `SETLOCO(follower)` | Every speed opcode is dropped; so is the e-stop at the task's end | DCC.cpp:112-113 |
| E-stop to the lead | One e-stop packet per unit, each sent 5 times, the follower's block first. The last unit hears it about 5 packet times after the first, 40 ms (E) for two units | DCC.cpp:138-143, 190; DCCQueue.cpp:132-149 |
| Power off and on | Nothing in the track code touches slots; the consist and stored speeds stay | TrackManager.cpp (search: no slot or forget code) |
| `<- cab>`, `FORGET` | Deletes the whole consist the cab is in | DCC.cpp:993-1003 |
| Restart | Slots and chains are gone. Each unit is its own address again and nothing says so | LocoSlot.cpp:20-23 (no stored copy anywhere) |

**Against CV19** (written by `<W CONSIST id [REVERSE]>` on the programming track or `<w addr 19 value>` on the main):

| Way for two units to pull against each other | Command-station consist | CV19 |
|---|---|---|
| Units get the command at different moments | Yes: separate packets, one packet apart for a speed, about 5 packets apart for an e-stop | No: one packet, heard by all |
| One unit misses a packet | That unit keeps its old speed until the next reminder while the other has changed | Same, per unit |
| The link is lost | On every restart and on any forget, silently; a speed to the lead then moves one unit | Kept in the decoders through restart and power loss |
| Wrong direction flag | A wrong sign in `<^ ...>`; must be sent again after every restart | A wrong bit 7; written once, proven once (6.3) |
| A stop sent to the wrong address | A stop to a follower's address is dropped by the command station | Decoder decides (U9) |
| A stale link | None after restart | A unit moved to another train with old CV19 still obeys the old consist address |
| The write cannot be confirmed | Not applicable | True for the write on the main; the facing proof covers it |

**Answer: CV19 leaves fewer ways.** One slot, one packet, one stop, and it survives a restart. Keep `<^` and `BUILD_CONSIST` out of every script and off the allowlist, as the design has it. Two notes for 6.2: (a) after a unit was driven on its own address (locate move, facing proof) its own slot stays and is reminded at speed 0 for ever; the decoder with CV19 set should ignore that (U9); `<- addr>` removes the slot, sending one e-stop packet to that address (DCC.cpp:996). (b) The consist address 100 + train number is sent as a short address up to 127 (DCC.h:32-33; DCC.cpp:159-161).

## 3. IFRESERVE, FREE, LATCH, UNLATCH, IF on ids 1 to 255

| Question | The source | File: line | Verdict |
|---|---|---|---|
| Do a reservation and a latch of one id clash | No. One byte per id; reservation is bit 0x80, latch 0x40, task id 0x20, signal 0x0C | EXRAIL2.h:163-170; EXRAIL2.cpp:1359-1371 | MATCHES 10.1 |
| `IFRESERVE` test and take | One opcode | EXRAIL2.cpp:898-901 | MATCHES |
| `FREE`, `LATCH`, `UNLATCH` | Clear or set the one bit; no owner check | EXRAIL2.cpp:714-716, 780-786 | MATCHES |
| Serial `</ FREE id>`, `</ RESERVE id>`, `</ FREEALL>`, `</ KILL ...>` | All exist and check nothing | EXRAIL2Parser.cpp:298-301, 319-347 | The allowlist is the only bar, as designed. Add `FREEALL` to the never-list by name |
| Id range | 0 to 255, checked at compile time for `LATCH`, `UNLATCH`, `RESERVE`, `FREE`, `IFRESERVE`. Not checked for `IF`, `IFNOT`, `AT`, `ATTIMEOUT` | EXRAILAsserts.h:133-142 | An `IF` on an id above 255 reads a pin only; generator must check |
| Ids used against real devices | U7 above. Reservation ids 1 to 28 never read a pin, so their overlap with board pins 2 to 39 does not matter | EXRAIL2.cpp:457-468, 898-901 | MATCHES |
| Tasks alive at once | No limit in the code. Task ids come from the 256 flags; past 256 tasks the id is 255 for all. Memory is the bound; a task is one small object | EXRAIL2.cpp:403-430; EXRAIL2.h:305-321 | 12 is far inside |
| Number of sequences | No table limit; the lookup is a linear search of all sequences on every `FOLLOW`, `CALL`, `START` | EXRAIL2.cpp:133-138, 198-199 | About 400 here: small cost. Compile-time recursion per sequence: change 10 |
| Compiled size | **Sequence starts must be below byte 32,768** | EXRAIL2.h:191-192; EXRAIL2.cpp:126-131, 183 | DOES NOT MATCH the listing's size: change 1 |
| RAM | 256 flag bytes, 4 bytes per sequence for the lookup, one object per task, one slot per loco. Loco slots are capped by `MAX_LOCOS` (default per CPU in defines.h:56-75, 289-294; which line is the ESP32's was not read) | EXRAIL2.cpp:76, 116-124; LocoSlot.cpp:65-67 | No concern for three trains |

## 4. Tasks

| Question | The source | File: line |
|---|---|---|
| Start without a loco | `</ START n>`, `START(n)`, `AUTOSTART` | EXRAIL2Parser.cpp:303-312; EXRAIL2.cpp:1125-1131, 360-365 |
| Start with a loco | `</ START cab n>`, `SENDLOCO(cab, n)`, `START_SHARED(n)` (copy of the loco), `START_SEND(n)` (hand over the loco). No check of any kind | EXRAIL2Parser.cpp:303-312; EXRAIL2.cpp:1133-1156 |
| Where a new task goes | Right after the task now running; it is the next to run | EXRAIL2.cpp:423-429 |
| The loco at task end | E-stopped with its direction kept, unless the task is an event handler or its loco is 0. `SETLOCO(0)` before `DONE` prevents it | EXRAIL2.cpp:433-437, 1158-1163 |
| Two tasks, same loco | Nothing links them. Each sets the stored speed when its opcode runs; the last one wins. When either ends with the loco still set, the loco is e-stopped under the other, whose next different speed starts it again | EXRAIL2.cpp:437, 591-601 |
| A task killed by an error | Deleted; its loco e-stopped; its reservations and latches stay | EXRAIL2.cpp:1373-1377 |
| `IF` nesting limit | None (a counter while skipping, no stack) | EXRAIL2.cpp:471-496 |
| `CALL` nesting limit | 4. A fifth `CALL` kills the task | EXRAIL2.h:172; EXRAIL2.cpp:1037-1045 |
| Opcodes per pass | One opcode of one task | EXRAIL2.cpp:527-535 |
| A skipped `IF` block | No pass (U1) | |
| `ATTIMEOUT` | Two opcodes; polls every 50 ms; limit is strictly more than the stated time; `IFTIMEOUT` reads a flag that the next `AT` or `ATTIMEOUT` clears | EXRAIL2.cpp:740-756; EXRAILMacros.h:529 |
| `DELAY(ms)` | Milliseconds below 30,000 | EXRAILMacros.h:547; EXRAIL2.cpp:949-951 |
| Serial input | One command parsed per pass, inside the loop | SerialManager.cpp:119-148; CommandStation-EX.ino:189 |
| What blocks the loop | `PRINT` writes `<* EXRAIL(loco) text *>` straight to the port in the opcode. `</>` writes the whole listing in one call. Every stored speed change writes an `<l ...>` line. A packet hand-over waits for the packet in flight. Whether a serial write waits for room is in the ESP32 core | EXRAIL2.cpp:1635-1710; EXRAIL2Parser.cpp:201-269; DCC.cpp:133; DCCWaveformRMT.cpp:72, 87-92 |

## 5. Section 3.4 and the listings of 10.3, 10.4, 10.5, stepped opcode by opcode

Every opcode used exists with the arguments written: `SEQUENCE`, `IF`, `IFNOT`, `IFRESERVE`, `IFTIMEOUT`, `ELSE`, `ENDIF`, `ATTIMEOUT(id, ms)`, `LATCH`, `UNLATCH`, `FREE`, `FOLLOW`, `CALL`, `RETURN`, `START`, `DONE`, `DELAY`, `PRINT`, `CLOSE`, `THROW`, `ASPECT(addr, value)`, `FWD`, `REV`, `STOP`, `SETLOCO`, `ESTOPALL`, `AUTOSTART` (EXRAILMacros.h:525-742).

| Place | Stepped result | Verdict |
|---|---|---|
| 301: `IFRESERVE(2) IFRESERVE(5) ... FOLLOW ENDIF FREE(2) ENDIF PRINT DONE` | Outer fails: skip passes the inner `IFRESERVE` (depth 2), its `ENDIF`, `FREE(2)`, and stops after the outer `ENDIF`: nothing freed, refuse. Inner fails: lands after the inner `ENDIF`, runs `FREE(2)`, refuse. Both pass: latches, `FOLLOW` | MATCHES. 3.5 (a) is right that the opcode after the failed inner test is `FREE` |
| 301: `FOLLOW(1301_gate)` "written here as the lines below"; 1302: `FOLLOW(1321_loop)` | No such thing as a label | DOES NOT MATCH: change 4 |
| R1: `ATTIMEOUT(212, 5000) IFTIMEOUT PRINT FOLLOW(1361) ENDIF` inside `IFNOT(212)` | Works. On success the flag is clear and the block is skipped | MATCHES |
| R1: `UNLATCH(212) ATTIMEOUT(212, 1000) IFTIMEOUT ...` | Works; first poll is the pass after the `UNLATCH` turn, then every 50 ms | MATCHES |
| R2, R3, 341: `ASPECT(22, a_o)` and the others | Value masked to 5 bits, unchecked | DOES NOT MATCH if any code is above 31: change 5 |
| 341: `IF(READY_5) ASPECT ELSE IF(READY_6) ASPECT ELSE ASPECT ENDIF ENDIF` | True: aspect, then `ELSE` skips over the nested block to the last `ENDIF`. False: lands after the first `ELSE` and tests READY_6 | MATCHES |
| 341, 361, 381, 1302: loop by `FOLLOW` to itself | Two passes per loop for the jump and the header | MATCHES; count it (change 3) |
| 1301 runs into 1302 | A `SEQUENCE` header is a no-op when run into | MATCHES (EXRAIL2.cpp:1284-1288) |
| 1361: `IFRESERVE(CLAIM_1) ... DONE ENDIF FOLLOW(341)` | As written | MATCHES |
| 401: three nested `IFRESERVE` with `FREE` after each inner `ENDIF` | Each failure frees exactly what was taken before it | MATCHES |
| 401: `IFNOT(210) ... ENDIF UNLATCH(210)` | Two opcodes; not a lock | Note in change 9 |
| 401: `PRINT ... SETLOCO(0) DONE` on refusal | No speed opcode, no e-stop at end. The event line shows the cab because `PRINT` comes first | MATCHES |
| 441 through branch (3.4): `IF IF IFRESERVE IFRESERVE IFRESERVE ... FOLLOW(445) ENDIF FREE(TMR_1) ENDIF FREE(DRV_1) ENDIF ENDIF ENDIF` | Five opened, five closed. DRV_1 taken by another: nothing freed. TMR_1 fails: `FREE(DRV_1)` only. CLAIM fails: both freed | MATCHES |
| 441 speed lines, nested `IF ... ELSE ... ENDIF` inside `IF ... ELSE ... ENDIF` | All four paths send exactly one `FWD` | MATCHES |
| 441 round length | 15 passes | DOES NOT MATCH "about 10": change 3 |
| 561: `FWD(1)` | Section 6 | MATCHES, with change 6 |
| 581: `STOP` | `SPEED(0)`: speed 0 in the stored direction | MATCHES |
| 702, 712 | `START(702)` makes a task with no loco; falls into 712 at its end | MATCHES |
| 10.3 guard line: `IF(HALIVE_c) UNLATCH ELSE IF(HAND_c) IF(DRVON_c) LATCH(HALT_c) ENDIF ENDIF ENDIF` | Both paths right | MATCHES |
| 901, 902, 969 | `CALL` depth 1 of 4; `RETURN` inside an `IF` is legal | MATCHES |
| Whole listing size | Change 1 | DOES NOT MATCH |

## 6. `FWD(1)` as an e-stop to one loco

| Question | The source | File: line |
|---|---|---|
| What is stored | Target and current speed both become code 1 with direction "forward" (129). `FWD` takes its direction from the opcode, not from the train. `ESTOP` or `SPEED(1)` keeps the direction | EXRAIL2.cpp:595-601; DCC.cpp:108, 117, 138-141 |
| Does it skip momentum | Yes, e-stop is sent now even with momentum set | DCC.cpp:124-132 |
| Does it go out at once | The packet is put at the head of the high priority queue and every queued speed packet for that loco is thrown away. It is handed to the track at the next pass in which the channel is free, that is after the packet in flight and its repeats: at worst about 5 packet times, 40 ms (E), behind another e-stop or a turnout or aspect packet | DCCQueue.cpp:132-149; DCC.cpp:1015-1026; DCCRMT.h:42-46 |
| How many copies | 5 back to back (repeat 4) | DCC.cpp:190; DCCQueue.cpp:195-198; DCCRMT.cpp:241 |
| Is it sent if the slot already holds this code | No. A second `FWD(1)` is dropped as "no change"; the reminder does the repeating | DCC.cpp:115-116 |
| Reminders after it | Each speed reminder of that slot sends the e-stop again, 5 copies, at the head of the queue, until a new speed is stored | DCC.cpp:1071-1116, 138-143, 190 |
| While other locos run | Yes. Other slots are untouched; their queued packets wait behind the e-stop block | DCCQueue.cpp:139-148 |
| With the e-stop lock on | Every speed packet already goes out as e-stop | DCC.cpp:151-155 |
| A task with no loco | `FWD` does nothing | EXRAIL2.cpp:596 |

Verdict: MATCHES what 5.3 needs. Consequences: change 6, and the 0.3 s read-back of 5.4 sees 129 (or 1 with `ESTOP` on a reverse train).

## What could not be settled from this source

- Whether a serial write on the EX-CSB1 waits when the output is full, and the size of the receive buffer (ESP32 Arduino core). Decides change 2 and whether a burst from the Pi is lost during a long listing.
- `NUM_DIGITAL_PINS` for the board (core). Decides the low edge of the free latch ids; 60 and up is clear if it is 60 or less.
- The compiler's constexpr recursion limit against the number of sequences.
- Every decoder behaviour: CV19 with a speed on the unit's own address, e-stop on the consist address, programming on the main with CV19 set.
- The pass time with 12 tasks alive, and with a listing in progress (bench, T3).
- Which default `MAX_LOCOS` the ESP32 build gets (defines.h was searched, not read through).
