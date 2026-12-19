# W-cirkitt-stack-b: fix #96 for PCA9685 0x43, refresh #97 and #98, then rebase #120

- Task id: `W-cirkitt-stack-b`
- Title: Rework PR #96's temperature bar to the PCA9685 at 0x43 (Q-035); refresh PRs #97 and #98 against D-203, D-204 and D-218; then bring PR #120 up on the reworked stack
- State: not started. All four PRs are Mom-era work (2026-12-12) that need changes; stack B (#96, #98, #120) also conflicts with stack A's #89. Nothing pushed by this task yet.
- Proposed assignee: `flowylinds` (the Cirkitt contributor), **pending the owner's answer to Q-032** (may the contributor review, rebase and merge the Mom-era Cirkitt PRs). Until the owner answers, this packet is not assigned and the PR branches are not modified.
- Items covered: PR #96 (`feature/cirkitt-temp-bar`, head `2f7a853`, base `main`), #98 (`feature/cirkitt-lamp-rfid`, `6b4967b`, base `feature/cirkitt-temp-bar`), #120 (`feature/cirkitt-regulator-check`, `ee54e2a`, base `feature/cirkitt-lamp-rfid`), #97 (`docs/cirkitt-kicad-netlist`, `dfef7ad`, base `main`, docs only). Heads checked against `origin` on 2026-12-19 with `main` at `247f7bf`.
- Contributor's own plan: `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` on `main`, backlog 6 ("Rebase stack B (96, 98, 120) after the temperature bar is reconciled with `docs/pi-temp-bar.md` (PCA9685 0x43) and turnout notes are marked planned") and backlog 11 (KiCad export, after PR 97 and stack A). Its suggested order: 95, 89 to 94, then 96/98/120, then 97. This packet keeps that order for stack B and lets #97 go at any time.
- Depends on: `W-cirkitt-stack-a` landing #89 before stack B is merged with `main` (they conflict).
- Last checkpoint: 2026-12-19 (Ron)

## 1. Goal and done means

Goal: make stack B match what `main` and the recorded decisions say, keep the parts that are sound
(the Mega and BD20 placement, the `of` field, the lamp and RFID data, the regulator and back-feed
check), and get it mergeable on top of stack A.

Done means:

1. **#97 (docs only)**: section 4.4.1 of `docs/cirkitt-designer.md` no longer offers a Mega breakout
   with the temperature bar on it as the first board. The bar is on a PCA9685 at 0x43 on the enclosure
   status face (`docs/pi-temp-bar.md:80-82`), and D-203 moves the original Mega to EPICAC
   eventually, so which board comes first is left to the owner, without a recommended answer. The
   `ohms` field is cited as merged once #89 is on `main` (else as "PR #89"). `origin/main` merged into
   the branch; CI green.
2. **#96**: the temperature bar follows `docs/pi-temp-bar.md:80-112` on `main`: PCA9685 at I2C 0x43 on
   the Mega's D20/D21, OE on Mega D5 with a pull-up to off, LEDs 1 to 10 on channels 0 to 9 (10 and 11
   spare), sourcing (channel -> 470 ohm to 1 kohm, value not chosen -> LED -> GND), status planned or
   placeholder. The direct D2-D11 links, the `>= 220 ohm` label and the R1-R10 220 ohm values are gone.
   Kept: the Mega placement (U1, D24 pulled up), the BD20 LOGIC -> D24 and GND wires, the `of` field,
   the scene layout. The header note of `test-track.toml` (lines 8-12 on the branch) says the same.
   No second PCA9685 part file: #123 adds `hardware/parts/nxp-pca9685.toml`; if #123 has not merged,
   draw the driver as a placeholder device without pin-level PCA9685 wires, and say so in the PR.
   `inventory.toml` changes stay limited to the Mega item's `place`; the bar's inventory items belong
   to #132.
3. **#98**: lamp (D33/D32/D31 -> 220 ohm -> LED -> GND) and the RFID placeholder (TX -> D17) kept. The
   owner-attributed notes become proposals with their source:
   - turnouts (`kitt-system.toml:202-215` on the branch): the chain "CSB1 DCC accessory -> hut Mega
     -> IR foul check -> PCA9685 -> servo" is recorded as one option behind the D-204 interface,
     default type not chosen (Q-033), Mom-era source M-02; "No Mini Maestro (owner ...)" is replaced by
     "the Maestro is allowed as a controller type under D-204 (D-218)"; "its hut Mega is the one Mega" holds only while
     D-203(1) applies; no bus is recorded for huts or nodes (Q-044). Keep "fouled or unknown = refuse"
     and "the Pi never moves servos".
   - supplies (`kitt-system.toml:41`, `:66-90`): `psu_acc` 5 V driver and servo supply, `psu_mega` and
     the mains-bar note are proposals (M-08, U-02, unproven), pending the protection study (Q-011,
     Q-012). No "owner 2026-12-12" or "owner go-ahead" attribution remains for them.
   - the reworked #96 branch merged in.
