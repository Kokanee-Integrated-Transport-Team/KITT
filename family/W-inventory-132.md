# W-inventory-132: make #132 the single inventory PR, then #133, #108, #114, #113, #123

- Task id: `W-inventory-132`
- Title: Inventory and hardware reference: bring #132 up to date as the one inventory vehicle, then the dependent PRs
- State: open, not started
- Proposed assignee: up for grabs
- Items covered: PR #132, PR #133, PR #108, PR #114, PR #113, PR #123. Closing #85, #104, #110, #119 and #128 as contained in #132 is Ron's batch (plan section 3, owner's yes), not this task.
- Last checkpoint: 2026-12-19 19:59 UTC (Joe, round 1; section 11)

Sources: `review/phase1-integration-plan.md` sections 2, 3 and 4; `review/phase1-2026-12-19.md`,
section "Inventory and hardware reference" (lines 405 to 580). All SHAs and line numbers below were
checked on `main` at `247f7bf` on 2026-12-19.

## 1. Goal and done means

Goal: one owner approval on an updated #132 replaces the Mom-era inventory chain, and the inventory
and hardware reference tell the truth after the 2026-12-15 fault and the 2026-12-19 decisions. Data,
docs and checker code only.

Order of work: #132 first. #133 after #132's final head. #108 and #114 after #132 is on `main`.
#113 and #123 can run in parallel with the inventory PRs (different files).

Done means, per PR:

- **#132** (branch `feature/inventory-hut0-map`, head `3a8f4ac`, base `feature/inventory-huts-next`):
  1. Retargeted to `main` (`gh pr edit 132 --base main`). It merges cleanly; no rebase needed.
  2. Destroyed hardware (D-206): a way to record it, so `pi` and `csb1` leave the capacity, stage,
     procurement and shopping counts, and `--shopping` lists their replacements as "confirm first".
     Recommended form: fields `retired` (date) and `retired_reason` with one filter
     `Inventory.active()`, as drafted in PR #103 (`docs/equipment-tags.md:155-157` at `9d6242a`), so
     the two schemes converge. Then: `pi` (`inventory.toml:49`) retired 2026-12-15, reason "dead after
     the 120 V fault (D-206; red LED only, H3); NVMe under recovery (H1)"; `csb1` (`:59`) retired
     2026-12-15, reason "burn damage in the 120 V fault (D-206)". New planned items for the
     replacements (for example `pi_2`, `csb1_2`) with `confirm` questions on model and on Q-011/Q-012,
     and no `part_choice` until the owner confirms one (H3). Tests for the new fields.
  3. Other post-fault states: `psu_pi` (`:190`) and `psu_csb1` (`:204`) back from `confirmed` to
     `acquired`, with a note "condition after the fault unknown; check in H6 before reuse"; `psu_pi`
     notes the CanaKit unit, model not given (Q-041); `psu_csb1` notes that the CSB1's barrel jack was
     unplugged during the fault (D-206). `mega` (`:70`) to `tested`, 2026-12-16, evidence "PR #146 pin
     test: 67 of 68 pins pass, D13 fails only the pull-up check; runs `mega_pin_test`, not `kitt_mega`,
     until H4". `bd20_b1` (`:307`) notes "bench test passed 2026-12-16 (PR #148); it was wired to the
     rails during the fault; DCC test after power returns (H6)".
  4. Mom-era design choices relabelled as M- or U- records (table in section 4). The original wording
     stays after the label. Restrictions stay as they are.
  5. D-101 in `rs485_h0` (`:1366`, the "OPEN" note at `:1378-1379`) and `rs485_pi` (`:1169`): hut 0
     stays on USB for now; RS-485 later.
  6. D-203: `kitt_inventory.py:739` (the "against the current rule" option) and `enclosure_mega`
     (`:897`) and the comment at `:425-430` say: separate microcontrollers are approved; for now the one
     Mega runs everything; the original Mega goes to EPICAC central command and control eventually;
     the lift and hut designs follow `BD-FLOW`'s proposals.
  7. D-210: each PCA9685 item gets a note with its tag prefix until #103 adds a `tag` field:
     `PWM-L-` for `pca9685_led1` (`:129`, 0x40), `pca9685_led2` (`:151`, 0x41), `pi_temp_board`
     (`:1716`, 0x43); `PWM-S-` for `pca9685_servo_h0` (`:1321`), `pca9685_servo_h1` (`:540`),
     `pca9685_servo_h2` (`:575`).
  8. D-213: `det_b2` to `det_b6` (`:328`, `:345`, `:362`, `:379`, `:396`): the "which detector"
     question is answered (one NCE BD20 per block, on the red feeder). Keep the purchase and timing
     questions; buying needs the owner's yes.
  9. Safety notes: `lift_relays` (`:706-723`) gets "SAFETY: lift-section track-power switching under
     a lift microcontroller conflicts with D-001 (CSB1 sole authority for track power); it comes back
     as a separate safety change before any design or firmware (Q-042)". `pca9685_servo_h0` (`:1336`):
     "the owner's explicit go via Mom" becomes "the owner's explicit go".
  10. The PR body's pin count corrected (the checker reported 25 free of 70 at `3a8f4ac`, not 31;
      rerun after the changes) and a note that it supersedes #85, #104, #110, #119 and #128.
  11. `python3 -m services.pi_services.kitt_inventory` reports no problems; full suite passes; CI green.
