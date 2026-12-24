> DRAFT saved 05:35 UTC 2026-12-24 (22:35 Vancouver 2026-12-23, UTC-7) by Ron XXIII as a backup. The whole-system check (D-683) is still running and will change this. Do not build, buy or quote from it.

# Test oval, area D: programs and messages (fact file)

Written 2026-12-23 (Vancouver) for D-683 and D-685. Paper check only: nothing was powered, flashed, bought, posted or edited. Sources: `KITT-main` at 53ca07c, `KITT-coordination` (decisions.md up to D-687, system-review.md, review/), and the firmware sources listed in section 12, read this session. Every figure carries its source. "PROPOSAL" marks a value that no decision sets. "UNVERIFIED" marks a fact not read this session, with what must be checked.

## 1. Result in one table

| Question | Answer | Basis |
|---|---|---|
| Do the programs the decided oval needs exist on main? | No. Of 14 programs and builds, 6 exist but were written for the old one-unit, hut 0 arrangement (P1, P8, P9, P11, P12, P13), 2 exist as a placeholder or a reference model (P2, P10), and 6 are not written (P3, P4, P5, P6, P7, P14) (section 2) | grep of main at 53ca07c: no hit for socketcan, can0, MCP2515 code, PN532 code, NmraDcc, ONRAILSYNC, ONOVERLOAD in any program; `LATCH` appears only in refusal lists |
| Is the message set decided? | No. The CAN frame set, node id rule, freshness rule, latch ids, signal addresses and turnout addresses for the oval are not decided (JQ-15 waits for the report, D-584). Section 6 proposes one complete set with no clash | decisions.md D-584; report draft3 D.2.5 |
| Can the decided chain work end to end? | Yes on paper, with the changes in section 9. Every primitive it needs exists in CommandStation-EX master 5.6.7 and in NmraDcc (read this session). The firmware on the two units ordered is not known | section 12 sources; D-687 |
| What cannot work as decided? | 7 items (section 9). The two that change the design: the three-district arrangement (D-440) cannot meet D-581 (b) and leaves districts A1 and A2 with no reader for D-395 and D-630; and D-441's "no auto-retry, speeds to 0" cannot be met on the booster by the decided restore (D-589 PQ-104 (b)) | section 9 |
| Recommended first build | Variant V-D1: the oval on the command station alone (CS-MAIN and CS-PROG), booster built and bench-proven but not connected, then V-D2. Needs an amendment to D-440 | sections 8, 9 |

## 2. Programs and firmware

"Exists" means on main at 53ca07c. "Matches" means it does what the decided design needs for the oval.

| # | Program or build | Runs on | Exists on main | Matches the decided design | Still to write |
|---|---|---|---|---|---|
| P1 | CSB1 command station configuration (`kitt/ex-csb1/myConfig.h`) | Command station EX-CSB1 | Yes | No. Wi-Fi off and `MOTOR_SHIELD_TYPE EXCSB1` only; `MAX_CURRENT` is commented out (file line 28); no fixed district names (D-567 JQ-8) | MAX_CURRENT (L-21), track mode lines for CS-MAIN and CS-PROG |
| P2 | Command station EX-RAIL sketch for the oval | Command station | Partly. `kitt/ex-csb1/myAutomation.ino` is the old 2-turnout skeleton (TURNOUT 1 at 100/0, TURNOUT 2 at 101/0, lap route 101). `kitt/layouts/oval-4x8/myAutomation.ino` is a candidate with 4 `VIRTUAL_TURNOUT` placeholders, 6 block aliases, routes 11 to 14, no AUTOSTART and no train route | No | Real turnouts (DCC accessory), lined waits per turnout and position (D-249), latch expiry (D-400), Pi-alive expiry (D-441, D-670), block-clear latches (D-587), ONOVERLOAD latch-off (D-441), aspect choice and re-send (D-320, D-626), throw retry and alarm (P5-125), AUTOSTART POWEROFF |
| P3 | Booster configuration and EX-RAIL script | Booster EX-CSB1 | No. No booster build on main (AUD-X-2, AUD-D2-V2) | n/a | `BOOSTER_INPUT 32`, Wi-Fi off, MAX_CURRENT 2250 mA or less (L-22), trip latch, RailSync handlers (section 5, row E6) |
| P4 | Turnout node firmware (NODE-TC, Mega 2560) | 4 turnout Megas | No. `firmware/` holds kitt_mega, mega_io, mega_pin_test, bd20_bench_test, rfid_reader_mega (Grove 125 kHz), three machine drafts | n/a | All of it: DCC decode, district-live proof, IR foul check, servo move with power gate (D-579), contacts, frog-enable, keep-alive pulse, lamps, 2 BD20 inputs with loop-back, 3 PN532 on HSU (D-585), CAN reports, node id check, watchdog |
| P5 | Non-blocking PN532 HSU driver | Turnout Megas | No. The only PN532 driver KITT has blocks up to 200 ms per wait (P5-119) | No | A state-machine driver that never waits (D-409 conditions 1 to 3) |
| P6 | Pi CAN reader service | Pi | No. No program reads can0 (system-review.md:523) | n/a | Listen-only check at start, frame decode, sequence and age rules, publish state |
| P7 | Pi CSB1 broker: one standing owner of the CSB1 port that writes latches and the Pi-alive refresh | Pi | No. The port is held "by whichever program has it open" (CLAUDE.md); Throttle and dispatcher refuse `</ LATCH>` (P5-103, P5-104) | n/a | All of it, with the D-545 fixed name and identity check |
| P8 | Occupancy engine (`occupancy.py`, `link_occupancy.py`) | Pi | Yes | Partly. Sensor sources are only `mega:<channel>` or `csb1:<number>` (occupancy.py:250). No CAN node source; stale time 5.0 s (occupancy.toml) | A `can:` source, per-input max age, D-567 JQ-5 rule (node silent or turnout unlined means block occupied) |
| P9 | RFID to loco identity (`link_layout.py`, `link_locos.py`, roster) | Pi | Yes, for the Grove 125 kHz reader | No. A tag must be exactly 10 hex digits (link_layout.py:234, link_decode.py:55); a MIFARE Classic 4-byte UID is 8 hex digits (section 9, CW-7) | UID length rule, CAN source, reader ids, direction pairs for 12 readers |
| P10 | CROR aspect logic (`cror_aspects.py`, `cror_layout.py`) | Pi, as a model | Yes (merged as 846e8a1 and 53ca07c) | It is a reference model only. Its own header says EX-RAIL chooses every aspect and "a later PR generates the EX-RAIL code" | The EX-RAIL generator; `docs/cror-signals.md` is not on main |
| P11 | Supervised drive, supervised lap, dispatcher, Throttle | Pi | Yes | Live runs are refused in code; the Throttle is a dry run. Every stop and power confirmation knows one track unit (AUD-X-2). The hand-drive speed cap of D-635 is not built | Two-unit stop confirmation; the D-635 cap; port use through P7 |
| P12 | Hut 0 firmware `kitt_mega` and `mega_feed` | Hut 0 Mega, Pi | Yes | Yes for the track-power lamp and the temperature bar. Its BD20 role ends under D-587 (BD20s move to the turnout Megas) | Remove or disable D24 detector B1 once the nodes read the BD20s; main's O&M page still wires BD20s to hut 0 (docs/om/installation.md:39-46) |
| P13 | KITT LINK viewer | Pi | Yes | Takes the CSB1's `<H>` echo as point position (P5-125) | Position only from the node's CAN report |
| P14 | Node id and commissioning tool (write node id to EEPROM, read back, prove node N is at turnout N) | Bench PC, node | No | n/a | All of it (P5-106) |

