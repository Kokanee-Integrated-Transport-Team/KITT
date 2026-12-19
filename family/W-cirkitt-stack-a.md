# W-cirkitt-stack-a: land #95 and Cirkitt stack A (#89 to #93), fix #94 for X12

- Task id: `W-cirkitt-stack-a`
- Title: Land PR #95, then stack A PRs #89, #90, #91, #92, #93 in order; change PR #94 so detector commissioning is a developer-level, strictly audited action (permission-modes X12)
- State: not started. #95 and #89 to #93 are merge candidates (review clean; only the owner's approval at each current head is missing). #94 needs changes. Nothing pushed by this task yet.
- Proposed assignee: `flowylinds` (the Cirkitt contributor), **pending the owner's answer to Q-032** (may the contributor review, rebase and merge the Mom-era Cirkitt PRs). Until the owner answers, this packet is not assigned and the PR branches are not modified.
- Items covered: PR #95 (`fix/cirkitt-safe-write`, head `c8a158f`), #89 (`feature/cirkitt-circuit`, `ed6d2e7`), #90 (`feature/cirkitt-animate`, `0ad2166`), #91 (`feature/cirkitt-scope`, `b1d6e47`), #92 (`feature/cirkitt-dcc`, `d9681d9`), #93 (`feature/cirkitt-live`, `d504aac`), #94 (`feature/cirkitt-test`, `becd0bb`). Heads checked against `origin` on 2026-12-19 with `main` at `247f7bf`.
- Contributor's own plan: `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` on `main`, backlog 4 (land PR 95) and 5 (land stack A). This packet follows its suggested order (95, then 89 to 94).
- Last checkpoint: 2026-12-19 (Ron)

## 1. Goal and done means

