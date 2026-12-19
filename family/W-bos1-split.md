# W-bos1-split: split `feature/bos-1` into three PRs and fix its safety findings

- Task id: `W-bos1-split`
- Title: Split `feature/bos-1` into the BOS-1 reader, the beer elevator and the turnout node board; fix the record's safety findings
- State: ready to start (packet written; no work done yet)
- Proposed assignee: `riley316` (author of `feature/bos-1` and `feature/bos1-rfid-housing`)
- Items covered: `branch:feature/bos-1` (head `2e38b14`, 13 commits ahead of `main`, 6 behind) and `branch:feature/bos1-rfid-housing` (head `0ea84d9`, contained in `feature/bos-1`); integration plan sections 3 and 4 (BOS-1 row); replaces `family/T-bos1-rfid.md` as the working packet
- Last checkpoint: 2026-12-19 (Ron)

## 1. Goal and done means

Goal: turn the one mixed branch into three small PRs that Ron can review and the owner can approve one
at a time, with the safety findings from Ron's Phase 1 record fixed before review, and with the
transport of each part stated so the MQTT row in `obsolete.md` can be decided.

Done means:

1. **PR 1, BOS-1 reader** (branch `member/riley316/bos1-reader`): `firmware/bos1/` and
   `hardware/bos1/README.md`, `hardware/bos1/housing/`, `hardware/bos1/perfboard/`,
   `hardware/bos1/pcb_v1/`. The physical test card UID in `firmware/bos1/rfid_test_standalone.py:125`
   is replaced by a made-up UID. The README and `BOS1_PROTOCOL.md` say the Pi port is
   `/dev/serial/by-id/...` of the adapter, never a bare `/dev/ttyUSB*` (the CSB1 is `/dev/ttyUSB0`), and
   that no Pi program owns that port yet. A "Transport" line in `hardware/bos1/README.md`.
   `hardware/bos1/pcb_v1/README.md:5` links `render_top.png`, which is not in the tree: add the
   render or remove the link.