Plainly: P3, P4, P5, P6, P7, P14 and most of P2 are still to be written. Nothing in the decided turnout, occupancy, RFID or signal chain can run from main today.

## 3. Links and messages

Rates and timeouts marked PROPOSAL are set in section 7 from the timing sums.

| # | Message | Sender | Receiver | Link | Format | Address or id | Rate | Timeout at receiver | What a loss does |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Loco speed and direction | Pi broker (allowlist), EX-RAIL | Command station | USB serial 115200 8N1 through an isolator | `<t cab speed dir>` (supervised_lap.py SPEED_ZERO) | cab 6313, 3176, 645, 688 (supervised_lap.py SPEED_ZERO_LOCOS) | on change | Drive confirms each `<t>` within 1.0 s (supervised_drive.py CONFIRM_S) | The command station keeps the last speed. Only the Pi-alive expiry (M8) stops the loco; it is not built |
| M2 | Track power | Pi broker | Command station | as M1 | `<1 MAIN>`, `<0>`; reply `<p1 ...>`, `<p0 ...>` (supervised_lap.py; reply forms on the new units UNVERIFIED, AUD-X-5) | n/a | on command | 1.0 s (POWER_OFF_CONFIRM_S) | Power state unknown; treat as on |
| M3 | Emergency stop | Pi broker | Command station, then every decoder | as M1, then DCC | `<!>`; `DCC::estopAll` (DCC.cpp) | broadcast | on command | n/a | See section 5 E3 |
| M4 | Turnout throw or close | EX-RAIL on the command station | Node of that turnout | DCC on CS-MAIN rails, 6N137 tap to node D3 (D-412) | NMRA basic accessory packet; DCC-EX sends ON, then OFF 100 ms later (`scheduleAccOnOffPacket(b, 2, 3, 100)`, DCC.cpp) | PROPOSAL linear 101 to 104 (section 6.1) | once per command, repeat count 3 | Node acts or not; no acknowledge on DCC | Points do not move. The node keeps reporting the sensed position, "lined" for the wanted position is never set, the route waits. EX-RAIL must re-send (P5-125) |
| M5 | Signal aspect | EX-RAIL | Node that shows the signal | as M4 | NMRA extended accessory packet, 5-bit aspect 0 to 31 (`setExtendedAccessory`, DCC.cpp); EX-RAIL `ASPECT(address, value)` sends on every call (EXRAIL2.cpp OPCODE_ASPECT) | PROPOSAL addresses 11 to 43 (section 6.2); codes from cror_aspects.py CODES, 0 = Stop | PROPOSAL proceed aspects every 500 ms; Stop once on change | PROPOSAL node window 1250 ms | Node shows Stop when the window runs out (D-320). A lost Stop is covered by the same window |
| M6 | District live proof | Command station (any valid packet) | Node | as M4 | Checksum-valid DCC packets counted through NmraDcc `notifyDccMsg` (D-589 PQ-116 (a)) | n/a | continuous; idle packets when nothing else is queued (DCCQueue.cpp) | PROPOSAL 250 ms with no valid packet means dead | Node: signals Stop, lined withdrawn, district reported dead on CAN (D-412) |
| M7 | Lined, block clear, district live latches | Pi broker | Command station EX-RAIL | USB serial | `</ LATCH id>`, `</ UNLATCH id>` (EXRAIL2Parser.cpp: `setFlag(p[1], LATCH_FLAG)`) | PROPOSAL ids 211 to 243 (section 6.3) | on change, plus re-assert each 1 s | None by itself: a DCC-EX latch never expires (route-c check, report draft3 D.2.2). Expiry comes only through M8 | Without M8 a latch set before the Pi stopped stays set: fails unsafe. With M8 every latch is cleared within 1.0 s |
| M8 | Pi-alive refresh | Pi broker | Command station EX-RAIL | USB serial | `</ LATCH 200>`; EX-RAIL clears it when it reads it (section 4.5) | PROPOSAL id 200 | PROPOSAL every 250 ms | PROPOSAL EX-RAIL checks every 500 ms; missing means ESTOPALL and every state latch cleared | Trains stop in 0.5 to 1.0 s and stay stopped until the Pi returns and a person restarts |
| M9 | Node state | Node | Pi (gateway is listen-only, D-400) | CAN 125 kbit/s proposed, 11-bit id, Cat5e chain | PROPOSAL 8 bytes: sequence, boot count, point contacts and moving and fault, IR per beam, district live, BD20 A and B with loop-back proof, keep-alive and frog-enable readback, shown aspects (section 6.4) | PROPOSAL id 0x040 + node | PROPOSAL every 100 ms and at once on change | PROPOSAL Pi max age 250 ms on the monotonic clock; a non-advancing sequence is stale | Pi clears that node's lined latch and its blocks' clear latches (D-567 JQ-5) |
| M10 | RFID read | Node | Pi | CAN | PROPOSAL reader index, UID length, UID, age in 10 ms units; sent 3 times 100 ms apart | PROPOSAL id 0x080 + node | on read | n/a | Identity or direction unknown for that pass; occupancy still holds the block |
| M11 | Node diagnostics | Node | Pi | CAN | PROPOSAL firmware build, node tag (D-444), DCC address obeyed, missed-packet count, loop time maximum, reader faults | PROPOSAL id 0x0C0 + node | 1 per second | 3 s | Shown as stale on KITT LINK; no safety effect |
| M12 | Node fault | Node | Pi | CAN | PROPOSAL fault code, sequence | PROPOSAL id 0x000 + node (highest priority) | on fault, then 1 per second | n/a | Covered by M9 going stale |
| M13 | RailSync | Command station output | Booster J110 | twisted pair, opto input | The DCC waveform itself | n/a | continuous | 100 ms (`SNIFFER_TIMEOUT 100L`, Sniffer.cpp) | Booster tracks off: by the KITT handler, or by the built-in safety net from 5.6.1 (EXRAIL2.cpp `railsyncEvent`) |
| M14 | Hut 0 report and lamp letters | Hut 0 Mega, mega_feed | each other | USB serial 115200 through an isolator | `OCC ...`, `TAG ...`, `OK ...`; letters G R F B Y O (kitt_mega.ino) | /dev/serial/by-id name (mega_feed.py BY_ID_DIR) | Mega every 1000 ms (kReportMs) | Mega silent at 3.0 s (SILENT_S); lamp flashes red after 3000 ms with no letter (kWatchdogMs) | Lamp shows red flashing; no train effect |
| M15 | Keep-alive pulse | Node loop | Node keep-alive timer | wire on the node | pulse on D7 | n/a | every loop pass | timer value not set (UNVERIFIED) | Servo power, lamp rail and frog-enable drop together (D-395, D-397) |

