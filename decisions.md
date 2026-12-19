# Decisions

Only Ron writes this file. Each entry: id, date, decider's login, what was decided, and the proof
(a GitHub link, or a dashboard row id with its writer uid). An entry with no proof is not a decision;
those are kept under "Unproven" at the end until the decider confirms them.

Dashboard uid of `matthew-wahl-FLOW`: `u_e0l3Dlyz9f3qWjWbT8TGCA` (see `people.md`).

## Charter

| Id | Date | Decider | What | Proof |
|---|---|---|---|---|
| C-001 | 2026-12-18 | `matthew-wahl-FLOW` | Ron replaces Mom as KITT coordinator under `handoff/ron-charter.md`, with this branch as memory | Given directly in Ron's host session 2026-12-18. Confirmed by the owner's row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-003` version 1 ("Confirmed: C-001 and C-002", 2026-12-19 05:51 UTC, read by Ron then; the same row was overwritten by version 2 at 06:00), writer uid = owner |
| C-002 | 2026-12-18 | `matthew-wahl-FLOW` | The GitHub CLI is a requirement for hosting Ron. A new host's Claude checks for it, installs it if missing (on the host's yes), and has the host sign in | Given directly in Ron's host session ("CLI needs to be a requirement for hosting ron"). Confirmed by the owner's row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-003` version 1 ("Confirmed: C-001 and C-002", 2026-12-19 05:51 UTC, read by Ron then; the same row was overwritten by version 2 at 06:00), writer uid = owner |

## Standing rules on `main` (`CLAUDE.md`)

These were merged to `main` by the owner, so the merged file is the proof. Line numbers are at
`c456b4b`.

| Id | Date | Decider | What | Proof |
|---|---|---|---|---|
| D-001 | before 2026-12-12 | `matthew-wahl-FLOW` | Safety rules: CSB1 sole authority for track power and motion; dry run by default; never enter an occupied block (unknown = occupied); turnout IR foul check (unknown = fouled); debug mode limits; ambiguous sensor state = STOP and alert; live-test staffing; KITT LINK is not a safety device | `CLAUDE.md:11-29` at `c456b4b` |
| D-002 | before 2026-12-12 | `matthew-wahl-FLOW` | One owner per serial port; opening a port can reset the board; a new feature needing a port it does not own is off by default | `CLAUDE.md:31-43` |
| D-003 | before 2026-12-12 | `matthew-wahl-FLOW` | Python services stdlib only; tests before every PR (`python -m unittest discover -s tests -p "test_*.py"`, CI on 3.11); tests never open real hardware | `CLAUDE.md:45-50` |
| D-004 | before 2026-12-12 | `matthew-wahl-FLOW` | JMRI stays on the Pi for DecoderPro programming only; JMRI and EX-WebThrottle are being removed; nothing new may use them | `CLAUDE.md:51-52`, `CLAUDE.md:90-91` |
| D-005 | before 2026-12-12 | `matthew-wahl-FLOW` | `services/data/` never in git; made-up names in tests; no credentials anywhere | `CLAUDE.md:54-59` |
| D-006 | 2026-12-12 | `matthew-wahl-FLOW` | KITT LINK version scheme `vERA.MAJOR` (eras 1 to 4 as listed); a new command path starts a new era; the coordinator decides version numbers and tags | `CLAUDE.md:82-89`. Under C-001 the coordinator part is Ron's |

| D-007 | 2026-12-11 | `matthew-wahl-FLOW` | "ONLY ONE MEGA FOR NOW. ALL SENSOR AND LIGHT STUFF MUST LIVE ON MEGA" | quoted as an owner rule in `docs/pi-temp-bar.md:6-8` and `docs/inventory.md:93-94` at `c456b4b`. Mom's later reports U-06 and U-07 (extra Megas for the lift and EPICAC) conflict with "one Mega for now": `questions.md` Q-025 Updated 2026-12-19 by D-203 |

`CLAUDE.md:61-94` (the Mom section) was replaced by the Ron section in PR #150 (D-202, merged
`247f7bf`). Line numbers in D-001 to D-006 refer to `c456b4b`; the safety, port and code sections did
not move.

## Owner answers on Mom's dashboard (Mom era)

