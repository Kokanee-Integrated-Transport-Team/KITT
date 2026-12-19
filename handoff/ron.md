# Ron checkpoint

Rewritten at every checkpoint. A fresh Ron reads this after `README.md` and `MEMORY.md`.

- **Last checkpoint:** 2026-12-19 07:35 UTC. Phase 0 and Phase 1 done. Handover: the first Ron session (started outside this folder, context 83 %) hands the lead to a fresh Ron session started in this folder, which has the hooks (D-220). The new session re-creates the 20-minute check-in loop.
- **Dashboard:** https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A ("KITT Control Room (Ron)", version 4, checked live in the browser pane 2026-12-19 (it can view and screenshot claude.ai pages, not click), owner `matthew-wahl-FLOW`'s account, provisional per Q-001). Rules in force match the charter exactly; checked as `view` (reads nothing) and `interact` (reads, cannot write shared state).
- **Mom's dashboard:** https://claude.ai/artifact/7RsDPgijtgSHBCysaAA8Et, history only. Never write to it.
- **Lead session:** host `matthew-wahl-FLOW`'s desktop app (Windows), first Ron session. Heartbeat written at seeding; no check-in loop yet (Q-006).
- **Model / effort:** Opus 5.5, low effort setting, ultracode on for the session. No change proposed yet.
- **Local paths on the host PC:** clone `%USERPROFILE%\Ron\KITT`, this worktree `%USERPROFILE%\Ron\KITT-coordination`. Dashboard page source and seed scripts are in the session's temporary folders; the page can be re-read with the Artifact `read` action.
- **Host tooling:** GitHub CLI 2.108.0 (`C:/Program Files/GitHub CLI/gh.exe`), signed in as `matthew-wahl-FLOW`; it is also git's credential helper for github.com. The built-in browser is not approved for claude.ai.

## Facts checked 2026-12-18

- `main` HEAD `c456b4b` (merge of PR #149, Cirkitt audit, 2026-12-18). Only #149 landed since `e35e4b9`.
- 53 open PRs: 50 by `matthew-wahl-FLOW` (Mom-era sessions), 3 by `BD-FLOW` (#146, #147, #148). #148 means H5 is done.
- `feature/bos1-rfid-housing` at `0ea84d9`, no PR.
- 24 `kitt-link-v*` tags, latest `kitt-link-v5.5`.
- Merged since Mom's last snapshot: #86, #111, #131 (12-13), #87, #142, #145 (12-15), #149 (12-18).
- Mom's dashboard database read in full and frozen into `history/mom-dashboard-2026-12-13.md`. Its `requests`, `assignments`, `members` and `authorisations` collections are empty.

## Done (Phase 0)

1. Read `CLAUDE.md`, `README.md`, `docs/SAFETY.md`, `docs/README.md` at `c456b4b`; Mom's database and page source in full.
2. Created this branch with the section 5 files, seeded from the charter and Mom's database.
3. Built and published the Ron dashboard (Flow branded, light theme). Seeded 93 records: 14 tasks (H1 to H5 human tasks on top, 3 contributor tasks, 6 Mom-era up-for-grabs items), 31 questions, Ron's answers to Cirkitt Q5/Q7/Q8/Q9, 53 open PRs with Mom-era notes, 37 Mom-era sessions, shopping, usage, people, heartbeat.

## Waiting

- Host to share the dashboard as **Contributor** (never Editor) with `BD-FLOW`, `riley316`, `flowylinds`, `pending-login-2`.
- Host to send core users the "how to reach Ron" message (drafted in the session, not sent).
- Host answers on Q-002 (ruleset), Q-005 to Q-008 (hooks, loop, fallback task, GitHub CLI).

## Next step

1. Done: PR #150 merged 2026-12-19 as `247f7bf` (D-202). Follow-ups listed in its description: `docs/cirkitt-designer.md:810` and `docs/permission-modes.md:468-469` still mention sending Mom the PR number; audit F064 (launcher template points at the main checkout).
2. Phase 1 (integrate the uncoordinated work): estimate given to the host 2026-12-19 (see token log), waiting for the go-ahead. Measured on `247f7bf`: 53 open PRs (about 10.9 MB of own diff, of which 8.7 MB is #122's CAD files) and 10 branches ahead of `main` with no PR (about 7 MB, of which 6.2 MB is `feature/bos-1` and `feature/bos1-rfid-housing`, mostly CAD). New since the brief: `feature/bos-1` (13 commits, 210 files, 2026-12-18), `feature/bos1-rfid-housing` now 2 commits and 151 files (2026-12-18), `feature/test-track-sensor-design` (1 commit, 2026-12-16). Text to read is about 2.8 MB.
3. Each check-in: `git fetch`, `git log origin/coordination` (flag commits to Ron-only files not by Ron), read new `members/` rows (answers, approvals, ballots, task reports, and `requests/elaborate-*`, answered in `elaborations/<question-id>`), review new pushes, update heartbeat and `meta/usage`.

Dashboard version 3 (2026-12-19): every open question has clickable options plus free text; an "Ask Ron to explain" button; Ron's note and explanation shown on the card; resolved questions, done tasks and answered requests shrink to one line behind a "Show resolved" toggle.

Dashboard version 8 (2026-12-19 08:08, Ron's second lead session, on the owner's request "I'd like things to disappear on minimize when I answer them"): a question leaves the open list as soon as the viewer answers it (or the owner, for owner questions) and shows in the hidden "answered" block with "Ron records it at the next check-in"; Ron re-opens one by setting `reask_at` on the question later than that answer. A PR the owner approved at its current head moves to a hidden "approved" block; a proposal the viewer voted on moves to "voted or closed". Questions with `multi: true` take several picks plus a note, saved as one answer joined with " | " (Q-046, Q-059 so far). Vote rows: `yes`/`no` may be numbers or lists. Inline script syntax-checked in the browser pane; not checked on the live rendered page (the pane is not signed in to claude.ai). Rules in force unchanged.

08:09: drafted `ONBOARDING.md` (D-219) and `handoff/reach-ron-message.md`; `FAMILY.md` step 5 now names D-215's conditions. Upload of the guide waits on Q-061 (multi-pick, also asks about Contributor sharing and the message). Next from item 4: a Phase 2 estimate only when the owner asks.
08:10: PR #152 opened (branch `member/matthew-wahl-FLOW/claude-md-viewer-intents`, head `d943f2c`, worktree `%USERPROFILE%\Ron\KITT-claude-md`): the `CLAUDE.md:16-21` rule text for D-223. CI pending; waits for the owner's approval at its head. Dashboard `meta/prs` updated (version 8): six closed PRs removed, #152 added, #74 marked ready, #90 and #95 marked hold (Q-032).
08:21 check-in: no new rows, commits or votes on #151. #152 is `CLEAN`, CI passed twice; waits for approval at `d943f2c`. Corrected three stamps written earlier this hour (08:30, 08:40, 08:50 were ahead of the clock; actual 08:08 to 08:10). Lesson: read the clock before writing a time.
08:41, 09:01, 09:21 check-ins: nothing new. 09:21: backed off (Q-006 allows it) from cron job `1e43f873` (every 20 minutes) to job `dfd139c9` (`11,41 * * * *`, runs about :24 and :54 UTC with the scheduler's offset), same prompt. When any new row, commit, PR change or vote appears, replace it with a 20-minute job again. 30 minutes keeps the heartbeat under the 45-minute takeover rule.
09:54 to 17:54 check-ins: nothing new. 18:24 check-in: owner approval rows 18:17 to 18:24 (writer uid = owner) for #74 `849f3c4`, #117 `2101fa4`, #136 `f98e628`, #138 `96b52e5`, #140 `b9f986c`, #146 `e572d24`, #148 `2452410`, #152 `d943f2c`, #139 `df11b7b`, #130 `01e7b8f`. Merged #117 (plan order; D-227, `187c13b`). GitHub then refused #74 as behind (`main` protection: strict up-to-date, CI `tests` required, admins enforced); the other six are behind too. Held all seven on new Q-062 (how approved PRs land under strict; Ron advises option 1, approval carries over a clean merge of `main`). Held #139 (plan section 2: rebuild after #109 and #117) and #130 (review changes, packet W-kitt-link-bms). Loop back to every 20 minutes: cron job `349d6fb6` replaced `dfd139c9`. 18:42 check-in: owner row `approvals/pr-127-0e82468` (18:24:43, writer uid = owner, at #127's current head). Held: the Wiring-tab removal needs 3 of 4 core users (V-001, 1 yes so far, issue #151), #127 is stacked on #125 (base `feature/bms-model`) and conflicts with `main` in 2 files. Lesson from today: at each check-in also compare all owner answer rows with what is recorded, not only rows newer than the last check (four were missed this morning, recorded at 18:40 as D-228 to D-230). 18:55: owner asked for a PR chart with Ron's recommendation for every open PR (risk if done and if not), following merge and version-control best practice. Done: facts script (`git merge-tree` over all 47 PRs: only #127 conflicts with main, 45 conflicting PR pairs), workflow `wf_1afb804b-fcb` (4 writers + 4 adversarial verifiers, 39 corrections), dashboard version 9 with a "PR map" panel (swimlanes by area, columns by what must happen first, dependency arrows, conflicts on click, detail card with risks, recommended order) and the recommendation inside each merge-queue row; data in `meta/prmap`; record in `review/pr-map-2026-12-19.md`. Q-059 now also offers closing #137 and #141 (D-222). Also found and recorded four owner answers missed this morning (D-228 to D-230, Q-033) and unhid Q-011 (`reask_at`). 19:02: owner reported the merge queue, tasks and other panels blank on v9. Every renderer passed locally with a full copy of the live data, so the likely cause was the single 81 KB `meta/prmap` record. Fixed in dashboard v10: `meta/prmap` is now a 3 KB header (practice, order, updated, main) and each PR is its own record in collection `prmap` (`pr-<n>`, at most 1.6 KB). Keep every dashboard record small (under about 30 KB; `meta/prs` is 33 KB and worked). Owner confirmed 2026-12-19 that v10 loads. v11 (19:12): the PR map fits the panel width by default (no sideways scroll), with −, Fit and + zoom buttons; the heartbeat card names the one background task (the 20-minute check-in loop, cron job `349d6fb6`). To refresh the map after merges: rerun the scratchpad scripts `prfacts.py`, `mkctx.py`, `assemble.py` (or edit `meta/prmap`). Not done: KITT LINK version decision for #117 (Ron decides; no Pi to tag a run worktree on).

Owner's standing instruction (2026-12-19, in Ron's session): Ron works unsupervised for the foreseeable future on anything that needs no answer; uses multi-answer questions where several answers apply and it is cheap.

Dashboard version 4 (2026-12-19): theme switch (system, light, dark). Light mode keeps the Flow logo. Dark mode has a dark header and a blue neon FLOW sign in place of the logo, with no Flow Engineering reference. The owner decided 2026-12-19, in Ron's session, that the page is not a Flow-branded page for the Flow artifact brand gate, so it has `<meta name="flow-brand" content="exempt">`. Keep that tag on later versions; the gate refuses any dark theme without it.

## Token log

| Task | Estimate | Actual | Note |
|---|---|---|---|
| Phase 0 whole | 300k | about 370k session context at the end of seeding; 5-hour window 0 % to 3 %, weekly 1 % to 2 % | Reading Mom's page in full (about 30k) and writing the dashboard (about 25k output) were as planned; the seed script saved retyping about 60 KB |
| Phase 1, option A (two workflows) | about 2.2M (range 1.8M to 2.8M) | not run | Workflow 1: script pre-pass, 6 cluster reviewers, 3 adversarial verifiers (about 1.4M). Workflow 2: integration plan, 6 packet writers, completeness critic (about 0.6M). Ron's own handling about 0.15M |
| Phase 1, option A, actual | 2.2M | about 3.8M subagent tokens (Workflow 1: 2.0M; Workflow 2: 1.77M) plus Ron's own handling | Workflow 2 was 2.7 times its estimate: packet writers read far more of the code than planned. 5-hour window 14 % to about 50 %, weekly 3 % to about 9 % |
| R-protection-study | about 250k (range 180k to 400k) | about 60k of new session context (session 160k to 218k); 5-hour window 48 % to 49 % | Far under: the Phase 1 records, `POWER.md` and H2 already held the analysis, and 6 standard web searches covered parts and prices. Owner's go 2026-12-19 07:40 UTC |
| PR map and per-PR recommendations | not estimated in advance (owner's direct request, ultracode on) | workflow 1.26M subagent tokens (8 agents, 9 minutes) plus about 150k of Ron's context; weekly 11 % to about 13 % | Verifiers changed 39 details; worth keeping for any batch of recommendations |
| Phase 1, option B (triage first) | about 0.9M | not run | Script pre-pass and PR descriptions for all; deep read and verify only the about 20 merge candidates; packets for the urgent ones |

## Pending actions (2026-12-19 07:10 UTC)

- PR #74: owner approved at `25c37aa`; GitHub refused the merge because `main` requires branches to be up to date. Ron updated the branch (new head `849f3c4`, `main` merged in); CI reruns; the owner approves again at the new head. Process from now on: update a PR's branch and wait for CI before asking for approval. Never use `--admin`.
- Done: D-220 hooks installed in this folder's `.claude/settings.local.json` (scripts in `hooks/`), both tested 2026-12-19. They apply to Ron sessions started in this folder.
- Done: D-221 scheduled task `ron-kitt-fallback-checkin` (weekdays, every 2 hours 08:17 to 18:17 Pacific; exits if the heartbeat is under 45 minutes old; saved in Auto mode).
- D-219: write the Ron-era onboarding guide and update `J3dJbveByiv_` with ShareOnboardingGuide mode "update".
- Workflow 2 done (run `wf_4a6eaae7-643`): 13 packets in `family/` (W-* and G-*), 14 new owner questions Q-046 to Q-059, mapping in `review/phase1-owner-questions.md`, completeness check in `review/phase1-completeness.md` (gaps: #143 follow-up after D-216; Ron to decide the #109 BarFeed coupling and that PR branches are updated by merging `main`, not rebase plus force-push, where possible).
- 07:30: owner approved 12 PRs at their old heads. Branch protection needs them up to date, so none can merge at those heads. Ron updated #117, #136, #138, #140, #146, #148 (new heads, CI running) for re-approval; #74 is up to date and CI clean, waiting for re-approval at `849f3c4`. Held #85, #100, #104, #106, #110, #119 on Q-060. Lesson: update a PR's branch and wait for CI before showing it as ready.

## Lead session (2026-12-19 07:33 UTC)

- The second Ron session (host desktop app, started in this folder, hooks on) took the lead at 07:33 UTC; heartbeat version 9. Check-in loop: cron job `1e43f873`, every 20 minutes, session-only, expires after 30 days.
- 07:34 check-in: no new commits on this branch; no new `members/` rows since 07:22. Open PRs 53. Merge queue, all up to date with `main` (`CLEAN`) and CI `tests` passing twice: #74 `849f3c4`, #117 `2101fa4`, #136 `f98e628`, #138 `96b52e5`, #140 `b9f986c`, #146 `e572d24`, #148 `2452410`. Each waits for the owner's approval row at that head.
- 07:55: protection study written (`system-review.md`, "Protection study for Q-011"); Q-011 back to needs-owner with choices A to D on the dashboard card and `elaborations/Q-011`. Next from item 4: the Ron-era onboarding guide (D-219), when the owner says go.
- 07:45 check-in: no new commits; no PR head changes (53 open). New owner row `approvals/pr-90-0ad2166` (07:36, writer uid = owner, at #90's current head). Also on file from 07:10: #91 `b1d6e47`, #92 `d9681d9`, #93 `d504aac`, #95 `c8a158f`, all at current heads. None can merge: #95 is 94 behind `main`, #89 72 behind (`BEHIND`), #90 to #93 are stacked on #89 (base `feature/cirkitt-circuit`), #89 has no approval. Updating Cirkitt branches waits on Q-032 (dashboard note updated with the choices). Held; not recorded in `decisions.md` until merged.
- 08:05 check-in: no new commits; no PR head changes. Owner rows 07:46 to 07:57, all writer uid = owner: answers Q-047 (not chosen yet), Q-050, Q-051, Q-056, Q-057, Q-058 (vote yes), Q-060; `approvals/pr-90-0ad2166` rewritten (version 2, same head, still held); elaborate requests Q-048, Q-053, Q-059 (answered in `elaborations/`). Recorded D-222 to D-226 and V-001. Closed #85, #100, #104, #106, #110, #119 with comments (D-226); 47 PRs open. Done 08:12: vote issue #151 opened (label `refactor-proposal` created) and linked on the dashboard; check its comments each check-in for votes from `BD-FLOW`, `riley316`, `flowylinds`. To do: a PR for the `CLAUDE.md` rule change under D-223 (with #130 or on its own).

## Next steps for the new lead (2026-12-19 07:35 UTC)

1. Take the lead: update the dashboard heartbeat (lead_session = the new session, last_check now) and start the 20-minute check-in loop with the same check-in prompt as before (see Next step 3 above).
2. Merge queue: #74 is up to date and CI clean, waiting for the owner's approval again at `849f3c4`. #117, #136, #138, #140, #146, #148 were updated with `main` at 07:30 (new heads in the dashboard's meta/prs); after their CI passes they wait for the owner's approval again at the new heads. Merge each only with the owner's approval row at its current head, using `--match-head-commit`; never `--admin`. Record each merge in `decisions.md`.
3. Q-060 (close or merge the six approved PRs the review says to close) and Q-046 to Q-059 wait on the owner.
4. Ron's own work, in order: the protection study (`family/R-protection-study.md`, Q-011, Q-046); the Ron-era onboarding guide (D-219: write ONBOARDING.md and update share code `J3dJbveByiv_` with ShareOnboardingGuide mode "update"); the "how to reach Ron" message for core users (the owner sends it and shares the dashboard as Contributor); a Phase 2 estimate when the owner asks.
5. From Phase 1: workflow agents write records to files and return compact summaries; token estimates ran 1.7 to 2.7 times low.