Goal: get the reviewed Cirkitt work onto `main` in the order the Cirkitt audit and Ron's plan give,
and bring the Test panel (#94) in line with the owner's decision that recording commissioning results
is a developer-level action with a strict audit line.

Done means:

1. **#95, then #89, #90, #91, #92, #93 merged** to `main` by Ron, one at a time, each after the
   owner's approval at its current head (`--match-head-commit`). This task does not push to those six
   branches. Its part is to check and report (step list below), so each approval request has fresh
   evidence.
2. **#94 changed** (after #93 has merged and #94's base is `main`):
   - Every stage change in the Test panel (`installed -> tested`, `tested -> confirmed`) and every
     `commissioned = true` write is refused unless KITT LINK's session is in developer mode at that
     moment (`AdminSession.is_developer()`). An off-screen `--snapshot-admin` picture does not count
     as developer mode. The tab gate is not this task: D-217 (Q-034 answered) makes the whole Cirkitt
     tab require developer mode in place of `--cirkitt-preview`, which is Cirkitt backlog 7 under
     `T-cirkitt`. The per-record check stays needed either way.
   - Each of those records writes one strict audit line **before** it takes effect, through the
     session's own `audit(event, strict=True, ...)`, so it lands in `services/data/admin_audit.jsonl`
     in the `{ts, user, event}` shape plus fields (Q-036 interim answer). If the line cannot be
     written, nothing is recorded and the panel says so. The separate `<data>/cirkitt/test/audit.jsonl`
     goes away.
   - "Who" is the session's user (the Pi user who passed the `dev` password), not
     `getpass.getuser()`. The typed owner name is recorded as what was typed, not as an approval
     (see section 9).
   - `cirkitt_test.py` stays a pure module: the GUI passes in callables (for example
     `is_developer()` and an audit writer); `cirkitt_test.py` does not import `kitt_admin`.
   - Docstrings and docs say the same thing: `cirkitt_test_gui.py:9-10`, the `cirkitt_gui.py`
     docstring lines that #94 edits, `docs/cirkitt-designer.md` section 5.4, and `docs/link-monitor.md`
     where #94 describes the panel.
3. **Tests** (unit, no hardware, no GTK needed for the pure parts): refused outside developer mode;
   refused when the audit write raises (nothing changes in the draft); the audit record has `ts`,
   `user`, `event` and the item, from, to, evidence and commissioned fields; `user` comes from the
   session. GUI start tests skip without GTK, as today. Full suite passes:
   `python -m unittest discover -s tests -p "test_*.py"` locally, and CI (Linux, Python 3.11) is
   green on the new head.
4. **PR #94** description rewritten (section 10); Ron's review done; waiting only for the owner's
   approval at the new head.

Check-and-report steps for #95 and #89 to #93 (once per PR, in merge order):

1. Confirm the head is still the one in the header (`git rev-parse origin/<branch>`). A different
   head means the review records no longer apply: tell Ron and stop on that PR.
2. Run the full test suite on a throwaway local merge of `origin/main` and the head (a detached
   worktree; never pushed). Note the known environment failure `test_no_patch_in_any_working_tree`
   when the tree is not a git checkout.
3. `gh pr checks <n>` for the head's CI.
4. Post the result as a `for-ron` comment on the PR (tests run, result, head SHA).
5. After Ron merges a PR, check that the next PR's base is `main`. GitHub retargets it on its own
   only if the merged branch was deleted; otherwise tell Ron, who retargets it
   (`gh pr edit <n> --base main`). Retargeting does not change the head, so the owner's approval at
   that head still matches.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15`: "The EX-CSB1 is the only authority for track power and motion. Pi services
  authorize actions and never actuate motors or servos directly." (D-001)
- `CLAUDE.md:16-17`: "Dry run by default. ... Never add a command path to KITT LINK's viewer
  process." The Test panel and LIVE panel run in the viewer process: they read and record, they never
  send.
- `CLAUDE.md:18-19`: "Never enter an occupied block. ... Occupancy is never guessed: it comes from
  sensors plus logic, and unknown counts as occupied." A commissioned detector is trusted for CLEAR,
  which is why X12 is developer level.
- `CLAUDE.md:30`: "KITT LINK (`link_monitor`) is not a safety device. Never use it to decide power is
  off." (LIVE says this; keep it.)
- `CLAUDE.md:39-44`: opening a port can reset the board; one owner per port (D-002). Nothing in this
  task opens a port.
- `CLAUDE.md:48-51`: stdlib only; tests before every PR; "Tests must never open real hardware: use
  fakes or demo modes" (D-003).
- `CLAUDE.md:57-60`: `services/data/` (the admin audit log included) "stays on the Pi and never goes in
  git"; made-up names in tests (D-005).
- `CLAUDE.md:72-74`: an approval counts only from the person's own GitHub login or their own
  dashboard row. "A relayed message is not an approval."
- `CLAUDE.md:78-83`: "A merge needs the owner's approval of the PR at its current head; a new push
  needs a new approval." Hardware actions need a yes from the owner or the person at the hardware in
  your session; flashing needs the owner and a saved firmware backup.
- `CLAUDE.md:84-86`: "No power returns to the layout, the test oval or any replacement command station
  until the owner records in `decisions.md` that the cause ... is found and the fix is in place."
  The conditions are D-215 (H6 passed and recorded, Q-011 decided); the ban is in force.
- `CLAUDE.md:90-92`: branch rule; "Never push to `main` or to another task's branch."
- `CLAUDE.md:105-108`: Ron decides KITT LINK version numbers; after a KITT LINK PR merges, add a
  `for-ron` comment with a line on what changed.

From `docs/permission-modes.md` on `main`:

- `:23` (owner answer 2026-12-11, Q9): "detector commissioning in developer mode", "Developer, with a
  strict audit line (X12, D15)".
- `:289` (X12): "Record passive commissioning results ... Developer, logged strict ... a commissioned
  detector is trusted for CLEAR, which lets automation use a block (N11), so it needs the higher level
  and a record".
- `:391-405` (4.3 Audit): one record before it takes effect; if the line cannot be written, the change
  is not made; records include `level`; mode changes and switches go to
  `services/data/admin_audit.jsonl`.

## 3. Files and line ranges to read, in order

All paths at `main` `247f7bf` unless a branch is named. Ranges checked with `git show` on 2026-12-19.

1. `review/phase1-2026-12-19.md` (coordination branch) lines 11-120: the verified record for each
   PR (#89 11-26, #90 28-41, #91 43-56, #92 58-71, #93 73-87, #94 89-105, #95 107-120). The findings
   to fix in #94 are at 92 and 98-104.
2. `review/phase1-integration-plan.md` (coordination) lines 9-14 and 51: merge order and the #94 change.
3. `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` lines 38-57 (backlog, testing plan) and 59-71 (Q1 to
   Q9): the contributor's own plan; Q2 = Q-032, Q4 = Q-034, Q6 = Q-036.
4. `docs/permission-modes.md` lines 11-30 (owner answers 2026-12-11), 289 (X12), 325-345 (4.2
   developer mode), 391-405 (4.3 audit): what X12 requires.
5. `docs/cirkitt-designer.md` lines 593-625 (5.4 Test) and 742-780 (7, safety boundaries and the
   X10 to X12 table): the design the panel follows.
6. `services/pi_services/kitt_admin.py` lines 1-30 (what developer mode is), 115-158 (session state,
   `is_developer`), 323-339 (`audit`, `strict`): the session API to call.
7. `services/pi_services/link_admin.py` lines 40-44, 55-70, 106-118: the current tab gate (D-217
   replaces it under Cirkitt backlog 7; not in this task).
8. `services/pi_services/link_monitor_gui.py` lines 1360-1368, 2615-2623, 3522-3528, 3552-3567:
   `developer_preview`, `dev_view()` (true for `--snapshot-admin`), where the Cirkitt page is built,
   and where `session` lives.
9. On `origin/feature/cirkitt-test`: `services/pi_services/cirkitt_test.py` lines 1-25 (docstring),
   81-90 (`detector_channel`), 252-296 (`change_stage`, the audit write at 289-293);
   `services/pi_services/cirkitt_test_gui.py` lines 1-12, 28-32 (`_who`), 232-290 (audit path, mark
   tested, confirm). Then `git diff origin/feature/cirkitt-live origin/feature/cirkitt-test` for the
   rest of #94 (about 53 KB, 6 files).
10. `git diff origin/main...origin/fix/cirkitt-safe-write` (#95, about 5 KB): small; read it all.
11. For #89 to #93: the PR descriptions and the records in item 1. Read code only where a test fails
    or a record looks wrong; Ron's review already covered the diffs.

Skip: `docs/cirkitt-designer.md` sections 2.x (research), the `.svg` files, `CIRKITT_AUDIT_APPENDIX.md`,
`history/` on the coordination branch, and the review records of other areas.

## 4. Decisions that constrain it

- D-001, D-002, D-003, D-005 (`CLAUDE.md` standing rules).
- D-202 (the Ron section of `CLAUDE.md`, the power ban), D-215 (power returns only after H6 and Q-011).
- D-206 (the EX-CSB1 and the Pi 5 were destroyed; LIVE and Test are only usable on hardware again
  after the new Pi and command station, and the power ban).
- D-213 (BD20 on the red feeder, one per block) and D-203 (separate microcontrollers later): detector
  items and channels will change; `detector_channel()` only knows Mega channels. Not in this task's
  scope; note it as a follow-up in the PR.
- M-01 (6313 cap step 24): relevant only as a note on #92 (section 9).
- M-10 / M-12: only the owner's answers are approvals.
- Owner decision of 2026-12-11 in `docs/permission-modes.md:23` and `:289` (X12, merged on `main`).
- D-217 (Q-034 answered): the Cirkitt tab requires developer mode, replacing `--cirkitt-preview`
  (Cirkitt backlog 7, not this task).
- Q-036 (answered, interim): audit lines in the `kitt_admin` shape `{ts, user, event}` plus fields.
- Merge approvals given to Mom on 2026-12-12 (`cirkitt-designer-pr-89` to `-pr-92`,
  `cirkitt-designer-merge-93-98`) are superseded: `decisions.md`, "Merge approvals given to Mom".

## 5. Overlaps

| What | Files or behaviour | Owner | How to reach |
|---|---|---|---|
| `W-cirkitt-stack-b` (#96, #97, #98, #120) | #96 conflicts with #89 in `cirkitt_model.py` (Place fields) and `cirkitt_edit.py` (`PLACE_FIELDS`); stack A real-file tests read `test-track.toml`, which stack B rewrites | proposed `flowylinds` (same contributor, pending Q-032) | its packet `family/W-cirkitt-stack-b.md`; dashboard card |
| PR #113 and #123 (hardware reference, inventory area) | conflict with #89 in `hardware/parts/README.md`; whichever merges second resolves it | the inventory packet's assignee (Phase 1 plan section 4, Inventory row) | dashboard card, or a `for-ron` comment on #113 |
| KITT LINK PRs #74, #109, #127, #136, #139, #140, #143, #144 | share `cirkitt_gui.py`, `link_monitor_gui.py`, `docs/link-monitor.md`; merge-tree with the stack A tip was clean at review | KITT LINK packet assignees | dashboard card or a `for-ron` PR comment; re-check merge-tree after each merge |
| PR #130 (developer-mode gating, `admin` word) | developer-mode gating in KITT LINK; the #94 fix uses the same session | KITT LINK packet | `for-ron` comment on #130 |
| Contributor backlog 2 and 3 (`T-cirkitt`) | backlog 2 edits the `cirkitt_gui.py:14-15` docstring that #94 also edits; backlog 3 edits `cirkitt_build.py`, which #95 edits | `flowylinds` | do backlog 2's `cirkitt_gui.py` change after #94, or inside the #94 fix; start backlog 3 after #95 merges |
| Contributor backlog 7 (tab gate, D-217) and 10 (audit schema, Q-036) | `link_admin.py`, `link_monitor_gui.py`, `test_link_admin.py`; `kitt_admin.py` | `flowylinds`; `kitt_admin.py` is shared with KITT LINK | do not change the tab gate in this task |
| Inventory chain #104, #132 | `inventory.toml`, `occupancy.toml` shapes the Test draft edits (draft copies only) | inventory packet | dashboard card |

## 6. Branch

- #95 and #89 to #93: no pushes by this task. Ron merges.
- #94: the work is a change to PR #94, which this task owns. While Q-032 is unanswered, commit and push
  to `member/flowylinds/cirkitt-test-x12`, created from `origin/feature/cirkitt-test` after #93 has
  merged and `origin/main` has been merged into it (no PR from this branch). Once the owner allows the
  contributor to change the Mom-era branches (Q-032), fast-forward `feature/cirkitt-test` to it so
  PR #94 keeps its history and review thread. If the owner prefers new PRs, open one from
  `member/flowylinds/cirkitt-test-x12` that says it replaces #94, and Ron closes #94 with the owner's
  yes.
- Update branches by merging (`git merge origin/main`), the way the stack was built. Never force-push.
- Never push to `main`, to any other PR's branch, or to the `coordination` branch except your own
  family file (FAMILY.md step 7).

## 7. Model, effort, token estimate

- Model: Claude Opus 5.5. Effort: high (the #94 change is a safety-adjacent permission gate and audit
  path in KITT LINK's process). Ultracode: off (one focused change plus mechanical checks).
- Token estimate: about 200 KB to read (start-up files about 64 KB: `CLAUDE.md`, `FAMILY.md`, this
  packet, `decisions.md`, `questions.md`, `people.md`; review records about 28 KB; the #94 diff about
  53 KB; #95 about 5 KB; PR descriptions about 20 KB; main code and docs ranges about 30 KB) / 3.5 =
  about 57k tokens, plus about 15k output (code, tests, PR text, reports). Budget about 120k with
  re-reads and six test runs.

## 8. Checkpoint, resume and hardware rules

- Checkpoints: `FAMILY.md` step 7. Checkpoint at least after each stack A PR's check, after the #94
  code change, after tests pass, and before asking the owner anything. Edit only this file on the
  `coordination` branch.
- Resume: `FAMILY.md` step 8.
- Usage reserve: `FAMILY.md` step 2. The contributor's status file (line 103) keeps 20 % of the weekly
  and 7 % of the 5-hour allowance; `people.md` has no reserve recorded for `flowylinds` yet. Ask your
  user which applies and record it on the card.
- Hardware: none in this task. Do not open a serial port, start `mega_feed`, power anything, or run
  KITT LINK against real devices. Test the panel with unit tests and KITT LINK `--demo` or
  `--snapshot` on your own computer. Hardware acceptance of LIVE and Test waits for the new Pi (H3),
  the replacement command station and the end of the power ban (D-215); when it comes, it needs the
  owner or the person at the hardware to say yes in that session.
- On Windows the Cirkitt tests need the POSIX stubs described in the status file (lines 100-102);
  Linux CI is the reference.

## 9. Questions likely to come up

| Question | Answer | Basis |
|---|---|---|
| May I push to the Mom-era PR branches or merge? | Not until the owner answers Q-032. Merging is Ron's, after the owner's approval at the head. | Q-032 (partly answered); `CLAUDE.md:78-79` |
| Do Mom's approvals of 2026-12-12 count? | No. Each PR needs the owner's approval again at its current head. | `decisions.md`, "Merge approvals given to Mom (superseded)" |
| Should the whole Cirkitt tab require developer mode now? | Yes: the owner answered Q-034 (D-217). The tab gate change is Cirkitt backlog 7 (`T-cirkitt`), not this task; do it after #94 or coordinate it on the card. Recording X12 results checks `is_developer()` at the moment of the record either way. | D-217; `docs/permission-modes.md:23, 289` |
| Where does the commissioning audit line go, and in what shape? | `services/data/admin_audit.jsonl` through `AdminSession.audit(..., strict=True)`, `{ts, user, event}` plus fields (item, from, to, evidence, typed owner name, commissioned, `level: "developer"`). Interim: Ron confirms after the Phase 2 review of `kitt_admin.py`. | Q-036 (answered, interim); `docs/permission-modes.md:391-405` |
| How is "confirmed by the owner" recorded? | Record the signed-in developer as `user` and the typed name as "owner, as typed". A typed name is not an approval; the owner's approval of the patch PR is the control. If the owner wants a different record (for example the owner signing in personally), that is an **owner question with no Q-id yet**: raise it as a dashboard request and Ron assigns the id. | `CLAUDE.md:72-74`; M-12 |
| Should a stage change keep working in `--snapshot-admin`? | No. Snapshots are test pictures; use `session.is_developer()`, not `dev_view()`. | `link_monitor_gui.py:2620-2622`; X12 |
| #92's demo builds speed packets for 6313 at step 28, above M-01's cap of 24. Change it? | Not needed for the merge: nothing is sent, so M-01 is not engaged. Do not push to #92 (a push voids the approval); a later small PR may lower the demo step. | `review/phase1-2026-12-19.md:67`; M-01 |
| Is the replacement command station an EX-CSB1 (part file `ex-csb1.toml`, LIVE's `_MA_RE`)? | Not recorded (H3 and Phase 5). Leave the part file and parser as they are; note it in the PR as unverified. Owner question, no Q-id yet. | D-206; `review/phase1-2026-12-19.md:19, 81` |
| Detectors will move to the red feeder, one BD20 per block. Change `detector_channel()`? | Not in this task. Note it as a follow-up. | D-213, D-203 |
| A test fails on `main` too (`test_no_patch_in_any_working_tree`) | Known environment failure when the tree is not a git checkout; check it also fails on `main` and say so. | `review/phase1-2026-12-19.md:14, 21` |

## 10. Report-back

PR #94 description (`FAMILY.md` step 9): what changed (gate on developer mode for stage changes and
`commissioned`; strict audit through the admin audit; `user` from the session; separate audit file
removed); what you tested and how (unit tests named, full suite locally with the platform and any
stubs, CI run id); what you did not verify on real hardware (all of it: no Pi, no command station,
power ban); decisions relied on (D-001, D-003, D-005, X12 at `docs/permission-modes.md:289`, D-217, Q-036
interim); open questions (the owner-confirmation record, D-213 follow-up for detector
channels).

For each of #95 and #89 to #93: a `for-ron` comment with the head SHA, the local merged-tree test
result and the CI state. After each merge of a KITT LINK-visible PR (#90 to #94): a `for-ron` comment
with one line on what changed (`CLAUDE.md:107-108`).

Dashboard card `members/<uid>/tasks/W-cirkitt-stack-a`: status, pct, branch
(`member/flowylinds/cirkitt-test-x12`), pr (the PR now in progress), checkpoint_at, next, model,
effort, tokens_used, tokens_left, reserve_5h, reserve_week.
