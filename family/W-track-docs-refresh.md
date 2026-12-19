# W-track-docs-refresh: track and wiring docs brought in line with D-206, D-210, D-213, D-214, D-215

- Task id: `W-track-docs-refresh`
- Title: Track and wiring docs: apply D-213, D-214, D-210, D-206 and D-215 to #99, #101, #103 and `feature/test-track-sensor-design`; #147 follow-ups for its author
- State: not started. Packet written from the verified Phase 1 records (`review/phase1-2026-12-19.md`) at `main` `247f7bf`.
- Proposed assignee: part A (#147) `BD-FLOW` (its author); part B (#99, #101, #103, `feature/test-track-sensor-design`) up for grabs. `riley316` is the natural taker for the test-track branch, which is theirs.
- Items covered: PR #147 (`docs/om-manual`, head `5def1ed`), PR #99 (`claude/fridge-research`, `58d3a62`), PR #101 (`feature/full-size-layout`, `8a43302`), PR #103 (`claude/equipment-tags`, `9d6242a`), branch `feature/test-track-sensor-design` (`cced23d`, no PR)
- Last checkpoint: 2026-12-19 19:59 UTC (Joe, round 1; section 11)

## 1. Goal and done means

Documents only. Each item stops contradicting the recorded decisions, states open items as open,
and names the power ban where it describes powered work. No wiring, buying or power.

### Part A: #147 follow-ups (for `BD-FLOW`)

1. **Incident record per D-206** (`docs/om/incident-2026-12-15.md`): replace "The cause is unknown" (lines 5 and 33) with the owner's account in D-206 (vacuum wand or brush-head power contact on the rail; spark at the CSB1 feeder connection; burn damage on the CSB1; CSB1 barrel jack unplugged; connections at the time; loco 6313 on the track and untested). Line 10 ("the surge went over USB ... into the Pi") states a current path that is not established: say so (D-206, Q-041 facts; the path is Ron's unverified reading in `family/H2-find-120v-fault.md`). Add D-208 (vacuum thrown away; unplug everything when vacuuming).
2. **Power ban per D-215**: commissioning step 6 coin test (`commissioning.md:87-91`), step 7 detector check (93-99) and every maintenance check that needs track power (`maintenance.md:11-14`, `:21`) state that no power returns until Ron records both D-215 conditions (H6 checks passed and recorded; Q-011 decided). Add D-208's unplug-to-vacuum rule to `maintenance.md`.
3. **GFCI not decided**: `incident-2026-12-15.md:27`, `installation.md:134`, `products.md` lines 15 and 19 show GFCI as done or "Added after 2026-12-15". Q-011 is on hold for Ron's protection study, Q-012 needs the owner, and the outlet GFCI at the time is unknown (Q-041). Show GFCI and the USB isolators as proposed, pending Q-011. Same for the USB isolator rows (`products.md:18`, `installation.md:135-136`).
4. **SAFETY, test-oval turnouts** (`installation.md:75-125`): the `SERVO_TURNOUT` and `ONTHROW` pattern throws points with no IR foul check, no point-position sensor and no power-up rule. D-001 and D-204 require all three for every controller type. Add them, or mark the pattern as not usable until they are designed.
5. **SAFETY, full-layout nodes** (`full-layout.md:36-37`): a node "refuses to throw ... while that turnout's IR foul sensor reads fouled". Unknown must count as fouled (`CLAUDE.md:20-21`).
6. **Smaller items**: `full-layout.md:116-126` makes the Mega the CAN gateway, while D-203 point 2 assigns the original Mega to EPICAC eventually; mark it as an owner question. `full-layout.md:31-41` sends turnout commands as DCC on the rails; D-207 is worded as commands reaching nodes over CAN, with the CSB1 as the only authority (Q-042 default); state which and mark Q-042 open. MCP23017 frog relays: Q-023 needs the owner; mark them proposed.

Done means for part A: new commits on `docs/om-manual`, CI green, the PR description lists each item
above as fixed or as an open question with its Q-id, and a `for-ron` comment asks for re-review.

### Part B: refresh of #99, #101, #103 and the test-track branch (up for grabs)

