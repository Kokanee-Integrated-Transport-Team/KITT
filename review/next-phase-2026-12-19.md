# What stands between Phase 1 and Phase 2 (2026-12-19 19:25 UTC)

Ron's brief for the owner (D-231 style). Live view: the dashboard Decisions panel (Q-064) and PR map.

## The big picture

Phase 1 produced the review, the plan and the packets, but almost nothing from it has reached `main`
(only #117). Phase 2 is a line-by-line review of `main`. Reviewing `main` now would review code that
about 20 PRs are about to change, so most of that work would be redone. The practical gate for Phase 2
is therefore "the mergeable Phase 1 work is on `main`", not the calendar.

## The blockers, in order of impact

| # | Blocker | What it holds up | Who can clear it | What it means if left |
|---|---|---|---|---|
| 1 | Q-062: how approved PRs land while `main` requires branches to be up to date | 8 approved PRs and every later merge | owner | Every merge pushes all the others behind again; about 7 approval rounds for this batch alone |
| 2 | 19 PRs need changes before approval | most of the remaining merges | Ron and Joe (no answer needed for about 10 of them) | They age further behind `main` and gather more conflicts |
| 3 | Q-061: the other core users are not onboarded (dashboard not shared, message not sent) | the Wiring-tab vote (#151 needs 2 more), worker help, BD-FLOW's #147 fixes | owner | Votes and contributor work cannot start |
| 4 | Design decisions Q-033 (Ron's comparison owed), Q-044, Q-049, Q-052, Q-054, Q-055, Q-048 | #105, #121, #122, #129, #134, #135, #143 | Ron (Q-033 comparison), then owner | Those designs stay parked; none blocks Phase 2 itself |
| 5 | Q-059: close #125, #128, #137, #141 and delete five stale branches | a clean PR list | owner | Clutter only; low risk either way |

Not a Phase 2 blocker but the largest safety item: Q-011 (protection choice) and the H6 checks gate any
power-on (D-215).

## Options for moving to Phase 2

| Option | What happens | Gain | Cost and risk |
|---|---|---|---|
| A. Finish Phase 1 first (Ron's advice) | Answer Q-062, Q-061, Q-059; Joe prepares the needs-changes PRs in parallel; merges land one at a time; Ron gives the Phase 2 estimate when the mergeable set is on `main` | Phase 2 reviews the code that will stay; no rework | Phase 2 starts later (days, paced by approvals) |
| B. Start Phase 2 now in parallel | Review the subsystems with no pending PRs first (orders and beer, deploy, tests), the rest after merges | Earlier start | Two large streams at once on one usage budget; subsystems with pending PRs reviewed twice |
| C. Targeted Phase 2 now | Review only the safety paths on `main` (motion, dispatch, Mega and serial) before power returns | Safety confidence before D-215 is met | Partial; full Phase 2 still later |

Ron recommends A, with the safety part of C folded in once the Mega and KITT LINK merges land.

## What Joe does meanwhile (started 2026-12-19, owner's go)

Joe prepares the PRs that need changes but no owner answer, in three non-overlapping workstreams, at most
three worker sessions at once: KITT LINK docs (#130, #107, #102), track docs (#99, #101, #103) and the
inventory set (#132, then #113, #123). Joe merges nothing, decides nothing and leaves other contributors'
branches alone. Each changed PR gets a new head that needs the owner's approval as usual.

### Standing rules for Joe's briefs (D-235, D-236, from 2026-12-19 20:44 UTC)

Every brief Ron gives Joe, and every brief Joe gives a worker, includes these rules:

1. Group related documentation and record changes into one PR per area (for example track docs, hardware
   reference, KITT LINK designs), not one PR per document. Where a round touches several existing doc PRs
   in one area, propose to Ron which to fold together before pushing.
2. Code, firmware, anything that touches a serial port, the drive or dispatch paths, autostart services,
   `CLAUDE.md` or a SAFETY item stays in its own small PR.
3. Keep 5 or fewer open PRs per area. Before opening a new PR in an area at the limit, finish or close an
   older one there; Ron says which.
4. Name the exact worktree folder to create first, and never work in Ron's `KITT-coordination` folder.