No message goes from the Pi to a node on CAN (D-400 (2)). The only Pi-to-node path is Pi to command station to DCC. D-545's "heartbeat each way" is therefore met for the node link only by M6 in one direction and M9 in the other (JQ-15 (a), open).

## 4. End-to-end chains

### 4.1 Turnout command to proven lined to train movement

| Step | Who | What | Exists |
|---|---|---|---|
| 1 | EX-RAIL route | Checks block-clear latches for the route, RESERVEs the blocks | No |
| 2 | EX-RAIL | `THROW(id)` or `CLOSE(id)`: basic accessory packet on CS-MAIN (M4) | Macro exists; oval sketch has placeholders |
| 3 | Node | Decodes its own output address; ignores the OFF packet that follows 100 ms later; refuses unless IR clear (D-204); powers the servo, moves, waits for the end contact, removes servo power (D-579) | No |
| 4 | Node | Sends a state frame at once (M9): contact made, IR clear, district live | No |
| 5 | Pi CAN reader | Accepts only a frame with an advanced sequence from the expected node id within max age | No |
| 6 | Pi broker | Sends `</ LATCH 21n>` for closed or `</ LATCH 22n>` for thrown, and `</ UNLATCH>` for the other position | No |
| 7 | EX-RAIL | `ATTIMEOUT(latch, 5000)`: if timed out, re-send the throw up to 2 more times, then stop, alarm and refuse the route (P5-125). `ATTIMEOUT` exists (EXRAIL2.cpp) | No |
| 8 | EX-RAIL | Sends the proceed aspect (M5), then starts the loco | No |
| 9 | EX-RAIL guard sequence | While the train is on the route, polls the lined latch; if it clears: ESTOP that loco | No |

Fact that makes the latch usable: `readSensor` returns true when the LATCH flag is set and otherwise reads the pin of that number (EXRAIL2.cpp). So `IF`, `AT` and `ATTIMEOUT` work on a latch id. Flags exist for ids 0 to 255 (`MAX_FLAGS=256`, EXRAIL2.h). A latch id must not equal a real input pin number, or an unset latch reads that pin (section 6.3).

Track power must be on for a throw: the node takes commands only from live CS-MAIN rails (D-412). Order at start-up is therefore power on, wait for the nodes to prove the district live, throw, wait for lined, move.

### 4.2 Block occupancy

BD20 on the block's feeder, to the nearest turnout Mega (D32, D33; D-587), in state frame M9, to the Pi's occupancy engine, to a "block clear" latch per block on the command station (M7), cleared by M8 when the Pi stops. With the Pi offline every block counts occupied (D-587). Six blocks, two BD20 inputs per node, four nodes: 8 inputs for 6 detectors (computed). PROPOSAL allocation: T1 reads B1 and B3, T2 reads B2 and B4, T3 reads B5, T4 reads B6. Not built at any step. An open BD20 lead reads CLEAR unless the loop-back (D-378) is built; its response is UNVERIFIED (L-51).

### 4.3 RFID to loco identity

Tag under the loco, PN532 on the node's Serial1 to Serial3 (D-585), node sends M10, Pi maps the UID to a roster loco (`tag` in kitt/locos/roster.toml), direction from the order of the two reads of a block within `pair_window_s` 10.0 s (occupancy.toml). Twelve readers: 3 per node times 4 nodes = 12, one on each turnout leg, so each of the 6 blocks has a reader at each end (computed: 6 x 2 = 12). Fifteen readers are ordered (D-687): 3 spare. Not built at any step; and the Pi rejects an 8-digit UID today (CW-7).

### 4.4 Signals

EX-RAIL chooses each aspect from the latches (lined, block clear, district live, route reserved) and sends it with `ASPECT(address, code)`. The node shows it only after its own checks and only ever lowers it to Stop (cror_aspects.py header). Twelve signal locations on the oval: 4 turnouts x 3 legs (F, M, S; cror_layout.py). Not built on EX-RAIL or the node. Signals are indications; movement authority is the latches and the Pi-alive expiry (D-670). Lamp count per node is open (27 against 12, review/cror-263-265-review-2026-12-23.md:50) and is not a message question.

### 4.5 The two expiries as EX-RAIL text (PROPOSAL, to be bench-proven)

Both D-400 (latch expiry) and D-441 (Pi-alive expiry) can be met by one loop on the command station, built only from opcodes read in the master source (`IF`, `UNLATCH`, `ESTOPALL` from 5.5.3, `DELAY`, `FOLLOW`):

```
SEQUENCE(900)
  IF(200)            // Pi refreshed since the last check
    UNLATCH(200)
  ELSE
    ESTOPALL         // D-441: stop every loco
    UNLATCH(211) ... UNLATCH(243)   // D-400, D-587: every state latch
  ENDIF
  DELAY(500)
  FOLLOW(900)
```

Started from AUTOSTART after POWEROFF. Whether the command station's firmware has ESTOPALL depends on its version (5.5.3 or later, version.h); the units' version is UNVERIFIED (H3).

## 5. Events and failures

"Built" says whether the behaviour exists today. CS = command station.