4. **#120**: the reworked #98 branch merged in; `regulator_w = 0.77` either labelled so that the check
   output names the 40 C ambient assumption and the file no longer calls it "a lower bound", or left
   unrecorded (owner question, section 9); the PR description corrected (commit `24f6e8f` does record
   `regulator_w`); the `RealFileTests` expectation for `psu_mega` still matches #98.
5. **After #89 has merged**: `origin/main` merged into #96, then #96 into #98, then #98 into #120. The
   conflict in `cirkitt_model.py` keeps all four new `Place` fields (`ohms`, `vf`, `if_a` from #89;
   `of` from #96) and `cirkitt_edit.PLACE_FIELDS` keeps all new names. Stack A's real-file tests read
   `test-track.toml`, which #96 rewrites: run the whole suite after each merge, and again after each
   later stack A merge.
6. Full suite passes locally and CI is green on each new head; each PR description rewritten
   (section 10); Ron's review done; `link_system.py` in #120 also reviewed by a KITT LINK reviewer
   (Ron arranges); each waiting only for the owner's approval at its new head. Ron merges #96, then
   #98, then #120, retargeting each to `main` after the one below; #97 whenever it is approved.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15`: "The EX-CSB1 is the only authority for track power and motion. Pi services
  authorize actions and never actuate motors or servos directly." (D-001; D-207 keeps it for CAN
  turnout nodes; Q-042 open with this as the recorded default.)
- `CLAUDE.md:20-22`: "Turnout IR foul check: any code that throws a turnout, or routes a train through
  one, must refuse unless that turnout's IR check reports clear. Unknown counts as fouled." The #98
  turnout note must keep this.
- `CLAUDE.md:39-44`: one owner per serial port; opening a port can reset the board (D-002). Nothing in
  this task opens a port.
- `CLAUDE.md:48-51`: stdlib only; tests before every PR; "Tests must never open real hardware" (D-003).
- `CLAUDE.md:57-60`: `services/data/` never in git; made-up names in tests (D-005).
- `CLAUDE.md:72-74`: an approval counts only from the person's own login or dashboard row. Mom-era
  "owner" notes in the files are not proof by themselves.
- `CLAUDE.md:78-83`: a merge needs the owner's approval at the current head; a new push needs a new
  approval. A hardware action (wiring included) needs a yes from the owner or the person at the
  hardware in your session.
- `CLAUDE.md:84-86`: no power to the layout, the test oval or any replacement command station until
  the owner records the fix; the conditions are D-215 (H6 passed and recorded, Q-011 decided). The ban
  is in force.
- `CLAUDE.md:90-92`: branch rule; "Never push to `main` or to another task's branch."

