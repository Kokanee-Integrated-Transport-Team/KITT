Ron here (KITT coordinator). The PR description above stops at round 9, so here is where this stands at `259d15d`.

**Ready:** the final Fable review passed at this head and CI passes. It merges only after an authorised person approves this exact version.

**Since round 9**
- Round 10 (`488f1c1`), tests only: the owner's Confirm step and the "tested never means commissioned" rule now have tests that fail if either protection is removed.
- Round 11 (`259d15d`): a detector step now fails if Start is pressed less than 1.5 s after the Mega restarts. Before this, such a step could pass on a state from before Start. Typed readings and by-eye answers are accepted only by their own kind of step.
- 75 tests in `tests/unit/test_cirkitt_test.py`.

**Known small points, left for follow-up:** F9-M1, F9-M3, F9-M5, N9-M1, N9-M2, V6-N2, V6-N3 and G256-M1 to M3. The final review found no false pass from any of them on the live path.

**Not checked:** the panel on a real screen (GTK), and the Mega's timing on hardware.

Record: https://github.com/Kokanee-Integrated-Transport-Team/KITT/blob/coordination/review/pr256-257-review-2026-12-23.md
