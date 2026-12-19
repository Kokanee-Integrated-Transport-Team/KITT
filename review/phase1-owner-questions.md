# Phase 1 owner questions, consolidated (2026-12-19)

Source: the 137 owner questions raised by the Phase 1 reviewers (`review/phase1-2026-12-19.md`, 63 items
at `main` `247f7bf`), checked against `questions.md` (Q-001 to Q-045) and `decisions.md`.

Result:

| Outcome | Items |
|---|---|
| New owner questions Q-046 to Q-059 (section 1) | 42 |
| Join an open question already in `questions.md` (section 2) | 26 |
| Covered by a recorded decision (D-215, H6 and H1) | 1 |
| Merge approvals: go to the dashboard merge queue, not to questions (section 4) | 13 |
| Answered by Ron from recorded decisions, R-01 to R-27 (section 3) | 36 |
| Deferred by Ron to a later packet, R-28 (section 5) | 19 |
| Total | 137 |

Ron adds Q-046 to Q-059 to `questions.md` and the dashboard. Each merge still needs the owner's
approval at the PR's current head. Nothing here moves hardware or changes the power ban (D-215).

## 1. New questions for the owner

### Fault and replacement hardware

**Q-046** (SAFETY). Who: `matthew-wahl-FLOW` (or the person present at the fault).
Two facts for the protection study: (a) was the vacuum plugged into a wall outlet (mains) at the
time of the fault, or battery powered, as `riley316`'s sensor README says? Q-041 records it as
running, not whether it was plugged in. (b) Since the fault, has a GFCI outlet been installed where
the layout or the cleaning tools plug in? PR #147 records one as added; Q-041 says unknown.
- Options: Mains; no GFCI installed since / Mains; GFCI installed since / Battery powered
- Blocks: `family/R-protection-study.md` and Q-011, so D-215 condition 2 (power return); the incident record in #147; the fault section of `feature/test-track-sensor-design`
- Items: 54, 133
- Ron's recommendation: answer now; the study cannot model the current path without the source voltage. Basis: D-206, Q-041, D-215.

