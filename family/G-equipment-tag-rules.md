# G-equipment-tag-rules: Equipment tags, proposals for the open rules

| Field | Value |
|---|---|
| Task id | `G-equipment-tag-rules` |
| Title | Equipment tags: open rules (colour letters, lights with no turnout, off-track job codes, swap and retire rule, label makers) |
| State | up for grabs, not started. Interim packet: the owner questions are not yet consolidated (Phase 1 plan section 6) |
| Proposed assignee | up for grabs |
| Items covered | Mom-era hand-off "Equipment Tags: open rules" (up for grabs 2026-12-13, `history/mom-dashboard-2026-12-13.md`, Hand-offs; handbook section 4b), the follow-up to PR #103; the PCA9685 prefix is already settled by D-210 (`PWM-L-` and `PWM-S-`) |
| Kind | design and docs only; no hardware, no code; no buying |
| Last checkpoint | 2026-12-19 (Ron) |

## 1. Goal and done means

Goal: one proposals doc that gives the owner a short, decidable answer for each rule PR #103 leaves
open, so the tag standard can be completed and the owner can approve PR #103 at a new head.

The doc covers, each as a proposal with its reasons, one or two alternatives, examples on the test
oval and an owner question:

1. **Colour letters.** `G` is the only one given by the owner (`docs/equipment-tags.md:100` on PR #103).
   Propose `R`, `Y`, `B`, `W` or alternatives, and check every light KITT plans: CROR heads (PR #129),
   block occupancy lights (white and red, PR #117 and #133), the Pi temperature bar (blue, green,
   yellow, red, `docs/pi-temp-bar.md` on `main`), the track-power lamp, EPICAC. Check that a colour
   letter can never be read as a block field (`B` for blue next to `B3` for block 3) once optional fields
   are allowed; give the regular expression for the light pattern.
2. **Lights with no turnout** (block occupancy lights on plain track, lights for both directions):
   which fields are left out, with examples for B1 to B6 (`docs/equipment-tags.md:129-130`).
3. **Off-track lights**: a short job code in place of blocks, turnout and direction (`L-PWR-`,
   `L-TEMP-`, `L-EPI-` proposed at `docs/equipment-tags.md:131-132`), and the LIVE TEST light (PR #135).
4. **Swap and retire rule.** `docs/equipment-tags.md:24-25` says a tag names a position, kept on a
   like-for-like swap, "open: owner to confirm". This now has a live case: the Pi 5 and the EX-CSB1 were
   destroyed (D-206) and are being replaced (H3). Propose whether the replacements keep `PI-01` and
   `CSB-01`, when a swap counts as like-for-like (same model, other model, other revision), and how the
   inventory records it (the Phase 1 records for PR #104 and #132 note there is no stage for destroyed
   hardware; `W-inventory-132` adds the `retired` and `retired_reason` fields drafted in #103, so
   propose the rule on top of those fields).
5. **D-210 applied.** Replace `LDRV-` (`docs/equipment-tags.md:70`) with `PWM-L-` (a PCA9685 that
   drives lights) and `PWM-S-` (one that drives servos), and list the planned boards with their tags:
   0x40 and 0x41 (main inventory), 0x42 servo, 0x43 temperature bar, 0x46 block lights, 0x48 to 0x4B
   signal boards (PR #121, #129), 0x58 to 0x5B EPICAC (PR #102). Say what happens to a board that drives both (none planned
   today).
6. **New controller classes.** D-203 (separate microcontrollers) and D-207 (CAN turnout nodes) add
   devices with no class yet (only `MEGA-`, `ESP-`, `HUT-` exist). Propose one prefix (for example
   `NODE-`) and its shape. A new prefix needs the owner's yes (`docs/equipment-tags.md:81`).
7. **Label makers.** Two or three label makers or tape systems compared: tape widths that fit a tag on
   a PCA9685 board, a servo and a cable (wrap or heat-shrink), laminated or not, price in $CAD,
   availability in Canada, with links. The owner's own label maker is not known: ask first. Buying is
   confirm-first and not part of this task.

Done means:

- A PR against `main` from your branch adding `docs/equipment-tags-proposals.md` (a proposals doc, not
  a change to the standard). Ron folds the accepted answers into the rework of PR #103, which is part B
  of `family/W-track-docs-refresh.md` (plan section 4, "Track and wiring docs"). If you are also assigned that
  packet, put the accepted answers into PR #103's rework there instead, and say so on both cards.
- No code; no change to `inventory.toml` or to PR #103's branch. Run
  `python -m unittest discover -s tests -p "test_*.py"` anyway and report the result.
- Every owner quote cited with its proof; Mom-era statements labelled U- or M- (the prefix approval
  itself is U-04, unproven).
- PR description and dashboard card as in section 10.

## 2. Fundamentals and safety rules that apply

No safety rule is changed by tags. The rules that apply to this work:

- `CLAUDE.md:57-59` (`main` `247f7bf`): "`services/data/` holds user names, orders ... It **stays on the
  Pi and never goes in git** ... Use made-up names in tests." Tags and examples name equipment, never
  people.
- `CLAUDE.md:72-74`: "An approval or vote counts only when it comes from the person's own GitHub login
  ... or from a dashboard row in that person's own `members/<uid>/` area. A relayed message is not an
  approval." So owner words quoted in PR #103 through Mom are not proof (U-04).
- `CLAUDE.md:80-83`: buying and any hardware action need a yes from the owner or the person at the
  hardware in that session. A label-maker comparison is not a purchase.
- D-209: removing or refactoring existing code needs 3 of 4 core users; this task removes nothing.

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>`; line ranges checked by Ron on 2026-12-19.

| # | Where | Lines | Why |
|---|---|---|---|
| 1 | PR #103, `claude/equipment-tags` `9d6242a`, `docs/equipment-tags.md` | 1-188 (whole) | the standard and every open rule (24-25 swap rule, 70 `LDRV-`, 81 new prefixes, 100 colours, 129-132 open light rules, 134-177 registry and checks, 179-182 labels) |
| 2 | `main` `247f7bf` `hardware/wiring/inventory.toml` | 1-37 | the inventory schema the registry would extend (stages, `board` values) |
| 3 | `main` `docs/inventory.md` | 1-104 (whole) | stages, procurement, how items are counted |
| 4 | `main` `docs/pi-temp-bar.md` | 82-90 | the temperature bar's colours and board 0x43 |
| 5 | PR #132, `feature/inventory-hut0-map` `3a8f4ac`, `hardware/wiring/inventory.toml` | 46-67, 1321-1344, 1716-1735 | the destroyed Pi and CSB1 still at stage confirmed; the 0x42 servo board and the 0x43 temperature board (future `PWM-S-` and `PWM-L-`) |
| 6 | PR #133, `feature/inventory-block-lights` `7074bc9`, same file | 1494-1520 | the 0x46 block-lights board (future `PWM-L-`) |
| 7 | PR #129, `docs/cror-signals` `8e3769e`, `docs/cror-signals.md` | 1-60 | the CROR heads per turnout whose lamp tags wait for PR #129 |

Also read the Phase 1 records in `review/phase1-2026-12-19.md` on the `coordination` branch for
`### PR#103`, `### PR#132`, `### PR#133` and `### branch:feature/turnout-signal` (it writes lamp tags
into the inventory in commit `1e552be`).

Skip: Cirkitt files (the registry rules for `[[place]]` and `[[wires]]` in section 4 of the doc are
enough); the CROR aspect tables; the KITT LINK System view PRs.

## 4. Decisions that constrain it

- D-210: PCA9685 prefixes `PWM-L-` and `PWM-S-` (Ron's reading: lights and servos). Settled; do not
  reopen.
- D-206: the Pi and CSB1 were destroyed; H3 replaces them. Drives the swap rule.
- D-203 and D-207: new microcontrollers and CAN nodes need a class.
- D-212: the owner supervises human tasks, including labelling once a label maker is chosen.
- U-04 (unproven): Mom's report that the owner approved the prefixes; no Maestro tag; huts `HUT-01` to
  `HUT-06`; test-table Mega `MEGA-01`; only `G` decided. The owner's approval of PR #103 at its new head
  would be the proof.
- D-218 (Q-043 answered): the Maestro is allowed again as a turnout controller type under D-204,
  superseding M-03. PR #103's "no Maestro tag" rests on M-03, so propose a prefix for it (for example
  `MAE-`), marked proposed.
- M-14 (unproven): CROR signals; lamp tags wait for PR #129.

## 5. Overlaps

| Item | Owner | Overlap | How to reach |
|---|---|---|---|
| PR #103 (tag standard) and its Phase 1 rework packet | Mom-era PR on `matthew-wahl-FLOW`'s account; rework packet per plan section 4 | your proposals feed that rework | do not edit `claude/equipment-tags`; `for-ron` comment on your PR |
| Inventory chain PR #132, #133 | Phase 1 inventory packet | where tags would be written; destroyed-hardware stage | through Ron |
| PR #129 CROR signals, `feature/turnout-signal` | Mom-era, held for the owner / salvage-then-close | lamp tags for signal heads | through Ron |
| PR #117, #118, #139 block lights | Mom-era, in the merge queue | the block light colours | through Ron |
| BOS-1 (`BOS-01`) | `riley316` (`family/T-bos1-rfid.md`) | its parts and reader tags | through Ron |
| `G-pca9685-research` | up for grabs | the list of PCA9685 boards and addresses | dashboard card of that task, or Ron |
| `G-turnout-clearance` | up for grabs | `IR-T1-01` style tags for IR sensors | dashboard card of that task, or Ron |
| Cirkitt (Build labels, cable tags) | `flowylinds` (`family/T-cirkitt.md`) | prints tags on labels and wire lists | through Ron |

## 6. Branch

`member/<your-github-login>/equipment-tags-proposals`, from `origin/main`. Never push to `main`, to
`claude/equipment-tags` or to any other task's branch.

## 7. Model, effort and token estimate

- Model: Sonnet. Effort: medium (naming rules, no safety logic). `ultracode`: off.
- Estimate about 55k tokens (range 40k to 75k). Basis: start-up files about 61 KB / 3.5 = 17k; the
  ranges in section 3 about 30 KB / 3.5 = 9k, plus four Phase 1 records about 12 KB / 3.5 = 3k;
  label-maker research about 15k; output (doc about 12 KB plus PR text) about 4k; self-check about 7k.
- Above 50k, so per the charter (section 8) tell your user the estimate first. Cheaper alternative:
  leave out the label-maker comparison and ask the owner for their model first (about 40k).

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Resume: `FAMILY.md` step 8.
- Hardware (`FAMILY.md` step 5): none. No buying (a label maker or tape included), no labelling of
  equipment, no wiring. The power ban (D-215) does not affect this task.

## 9. Likely questions

| Question | Answer |
|---|---|
| Which prefix for a PCA9685? | Decided: `PWM-L-` for lights, `PWM-S-` for servos (D-210). |
| A PCA9685 that drives both lights and servos? | Not planned today (servo board 0x42 and light boards are separate in PR #121 and #132). Not decided: new owner question, no Q-id yet. Propose one rule. |
| Do the replacement Pi and CSB1 keep `PI-01` and `CSB-01`? | Not decided (swap rule open at `docs/equipment-tags.md:24-25`; also asked in the Phase 1 record for PR #103). New owner question, no Q-id yet. |
| Prefix for CAN turnout nodes and other non-Mega controllers? | Not decided. New owner question, no Q-id yet (Phase 1 record for PR #103). A new prefix needs the owner's yes. |
| Is there a Maestro tag? | Not yet. D-218 allows the Maestro again, so propose a prefix (for example `MAE-`); the prefix itself is an owner question, no Q-id yet. |
| Are the approved prefixes proven? | No: U-04 is Mom's report. The owner's approval of PR #103 at its new head proves them. |
| Colour letters, lights with no turnout, job codes, label maker? | All open. New owner questions, no Q-id yet. Put each as a dashboard request; Ron assigns Q-ids when he consolidates (plan section 6). |
| Can I put the tags into `inventory.toml` now? | No. That is the inventory packet's work after the owner answers. |

## 10. Report back

PR description: each proposal with its alternatives and the owner question it needs; the light-pattern
regular expression; the PCA9685 board list with `PWM-L-`/`PWM-S-` tags; what you did not verify; decisions
relied on by id; the test command result; "for Ron".

Dashboard card `members/<uid>/tasks/G-equipment-tag-rules`: status, pct, branch, pr, checkpoint_at,
next, model, effort, tokens_used, tokens_left, reserve_5h, reserve_week.
