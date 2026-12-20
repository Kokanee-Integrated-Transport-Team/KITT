# R5: safety fix PRs S1 to S11 (Joe round 5)

- Started 2026-12-20 10:12 UTC by Joe for Ron VII (local_389d57ba), brief D-292, Q-078. Report to the lead_session in coordinator/heartbeat (Ron VIII handover coming, D-332).
- Workers: docs (S1, S3, S4, S10, Sonnet), data (S5, S6, S7, Opus), code (S8, S11, S9, Opus). Worktrees C:/Users/matt/Ron/KITT-joe-s<n>, branches member/ron/fix-s<n> from origin/main.
- S2 waits for #161 (CLAUDE.md) to merge; tell Ron if still open when reached.
- Stop thresholds: 5-hour 60 %, weekly 58 %. Budget about 1.5M tokens.
- Status: open with CI pass: S1 #162, S3 #163, S4 #164, S10 #165, S5 #167, S6 #168 (after #167), S7 #169 ready (Ron); S8 #166 7cf6e16, S11 #170 3dffbf9, S9 #171 8e1f53c sent to Ron. S2 waits for #161. Workers done.
- Follow-ups after #161 merges: S3 #163 gets one clause beside X14 for the drive test-oval exception (D-317), and its USB-only "not yet in CLAUDE.md" clause and power ban wording are re-checked against S2. #147 gets S4's wording at its next head.
- S17 (held for a later round, per Ron VII): track lift rows lift_limit_up, lift_limit_down, lift_estop_sense in inventory.toml require normally closed contacts like D-265.
