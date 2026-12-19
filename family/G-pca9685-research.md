# G-pca9685-research: PCA9685 breakout research (OE, dark on reset, board defaults)

| Field | Value |
|---|---|
| Task id | `G-pca9685-research` |
| Title | PCA9685 breakout research: on-board OE resistor, the pull-up needed for dark on reset, other board defaults |
| State | up for grabs, not started. Interim packet: the owner questions are not yet consolidated (Phase 1 plan section 6) |
| Proposed assignee | up for grabs |
| Items covered | Mom-era hand-off "PCA9685 breakout research" (up for grabs 2026-12-13, `history/mom-dashboard-2026-12-13.md`, Hand-offs; handbook section 4b). Part of the question is already answered for the Adafruit 815 in PR #123 (`docs/hardware-reference.md:84-102` on `feature/hardware-reference-2`); this task checks that answer and extends it to the other boards KITT may use |
| Kind | research and docs only; no hardware, no code; no buying |
| Last checkpoint | 2026-12-19 (Ron) |

## 1. Goal and done means

Goal: cited answers, per breakout board, to the questions that decide whether KITT's PCA9685 boards go
dark (lights) and stop pulsing (servos) on a controller reset, a hang, a lost OE wire or power-up, so the
owner can pick a board and the OE wiring can be fixed in the docs that wait on it
(`docs/pi-temp-bar.md:111` on `main`: "The OE fix waits for the breakout model").

The doc covers:

1. **Check PR #123's Adafruit 815 facts** against their sources (Adafruit rev C schematic, NXP PCA9685
   data sheet Rev. 4): R7 10 kohm OE pull-down, the derived pull-up limit (Rup at most 0.43 x Rpd, so
   4.3 kohm for one board, 10 kohm / n for n boards on one OE line), the pull-up at the board rather than
   at the controller, SDA/SCL and address-pin resistors, V+ reverse-polarity FET and the side pins that
   bypass it. Mark each fact confirmed, corrected or not checkable.
2. **Other boards.** Two to four boards KITT could buy in Canada, chosen from those with a published
   schematic (the widely sold generic 16-channel clones first, if any publishes one). For each: OE
   resistor (value, to GND or VCC), SDA/SCL pull-ups, address jumpers and their default, output series
   resistors, V+ protection, bulk capacitor, size and holes, price in $CAD with a link. For a board with
   no schematic, list what to measure and how (OE to GND and to VCC with the board unpowered).
3. **Chip defaults that matter** (NXP Rev. 4, with table and page): output state at power-up and with
   OE high (MODE2 OUTNE), totem pole versus open drain, why LEDs must be wired sourcing to be dark, what
   OE high does to a servo (no pulses), MODE1 SLEEP at power-up and what the first pulse does to a
   servo, All Call (0x70) and the sub-addresses and whether each is on at power-up, the software reset
   general call and why PR #129 avoids it, prescale for 50 Hz, output current limits.
4. **Reset of the controller with the board still powered.** Does the board keep its last pulses, and
   does the common Arduino library's `begin()` reset it (PR #121 section 4 asks this)? Cite the library
   source by version and line.
