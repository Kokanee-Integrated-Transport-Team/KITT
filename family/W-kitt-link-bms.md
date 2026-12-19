# W-kitt-link-bms: KITT LINK packet (BMS System tab, night mode, throttle panels, safe start, EPICAC base)

- Task id: `W-kitt-link-bms`
- Title: KITT LINK: retarget and update #127 (with #100 and #125), #144 night mode to option B, #130 gating, #107 refresh, #102 retarget to `main`
- State: not started. Packet written from the verified Phase 1 records (`review/phase1-2026-12-19.md`, section "KITT LINK app and operations designs") at `main` `247f7bf`.
- Proposed assignee: up for grabs
- Items covered: PR #127 (branch `feature/bms-tab`, head `0e82468`), PR #125 (`feature/bms-model`, `e6c7a0b`), PR #100 (`docs/kitt-link-bms`, `afe17d0`), PR #144 (`feature/night-mode`, `e7e0553`), PR #130 (`docs/kitt-link-throttle-panels`, `01e7b8f`), PR #107 (`feature/safe-start-design`, `0f5605f`), PR #102 (`feature/epicac-beer-order`, `f93f8a1`)
- Last checkpoint: 2026-12-19 19:59 UTC (Joe, round 1; section 11)

## 1. Goal and done means

Bring the five open KITT LINK items in line with `main` and the recorded decisions, so each can go to
the owner for approval at its new head. Nothing here moves hardware; all of it is view-only code or
design documents.

| Item | Change | Done means |
|---|---|---|
| #102 | Retarget the base from `feature/epicac` (merged as `e35e4b9`) to `main`. No textual change is needed. Optional: soften "(decided)" and the Maestro and RS-485 wording in `docs/epicac.md` to point at D-218 (the Maestro is allowed again) and Q-044, and fix its stale I2C address note | PR base is `main`; the diff is the same 6 files; CI `tests` green on the head; for-ron comment says it is ready for the owner's approval |
| #107 | Update `docs/safe-start-design.md`: step 2 is built and merged (PR #124, `eb7c37e`); question 1 is answered (M-09, `docs/lap-test.md:98-99` on `main`); refresh "What happens today (main at f00509c)" for the replacement Pi and CSB1 and the 2026-12-15 fault (D-206), with the power ban (D-215); loco 6313 was on the track and is untested | Doc no longer says "Nothing here is built yet"; remaining owner questions are 2, 3, 4 (645 CV122) and 5; CI green; PR updated |
| #130 | Update `docs/kitt-link-throttle-panels.md`: gate Start drive and the live panel on **developer** mode (main's A4), not admin mode; replace "Typing `sudo` again" with the Console word that re-enters the gating mode (`dev`; `sudo` is an unknown command and has no alias); replace Mom's role (version, reviews) with Ron's process; state that 6313 has not been tested since the fault (D-206) and is not offered in Start drive until the owner decides its retest; name D-215 for the live steps | Design-only PR with the changes; the CLAUDE.md:17 rule change stays an owner question; CI green |
| #144 | Change night mode from option A (drawings stay light) to option B (D-102): dark drawings too, with night versions of the track colours, on the track plan, the System view and Cirkitt; keep occupied, clear and unknown distinguishable; update the doc and tests | Tests cover the night track colours (contrast and separation, as for the status colours); `docs/link-monitor.md` "Night mode" describes option B; the "Owner question" line is removed; CI green |
| #127 | Retarget from `feature/bms-model` to `main` and bring `main` in (merge, no force-push): resolve the conflicts in `docs/link-monitor.md` (tab paragraph) and `tests/unit/test_link_admin.py` (2 hunks) by keeping main's developer-mode tabs; fix `docs/kitt-link-bms.md:181` ("reported to Mom"); mark the Wiring-tab approval as Mom's record (U-10) | #127 against `main` shows the BMS work only; CI green; for-ron request for the core-user vote on the Wiring removal and the owner's Ron-era confirmation; then #100 and #125 can close as superseded (plan section 3) |

Overall done: every PR above has a green CI run on its new head, a PR description per section 10, and
a dashboard card at 100 %. Merging is not part of this task: the owner approves each merge at its
current head, and Ron merges.

## 2. Fundamentals and safety rules that apply

From `CLAUDE.md` on `main` (`247f7bf`):

