# Open questions

Only Ron writes this file. Each question: id, since, who must answer, what it blocks, and status
(`needs-owner`, `needs-host`, `needs-core`, `needs-vote`, `answered`). **SAFETY** marks a safety-rule
change and **FUNDAMENTALS** a change to the project goal; only the owner decides those. Workers keep
working on other steps while they wait.

## Setup (Ron)

| Id | Since | Who answers | Question | Blocks | Status |
|---|---|---|---|---|---|
| Q-001 | 2026-12-18 | core users | Which account owns the Ron dashboard? Default and provisional: the host account (`matthew-wahl-FLOW`'s), because only the owner account's dashboard clicks reach Ron directly. Ownership cannot be moved later. | dashboard permanence | answered 2026-12-19 by the owner: "matthew-wahl-FLOW for now" (D-201) |
| Q-002 | 2026-12-18 | `matthew-wahl-FLOW` | Add a GitHub ruleset on branch `coordination` that blocks force-push and deletion (Settings → Rules → Rulesets → target `coordination`, enable "Restrict deletions" and "Block force pushes"). | protects Ron's memory | answered 2026-12-19: ruleset 29967026 active (D-205) |
| Q-003 | 2026-12-18 | `matthew-wahl-FLOW` | Confirm C-001, C-002 and D-208, given in Ron's session. | proof | answered 2026-12-19: C-001 and C-002 at 05:51, D-208 at 06:00, by the owner's dashboard row |
| Q-004 | 2026-12-18 | `matthew-wahl-FLOW` | GitHub login of the fifth core user (`pending-login-2`, a placeholder in Ron's brief). | votes, approvals from them | answered 2026-12-19: no fifth core user yet; core is 4, majority 3 (D-209) |
| Q-005 | 2026-12-18 | host | Install a `SessionStart` hook (loads `handoff/ron.md` on startup, resume and compact) and a `PreCompact` hook (forces a checkpoint) for Ron sessions on the host PC? | automatic memory load | answered 2026-12-19: yes (D-220); install pending |
| Q-006 | 2026-12-18 | host | Run a `/loop` check-in about every 20 minutes while Ron's session is open, backing off when nothing moves? | continuous review and answers | answered 2026-12-19: loop started (every 20 minutes, job ebd7c8a2, session-only, expires after 30 days) |
| Q-007 | 2026-12-18 | host | Create the fallback desktop scheduled task (one check-in when no Ron session has updated the heartbeat for 45 minutes)? | coverage when Ron is closed | answered 2026-12-19: yes (D-221); task creation pending |
| Q-008 | 2026-12-18 | host | Install the GitHub CLI on the host PC. | Q-003, PR comments, `for-ron` replies | answered: `gh` 2.108.0 installed 2026-12-18, signed in as `matthew-wahl-FLOW` (admin on KITT); `gh` is now git's credential helper for github.com |
| Q-009 | 2026-12-18 | `matthew-wahl-FLOW` | Mom's "KITT handbook" onboarding guide (https://claude.ai/claude-code/onboard/J3dJbveByiv_) may include her shared memory as of 2026-12-13. Ron's browser is not approved for claude.ai. Open it in Claude Code and save its text to a file for Ron, or approve the site in the browser pane. | recovering Mom's memory | answered 2026-12-19: read after the owner clicked through; saved as `history/mom-handbook-2026-12-12.md`, decisions merged as M-01 to M-17. Mom's full memory files are still only on the NVMe (H1) |

## Safety and power after the fault

| Id | Since | Who answers | Question | Blocks | Status |
|---|---|---|---|---|---|
| Q-010 | 2026-12-17 | `matthew-wahl-FLOW` | **SAFETY.** Record in `decisions.md` that the fix for the 120 V fault is in place. Cause recorded 2026-12-19 (D-206: vacuum wand power contact touched the rail). Still needed: the fix (`family/H2-find-120v-fault.md`, items 1 to 3) and the H6 checks. Until then no power returns to the layout, the test oval or any replacement command station. | all powered work | conditions set 2026-12-19 (D-215): power may return once H6 passes and Q-011 is decided; ban in force until both are recorded |
| Q-011 | 2026-12-17 | `matthew-wahl-FLOW` | **SAFETY.** Add GFCI protection on all supplies and USB isolators on CSB1-to-Pi and Pi-to-Mega (recommended in `BD-FLOW`'s post-incident sessions)? | power return, parts list | on hold: the owner waits for Ron's protection study (2026-12-19 06:25); `family/R-protection-study.md` |
| Q-012 | 2026-12-13 | `matthew-wahl-FLOW` | **MAJOR (Mom era).** Power the enclosure only through certified plug-in products: a switched, breaker-protected power bar on a GFCI outlet, certified supplies (CSA/cUL/cETL), one per job, a fuse on every low-voltage branch; no home-built mains wiring (power option 4). Relevant to Q-010 and Q-011. | enclosure, power return | needs-owner |
| Q-040 | 2026-12-19 | `matthew-wahl-FLOW` | **SAFETY.** (a) Take the vacuum wand and powered brush head with the exposed power contact out of service until it is checked or repaired; it is a shock hazard to people as well as to the layout. (b) Add a cleaning rule: how the track is cleaned (for example no mains-powered tool with exposed contacts on or near the track) and that the layout is disconnected before cleaning. | fix for Q-010 | answered 2026-12-19 in Ron's session: vacuum thrown away; unplug everything when vacuuming (D-208) |
| Q-041 | 2026-12-19 | `matthew-wahl-FLOW` or the person present | Fault facts that decide the current path: one rail or both touched; vacuum plugged in and running; outlet GFCI; any breaker or GFCI trip; anyone touching anything or shocked; the wand's condition now; the Pi power supply make and model. | the protection design (Q-011), Phase 5 | answered 2026-12-19 in Ron's session (complete): probably one rail; vacuum running; outlet GFCI unknown; nothing tripped as far as known; nobody touching anything; wand thrown away; Pi supply is a CanaKit unit (model not given). The HDMI display (AVC VTF-6510, M-16) was connected to the Pi at the time (owner, 2026-12-19). All facts in. |

## Hardware and firmware (Mom era, still open)

| Id | Since | Who answers | Question | Blocks | Status |
|---|---|---|---|---|---|
| Q-013 | 2026-12-13 | `matthew-wahl-FLOW` | Tag prefix for a PCA9685 board that drives servos and lights: `PWM-` for all, `LDRV-` for all, or `LDRV-` for lights and `SRVD-` for servo boards? | PR #103 | answered 2026-12-19: PWM-L- and PWM-S- (D-210) |
| Q-014 | 2026-12-13 | `matthew-wahl-FLOW` | Turn on the Mega's AVR watchdog (PR #143, 2 s) after a bench test that the bootloader survives a watchdog reset? Flashing stays a separate yes. | PR #143 | answered 2026-12-19: yes, after the bench test passes (D-216) |
| Q-015 | 2026-12-15 | `matthew-wahl-FLOW` | Make KITT LINK v5.5 the Stable icon after a track check, instead of v5.4? Now also depends on a replacement Pi and on Q-010. | Stable icon | answered 2026-12-19: yes, after a track check on the new Pi (D-211) |
| Q-016 | 2026-12-13 | `matthew-wahl-FLOW` | Who supervises each human task (by GitHub login)? Mom era: fix the B5/B6 shorts, rewire B1's BD20 and retest, bench and track tests, wire the test table. New: H1 to H4 in `family/`. | human tasks | answered 2026-12-19: the owner supervises all for now (D-212) |

## Proposals from `BD-FLOW`'s post-incident sessions (contradict `main`)

Proposals until the owner decides. Source: `BD-FLOW`'s artifacts (track wiring v13, full-layout wiring
proposal) and PR #147.

| Id | Since | Who answers | Question | Conflicts with | Status |
|---|---|---|---|---|---|
| Q-021 | 2026-12-17 | `matthew-wahl-FLOW` | BD20 detectors on the red feeder, one BD20 per block? | Mom-era task "rewire B1's BD20 (black outside rail through it)"; current wiring docs | answered 2026-12-19: yes (D-213) |
| Q-022 | 2026-12-17 | `matthew-wahl-FLOW` | Double rail gaps at every block boundary? | current track wiring docs | answered 2026-12-19: yes (D-214) |
| Q-023 | 2026-12-17 | `matthew-wahl-FLOW` | Servo turnouts with MCP23017-driven frog relays? | U-01 (PCA9685 in the hut), PR #121 (turnouts by DCC accessory command) | needs-owner, narrowed: the owner said proceed with `BD-FLOW`'s microcontroller proposals (D-203). After Phase 1 reads them, Ron asks only whether this item is in that scope |
| Q-024 | 2026-12-17 | `matthew-wahl-FLOW` | **SAFETY / FUNDAMENTALS.** A CAN bus of turnout nodes on the full layout? | D-001 (CSB1 sole authority for motion), D-007 (all sensor and light work on the Mega) | answered 2026-12-19: yes (D-207); D-001 unchanged, see Q-042 |
| Q-025 | 2026-12-18 | `matthew-wahl-FLOW` | D-007 says one Mega for now. Mom reported a separate lift Mega (U-06) and an EPICAC Mega (U-07). Does D-007 still stand, or has "for now" ended for those two? | PR #105, EPICAC, inventory | answered 2026-12-19: one Mega for now; separate microcontrollers approved; original Mega to EPICAC eventually; proceed with `BD-FLOW`'s microcontroller proposals (D-203) |
| Q-042 | 2026-12-19 | `matthew-wahl-FLOW` | **SAFETY.** With CAN turnout nodes (D-207), does the CSB1 stay the only authority for turnout motion (commands start in EX-RAIL on the CSB1 and reach the nodes over CAN), or may a node or the Pi command a turnout? Ron recorded the first as the default because D-001 was not changed. | CAN node design, PR #121, `BD-FLOW`'s proposals | needs-owner; owner asked 2026-12-19 06:21 whether the CSB1-only model works at full-layout scale (answered in `elaborations/Q-042` and `system-review.md`); note: Mom recorded on 2026-12-12 that the owner chose this model for turnouts (M-02: CSB1 sends DCC accessory commands, the hut decodes them and refuses on IR fouled or unknown); owner asked for risks, mitigation and reliability (2026-12-19), written in `system-review.md` |
| Q-043 | 2026-12-19 | `matthew-wahl-FLOW` | Mom recorded on 2026-12-12 that the Pololu Maestro is "eradicated" and must not be reintroduced (M-03). D-204 (today) says the turnout interface supports any controller type, the Maestro included. Does D-204 bring the Maestro back as an allowed type, or is it excluded? | turnout interface scope, Cirkitt backlog 8 | answered 2026-12-19: Maestro allowed again (D-218) |
| Q-044 | 2026-12-19 | `matthew-wahl-FLOW` | Mom recorded on 2026-12-12 that huts talk to the Pi over RS-485 on daisy-chained Cat5e (M-04). D-207 (today) approves a CAN bus of turnout nodes. Does CAN replace RS-485 for the hut link, or do turnout nodes use CAN alongside the RS-485 hut link? | hut and node design, PRs #121, #128, #132 | needs-owner |
| Q-045 | 2026-12-19 | `matthew-wahl-FLOW` | The Claude Code onboarding link `J3dJbveByiv_` still gives new teammates Mom's 2026-12-12 handbook (Mom, the dead Pi, the old dashboard). Replace it with a short Ron-era guide pointing at the `coordination` branch, or leave it? It is the Flow organisation's shared guide, so it reaches anyone at Flow who gets the link. | onboarding of new contributors | answered 2026-12-19: replace with a Ron guide (D-219); guide pending |

## Repo housekeeping

| Id | Since | Who answers | Question | Blocks | Status |
|---|---|---|---|---|---|
| Q-020 | 2026-12-18 | `matthew-wahl-FLOW` | Approve a PR that replaces the Mom section of `CLAUDE.md` (lines 61-94: Mom's authority, session id, Pi-only paths) with a short Ron section pointing to this branch. PR #150, head `96f2047`. | new sessions follow stale rules | answered: approved and merged 2026-12-19 as `247f7bf` (D-202) |

## From the Cirkitt contributor (`docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md:59-71` at `c456b4b`)

| Id | Cirkitt Q | Who answers | Question | Status and answer |
|---|---|---|---|---|
| Q-031 | Q1 | `matthew-wahl-FLOW` | Confirm Cirkitt scope as written in `docs/cirkitt/CIRKITT_SCOPE.md` | needs-owner |
| Q-032 | Q2 | `matthew-wahl-FLOW` and Ron | May the Cirkitt contributor review, rebase and merge PRs #89 to #98 and #120 (made by Mom-era sessions on the dead Pi)? | partly answered: merges need the owner's approval at each PR's current head and Ron's review; Mom-era approvals do not apply to new heads (see `decisions.md`). Who rebases the stack is set in Ron's Phase 1 plan. Until then, do not modify those branches |
| Q-033 | Q3 | `matthew-wahl-FLOW` | Turnout servo controller: hut Mega + PCA9685, Pololu Maestro, DCC accessory decoder, other | partly answered (D-204); owner chose to wait for the Phase 1 comparison for the default type (2026-12-19 06:54) |
| Q-034 | Q4 | `matthew-wahl-FLOW` | Cirkitt tab gate: keep `--cirkitt-preview` or require developer mode now | answered 2026-12-19: require developer mode now (D-217) |
| Q-035 | Q5 | Ron | Temperature bar: Mega D2 to D11 direct (PR #96) or PCA9685 0x43 | answered: PCA9685 0x43 on the Mega's I2C. Basis: `docs/pi-temp-bar.md:84-88` at `c456b4b`, merged in PR #131 after the owner's row `pi-temp-lights-merge-131` (2026-12-13). PR #96 needs rebasing to match |
| Q-036 | Q6 | Ron | Audit-line schema for `admin_audit.jsonl` | answered (interim) 2026-12-19: use the `kitt_admin` shape `{ts, user, event}` plus fields, as the contributor proposed; Ron confirms after reviewing `kitt_admin.py` (Phase 2) |
| Q-037 | Q7 | Ron | Signal PCA9685s on Pi I2C or Mega I2C | answered: Mega I2C. Basis: D-007; `docs/pi-temp-bar.md:88` lists 0x40/0x41 as signal/light boards on the Mega's I2C. Q-025 may change the number of Megas, not the rule |
| Q-038 | Q8 | Ron | How does the contributor get owner decisions now that Mom and the Pi memory are gone? | answered: `decisions.md` on this branch, and the `answers` rows on Ron's dashboard. Questions go to the dashboard (`members/<uid>/requests/`) and a PR or issue comment tagged `for-ron` |
| Q-039 | Q9 | Ron | JMRI: eliminated, or DecoderPro kept for programming? | answered: DecoderPro stays on the Pi for decoder programming only; no runtime use of JMRI or the WebThrottle. Basis: D-004 (`CLAUDE.md:51-52`, `CLAUDE.md:90-91`) |