2. **PR 2, beer elevator** (branch `member/riley316/beer-elevator`): `firmware/beer_elevator/`,
   `hardware/beer_elevator/` (bottom frame, unloading test). With these fixes:
   - **Hold the train until the elevator reports BOTTOM.** `PI_PROTOCOL.md:36` (`LOADED` "Restart the
     train"), the sequence at `PI_PROTOCOL.md:58-66`, the example at `PI_PROTOCOL.md:87-91` and the
     header comment at `firmware/beer_elevator/main.py:7` change so the Pi only *requests* a restart
     after `DONE <n>` and then `STATE BOTTOM` (the firmware sends `DONE` after the cart is down,
     `main.py:710-721`, then `STATE BOTTOM` at `main.py:673`). `LOADED` means "beer seen on the train;
     keep the train held". A `FAULT` or `STOPPED` at any step keeps the train held and raises an alert.
     The restart request goes through the CSB1 and the occupancy rules (D-001), never as a direct Pi
     motor command.
   - **No elevator signal wired straight to Pi GPIO without isolation (Q-011).** `PI_PROTOCOL.md:1-21`
     and the `main.py:44-49` comments must not present the direct GPIO14/15/17 link as the design. The
     docs show the Pi link as "pending Q-011" with the isolated options (a USB serial link that a USB
     isolator can cover, or an opto-isolated UART and STOP line), and the GPIO wiring only as a bench
     setup with no layout or Pi power path. Keep the Pi setup steps (`raspi-config`, `config.txt`)
     marked as bench notes for the old Pi.
   - **STOP fails safe.** Today the STOP input uses the internal pull-up (`main.py:49`, `main.py:135`,
     `main.py:272-274`), so a broken or unplugged STOP wire reads "run", and `PI_PROTOCOL.md:21`
     claims the opposite. Change the firmware and docs so an open or unpowered STOP line reads STOP
     (for example a pull-down with the Pi driving "run" high; check that the ESP32-S3 pin used supports
     it), and correct `PI_PROTOCOL.md:21`. Code change only: flashing it is a hardware action (section 8).
   - The breadboard variants (`main_breadboard.py:53-55`, `main_breadboard_left_side.py:52-54`:
     `STOP_WIRE_USED = False`, `START_MODE = "local"`) get a header line: bench only, a can on the cart
     starts a trip without the Pi, never connected to the layout.
   - A "Transport" line in `firmware/beer_elevator/README.md`.
3. **PR 3, turnout node board** (branch `member/riley316/turnout-node-board`, opened as a **draft**):
   `hardware/bos1/pcb/` moved to its own folder name if you prefer (for example `hardware/kitt_node/`;
   say so in the PR). The README states the board does not meet D-207, D-001, M-02 and D-204 yet and
   lists what it must change before any order or firmware (section 9, questions 7 and 8). The Wi-Fi
   backup idea (`hardware/bos1/pcb/README.md:87-89`) is removed. The "Do not order" block stays. The PR
   stays a draft until the owner answers Q-042 and Q-044 and the default controller type (Q-033) is
   chosen; a KiCad redesign waits for those answers.
4. **Transport stated in every PR description**, in this form (facts from Ron's record, check them as
   you split):
   - BOS-1: point-to-point serial to the Pi. Perfboard: 3.3 V UART, 9600 baud, through a USB-to-serial
     adapter (`BOS1_PROTOCOL.md:3-11`). Board v1: USB serial over the Zero's USB-C
     (`hardware/bos1/pcb_v1/README.md:13`, `:36`). No MQTT, no Wi-Fi.
   - Elevator: point-to-point serial to the Pi plus a hardware STOP line; today Pi GPIO UART
     `/dev/serial0` at 115200 and GPIO17 (`PI_PROTOCOL.md:3-21`), to change under Q-011. No MQTT, no
     Wi-Fi.
   - Node board: serial to the Pi through an adapter today (`hardware/bos1/pcb/README.md:39`, `:82-83`);
     must become CAN with commands from the CSB1 (D-207) or the DCC accessory model (M-02). No MQTT.
     Wi-Fi removed.
5. **Parked, not in any PR**: `hardware/control_panel/` (built around the destroyed Pi 5 and CSB1 on one
   15 V supply, `hardware/control_panel/README.md:3`, `:22-28`; waits for Q-011, Q-012 and
   `family/R-protection-study.md`), `firmware/turnout_test/` (no IR foul check,
   `firmware/turnout_test/README.md:12`) and `firmware/rfid_125khz_test/` (train RFID choice is open).
   They stay on `feature/bos-1`; list them in PR 3's description as parked.
6. **`feature/bos1-rfid-housing` closes as contained.** Ron's record checked it file by file: every file
   is in `feature/bos-1` at the same or a newer blob. You confirm on your dashboard card that nothing on
   it is needed beyond `feature/bos-1`. Ron puts it in the owner's close batch (integration plan
   section 3). Do not delete it yourself; it goes after the owner's yes.
7. Each PR: `python -m unittest discover -s tests -p "test_*.py"` passes (no Python service or test is
   added, so this shows nothing on the Pi side broke), CI green, the PR description per section 10.