- `CLAUDE.md:14-15`: "The EX-CSB1 is the only authority for track power and motion. Pi services authorize actions and never actuate motors or servos directly." (D-001)
- `CLAUDE.md:16-17`: "Dry run by default. ... Never add a command path to KITT LINK's viewer process." (D-001). #130 proposes to change this rule; only the owner can.
- `CLAUDE.md:18-19`: "Never enter an occupied block. ... unknown counts as occupied." Night colours must keep occupied and unknown readable.
- `CLAUDE.md:30`: "KITT LINK (`link_monitor`) is not a safety device. Never use it to decide power is off."
- `CLAUDE.md:39-40`: "Opening a port can reset the board. Never open either one casually." (D-002)
- `CLAUDE.md:48-51`: stdlib only; run `python -m unittest discover -s tests -p "test_*.py"` before every PR; "Tests must never open real hardware." (D-003)
- `CLAUDE.md:57-58`: `services/data/` "stays on the Pi and never goes in git". Use made-up names in tests. (D-005)
- `CLAUDE.md:78-83`: "A merge needs the owner's approval of the PR at its current head ... Refactoring or removing code needs a majority vote of core users." The Wiring tab removal in #127 is a removal (D-209: 3 of 4).
- `CLAUDE.md:84-86`: "No power returns to the layout, the test oval or any replacement command station until the owner records in `decisions.md` that the cause of the 2026-12-15 120 V fault is found and the fix is in place." The conditions are now D-215.
- `CLAUDE.md:90-92`: work on `member/<github-login>/<topic>` (existing `feature/*` branches stay valid); "Never push to `main` or to another task's branch."
- `CLAUDE.md:101-108`: "Anything that newly lets KITT LINK or its tools send commands starts a new era. ... Ron decides every version number and makes the tag." Do not tag or make icons. (D-006)

Session rules: dry run by default; never enter an occupied block; IR foul check (unknown = fouled);
one serial-port owner; tests never open hardware; stdlib only; the power ban until D-215 is met;
hardware actions only with a yes in the session doing them; flashing needs the owner and a backup.
This packet needs no hardware action of any kind.

## 3. Files and line ranges to read, in order

All at the heads listed in the header unless marked `main`. Line ranges checked with `git show` on 2026-12-19.

