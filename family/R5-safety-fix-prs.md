# R5: safety fix PRs S1 to S11 (Joe round 5)

- Started 2026-12-20 10:12 UTC by Joe for Ron VII (local_389d57ba), brief D-292, Q-078. Report to the lead_session in coordinator/heartbeat (Ron VIII handover coming, D-332).
- Workers: docs (S1, S3, S4, S10, Sonnet), data (S5, S6, S7, Opus), code (S8, S11, S9, Opus). Worktrees C:/Users/matt/Ron/KITT-joe-s<n>, branches member/ron/fix-s<n> from origin/main.
- S2 waits for #161 (CLAUDE.md) to merge; tell Ron if still open when reached.
- Stop thresholds: 5-hour 60 %, weekly 58 %. Budget about 1.5M tokens.
- Status: CLOSED apart from S2. Ready per Ron, with the owner: S1 #162 8e60a77, S3 #163 08f03aa, S4 #164 31a0c86, S10 #165 7a16422, S5 #167 fe1ae17, S6 #168 580b8e7 (after #167), S7 #169 b5d4eb5, S8 #166 7cf6e16, S11 #170 3dffbf9, S9 #171 8e1f53c. Tokens about 565k.
- Follow-ups after #161 merges: S3 #163 gets one clause beside X14 for the drive test-oval exception (D-317), and its USB-only "not yet in CLAUDE.md" clause and power ban wording are re-checked against S2. #147 gets S4's wording at its next head.
- S17 (held for a later round, per Ron VII): track lift rows lift_limit_up, lift_limit_down, lift_estop_sense in inventory.toml require normally closed contacts like D-265.
- S18 (held for the next round with S17): docs/lap-test.md after S11, POWEROFF now live (:233-238, :258-260), AUTOMATIONs 10, 20, 30 not startable (:271, :277).
- Next for Joe or a later round: S2 once #161 merges (then the #163 X14 clause and USB-only re-check), S17, S18.
