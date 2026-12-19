# T-turnout-confirmation: positive "lined" confirmation before EX-RAIL moves a train through a turnout

| Field | Value |
|---|---|
| Task id | `T-turnout-confirmation` |
| Title | EX-RAIL waits for a "lined" confirmation per turnout; first through the Pi, later through an adapter |
| State | tracked; step 1 waits for the replacement CSB1 (H3) |
| Proposed assignee | Ron designs; worker for the code later |
| Decisions | D-249 (this), D-001, D-204, D-228, D-215, D-235 (SAFETY items in their own small PRs), `CLAUDE.md` safety rules and one-port-owner rule |
| Basis | `review/turnout-mix-gateway-refusal-2026-12-19.md` section 3; `review/q033-open-facts-2026-12-19.md` fact 4 (DCC-EX 5.6.6: `</ LATCH id>`, `IF(id)`, `EXRAIL2Parser.cpp:349-353`) |
| Last checkpoint | 2026-12-19 (Ron) |

## Goal

A turnout that refused a throw, or whose position is unknown, can never be treated as lined by
EX-RAIL. The rule is positive: a train waits at a turnout until that turnout has a current "lined"
confirmation.

## Steps

1. **Firmware check (after H3).** Read the replacement CSB1's DCC-EX version and confirm `LATCH`,
   `UNLATCH` and `IF(id)` behave as at v5.6.6. No flashing in this step.
2. **Design doc (docs only, own small PR).**
   - One latch id per turnout and position (normal, reverse); naming kept clear of real sensor VPINs.
   - When the Pi sets a latch: the turnout reports the requested position from its position sensor,
     IR clear, node heartbeat current.
   - When the Pi clears it: any throw request for that turnout, a refusal, IR fouled or unknown,
     position unknown or moving, node or gateway silent past its timeout, the Pi's port owner
     restarting. At CSB1 boot every latch starts cleared.
   - EX-RAIL: every route waits on `IF(latch)` for each turnout in its path before it starts or
     continues a train; on loss of the latch mid-route the stop sequence applies.
   - Pi offline: no latch is set, so EX-RAIL routes through turnouts wait. Stated as intended.
   - Fits the one-port-owner rule: only the process that owns the CSB1 port sends `</ LATCH>`.
3. **Code (SAFETY PR, own small PR).** In the CSB1 port owner (drive and dispatch path), tests with
   fakes only.
4. **EX-RAIL sketch change (own PR) and reflash** with the owner's yes in that session and a backup
   first, after D-215 is met.
5. **Upgrade (later).** Research the LCC or CBUS adapter route (about 100k to 150k tokens, owner's go)
   so the confirmation works with the Pi offline.

## Open points

- Gateway choice (Q-044) and turnout controller (Q-033) decide where the feedback comes from.
- Timeouts (node heartbeat, feedback after a throw) to set in the design.