| Item | Changes |
|---|---|
| #99 `docs/fridge-research.md` | Line 89: the dispenser servo "planned as a Maestro channel": the Maestro is allowed again as a controller type (D-218, superseding M-03), so this stays a valid option; say so and leave the choice open. Lines 87-88: the "all sensors and lights on the Mega" rule is refined by D-203 (separate microcontrollers approved), so the ESP32 option is no longer against a rule. Lines 50-51 and 114-115: 0x40/0x41 called signal boards; PR #121 and #129 put turnout signal boards at 0x48-0x4B (both held for the owner), so mark the address plan as open. Lines 4 and 100: Mom routes the elevator handover and the EPICAC question; replace with Ron's process. Line 91: USB powers the Mega from the Pi; the Pi was destroyed (D-206) and USB isolation is Q-011. Add D-210 for any PCA9685 tag. |
| #101 `docs/full-size-layout.md` | Lines 60-63: per-block detector gaps "stay single-rail": D-214 requires double gaps at every block boundary. Lines 87 and 94: BD20 "on one rail's feeder": D-213 puts one BD20 per block on the red feeder. Lines 132-140 and 362: the turnout path and "no Maestro" are called decided; they are M-02 and M-03 (Mom's records), D-204 leaves the default controller open (Q-033), and D-218 allows the Maestro again, so "no Maestro" is out of date. Lines 194-225 and 365: RS-485 vs CAN: D-207 approves CAN turnout nodes; the hut link is Q-044. Section 6: a Mega per hut, against D-203 ("proceed with `BD-FLOW`'s proposals"). Section 7 (234-258): add the fault, D-215, Q-011, Q-012; the replacement CSB1's trip current must be read again. Line 10 and 325: 170 ft vs #147's 100 ft: owner question. Lines 334-337: the X13/X14 description is Mom-era (M-10, partly built on `main`); point to `docs/permission-modes.md` on `main` instead of restating it. |
| #103 `docs/equipment-tags.md` | Line 70: replace `LDRV-` with `PWM-L-` (lights) and `PWM-S-` (servos) per D-210, and update examples (`LDRV-01` (0x40) etc.). Add a proposed class for D-203 and D-207 nodes (owner question, e.g. `NODE-`). Lines 24-25: the like-for-like swap rule is open and now decides whether the replacement Pi and CSB1 keep `PI-01` and `CSB-01` (owner question). Lines 66 and 68: note the destroyed units (D-206). The PR body's "Mini Maestro is gone" rests on M-03, which D-218 supersedes (the Maestro is allowed again); whether it gets a tag class is an owner question for `G-equipment-tag-rules`. |
| `feature/test-track-sensor-design` (`docs/test-track-sensors/README.md`, `sensor-layout.svg`) | Lines 25-30: replace the second-hand "battery-powered vacuum ... not 120 V mains" with D-206's account and CLAUDE.md's "120 V fault" wording; whether the vacuum was mains or battery powered is an owner question; the suggested cleaning rule agrees with D-208, cite it. Lines 44 and 46-47 and the SVG legend "Rail gap between sections": double gaps at every block boundary (D-214). Line 36: six BD20s, one per block, agrees with D-213; say they sit on the red feeder and which box each is in. Line 70 and the SVG legend: RS-485 box to box vs CAN is Q-044. Line 23 (question 12): partly answered by D-206, #146 (Mega 67 of 68 pins) and #148 (BD20 bench pass). The SVG labels "Pi 5" and "EX-CSB1": add "replacement, TO CONFIRM". Lines 3, 12-23: personal names appear in the file; use GitHub logins (`FAMILY.md` step 5: no personal names in git). Then open a PR against `main`. |

