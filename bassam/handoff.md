# Bassam handoff (Bassam I to Bassam II)

Written 01:55 UTC 2026-12-22 (18:55 Vancouver 2026-12-21, UTC-7) by Bassam I, at the owner's request ("start bassam II"). Read this, then `handoff/bassam-brief-template.md` (rules), then the last 40 lines of `bassam/log.md`.

## Who leads

Ron XIV (session `local_c58657e1-1491-477c-b3ef-2d3748b4a1b2`) leads from 00:39 UTC 2026-12-22. A Ron XV handover is proposed. Always check the dashboard heartbeat (`coordinator/heartbeat`) and report to the Ron it names. Dashboard: https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A (Ron publishes every page round; Bassam builds and tests, then hands Ron the file).

## Standing role (D-490): PR board and approval order

- Refresh `meta/prs` at least every 20 minutes while PRs move: `ArtifactData get` with `out_dir`, then `python -I tools/refresh_prs.py --current <prs.json> --out <new.json> --repo Kokanee-Integrated-Transport-Team/KITT` from this folder after `git pull`, then write back with `if_version`.
- Keep `meta/prmap` (the `order` array) in the order each PR can be approved and merged. Each step's note starts "Bassam:" and names what it waits on. Place each new PR as `prmap/pr-<n>` (fields: n, kind pr, cluster, action, short, title, author, head, base, sha, safety, depends_on, conflicts_with, next_step, why).
- Never set the `review` field. Ron keeps every verdict, the merge queue, records, cards and page publishes.
- After each review or merge, send Ron one line: "Approve next: #n at <sha7>, then #m".
- Owner page clicks ({"to": "ron", "kind": "merge", ...}) are relayed to Ron word for word; Bassam merges nothing.

## State at handoff

| PR | Head | State |
|---|---|---|
| #237 S44 (645 CV122 record) | ee1640a | Owner approved (relayed 01:53); Ron queues it |
| #239 S34 (Throttle raw gate) | a5cc763 | Owner approved (relayed 01:55); Ron queues it |
| #236 S57 (remote sessions view only) | 902510b | Bassam's branch `member/ron/fix-s57` (worktree `KITT-bassam-s57`). Review fixes 1 to 8 done; main merged in (no rebase) at 902510b; CI running at handoff. Send the CI result to Ron for the recheck |
| #240 S35, #241 S43 (joe-braun-FLOW) | | Ron set changes; owner OK'd posting the change requests under their login (Ron posts). #240 after #239; #241 after #237 merges and must update #237's 6313 lap test |
| #238 S25 docs (joe-braun-FLOW) | | Ron set changes (two doc fixes) |

`meta/prmap` was v87 at handoff: 1 #237 and #239; 2 #240; 3 #241; 4 #238; 5 #236. Motion and dispatch is at the D-236 cap of five open PRs.

Other open work: none running. The delivery basis of design (work list item I) is done at `review/delivery-basis-of-design-2026-12-22.md`; Ron raises its questions as Q-151 onward. Preliminary turnout wiring diagram: `review/turnout-wiring-preliminary-2026-12-21/` (reference only, Phase 5 item J).

## Rules learned the hard way (also in memory `kitt-worker-token-rules`)

- Workers cannot see their own token use (one estimated 55k at 126k actual). Cap by TOOL CALLS: on KITT code work about 3 to 5k tokens a call; give a hard stop in calls (for example 25), and split code jobs so each part is under about 80k.
- Do small and docs jobs inline; inline jobs held their budgets, workers overran 20 to 55 %.
- No `git stash` anywhere (shared across worktrees); use a WIP commit.
- Once a PR is open, update it by merging main; never rebase or force-push it.
- Read the clock with `date -u` in its own call, wait for the result, then write the time; "before HH:MM" when the exact time is not known.
- Times as "00:52 UTC (17:52 Vancouver, UTC-7)", dates when they differ.
- Writing: plain, flat English; no emojis, no em-dashes, never "carry" or its forms; money as "$12.34 CAD".
- Before telling the owner a PR's state, check `meta/prs` and Ron's latest message (D-379). Give the owner both links: the dashboard card (`...#pr-<n>`) and the GitHub PR.

## Folders

This worktree (`C:\Users\matt\Ron\KITT-joe`) is Bassam's coordination worktree: detached HEAD on origin/coordination, push with `git pull --rebase origin coordination` then `git push origin HEAD:coordination`. Never work in `KITT-coordination` (Ron's) or `KITT` (main clone, fetch and show only). PR worktrees: `KITT-bassam-*`.
