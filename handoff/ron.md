# Ron checkpoint

Rewritten at every checkpoint. A fresh Ron reads this after `README.md` and `MEMORY.md`.

- **Last checkpoint:** 2026-12-18, Phase 0 in progress
- **Lead session:** host `matthew-wahl-FLOW`'s desktop app (Windows), first Ron session. Dashboard heartbeat: not yet published.
- **Model / effort:** Opus 5.5, low effort setting, ultracode on for the session. No change proposed yet.
- **Local paths on the host PC:** clone `%USERPROFILE%\Ron\KITT`, this worktree `%USERPROFILE%\Ron\KITT-coordination`. The Desktop `KITT` folder is not a clone (CommandStation-EX files only).
- **Host tooling:** git with Git Credential Manager (push works over HTTPS). No GitHub CLI (Q-008), so no issues or PR comments yet. The built-in browser is not approved for claude.ai.

## Facts checked 2026-12-18

- `main` HEAD `c456b4b` (merge of PR #149, Cirkitt audit, 2026-12-18). Only #149 landed since `e35e4b9`.
- 53 open PRs: 50 by `matthew-wahl-FLOW` (Mom-era sessions), 3 by `BD-FLOW` (#146, #147, #148). #148 means H5 is done.
- `feature/bos1-rfid-housing` at `0ea84d9`, no PR.
- 24 `kitt-link-v*` tags, latest `kitt-link-v5.5`.
- Merged since Mom's last snapshot: #86, #111, #131 (12-13), #87, #142, #145 (12-15), #149 (12-18).
- Mom's dashboard database read in full and frozen into `history/mom-dashboard-2026-12-13.md`. Its `requests`, `assignments`, `members` and `authorisations` collections are empty.

## Done (Phase 0)

1. Read `CLAUDE.md`, `README.md`, `docs/SAFETY.md`, `docs/README.md` at `c456b4b`; Mom's database and the first part of her page source.
2. Created this branch with the section 5 files, seeded from the charter and Mom's database.

## Half done

- Dashboard "KITT Control Room (Ron)": not started. Owner account provisional = host account (Q-001).

## Next step

1. Read the rest of Mom's page source (1379 lines, 103 KB; saved by the Artifact read in the host's
   Claude project folder under `tool-results/`; re-read with the Artifact `read` action if missing).
2. Build the Ron dashboard from it with Flow branding (`_artifact-brand.md`, light theme only) and the
   charter's rules; publish; re-read the rules in force; import Mom's records as history; write the
   heartbeat; put H1 to H4 at the top.
3. Put the dashboard link in this file, `README.md` and `FAMILY.md`.
4. Draft the "how to reach Ron" message for core users (the host sends it).
5. Then Phase 1, with a workflow estimate first.

## Token log

| Task | Estimate | Actual | Note |
|---|---|---|---|
| Phase 0 whole | 300k | in progress | |