1. `review/phase1-2026-12-19.md` (this branch), lines 584-631, 676-724 and 798-816: the verified records for #100, #125, #127, #144, #102, #130 and #107. Read these instead of re-deriving conflicts.
2. `main:services/pi_services/link_admin.py` lines 34-60: main's TABS, ADMIN_TABS `("users", "roster")`, DEVELOPER_TABS `("test", "cirkitt")` and `visible_tabs`. These are what the #127 merge must keep.
3. `feature/bms-tab:services/pi_services/link_admin.py` lines 32-44: the branch's TABS without `wiring`, TAB_ALIASES, and the old ADMIN_TABS `("test", "users", "roster")` that must not come back.
4. `main:tests/unit/test_link_admin.py` lines 20-40: the tab tests that conflict with the branch.
5. `main:docs/link-monitor.md` lines 18-27 (tab paragraph, the conflict), 219-240 (admin mode, the `admin` word, "it was `sudo` until 2026-12-12") and 252-275 (developer mode, the `dev` word, `admin_token` levels).
6. `main:docs/permission-modes.md` lines 245-266: A3 and A4 (lap and drive are developer actions).
7. `feature/bms-tab:docs/kitt-link-bms.md` lines 170-199: build steps, line 181 (Mom decides the version), line 186 (Wiring removal "owner, 2026-12-12", relayed through Mom).
8. `main:services/pi_services/link_monitor_gui.py` lines 2385-2431 and 3992-3999 (the Wiring tab on `main`), then `feature/bms-tab:services/pi_services/link_monitor_gui.py` lines 2346-2466 (the new System tab). Only these regions; the file is 232 KB.
9. `main:tests/unit/test_link_monitor.py` lines 437-442: VIEWER_MODULES. #125, #127, #136 and #144 all append to this tuple.
10. `feature/night-mode:services/pi_services/link_theme.py` lines 1-30 (option A stated at 6-8), 128-147 (`night_css`, the dimmed-frame canvas at 145-146), 201-223 (contrast and distance helpers to reuse for the track colours).
11. `feature/night-mode:services/pi_services/link_monitor_gui.py` lines 1609-1640: where the theme is applied.
12. `main:services/pi_services/link_plan.py` lines 38-43 and 100-106: the day track colours (`#0000DD` occupied, `#C4C4F4` track, `#7070EA` next block) that need night versions.
13. `feature/night-mode:docs/link-monitor.md` lines 185-202: the Night mode section to rewrite for option B.
14. `docs/kitt-link-throttle-panels:docs/kitt-link-throttle-panels.md` lines 1-15 (Mom references at 4, 7, 14), 140-200 (token and Start drive: admin mode at 147, 162, 170, 195), 205-250 (line 214 "Typing `sudo` again", 4.1 admin gating at 225-228, 4.4 the CLAUDE.md change at 242-246), 275-312 (build plan "each needs Mom's review", owner questions 1 to 9).
15. `feature/safe-start-design:docs/safe-start-design.md` lines 1-60 (status line 3, "main at f00509c" at 13, what the Pi keeps) and 216-235 (order of work, questions 1 to 5).
16. `main:docs/lap-test.md` lines 95-101: the four `<t LOCO 0 1>` strings, owner-approved and built (PR #124).
17. `feature/epicac-beer-order:docs/epicac.md` lines 9-46 (rows, section 1.1 "the Mini Maestro is gone", "(decided)" at 46) and 102 (I2C address note).

Skip: `link_bms.py` and `test_link_bms.py` in full (reviewed, view-only, unchanged by this task),
the SVG mock-up, `beer_signal.py`, the rest of `link_monitor_gui.py`, `docs/link-monitor.md` outside
the ranges above, and `history/`.

## 4. Decisions that constrain it

- D-001, D-002, D-003, D-005: safety, port, code and private-data rules (section 2).
- D-006: version scheme; Ron decides versions. #130's live parts start a new era; Ron numbers it.
- D-102: night mode option B, "dark drawings too, with night track colours". Mom's question text: "(occupied becomes light blue)" (`history/mom-dashboard-2026-12-13.md:28`).
- D-202: `CLAUDE.md` Ron section (rules quoted above).
- D-203: separate microcontrollers approved; the original Mega becomes EPICAC central command eventually (refines #102's "small Mega on USB").
- D-204: turnout interface supports any controller type; IR foul check and point-position sensor for every type.
- D-206: fault cause; loco 6313 was on the track and is untested.
- D-207: CAN turnout nodes; D-001 unchanged.
- D-209: core users 4; a removal needs 3 of 4.
- D-211: v5.5 becomes Stable only after a track check on the new Pi.
- D-215: power returns only after H6 passes and Q-011 is decided.
- M-09: safe restart strings (answers #107 question 1).
- M-10: `admin` and `dev` Console words, no `sudo` alias (built in PRs #115 and #142).
- M-01: drive limits; #130 widens nothing.
- U-10 (unproven): Wiring tab removed, grey stubs. Not a decision.
- D-217 (Q-034): the Cirkitt tab requires developer mode; Cirkitt backlog 7 under `T-cirkitt` makes that change, not this task.
- D-218 (Q-043): the Pololu Maestro is allowed again as a turnout controller type under D-204; supersedes M-03 (wording in #102).
- Open: Q-042, Q-044 (wording in #102).

## 5. Overlaps

| Item | Shares | Owner and how to reach |
|---|---|---|
| #136 Sensors lights, #140 Statistics peaks, #138 Alarms design | `link_monitor_gui.py`, `link_monitor.py`, `docs/link-monitor.md`, `test_link_monitor.py` (VIEWER_MODULES) with #127 and #144 | Ron's merge queue (plan section 1, row 6). If they merge first, take their lines when you bring `main` in. Ask on the dashboard or a `for-ron` comment on your PR |
| #139, #143, #109 (Mega firmware and lights) | files with #127 (review record) | Ron's merge queue and the Mega packets; `for-ron` comment |
| #93 and the Cirkitt stack | `link_monitor_gui.py`, the Cirkitt tab | `flowylinds` (T-cirkitt); Q-032. The Cirkitt tab gate moves to developer mode under D-217 (Cirkitt backlog 7); do not change it here. Reach through Ron |
| #134, #137, #141, #135 | the supervised drive and safe start that #130 and #107 describe | held for the owner (plan section 5). No edits |
| #121, #129 | I2C addresses quoted in #102's doc (0x48-0x4B turnout signal boards) | held for the owner (Q-033, Q-044) |
| #103 and the inventory chain (#132) | the `kitt_tags` registry and inventory items that `link_bms` joins (D-210 prefixes) | `W-track-docs-refresh` (#103) and the inventory packet; dashboard Hand-offs |
| H3 (replace CSB1 and Pi) | the "today" facts in #107 and the USB ids in #102 | owner (D-212); do not guess the new ids |

## 6. Branch

Each PR keeps its own branch, because this packet updates those PRs:

- #127: retarget to `main` (`gh pr edit 127 --base main`), then merge `origin/main` into `feature/bms-tab` and push to `feature/bms-tab`. No rebase and no force-push.
- #144: commits on `feature/night-mode`. #130: commits on `docs/kitt-link-throttle-panels`. #107: commits on `feature/safe-start-design`.
- #102: retarget only (`gh pr edit 102 --base main`). An optional wording commit goes on `feature/epicac-beer-order`.
- If you cannot push to one of these branches, branch `member/<your-github-login>/kitt-link-<topic>` from that PR's head, open a new PR against `main` that says "supersedes #N", and post a `for-ron` comment on #N.

Never push to `main`, to `coordination` except your own family file (FAMILY.md step 7), or to a branch another task owns.

Suggested order: #102, #107, #130 (docs), then #144, then #127 last, because the Wiring removal waits
for a vote and #127 should absorb whatever lands on `main` in the meantime.

## 7. Model, effort and token estimate

- #102, #107, #130 (docs and a retarget): Sonnet, effort medium, `ultracode` off.
- #144 and #127 (GTK code, conflict resolution, tests): Opus, effort high, `ultracode` off. View-only code with no command path; no safety logic, firmware or concurrency.
- One session can do all of it on Opus high if switching models is awkward.
- Estimate about 180k tokens. Basis: startup reading (FAMILY, this packet, decisions, questions, people, CLAUDE.md, about 75 KB) 21k; #127 diff 139 KB plus main ranges about 45 KB, 53k; #144 diff 37 KB plus ranges 15 KB, 15k; #130 doc 25 KB, 7k; #107 doc and lap-test excerpt 16 KB, 5k; #102 doc ranges 15 KB, 4k: reads about 105k. Output (option B colours and tests, conflict fixes, doc edits, 5 PR descriptions) about 25k, plus test runs and re-reads about 50k.

Tests: CI runs Python 3.11 on Linux. The suite imports `fcntl` (through `dccex_serial`), so it does
not run on Windows; use WSL or Linux, or rely on CI and say so in the PR.

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Update this file and your dashboard card at each PR pushed, before the #127 merge from `main`, when context is above 60 %, and within 10 points of your usage reserve.
- Resume: `FAMILY.md` step 8.
- Hardware: none in this packet. Do not run KITT LINK against real ports, do not start a lap or drive, do not power anything. The power ban (D-215) applies. Any screenshot of the GUI uses demo or snapshot modes only.

## 9. Questions likely to come up

| Question | Answer |
|---|---|
| Is the Wiring tab removal approved? | Not yet. U-10 is Mom's report only, and a removal needs a core-user vote (`CLAUDE.md:78-79`, D-209: 3 of 4). Do the retarget and merge anyway; do not change the removal. Post a `for-ron` request for the vote and the owner's Ron-era confirmation. **Owner question, no Q-id yet** (Ron assigns one). |
| Should Test & routes be an admin or developer tab after the #127 merge? | Developer. `main:link_admin.py:39-44` and `docs/permission-modes.md:257-258` (A3, A4, owner 2026-12-12, built in PR #142). |
| Does option B cover the System view and Cirkitt? | Yes. D-102 says "dark drawings too, with night track colours". Do the track plan and Cirkitt in #144. The System view of #127 gets night colours once #127 and #144 meet; whichever merges second adapts. |
| Which exact night colours? | Not decided beyond "occupied becomes light blue" (Mom's question text for D-102). Propose tones that pass the contrast and separation checks in `link_theme.py`, and show them in the PR. Occupied must stay distinct from clear and unknown. |
| May the PR title of #127 keep "owner-approved"? | Change it to say the removal waits for the core vote (`gh pr edit 127 --title ...`). The approval is U-10, unproven. |
| Which version number? | Ron decides (`CLAUDE.md:105`, D-006). Do not tag. After a KITT LINK PR merges, add a `for-ron` comment with one line on what changed (`CLAUDE.md:107-108`). |
| #130: is the CLAUDE.md:17 change approved? | No. It is a safety-rule change only the owner can make. Keep #130 design-only and the question in its section 7 (question 9). **Owner question (SAFETY), no Q-id yet.** |
| #130: which Console word gives the panel back? | `dev`, if the gate is developer mode (`docs/link-monitor.md:257`). `admin` enters admin mode only; `sudo` is unknown (`docs/link-monitor.md:224`, M-10). |
| #130 and #107: may 6313 be offered or tested? | Not until it is retested after the fault (D-206), and no power before D-215 is met. Write that into both docs. Ron's answer R-20 (`review/phase1-owner-questions.md`): 6313 is inspected and its decoder tested in H6 before any drive or lap offers it. |
| #107: which questions remain? | 2 (CHECKED when), 3 (KITT LINK as snapshot writer), 4 (645 CV122: needs a powered programming track, so after D-215), 5 (roster-only checklist line). **Owner questions, no Q-ids yet.** Question 1 is answered (M-09, PR #124). |
| #102: is the Maestro gone, and is the third row RS-485? | The Maestro is allowed again as a controller type (D-218, superseding M-03), so "the Mini Maestro is gone" is out of date. RS-485 or CAN is open (Q-044). "(decided)" for DCC accessory throws is M-02, Mom's record, consistent with the Q-042 default. Mark Q-044 and M-02 as open or Mom-reported if you edit. |
| #102: may EPICAC lights get a write path now? | No. #102 stays read only. A later letter path through `mega_feed` or a USB board is a write path: it needs the owner's yes, goes through the one port owner (D-002), and must not reuse the temperature-bar letters (review record of #102). |
| #102: what is the replacement CSB1's USB id? | Unknown until H3. Do not change the CH340 id; note it as "to confirm on the replacement". |
| Can I close #100 and #125? | No. Closing is in Ron's superseded batch (plan section 3) after #127 is retargeted, with the owner's yes. |

## 10. Report-back

PR description (each PR): what changed; what was tested and how (command, Python version, CI run
link); what was not verified (no GUI run on a real Pi, no hardware); decisions relied on (ids above);
open questions with Q-ids, or "no Q-id yet" with the `for-ron` request link. #127 also lists the
resolved conflict hunks and confirms Test & routes stays a developer tab. #144 shows the night
colour table with contrast values.

Dashboard card `members/<uid>/tasks/W-kitt-link-bms`: status, pct, branch (list the 5), pr (#102,
#107, #130, #144, #127), checkpoint_at, next, model, effort, tokens_used, tokens_left, reserve_5h,
reserve_week. Put each PR's CI state and "ready for owner approval at <head>" in `next`.

## 11. Checkpoint (Joe, round 1, 2026-12-19 19:41 UTC)

Worker `kitt-link-docs` (Sonnet, medium), worktree `KITT-joe-link`. Scope this round: #102, #107, #130 only (#127, #144 not started).

| PR | Branch | Head | CI | State |
|---|---|---|---|---|
| #102 | `feature/epicac-beer-order` | 83e8238 | tests pass | Base `main`; two review rounds of fixes in (round 2 by `track-docs`), huts title made neutral by Joe; for-ron line at head; waits for Ron, then owner approval |
| #107 | `feature/safe-start-design` | 70a0325 | tests pass | Two review rounds of fixes in (round 2 by `track-docs`, CV29 as M-15); for-ron line at head; waits for Ron, then owner approval |
| #130 | `docs/kitt-link-throttle-panels` | 01e7b8f (unchanged) | - | Blocked: the permission classifier denied the worker's doc-edit script twice; waits for the host's decision in that session. Planned edits: developer-mode gate, Console word `dev`, D-223 decided, intent list as #152 (no `watching`), `hello`/`heartbeat` as proposed (Q-065), 6313 untested, D-215 |

Next: #130 after the host decides; then #144 and #127 in a later round.

Round 2 (2026-12-19 19:59 UTC): Ron's batch review (`review/batch-review-2026-12-19.md`) fixes applied; heads above are final for this round.

Round closed 2026-12-19 20:22 UTC without #130; Ron tracks it (blocked on the host's decision about the denied edit in `kitt-link-docs`; planned edits listed above; `hello`/`heartbeat` are Q-065).