8. Nothing flashed, nothing wired to a Pi, nothing ordered.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` at `247f7bf`:

- `CLAUDE.md:14-15`: "**The EX-CSB1 is the only authority for track power and motion.** Pi services
  authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe with the Pi
  offline." (D-001)
- `CLAUDE.md:16-17`: "**Dry run by default.** The dispatcher, the Throttle window and the right-of-way
  planner send nothing unless deliberately armed." (D-001)
- `CLAUDE.md:18-19`: "**Never enter an occupied block.** ... Occupancy is never guessed: it comes from
  sensors plus logic, and unknown counts as occupied." (D-001)
- `CLAUDE.md:20-22`: "**Turnout IR foul check:** any code that throws a turnout, or routes a train
  through one, must refuse unless that turnout's IR check reports clear. Unknown counts as fouled."
  (D-001; applies to PR 3)
- `CLAUDE.md:25-26`: "**Ambiguous sensor state → STOP and alert.** The orchestrator never assumes
  success without confirmation." (D-001; the basis for holding the train until BOTTOM and for a STOP
  line that fails safe)
- `CLAUDE.md:39-44`: "**Opening a port can reset the board.** ... A new feature that needs a port it
  doesn't own must be **off by default** (opt-in flag)." (D-002)
- `CLAUDE.md:48`: "Python services are **stdlib only**" and `CLAUDE.md:51`: "Tests must never open real
  hardware" (D-003; the pyserial and gpiozero examples in `BOS1_PROTOCOL.md:55-78` and
  `PI_PROTOCOL.md:72-92` are doc examples only; a real Pi service uses `termios` and fakes in tests)
- `CLAUDE.md:57-58`: "`services/data/` ... **stays on the Pi and never goes in git**" (D-005; a
  card-UID-to-user list is private data)
- `CLAUDE.md:80-83`: a yes for a hardware action "comes from the owner or the person at the hardware,
  directly in your session; flashing needs the owner and a saved backup of the current firmware first."
- `CLAUDE.md:84-86`: "**No power after the fault.** No power returns to the layout, the test oval or any
  replacement command station until the owner records in `decisions.md` that the cause of the
  2026-12-15 120 V fault is found and the fix is in place." (now set by D-215: H6 passed and Q-011
  decided)
- `CLAUDE.md:90-92`: "Work ... on `member/<github-login>/<topic>` ... Never push to `main` or to another
  task's branch."

## 3. Files and line ranges to read, in order

On `main` (`git show origin/main:<path>`):

1. `CLAUDE.md:12-60`, `:78-92`: the rules above.
2. `firmware/elevator_controller/elevator_controller.ino:1-6`, `:50-53`: the MQTT-gateway stub on
   `main` that your elevator replaces. Read only; do not delete it (section 9, question 10).

On `feature/bos-1` (`git show origin/feature/bos-1:<path>`):

3. `firmware/beer_elevator/PI_PROTOCOL.md:1-94`: the whole Pi protocol; most of the PR 2 fixes are here.
4. `firmware/beer_elevator/main.py:1-11` (header and delivery steps), `:36-52` (pins, Pi link, STOP,
   `START_MODE`), `:130-135` (pull-ups), `:272-274` (`stop_wire`), `:303-328` (`handle`),
   `:662-724` (main loop: `LOADED` at 705, `DOWN` at 711, `DONE` at 721, `BOTTOM` at 673).
5. `firmware/beer_elevator/main_breadboard.py:53-55` and `main_breadboard_left_side.py:52-54`: the
   bench settings.
6. `firmware/beer_elevator/README.md:1-16`: where the Transport line goes.
7. `firmware/bos1/BOS1_PROTOCOL.md:1-14`, `:55-80`: link, adapter, udev note, doc example.
8. `firmware/bos1/README.md:1-27` and `hardware/bos1/README.md:1-32`: BOS-1 overview, open items.
9. `firmware/bos1/rfid_test_standalone.py:123-126`: the test card UID to replace.
10. `hardware/bos1/pcb_v1/README.md:10-36`: Pi USB power and the planned USB link (M-08, Q-011).
11. `hardware/bos1/pcb/README.md:1-31` (status, open items, plan), `:72-90` (pins, wired link and
    Wi-Fi backup): the node board facts for PR 3.
12. `firmware/turnout_test/README.md:1-12` and `hardware/control_panel/README.md:1-35`: only to know why
    they are parked.

On the `coordination` branch, if you need the evidence: `review/phase1-2026-12-19.md:1024-1065`
(Ron's verified records for both branches).

Skip: every 3MF, STL, PNG, PDF, Gerber zip, `.kicad_pcb`, `.kicad_sch` and `.step` file (move them with
`git checkout origin/feature/bos-1 -- <folder>`, do not open them); `hardware/bos1/housing/` beyond its
README; `hardware/control_panel/` scripts and `_superseded_*` folders; the elevator light code
(`main.py:62-120`, `:150-245`) and its light test scripts; `firmware/bos1/main.py` except
`:40-46` and `:355-368` if you need the heartbeat.

## 4. Decisions that constrain it

- D-001 (safety rules), D-002 (one owner per port), D-003 (stdlib, tests), D-005 (private data)
- D-202 and D-215 (power ban until H6 passes and Q-011 is decided)
- D-203 (separate microcontrollers approved; whether your ESP32-S3 boards are inside that approval is
  not decided)
- D-204 (turnout interface for any controller type; IR foul check, a point-position sensor per
  turnout, nothing moves at power-up)
- D-207 (CAN turnout nodes; D-001 stands: turnout commands originate at the CSB1 and reach nodes over
  CAN)
- D-212 (the owner supervises all human tasks)
- M-02 (turnouts by DCC accessory command from the CSB1, decoded in the hut, refused on IR fouled or
  unknown, Pi offline safe; Mom's record, matches the default for Q-042)
- M-05 (a bus transceiver never on the boot UART; Mom recorded it for the Mega, Ron applies it to any
  board on a bus)
- M-08 (every Arduino its own supply, USB for data only; Mom's record, unproven)
- D-218 (the Pololu Maestro is allowed again as a turnout controller type under D-204; supersedes M-03)
- Open: Q-011, Q-012, Q-033 (default type), Q-042, Q-044

## 5. Overlaps

| Overlap | Owner | How to reach |
|---|---|---|
| `feature/test-track-sensor-design` (your other branch: PN532 13.56 MHz, RS-485 box to box, fault notes against D-206) | `riley316` | your own; keep it separate from these PRs |
| `BD-FLOW`'s CAN turnout-node proposals, PR #147 (`docs/om/full-layout.md`, Nano node per turnout) | `BD-FLOW` | dashboard request or a `for-ron` comment on #147 |
| PR #121 (turnouts by DCC accessory command, hut model), PR #129 (CROR signals) | owner, held (integration plan section 5) | `for-ron` comment on your PR 3 |
| PR #99 (fridge COLD-01 notes, "pending the elevator handover") | Mom-era PR, needs changes | `for-ron` comment; Ron links your elevator PR there |
| PR #105 (track lift, RS-485 Mega) and the beer chain transport | owner, held | Ron, through `obsolete.md` |
| `firmware/arduino/rfid_reader_mega` and `kitt_mega` (125 kHz train RFID on the Mega) | `main` | not touched by your PRs |
| `family/R-protection-study.md` (Q-011 GFCI and USB isolation) | Ron | dashboard; it decides the elevator and BOS-1 Pi link |
| `W-salvage-three` (RFID bench sketches for the Mega) | up for grabs | no shared files |

## 6. Branches

- `member/riley316/bos1-reader`, `member/riley316/beer-elevator`, `member/riley316/turnout-node-board`,
  each from `origin/main`, with the files taken from `origin/feature/bos-1`
  (`git checkout origin/feature/bos-1 -- <paths>`) so each PR has only its own files.
- Leave `feature/bos-1` as it is: it keeps the parked parts. Do not push to `main`, to
  `feature/bos1-rfid-housing` or to another task's branch.
- Commit as your GitHub login with its noreply address; no personal names in git (FAMILY.md step 5).
- Before opening PRs, check whether a PR already exists for `feature/bos-1`
  (`gh pr list --head feature/bos-1`). If one does, tell Ron on your card; Ron closes it with the
  owner's yes once the three PRs are open.

## 7. Model, effort, token estimate

- Recommended: Opus, high effort, no `ultracode`. PR 2 changes a safety protocol and a fail-safe input;
  PR 3 is a safety design statement. Cheaper option: Sonnet, medium effort, for PR 1 alone (file
  moves, one UID, docs).
- Estimate: about 70k tokens (range 55k to 90k). Basis: packet and rule files about 61 KB (`FAMILY.md`,
  this packet, `decisions.md`, `questions.md`, `people.md`, `CLAUDE.md`), branch files listed in
  section 3 about 41 KB, record section about 17 KB: about 119 KB / 3.5 = 34k tokens; git output for a
  210-file branch about 5k; output (doc and firmware edits, three PR descriptions, checkpoints) about
  10k; tool overhead and re-reads about 20k.

## 8. Checkpoints, resume and hardware

- Checkpoints and resume: `FAMILY.md` steps 7 and 8. Checkpoint at least after each PR is opened and
  before asking any of the owner questions in section 9.
- Hardware: none needed for this task. No flashing of the elevator or BOS-1 ESP32, no wiring to any Pi,
  no serial port opened on a Pi, no ordering of `pcb_v1` or the node board. Flashing the STOP fix later
  needs the owner's yes in that session and a saved copy of the firmware on the board first.
  ESP32 bench work is not itself under the power ban, but anything wired to the new Pi or the layout
  waits for D-215.
- The power ban (D-215) stays until Ron records both conditions as met.

## 9. Questions likely to come up

1. *Is "hold until BOTTOM" decided?* Yes, as Ron's answer from D-001: `CLAUDE.md:25-26` says the
   orchestrator never assumes success without confirmation, and a cart still moving down is not a
   confirmed clear track. The train restarts only after `DONE` and `STATE BOTTOM`, through the CSB1,
   dry run by default, never into an occupied block. Replacing BOTTOM with a cart-clear sensor would be
   an owner question (no Q-id yet; Ron numbers it in Workflow 2).
2. *Which Pi link for the elevator: USB or opto-isolated GPIO?* Not decided: owner question, part of
   **Q-011** (on hold for Ron's protection study). Document both isolated options; do not choose.
3. *Must the STOP line fail safe if the elevator is not train motion?* Yes, from `CLAUDE.md:25`
   (ambiguous sensor state means STOP). Whether the CSB1 authority rule (D-001) also covers the elevator
   motor is an owner question (no Q-id yet).
4. *Are my ESP32-S3 boards allowed under D-203?* Not decided: owner question (no Q-id yet; D-203 notes
   that which proposals it covers is open). Keep the PRs as designs and firmware; nothing installed.
5. *Do I add the BOS-1 and elevator ports to the `CLAUDE.md` port table?* No, not in these PRs (Ron, from
   D-002): no Pi program opens those ports yet. The row comes with the first Pi service that owns the
   port, off by default, with `flock`, the by-id path, stdlib only and fakes in tests.
6. *Is card tap the way to order beer, and where does the card list live?* Owner question (no Q-id yet).
   Where it lives is decided by D-005: in `services/data/` on the Pi only, never in git. The KITT LINK
   orders link is not part of this task.
7. *What must the node board change to follow D-207, D-001 and M-02?* Turnout commands originate at the
   CSB1 and reach the board over CAN (D-207) or as DCC accessory packets decoded on the board (M-02);
   neither the Pi nor Wi-Fi may command a servo (Q-042 default). An IR input that is unplugged or broken
   reads fouled, not clear (`CLAUDE.md:21-22`; today `hardware/bos1/pcb/README.md:7` pulls it up to
   clear). A point-position sensor per turnout and no servo movement at power-up (D-204). A bus
   transceiver off the boot UART (M-05). Update the Mini Maestro wording at `README.md:5`: the Maestro is
   allowed again as one controller type under D-204 (D-218), not the board's design.
8. *CAN or RS-485 for the node board?* Not decided: **Q-044**. Whether a node may ever command a turnout:
   **Q-042** (default recorded: no). The default controller type: **Q-033**, after Phase 1 compares
   PR #121 with `BD-FLOW`'s proposals.
9. *Board v1 is powered from the Pi's USB; is that allowed?* Not decided: **Q-011** and **Q-012** (M-08 is
   Mom's unproven record). `pcb_v1/README.md:23-28` already offers an EXT supply; keep both options
   documented and do not order.
10. *Can I delete `firmware/elevator_controller` on `main`, now that my elevator replaces it?* Not in
    these PRs. A removal needs a majority vote of core users (3 of 4, D-209) through a
    `refactor-proposal` issue. Say in PR 2 that it replaces the stub; Ron takes it to the vote with the
    MQTT row.
11. *Can I put the control panel in a PR?* Not now: it shares one 15 V supply between the CSB1 and the Pi,
    the coupling the fault study is examining (Q-011, Q-012).

## 10. Report back

PR description (each of the three): what it contains and what it leaves out; the Transport line; the
safety fixes made (PR 2: hold until BOTTOM, no direct GPIO, STOP fails safe; PR 3: the list from
section 9 question 7); tests run and result; "not verified on real hardware" for every firmware change;
decisions relied on (D-001, D-002, D-003, D-005, D-203, D-204, D-207, D-215, D-218, M-02); open owner
questions by Q-id; the parked parts that stay on `feature/bos-1`.

Dashboard card (`members/<uid>/tasks/W-bos1-split`): status, pct, branch, the three PR numbers,
checkpoint_at, next, model, effort, tokens_used, tokens_left, reserve_5h, reserve_week, plus one line:
"feature/bos1-rfid-housing: nothing needed beyond feature/bos-1, ready for the owner's close batch".
