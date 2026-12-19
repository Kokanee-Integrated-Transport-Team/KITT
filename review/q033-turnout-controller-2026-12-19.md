# Q-033: default turnout controller type, comparison

Prepared by Ron, 2026-12-19, for `matthew-wahl-FLOW`. Read-only work: nothing was checked out, built,
bought, flashed or powered. Sources are the `coordination` branch (`decisions.md`, `questions.md`,
`review/phase1-2026-12-19.md`, `review/pr-map-2026-12-19.md`, `review/phase1-owner-questions.md`),
PR heads #121 (`d41f9a7`), #122 (`1c1482b`), #123 (`9e9134e`, part files only), #147 (`5def1ed`),
branch `feature/bos-1` (`2e38b14`) and `main`. Anything not stated in those sources is marked
**unverified**.

## 1. Big picture

D-204 says the turnout interface must accept any controller type and that every type keeps four
rules: the CSB1 is the only authority for motion (D-001, D-228), an IR foul check runs before any
throw with unknown counted as fouled, each turnout has a point-position sensor, and nothing moves at
power-up. This paper picks which type is built first and treated as the reference. The choice
touches five open items at once: PR #121 and #122 (the hut design), PR #129 (CROR signals, whose
locking runs in whatever device owns the turnout), PR #147 (`BD-FLOW`'s O&M and node proposal),
the node board on `feature/bos-1`, and Cirkitt backlog task 8. It also decides how much the answer to
Q-044 (RS-485 or CAN) matters. The main finding is that only two candidates meet D-001, D-228 and
D-204 at the device that moves the points: the hut Mega of PR #121 and `BD-FLOW`'s node per turnout
of PR #147. Both receive the throw as a DCC accessory packet on the rails and both refuse locally.
They differ in where the controller sits (one per hut or one per turnout), which bus they suit, and
how much design already exists. The Maestro and a commercial decoder are servo stages or decoders
that need a second controller to do the IR and position checks; `riley316`'s ESP32 board fails D-228
and D-204 as designed. No turnout firmware exists on any branch for any type, and no type is priced
in the repository. Ron recommends `BD-FLOW`'s node per turnout as the default, built to the turnout
rules already written in PR #121, with the hut Mega as the documented fallback. Nothing in this
paper changes the power ban (D-215); all of it is design and bench work until D-215 is met.

## 2. Candidates

| # | Type | Source in the repo |
|---|---|---|
| 1 | Hut Mega + PCA9685 servo board, decoding DCC accessory packets (one hut per block or per main-and-siding pair; hut 0 = the test-table Mega) | PR #121 `docs/dcc-accessory-turnouts.md`; PR #122 `docs/full-layout-block-control.md`; M-02 |
| 2 | Pololu Mini Maestro 12 | `hardware/wiring/inventory.toml:85-95` on `main`; part file `hardware/parts/pololu-mini-maestro-12.toml` in PR #123; D-218 |
| 3 | Commercial DCC accessory decoder | named only as an option (`docs/cirkitt/CIRKITT_SCOPE.md:63-72`); no model, datasheet or part file anywhere in the repo |
| 4 | `BD-FLOW`'s Nano-class node per turnout, DCC on the rails, reports on CAN | PR #147 `docs/om/full-layout.md`, `img/turnout-node.svg`; D-203(3), D-207 |
| 5 | `riley316`'s ESP32-S3 "KITT node" board | `feature/bos-1` `hardware/bos1/pcb/README.md` (marked do not order), `firmware/turnout_test/` |
| (related) | Servo board and MCP23017 on the CSB1's own I2C, `SERVO_TURNOUT` in EX-RAIL | PR #147 `docs/om/installation.md:75-121`, test oval only |

The related pattern is in PR #147 for the test oval. It is not one of the five candidates but it is a
live proposal, so section 5.6 covers it.

## 3. Comparison tables

### 3.1 Safety fit (fixed constraints)

"Meets" means the design in the source meets the rule as written. "Gap" means the rule can be met but
the source does not yet say how. "Fails" means the design as written breaks the rule.

