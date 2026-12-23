# Handover from Bassam II to Bassam III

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