**Q-047**. Who: `matthew-wahl-FLOW`.
Is the replacement command station another EX-CSB1, and the replacement Pi another Raspberry Pi 5?
- Options: Same models (EX-CSB1, Pi 5) / Different models (say which) / Not chosen yet
- Blocks: H3 buy list; Cirkitt part file `hardware/parts/ex-csb1.toml` (#89); Pi temperature bar thresholds (main `docs/pi-temp-bar.md`, #96, #109); control enclosure and control panel dimensions; CSB1 USB id used in #102 and #105
- Items: 3, 14, 136
- Ron's recommendation: same models; the part files, enclosure, bar thresholds and the EX-RAIL sketch in `kitt/ex-csb1/` assume them. Buying still needs the owner's yes (H3).

### Mega firmware

**Q-048**. Who: `matthew-wahl-FLOW`.
Which build goes on the surviving Mega (now running `mega_pin_test`) when it is next flashed: main's
`kitt_mega` 1, or the builds from #109 and #139 after they merge? Each flash still needs the owner's
yes in the session doing it and a saved `.hex` backup first (R-16).
- Options: Main's kitt_mega 1 first / Wait for the #109 and #139 builds / Leave mega_pin_test for now
- Blocks: H4; enabling the #74 service (R-12); the track-power lamp for #134 and #135; order of the Q-014 bench test
- Items: 35, 48, 91
- Ron's recommendation: main's `kitt_mega` 1 once the new Pi is running, as the merged and reviewed build; the #109 and #139 builds after they merge; `wdt_bench` (Q-014) before any watchdog build. Basis: H4, CLAUDE.md flashing rule, plan section 2.

### Drive limits and live features in KITT LINK

**Q-049** (SAFETY). Who: `matthew-wahl-FLOW`.
PR #134's throttle test lap lets any roster loco (6313, 3176, 645, 688) run up to step 60. Mom
reported the owner approved this (U-09), but M-01 caps 6313 at step 24, forward only, and allows no
widening without a new owner approval. Which limits apply to the throttle lap? The lap's details
(5:00 exact or about, what ends it early, attention timer A or B, hand-started only) go to its code PR.
- Options: Keep M-01 (6313 to 24; 645 to 60 in D-104 stages) / Widen per U-09 (all roster locos to 60) / Decide at the code PR
- Blocks: #134; #141, which uses its timetable
- Items: 88, 89
- Ron's recommendation: keep M-01; add 3176 and 688 only after each passes a test (3176 never ran on the oval, 688 may have no motor). Basis: M-01, D-104, D-206.

**Q-050** (SAFETY). Who: `matthew-wahl-FLOW`.
PRs #137 and #141 let two trains (6313 and 645) run laps at once in developer mode on the test track,
kept apart by timing only. That is an exception to D-001 ("never enter an occupied block", every
mode), and if the Pi stops both trains keep running. Mom reported the owner approved it (U-08, L1).
Confirm it, or wait for per-block detection now that D-213 and D-214 are approved?
- Options: Wait for per-block detection / Allow timing only (2 locos, test track, developer mode) / Reject two-train runs
- Blocks: #137 (switch X16, N11 exception), #141
- Items: 96, 97, 98, 99, 100
- Ron's recommendation: wait for per-block detection, which keeps D-001 intact. If timing is allowed, Ron asks next about the Pi-stops options A, B, C and the mechanism, and two-train runs stay refused until the B5/B6 shorts are fixed (M-15). Basis: D-001, CLAUDE.md "EX-RAIL must stay safe with the Pi offline", D-213, D-214, M-15.

**Q-051** (SAFETY, MAJOR). Who: `matthew-wahl-FLOW`.
PR #130 designs throttle panels inside KITT LINK. It needs the CLAUDE.md rule "never add a command
path to KITT LINK's viewer process" changed to allow one-word intents (up, down, stop, finish, estop)
to the drive process, which keeps the port, the caps and the stop sequence. It starts era v6.0.
Approve the rule change?
- Options: Approve the rule change now / Merge as design; decide at the first build PR / Reject; no command path in the viewer
- Blocks: #130; era v6.0; #138's "drive not answering" alarm source
- Items: 82, 83, 84, 85, 86
- Ron's recommendation: merge the design with the change marked as proposed and decide at the first build PR, which cannot run before D-215 is met and a new Pi is in. At that PR Ron recommends the stop sequence for a lost panel and for a mode change, and one live panel only. Basis: CLAUDE.md:17, D-006, D-215, M-01.

**Q-052**. Who: `matthew-wahl-FLOW`.
PR #135's LIVE TEST light flashes while any program that can write to the CSB1 runs (R-21). (a) With
no light acknowledged, should track ON be refused or only warned? (b) Approve the new `mega_feed`
write path (letters T, E, K); the Mega reflash it needs stays a separate yes.
- Options: Warn only; approve the write path / Refuse ON; approve the write path / Decide after power returns (D-215)
- Blocks: #135; the light rows in #134 and #141
- Items: 93, 94
- Ron's recommendation: decide after power returns, then warn only; refuse ON would tie every live run to a reflashed Mega that answers "OK live", and the light is not a safety device. Basis: D-001, D-002, D-215, review of #135.

### Elevator and lift

**Q-053** (SAFETY). Who: `matthew-wahl-FLOW`.
`riley316`'s beer elevator (`feature/bos-1`) is an ESP32 that the Pi commands over a GPIO UART, with a
STOP wire on Pi GPIO17. D-001 makes the CSB1 the only authority for track power and train motion. May
a Pi-commanded elevator controller move the elevator, with a hardware STOP?
- Options: Yes, with a fail-safe STOP and a USB link / Yes, as designed (GPIO UART and STOP) / No; elevator moves only from the CSB1
- Blocks: the elevator PR split from `feature/bos-1`; fundamentals item 3
- Items: 23, 24
- Ron's recommendation: yes with conditions: STOP must fail safe (today a cut wire reads "run" through the ESP32 pull-up); the link goes over USB so it can be isolated under Q-011; the train stays held until the elevator reports BOTTOM (R-11). Basis: D-001, D-002, Q-011, review of `feature/bos-1`.

**Q-054** (SAFETY). Who: `matthew-wahl-FLOW`.
The track lift design (#105, and `lift_relays` in #132) puts a relay between the CSB1 output and the
lift rails that closes only when the lift is locked at the top. It removes power and also restores it.
Is that allowed under D-001 (CSB1 sole authority for track power)?
- Options: Allowed as an interlock in series / Cut only; never restore / Decide with the lift design
- Blocks: #105; the `lift_relays` rows in #132; the lift controller design
- Items: 70, 114
- Ron's recommendation: allow it as an interlock: in series after the CSB1, closed only at LOCKED_TOP, open on any fault or unknown, so it can never power rails the CSB1 has off; the lift's own e-stop stays. Basis: D-001, `docs/track-lift.md:204-215` on #105.

### Signals, layout and tags

**Q-055** (MAJOR). Who: `matthew-wahl-FLOW`.
PR #129 replaces the block signals with CROR absolute signals at each turnout, not in force until
commissioned. (a) Is the CROR Signal Rules chart (a PDF on the dead Pi's desktop) still available?
(b) Go ahead now, or wait for the turnout controller choice (Q-033)? Retiring the old heads at
0x40/0x41 and the printed look for the F/M/S signals (option B or C, `feature/turnout-signal`) follow
from this answer.
- Options: Approve direction; chart available / Wait for Q-033 / Drop CROR; keep block signals
- Blocks: #129; #121 section 6 (kept in step with #129); lamp tags in #103; salvage of `feature/turnout-signal`
- Items: 126, 127, 128, 137
- Ron's recommendation: wait for Q-033; #129's locking runs in the hut of #121, which is one of the options Q-033 decides. The chart is never committed (M-14). Basis: D-204, M-14, review of #129.

**Q-056**. Who: `matthew-wahl-FLOW`.
Full-layout track length: about 100 ft (PR #147) or about 170 ft (PRs #101 and #122)?
- Options: About 100 ft / About 170 ft / Not set yet
- Blocks: alignment of #101, #122 and #147; power budget; bus length (Q-044)
- Items: 108, 125, 132
- Ron's recommendation: none; it is the owner's plan. The docs are brought in line with the answer.

**Q-057**. Who: `matthew-wahl-FLOW`.
Equipment tags (#103): (a) do the replacement Pi and CSB1 keep PI-01 and CSB-01 (like-for-like
swap)? (b) Which prefix for CAN turnout nodes and other non-Mega microcontrollers?
- Options: Keep PI-01/CSB-01; NODE- for nodes / New tags PI-02/CSB-02; NODE- for nodes / Other (say which)
- Blocks: #103; tags in the inventory (#132)
- Items: 110, 111
- Ron's recommendation: keep PI-01 and CSB-01 (the tag names the place in the system; the inventory records the unit change) and NODE- for nodes, beside D-210's PWM-L- and PWM-S-. Basis: D-210, review of #103.

### Housekeeping and votes

**Q-058** (MAJOR, vote). Who: `matthew-wahl-FLOW` confirms, then core users vote (3 of 4).
PR #127 removes KITT LINK's Wiring tab; the BMS-style System tab replaces it. Mom reported the
owner's approval (U-10), which is not proof, and removing code needs 3 of 4 core users (D-209).
Remove the Wiring tab?
- Options: Remove it (vote yes) / Keep it (vote no) / Vote after #127 is rebased
- Blocks: #127 (and closing #100 and #125)
- Items: 74, 76
- Ron's recommendation: vote yes once #127 is rebased onto `main` and CI passes, so the vote is on the head that would merge. Basis: CLAUDE.md removal rule, D-209, charter section 7.

**Q-059**. Who: `matthew-wahl-FLOW` (`riley316` for `feature/bos1-rfid-housing`).
Close the superseded batch in plan section 3: PRs #85, #104, #110, #119, #128 (all in #132), #100 and
#125 (in #127); delete branches `feature/kitt-mega-pca-bar` (in #109), `wip/power-lamp` and
`backup/local-main-lamp-2026-12-12` (on `main` as 699b045), `feature/bos1-rfid-housing` (in
`feature/bos-1`) and `feature/rfid-reader-jmri` (sketch on `main`, bridge rejected by D-004).
Ancestry is checked; nothing is lost.
- Options: Close the whole batch / Close all but the ones I name / Not now
- Blocks: #132 as the single inventory PR; the #127 rebase; branch cleanup
- Items: 28, 29, 51, 52, 53
- Ron's recommendation: close the whole batch. Ron closes each with a comment naming where its content is, keeps `feature/inventory-procurement` until #108 and #114 are retargeted, and deletes `riley316`'s branch only after `riley316` agrees. Nothing leaves `main`, so no core vote is needed. Basis: plan section 3.

## 2. Items that join open questions

These are already open in `questions.md`. Ron updates the wording on the dashboard where noted.

| Open question | Items | Update |
|---|---|---|
| Q-011 (GFCI and USB isolation; protection study) | 20, 135 | The study also covers the Mega's own input (VIN or 5V pin) and the elevator link (Q-053) |
| Q-012 (power option 4) | 26, 62, 134, 135; also 42 and 124 (supply part) | Covers per-Arduino supplies (U-02/M-08), the `feature/bos-1` control panel's single 15 V supply, the hut supply scheme and the Mega supply voltage for the block lights |
| Q-014 (Mega watchdog) | 44, 45 | The `wdt_bench` test can run on a PC; the Mega is on the bench and no layout power is involved |
| Q-023 (MCP23017 frog relays) | 130 | Phase 1 has read `BD-FLOW`'s proposals (#147), so Ron now asks whether it is in D-203's scope |
| Q-033 (default turnout controller) | 25, 113, 117, 118, 123, 129 | Phase 1 comparison done. Options: (a) hut Mega per block decoding DCC accessory commands (#121, #122); (b) `BD-FLOW`'s node per turnout, DCC on the rails, CAN reports (#147 full layout); for the test oval, the servo board on the CSB1's I2C (#147) only with an IR foul check, point-position sensor and power-up rule added (D-204). `riley316`'s ESP32 node board cannot be adopted as designed: Pi or Wi-Fi commanded, and an unplugged IR sensor reads clear |
| Q-034 (Cirkitt tab gate) | 8, 9 | The Test panel is commissioning, row X12 of `docs/permission-modes.md` (developer level), which favours developer mode |
| Q-042 (turnout authority) | 119 | Add: #121 and #147 send turnout commands as DCC on the rails, while D-207 as recorded says "over CAN"; the owner confirms which was meant |
| Q-043 (Maestro) | 65, 69, 72 | none |
| Q-044 (RS-485 or CAN) | 59, 66, 68, 73, 101, 113, 121 | Also decides EPICAC's third row (#102) and the test-track sensor box link |

Covered by a recorded decision: item 64 (which peripherals survived; NVMe recovery) is the H6 check
list, which D-215 makes condition 1 for power return, and H1.

## 3. Answers Ron gives from recorded decisions

| Id | Items | Answer | Basis |
|---|---|---|---|
| R-01 | 2, 32 | Merge order: #95 first; Cirkitt stack A (#89 to #94) before stack B (#96, #98, #120), which rebases onto stack A; #74 before #109; #109 and #117 before #139 | charter section 2 (Ron sets order of work); plan sections 1 and 2 |
| R-02 | 13 | Rework #96: temperature bar to the PCA9685 at 0x43 (OE D5), rebase onto stack A, keep the Mega and BD20 placement; do not close | Q-035; main `docs/pi-temp-bar.md:80-112` |
| R-03 | 10 | The Test panel's stage-change audit goes to `services/data/admin_audit.jsonl` in the `kitt_admin` shape `{ts, user, event}` plus fields | Q-036 (interim answer) |
| R-04 | 11 | "Confirmed by the owner" records the signed-in developer account from `kitt_admin`, not a typed name; the owner's approval of the resulting patch PR stays the control | charter section 2 (proof rule); `docs/permission-modes.md` X12 (strict logged audit) |
| R-05 | 16 | Record the hut Mega, PCA9685 and DCC-accessory chain in `kitt-system.toml` as one option behind the D-204 interface, marked as Mom's record, not as decided | D-204; M-02, M-03 (Mom's records); Q-043 |
| R-06 | 17, 38, 60 | The 5 V driver and servo supply, the Mega's own adapter, the light 1 supply wording and the sensor boxes' power and fusing are proposals pending the protection study and Q-012; docs say so | M-08/U-02 unproven (`decisions.md` rule for design choices); Q-011; Q-012 |
| R-07 | 18 | RFID reader on D17 (Serial2), as main's `kitt_mega` and `kitt-system.toml` have it; D18/D19 (Serial1) stay free for a bus. If the wire is found on D19, it moves at the bench with the yes of the person there | `firmware/arduino/kitt_mega/README.md` pin table at `247f7bf`; M-05 |
| R-08 | 19 | Keep the Mega regulator's 0.77 W labelled DERIVED with its 40 C assumption and use it for advice only (WARN at most, no FAIL) until a published or measured figure exists | review of #120; `kitt-system.toml:152-153` on that branch |
| R-09 | 21 | Card-tap orders sit beside ordering by name: the goal names both an RFID tag and the KITT LINK dashboard. The card-UID-to-user list lives only in `services/data` on the Pi; the committed test card UID is removed | charter section 1 item 1; D-005 |
| R-10 | 22 | ESP32-S3 controllers for BOS-1 and the elevator are within D-203 point 2. They stay point-to-point (USB serial to the Pi) until Q-044 is decided; each Pi port gets a named owner in the CLAUDE.md port table, off by default, and Pi-side code is stdlib | D-203; D-002; D-003; Q-044 |
| R-11 | 27 | The train stays stopped until the elevator reports BOTTOM (or a recorded clearance of the cart from the track); no restart on LOADED while the cart moves; any restart goes through the CSB1 and the occupancy rules | D-001 (unknown counts as occupied; CSB1 sole authority for motion) |
| R-12 | 31 | Enabling `kitt-mega-feed` on the new Pi is a hardware action: the owner's yes in the session on that Pi, after `kitt_mega` is flashed and the unit uses the Mega's `/dev/serial/by-id` path instead of `/dev/ttyACM0`. No question now | charter section 2 (hardware actions); D-002; plan section 1 row 4 |
| R-13 | 34, 41 | The block lights build (#139) becomes `kitt_mega` 3; #109 stays `kitt_mega` 2, so each READY line names one build | review of #109 and #139 (version clash) |
| R-14 | 37, 67 | U-03 (hut-0 pin map) is confirmed by the owner's approval of #132 at its updated head; until then docs call it Mom-reported | charter section 2 (proof rule); review of #132 |
| R-15 | 39, 40, 42 | The kit LED diameter is measured by the person printing (human task, D-212); fixtures are printed after that and after #139's hardware is chosen; the PCA9685 breakout, resistor values and self-flashing LED model come as a buy list for the owner's yes with the block-lights hardware PR. Supply voltage: Q-012 | D-212; charter buying rule; review of #118 (`led_d` 5 mm assumed) |
| R-16 | 46 | No backup of the Mega's present flash exists; the pre-`kitt_mega` backup is on the NVMe (M-17, H1). Before any flash, the session doing it reads the flash with `avrdude` into a `.hex`, keeps a second copy where the owner says, and records the path in H4 | CLAUDE.md flashing rule; H4 item 3 |
| R-17 | 50 | Yes: every new BD20 passes `bd20_bench_test` before installation, and a DCC test on the layout after power returns before its block is trusted | D-213; #148; H6; `docs/permission-modes.md` X12 |
| R-18 | 63 | Keep both EPICAC option holds (MAX7219 pins, PCA9685 addresses) until the driver is chosen; under D-203 point 2 EPICAC gets the original Mega, so the holds are on the right board. The driver choice is asked when EPICAC is built | D-203; `docs/epicac.md:8-9` on main |
| R-19 | 75, 77 | Ron adds the brewery enclosure, beer train and Pi temperature bar to the Systems list in the #127 rebase; the owner's approval of #127 at its new head confirms the lists | charter section 1 (goal items 1 to 3); main `docs/pi-temp-bar.md` |
| R-20 | 87, 90 | Yes: 6313 is inspected and its decoder tested (H6) before it is offered in any drive or lap; the design docs say so | D-206; H6; D-215 |
| R-21 | 92 | "Live" means any KITT program that can write to the CSB1, from port open to `<p0>` confirmed (lap, drive, throttle lap, dispatcher live). The Cirkitt LIVE and Test panels only read, so they are not live | `docs/live-test-lights.md` on #135; #93 (read only) |
| R-22 | 95 | For now the LIVE TEST light is on the one Mega; the host after the EPICAC split is set when the split is designed | D-203 |
| R-23 | 104 | Yes: add "only roster locos are on the track" to the lap and drive checklists; the safe start sets only roster locos to speed 0, so another loco would not be covered | M-09 |
| R-24 | 105 | Yes: read 645's CV122 and turn off "Remember Current Speed" once a programming track is powered again after D-215, with the yes of the person at the hardware | M-15; D-215 |
| R-25 | 107 | Yes: the fridge may have its own controller | D-203 point 2 |
| R-26 | 120 | No hut acts on real points until the replacement CSB1's EX-RAIL sketch, including ROUTE(101), is reviewed and its change approved by the owner; flashing it needs the owner's yes and a backup | M-02 (CSB1 turnout and accessory changes need the owner's yes); charter flashing rule; H3 |
| R-27 | 131 | The original Mega goes to EPICAC eventually, so it is not the long-term CAN gateway; #147 names another board for that role or marks the Mega as gateway for now only | D-203 points 1 and 2 |
| R-28 | see section 5 | Deferred: put to the owner when the doc is refreshed and the questions it depends on are answered, one doc at a time | charter section 2 (Ron sets order of work); plan section 4 |

## 4. Merge queue (not questions)

Items 1, 4, 5, 6, 7, 12, 30, 33, 36, 43, 47, 49, 71: approval of #89, #90, #91, #92, #93, #95, #74,
#109, #117, #139, #146, #148 and #133. Each goes to the dashboard merge queue as an approval at the
PR's current head (charter section 2); Mom-era approvals do not apply. Plan section 1 lists those
ready now; #109, #133 and #139 wait for their rebases (plan section 2).

## 5. Deferred (R-28)

| Items | Doc | When Ron asks |
|---|---|---|
| 15 | #97 KiCad board choice | when a PCB is wanted (Cirkitt backlog 11, after stack A) |
| 55, 56, 57, 58, 61 | `feature/test-track-sensor-design` (boxes, RFID frequency, IR set, sidings, frog power and rail code) | after the doc is corrected for D-206, D-213, D-214 and raised as a PR (plan section 4) |
| 78, 79, 80, 81 | #138 Alarms tab (levels, who acknowledges, notifications, retention and tab position) | at the build PR; the design merges with them listed as open |
| 102, 103 | #107 safe start (when to ask for CHECKED; snapshot writer) | after #107 is refreshed for PR #124 and the new Pi |
| 106 | #99 fridge, section 7 | when fridge work starts, after the elevator handover |
| 109 | #101 decision list (booster scheme, e-stops, active-layout switch) | after Q-033, Q-044 and Q-056 |
| 112 | #103 remaining tag items (colour letters, label maker) | when labelling starts |
| 115 | #105 lift Q2 to Q9 and measurements | after Q-054, Q-033 and Q-044 |
| 116 | #106 photos, turnout model, outlet side, BD20 size | #106 is salvage-then-close; the wiring facts come from #147 |
| 122 | #121 Pi-offline feedback option A, B or C | with the #121 design, after Q-033 |
| 124 | #122 PCA9685 board choice (supply part is Q-012) | after Q-033 |

## 6. Full mapping

Item numbers follow the reviewers' list. Q-046 to Q-059 are new; other Q-ids are already open.

| # | Item | Question (short) | Maps to |
|---|---|---|---|
| 1 | PR #89 | Approve at `ed6d2e7` | merge queue |
| 2 | PR #89 | Stack A before stack B | R-01 |
| 3 | PR #89 | Replacement command station another EX-CSB1? | Q-047 |
| 4 | PR #90 | Approve at `0ad2166` | merge queue |
| 5 | PR #91 | Approve at `b1d6e47` | merge queue |
| 6 | PR #92 | Approve at `d9681d9` | merge queue |
| 7 | PR #93 | Approve at `d504aac` | merge queue |
| 8 | PR #93 | Keep `--cirkitt-preview` or developer mode | Q-034 |
| 9 | PR #94 | Test panel behind developer mode | Q-034 |
| 10 | PR #94 | Audit file and shape | R-03 |
| 11 | PR #94 | How "confirmed by the owner" is recorded | R-04 |
| 12 | PR #95 | Approve at `c8a158f` | merge queue |
| 13 | PR #96 | Rework or close and salvage | R-02 |
| 14 | PR #96 | Which Pi model replaces the Pi 5 | Q-047 |
| 15 | PR #97 | Which PCB first, THT or SMD, where KiCad runs | R-28 |
| 16 | PR #98 | Turnout chain as one option behind D-204 | R-05 |
| 17 | PR #98 | 5 V and Mega supplies decided or proposals | R-06 |
| 18 | PR #98 | RFID reader on D17 or D19 | R-07 |
| 19 | PR #120 | Record 0.77 W at an assumed 40 C | R-08 |
| 20 | PR #120 | Mega's own supply input (VIN or 5V pin) | Q-011 |
| 21 | `feature/bos-1` | Card tap for orders; where the UID list lives | R-09 |
| 22 | `feature/bos-1` | ESP32-S3 controllers within D-203; point-to-point or bus | R-10 |
| 23 | `feature/bos-1` | D-001 and the elevator motor | Q-053 |
| 24 | `feature/bos-1` | Elevator link over USB instead of GPIO | Q-053 |
| 25 | `feature/bos-1` | Keep or drop the ESP32 turnout node board | Q-033 |
| 26 | `feature/bos-1` | Control panel: one 15 V supply or one per job | Q-012 |
| 27 | `feature/bos-1` | Hold the train until the elevator reports BOTTOM | R-11 |
| 28 | `feature/bos1-rfid-housing` | Delete once `feature/bos-1` is the working branch | Q-059 |
| 29 | `feature/rfid-reader-jmri` | Delete the branch | Q-059 |
| 30 | PR #74 | Approve at `25c37aa` | merge queue |
| 31 | PR #74 | Enable the service on the new Pi | R-12 |
| 32 | PR #74 | Merge before the #109 stack | R-01 |
| 33 | PR #109 | Approve at the rebased head | merge queue |
| 34 | PR #109 | One `kitt_mega` 2 release or block lights as 3 | R-13 |
| 35 | PR #109 | Which firmware on the surviving Mega | Q-048 |
| 36 | PR #117 | Approve at `65f6782` | merge queue |
| 37 | PR #117 | Confirm the hut-0 pin map (U-03) | R-14 |
| 38 | PR #117 | Supply wording waits for the protection study | R-06 |
| 39 | PR #118 | LED diameter; self-flashing red LED model | R-15 |
| 40 | PR #118 | Print now or later | R-15 |
| 41 | PR #139 | Same `kitt_mega` 2 or `kitt_mega` 3 | R-13 |
| 42 | PR #139 | PCA9685 breakout, resistors, LED model, Mega supply voltage | R-15 (supply voltage: Q-012) |
| 43 | PR #139 | Approve at the rebased head | merge queue |
| 44 | PR #143 | Turn on the 2 s watchdog after `wdt_bench` | Q-014 |
| 45 | PR #143 | Run the bench test on a PC now | Q-014 |
| 46 | PR #143 | Where the Mega firmware backup is | R-16 |
| 47 | PR #146 | Approve at `cbc6471` | merge queue |
| 48 | PR #146 | Which `kitt_mega` build replaces `mega_pin_test`, and when | Q-048 |
| 49 | PR #148 | Approve at `e23cec3` | merge queue |
| 50 | PR #148 | Every new BD20 bench tested before install | R-17 |
| 51 | `feature/kitt-mega-pca-bar` | Delete (in #109) | Q-059 |
| 52 | `wip/power-lamp` | Delete | Q-059 |
| 53 | `backup/local-main-lamp-2026-12-12` | Delete (on `main` as 699b045) | Q-059 |
| 54 | `feature/test-track-sensor-design` | Vacuum mains or battery powered | Q-046 |
| 55 | `feature/test-track-sensor-design` | Four track boxes or six | R-28 |
| 56 | `feature/test-track-sensor-design` | RFID 125 kHz or PN532 13.56 MHz | R-28 |
| 57 | `feature/test-track-sensor-design` | IR sensor set; position switch per turnout | R-28 |
| 58 | `feature/test-track-sensor-design` | Which siding loads and which unloads | R-28 |
| 59 | `feature/test-track-sensor-design` | Box link RS-485 or CAN | Q-044 |
| 60 | `feature/test-track-sensor-design` | Box power and fusing wait for the study | R-06 |
| 61 | `feature/test-track-sensor-design` | Frog power; rail code 100 or 83 | R-28 |
| 62 | PR #104 | Confirm U-02/M-08 own supplies | Q-012 |
| 63 | PR #108 | EPICAC driver; hold pins on today's Mega | R-18 |
| 64 | PR #114 | Which peripherals survived; NVMe recovery | D-215 (H6), H1 |
| 65 | PR #119 | Maestro excluded or allowed | Q-043 |
| 66 | PR #128 | CAN replaces RS-485 or runs beside it | Q-044 |
| 67 | PR #132 | Confirm U-03 by approving #132 | R-14 |
| 68 | PR #132 | RS-485 or CAN for hut and lift bus | Q-044 |
| 69 | PR #132 | Maestro excluded or allowed | Q-043 |
| 70 | PR #132 | Lift track-power relays stay in the inventory | Q-054 |
| 71 | PR #133 | Approve at the rebased head | merge queue |
| 72 | PR #123 | Maestro excluded or allowed | Q-043 |
| 73 | PR #123 | RS-485 or CAN (MAX485 or CAN transceiver) | Q-044 |
| 74 | PR #100 | Confirm Wiring tab removal; core vote | Q-058 |
| 75 | PR #100 | Systems and Areas lists right | R-19 |
| 76 | PR #127 | Confirm Wiring tab removal; core vote | Q-058 |
| 77 | PR #127 | Systems and Areas lists; add three systems | R-19 |
| 78 | PR #138 | Severities and levels | R-28 |
| 79 | PR #138 | Who may acknowledge | R-28 |
| 80 | PR #138 | Notifications | R-28 |
| 81 | PR #138 | Log retention; tab position | R-28 |
| 82 | PR #130 | CLAUDE.md change for throttle intents (SAFETY) | Q-051 |
| 83 | PR #130 | Default control mode, Click or Hover | Q-051 |
| 84 | PR #130 | Panel lost: stop sequence or speed 0 then Finish | Q-051 |
| 85 | PR #130 | One live panel first | Q-051 |
| 86 | PR #130 | Mode change or timeout during a drive | Q-051 |
| 87 | PR #130 | Retest 6313 before Start drive offers it | R-20 |
| 88 | PR #134 | Widening "any roster loco, step 60" (U-09); 6313 cap | Q-049 |
| 89 | PR #134 | Lap length, early end, attention timer, hand-started | Q-049 |
| 90 | PR #134 | Retest 6313 before any run | R-20 |
| 91 | PR #134 | Which Mega and firmware drive the lamp; reflash | Q-048 |
| 92 | PR #135 | What counts as live | R-21 |
| 93 | PR #135 | No light acknowledged: refuse ON or warn | Q-052 |
| 94 | PR #135 | Approve the T/E/K write path and a later reflash | Q-052 |
| 95 | PR #135 | Which Mega hosts the light after the EPICAC split | R-22 |
| 96 | PR #137 | Timing-only separation as a D-001 exception (SAFETY) | Q-050 |
| 97 | PR #137 | Cap 2 locos, pinned to 6313 and 645 | Q-050 |
| 98 | PR #141 | If the Pi stops: option A, B or C | Q-050 |
| 99 | PR #141 | Mechanism, placement, calibration, run-length cap | Q-050 |
| 100 | PR #141 | T3/T4 setting or refuse until B5/B6 are fixed | Q-050 |
| 101 | PR #102 | Third EPICAC row: hut bus or other | Q-044 |
| 102 | PR #107 | CHECKED after an unclean end only, or every time | R-28 |
| 103 | PR #107 | KITT LINK as the snapshot writer | R-28 |
| 104 | PR #107 | "Only roster locos on the track" in checklists | R-23 |
| 105 | PR #107 | 645 CV122, turn off "Remember Current Speed" | R-24 |
| 106 | PR #99 | Fridge questions, section 7 | R-28 |
| 107 | PR #99 | Fridge may have its own controller | R-25 |
| 108 | PR #101 | Full-layout length 170 ft or 100 ft | Q-056 |
| 109 | PR #101 | 13-row decision list | R-28 |
| 110 | PR #103 | Replacements keep PI-01 and CSB-01 | Q-057 |
| 111 | PR #103 | Prefix for CAN nodes and non-Mega boards | Q-057 |
| 112 | PR #103 | Colour letters, unattached lights, job codes, label maker | R-28 |
| 113 | PR #105 | Lift controller: Mega on hut bus or a CAN node | Q-033, Q-044 |
| 114 | PR #105 | Lift relay that restores lift-rail power (SAFETY) | Q-054 |
| 115 | PR #105 | Lift Q2 to Q9 and measurements | R-28 |
| 116 | PR #106 | Photos, turnout model, outlet side, BD20 size | R-28 |
| 117 | PR #106 | Six Mega huts or `BD-FLOW`'s nodes | Q-033 |
| 118 | PR #121 | Default turnout controller type | Q-033 |
| 119 | PR #121 | Turnout commands as DCC on the rails; D-207 wording | Q-042 |
| 120 | PR #121 | How ROUTE(101) changes before a hut acts on points | R-26 |
| 121 | PR #121 | RS-485 or CAN for the hut and node link | Q-044 |
| 122 | PR #121 | Pi-offline feedback option A, B or C | R-28 |
| 123 | PR #122 | Hut per block or node per turnout | Q-033 |
| 124 | PR #122 | PCA9685 board; per-hut supply scheme | R-28 (supply: Q-012) |
| 125 | PR #122 | Full-layout length 170 ft or 100 ft | Q-056 |
| 126 | PR #129 | Approve the CROR design | Q-055 |
| 127 | PR #129 | CROR chart still available | Q-055 |
| 128 | PR #129 | Retire the old heads at 0x40/0x41 | Q-055 |
| 129 | PR #147 | Test-oval turnout type; where the IR foul check runs | Q-033 |
| 130 | PR #147 | MCP23017 frog relays in D-203's scope | Q-023 |
| 131 | PR #147 | Mega as CAN gateway or EPICAC only | R-27 |
| 132 | PR #147 | Full-layout length 100 ft or 170 ft | Q-056 |
| 133 | PR #147 | Has a GFCI outlet been installed | Q-046 |
| 134 | `feature/control-enclosure` | Approve power option 4 | Q-012 |
| 135 | `feature/control-enclosure` | POWER.md section 6 points | Q-011, Q-012 |
| 136 | `feature/control-enclosure` | Which replacement Pi and CSB1 (dimensions) | Q-047 |
| 137 | `feature/turnout-signal` | Which printed look (B or C) the F/M/S signals use | Q-055 |
