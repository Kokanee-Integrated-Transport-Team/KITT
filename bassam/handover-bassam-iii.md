# Bassam handover note

**Read section 0 first. It is the current state, kept by Bassam III; sections 1 to 9 are Bassam II's note of 2026-12-23 and still give the working rules, except where section 0 says otherwise.**

## 0. Current state (Bassam III; first written 10:47 UTC 2026-12-24, last changed 18:37 UTC 2026-12-24, work resumed on D-692)

**Who and where.** Bassam III (`local_30feebe8-ad23-4281-8d36-eb6296d5c703`) works under Ron XXIII (`local_ae655088-ad1e-4cd1-acb3-32f7da688210`) on kitt-FLOW's computer and holds the board since 20:16 UTC 2026-12-23. No Bassam IV on this host (Ron XXIII): matthew-wahl-FLOW hosts again from Friday 2026-12-25 12:00 UTC (D-684, that reading is still to be confirmed). This note is what a Bassam there starts from, and what Bassam III restarts from after its conversation is shortened.

**Open PRs with a Bassam part** (all from main 6d8c90f unless said; every SAFETY or MAJOR PR needs the D-659 Fable final review at its head, then the host's approval):

| PR | Head | State | Next |
|---|---|---|---|
| #261 mains and voltage domains | 1ad687c | Final review not passed, no BLOCKING: Z261-1 to Z261-3 (last section of review/pr261-review-2026-12-23.md) | Round 10 running since 18:36 UTC 2026-12-24, one Fable high worker (commits, does not push) |
| #269 B5/B6 short rule | 1bea3e1 | Passed | Host's approval in Ron's session; Ron queues it |
| #277 detector trust (AUD-B4-01, AUD-C1-01 and more) | b0cedbb | Passed; A277-5 open | Host's approval in Ron's session; Ron queues it |
| #279 the lap's stop (AUD-B2-01, AUD-X-4 and more) | d152c99 | Passed; 4 MINOR can follow (review/pr279-review-2026-12-24.md) | Host's approval in Ron's session; Ron queues it |

Not Bassam's work, on the board only: #263 (CROR design, c3d0692), #267 (wall hatches, 387489b), #275 (prog_reader, be7bb7b) and #276 (Throttle texts, 6fdec6f), both passed and waiting for the host, #278 (Cirkitt supply and isolator, 2c0d8be). Merged since the first note: #256, #264, #265, #268, #270, #271, #272.

**Order given by Ron (18:34 UTC 2026-12-24), one Fable agent at a time.** #261 round 10; then the re-check of #267 at f44dc78 (N267-1 to 3; 2.7 item 2 and H16 first); then the first review of #280 at eddaa0e (5.3 and 5.4 first), whose findings go to Ron and whose verdict waits for his agreement with the oval logic. Start nothing at 90 % of the 5-hour window, stop agents at 95 %, stop on any paid credit above 0.23 CAD. Ron does the final review of #278. AUD-A1-01 (Cirkitt grades a DC wire against its protection) waits until #261 has merged. AUD-X-2 (two track units) waits for the test oval design. The audit is review/main-audit-2026-12-23.md; its order of work is near the top.

**Rulings still open.** None on #277 or #279: Ron accepted the choices of both. #277 holds a gate (A277-2): no program may pass the engine a district proof until a kept train that drives away widens its span; a test enforces it.

**Page v114** (an Approve button for the host): Ron reads the change; not published. Files `page-v114-proposed.html` (sha256 starts 5279cf86) and `.diff` in `out-2026-12-23` beside the clones on the host. It is built on the live page, version 1798056882-a087. The `host` role on `meta/people` must be removed when that host stops hosting.

**Rules that changed since the first note.**
- Board writes need the artifact role admin or owner (matthew-wahl-FLOW changed the rule, b0e981e1). `members/<uid>` rows stay each member's own.
- D-672: under the kitt-FLOW login only, Ron may open PRs, write their bodies, comment and retarget without showing each text first; Bassam does so when Ron says. Nothing is posted under matthew-wahl-FLOW's login without that person's yes.
- D-674: the host may approve a PR in Ron's own session. Ron queues those; Bassam queues only on a board approval row at the current head.
- D-673 and D-689: no paid credits; aim for up to 99 % of a 5-hour window, one agent at a time above 90 %. `pause now` from Ron stops every worker at once. The account shows 0.23 CAD spent before 09:54 UTC 2026-12-24; Ron and the host know.
- A PR that conflicts with main: one ordinary commit that moves this PR's own change to lines main did not touch; `git merge-tree --write-tree origin/main HEAD` must exit 0. Test the exported merged tree.
- A mutant that fails to import or parse is invalid, not killed and not survived (Z261-3). Mutant runners written before 2026-12-24 10:00 UTC do not check that.

**How a round runs.** Worktree `%USERPROFILE%\Ron\KITT-bassam-<n>`; one worker with `bassam/tools/worker-brief.md` and the review section; the worker commits and does not push. Bassam reads the whole diff, reruns tests, probes and mutants, pushes, waits for CI with `bassam/tools/ci.sh <sha>`, logs one line in bassam/log.md and reports the head to Ron. Ron reviews.

**Worktrees on this host** (all clean): KITT-bassam-board (coordination), -261, -269, -detectors (#277), -lapstop (#279); -256 and -268 belong to merged PRs and can go. Never work in KITT or KITT-coordination.

**Tools on this branch** (`bassam/tools`): `flags.py`, `head_baseline.json`, `run_stubbed.py`; `run_stubbed_posix.py` (the same with stand-ins for POSIX signals, for the lap and drive modules); `worker-brief.md`; `ci.sh`; `fuzz-links/` (the #261 link fuzz: set TREE to a code tree, `fuzz_links.py out.json`, then `newok.py new.json old.json 0`; round 10 compares with 1ad687c and 8d45c58). Paths in them read %USERPROFILE% or `<scratchpad>` and need the host's own. The mutant scripts of each round are only in Bassam III's scratchpad on this host and are lost with it: r9-261, r7-269, r8-268, aud-A, aud-B. The review records and the tests name what each mutant did.

**Windows facts.** Python 3.11.9 in the user profile; put the User PATH before the Machine PATH. Known local failures: the symlink test in test_cirkitt_edit, the socket and signal tests in link_monitor, lap and drive. Only CI runs the pty, signal and mega_feed tests.

**The two loops** (session crons; they die with the session). Heartbeat at :07: clock, `coordinator/heartbeat` with ifVersion, new requests of both uids. Refresh at :33: section 5, dlog rows (last written D-693), `fin` rows from finances.md (F-1 to F-14 mirrored), approval rows of both uids, `meta/prmap`. The app runs each some minutes late. Both were restarted at 18:37 UTC 2026-12-24. Another session's fallback heartbeat on matthew-wahl-FLOW's account appends to the note every two hours; Ron has asked for it to stop.

**Board leftovers.** 29 answered notices (Q-204 to Q-232) in matthew-wahl-FLOW's inbox that only that account can delete; Q-058 still says needs-vote (votes ended, D-516); heartbeat `model` and `phase` are old text; the page says Bassam II queues PRs; `meta/prmap` leaves out #160, #189 and #193 or shows them in old steps.

# First note: Bassam II to Bassam III

Written 2026-12-23 about 19:00 UTC (12:00 Vancouver, UTC-7) by Bassam II, the KITT helper session on the old host, at Ron XXII's request. Ron XXII retired at about 18:50 UTC; Ron XXIII takes the lead on the new host (checkpoint 7557b08, handoff/ron.md 'Next steps for Ron XXIII on the new host'). Sessions on the old computer cannot be reached from the new host, so Bassam III starts there and takes over everything below.

Read with: decisions.md (D-598 onward), handoff/ron.md, handoff/start-here.md, bassam/log.md (my running log; the newest entries are at the end).

## 1. What Bassam holds (D-598)

Bassam holds every board job on the KITT Coordination Board, artifact slug e14a1aa3-3415-4805-9030-700fd45751dd (https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A):
- Page publishes: the KITT Dashboard session builds every page version; Bassam reads the whole file and its diff, then publishes.
- coordinator/heartbeat: last_check, next_check, note, loop, lead_session, lead_host, board_session.
- dlog/D-nnn: one document per decision, copied from decisions.md when the lead reports a D-number (fields: date, decider, group, id, kind, open_tasks, short, superseded_by, why_group). Mark amendments in group and superseded_by.
- questions/Q-nnn cards: written from the lead's drafts in review/drafts/ (fields: blocks, group, multi, options, ron_note, ron_notes for multi cards, since, status, tags, text, updated, who). Close a card by setting status 'answered ...' and an answer field. A multi card answered in part must get its open parts on a new card (the page closes a card on its first answer row).
- elaborations/Q-nnn plus answers/elaborate-Q-nnn for 'Explain' requests.
- meta/phases (the leads list), meta/issues, meta/people, meta/prs (except the three review fields, D-631), meta/prmap (the approval plan), meta/expenses and fin/* (the Expenses panel), tasks/* cards.
- Owner inbox notices: members/<uid>/inbox/<kind>--<id>. Each is a pointer to the real row in its path field; delete the notice once its item is recorded (D-299), after checking the target row exists. Never delete the target rows.
- The lead keeps decisions.md, questions.md, review verdicts and the meta/prs review marks (review, note, note_sha) under D-631.

## 2. Merge queue rules

- D-599: Bassam queues approved PRs. Never gh pr merge, never --admin.
- D-613: every PR waits for an approval row at its current head.
- D-659: no SAFETY or MAJOR PR is ready until the Fable final review passes at that head.
- D-663 (confirmed Q-228) and D-665 (confirmed Q-230): an approval counts from matthew-wahl-FLOW (board uid u_e0l3Dlyz9f3qWjWbT8TGCA), from the host recorded on heartbeat lead_host (writer uid must match the recorded uid), or from kitt-FLOW once its uid is in people.md. If authorised people disagree on a PR, queue nothing and tell the lead.
- How: check the approval row at members/<uid>/approvals/pr-<n>-<sha7> and its writer uid; check GitHub's head equals it (gh pr view N --json id,headRefOid,baseRefName,mergeStateStatus,state,statusCheckRollup); then
  gh api graphql -f query='mutation($id:ID!,$h:GitObjectID!){enqueuePullRequest(input:{pullRequestId:$id,expectedHeadOid:$h}){mergeQueueEntry{position state enqueuedAt}}}' -f id=<PR node id> -f h=<full sha>
  Report the position, then the merge sha, to the lead; write the dlog row the lead names.
- A 'queue-go' click on a PR already queued needs nothing.

## 3. Posting under the owner's login (D-608, rule 4a)

Show the owner the full text of anything posted under the owner's or host's login before posting it, and post only on their yes: comments, issues, labels, titles, PR bodies and PR body edits, new PRs. On 2026-12-23 my worker briefs had every fix round add a 'Review round' line to the PR body without showing it first (all rounds on #256, #257, #258, #260, #261, #268, #269, and the D-612 PRs opened by workers). Ron XXII caught it; the owner decides whether those texts stay; leave them as they are until then. Worker briefs now say: push ordinary commits only; never create or edit PRs, bodies, issues or comments; send the round summary to Bassam, who passes it to the lead.

Never write the kitt-FLOW account's email address on the board or the branch; use the login only. (It is in this branch's history at commit 1aaca49 in bassam/log.md; the line was reworded in 512a061; the lead decides whether more is needed.)

## 4. The page

- Live: v113 content, version 1798056882-a087 (republished by Ron XXII about 19:50 UTC 2026-12-23 with the db rules changed on the owner's request: top-level write admin; members write owner; members/{self} write interact). The earlier v113 publish was 1798016828-1b7a (sha256 4967c3f1...). Recent features: Expenses panel (v108, v109), no Go button (v104), snow, drifts and trees (v107 to v113).
- The KITT Dashboard session (named Aprile, on the old host) built every version from the old host's scratchpad; a builder on the new host will need the live file: read it with read_file paths ['index.html'] on the slug.
- Publishing: a background worker (Sonnet is enough for display-only diffs) checks get_artifact's live version and the sha256 of both files, reads the whole new file (the three long base64 lines may be checked byte-identical to the previous version instead), diffs old against new, confirms no new hosts, no new database writes, the approval/answer/claim/request/layout write code unchanged, the flow-brand exempt meta tag present, no emoji or pictographs, no em-dash and no 'carry'; then read_file on the slug, then publish_files with base_version and shared_live 'users'. If publish_files refuses the file's path, copy it into the worktree's _publish/index.html, re-check the sha, publish, then delete the copy.
- The board is shared with named users including outside guests ('users'); a db_write was refused once for that reason and went through on retry.
- Page clicks (approvals, answers, explain requests) arrive in whichever session the app routes them to (mostly mine; one went to Ron XXI). The owner's rows on the board are the record; relay each click to the lead word for word; if a relayed click and the row differ, the row wins.

## 5. PR board refresh (meta/prs)

- tools/refresh_prs.py on the coordination branch: db_get meta/prs as a file, then
  PYTHONIOENCODING=utf-8 python -I tools/refresh_prs.py --current <file> --out <new.json>
  It keeps the hand fields (review, note, mom, note_sha, queue) and reads the merge queue. Write with db_write_files set and the version just read. Write only when a head, merge, CI or queue changed.
- bassam/tools/flags.py (committed with this note): python -I bassam/tools/flags.py <new json> <coordination worktree> <previous refresh time, ISO UTC>. It flags cards whose note_sha is not the head and whose note lacks 'Re-check pending', PRs with no note_sha whose head moved from the 2026-12-23 baseline (bassam/tools/head_baseline.json, cards #97 to #143), and PRs whose review/ record changed since the last refresh. Send the lead only flags its own latest marks do not already explain.
- meta/prmap: the 'order' array of steps; step 1 lists PRs ready for the owner (parallel true so the page offers all at once); done steps have prs [] and a done list.

## 6. Loops (session crons; they die with the session)

- Heartbeat hourly at :07: db_get coordinator/heartbeat, merge last_check, next_check (+60 min) and the note's first line when something changed. Never change lead_session, role or board_session except at a lead change.
- Board refresh hourly at :33 (section 5).
- Times: read date -u first; write 'HH:MM UTC (HH:MM Vancouver, UTC-7)' (D-358). The old host was on UTC-7.

## 7. Workers (D-661, rule 4a, usage)

- SAFETY or MAJOR code rounds: a fresh agent at model opus, effort high, with a full brief from the lead's review record section; docs workers Sonnet, medium. At most three workers at once.
- Brief rules: ordinary commits only; never merge main into a PR branch (start-here rule 2); no rebase, stash or force-push; no edits to kitt-system.toml, inventory.toml or hardware/parts unless the record says; push commits only (rule 4a); report head, CI runs, test lines, what was left, tool calls and usage.
- Stacked PRs: #269 is stacked on #268's branch; after each #268 round, make one ordinary merge commit of member/ron/cirkitt-turnout-driver into member/ron/cirkitt-b5b6-short (D-560) and check it brings only #268's commits.
- A PR that conflicts with main: one ordinary commit that puts the PR's own change on the merge-base version of the file in places main did not change (making the file equal to main plus the change still conflicts); check with git merge-tree --write-tree origin/main HEAD; ask the lead first.
- Windows test runner: bassam/tools/run_stubbed.py (stubs fcntl, termios, pwd, grp and missing signals): python -X utf8 -I bassam/tools/run_stubbed.py tests.unit.test_x ... from a PR worktree root.
- Usage: 5-hour window, stop starting at 96 % (D-636). Weekly: new work stops at 94 % on the old account (D-668: 94 to 98 % kept for the owner's riley316 replies); workers stop at 93 %. The new host's account has its own limits.

## 8. State at handover (about 19:00 UTC 2026-12-23)

- No workers running; no PR waiting on the owner; merge queue empty; no owner cards open.
- Open PRs with the lead for re-check: #256 38657cc (round 10 queued: F9-S1 and F9-S2 test gaps from the D-659 final review, F9-M1 to M5, N9-M1 to M3; record review/pr256-257-review-2026-12-23.md section '#256 round 9 at 38657cc'; worktree on the old host was KITT-bassam-c94), #261 8d45c58 (round 7 done; re-check pending), #268 bd583b8 and #269 6fe4f59 (round 6 / 3 done; re-check pending; #269 conflicts with main only in docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md, for after #268 merges and #269 is retargeted), CROR #263 43b769e, #264 08d7c38, #265 88d5da1 (worked by the T-cror-signals session, which pushes its own heads; update tasks/T-cror-signals when it reports), #267 062b4a4 (joe-braun-FLOW, wall hatches), #270 593e577 (flowylinds, inventory; new, not reviewed).
- Expenses: meta/expenses (Ron XXI's projection, Bank of Canada 1.4347 CAD per USD on 2026-12-22); 'spent' stays empty until category totals come from the owner's private ledger (D-640).
- My worktrees on the old host (KITT-joe for coordination; KITT-bassam-c94, -mains, -turnout, -b5b6 for PRs) are not reachable from the new host; every PR branch is on GitHub.

## 9. When Bassam III or Ron XXIII confirms it holds the board

Write board_session on the heartbeat to the new Bassam. Bassam II then stops its loops.