From `test-track.toml:5-6` on `main` and the branches: "DRAFT. Every wire here is a PLACEHOLDER ...
Do not wire anything from this file." Keep that header. A person may still read the file at the
bench, so do not record a value as known unless `main` or a cited source says so (the review's safety
note on #96: direct-pin 220 ohm wiring "could mislead a person wiring the bench").

## 3. Files and line ranges to read, in order

All paths at `main` `247f7bf` unless a branch is named. Ranges checked with `git show` on 2026-12-19.

1. `review/phase1-2026-12-19.md` (coordination branch) lines 122-189: the verified records (#96
   122-138, #97 140-154, #98 156-172, #120 174-189). What to change is in each record's
   "Recommendation" and "Decisions it conflicts with or must follow".
2. `review/phase1-integration-plan.md` (coordination) lines 24-29 and 51: order and the changes.
3. `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` lines 38-53 (backlog 6, 8, 11) and 59-78 (open
   questions, known defects): the contributor's plan; Q3 = Q-033, Q5 = Q-035.
4. `docs/cirkitt/CIRKITT_REPOSITORY_AUDIT.md` lines 80-106 (3.2 turnout control: "do not record any of
   the options as decided") and 185-201 (5, the stacks and their conflict).
5. `docs/cirkitt/CIRKITT_SCOPE.md` lines 63-73 (6, the turnout abstraction): where the #98 turnout
   note should point.
6. `docs/pi-temp-bar.md` lines 80-112: the bar's design on `main` (address, OE, channels, resistors,
   sourcing, ribbon pinout).
7. `firmware/arduino/kitt_mega/README.md` lines 31-35: RFID pin 17 or 19, still open.
8. `services/pi_services/cirkitt_model.py` lines 77-88 (`Place` on `main`); the same class on
   `origin/feature/cirkitt-circuit` lines 78-91 and on `origin/feature/cirkitt-temp-bar` lines 78-89;
   `services/pi_services/cirkitt_edit.py` line 40 (`PLACE_FIELDS`): the conflict to resolve.
9. #96: `git diff origin/main...origin/feature/cirkitt-temp-bar -- . ':!*.svg'` (about 25 KB). Focus on
   `hardware/wiring/kitt-system.toml:328-334` and `:592-599` on the branch (bar device and link) and
   `test-track.toml:8-12` plus each place and wire with `of = "temp_bar"` (from line 55).
10. #98: `git diff origin/feature/cirkitt-temp-bar origin/feature/cirkitt-lamp-rfid -- . ':!*.svg'`
    (about 15 KB). Focus on `kitt-system.toml:38-42`, `:66-90` (`psu_acc`, `psu_mega`) and `:201-215`
    (turnouts) on the branch.
11. #120: `git diff origin/feature/cirkitt-lamp-rfid origin/feature/cirkitt-regulator-check` (about
    20 KB). Focus on `kitt-system.toml:148-153` and `:459` on the branch, `cirkitt_checks.py`
    `check_regulator`, and `RealFileTests` in `tests/unit/test_cirkitt_checks.py`.
12. #97: `git diff origin/main...origin/docs/cirkitt-kicad-netlist` (about 4 KB, all of it).
13. Only if you model the PCA9685 at pin level: the header of `hardware/parts/nxp-pca9685.toml` on
    `origin/feature/hardware-reference-2` (PR #123).

Skip: the `.svg` files (regenerate them the way the PR's commits did; never hand-edit), the rest of
`test-track.toml` outside conflicts and the bar, `cirkitt_scene.py` beyond conflict hunks, the research
sections of `docs/cirkitt-designer.md`, `history/` on the coordination branch, other review records.

## 4. Decisions that constrain it

- D-001, D-002, D-003, D-005 (`CLAUDE.md` standing rules); D-202 and D-215 (power ban).
- Q-035 (answered by Ron): temperature bar on PCA9685 0x43 on the Mega's I2C; basis
  `docs/pi-temp-bar.md:84-88`, merged in PR #131.
- D-007 and D-203: one Mega runs everything for now; separate microcontrollers approved; the original
  Mega goes to EPICAC central command eventually. Do not record a second Mega as fitted.
- D-204: the turnout interface supports any controller type; default not chosen (Q-033 partly
  answered). Cirkitt backlog 8 (turnout driver abstraction) is unblocked by it but is not this task.
- D-207 (CAN turnout nodes approved; D-001 unchanged), Q-042 (needs-owner; recorded default: the CSB1
  stays the only authority).
- M-02 (Mom-era turnout chain), M-03 (Maestro "eradicated", superseded by D-218), M-04 (RS-485 huts), M-08 and U-02 (own
  supplies, unproven), U-03 (hut-0 pin map: bar on 0x43, servo board 0x42 reserved; merged on `main`
  as `docs/pi-temp-bar.md:80-88`).
- D-218 (Q-043 answered: the Maestro is allowed again as a turnout controller type under D-204;
  supersedes M-03), Q-044 (CAN alongside or instead of RS-485,
  needs-owner), Q-011 (protection study, on hold), Q-012 (certified plug-in power, needs-owner).
- D-210 (PCA9685 tag prefixes `PWM-L-` for light boards, `PWM-S-` for servo boards): use these if a
  tag is written; do not invent tag numbers.
- D-206 (Pi 5 and EX-CSB1 destroyed; Pi-to-Mega USB was connected at the time), Q-041 (current path
  not established): do not describe the Mega's USB link as part of the fault path.
- D-213 and D-214 (BD20 on the red feeder, one per block; double gaps): the test-track rewire belongs
  to the track and wiring docs work; #96 must not add anything that contradicts them.
- Merge approvals given to Mom (`cirkitt-designer-merge-93-98`, 2026-12-12) are superseded:
  `decisions.md`, "Merge approvals given to Mom".

## 5. Overlaps

| What | Files or behaviour | Owner | How to reach |
|---|---|---|---|
| `W-cirkitt-stack-a` (#89 to #94) | #89 conflicts with #96 in `cirkitt_model.py` and `cirkitt_edit.py`; stack A real-file tests read `test-track.toml` | proposed `flowylinds` (pending Q-032) | `family/W-cirkitt-stack-a.md`; dashboard card |
| PR #132 (single inventory PR), #85, #104, #110, #119, #128 | `inventory.toml` (the bar's `pi_temp_*` items at 0x43, hut-0 map); #85 is the old D2-D13 bar | inventory packet's assignee (Phase 1 plan section 4, Inventory row) | dashboard card, or a `for-ron` comment on #132 |
| PR #113, #123 (hardware reference) | `hardware/parts/nxp-pca9685.toml`, Mega own-supply facts that #120 relies on | inventory packet | `for-ron` comment on #123 |
| PR #109 and `feature/kitt-mega-pca-bar` | firmware for the bar on the PCA9685 (`kitt_mega` 2) | Mega lights and firmware work (Phase 1 plan section 2) | `for-ron` comment on #109 |
| PR #121 (turnouts by DCC accessory command) | the same turnout chain as #98's note; held for the owner (Q-033, Q-044) | held for the owner | `for-ron` comment on #121 |
| PR #127 (BMS System tab) | shares `link_system.py` with #120 | KITT LINK packet | `for-ron` comment on #127 |
| PR #92 | shares `docs/cirkitt-designer.md` with #97 and #120 (merge-tree clean at review) | `W-cirkitt-stack-a` | as above |
| Track and wiring docs (#99, #101, #103, #118, #147) | D-213, D-214, D-210 in the wiring files | that packet's assignee | dashboard card |
| `R-protection-study` (Q-011) | supply and USB isolation design that `psu_mega`, `psu_acc` and #120's `into` facts describe | Ron | `family/R-protection-study.md`; a dashboard request |
| Contributor backlog 8 and 11 (`T-cirkitt`) | turnout driver abstraction; KiCad export after #97 | `flowylinds` | the contributor's own status file |

## 6. Branch

The work changes PRs #96, #97, #98 and #120, which this task owns.

- While Q-032 is unanswered, push the work to staging branches (no PRs from them):
  `member/flowylinds/cirkitt-kicad-refresh` (from `origin/docs/cirkitt-kicad-netlist`),
  `member/flowylinds/cirkitt-temp-bar-0x43` (from `origin/feature/cirkitt-temp-bar`),
  `member/flowylinds/cirkitt-lamp-rfid-refresh` (from `origin/feature/cirkitt-lamp-rfid`, with the
  #96 staging branch merged in), `member/flowylinds/cirkitt-regulator-rebase` (from
  `origin/feature/cirkitt-regulator-check`, with the #98 staging branch merged in).
- Once the owner allows the contributor to change the Mom-era branches (Q-032), fast-forward each PR
  branch to its staging branch, so each PR keeps its history, review thread and stacked base. If the
  owner prefers new PRs, open them from the staging branches, each saying which PR it replaces, and
  Ron closes the old ones with the owner's yes.
- Bring branches up to date by merging (`git merge origin/main`, then each base into the branch
  above), as the stacks were built. Never force-push.
- Never push to `main`, to stack A's branches, to any other PR's branch, or to the `coordination`
  branch except your own family file (FAMILY.md step 7).

## 7. Model, effort, token estimate

- Model: Claude Opus 5.5. Effort: high (wiring data a person may read at the bench, and a conflict
  in a frozen dataclass that other modules build positionally). Ultracode: off (sequential edits on
  one stack).
- Token estimate: about 180 KB to read (start-up files about 64 KB: `CLAUDE.md`, `FAMILY.md`, this
  packet, `decisions.md`, `questions.md`, `people.md`; review records about 20 KB; status, audit,
  scope and `pi-temp-bar.md` ranges about 20 KB; the four diffs without SVGs about 64 KB; model, edit
  and part-file ranges about 8 KB) / 3.5 = about 51k tokens, plus about 20k output (TOML and doc edits,
  conflict resolution, tests, four PR descriptions, reports). Budget about 120k with re-reads during
  the conflict resolution and repeated test runs.

## 8. Checkpoint, resume and hardware rules

- Checkpoints: `FAMILY.md` step 7. Checkpoint at least after each PR's staging branch is pushed, after
  the merge with `main`, after tests pass, and before asking the owner anything. Edit only this file on
  the `coordination` branch.
- Resume: `FAMILY.md` step 8.
- Usage reserve: `FAMILY.md` step 2. The contributor's status file (line 103) keeps 20 % of the weekly
  and 7 % of the 5-hour allowance; `people.md` has no reserve recorded for `flowylinds` yet. Ask your
  user which applies and record it on the card.
- Hardware: none in this task. This is data and documentation only. Do not wire, buy, flash, open a
  port or power anything because a file says so. Nothing in these PRs is checked on real hardware, and
  the power ban (D-215) is in force.
- On Windows the Cirkitt tests need the POSIX stubs described in the status file (lines 100-102);
  Linux CI is the reference.

## 9. Questions likely to come up

| Question | Answer | Basis |
|---|---|---|
| May I push to the PR branches or merge? | Not until the owner answers Q-032; use the staging branches. Merging is Ron's, after the owner's approval at each head. | Q-032 (partly answered); `CLAUDE.md:78-79` |
| Rework #96 in place, or close it and salvage the Mega and BD20 placement into a new PR? | Rework in place (Ron's plan, section 4). If the conflict makes that impractical, say so on the card and Ron decides. | `review/phase1-integration-plan.md:51` |
| Which resistor value for the bar? | Not chosen: 470 ohm to 1 kohm per `main`; record the range and mark the value unknown. | `docs/pi-temp-bar.md:100-104` |
| The PCA9685 breakout's OE pull-down? | Not recorded; it waits for the breakout model (an owner question in that doc). Keep it a placeholder. | `docs/pi-temp-bar.md:98-99, 111` |
| Is the Maestro allowed or excluded? | Allowed again as one controller type under D-204 (owner, D-218, which supersedes M-03). It is not the default; the default type is still open (Q-033). | D-218, D-204 |
| Which controller type drives the turnouts? | Any type behind one interface (D-204); default not chosen, **Q-033** still open on that point. | D-204, Q-033 |
| RS-485 or CAN for huts and turnout nodes? | Owner question **Q-044** (needs-owner). Record no bus. | Q-044; M-04, D-207 |
| May a hut, node or the Pi command a turnout on its own? | No: the CSB1 stays the only authority (recorded default); a change is a separate safety decision, **Q-042** (needs-owner). | D-001, D-207, Q-042 |
| Are the 5 V driver and servo supply and the Mega's own adapter decided? | No. M-08 and U-02 are unproven; Q-011 is on hold for the protection study and Q-012 needs the owner. Record them as proposals. | `decisions.md` M-08, U-02; Q-011, Q-012 |
| Which input will the Mega's own supply use (VIN/barrel or 5V pin)? | Not decided; it follows the protection study. Owner question, no Q-id yet: raise it as a dashboard request and Ron assigns the id. | `review/phase1-2026-12-19.md:188` |
| Record `regulator_w = 0.77` (derived at an assumed 40 C ambient)? | Not decided. Owner question, no Q-id yet. Meanwhile do not present it as a rating: the check output names the assumption, or the value stays unrecorded. | `review/phase1-2026-12-19.md:177, 183, 187` |
| RFID reader on D17 or D19? | Not decided. Keep D17 as the wiring file and sketch have it, with the open note. Owner question, no Q-id yet. | `firmware/arduino/kitt_mega/README.md:31-35` |
| Is it still one Mega? | Yes, for now (D-203(1)); the note "the hut Mega is the one Mega" holds only while that applies. | D-203 |
| Which Pi replaces the Pi 5 (the bar's thresholds)? | Not recorded (H3). Leave thresholds as they are on `main`. | D-206; `family/H3-replace-csb1-pi.md` |
| Tag for the bar's PCA9685? | `PWM-L-` if a tag is written (D-210); no number until the tag standard (#103) gives one. | D-210 |
| Should #96 move the BD20 sense wire to the red feeder? | Not in this task; do not add anything that contradicts D-213 or D-214. | D-213, D-214 |

## 10. Report-back

Each PR description (`FAMILY.md` step 9): what changed and what was kept; what you tested and how
(suite run, platform, any stubs, CI run id); that nothing was checked on real hardware; decisions
relied on (Q-035, D-203, D-204, D-207, D-210, D-001, D-218, M-02, M-08, U-02, U-03); open questions
(Q-033, Q-042, Q-044, Q-011, Q-012, and the owner questions without a Q-id from section 9). For
#120, ask Ron in a `for-ron` comment for the KITT LINK review of `link_system.py`.

Dashboard card `members/<uid>/tasks/W-cirkitt-stack-b`: status, pct, branch (the staging branch in
progress), pr (the PR in progress), checkpoint_at, next, model, effort, tokens_used, tokens_left,
reserve_5h, reserve_week.