Rows in the shared `answers` collection of https://claude.ai/artifact/7RsDPgijtgSHBCysaAA8Et, whose
write rule was `owner`. Rows from 2026-12-13 also record writer uid `u_e0l3Dlyz9f3qWjWbT8TGCA`. Full
text in `history/mom-dashboard-2026-12-13.md`.

| Id | Date (UTC) | Decider | What | Proof |
|---|---|---|---|---|
| D-101 | 2026-12-13 04:42 | `matthew-wahl-FLOW` | Hut 0 (test-table Mega) stays on USB to the Pi for now; RS-485 later | row `device-inventory-hut0-link`, uid `u_e0l3…TGCA` |
| D-102 | 2026-12-13 04:42 | `matthew-wahl-FLOW` | KITT LINK night mode: option B, dark drawings too, with night track colours | row `kitt-link-app-night-mode`, uid `u_e0l3…TGCA` |
| D-103 | 2026-12-13 04:43 | `matthew-wahl-FLOW` | Statistics: corrections stay out of the busiest hour/day/month peaks | row `people-supervisors-stats-correction`, uid `u_e0l3…TGCA` |
| D-104 | 2026-12-13 04:39 | `matthew-wahl-FLOW` | Throttle test lap (PR #134): first runs staged at steps 24, 36, 48, then 60, timing a lap at each | row `track-laps-throttle-lap-staged`, uid `u_e0l3…TGCA` |
| D-105 | 2026-12-13 04:41 | `matthew-wahl-FLOW` | Street-lamp ends: deferred ("I'll say once the spots are set"); lamps stay off until then | row `block-controller-hut-lamps-ends`, uid `u_e0l3…TGCA` |

### Merge approvals given to Mom (superseded)

These approved merges "after Mom's review", against heads from 2026-12-12 and 12-13. Under the merge
rule in the charter, each open PR needs the owner's approval again at its current head. They are kept
as a record of intent only.

| Row | Date (UTC) | PRs approved | Status on 2026-12-18 |
|---|---|---|---|
| `mega-feed-autostart-merge-74` | 12-12 23:53 | #74 | open |
| `epicac-merge-87-102` | 12-12 23:53 | #87, #102 | #87 merged 12-15 (`e35e4b9`); #102 open, base `feature/epicac` already merged |
| `mega-combined-merge-111-86-109` | 12-12 23:53 | #111, #86, #109 | #111 and #86 merged; #109 open |
| `cirkitt-designer-pr-89` to `-pr-92` | 12-12 20:57 | #89 to #92 | open |
| `cirkitt-designer-merge-93-98` | 12-12 23:54 | #93 to #98, #120 | open |
| `device-inventory-merge-inventory-chain` | 12-13 04:22 | #104, #110, #119, #128, #85, #132 | open |
| `pi-temp-lights-merge-131` | 12-13 04:21 | #131 | merged 2026-12-13 04:39 UTC |
| `block-occupancy-lights-merge-block-lights` | 12-13 04:42 | #117, #118, #133, #139 | open |

## Recorded by Ron (from 2026-12-18)

| Id | Date | Decider | What | Proof |
|---|---|---|---|---|
| D-201 | 2026-12-19 05:14 UTC | `matthew-wahl-FLOW` | The Ron dashboard (https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A) is owned by `matthew-wahl-FLOW`'s account "for now" (Q-001). Ownership cannot be moved; a later change means a new dashboard | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-001` ("matthew-wahl-FLOW for now"), writer uid `u_e0l3Dlyz9f3qWjWbT8TGCA` = owner in `people.md` |
| D-202 | 2026-12-19 05:18 UTC | `matthew-wahl-FLOW` | Merge PR #150: `CLAUDE.md` Mom section replaced by the Ron section, including the standing rule that no power returns to the layout, the test oval or a replacement command station until the owner records the 120 V fault cause and fix (safety-related addition approved with the PR) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/approvals/pr-150-96f2047` (decision approve, head `96f20472b5a99b8e84f59030c76ee4b8960e8635`), writer uid = owner. CI `tests` passed twice on that head. Merged by Ron with `--match-head-commit` 2026-12-19 05:19 UTC as `247f7bf50acd8a523a56a310864245a24246ad23`: https://github.com/matthew-wahl-FLOW/KITT/pull/150 |
| D-203 | 2026-12-19 05:26 UTC | `matthew-wahl-FLOW` | Q-025: (1) for now the one Mega still runs everything, so D-007 holds today; (2) separate microcontrollers are approved, and the original Mega will eventually be assigned solely to EPICAC central command and control; (3) proceed with `BD-FLOW`'s proposals for microcontrollers. Not stated, so not decided: which of `BD-FLOW`'s proposals (3) covers, and whether CAN turnout nodes (Q-024) change the rule that the CSB1 is the only authority for track power and motion (D-001); Ron puts that to the owner after Phase 1 reads the proposals | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-025`, writer uid = owner |
| D-204 | 2026-12-19 05:32 UTC | `matthew-wahl-FLOW` | Q-033: build the turnout interface so any controller type can work (hut Mega + PCA9685, Pololu Maestro, DCC accessory decoder, others). The default type is picked after Phase 1 compares PR #121 with `BD-FLOW`'s proposals. Every type keeps the safety rules: CSB1 sole authority for motion (D-001), IR foul check before any throw (unknown = fouled), a point-position sensor per turnout, nothing moves at power-up. Unblocks Cirkitt backlog task 8 (turnout driver abstraction). U-01 (no Maestro) is not a decision and does not limit this | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-033`, writer uid = owner |
| D-205 | 2026-12-19 05:37 UTC | `matthew-wahl-FLOW` | Q-002: protect the `coordination` branch. Ron created ruleset 29967026 "coordination protection" (active, no bypass, target `refs/heads/coordination`, rules: restrict deletions, block force pushes); `main` is not affected | Owner's comment "do it for me" on Ron dashboard comment thread f73a3ada, after Ron's offer there. Created with `gh api` as `matthew-wahl-FLOW`: https://github.com/matthew-wahl-FLOW/KITT/rules/29967026 |
| D-206 | 2026-12-19 05:42 UTC | `matthew-wahl-FLOW` | **SAFETY.** Cause of the 2026-12-15 fault, owner's account: while vacuuming the track with the handheld wand and powered brush head of a vacuum, a metal piece that powers the wand or brush head touched the rail; a spark at the feeder connection to the CSB1 and burn damage on the board. The CSB1's barrel jack was unplugged; connections were rails to CSB1, CSB1 to Pi (USB), Pi to power bar to wall outlet, Pi to Mega (USB). Loco 6313 was on the track and is untested. **The fix is not recorded, so the power ban stays (Q-010 open).** The current path is not established (Q-041) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-010`, writer uid = owner |
| D-207 | 2026-12-19 05:47 UTC | `matthew-wahl-FLOW` | Q-024: **SAFETY.** A CAN bus of turnout nodes on the full layout is approved. The answer does not change D-001, so D-001 stands: the CSB1 stays the only authority for track power and motion, and turnout commands must originate there and reach the nodes over CAN; a design that lets a node or the Pi command a turnout on its own comes back as a separate safety change (Q-042) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-024` ("yes"), writer uid = owner |
| D-208 | 2026-12-19 | `matthew-wahl-FLOW` | **SAFETY.** Q-040: the vacuum involved in the fault has been thrown away. Cleaning rule: unplug everything when vacuuming. These are fix items 1 and 2 for Q-010; the power ban stays until the owner records the whole fix | Given directly in Ron's host session 2026-12-19. Confirmed by the owner's row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-003` version 2 ("Confirmed: D-208", 2026-12-19 06:00 UTC), writer uid = owner |
| D-209 | 2026-12-19 06:22 UTC | `matthew-wahl-FLOW` | Q-004: no fifth core user yet. Core users are 4 (`matthew-wahl-FLOW`, `BD-FLOW`, `riley316`, `flowylinds`); a refactor or removal needs 3 of 4 | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-004`, writer uid = owner |
| D-210 | 2026-12-19 06:27 UTC | `matthew-wahl-FLOW` | Q-013: PCA9685 tag prefixes "PWM-L- AND PWM-S-". Ron's reading: `PWM-L-` for a board that drives lights, `PWM-S-` for a board that drives servos (PR #103 follow-up) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-013`, writer uid = owner |
| D-211 | 2026-12-19 06:27 UTC | `matthew-wahl-FLOW` | Q-015: KITT LINK v5.5 becomes the Stable icon after a track check on the new Pi (so after H3, and after H2 allows power) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-015`, writer uid = owner |
| D-212 | 2026-12-19 06:28 UTC | `matthew-wahl-FLOW` | Q-016: the owner supervises all human tasks for now (H1 to H6, 3D printing, and the Mom-era hands-on tasks) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-016`, writer uid = owner |
| D-213 | 2026-12-19 06:28 UTC | `matthew-wahl-FLOW` | Q-021: BD20 detectors on the red feeder, one BD20 per block (`BD-FLOW`'s proposal). Supersedes the Mom-era owner fact of 2026-12-11 "only the black wire wraps through the BD20" and the Mom-era task to rewire B1's BD20 on the black rail | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-021`, writer uid = owner |
| D-214 | 2026-12-19 06:28 UTC | `matthew-wahl-FLOW` | Q-022: double rail gaps at every block boundary (`BD-FLOW`'s proposal) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-022`, writer uid = owner |
| D-215 | 2026-12-19 06:48 UTC | `matthew-wahl-FLOW` | **SAFETY.** Q-010: "Power may return once H6 passes and Q-011 is decided." So power returns to the layout, the test oval or a replacement command station only when (1) the H6 checks of everything connected during the fault have passed and are recorded, and (2) the owner has decided Q-011 (GFCI and USB isolation, after Ron's protection study), on top of D-208 (vacuum gone, unplug to vacuum). Until Ron records both conditions as met, the power ban stays. Each power-on still needs the yes of the owner or the person at the hardware in the session doing it | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-010` version 2, writer uid = owner |
| D-216 | 2026-12-19 06:52 UTC | `matthew-wahl-FLOW` | **SAFETY-relevant.** Q-014: turn on the Mega watchdog (PR #143) after the bench test passes on this board. The bench test (wdt_bench) runs on the bench only, with a firmware backup first and the owner's yes in the session doing it | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-014`, writer uid = owner |
| D-217 | 2026-12-19 06:55 UTC | `matthew-wahl-FLOW` | Q-034: the Cirkitt tab requires developer mode now (replaces the `--cirkitt-preview` flag gate; Cirkitt backlog task 7) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-034`, writer uid = owner |
| D-218 | 2026-12-19 06:55 UTC | `matthew-wahl-FLOW` | Q-043: the Pololu Maestro is allowed again as a turnout controller type under D-204. Supersedes M-03 ("eradicated", Mom era) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-043`, writer uid = owner |
| D-219 | 2026-12-19 06:55 UTC | `matthew-wahl-FLOW` | Q-045: replace the Claude Code onboarding guide `J3dJbveByiv_` (Mom's handbook) with a short Ron-era guide pointing at the `coordination` branch | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-045`, writer uid = owner |
| D-220 | 2026-12-19 06:50 UTC | `matthew-wahl-FLOW` | Q-005: install the SessionStart and PreCompact hooks for Ron sessions on the host PC, local to the coordination folder | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-005`, writer uid = owner |
| D-221 | 2026-12-19 06:51 UTC | `matthew-wahl-FLOW` | Q-007: create the fallback desktop scheduled check-in (exits if the lead heartbeat is under 45 minutes old) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-007`, writer uid = owner |
| D-222 | 2026-12-19 07:46 UTC | `matthew-wahl-FLOW` | **SAFETY.** Q-050: "Wait for per-block detection." Two trains running at once kept apart by timing only (PRs #137, #141, developer mode) is not allowed; D-001 ("never enter an occupied block", every mode) stands without exception. Two-train runs wait for per-block detection (D-213, D-214). U-08 (Mom's report of a timing exception) is not confirmed | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-050`, writer uid = owner |
| D-223 | 2026-12-19 07:47 UTC | `matthew-wahl-FLOW` | **SAFETY, MAJOR.** Q-051: "Approve the rule change now." The `CLAUDE.md` rule "never add a command path to KITT LINK's viewer process" changes to allow one-word intents (up, down, stop, finish, estop) from the viewer to the drive process, which keeps the CSB1 port, the caps and the stop sequence (PR #130 design). Starts era v6.0 (Ron numbers it). The `CLAUDE.md` text changes only by a PR the owner approves at its head; nothing runs before D-215 is met and a new Pi is in; M-01 limits unchanged | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-051`, writer uid = owner |
| D-224 | 2026-12-19 07:54 UTC | `matthew-wahl-FLOW` | Q-056: full layout about 100 ft now, with future expansion to about 170 ft. PR #147 (100 ft) and PRs #101 and #122 (170 ft) are brought in line: design for 100 ft, leave room for 170 ft | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-056`, writer uid = owner |
| D-225 | 2026-12-19 07:55 UTC | `matthew-wahl-FLOW` | Q-057: the replacement Pi and CSB1 keep tags `PI-01` and `CSB-01`; CAN turnout nodes and other non-Mega microcontrollers use the prefix `NODE-` (beside D-210's `PWM-L-` and `PWM-S-`). PR #103 follow-up | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-057`, writer uid = owner |
| D-228 | 2026-12-19 06:49 UTC (recorded 18:40) | `matthew-wahl-FLOW` | **SAFETY.** Q-042: "CSB1 stays the only authority." With CAN turnout nodes (D-207), turnout commands start in EX-RAIL on the CSB1 and reach the nodes (DCC accessory packets or a CSB1-side bridge); no node and no Pi service commands a turnout on its own. CAN carries feedback (point position, IR foul state, node health). D-001 unchanged. Matches M-02 | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-042` version 3, writer uid = owner. Missed at the 07:xx check-ins and recorded late |
| D-229 | 2026-12-19 06:29 UTC (recorded 18:40) | `matthew-wahl-FLOW` | Q-031: accept the Cirkitt scope as written in `docs/cirkitt/CIRKITT_SCOPE.md` (at `c456b4b`) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-031`, writer uid = owner. Recorded late |
| D-230 | 2026-12-19 06:30 UTC (recorded 18:40) | `matthew-wahl-FLOW` | Q-032: "No, Ron's Phase 1 plan decides." The Cirkitt contributor does not take over PRs #89 to #98 and #120; Ron decides who updates and in what order. Ron's decision (charter: order and assignment of work): Ron updates those branches by merging `main` (no rebase, no force-push), one PR at a time in plan order, tells `flowylinds` on each PR, and each new head needs the owner's approval as usual | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-032` version 2, writer uid = owner. Recorded late; this morning Ron wrongly held #95 and #90 on Q-032 as if unanswered |
| D-231 | 2026-12-19 19:15 UTC | `matthew-wahl-FLOW` | How Ron writes (charter section 12): methodical, detailed and calm; start from the big picture (what an item touches, how it affects other work, what that means, how to avoid it); communicate early and proactively | Given directly in Ron's host session 2026-12-19. To confirm with a dashboard row (Q-063), as C-001 was |
| D-232 | 2026-12-19 19:28 UTC | `matthew-wahl-FLOW` | Q-064: "A: finish Phase 1" first. Phase 2 (line-by-line review of `main`) starts after the mergeable Phase 1 PRs are on `main`; Ron gives the Phase 2 estimate then. Meanwhile Joe prepares the PRs that need changes, Ron delivers the Q-033 comparison, and the safety-path review (option C) follows once the Mega and KITT LINK merges land | Given directly in Ron's host session (reply to the Q-064 question box). To confirm with the owner's row on Q-064 |
| D-233 | 2026-12-19 20:44 UTC | `matthew-wahl-FLOW` | Q-062: option 4 for tonight's batch. The merge rule stays: after each merge Ron updates the next approved PR by merging `main` into it (no rebase, no force-push), waits for CI, and puts the new head to the owner in one short line (PR number and head); the owner approves each head. One merge at a time with `--match-head-commit`, in this order: #103, #99, #101, #102, #107, #113, #123 (retarget to `main` after #113), #132 (when its last commit is checked), then the earlier approvals now behind `main`: #74, #136, #138, #140, #146, #148, #152 | Given directly in Ron's host session (owner's written instructions, item 1). To confirm with a dashboard row (Q-066) |
| D-234 | 2026-12-19 20:44 UTC | `matthew-wahl-FLOW` | Merges move to the GitHub merge queue, replacing the refresh-and-reapprove loop. Ron first writes a short plan: the repository and branch-protection settings to change on `main`, the CI change so the `tests` check also runs for `merge_group` builds, and how the owner approves (a GitHub PR review from the owner's own login). The charter's merge rule and the `CLAUDE.md` wording change through a PR the owner approves. No GitHub setting changes until the owner says yes to the plan (the owner may make the change). Once on: the owner approves each PR once, Ron adds approved PRs to the queue, GitHub tests each with `main` and merges in order. Strict up-to-date protection stays | Given directly in Ron's host session (item 2a). To confirm with a dashboard row (Q-066). Plan: `review/merge-queue-plan-2026-12-19.md` |
| D-235 | 2026-12-19 20:44 UTC | `matthew-wahl-FLOW` | Bundle documentation PRs: Joe and the workers group related documentation and record changes into one PR per area (for example track docs, hardware reference, KITT LINK designs). Code, firmware, anything that touches a serial port, the drive or dispatch paths, autostart services, `CLAUDE.md` or a SAFETY item stays in its own small PR. Written into `FAMILY.md` and Joe's brief | Given directly in Ron's host session (item 2b). To confirm with a dashboard row (Q-066) |
| D-236 | 2026-12-19 20:44 UTC | `matthew-wahl-FLOW` | Keep few PRs open: aim for 5 or fewer open PRs per area; merge or close each within a few days of it being ready; before opening a new PR in an area at the limit, finish or close an older one there. The PR map shows the open count per area and flags any PR ready but unmerged for more than 3 days | Given directly in Ron's host session (item 2c). To confirm with a dashboard row (Q-066) |
| D-240 | 2026-12-19 21:13 UTC | `matthew-wahl-FLOW` | Organization `Kokanee-Integrated-Transport-Team` settings: (1) members cannot create repositories (public and private both off; done by Ron 21:14, confirmed by the API); (2) two-factor authentication required for everyone. (2) cannot be set yet: GitHub requires two-factor on the owner's own account first. Turning it on removes outside collaborators without two-factor and blocks members without it, so Ron turns it on only after the owner's account has two-factor and the three core users have it (checked after they join) | Given directly in Ron's host session ("1. off. 2. required.") |
| D-239 | 2026-12-19 21:13 UTC | `matthew-wahl-FLOW` | When Ron starts a fresh lead session, the old session tells the user it is retired and points to the new session; it takes no large instructions, but answers questions about the handover and may send the new lead corrections or additions from its full context. Charter section 10 | Given directly in Ron's host session. To confirm with a dashboard row (Q-066) |
| D-238 | 2026-12-19 21:11 UTC | `matthew-wahl-FLOW` | Standing rule: the lead Ron hands over to a fresh Ron session whenever it sees fit, without asking first ("always do this", on the earlier go "hand over to a fresh ron when you see fit"). Ron checkpoints and pushes first, stops its own loop, starts the fresh session in the coordination folder, and tells the owner in one line. Charter section 10 | Given directly in Ron's host session. To confirm with a dashboard row (Q-066) |
| D-237 | 2026-12-19 21:05 UTC | `matthew-wahl-FLOW` | Merge queue route (D-234): the merge queue is not offered on user-owned KITT, so KITT moves to a free GitHub organization (Route B in `review/merge-queue-plan-2026-12-19.md`), after tonight's batch (D-233). Each step (creating the organization with its name, the GitHub CLI approval, the transfer, any invitation) still needs the owner's explicit go at the time. A second organization owner from the core users will be added later, not yet | Given directly in Ron's host session ("yes after batch"; "this will happen just not yet"). To confirm with a dashboard row (Q-066) |
| D-227 | 2026-12-19 18:17 UTC | `matthew-wahl-FLOW` | Merge PR #117 (block occupancy lights, Pi side) | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/approvals/pr-117-2101fa4` (approve, head `2101fa4ff74928988d4f8e6a097dfbad4d55e301`), writer uid = owner. CI `tests` passed twice on that head; up to date with `main`. Merged by Ron with `--match-head-commit` 2026-12-19 18:25 UTC as `187c13bd5143995ebf4a75b5adc73c6024aa21b7`: https://github.com/matthew-wahl-FLOW/KITT/pull/117 |
| D-226 | 2026-12-19 07:56 UTC | `matthew-wahl-FLOW` | Q-060: close PRs #85, #100, #104, #106, #110 and #119 as the Phase 1 review recommends (#85, #104, #110, #119 contained in #132; #100 in #127; #106 contradicts D-213 and D-214). The owner's 07:21 to 07:22 approvals of those PRs are superseded. Branches are kept | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-060`, writer uid = owner |

## Votes (charter section 7)

A refactor or removal passes with 3 of 4 core users (D-209). Each vote is from the voter's own login or own `members/<uid>/` row.

| Id | Proposal | Voter | Vote | Date (UTC) | Proof | Tally |
|---|---|---|---|---|---|---|
| V-001 | Q-058: remove KITT LINK's Wiring tab (PR #127; the System tab replaces it) | `matthew-wahl-FLOW` | yes (also confirms U-10) | 2026-12-19 07:50 | Ron dashboard row `members/u_e0l3Dlyz9f3qWjWbT8TGCA/answers/Q-058` ("Remove it (vote yes)"), writer uid = owner | 1 of 3 needed; `BD-FLOW`, `riley316`, `flowylinds` not yet voted. Vote issue https://github.com/matthew-wahl-FLOW/KITT/issues/151 (opened by Ron 2026-12-19 on the owner's go) |

## From Mom's memory (handbook of 2026-12-12)

Owner statements Mom quoted in her shared memory, copied from `history/mom-handbook-2026-12-12.md`
(read 2026-12-19). They are Mom's records, not proof. Rule Ron applies: a **restriction** recorded
here stays in force until the owner lifts it (safe by default); a **relaxation or design choice**
counts only once the owner confirms it, or where it is already merged on `main`. Later decisions in
this file win; conflicts are listed in `questions.md`.

| Id | Mom's date | Kind | What Mom recorded | Status |
|---|---|---|---|---|
| M-01 | 2026-12-11 | restriction | Supervised drive limits: test track only; loco 6313 forward only, cap step 24; loco 645 cap step 60 (notches of 4); reverse only with a separate approval and only at speed 0; no widening (more locos, higher cap, reverse, full layout, remote access) without a new owner approval | in force |
| M-02 | 2026-12-12 | design | Turnouts by DCC accessory command: the CSB1 sends accessory commands on the track; each hut's Arduino decodes them (optocoupler + NmraDcc), checks its own IR foul sensor and moves its servo; it refuses if IR is fouled or unknown; reports its real position, which KITT trusts over the command sent; works with the Pi offline; hut accessory addresses start at 200 (hut 0 = 200, T1 to T4 = subs 0 to 3); any CSB1 turnout or accessory config change needs the owner's yes | matches the recorded default for Q-042 (CSB1 stays the authority) |
| M-03 | 2026-12-12 | design | "Drop the Mini Maestro from the design entirely", later "the maestro is eradicated": no Maestro in any design; servos from the Mega via a PCA9685 at 50 Hz with the IR foul check on the Mega | superseded by D-218 (Maestro allowed again) |
| M-04 | 2026-12-12 | design | Huts talk to the Pi over RS-485 on Cat5e, daisy-chained, terminated at both ends; 12 V to each hut on a separate pair; the Pi polls each hut by id | overlaps D-207 (CAN turnout nodes): Q-044 |
| M-05 | 2026-12-12 | restriction (technical) | A hut Mega's RS-485 transceiver goes on Serial1, 2 or 3, never Serial0: the stk500v2 bootloader listens on Serial0 and would stick on bus traffic after a brownout | in force; applies equally to any bus transceiver (CAN included) |
| M-06 | 2026-12-12 | design | Working setup stays one Mega (hut 0); six huts H1 to H6 are the next stage; designs advance without breaking the one-Mega setup | consistent with D-203 |
| M-07 | 2026-12-12 | design | When the huts come, keep a small Mega on USB in the enclosure for EPICAC, the Pi temperature bar and the track-power lamp | refined by D-203 (the original Mega becomes EPICAC central command eventually) |
| M-08 | 2026-12-12 | design | Every Arduino gets its own supply; USB for data only, on the same power bar as the CSB1; LED drivers and servos on their own 5 V supply; buying is confirm-first; the physical swap needs the owner's yes | confirms U-02 with a quote; still unproven |
| M-09 | 2026-12-12 | restriction | Safe restart: every roster loco set to speed 0 (`<t 6313 0 1>`, `<t 3176 0 1>`, `<t 645 0 1>`, `<t 688 0 1>`) with track power off before power-up, each confirmed; only a typed ON powers the track; nothing resumes on its own | in force |
| M-10 | 2026-12-10 to 12 | mixed | Permission modes: Normal < Admin < Developer; e-stop, stop sequence, power-off on fault, deadman and audit stay on in every mode; Console words `admin` and `dev` (no `sudo` alias); developer switches X13 (drive into an occupied block by hand) and X14 (throw without IR check) need the Pi password and never apply to anything automatic; multi-lap in developer mode may rely on timing on the test track only | the parts built in PRs 115 and 142 are on `main`; the rest unproven |
| M-11 | 2026-12-10 to 11 | design | Roster: 6313 = beer train 1, CEFX 3176 = beer train 2, BC Rail 645 and 688 = freight. Priority beer > freight > passenger; a beer train off delivery ranks as freight. Never enter an occupied block (automatic: absolute). Max 24 beers per order; partial orders and restock rules | unproven; "never enter an occupied block" is also D-001 |
| M-12 | 2026-12-12 | restriction | Only the owner's answers are approvals unless the owner designates members or topics | in force; compatible with the charter's proof rule |
| M-13 | 2026-12-11 | restriction | `main` is branch-protected ("take the necessary protections based on best practice") | in force |
| M-14 | 2026-12-12 | design | Trackside signals follow the CROR Signal Rules chart (a third-party PDF on the Pi's desktop: read it, never commit it); block occupancy lights stay status lights for people, separate from CROR signals | unproven |
| M-15 | 2026-12-11 to 12 | facts | Decoders: 645 is an ESU LokPilot 5 ("remember current speed", CV122, should be turned off); 6313 is a Tsunami2 (CV29=34 approved). B5 shorts with T3 and T4 closed and B6 with both thrown: not confirmed fixed | open safety item (B5/B6) |
| M-16 | 2026-12-12 | facts | Pi peripherals (read-only survey): an HDMI display AVC VTF-6510, one Genesys USB hub, the Mega and the CSB1 (CH340) direct on the Pi, a BIWIN 512 GB NVMe | relevant to the fault path: Q-041 |
| M-17 | 2026-12-11 | facts | The Mega's firmware before `kitt_mega` is backed up on the Pi at `~/firmware-backups/mega-2026-12-12-before-kitt_mega.hex` | on the NVMe (H1) |

## Unproven (Mom's reports of owner decisions, no owner-written row)

Mom's family records say the owner decided these. There is no owner-written row or GitHub link, so
they are not decisions until the owner confirms. Workers treat them as likely, not settled. Source:
`history/mom-dashboard-2026-12-13.md`.

| Id | What Mom reported | Mom record |
|---|---|---|
| U-01 | No Pololu Maestro; servo work moved to the hut turnout design (PCA9685 pulses only, point-position sensor per turnout) | `servos-turnouts` |
| U-02 | Every Arduino gets its own supply; USB for data only; Arduino supplies on the CSB1's power bar; LED drivers and servos on their own 5 V supply | `task-arduino-power` |
| U-03 | Hut-0 pin map approved (DCC in D2, IR emitters D23, temperature bar on PCA9685 0x43, servo board 0x42 reserved, RS-485 pins free) | `device-inventory`, `pi-temp-lights` |
| U-04 | Equipment tag prefixes approved; no Maestro tag; huts HUT-01..06; test-table Mega MEGA-01; colour letter G decided | `equipment-tags` |
| U-05 | Enclosure status panel approved (one 114 mm square, equal lights, dividers, track power top right) | `control-enclosure` |
| U-06 | Track lift gets its own Mega (RS-485 on Serial1, own 9 V supply, polled by the Pi) | `track-lift`. Separate microcontrollers approved by D-203; the lift controller's design follows `BD-FLOW`'s proposals |
| U-07 | The enclosure keeps a small USB Mega for EPICAC | `epicac`. Superseded by D-203: the original Mega becomes EPICAC central command and control, eventually |
| U-08 | Developer mode may separate trains by timing on the test track (off by default, logged); no `sudo` alias | `admin-dev-modes`, `track-laps` |
| U-09 | Throttle lap may use any roster loco up to step 60 | `track-laps` |
| U-10 | KITT LINK System view: grey stubs for hidden items; Wiring tab removed | `kitt-link-app` |
| U-11 | Street lamps: Creston sun times at the beer-loading end, Vancouver at the unloading end | `block-controller-hut` |
| U-12 | KITT LINK v5.5 = PRs #115 and #142, merged and tagged 2026-12-15 (the tag exists: `kitt-link-v5.5`) | `mom` |