| Constraint | 1 Hut Mega | 2 Maestro | 3 Commercial decoder | 4 Node per turnout | 5 ESP32 board |
|---|---|---|---|---|---|
| D-001, D-228: command starts in EX-RAIL on the CSB1 and reaches the controller; no node or Pi throws on its own | Meets: DCC accessory packet on the rails, decoded by NmraDcc in the hut (#121:47-63) | Depends on the host. Pi over USB: fails. Mega over TTL after decoding DCC: meets, but then it is type 1 or 4 with a Maestro output stage | Meets: the decoder acts on the CSB1's packets | Meets: node decodes DCC from its own rails (#147 `full-layout.md:29-34`) | Fails as designed: Pi serial link or Wi-Fi backup (`pcb/README.md:87-89`); no DCC input on the board |
| D-204: IR foul check before any throw, at the device that moves the points | Meets: hut refuses on FOULED or UNKNOWN; covers EX-RAIL, throttle and raw `<a>` (#121:74-75, 153-184) | Not in the Maestro; runs in the host before it sends a target | Fails as a standalone: no IR input on any decoder named in the repo (unverified for any model). A check upstream (Pi or EX-RAIL) does not cover every path | Gap: node refuses "while ... fouled" only (`full-layout.md:36-37`); unknown must count as fouled | Fails as designed: IR inputs pulled up, so an unplugged sensor reads clear (`pcb/README.md:7`) |
| D-204: unknown counts as fouled | Meets: emitter-off test, presence wire, boot samples, not commissioned all = UNKNOWN (#121:164-175) | In the host | No place to apply it at the decoder | Gap (as above) | Fails (as above) |
| D-204: point-position sensor per turnout | Meets: throwbar switch, presence wire, MOVING and UNKNOWN states (#121:219-236); model not chosen (#121 Q2) | Maestro channels can be inputs (#123 part file), but the logic is in the host | Needs a separate reader; feedback from a decoder is unverified | Gap: no position sensor in #147 (`turnout-node.svg` lists none) | Gap: no dedicated input; IR ports might be reused (unverified) |
| D-204: nothing moves at power-up | Meets: PCA9685 outputs off after power-on, OE D46 pulled up, start from sensed position, never a default angle; bench check of `begin()` (#121:197-215); boot lock until Pi `UNLOCK` (#121 section 6, from #129 4.4) | Factory default "servos off at startup" (#123 part file, Pololu guide p.28). Keeping that setting is a configuration item (unverified how it is locked) | Per model, unverified | Gap: not stated in #147 | Gap: firmware not written; IR4 pin may pulse at power-up (`pcb/README.md:85`) |
| M-05: no bus transceiver on a Mega's Serial0 | Meets: RS-485 on Serial1, DE on D22 (#121:394-398); CAN would be on SPI | n/a (host rule applies) | n/a | Meets with CAN on SPI. If Q-044 put nodes on RS-485, a classic Nano has only Serial0 and the same bootloader risk would arise (unverified for the Nano's bootloader); the Nano Every has Serial1 (#122:91-98) | Not an AVR; ESP32 boot behaviour on UART traffic is unverified |
| Rail-fault exposure (Q-011) | One opto input per hut, isolated "by light"; no isolation-voltage rating or surge protection stated (Phase 1 record for #121) | Via host | One rail connection per decoder; rating per model unverified | One opto input per node, so more inputs than type 1; same missing rating | No rail input; field wiring goes to the Pi instead |
| EX-RAIL learns of a refusal | No: gap stated, options A, B, C (#121 section 8, owner Q3) | Same as host | No | No: same gap; a CSB1-side CAN bridge (D-228) could close it but is not designed anywhere | n/a |

### 3.2 Practical fit

| Item | 1 Hut Mega | 2 Maestro | 3 Commercial decoder | 4 Node per turnout | 5 ESP32 board |
|---|---|---|---|---|---|
| How the CSB1 command reaches the servo | EX-RAIL or `<T id 0/1>` from the Pi > CSB1 > DCC packet on rails > hut opto > NmraDcc > IR check > PCA9685 0x42 > servo (#121:47-63) | Through the host: host decodes or receives the command, checks IR, sends a serial target (Compact, Pololu or Mini SSC protocol, #123) | DCC packet > decoder > servo or motor | DCC packet > node opto > NmraDcc > IR check > servo (#147) | Pi serial line > ESP32 > servo (not a CSB1 path) |
| Where IR and position checks run | Hut Mega | Host controller | Nowhere at the decoder; needs a second controller | Node | ESP32 (firmware not written) |
| Bus dependence on Q-044 | Reports only. Designed for RS-485 (#122); CAN needs "only the bus module and one driver" changed (#122:179-184). Hut 0 stays on USB now (D-101) | Same as host | Command path none. Sensors still need a controller on a bus | Reports only. Designed for CAN (D-207 approved CAN nodes). RS-485 possible on a Nano Every; more nodes lengthen the poll cycle (#122:186-201) | Not designed for either bus; point-to-point serial today |
| Wiring per turnout | Servo lead, IR pair, position switch, presence wires, and the turnout's signal lamps, all run from the hut; lead length set by hut placement (unknown) | As host, plus Maestro channel | Decoder at or near the turnout, rail tap, plus a separate sensor controller | Node beside the turnout: short servo, IR, position and lamp leads; its own rail tap; Cat5e CAN in and out; 12 V accessory bus | Board beside the turnout, 3-wire serial to the Pi, 5 V supply |
| Wiring per hut | One Mega, one DCC tap, Cat5e in and out, 12 V bus tap, BD20s inside, fans (#122:39-55) | n/a | n/a | No huts; a long block with no turnout gets a node of the same kind (#147 `full-layout.md:24`) | n/a |
| Firmware and software already written | None for turnouts on any branch (no NmraDcc or servo-board code found). Full spec: decoder, IR states, servo power-up, position switch, report lines `TO` and `TOREFUSED`, bench plan B0 to B8 (#121). RS-485 frame spec (#122:218-258). Pi side: IR refusal in `right_of_way.py` and `[[foul_ir]]` placeholders on `main` | Part file only (#123); no code | None | None. Proposal page only; CAN message format, bit rate and node board TO CONFIRM (#147:136). Can reuse #121's rules nearly line for line (same AVR family and NmraDcc library) | MicroPython BOS-1 serial and heartbeat code; bench servo scripts with no IR check (`turnout_test/README.md:12`); node firmware not written (`pcb/README.md:89`) |
| Firmware still to write | Hut firmware; Pi parsing behind `mega_feed`'s opt-in flag; `hut_bus` if RS-485 | Host firmware plus Maestro protocol | Interlock hardware plus a sensor controller | Node firmware (port of #121 rules); CAN messages and heartbeat; a gateway (the original Mega cannot keep that role under D-203(2)) or a Pi CAN interface with `mega_feed` changes (#147:116-126) | Node firmware, DCC decoding on ESP32 (feasibility unverified), fail-safe IR input |
| Cirkitt modelling (backlog task 8) | Mega on `main`; PCA9685, 6N137, H11L1, MAX485 part files in PR #123. Needs servo, IR pair, position switch parts. `kitt_inventory` role vocabulary treats `servo` as a Maestro or CSB1 role (audit F179), so a PCA9685 channel role is needed | Maestro part in PR #123; `servo` role already fits `kitt_inventory` | A decoder part, model not chosen | Nano-class part and isolated CAN transceiver part (neither chosen); CAN chain as a new link kind; 6N137 from #123 | ESP32-S3-Zero board part (none) |
| Cost per turnout ($CAD) | Not priced | Not priced | Not priced | Not priced | Not priced |
| 100 ft now, 170 ft later (D-224) | RS-485 1200 m at 100 kbit/s; CAN about 500 m at 125 kbit/s (#122:171); bus estimated 60 to 90 m at 170 ft (#122:163-165). Adding huts adds 4 ms each to the poll cycle (#122:186-197). #122 was drawn for 170 ft and needs the D-224 rework | As host | Rail-fed; no bus for commands | CAN about 300 m at 125 kbit/s (#147:50-53) or about 500 m (#122). About 110 nodes per bus (#122:172). Node count grows with turnouts and long blocks; the track plan is TO CONFIRM | Not designed past the test layout |

No source in the repository gives a price for any of the five types. `docs/epicac.md:132-136` lists
"$" ranges for PCA9685 light boards with no currency and for a different job, so it is not used. The
only $CAD prices found are for USB isolators (`system-review.md:41`), which apply to every type at the
Pi end and are not a per-turnout cost.

## 4. Turnout count

The test oval has four turnouts, T1 to T4, in two curve blocks (B1: T1 and T4; B2: T2 and T3)
(#147 `installation.md:27-38`). The full-layout track plan is not drawn: #147 uses the test oval
stretched to 100 ft as an example and marks the plan TO CONFIRM; #122 Q1 asks the same. Hardware
counts below the test oval are therefore not computed. Under type 1 the test oval is one Mega (hut 0)
now, or two turnout huts (H1, H2) in the Mom-era plan. Under type 4 it is four nodes.

## 5. Each type

### 5.1 Type 1: hut Mega + PCA9685, decoding DCC (PR #121, #122, M-02)

How it works. EX-RAIL, or the Pi through `<T id 0|1>`, asks the CSB1 for a throw. The CSB1 puts a DCC
accessory packet on the rails. The hut reads it through a 6N137 or H11L1 optocoupler on D2 with
NmraDcc, checks the turnout's own IR pair (CLEAR for the settle time, else REFUSE), moves the servo
slowly through the PCA9685 at 0x42, confirms with the throwbar switch and reports `TO` or `TOREFUSED`.
Board address 200 + hut number from a DIP switch, sub-addresses 0 to 3. Huts ignore 100/x and 101/x
until the replacement CSB1's `ROUTE(101)` is reviewed (#121:15-25; R-26).

Safety fit. Meets D-001, D-228 and all three D-204 items as written. The IR check sits next to the
servo, so no path skips it (#121:74-75). Open safety items are listed in #121: Pi-offline refusal gap
(Q3), mid-move foul (Q4), hold or release after a throw (Q9), manual lock release (Q10), watchdog
(Q12, D-216). The rail input has no stated isolation-voltage rating or surge protection (Q-011).

Loss of power or communication. Hut power lost: no pulses, the points stay where they are; the Pi
sees the hut silent and marks its blocks occupied and its turnouts fouled after 3 missed polls
(#122:199-201) or 2.5 report periods (#121:367-375). Pi lost: the hut still decodes and refuses; it
drops every signal permit after 2.5 periods and keeps route locks (#121 section 6). Hut reboot: dark,
then Stop, every turnout boot-locked in its sensed position until the Pi sends `UNLOCK` (#129 4.4).
Bus cut: every hut past the cut goes silent, which fails safe.

Effort. The most complete design of the five. The hut-0 path uses the existing Mega and `mega_feed`
on USB, so it fits D-007 as it stands today (D-203(1)). Firmware is not written.

Against it. The Mega in every hut, RS-485 "decided" and "no Maestro" are Mom-era records (M-02, M-03,
M-04, M-06), not owner decisions; D-218 reversed the Maestro point. D-203(2) assigns the original
Mega to EPICAC eventually, so turnout work built on hut 0 has to move later. D-203(3) says to proceed
with `BD-FLOW`'s microcontroller proposals, which put a node at each turnout. #122 was drawn for
170 ft, has a 0x40 versus 0x42 conflict, sits on a stale base and adds large binaries.

### 5.2 Type 2: Pololu Mini Maestro 12 (D-218)

What it is. A 12-channel servo controller commanded over USB or TTL serial
(`inventory.toml:85-95`; #123 part file). It does not decode DCC. The inventory leaves open whether
the Pi (USB) or the Mega (TX1, D18) commands it. The owner may already own one (inventory note;
"keep the Maestro we own as a spare" is Mom's record in #122:393).

Safety fit. Commanded by the Pi over USB, it fails D-001 and D-228 (the Pi would actuate servos) and
the IR check would run only on the Pi, which does not cover EX-RAIL with the Pi offline
(`CLAUDE.md:15`). Commanded by a hut or node that has already decoded the DCC packet and checked the
IR, it meets the rules, but the deciding device is then type 1 or type 4 and the Maestro is only the
servo output stage in place of a PCA9685. Its factory default is "servos off at startup" (#123, Pololu
guide p.28), which suits the power-up rule if that setting is kept. One central Maestro cannot drive
servos 100 ft away; #122:34 gives lead length and DCC noise as the reason.

Fit as default. Not a command path, so it cannot be the default on its own. It is a valid servo-stage
option behind the type 1 or type 4 interface.

### 5.3 Type 3: commercial DCC accessory decoder

What it is. A purchased decoder that reads DCC accessory packets and drives a servo or motor. No
model, datasheet or part file exists in the repo, so every property below beyond the DCC path is
unverified.

Safety fit. Meets D-001 and D-228 for the command path. It fails D-204's IR rule as a standalone
device: nothing in the repo shows a decoder that refuses a throw on a foul input, and a check placed
upstream on the Pi or in EX-RAIL does not stop a raw packet or a throttle command (`main`
`throttle_modes.py:235` blocks raw `<a>` on the Pi only). It needs an added interlock (for example a
sensor controller that removes the decoder's servo supply when the IR is not clear; not designed,
unverified) and a separate controller to read the position switch and report. That second controller
is most of a type 1 or type 4 node.

Fit as default. Lowest firmware for the decoder itself, but the IR and position work does not go
away, and the interlock between two devices adds a failure mode the single-controller types do not
have.

### 5.4 Type 4: `BD-FLOW`'s node per turnout on CAN (PR #147, D-203(3), D-207)

How it works. One Nano-class node beside each turnout reads DCC from its own rails through an
optoisolator and moves its servo when the CSB1 sends its address. It drives the frog relay and signal
LEDs, reads the BD20s of the nearby blocks and any IR foul sensor or RFID reader, and reports on a
CAN chain (Cat5e, 120 ohm at both ends, isolated transceiver at each node) to a gateway. Each node
sends a heartbeat; a silent node makes its sensors UNKNOWN (#147:106-114).

Safety fit. Meets D-001 and D-228: commands are DCC on the rails and EX-RAIL works with the Pi or
the gateway offline (#147:29-34). The other D-204 items are gaps today, all already in the Phase 1
fix list for #147: the node must refuse on unknown as well as on fouled; a point-position sensor per
turnout is missing; the power-up rule is not stated. Porting #121 sections 3 to 5 and its boot-lock
rule closes all three without new design. The gateway role conflicts with D-203(2) if it is the
original Mega; #147 itself names the Pi on CAN as the other option (#147:125-126).

Loss of power or communication. Node power lost: points stay; heartbeat stops; its sensors become
UNKNOWN (#147:113-114). Gateway lost: the Pi sees every sensor UNKNOWN; nodes still decode and refuse.
Pi lost: nodes still decode and refuse; the permit and lock rules of #121 section 6 would apply once
ported (not stated in #147). The EX-RAIL refusal gap is the same as type 1.

Effort. The least-developed design: board model, isolated transceiver model, bit rate and message
format are TO CONFIRM, and no firmware exists. The decoder, IR, servo and position logic of #121 targets
the same AVR family and the same NmraDcc library, so the core spec transfers. Pin budget per node is
not computed; #122:99-101 found a Nano Every with CAN short of pins for a two-turnout hut, and a
one-turnout node with 12 CROR lamps (#129) would need a lamp driver board (unverified until counted).

For it. Short leads at every turnout; one failed node affects one turnout; CAN gives event reports
and hardware error handling (#122:173, 179-184); matches the owner's stated direction (D-203(3),
D-207) and an active contributor's design; frees the original Mega for EPICAC (D-203(2)).

### 5.5 Type 5: `riley316`'s ESP32-S3 node board (`feature/bos-1`)

What it is. A 40 x 46.4 mm board for three jobs (BOS-1, reader points, turnouts): ESP32-S3-Zero,
two servo ports, five IR ports, two PN532 readers, 3-wire serial to the Pi. Marked "do not order
yet" with five questions open (`pcb/README.md:3-9`).

Safety fit. Fails D-228 as designed: the Pi commands it over serial, with Wi-Fi as a backup idea; there
is no DCC input. Fails D-204: IR inputs are pulled up, so an unplugged sensor reads clear. No position
input. Firmware for servos and sensors is not written; the bench servo scripts have no IR check.

Fit as default. Not adoptable without a new board revision (DCC opto input or a CSB1-side bridge,
fail-safe IR inputs, position inputs, a bus transceiver). At that point it is a type 4 node on a
different chip, and DCC decoding on the ESP32 under MicroPython is unverified.

### 5.6 Related: servo board on the CSB1's I2C (PR #147 test oval)

The CSB1 drives a PCA9685-type board and an MCP23017 over its own I2C, with `SERVO_TURNOUT` and
`ONTHROW`/`ONCLOSE` handlers for the frog relays. The CSB1 is then the authority with no second
device. As written it has no IR check, no position sensor and no power-up rule (Phase 1 record for
#147). Whether EX-RAIL can refuse a `<T>` throw on a sensor state is not established in the repo
(unverified), so the IR rule cannot yet be shown to cover every path. I2C does not reach the full
layout (#147:54-57, #122:153). It can only ever be a test-oval arrangement.

## 6. What each choice does to the open PRs

| Item | If type 1 | If type 4 (recommended) | If type 2, 3 or 5 |
|---|---|---|---|
| #121 DCC accessory turnouts | Kept as the reference; needs the Phase 1 updates (D-218, "owner's decision" wording, Q-044, D-215 bench text, rail-input rating, one copy of the #129 text) | Changed: sections 1 to 5 and 7 become the turnout rules every node follows; hut-specific parts (address plan per hut, 0x42 on the hut Mega, RS-485, hut 0 USB) are rewritten or moved | 2: kept, servo stage swapped. 3: decoding part obsolete, IR part kept. 5: needs an ESP32 port |
| #122 block hut study and CAD | Kept; rebuilt on `main` as small PRs at 100 ft (D-224), 0x40 versus 0x42 fixed | Obsolete as a hut design. Reusable pieces: 12 V accessory bus and voltage-drop table, grounding, fail-safe table, RS-485 frame if Q-044 picks RS-485. Close and salvage | As type 1 for 2; obsolete for 3 and 5 |
| #129 CROR signals | Kept as written (hut drives signal boards) | Kept; "hut" becomes "node" in sections 4 and 5; each node drives its own turnout's lamps | Depends on which device holds the lock |
| #147 O&M and node proposal | Full-layout page becomes the alternative; test-oval turnouts change to hut 0 | Kept as the full-layout plan with the Phase 1 fixes plus #121's rules; test-oval section changes from the CSB1-I2C pattern to four nodes | Test-oval and node pages change |
| `feature/bos-1` node board | Obsolete as a turnout node; BOS-1 and reader-point uses stay (split per `W-bos1-split`) | Same | 5: needs a new revision before any turnout use |
| Cirkitt backlog task 8 | Abstraction proceeds (D-204); part files from #123 | Abstraction proceeds; Nano-class and CAN transceiver parts wait on model choices | Maestro part exists (#123); others have none |

## 7. Risks

### 7.1 Choosing type 4 (recommended)

- The least-detailed design becomes the default. Board, transceiver, bit rate, message format and gateway
  are all open, so the first bench step is further away than with type 1.
- More rail-connected inputs (one per turnout, plus nodes on long blocks). A repeat of the 2026-12-15
  fault would reach each one; the isolation rating question (Q-011) applies to every node.
- Pin budget per node is not counted; CROR lamps may need a driver board at every node.
- Using nodes on the test oval now needs the owner to say that turnout nodes fall under D-203(2) today;
  D-007 still holds for sensors (D-203(1)).
- If Q-044 picks RS-485 for everything, a classic Nano cannot host a transceiver off Serial0 (M-05
  reasoning); a Nano Every or another board would be needed.

### 7.2 Not choosing type 4

- Diverges from D-203(3) and D-207, so `BD-FLOW`'s #147 full-layout page and the CAN work stop being
  the plan, and the owner's stated direction is set aside.
- Type 1 builds turnout control on the original Mega, which D-203(2) later reassigns to EPICAC.
- Longer servo, IR and lamp leads from each hut to its turnouts (exact length unknown until huts are
  placed).

### 7.3 Choosing type 1

- Settles on a Mega per hut, which rests on Mom-era records (M-06, #122 Q2), not owner decisions.
- #122 needs rework for 100 ft, a new base and a decision on its binaries before it can merge.

### 7.4 Not choosing type 1

- The most complete written design moves from "the plan" to "the rules source"; #121 must be
  restructured and #122 closed, which is reviewer and owner time.

### 7.5 Any type that decodes DCC (1, 3, 4)

- EX-RAIL does not learn of a refusal and continues as if the points moved (#121 section 8). The
  owner's choice of option A, B or C (#121 Q3, owner question item 122) is needed whichever of these
  is chosen.
- No controller may act on 100/x or 101/x until the replacement CSB1's sketch, including `ROUTE(101)`,
  is reviewed and approved (R-26).

## 8. Recommendation

Default type: **type 4, one node per turnout, receiving throws as DCC accessory packets from the CSB1
and built to the turnout rules in PR #121** (IR check with unknown counted as fouled, a position switch
with a presence wire, start from the sensed position, boot lock until the Pi's `UNLOCK`, report lines
`TO` and `TOREFUSED`). The test oval's four turnouts get four nodes, so the test oval proves the full-
layout hardware. Type 1 (hut Mega) stays the documented fallback. The Maestro is allowed as a servo
output stage behind either. The commercial decoder and the ESP32 board are not adopted as they stand.

Reasoning:

1. Types 1 and 4 are the only ones that meet D-001, D-228 and D-204 at the device that moves the
   points. Their command path is the same, so the safety case is equal once #147 adopts #121's rules.
2. Between them, type 4 matches the owner's recorded direction (D-203(3), D-207) and leaves the original
   Mega free for EPICAC (D-203(2)); type 1 would build on the Mega that is later reassigned.
3. A node beside each turnout keeps servo, IR, position and lamp leads short at 100 ft and at 170 ft,
   and limits a node failure to one turnout.
4. Type 4's weak point is missing detail, and the detail it lacks is already written in #121 for the
   same processor family and library. Closing the gap is a documentation task.
5. CAN fits a node per turnout better than polled RS-485 (event reports, hardware error handling, no
   bootloader issue on SPI), so this recommendation also suggests answering Q-044 with CAN for
   turnout nodes. Q-044 for other devices (lift, BOS-1, elevator) stays separate.

What it does not decide: Q-044 itself, the node board model, the IR sensor model (`G-turnout-clearance`),
#121 Q3 (Pi-offline feedback) and Q-055 (CROR go-ahead). The power ban (D-215) stands.

## 9. Open facts (not established in any source)

1. Any price, for any type, in $CAD.
2. The full-layout track plan, so the number of turnouts, nodes or huts.
3. The isolation-voltage rating and surge protection for every rail-connected DCC input (Q-011).
4. The node board model and its pin budget with CROR lamps; the isolated CAN transceiver model, bit
   rate and message format.
5. Whether the CSB1 re-sends turnout states at track power-on (affects "nothing moves at power-up" for
   every DCC-decoding type).
6. Whether EX-RAIL can refuse a `<T>` throw on a sensor state (affects the #147 test-oval pattern).
7. Whether any commercial decoder accepts a foul or inhibit input.
8. How the Maestro's startup setting is protected from change; whether the owner owns one.
9. Whether NmraDcc 2.0.17 decodes correctly on the Mega (#121 bench step B2) and on the chosen node
   board.
10. Whether DCC decoding is practical on the ESP32-S3 under MicroPython.

## 10. Question for the owner (Q-033)

**Which turnout controller type is the default for KITT?** Every option keeps D-001, D-228 and the four
D-204 rules; the others stay possible behind the same interface.

- **(a) Node per turnout (recommended).** `BD-FLOW`'s node at each turnout, throws as DCC accessory
  packets from the CSB1, built to PR #121's turnout rules; the test oval uses four nodes; nodes report
  on CAN. This also asks you to confirm that turnout nodes on the test oval fall under D-203(2) now,
  and it suggests CAN for turnout nodes in Q-044.
- **(b) Node per turnout for the full layout; hut 0 on the test oval first.** As (a), but the test oval
  runs the same rules on the existing Mega until the nodes pass the bench. Keeps D-007 unchanged today;
  the hut-0 turnout work moves to nodes later.
- **(c) Hut Mega per block or main-and-siding pair.** PR #121 and #122 as the plan, PCA9685 servo
  board, RS-485 or CAN per Q-044.
- **(d) Another type as default** (Maestro behind a controller, commercial decoder with an added
  interlock, or a revised ESP32 board). Each needs the changes in section 5.
- **(e) Wait.** Keep the interface only (Cirkitt task 8 proceeds); #121, #122, #129, #147 and the
  `feature/bos-1` node board stay on hold.