5. **I2C levels.** VDD at 5 V on the Mega (D20/D21, 10 kohm pull-ups on the Mega) versus 3.3 V I2C on the
   EX-CSB1 (`hardware/parts/ex-csb1.toml` on PR #123: 5.1 kohm pull-ups, Qwiic "ALWAYS 3.3V"), in case a
   board hangs off the CSB1 as PR #147's test oval proposes.
6. **Address map check.** Every planned or held address on one table: 0x40 and 0x41 (main inventory),
   0x42 servo, 0x43 temperature bar, 0x46 block lights, 0x48 to 0x4B signal boards, 0x58 to 0x5B EPICAC,
   0x70 All Call; flag any collision with a sub-address default.
7. **Recommendation per board**: resistor value and where it sits for dark on reset, and the bench
   check (OE above 0.7 x VDD with the controller pin released), written as a procedure only.
8. **What changes elsewhere**: list the lines in PR #123, #132, #133, #139 and `docs/pi-temp-bar.md` that
   would change once a board is chosen. Do not edit them.

Done means:

- A PR against `main` from your branch adding `docs/pca9685-boards.md` and one index line in
  `docs/README.md`. Part files under `hardware/parts/` wait until PR #123 is merged, because
  `tests/unit/test_hardware_parts.py` exists only on that branch.
- No code. Run `python -m unittest discover -s tests -p "test_*.py"` anyway and report the result.
- Every fact cites its source: URL, revision or commit, table or page. Derived values say DERIVED and
  show the formula. Candidates are marked CANDIDATE.
- PR description and dashboard card as in section 10.

## 2. Fundamentals and safety rules that apply

- `CLAUDE.md:14-15` (`main` `247f7bf`): "**The EX-CSB1 is the only authority for track power and
  motion.** Pi services authorize actions and never actuate motors or servos directly."
- D-204: every turnout controller type keeps "nothing moves at power-up". For a PCA9685 servo board that
  rests on the OE pull-up and the power-up output state this task documents.
- `CLAUDE.md:25-26`: "**Ambiguous sensor state → STOP and alert.**" A light board that freezes on its
  last picture shows a state that may be stale; the designs require dark instead (`docs/pi-temp-bar.md:89-99`
  on `main`; PR #129 section 5.1 "Dark is Stop").
- `CLAUDE.md:30`: "KITT LINK (`link_monitor`) is **not a safety device**." The same holds for status
  lights; the research supports fail-dark, it does not make lights a safety device.
- `CLAUDE.md:80-83`: buying and any bench measurement need a yes from the owner or the person at the
  hardware in that session.
- `docs/SAFETY.md:7-8`: "loss of communication must result in a safe state."

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>`; line ranges checked by Ron on 2026-12-19.

| # | Where | Lines | Why |
|---|---|---|---|
| 1 | `main` `247f7bf` `CLAUDE.md` | 12-30 | safety rules |
| 2 | `main` `docs/pi-temp-bar.md` | 82-112 | the temperature bar on 0x43: OE on D5, pull-up, sourcing wiring, "OE fix waits for the breakout model" |
| 3 | `main` `hardware/wiring/inventory.toml` | 106-136 | the 0x40 and 0x41 boards on `main` |
| 4 | PR #123, `feature/hardware-reference-2` `9e9134e`, `docs/hardware-reference.md` | 61-103 | the candidates table and the OE section you are checking |
| 5 | same branch, `hardware/parts/nxp-pca9685.toml` | 1-294 (whole) | chip facts with NXP table and page references |
| 6 | same branch, `hardware/parts/adafruit-pca9685-815.toml` | 1-100 | sources and notes for the Adafruit candidate (skip the per-pad `xy` list after line 100) |
| 7 | same branch, `hardware/parts/ex-csb1.toml` | 15-26 | the CSB1's 3.3 V I2C and pull-ups |
| 8 | PR #132, `feature/inventory-hut0-map` `3a8f4ac`, `hardware/wiring/inventory.toml` | 1321-1344, 1716-1735 | servo board 0x42 (OE D46) and temperature board 0x43 (OE D5) notes |
| 9 | PR #133, `feature/inventory-block-lights` `7074bc9`, same file | 1494-1520 | block-lights board 0x46, OE D4, pull-up at the board |
| 10 | PR #121, `feature/dcc-accessory-turnouts` `d41f9a7`, `docs/dcc-accessory-turnouts.md` | 186-218, 353-361 | servo drive (address list, ALLCALL cleared, OE D46, power-up, reset question) and the OE keep-alive |
| 11 | PR #129, `docs/cror-signals` `8e3769e`, `docs/cror-signals.md` | 221-240 | failure rules: dark is Stop, boot order, no SWRST, OE pull-up at each board |

Also read the Phase 1 records in `review/phase1-2026-12-19.md` on the `coordination` branch for
`### PR#123`, `### PR#133` and `### PR#139` (OE facts and open board questions).

Skip: the rest of `docs/hardware-reference.md` (Mega supply, RS-485, optocouplers); `kitt_mega.ino` on
PR #139 (the review record summarises its OE handling); Cirkitt files; the per-pad coordinates in the
Adafruit part file.

## 4. Decisions that constrain it

- D-007 and D-203: the boards hang off the one Mega today; other controllers later.
- D-204: any turnout controller type; nothing moves at power-up.
- D-210: tags `PWM-L-` (lights) and `PWM-S-` (servos). Use them when you name boards.
- Q-035 (answered by Ron): the temperature bar is on PCA9685 0x43 on the Mega's I2C.
- Q-037 (answered by Ron): signal PCA9685s on the Mega's I2C, not the Pi's.
- U-03 (unproven): the hut-0 map with 0x42, 0x43 and their OE pins. Label it as Mom-reported.
- M-08 and U-02 (unproven): LED drivers and servos on their own 5 V supply.

## 5. Overlaps

| Item | Owner | Overlap | How to reach |
|---|---|---|---|
| PR #113 and #123 hardware reference | Mom-era PRs on `matthew-wahl-FLOW`'s account; needs-changes, Phase 1 inventory packet | the facts you check; part files later | do not edit `feature/hardware-reference*`; `for-ron` comment on your PR |
| PR #132, #133 inventory | Phase 1 inventory packet | OE notes on the board rows | through Ron |
| PR #109, #139 `kitt_mega` 2 (temperature bar, block lights) | Mom-era PRs, in the merge queue | the firmware's OE handling | through Ron |
| PR #121, #129 turnouts and signals | Mom-era PRs, held for the owner | servo board and light board OE design | through Ron |
| PR #147 test oval (servo driver on the CSB1's I2C) | `BD-FLOW` (`family/T-post-incident-bd.md`) | 3.3 V I2C and the board choice | through Ron |
| Cirkitt part files | `flowylinds` (`family/T-cirkitt.md`) | chosen board becomes a part | through Ron |
| `G-equipment-tag-rules` | up for grabs | board tags `PWM-L-`/`PWM-S-` | dashboard card of that task, or Ron |
| `G-turnout-clearance` | up for grabs | servo board behaviour at power-up | dashboard card of that task, or Ron |
| `G-certified-psu` | up for grabs | the 5 V supply for V+ and VDD | dashboard card of that task, or Ron |

## 6. Branch

`member/<your-github-login>/pca9685-boards`, from `origin/main`. Never push to `main`, to
`feature/hardware-reference-2` or to any other task's branch.

## 7. Model, effort and token estimate

- Model: Opus. Effort: medium (cited research; the fail-dark and power-up conclusions are safety
  relevant). `ultracode`: off.
- Estimate about 85k tokens (range 60k to 120k). Basis: start-up files about 61 KB / 3.5 = 17k; the
  ranges in section 3 about 37 KB / 3.5 = 11k, plus three Phase 1 records about 12 KB / 3.5 = 3k; web
  sources (NXP sections, 2 to 4 schematics, one library source) about 40k; output (doc about 12 KB plus
  PR text) about 4k; self-check about 10k.
- Above 50k, so per the charter (section 8) tell your user the estimate first. Cheaper alternative: check
  only the Adafruit 815 facts and the chip defaults, and list what to measure on any other board
  (about 45k).

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Resume: `FAMILY.md` step 8.
- Hardware (`FAMILY.md` step 5): none. No buying, no measuring boards, no wiring, no flashing. The power
  ban (D-215) stands. A bench check of a real board later needs a yes from the owner or the person at
  the hardware in that session.

## 9. Likely questions

| Question | Answer |
|---|---|
| Which PCA9685 board does KITT have or will buy? | Not known. Owner question, no Q-id yet (asked in `docs/pi-temp-bar.md:111`, PR #121 Q6, the `confirm` rows of PR #132, the PR #139 record). Raise it as a dashboard request with your shortlist. |
| Same board for servos and lights? | Not decided (PR #132 `confirm` rows). Owner question, no Q-id yet. |
| Is the Adafruit 815 chosen? | No. It is PR #123's CANDIDATE only. |
| Which addresses are taken? | Use the list in section 1 item 6; 0x40/0x41 are held pending the owner (PR #121 Q5, PR #129). |
| Wire LEDs sourcing or sinking? | Sourcing, so power-up and OE high give dark (`docs/pi-temp-bar.md:100-102`; PR #129 5.1). The block lights' "Mega lost" light is sunk on purpose (PR #133 record). |
| What supply for V+ and VDD? | Not decided: M-08/U-02 (own 5 V supply) is unproven; Q-011 and Q-012 are open. See `G-certified-psu`. |
| May I name a board as "recommended"? | Yes, as a recommendation with reasons; the owner decides and buying is confirm-first. |
| Should the AVR watchdog be on? | Answered: yes, after the `wdt_bench` bench test passes on this board (D-216). Out of scope here. |

## 10. Report back

PR description: the board table with sources; the corrections to PR #123, if any; the address map; the
recommended OE wiring per board; what you did not verify (no measurements); decisions relied on by id;
owner questions with Q-ids or marked new; the test command result; "for Ron".

Dashboard card `members/<uid>/tasks/G-pca9685-research`: status, pct, branch, pr, checkpoint_at, next,
model, effort, tokens_used, tokens_left, reserve_5h, reserve_week.