Done means for part B: each item has a commit with the changes, CI green, a PR open against `main`
(new for the test-track branch), the PR description per section 10, and the owner questions posted as
`for-ron` requests.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15`: "The EX-CSB1 is the only authority for track power and motion. Pi services authorize actions and never actuate motors or servos directly. EX-RAIL must stay safe with the Pi offline." (D-001)
- `CLAUDE.md:18-19`: "Never enter an occupied block. ... Occupancy is never guessed: it comes from sensors plus logic, and unknown counts as occupied."
- `CLAUDE.md:20-22`: "Turnout IR foul check: any code that throws a turnout, or routes a train through one, must refuse unless that turnout's IR check reports clear. Unknown counts as fouled. ... flag this in designs and reviews." (applies to #147 items 4 and 5)
- `CLAUDE.md:25-26`: "Ambiguous sensor state → STOP and alert."
- `CLAUDE.md:27-29`: live tests: two people and e-stop on the full layout; one person on the test track.
- `CLAUDE.md:44`: a feature that needs a port it does not own is off by default (D-002; relevant to direct Pi links for BOS-1 and the elevator in the test-track README).
- `CLAUDE.md:48-51`: run the tests before every PR; tests never open real hardware (D-003).
- `CLAUDE.md:78-83`: merges need the owner's approval at the current head; a hardware yes comes from the owner or the person at the hardware, in that session; flashing needs the owner and a firmware backup.
- `CLAUDE.md:84-86`: "No power returns to the layout, the test oval or any replacement command station until the owner records in `decisions.md` that the cause of the 2026-12-15 120 V fault is found and the fix is in place. A yes in a session does not cover this." Conditions now in D-215.
- `CLAUDE.md:90-92`: branch rules; never push to `main` or another task's branch.

Session rules: dry run by default; never enter an occupied block; IR foul check (unknown = fouled);
one serial-port owner; tests never open hardware; stdlib only; the power ban until D-215 is met;
hardware actions only with a yes in the session doing them; flashing needs the owner and a backup.
This packet needs no hardware action. Commissioning steps in #147 are written, not performed.

## 3. Files and line ranges to read, in order

At the heads listed in the header unless marked `main`. Line ranges checked with `git show` on 2026-12-19.

Everyone:
1. `review/phase1-2026-12-19.md` (this branch): lines 382-404 (test-track branch), 819-867 (#99, #101, #103), 957-976 (#147). The verified findings; do not re-derive them.
2. `family/H2-find-120v-fault.md` (this branch): D-206 in plain words, the Q-041 facts, and the fix items. Use it for the incident wording; its current-path section is Ron's unverified reading.

Part A (#147, `docs/om-manual`):
3. `docs/om/incident-2026-12-15.md` lines 1-34 (whole file).
4. `docs/om/commissioning.md` lines 1-10 and 62-109 (steps 3 to 8; power at 87-99).
5. `docs/om/maintenance.md` lines 1-35 (whole file).
6. `docs/om/installation.md` lines 75-141 (turnouts, EX-RAIL pattern at 100-125, power at 126-141). Lines 40-61 (gaps, BD20) are already consistent with D-213 and D-214: confirm only.
7. `docs/om/products.md` lines 1-20 (GFCI, USB isolator, destroyed units).
8. `docs/om/full-layout.md` lines 1-8, 29-42 (turnout authority), 116-127 (role of the Mega).

Part B:
9. `claude/fridge-research:docs/fridge-research.md` lines 1-5, 49-52, 85-95, 97-116.
10. `feature/full-size-layout:docs/full-size-layout.md` lines 8-12, 58-63, 85-108, 130-162, 183-233, 234-258, 317-341, 355-371.
11. `claude/equipment-tags:docs/equipment-tags.md` lines 17-41 (rules; swap rule 24-25), 42-84 (classes; `LDRV-` at 70), 118-127 (CROR tags wait for #129).
12. `feature/test-track-sensor-design:docs/test-track-sensors/README.md` lines 1-94 (whole file, short). In `sensor-layout.svg` (one line) read only the `<text>` labels, for example with `git show ... | grep -o '<text[^>]*>[^<]*'`.

Skip: the four SVGs under `docs/om/img/` (labels only if a fix touches them), `docs/om/README.md`
beyond lines 1-10, the rest of `full-size-layout.md`, `history/`, and other open PRs' files.

## 4. Decisions that constrain it

- D-001: CSB1 sole authority; IR foul check (unknown = fouled); unknown = occupied.
- D-202: CLAUDE.md Ron section, the power ban wording.
- D-203: one Mega for now; separate microcontrollers approved; original Mega to EPICAC eventually; proceed with `BD-FLOW`'s microcontroller proposals.
- D-204: any turnout controller type; every type keeps the IR foul check, a point-position sensor per turnout and nothing moving at power-up.
- D-206: fault cause (owner's account); current path not established.
- D-207: CAN turnout nodes approved; D-001 unchanged.
- D-208: vacuum thrown away; unplug everything when vacuuming.
- D-210: PCA9685 prefixes `PWM-L-` (lights) and `PWM-S-` (servos).
- D-212: the owner supervises all human tasks.
- D-213: BD20 on the red feeder, one per block (supersedes "only the black wire wraps through the BD20").
- D-214: double rail gaps at every block boundary.
- D-215: power returns only when H6 has passed and been recorded and Q-011 is decided; each power-on still needs a yes in the session.
- M-02, M-04: Mom's records, not decisions where they conflict (Q-042, Q-044). M-03 is superseded by D-218 (the Maestro is allowed again under D-204).
- U-04 (prefix approval) is unproven; D-210 settles the PCA9685 part only.

## 5. Overlaps

| Item | Overlap | Owner and how to reach |
|---|---|---|
| #106 test table wiring | its wiring facts contradict D-213 and D-214; salvage the routing checker, then close (plan section 3) | Ron's salvage list; `for-ron` comment |
| #118 block light fixture | Mega lights; listed with the track docs in the plan | Mega lights packet; dashboard Hand-offs |
| #105, #121, #122, #129, `feature/control-enclosure` | hut and turnout design, I2C addresses, power options; #147 competes with #121 and #122 | held for the owner (Q-033, Q-044, Q-011, Q-012). Do not edit |
| #102 (in `W-kitt-link-bms`) | the EPICAC I2C note and order row that #99 cites | `W-kitt-link-bms` worker; dashboard card or `for-ron` |
| #132 inventory and the `kitt_tags` registry | D-210 tags, destroyed units (D-206), what #103 defines | inventory packet; dashboard Hand-offs |
| `docs/README.md` index line | #147 conflicts with #105 and #129 (trivial); #101 shares the file | resolve at merge time; Ron |
| `R-protection-study`, H2, H6 | GFCI and USB isolation (Q-011), the fault facts, the checks D-215 needs | Ron and the owner. Do not write protection choices into the docs |
| `feature/bos-1` split | elevator and BOS-1 serial links in the test-track README (one port owner, elevator hold until BOTTOM) | BOS-1 packet; dashboard Hand-offs |
| #146, #148 (`BD-FLOW`) | the test results #147 and the test-track README cite | merge queue (plan section 1) |

## 6. Branch

- Part A: `BD-FLOW` commits on `docs/om-manual` (their own PR branch). No force-push.
- Part B, #99, #101, #103: commits on the existing PR branches (`claude/fridge-research`, `feature/full-size-layout`, `claude/equipment-tags`). Each is behind `main` with no conflict, so no rebase is needed. If you cannot push there, branch `member/<your-github-login>/<topic>` from the PR head, open a new PR against `main` that says "supersedes #N", and comment `for-ron` on #N.
- Part B, test-track branch: if `riley316` takes it, they commit on `feature/test-track-sensor-design` and open the PR. Anyone else branches `member/<your-github-login>/test-track-sensors` from `cced23d` (so `riley316`'s commit stays), opens the PR, and tells `riley316` through the dashboard or a `for-ron` comment.
- Never push to `main`, to `coordination` except your own family file (FAMILY.md step 7), or to another task's branch.

## 7. Model, effort and token estimate

- Part A (#147): Opus, effort high, `ultracode` off. Safety wording (incident record, power ban, IR foul check), docs only.
- Part B: Sonnet, effort medium, `ultracode` off. Mechanical doc refresh against listed decisions.
- Estimate about 90k tokens for the whole packet (part A about 40k, part B about 50k). Basis: startup reading (FAMILY, this packet, decisions, questions, people, CLAUDE.md, about 75 KB) 21k per session; review records and H2 about 25 KB, 7k; #147 Markdown about 45 KB, 13k; #99, #101, #103 diffs 11 + 27 + 12 KB, 14k; test-track README and SVG labels about 7 KB, 2k: reads about 57k for one session. Output (edits, 5 PR descriptions, `for-ron` requests) about 15k; test runs and re-reads about 15k. Two sessions (part A and part B) add one more startup read, about 21k.

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Checkpoint after each PR is pushed, when context is above 60 %, and within 10 points of your usage reserve. Two workers on this packet each keep their own section in this file (part A, part B) and edit only that section.
- Resume: `FAMILY.md` step 8.
- Hardware: none. Do not perform any commissioning or maintenance step from #147. No power to the test oval or any command station (D-215). No wiring changes, no buying, no flashing.

## 9. Questions likely to come up

| Question | Answer |
|---|---|
| Where does the BD20 go? | Red feeder, one per block (D-213). |
| Single or double gaps? | Double at every block boundary (D-214). |
| Which tag for a PCA9685? | `PWM-L-` for a board that drives lights, `PWM-S-` for servos (D-210, Ron's reading of "PWM-L- AND PWM-S-"). A board that drives both: **not decided, owner question, no Q-id yet**. |
| Tag prefix for CAN turnout nodes and other non-Mega boards? | **Owner question, no Q-id yet.** Propose one (for example `NODE-`) and mark it proposed. |
| Do the replacement Pi and CSB1 keep `PI-01` and `CSB-01`? | Depends on the swap rule at `equipment-tags.md:24-25`. **Owner question, no Q-id yet.** |
| Was the vacuum mains powered (the "120 V fault") or battery powered? | Not recorded. D-206 gives the mechanism, not the voltage; `CLAUDE.md:84-86` calls it "the 120 V fault". Quote D-206 and do not assert either. **Owner question, no Q-id yet.** |
| Is there a GFCI outlet now? Is GFCI decided? | Not decided. Outlet GFCI at the time is unknown (Q-041); Q-011 is on hold for Ron's protection study; Q-012 needs the owner. Write "proposed, pending Q-011". |
| When can the coin test and detector checks run? | Only after Ron records both D-215 conditions (H6 checks passed and recorded; Q-011 decided), and then only with a yes from the owner or the person at the hardware in that session. |
| Is the Maestro allowed? | Yes, as one controller type under D-204 (D-218, owner, superseding M-03). It is not the default (Q-033). |
| RS-485 or CAN between boxes or huts? | Open: Q-044. D-207 approves CAN for turnout nodes. |
| Default turnout controller for the test oval? Where does the IR foul check run? | Default type open (Q-033, partly answered by D-204). The IR foul check is required for every type (D-001, D-204). Where it runs is part of the open design; **owner question** in #147, raise it with Q-033. |
| Can a node or the Pi command a turnout? | Default: no, commands start at the CSB1 (D-001, D-207). Q-042 is open for the owner. |
| MCP23017 frog relays? | Q-023, needs the owner. Mark proposed. |
| Is the Mega the CAN gateway or EPICAC's? | D-203: one Mega now; the original Mega goes to EPICAC eventually. Whether it is the gateway meanwhile: **owner question, no Q-id yet**. |
| Full layout length, 100 ft or 170 ft? | **Owner question, no Q-id yet.** Show both with their sources. |
| May the fridge have its own controller? | D-203 allows separate microcontrollers. Which one: owner (the fridge's section 7 questions are unanswered). |
| RFID: 125 kHz or PN532 13.56 MHz? | **Owner question, no Q-id yet** (new hardware decision). |
| Four boxes or six? | **Owner question, no Q-id yet.** |

Post each "no Q-id yet" item as a dashboard request and a `for-ron` comment; Ron assigns the Q-id.

## 10. Report-back

PR description (each PR): what changed, with the decision id behind each change; what was tested
(the unit test command and CI run; docs only, so say so); what was not verified (nothing checked on
the real layout; no hardware touched); decisions relied on; open questions with Q-ids or "no Q-id
yet" and the request link. #147 lists items 1 to 6 of part A, each as fixed or open.

Dashboard card `members/<uid>/tasks/W-track-docs-refresh` (one card per worker, with `part` A or B in
`next`): status, pct, branch, pr, checkpoint_at, next, model, effort, tokens_used, tokens_left,
reserve_5h, reserve_week.

## 11. Checkpoint (Joe, round 1, part B, 2026-12-19 19:41 UTC)

Worker `track-docs` (Sonnet, medium), own worktrees. Part A (#147) and the test-track branch were out of scope.

| PR | Branch | Head | CI | State |
|---|---|---|---|---|
| #103 | `claude/equipment-tags` | 5d53033 | tests pass | D-210, D-225 applied; Ron's review fixes in (ESP32 into `NODE-`, CROR as Q-055 open, U-04 in the body) |
| #101 | `feature/full-size-layout` | 0fb0e0d | tests pass | Part B row applied with D-224 (100 ft, room for 170 ft) |
| #99 | `claude/fridge-research` | 102f7e6 | tests pass | Part B row applied |

All three wait for Ron's batch review, then owner approval at these heads. Next: part A (`BD-FLOW`) and `feature/test-track-sensor-design` (`riley316`), not Joe's.

Round 2 (2026-12-19 19:59 UTC): Ron's batch review (`review/batch-review-2026-12-19.md`) fixes applied; heads above are final for this round.

Round 3 (2026-12-19 20:15 UTC): Ron's re-check (`review/recheck-round2-2026-12-19.md`) fixes applied; heads above are final.

Round closed 2026-12-19 20:22 UTC: part B done.