| # | Event | What the decided design must do | What happens with what exists | Built |
|---|---|---|---|---|
| E1 | Power on (a person's command) | Pi sends `<1 MAIN>`; CS-MAIN and RailSync come up; booster powers A1 and A2 from its handler; nodes prove CS-MAIN live in 250 ms; Pi starts refreshing latches | The lap and drive can send `<1 MAIN>` but are refused live. The booster has no build | No |
| E2 | Power off (`<0>`) | CS outputs off; RailSync stops; booster off within 100 ms plus its loop (Sniffer.cpp); nodes report CS-MAIN dead; the Pi says "off" only when every district is proven dead | Pi prints "confirmed off" from the CS reply alone (AUD-X-2). A1 and A2 have no reader (CW-2) | No |
| E3 | E-stop on both units | `<!>` puts an e-stop packet at the head of the high-priority queue, repeat 4 (DCCQueue.cpp, DCC.cpp), on the one MAIN waveform; the booster repeats that waveform into A1 and A2. Then `<0>` as E2 | Works for CS-MAIN on paper. That the e-stop packet reaches a loco in A1 or A2 through the booster's sniffer path is UNVERIFIED (version.h 5.6.2 says the sniffer filters "irrelevant" packets): bench check | Partly |
| E4 | Hardware TRACK POWER STOP (D-441) | Latches; release cannot restore stored speeds | Not designed (Q-181). With the isolator in line the CS logic stays up on USB when its DC is cut, so stored speeds return with the power (AUD-X-3, PA-1). A VBUS-open lead makes the CS restart with power off | No |
| E5 | CS-MAIN trip | District latches off; locos to speed 0; return only on a person's command (D-441) | DCC-EX retries by itself: first wait 40 ms, doubling to a 10 s cap; no build option to stop it was found (MotorDriver.cpp). `ONOVERLOAD(track)` exists from 5.1.4 and is called at the retry | No (CW-3) |
| E6 | Booster trip on A1 or A2 | As E5, restore at the booster's reset button (D-589 PQ-104 (b)) | The CS does not see it (D-440). The documented booster script re-powers on `ONRAILSYNCON` (dcc-ex.com rtr-booster page). Stored speeds on the CS are untouched, so locos move again on restore | No (CW-4) |
| E7 | Pi lost (power, hang, kernel) | M8 expires: ESTOPALL and every latch cleared within 1.0 s | Loco keeps its last speed (the accepted gap, D-317 drive only). A latch set by hand would stay set | No |
| E8 | Node lost (power or hang) | Keep-alive drops servo, lamps and frog (M15). M9 stops; Pi clears its lined latch and its blocks' clear latches in 250 ms; trains toward it stop | Nothing | No |
| E9 | Node restart | Boot counter steps; nothing moves (D-204); lamps dark then Stop until a fresh aspect; lined is reported again from the contacts once sensed; frog dead during the restart, so its block counts occupied (D-567) | Nothing. Mega bootloader delay about 1 to 2 s is UNVERIFIED | No |
| E10 | CAN cut between the gateway and the first node | Pi hears nothing: every latch cleared in 250 ms | Nothing | No |
| E11 | CAN cut between two nodes | The far nodes go stale at the Pi; the near nodes still acknowledge each other if 2 or more remain. One node left alone with the listen-only gateway gets no acknowledge and re-sends without end (can-pi-gateway note, "Listen-only and ACK"); its sequence does not advance, so the Pi must read it as stale | Nothing | No |
| E12 | USB lost, Pi to CS | As E7 from the CS side. The Pi must also treat every state as unknown | Pi prints STOP NOT CONFIRMED; the loco keeps its speed (main-audit, end-to-end stops 4) | No |
| E13 | USB lost, Pi to gateway | can0 disappears; Pi clears every latch through the CS link, which is still up. Listen-only must be set and checked again after a replug (P5-115) | Nothing reads can0 | No |
| E14 | USB lost, Pi to hut 0 | Track-power lamp flashes red after 3 s (kWatchdogMs); no train effect once BD20s are on the nodes | Built for the lamp | Yes |
| E15 | CS restart (reset, brown-out, USB open with DTR) | Flags and the speed table are RAM only, so every latch and speed is gone; AUTOSTART POWEROFF keeps track power off; RailSync stops, so the booster goes off; the Pi sees the start banner and must not re-latch until the CAN state is fresh | AUTOSTART POWEROFF is in the old sketch only; the oval candidate has no AUTOSTART. Factory firmware behaviour UNVERIFIED | Partly |
| E16 | Booster restart | Outputs off at boot; on only when RailSync is present and no trip latch is set | No booster build. Whether `ONRAILSYNCON` fires at boot when RailSync is already present is UNVERIFIED | No |
| E17 | Mains returns after an outage | Both units boot with outputs off; nodes boot with a dead district; the Pi boots and sends nothing; a person powers on | The armed prog_reader autostart can send `<R>` with nobody present (AUD-D2-V1): remove it first | No |
| E18 | Hand drive under signals (D-635) | Only from the Pi's Throttle, speed above the block's cap refused | The Throttle is a dry run | No |

## 6. Addresses and ids (PROPOSAL: none is decided)

### 6.1 DCC basic accessory (turnouts)

DCC-EX `setAccessory(address 0 to 511, port 0 to 3)` puts the address straight into the packet; NmraDcc reports `OutputAddress = ((BoardAddress - 1) << 2 | pair) + 1` (DCC.cpp, NmraDcc.cpp). Check for board 26, port 0: (26 - 1) x 4 + 0 + 1 = 101. Both ends give the same linear number.

| Turnout | Node | EX-RAIL | Board, port | Linear output address |
|---|---|---|---|---|
| T1 north-west | MEGA-NODE-TC-01 | `TURNOUT(1, 26, 0, ...)` | 26, 0 | 101 |
| T2 north-east | MEGA-NODE-TC-02 | `TURNOUT(2, 26, 1, ...)` | 26, 1 | 102 |
| T3 south-east | MEGA-NODE-TC-03 | `TURNOUT(3, 26, 2, ...)` | 26, 2 | 103 |
| T4 south-west | MEGA-NODE-TC-04 | `TURNOUT(4, 26, 3, ...)` | 26, 3 | 104 |

Already used elsewhere on main and kept clear: board 100 port 0 and 101 port 0 in the old skeleton (linear (100 - 1) x 4 + 1 = 397 and 401), and hut addresses 201 to 206 in inventory.toml (linear 801 to 824, as that file states). Which packet direction bit means "thrown" at the node is UNVERIFIED (myConfig.h has `DCC_TURNOUTS_RCN_213` commented out): prove per turnout at commissioning.

### 6.2 DCC extended accessory (signals)

DCC-EX adds 3 to the address before building the packet (RCN-213); NmraDcc's formula removes it again: for address A, board = (A + 3) >> 2, pair = (A + 3) & 3, output = (board - 1) x 4 + pair + 1 = A + 3 - 4 + 1 = A (DCC.cpp, NmraDcc.cpp). Check for A = 11: 14 >> 2 = 3, 14 & 3 = 2, (3 - 1) x 4 + 2 + 1 = 11. NmraDcc passes all 8 state bits; DCC-EX sends 0 to 31 only.

| Signal | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| F (facing, trunk side) | 11 | 21 | 31 | 41 |
| M (main leg) | 12 | 22 | 32 | 42 |
| S (siding leg) | 13 | 23 | 33 | 43 |

Basic and extended packets are different formats, so 11 to 43 cannot be taken for a turnout; the numbers are kept apart from 101 to 104 anyway. Aspect codes: cror_aspects.py `CODES`, 0 = Stop, at most 31.

### 6.3 EX-RAIL flags, blocks and loco addresses

| Use | Ids | Note |
|---|---|---|
| Block reservations (RESERVE, FREE) | 1 to 6 | As the candidate sketch (BLOCK_WEST_CURVE 1 to BLOCK_SOUTH_BYPASS 6). SECTION flag bit 0x80, a different bit from LATCH 0x40 (EXRAIL2.h) |
| Signal state bits | slots 0 to 11 | DCC-EX stores each defined signal's state in flags[slot] bits 0x0C (EXRAIL2.h, EXRAIL2.cpp `doSignal`). Not used if aspects are sent with ASPECT only |
| Pi-alive refresh | 200 | M8 |
| Lined, closed position | 211 to 214 | T1 to T4 |
| Lined, thrown position | 221 to 224 | T1 to T4 |
| Block clear | 231 to 236 | B1 to B6 |
| District live | 241 to 243 | CS-MAIN, A1, A2 |
| Turnout ids | 1 to 4 | EX-RAIL turnout table, a separate id space |
| Routes and sequences | 11 to 14 (alignment), 101 and 201 (lap), 900 (expiry loop) | A separate id space |
| Loco addresses | 6313, 3176, 645, 688 | roster.toml and SPEED_ZERO_LOCOS; all long addresses (above 127); loco and accessory addresses are separate DCC spaces |

Why 200 and up: an unset latch id is read as a pin of the same number (`readSensor`, EXRAIL2.cpp). The ESP32 has GPIO numbers up to 39, and DCC-EX's default I2C expander pin ranges are recalled as 100 to 131 and 164 to 195 (UNVERIFIED: read IODevice.cpp for the CSB1 build). Ids 200 to 255 are inside `MAX_FLAGS` 256 and outside all of those.

### 6.4 CAN

Rate 125 kbit/s, 11-bit identifiers (proposed in system-review.md:522 and report draft3 D.2.5; not decided). Identifier = message class (upper 5 bits) x 64 + node id (lower 6 bits), as D.2.5 item 4 sets out.

| Class | Meaning | T1 (node 1) | T2 (node 2) | T3 (node 3) | T4 (node 4) |
|---|---|---|---|---|---|
| 0 | Fault (M12) | 0x001 | 0x002 | 0x003 | 0x004 |
| 1 | State (M9) | 0x041 | 0x042 | 0x043 | 0x044 |
| 2 | RFID (M10) | 0x081 | 0x082 | 0x083 | 0x084 |
| 3 | Diagnostics (M11) | 0x0C1 | 0x0C2 | 0x0C3 | 0x0C4 |

Check: 1 x 64 + 1 = 65 = 0x041; 3 x 64 + 4 = 196 = 0x0C4. No two nodes ever send the same identifier as long as node ids are unique, which CAN arbitration requires. Uniqueness rests on the six id straps checked against EEPROM at every boot (D.2.5; pins for the two extra straps UNVERIFIED on the pin map). The gateway sends nothing and has no id.

The MCP2515 bit timing depends on the module's crystal (8 MHz or 16 MHz). The modules' crystal is UNVERIFIED: read the can marking before the firmware constants are set, or no node will be heard.

### 6.5 I2C and USB

| Bus | Devices and addresses | Clash |
|---|---|---|
| Each turnout Mega, D20 and D21 | DS3231 clock at 0x68 (D-555); the common DS3231 module also carries an EEPROM at 0x50 to 0x57 (UNVERIFIED for the part ordered). PN532s are on HSU, not I2C (D-585) | None. Each node has its own bus. The item J pin map still lists D20 and D21 as free: it must show the clock |
| Hut 0 Mega | PCA9685 temperature bar at 0x43, all-call off (kitt_mega.ino kBarAddr, kMode1Run) | None |
| Command station Qwiic | Nothing decided for the oval (D-587: no CSB1 inputs) | None |
| Pi USB | Command station CH340 1a86:7523; hut 0 Mega 2341:0042; gateway gs_usb (system-review.md:514-524) | The two CSB1 share one USB id with no serial number (D-545). The booster has no USB link in operation (L-14), so only one CH340 is ever on the Pi. A PC used to flash the booster must not be the Pi |

## 7. Timing sums

### 7.1 DCC packet time

Bit times: one = 2 x 58 = 116 us, zero = 2 x 100 = 200 us (NMRA S-9.1 nominal values, not re-read this session; NmraDcc accepts one-bit halves from 35 to 82 us, read). Preamble on MAIN: 16 bits (`PREAMBLE_BITS_MAIN = 16`, DCCWaveform.h). A packet of n bytes including the checksum has 16 + 9n + 1 bits.

| Packet | Bytes | Bits | Shortest (all data ones) | Longest (all data zeros) |
|---|---|---|---|---|
| Basic accessory or idle | 3 | 16 + 27 + 1 = 44 | (44 - 3) x 116 + 3 x 200 = 4756 + 600 = 5.36 ms | 17 x 116 + 27 x 200 = 1972 + 5400 = 7.37 ms |
| Extended accessory (aspect) | 4 | 16 + 36 + 1 = 53 | 49 x 116 + 4 x 200 = 5684 + 800 = 6.48 ms | 17 x 116 + 36 x 200 = 1972 + 7200 = 9.17 ms |
| Speed, long address, 128 steps | 5 | 16 + 45 + 1 = 62 | 57 x 116 + 5 x 200 = 6612 + 1000 = 7.61 ms | 17 x 116 + 45 x 200 = 1972 + 9000 = 10.97 ms |

Copies: accessory and aspect packets are queued with repeat count 3 (DCC.cpp). For loco packets the queue sends repeat + 1 copies; for the others the count is passed to the waveform and its meaning was not read (DCCQueue.cpp), so 3 or 4 copies: UNVERIFIED, measure. A throw is on the rails within 4 x 7.37 = 29.5 ms at most; an aspect within 4 x 9.17 = 36.7 ms. Accessory packets are never re-sent by the reminder loop (DCC.cpp).

Node loop limit: NmraDcc keeps one packet between its interrupt and `process()`; a later valid packet overwrites it (NmraDcc.cpp). The copies of one command are identical, so the command is lost only if the loop does not call `process()` between the last copy and the end of the next packet, 5.36 ms at the shortest. Requirement: node loop pass under 5 ms, always. This is the figure D-409 condition 4 must be measured against, and it rules out any blocking reader, servo or CAN call.

### 7.2 Aspect re-send load on the rails

| Scheme | Packets per period | Rail time per period | Share |
|---|---|---|---|
| All 12 signals every 500 ms | 12 x 36.7 ms | 440 ms | 440 / 500 = 88 % |
| All 12 signals every 2 s | 12 x 36.7 ms | 440 ms | 440 / 2000 = 22 % |
| Only signals not at Stop, every 500 ms, 2 at once | 2 x 36.7 ms | 73.4 ms | 73.4 / 500 = 14.7 % |

Accessory packets go in the low-priority queue; new speed commands and e-stops go in the high-priority queue (DCCQueue.cpp), so re-sends delay speed reminders and each other, not a stop. Recommendation: the third scheme. The node falls to Stop by itself when its window (2.5 periods = 1250 ms) runs out, so Stop needs no refresh. P5-124's proposal of 500 ms for every head would use 88 % of the rail time.

### 7.3 CAN load

Standard 8-byte frame: 111 bits nominal, 135 bits with worst-case stuffing (can-pi-gateway note, recomputed there). At 125 kbit/s: 135 / 125000 = 1.08 ms per frame, 125000 / 135 = 926 frames per second at most.

| Traffic | Frames per second |
|---|---|
| State, 4 nodes x 10 per second | 40 |
| Diagnostics, 4 nodes x 1 per second | 4 |
| RFID, peak allowance 4 nodes x 2 per second | 8 |
| Total | 52 |

Load: 52 x 135 = 7020 bits per second; 7020 / 125000 = 5.6 %. Worst wait for a change frame behind one frame in flight and three queued: 4 x 1.08 = 4.3 ms.

### 7.4 Pi serial load

115200 baud 8N1 = 11520 bytes per second. `</ LATCH 200>` plus newline = 15 bytes = 15 / 11520 = 1.3 ms. Pi-alive 4 per second plus 18 state latches re-asserted once per second = 22 commands per second = 330 bytes per second = 2.9 %.

### 7.5 RFID polling against dwell and loop time

Tag dwell over an antenna is about 6825 / v ms at v scale mph (system-review.md P5-148, from the RFID note): 114 ms at 60, 228 ms at 30, 455 ms at 15 (computed). With three readers on a node taking turns (D-409 (1), D-584 JQ-13 (a)) and two attempts wanted per pass, each reader's slice must be at most dwell / 6: 19 ms at 60 scale mph, 38 ms at 30, 76 ms at 15.

HSU byte time at 115200 baud: 10 / 115200 = 87 us. One InListPassiveTarget exchange is about 11 command bytes, 6 acknowledge bytes and about 22 reply bytes: 39 x 87 us = 3.4 ms on the wire. The time the PN532 takes to find or not find a card, and to switch its field, is UNVERIFIED (NXP UM0701-02 not read; the default retry setting waits for ever and must be changed). If a slice is 20 to 30 ms, two attempts are assured only up to about 6825 / (6 x 30) = 38 scale mph, which matches P5-148. The slice must be spread over many loop passes of under 5 ms (7.1). Recommendation: a recorded maximum speed over readers of 30 scale mph until the bench lot measures the slice.

### 7.6 Stop latency

Speed used: 60 scale mph in HO = 26.82 m/s / 87.1 = 0.31 m/s (computed; same figure as P5-123). Values marked (U) are UNVERIFIED estimates to be measured.

| Case | Chain | Sum | Distance at 0.31 m/s |
|---|---|---|---|
| A. Points lose proof, Pi alive | loop 5 + contact debounce 20 (PROPOSAL) + CAN wait 4.3 + frame 1.1 + gateway and USB 2 (U) + Pi service 20 (U) + serial 1.3 + CS command parse 5 (U) + EX-RAIL poll 50 (`delayMe(50)`, EXRAIL2.cpp) + e-stop on the rails 2 x 10.97 = 22 | 130.7 ms | 4.1 cm |
| B. Pi stops | last refresh consumed at the next check (up to 500) + one more check period 500 + e-stop 22 | 522 to 1022 ms | 16 to 32 cm |
| C. CAN lost or node silent, Pi alive | max age 250 + Pi service 20 (U) + serial 1.3 + parse 5 (U) + poll 50 + e-stop 22 | 348 ms | 10.8 cm |
| D. Person's stop at the Pi | serial 1.3 + parse 5 (U) + e-stop 22 | 28 ms | 0.9 cm |
| E. `<0>` to booster rails dead | CS off at once, then sniffer 100 + booster loop and handler (U) | 100 ms plus | n/a |

The oval's isolated straight sections are about 22 in = 0.56 m (oval README). Case B's 0.32 m fits inside one; a 1000 ms check period (2.0 s, 0.62 m) would not. E-stop skips momentum (`momentum && tSpeed!=1`, DCC.cpp), so no ramp is added; the decoder's own stop distance is extra and UNVERIFIED.

### 7.7 Throw to lined

4 copies 29.5 ms + IR check 3 beams x 10 ms (U) + servo travel about 1.0 s (U: Adeept AD002 figures not read) + contact debounce 20 ms + CAN 5.4 ms + Pi 20 ms (U) + serial and parse 6.3 ms + poll 50 ms = about 1.16 s. PROPOSAL: `ATTIMEOUT` of 5 s, two re-sends, then alarm.

## 8. Open choices as named variants

| Choice | Variants | Recommendation | Decision needed |
|---|---|---|---|
| Districts for the first build | V-D1: command station alone, CS-MAIN feeds all six blocks, CS-PROG the programming track; booster not connected. V-D2: D-440 as decided, plus a second DCC-presence input on each node for the booster district beside it (T1 and T2 for the north straight, T3 and T4 for the south). V-D3: D-440 with a reader at the command station (not designed, L-33) | V-D1 first, then V-D2 after the booster build passes the bench. V-D1 removes CW-1, CW-2 and CW-4 from the first build and is the AUD-X-2 fix | Amend D-440 (phasing). V-D2 needs the D-581 fallback card |
| Booster restore after a trip | V-R1: reset button (D-589 PQ-104 (b)). V-R2: the booster stays off until RailSync has gone off and returned, so restore is `<0>` then `<1 MAIN>` at the Pi after its stop sequence has zeroed speeds | V-R2: one person's command restores every district together with speeds at 0, with no link to the booster | Amend D-589 PQ-104 |
| Latch freshness on the command station | V-L1: one Pi-alive flag gates every latch (section 4.5). V-L2: a refresh flag per latch | V-L1: 1 loop and 1 refreshed id instead of 18; the Pi clears single latches itself while it is alive | None (implements D-400, D-441) |
| Aspect command | V-S1: `ASPECT(address, code)` with CROR codes. V-S2: `DCCX_SIGNAL` (three aspects per signal only) | V-S1: the CROR table has more than three aspects | None |
| Aspect refresh | Section 7.2 schemes | Proceed aspects only, 500 ms, window 1250 ms | Records P5-124's figures |
| CAN link spec | JQ-15 (a) heartbeat node to Pi only; (b) gateway heartbeat | (a), with the frame set of section 6.4 | JQ-15 (D-584 waits for the report) |
| Tag id format | V-T1: the Pi accepts 8 and 14 hex digits. V-T2: the node pads to 10 | V-T1: no invented digits in a safety record | None (a code PR) |
| Lamps per node | 27 or 12 (Q1 of the CROR review) | Not a message question; either works with section 6.2 | Q1 |

## 9. Cannot work as decided

| # | What is decided | Why it cannot work | Smallest change | Decision it needs |
|---|---|---|---|---|
| CW-1 | D-440 (three districts) with D-581 (b) (no signal head leads across a district boundary) | Every turnout sits in a curve block on CS-MAIN (D-567 JQ-8), and every facing signal's routes run into a straight block. If any straight is on the booster, the 4 facing signals (8 routes) lead across a boundary. Main's own check says a layout split into two or more districts always lists at least one signal (cror_layout.py `district_errors` docstring) | V-D1 (one district) for the first build; or V-D2 (second presence input on each node, the D-581 fallback) | Amend D-440, or a new card for the D-581 fallback |
| CW-2 | D-440 and D-395 (each district proven live), D-630 (Pi sees the booster districts), AUD-X-2 (stop confirmed on both units) | All four nodes tap CS-MAIN. Nothing reads A1 or A2: D-587 uses no CSB1 inputs, and D-440's "CSB1-side reader" has no supply or pins as drawn (L-33 "not possible"). So "track power off" can only ever be confirmed for one of three districts. A second decoder on a node is not a wiring change only: NmraDcc is one instance on one external interrupt (NmraDcc.cpp), D2 and D3 are taken, D18 to D21 are Serial1 and I2C | V-D1; then for V-D2 a small second decoder on a pin-change or input-capture pin, written and bench-proven | As CW-1 |
| CW-3 | D-441: after a trip the district latches off with no firmware auto-retry | CommandStation-EX retries by itself after 40 ms, doubling to 10 s, and no build option to disable it was found (MotorDriver.cpp) | An `ONOVERLOAD(track)` handler on each unit that sets that track off and sets a trip latch; bench check that the handler wins against the retry. If it does not, a firmware patch | None if the handler passes; otherwise a custom build under D-249's PR rule |
| CW-4 | D-441 (locos to speed 0 after a trip, return only on a person's command) with D-589 PQ-104 (b) (restore at the booster's reset button) and D-440 (the CS sees B2 trips only) | The CS cannot know of a booster trip, so it keeps the stored speeds; pressing reset brings A1 or A2 back with those speeds live. The documented booster script also re-powers on `ONRAILSYNCON` with no person involved | V-R2: the booster script holds its outputs off after a trip until RailSync has gone off and come back; the Pi's stop sequence zeroes speeds before `<0>` | Amend D-589 PQ-104 (b) |
| CW-5 | D-400 (1) and D-441 before any Pi-held run; D-553 (2) flashes the KITT configuration later | The units arrive on factory firmware (version unknown), which has no expiry loop, no trip latch, no MAX_CURRENT and possibly Wi-Fi on. None of the decided logic exists until the KITT builds are flashed. A latch never expires by itself in DCC-EX | Record that on factory firmware a unit is powered on the bench only, with no rail connected, and that no train runs before the KITT builds of P1 to P3 are flashed and bench-proven | Ron's reading of D-553 (2), recorded; no change to the decision |
| CW-6 | D-409 conditions 1 to 4 with the PN532 driver KITT has | The driver blocks up to 200 ms per wait (P5-119); the node loop must stay under 5 ms or DCC commands are lost (7.1) | Write the non-blocking HSU driver (P5) before any node firmware is tested with readers | None |
| CW-7 | D-410 (MIFARE Classic 1K tags) with the Pi code on main | The Pi accepts a tag only as exactly 10 hex digits, the 125 kHz Grove format (link_layout.py:234, link_decode.py:55, link_occupancy.py:68, link_sensors.py:34). A 4-byte UID is 8 hex digits and is refused, so no loco is ever identified. The UID length of the tags ordered is UNVERIFIED (4 or 7 bytes) | V-T1: accept 8 and 14 hex digits, with tests | None |

Also contradictory on main, not impossible: docs/om/installation.md:39-46 wires the six BD20s to hut 0 pins D24 to D29, while D-587 puts them on the turnout Megas. One of the two must be corrected before anyone wires a detector.

## 10. Bench checks that replace "proven on paper"

Each is a pass or fail test for January. None can be done before the units arrive.

| # | Check | Passes when |
|---|---|---|
| B1 | Read each unit's firmware version (H3) | 5.6.1 or later, or the KITT build is flashed |
| B2 | `</ LATCH 211>`, `</ UNLATCH 211>`, `</>` status | Status shows `flags[211] LATCHED` and then not; `IF(211)` follows it; an unset id 200 to 243 never reads true |
| B3 | Expiry loop (4.5) with the Pi's refresh stopped | Every loco e-stopped and every latch clear within 1.0 s, measured |
| B4 | Throw to T1's address with a logic analyser on the rails | Number of copies, the 100 ms OFF packet, and the node reporting linear 101 |
| B5 | `ASPECT(11, 5)` | Node reports address 11, state 5; a repeat call sends again |
| B6 | Overload on each track with the ONOVERLOAD handler | Output stays off until a person's command; no retry reaches the rails |
| B7 | Booster: RailSync removed, returned, and present at boot; e-stop to a loco in a booster district; phase across a gap | Off within about 100 ms; on only by the script's rule; the loco stops; close to 0 V AC across the gap (D-412) |
| B8 | Node loop time with three readers, servo moving, CAN at full rate | Maximum pass under 5 ms; no missed packet count in 10 minutes of traffic |
| B9 | One node alone with the listen-only gateway | The Pi marks it stale; no latch is set |
| B10 | Gateway unplugged and replugged | can0 returns listen-only at 125000 or the service refuses to run |
| B11 | Stop latency cases A to E of 7.6, measured with a moving loco | Each within its sum |

## 11. UNVERIFIED items, and what to check

| Item | Check |
|---|---|
| Firmware version and configuration of the two EX-CSB1 as shipped, and what the "booster version" is | Read at first bench boot; the seller's page returned HTTP 429 this session (https://dccsc.ca/products/item-csb1-cp) |
| Number of copies of an accessory packet (3 or 4) | DCCWaveform.cpp `schedulePacket`, or B4 |
| Default expander pin ranges on the CSB1 build (the reason for ids 200 and up) | IODevice.cpp |
| What `IODevice::read` returns for a pin number with no device | IODevice.cpp, or B2 |
| Whether ONOVERLOAD can beat the automatic retry | B6 |
| Whether `ONRAILSYNCON` fires at boot with RailSync present; whether the sniffer path passes e-stop and all packets | B7 |
| Reply lines of the new units to `<1 MAIN>`, `<0>`, `</ LATCH>` | Record at the bench and pin in tests (AUD-X-5) |
| Which accessory direction bit the node reads as thrown | Commissioning, per turnout |
| MCP2515 module crystal (8 or 16 MHz) | Read the part |
| PN532 time per attempt with no card, field switch time, HSU wake-up | NXP UM0701-02 and the bench lot |
| Tag UID length (4 or 7 bytes) | Read one tag |
| DS3231 module's EEPROM address | Read the module ordered |
| Servo travel time (Adeept AD002) | Maker's figures, then bench |
| Gateway and Pi service latency; CS command parse time | B11 |
| Keep-alive timer period; Mega bootloader delay | Node design; bench |
| NMRA bit times | S-9.1 (standard values used, not re-read) |

## 12. Sources read this session

Firmware (CommandStation-EX master, version string 5.6.7; line positions are approximate because the files were read as text):

- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/version.h : 5.6.7; ONOVERLOAD 5.1.4; DCCX_SIGNAL and ASPECT 5.2.34; BOOSTER_INPUT for EX-CSB1 5.2.63; ESTOPALL 5.5.3; "Safety net for users which have not defined an ONRAILSYNCOFF" 5.6.1; sniffer filter 5.6.2.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/EXRAIL2Parser.cpp : `</ LATCH id>` calls `setFlag(p[1], LATCH_FLAG)`; status prints `flags[%d]` with `LATCHED`.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/EXRAIL2.cpp : `readSensor`, `railsyncEvent` (booster tracks off when no handler), OPCODE_ESTOPALL, OPCODE_ASPECT, OPCODE_AT and ATTIMEOUT with `delayMe(50)`, `doSignal` sends on every call, `powerEvent`.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/EXRAIL2.h : `MAX_FLAGS=256`, `FLAGOVERFLOW(x) x>=MAX_FLAGS`, SECTION_FLAG 0x80, LATCH_FLAG 0x40, SIGNAL_MASK 0x0C.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/DCC.cpp : `setAccessory` (address 0 to 511, port 0 to 3, ON then OFF after 100 ms, repeat 3), `setExtendedAccessory` (address -3 to 2044, +3 offset, 5-bit value), e-stop repeat 4, reminders are speed and function only, momentum skipped for e-stop.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/DCCQueue.cpp : high and low priority queues, e-stop at the head, accessory in low priority, idle packet when empty.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/DCCWaveform.h : `PREAMBLE_BITS_MAIN = 16`.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/Sniffer.cpp : `SNIFFER_TIMEOUT 100L`.
- https://raw.githubusercontent.com/DCC-EX/CommandStation-EX/master/MotorDriver.cpp : overload retry, 40 ms doubling to 10 s (values from the header comments as quoted there), `RMFT2::powerEvent(trackno, true)`.
- https://raw.githubusercontent.com/mrrwa/NmraDcc/master/NmraDcc.cpp : address formulas, `notifyDccSigOutputState`, one-packet buffer, one-bit limits 35 to 82 us, `notifyDccMsg`.
- https://dcc-ex.com/ex-commandstation/rtr-booster.html : booster script with ONRAILSYNCON and ONRAILSYNCOFF, `BOOSTER_INPUT 32`, `WIFI_LED 33`, a dedicated output advised for the booster feed.

Not reached: https://dccsc.ca/products/item-csb1-cp (HTTP 429); two dcc-ex.com test-site pages (HTTP 404).

KITT records: decisions.md D-203, D-228, D-249, D-267, D-320, D-323, D-327, D-387, D-395, D-397, D-400, D-408, D-409, D-410, D-412, D-440, D-441, D-451, D-539, D-545, D-548, D-553, D-555, D-567, D-579, D-581, D-584, D-585, D-587, D-589, D-626, D-630, D-633, D-635, D-670, D-683, D-685 to D-687; system-review.md lines 483-540 (communications), 584-762 (P5-103 to P5-125), 844 (P5-148), 1422-1481 (links L-1 to L-51), 1924-1968 (node pin map); review/can-pi-gateway-2026-12-21.md; review/dcc-feed-to-nodes-2026-12-21.md; review/main-audit-2026-12-23.md lines 1-73 (AUD-X-1 to AUD-X-6); review/cror-263-265-review-2026-12-23.md lines 35-50; report draft3 D.2.1, D.2.2, D.2.4, D.2.5; family/T-turnout-confirmation.md; handoff/stakeholder-report-tasks.md "Parts facts". Main at 53ca07c: CLAUDE.md, kitt/ex-csb1, kitt/layouts/oval-4x8, kitt/locos/roster.toml, firmware/arduino/kitt_mega, services/pi_services (cror_aspects.py, cror_layout.py, occupancy.py, link_layout.py, link_decode.py, mega_feed.py, supervised_drive.py, supervised_lap.py, drive_guardian.py, dispatcher.py constants), hardware/wiring/test-track.toml, docs/om/installation.md.

Not read: the turnout-interlock note beyond its headings, the physical audit file itself (its system-review copy was used), item J findings J-1 to J-46 beyond the pin map, hardware/parts sheets, the node wiring drawing. Figures taken from them through system-review.md are marked with its line or item number.
