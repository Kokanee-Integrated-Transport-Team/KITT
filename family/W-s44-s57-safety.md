# W-s44-s57-safety: 645 refused on the drive until its CV122 read; remote sessions view only

| Field | Value |
|---|---|
| Task id | `W-s44-s57-safety` |
| Title | S44 (D-373) and S57 (D-375): two SAFETY code fixes, one PR each |
| State | S44 part open (Q-146 answered: D-494, two keys on 645's roster entry, no git check); S57 part blocked on Q-147 to Q-149; written 2026-12-22 01:08 UTC (Ron XIV) |
| Kind | SAFETY code fixes; no hardware, no ports, no power |
| Model (D-359) | Opus, effort high |
| Estimate | about 150k tokens for both PRs |
| Specs | `review/specs-s44-s45-s57-2026-12-22.md` on this branch (they replace `review/phase2-batch2-fix-prs.md:480-512`) |

## What to do

1. **S44** (motion and dispatch): the supervised drive refuses a live drive with 645 unless a recorded CV122 read shows
   Remember Current Speed (bit 1) off; any missing or unusable record refuses (D-001). The record's place waits on Q-146
   (proposed: `cv122` and `cv122_read` on 645's entry in `kitt/locos/roster.toml`). The drill and the oval step in
   `docs/supervised-drive.md` stop promising that 645 stays stopped after a power cut. No typed checklist item stands in
   (D-373). `--drive --simulate --loco 645` still runs. **D-491 (2026-12-22): the same CV122 check also refuses 645 on a live supervised lap**, from the same record; add it to the lap's live path (after `plan_for`, before the port opens) with its own tests.
2. **S57** (KITT LINK): a remote session (SSH, tmux, screen, mosh, a screen-sharing server) may enter developer mode, but
   it is view and diagnostics only: every output path to the layout refuses with a message naming D-375 (D-375; Q-138
   confirmed the reading). Scope waits on Q-147 (every remote session in every mode, or developer mode only), Q-148
   (whether a running screen-sharing server counts as remote) and Q-149 (stops stay available).
3. **S45 is dropped** (D-374): no code change. Q-150 asks whether D-374 goes into CLAUDE.md; that is a separate PR.

Follow the specs for files, lines, messages and tests; re-read each cited line on current main first, since lines move.
Order with joe-braun-FLOW's `W-lap-throttle-safety` (S25, S34, S35, S43): S44 touches `supervised_drive.py`, which his
S43 does not; check the overlaps line in each spec before opening.

## Rules

`FAMILY.md` worker prompt; the may and may not list on the board. One small PR per fix (D-235). CI is the gate. Each head
gets a for-ron comment. Nothing merges without the owner's approval at its head. Nothing is powered (D-215 as amended by
D-451, D-481).
