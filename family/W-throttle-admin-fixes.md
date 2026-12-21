# W-throttle-admin-fixes: KITT LINK route and admin fixes (batch 2: S51, S52, S53)

| Field | Value |
|---|---|
| Task id | `W-throttle-admin-fixes` |
| Title | KITT LINK: S51 route reading, S52 developer idle, S53 Throttle proof (Phase 2 batch 2 fix PRs) |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 19:41 UTC (Ron XII); **start after `W-drive-safety-fixes`** |
| Kind | SAFETY code and tests; three small PRs (D-235); nothing flashed or powered |
| Model (D-359) | Opus, effort high |
| Estimate | about 90k tokens for all three |
| Branches | `member/joe-braun-FLOW/<id>-<topic>` from `origin/main`, one per PR |
| Area | KITT LINK, which has 5 open PRs today (#127, #130, #134, #135, #144). D-236 aims for 5 or fewer per area: **ask Ron for a go before opening each PR**; Ron checks the count and may ask you to hold a branch until the area drains |
| Last checkpoint | 2026-12-21 (Ron XII) |

## 1. What each PR does

Full specification: `review/phase2-batch2-fix-prs.md` on `coordination`, sections S51, S52, S53. Check each
finding against current `main` first and skip any already fixed (say so on the card).

| Id | Change in one line | Files |
|---|---|---|
| S51 | `read_sketch` follows START, CALL and FOLLOW into SEQUENCEs and reads SETLOCO with FWD or REV as driving; a route it cannot resolve is unknown, and the Throttle's debug raw-command gate refuses a raw `</ START n>` for an unknown route (D-249) | `link_routes.py`, `throttle_gui.py` only if needed, `tests/unit/test_link_debug.py` |
| S52 | Developer idle time counts only developer activity (Console input, the developer banner); other keys refresh admin idle only (D-244) | `kitt_admin.py`, `link_monitor_gui.py`, `tests/unit/test_kitt_admin.py` |
| S53 | If the Throttle proof file cannot be removed, it is overwritten with an expired record that `check()` refuses, retried each tick with a warning (D-241) | `kitt_admin.py`, `admin_token.py`, their tests |

## 2. Rules

As in `W-drive-safety-fixes`: `FAMILY.md` and `CLAUDE.md`; SAFETY changes only ever refuse more; nothing touches a
port or the track; report on the card; Ron reviews; the owner approves each PR at its head.
