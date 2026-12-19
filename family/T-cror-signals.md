# T-cror-signals: CROR trackside signals (tracked, not started)

| Field | Value |
|---|---|
| Task id | `T-cror-signals` |
| Title | CROR signals at every signal location, test track and full layout |
| State | tracked, not started (owner 2026-12-19: "we don't need to work on this just yet") |
| Proposed assignee | none yet |
| Decisions | D-245 (reference and scope), D-244 (M-14 confirmed), D-001 and `CLAUDE.md` safety rules, D-228 (CSB1 is the only turnout authority), D-215 (power ban) |
| Items covered | draft PR #129 (CROR signal design, head `8e3769e`), PR #121 section 6 (route locking), branch `feature/turnout-signal` (salvage), lamp tags in #103 |
| Last checkpoint | 2026-12-19 (Ron) |

## Goal and done means

Every signal location on the test track and the full layout shows CROR aspects correctly, from a
light configuration that can display every aspect the design uses, driven by code that never shows a
proceed aspect on unknown occupancy or an unconfirmed turnout.

Done means:

1. A summary of the CROR 400-series signal rules in Ron's own words (rule number, name, indication,
   lights), from Transport Canada's official CROR, each rule covered once.
2. One signal-location light configuration (heads, lights per head, colours, flashing) that can show
   every aspect in the summary; LED count and driver channels per location.
3. The aspect logic: inputs (block occupancy, point position, route, next signal's aspect), rules for
   each aspect, stale or failed input = Stop, how it fits D-228 (CSB1 authority) and route locking.
4. Where it runs (Pi, hut, node or CSB1 side), decided with Q-033 and Q-044.
5. Code and tests in small PRs (D-235: SAFETY items in their own PRs); installation per layout.

## References

- Transport Canada, Canadian Rail Operating Rules (2022-2023):
  https://tc.canada.ca/en/rail-transportation/rules/2022-2023/canadian-rail-operating-rules
  (section "General description and location of fixed signals" and the signal rules). The site's
  browser check blocked Ron's browser on 2026-12-19; read it from a normal browser or ask the owner.
- Visual aid: "CROR (Canadian Rail Operating Rules).gif", Wikimedia Commons, author Signalfanjack,
  CC BY 4.0 (two frames looping every 2.2 s, which shows the flashing aspects). Any copy needs
  attribution and the licence link.
- Never commit Transport Canada pages or third-party charts into the repo; cite rule numbers.

## Open points

- Q-055 (b): start after Q-033 (turnout controller) or not.
- Signals for loading and delivering beer (M-14): which rules apply at the beer spots.
- LED stock and colours (lunar white needed or not), flash rate, head mounting; buying confirm-first.