- **#133** (branch `feature/inventory-block-lights`, head `7074bc9`, base `feature/inventory-hut0-map`):
  rebased onto #132's final head (it lacks `d10ee11`, `b391afb`, `4649c84`, `c38f09d`, `aa57b62`,
  `3a8f4ac`); the trial merge is clean. `block_lights_pca` (`:1494` at `7074bc9`) gets the `PWM-L-`
  note (D-210). `block_lights_1_b2_b6` (`:1789`) keeps its `on_hold` (still true: no BD20 fitted on
  B2 to B6) and notes that D-213 decided one BD20 per block. `block_light_b1_1` (`:1777`) labels
  `psu_mega` as Mom-reported (M-08). Pin counts rechecked (A0 to A5 are `dip_h0` on #132's head).
  After #132 merges, retarget to `main`. Checker clean, suite passes, CI green.
- **#108** (branch `feature/inventory-epicac`, head `77f76c5`, base `feature/inventory-procurement`):
  after #132 is on `main`, rebased onto `origin/main`, the one conflict block in `inventory.toml`
  resolved (its EPICAC items append next to the block status light item that #119/#132 changed),
  retargeted to `main`. The board question (`:811-815` comment and the `confirm` lines in
  `epicac_lights` `:817`, `epicac_max7219` `:837`, `epicac_pca9685` `:859`) rewritten to D-203: one
  Mega for now, the original Mega to EPICAC eventually; "Pi GPIO" and "dedicated board" no longer
  offered as open choices for now. The driver choice stays open; both options keep their reservations
  until the owner picks. `epicac_pca9685` gets the `PWM-L-` note. CI green.
- **#114** (branch `feature/inventory-peripherals`, head `c5d8abd`, base `feature/inventory-procurement`):
  after #132 is on `main`, rebased onto `origin/main` and retargeted. Its survey items
  (`inventory.toml:239-392` at `c5d8abd`) re-staged as pre-fault evidence: nothing that was on or
  behind the Pi or the CSB1 stays `confirmed`; `pi_fan` follows `pi`; `cable_usb_csb1` notes its far
  end is destroyed; `display` notes it was connected during the fault (Q-041, H6); `nvme` records
  both names (title BIWIN CE430T5D100-512G at `:318`, lspci "KingSpec NX series" at `:323`) as one
  drive, as #113 does, and points to H1. Re-confirmation on the new Pi is left for later (read only).
  CI green.
- **#113** (branch `feature/hardware-reference`, head `3af0419`): a post-fault note on the survey
  section (`docs/hardware-reference.md:13-30`) and on `hardware/parts/ex-csb1.toml:20`: this hardware
  was lost in the 2026-12-15 fault (D-206); the survey stays as pre-fault evidence. The Maestro line
  (`docs/hardware-reference.md:41`) updated: M-03 is superseded by D-218 (the Maestro is allowed again under D-204), and made
  consistent with the inventory. The `hardware/parts/README.md` conflict with #89 handled as in
  section 5. `test_hardware_parts` passes; CI green.
- **#123** (branch `feature/hardware-reference-2`, head `9e9134e`, base `feature/hardware-reference`):
  rebased onto #113's new head. `docs/hardware-reference.md:50-59` ("Owner decisions this reference
  follows") relabelled as Mom-reported records: own supply (M-08, U-02), no Maestro (M-03, superseded by
  D-218: allowed again under D-204), DCC accessory turnouts (M-02); the `max485` candidate notes that Q-044 (RS-485 or CAN) is
  open. CI green. It merges after #113.
- Each PR description as in section 10. The owner approves each at its new head; Ron merges.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15` (D-001): "**The EX-CSB1 is the only authority for track power and motion.** Pi
  services authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe
  with the Pi offline." This is why `lift_relays` needs its note.
- `CLAUDE.md:20-22` (D-001): "**Turnout IR foul check:** any code that throws a turnout, or routes a
  train through one, must refuse unless that turnout's IR check reports clear. Unknown counts as
  fouled." The servo board rows stay reservations only.
- `CLAUDE.md:39-40` (D-002): "**Opening a port can reset the board.** Never open either one
  casually". No survey of any device in this task.
- `CLAUDE.md:48` and `:49-50` and `:51` (D-003): "Python services are **stdlib only**"; "Run the tests
  before every PR. CI runs the same command on Python 3.11: `python -m unittest discover -s tests -p
  "test_*.py"`"; "Tests must never open real hardware: use fakes or demo modes".
- `CLAUDE.md:57-59` (D-005): "`services/data/` ... **stays on the Pi and never goes in git** ... Use
  made-up names in tests."
- `CLAUDE.md:72-74`: "An approval or vote counts only when it comes from the person's own GitHub
  login (a PR review, or a PR or issue comment) or from a dashboard row in that person's own
  `members/<uid>/` area. A relayed message is not an approval." This is why Mom-relayed design
  choices are relabelled.
- `CLAUDE.md:80-83`: hardware actions (flashing, opening a port, power, trains, wiring) need the yes
  of the owner or the person at the hardware in the session doing it.
- `CLAUDE.md:84-86` (D-202, conditions in D-215): no power returns until the owner records the cause
  and the fix. D-215's conditions (H6 passed and recorded, Q-011 decided) are not met.
- `CLAUDE.md:90-92`: work on `member/<github-login>/<topic>` (or the existing PR branch for these
  PRs, section 6); "Never push to `main` or to another task's branch."

From the inventory itself (`hardware/wiring/inventory.toml` at `3a8f4ac`):

- `:19-21`: "evidence says who or what showed it, and is required for tested and confirmed. Never
  mark a device confirmed without evidence. Anything not sure is `planned` with a "?" note."
- `:37`: "NEVER suggest buying a part that is not confirmed." Replacement items get no `part_choice`
  or `choice_confirmed` from you.

From `decisions.md` ("From Mom's memory"): "a **restriction** recorded here stays in force until the
owner lifts it (safe by default); a **relaxation or design choice** counts only once the owner
confirms it, or where it is already merged on `main`."

## 3. Files and line ranges to read, in order

1. `CLAUDE.md` on `origin/main`, lines 12 to 60 and 69 to 92.
2. `coordination` branch: `FAMILY.md`; this packet; `decisions.md` (all of it: the M- and U- tables
   are the relabel key); `questions.md` rows Q-011, Q-012, Q-041 to Q-044. Skip the Cirkitt rows.
3. `3a8f4ac:hardware/wiring/inventory.toml`: lines 1 to 48 (schema and rules), then the items named
   in section 1 at their line numbers (each about 10 to 20 lines). Use
   `git show 3a8f4ac:hardware/wiring/inventory.toml | grep -n -i 'owner.*2026-12-1\|owner approved\|via Mom\|Mom tracks\|memory:'`
   to list the 54 attribution lines for the relabel. Do not read the whole 1,874-line file.
4. `3a8f4ac:services/pi_services/kitt_inventory.py`: lines 32 to 45 (`STAGES`), 105 to 165 (`Item`,
   `procurement`, `Inventory`), 236 to 305 (`_item`, `parse`), 602 to 670 (capacity, stage counts),
   713 to 750 (`verdict`, `OPTIONS`), 794 to 835 (procurement, `shopping_text`).
5. `3a8f4ac:tests/unit/test_kitt_inventory.py`: lines 41 to 96 (`RealFileTests`), 97 to 131
   (`ParseTests`), 271 to 327 (`ProcurementTests`), 476 to 498 (`Hut0MapTests`).
6. `3a8f4ac:docs/inventory.md` (170 lines, all): the user doc for any new field.
7. `9d6242a:docs/equipment-tags.md` lines 136 to 160: the `retired` / `retired_reason` /
   `Inventory.active()` draft to align with.
8. For #133: `git diff 3a8f4ac...7074bc9` (about 21 KB).
9. For #108: `git diff a72a880 77f76c5` (about 5 KB), and `docs/epicac.md:8-9` on `main`.
10. For #114: `git diff a72a880 c5d8abd` (about 6 KB).
11. For #113 and #123: `9e9134e:docs/hardware-reference.md` lines 1 to 60;
    `3af0419:hardware/parts/ex-csb1.toml` lines 18 to 22 and 44 to 47; the conflict with #89:
    `git merge-tree --write-tree 3af0419 ed6d2e7` and the two versions of `hardware/parts/README.md`.
12. Review records (`coordination:review/phase1-2026-12-19.md` lines 405 to 580) only if a question
    is not answered here.

Skip: the part files in `hardware/parts/` beyond `ex-csb1.toml` (the #113 diff is about 119 KB and
was reviewed clean); `test_hardware_parts.py`; Cirkitt files; the lift and hut sections of
`inventory.toml` beyond the lines named (they stay planned); `docs/track-lift.md` (PR #105, held).

## 4. Decisions that constrain it

- D-206: cause of the fault; CSB1 burn damage; the CSB1's barrel jack was unplugged; connections
  rails to CSB1, CSB1 to Pi (USB), Pi to power bar, Pi to Mega (USB). D-215: power ban conditions.
- D-101: hut 0 stays on USB to the Pi for now; RS-485 later.
- D-203: one Mega for now; separate microcontrollers approved; original Mega to EPICAC eventually;
  proceed with `BD-FLOW`'s proposals.
- D-204: the turnout interface supports any controller type (D-218: the Maestro is allowed again, superseding M-03).
- D-207 and Q-042: CAN turnout nodes approved; D-001 unchanged.
- D-210: `PWM-L-` (lights) and `PWM-S-` (servos).
- D-213: one BD20 per block, on the red feeder. D-214: double gaps (no inventory row needs it).
- Q-035: temperature bar on 0x43, OE D5 (on `main`).
- Relabel key (inventory lines at `3a8f4ac`):

| Inventory text | Record | Label to add |
|---|---|---|
| header `:24-25`; `maestro` `:108-112` | M-03 | Mom-reported (M-03), superseded by D-218: the Maestro is allowed again as a controller type under D-204 |
| `mega` `:80`; `psu_mega` `:224-225`; `psu_acc` `:245`; `psu_lift` `:617`; `psu_huts` `:1043` | M-08, U-02 | Mom-reported, unproven (M-08, U-02); supplies depend on Q-011 and Q-012 |
| PCA9685 hold lifted `:143`, `:165`, `:1703`; servos on PCA9685 `:1630` | M-03, U-01 | Mom-reported (M-03, U-01) |
| "Hut map (owner approved 2026-12-12)" `:534`, `:569`, `:1295`, `:1313`, `:1334`, `:1377` | U-03 | Mom-reported, unproven (U-03); approving this PR at its head confirms it |
| turnouts by DCC accessory command, real position `:1292`, `:1648` | M-02 | Mom-reported (M-02) |
| "Yes, RS-485" `:1060` to `:1160` (six huts) | M-04 | Mom-reported (M-04); open: Q-044 (RS-485 or CAN) |
| six-hut NEXT stage `:337` onward, comment `:425-430` | M-06 | Mom-reported (M-06); D-203 |
| lift gets its own board `:604`, moved to the lift `:752`, `:769` | U-06 | Mom-reported (U-06); separate microcontrollers approved by D-203; design follows `BD-FLOW`'s proposals |
| `enclosure_mega` `:903-904` | M-07, U-07 | Mom-reported (M-07); superseded by D-203 |
| fridge orders `:1563` | none | Mom-reported, not in `decisions.md` |

Leave as they are: facts the owner saw ("owner by eye", `:276`, `:291`, `:302`; RFID not connected
`:1205`; B1 not wired `:315`), the temperature bar design (`:1709-1710`, on `main` in
`docs/pi-temp-bar.md`), and restrictions ("needs the owner's yes", the procurement rule).

## 5. Overlaps

| Item | Relation | Owner | How to reach |
|---|---|---|---|
| #85, #104, #110, #119, #128 | contained in #132 (ancestry checked); Ron closes them in one batch with the owner's yes. Keep `feature/inventory-procurement` until #108 and #114 are retargeted | Ron | dashboard |
| PR #103 (`claude/equipment-tags`, `9d6242a`) | tag standard: `tag` field and `retired` fields in the inventory; needs D-210 changes | `W-track-docs-refresh` (part B, up for grabs) | dashboard card of that task; `for-ron` on #103 |
| `G-equipment-tag-rules` | the open swap and retire rule for tags; your `retired` fields must not decide it | up for grabs | dashboard card of that task |
| `G-pca9685-research` | the PCA9685 OE pull-up notes on every board item | up for grabs | dashboard card of that task |
| PR #89 (Cirkitt stack A, `ed6d2e7`) | textual conflict with #113 and #123 in `hardware/parts/README.md`; #89 is in the merge-now list | `W-cirkitt-stack-a` (`flowylinds`, pending Q-032) | `for-ron` comment on #113, dashboard |
| PR #96, #98, #120 (Cirkitt stack B) | change `inventory.toml` (the Mega item's `place` only) and use the #113/#123 part files | `W-cirkitt-stack-b` (`flowylinds`, pending Q-032) | `for-ron` comment on #132 or #123, dashboard |
| `W-kitt-link-bms` (#127) | `link_bms` joins inventory items; retired items change what it shows | up for grabs | dashboard card of that task |
| `W-mega-firmware-chain` (#109, #139) | the sketch the checker reads (`sketch =` at `inventory.toml:44`); 0x43 OE D5 and 0x46 OE D4 must match | up for grabs | dashboard card of that task |
| Branch `feature/turnout-signal`, PR #106 | write lamp and wiring rows in the same file; their salvage leaves inventory rows out | `W-salvage-three` | dashboard |
| H3 (replace Pi and CSB1), H6 (check connected equipment), H1 (NVMe) | the replacement items and post-fault states point to them | owner supervises (D-212) | dashboard |
| PR #121, #105 (held) | hut DCC input and lift pins come from them | owner (plan section 5) | none needed |

The #89 conflict: if #89 is on `main` when you start #113, rebase #113 onto `origin/main` and keep
both texts in the README (the part list and #89's additions). If not, leave the conflict for
whichever merges second, say so in both PR descriptions, and post a `for-ron` comment on #113.

## 6. Branch

These PRs exist, so work on their branches:

- #132: `feature/inventory-hut0-map`. Add commits, normal push; retarget the base to `main`.
- #133: `feature/inventory-block-lights`. Rebase, then
  `git push --force-with-lease=feature/inventory-block-lights:7074bc9 origin HEAD:feature/inventory-block-lights`.
- #108: `feature/inventory-epicac`, lease `77f76c5`. #114: `feature/inventory-peripherals`, lease
  `c5d8abd`. Same form.
- #113: `feature/hardware-reference`. Add commits; rebase only for the #89 case (lease `3af0419`).
- #123: `feature/hardware-reference-2`, rebase onto #113's new head, lease `9e9134e`.

The lease pins the head recorded here; if it fails, stop and ask Ron. These are the only force pushes
this packet allows. If your user does not want a force push on a PR branch, push to
`member/<your-github-login>/<topic>`, open a new PR against `main` that says "Replaces #<n>", and
post a `for-ron` comment on the old PR. Never push to `main`, to `coordination` (except your own
family file, `FAMILY.md` step 7), or to any branch not named here.

## 7. Model, effort, ultracode and token estimate

- Model: Opus for #132 (schema change, tests, safety notes and decision labels); Sonnet is enough for
  #133, #108, #114, #113 and #123 once #132 is done. Effort: medium. ultracode: no.
- Tokens, reading (bytes / 3.5): `CLAUDE.md` 8 KB; coordination files 40 KB; this packet 19 KB;
  `inventory.toml` header and named items about 40 KB; `kitt_inventory.py` ranges 15 KB; test ranges
  10 KB; `docs/inventory.md` 10 KB; tag doc range 3 KB; #133 diff 21 KB; #108 and #114 diffs 11 KB;
  hardware reference and README conflict about 23 KB; checker and test output about 15 KB. About
  215 KB, so about 61,000 tokens.
- Output: TOML edits (about 54 labels and the item changes), a small schema change with tests, six PR
  descriptions and checkpoints: about 25,000 tokens.
- Estimate: about 86,000 tokens. Plan for up to 150,000 over two or three sessions: #132; then #133,
  #108 and #114 after #132 merges; #113 and #123 in any free session.

## 8. Checkpoint, resume and hardware rules

- Checkpoints and resume: `FAMILY.md` steps 7 and 8. Checkpoint after each PR push, before the
  schema change, and while waiting for #132 to merge. Write the branch, last commit SHA and the exact
  next step.
- Hardware: none in this task. No survey of the old or new Pi, no port opened, no buying, no wiring.
  Replacement items stay `planned` with `confirm` questions; buying needs the owner's yes (H3). No
  power: D-215.
- Tests: `test_cirkitt_inventory` cannot import on Windows (`fcntl`). Run the suite on Linux, macOS
  or WSL, or say which part ran and rely on CI (Python 3.11 on Linux).
- Private data: no `services/data/` content and no personal names in the inventory, notes or tests
  (D-005).

## 9. Questions likely to come up

| Question | Answer and basis |
|---|---|
| A new stage `destroyed`, or a flag? | Use `retired` and `retired_reason` with `Inventory.active()`, as drafted in #103 (`docs/equipment-tags.md:155-157` at `9d6242a`). Ron's choice, to keep one scheme. If you find a reason against it, say so in the PR. |
| Is the Pi destroyed, or only the CSB1? | D-206 records burn damage on the CSB1. The Pi is judged dead (red LED only, H3). Record both as retired, with those reasons. The NVMe is not retired: H1. |
| Mark `psu_pi` and `psu_csb1` destroyed too? | No. Nothing records them damaged; the CSB1's barrel jack was unplugged (D-206). Move them to `acquired` with "check in H6". |
| Add a `part_choice` for the replacement Pi or CSB1? | No. Not confirmed by the owner (`inventory.toml:37`); H3 decides, with the owner's yes. |
| Keep the hut and lift layers in #132, or split them out? | Keep them as planned items with the labels and notes in section 1 (plan section 4 allows either). Ron decides at review if a split is needed. |
| Lift relays: remove? | No. Keep as planned with the D-001 / Q-042 safety note. Whether they stay is an **owner question, no Q-id yet**; Q-042 is the related open item. |
| Is the hut-0 map approved? | U-03, Mom-reported. The owner's approval of #132 at its new head is the proof; say so in the PR description. |
| Maestro excluded or allowed? | Allowed again as a controller type under D-204 (D-218, owner). Not the default (Q-033 open). Do not delete the `maestro` item; update its "eradicated" note to D-218. |
| RS-485 or CAN for huts and lift? | Not decided: Q-044 (needs-owner). Label only. |
| Own supply for every Arduino (`psu_mega`)? | U-02 / M-08, unproven. **Owner question, no Q-id yet**; it also feeds Q-011 (on hold for the protection study) and Q-012 (needs-owner). Label only. |
| EPICAC driver (MAX7219 or PCA9685)? | Not decided. **Owner question, no Q-id yet.** Keep both reservations; D-203 settles only the board question. |
| Which peripherals survived? | H6 checks them. Not decided here; mark the survey items as pre-fault evidence. |
| Should every new BD20 pass the PR #148 bench test before install? | **Owner question, no Q-id yet.** Do not write it as a rule. |
| `kitt_mega 2` merged first and the checker flags D5 or D4? | Mark the row `assigned = "firmware"` with the sketch constant, as the file does for D24. |
| Tag field now? | No. Notes only; the `tag` field comes with #103 under D-210. |

Any other decision: write `members/<uid>/requests/<question-id>` on the dashboard
(https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A) and post the same text as a `for-ron` comment on
the PR (`FAMILY.md` step 6).

## 10. Report back

PR description (each PR):

- What changed, item by item for #132 (the list in section 1), with the decision id for each change.
- For a rebase: the base SHA, the old head, and how the conflict was resolved.
- Tests: the command, where it ran (OS, Python version), the count, the checker's summary line
  (pins used and free), and CI on the new head.
- Not verified: nothing was checked on hardware; post-fault states come from D-206, H3 and H6, not
  from inspection.
- Decisions relied on: D-001, D-005, D-101, D-203, D-204, D-206, D-207, D-210, D-213, D-215, D-218, Q-035.
- Open questions: Q-042, Q-044, Q-011, Q-012, and the owner questions without a Q-id.
- On #132: that it supersedes #85, #104, #110, #119 and #128, and that approving it at its head
  confirms U-03.

Dashboard card `members/<uid>/tasks/W-inventory-132`: status, pct, branch (the PR branch in work),
pr (132, 133, 108, 114, 113 or 123), checkpoint_at, next (one line), model, effort, tokens_used,
tokens_left, reserve_5h, reserve_week.

## 11. Checkpoint (Joe, round 1, 2026-12-19 19:41 UTC)

Worker `inventory` (Opus, medium), worktree `KITT-inv`. No rebase or force-push was used: updates are merges of `origin/main` (Joe's brief overrides section 6).

| PR | Branch | Head | CI | State |
|---|---|---|---|---|
| #132 | `feature/inventory-hut0-map` | b243fdc | tests pass | Retargeted to `main`; items 2 to 11 done; hut and lift rows kept (Ron Q1 = a) with Q-044 / Q-054 notes, a test, live-use check and a planned-rows section in the body; D-225 tags as notes on pi_2/csb1_2 (no tag field). Checker: 25 free of 70 |
| #113 | `feature/hardware-reference` | 1a68b45 | tests pass | Post-fault notes (D-206), Maestro per D-218; README conflict with #89 left for whichever merges second |
| #123 | `feature/hardware-reference-2` | bd7d49e | tests pass | #113's head merged in (cdd5a57), base unchanged; decisions relabelled as M- records; max485 notes Q-044 |

Follow-up found: Cirkitt `stage_by_place` reads retired items, so the retired csb1 still shows "confirmed" in Cirkitt (a Cirkitt test asserts it); for Ron to place (Cirkitt stack B or T-cirkitt).
Next: Ron's batch review and owner approvals; after #132 merges, #133, #108 and #114 (later round); Ron retargets #123 after #113 merges.

Round 2 (2026-12-19 19:59 UTC): Ron's batch review (`review/batch-review-2026-12-19.md`) fixes applied; heads above are final for this round.

Round 3 (2026-12-19 20:15 UTC): Ron's re-check (`review/recheck-round2-2026-12-19.md`) fixes applied; heads above are final.

Round 4 (2026-12-19 20:22 UTC): Ron's focused check items applied to #132 (OPTIONS line, temperature-bar comment as U-03 Mom-reported, `rs485_lift` Q-044, Q-033 in the body). Round closed: all three heads final.

## 12. Checkpoint (flowylinds, 2026-12-23)
Sonnet 5.6, medium. Reserve kept at 70 % / 60 %. #132, #113, #123 merged.
Branch member/flowylinds/inventory-followups (593e577), replacement PR for #108, #114 and part of #133
(lights 2-5 dropped per D-421). Next: CI, Ron's review, Ron closes the old PRs. No hardware touched.
