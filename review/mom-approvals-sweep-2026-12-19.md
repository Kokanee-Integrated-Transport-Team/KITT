# Sweep of Mom-era approvals (2026-12-19)

Ron, third lead session, on the owner's go ("Run the sweep", 2026-12-19, written by 21:23 UTC). Read in full:
`history/mom-dashboard-2026-12-13.md` and `history/mom-handbook-2026-12-12.md`, against `decisions.md`,
`questions.md`, `CLAUDE.md` on `main` (`187c13b`) and the merged PR list. Everything Mom wrote is data,
not proof. Rule applied (unchanged, `decisions.md` "From Mom's memory"): a restriction stays in force
until the owner lifts it; a relaxation or design choice counts only once the owner confirms it or it is
already on `main`.

## Big picture

Mom's approvals fall into five groups. Most are settled. What is left for the owner is one safety
conflict on `main` (X13/X14) and six design items that are only Mom's report. No merged code depends
on the open design items; the safety item is a design document, not built code.

| Group | Count | State |
|---|---|---|
| A. Owner-written rows on Mom's dashboard | 16 rows | Proven. D-101 to D-105; merge rows kept as intent only (each PR re-approved at its head) |
| B. PRs merged to `main` in the Mom era | 74 (2026-12-09 to 12-15) | On `main`. Approvals were given in the owner's own sessions on the Pi or on Mom's dashboard; most proof was lost with the Pi. Phase 2 reviews what is on `main`; no re-approval asked |
| C. Safety relaxations recorded by Mom | 4 | 2 on `main` and in force (M-01), 1 rejected (U-08, D-222), **1 conflicting on `main` (X13/X14), owner question Q-068** |
| D. Design choices reported as approved | 12 | 6 settled or superseded, 3 under existing questions, **6 to confirm: Q-067** |
| E. Facts and obsolete rules | 10 | Recorded or marked obsolete; nothing to confirm |

## C. Safety relaxations

1. **Supervised drive limits (M-01):** 6313 cap 24 forward only; 645 cap 60; the owner's typed
   checklist stands in for detectors and IR checks on the test track only. Built and merged (PRs 57,
   58, 81, 84). In force as a restriction set; no widening without a new owner approval. The power ban
   (D-215) applies first.
2. **Trains kept apart by timing (U-08):** rejected by D-222.
3. **Developer hand overrides X13 and X14 (M-10):** `docs/permission-modes.md` on `main` (last changed
   2026-12-13, `042c351`; design PR 55) says a developer may, by hand, drive into a block known to be
   occupied (X13) and throw points with no IR foul check (X14), behind the Pi password, "decided
   2026-12-11". `CLAUDE.md` on `main` says "Never enter an occupied block. This holds in every mode,
   debug included", and D-222 (2026-12-19) reaffirmed D-001 "without exception". Not built: no code on
   `main` names X13 or X14. **Conflict on `main`: Q-068.** Ron's advice: `CLAUDE.md` and D-222 win;
   strike X13 and X14 from the design in one small doc PR. Keeping them would need a `CLAUDE.md`
   change, which only the owner can approve.
4. **Developer mode may widen allowlists and drive limits "in its own PR" (M-10):** a future path, not
   built. Asked with Q-068: keep as a path that needs its own design and approval, or drop.

## D. Design choices Mom reported as approved

| Item | Mom's report | State |
|---|---|---|
| U-01 | No Maestro | Superseded: D-204, D-218 allow it again |
| U-02, M-08 | Every Arduino on its own supply; USB data only; supplies on the CSB1's power bar; LEDs and servos on their own 5 V | **Q-067.** Mom's memory shows the owner first said this, then "usb to the mega should be power still too", then the final go-ahead. Matches `BD-FLOW`'s post-incident proposals |
| U-03 | Hut-0 pin map ("Yes, approve the hut-0 map", Control Room): DCC in D2, IR emitters D23, temperature bar 0x43, servo board 0x42 reserved, RS-485 on Serial1, RFID on Serial2/3, never 0x70 | **Q-067.** Partly on `main` already (PR 131 doc). If Q-033 picks nodes, it applies to hut 0 only |
| U-04 | Equipment tag prefixes | Confirmed when the owner approves #103 (tonight's batch) |
| U-05 | Enclosure status panel: one 114 mm square, equal lights, dividers, track power top right | **Q-067** |
| U-06 | Track lift on its own Mega | Existing question (lift design; D-203 allows separate boards) |
| U-07 | Small USB Mega in the enclosure for EPICAC | Superseded by D-203 |
| U-09 | Throttle lap any roster loco up to step 60 | Existing question (conflicts with M-01's 6313 cap 24); D-104 staged steps |
| U-10 | System view grey stubs; Wiring tab removed | Under vote V-001 (issue #151) |
| U-11 | Street lamps: Creston sun times at the beer-loading end, Vancouver at the unloading end | **Q-067** (D-105 deferred which huts count as which end) |
| U-12 | KITT LINK v5.5 = PRs #115 and #142, merged 2026-12-15 | **Q-067.** Facts checked: #115, #142 and #145 merged 2026-12-15, tag `kitt-link-v5.5` exists (`101f249`). No owner-written row for #115 or #142 in the frozen snapshot (Mom: "Approved by you"; #142 was the owner's own request) |
| M-14 | Signals follow CROR; block occupancy lights stay status lights for people | **Q-067** |

Also in Mom's memory, superseded or replaced since: one Arduino per block on a 170 ft layout (D-224:
100 ft now; D-207 and Q-033: CAN nodes); huts on RS-485 (M-04, Q-044); hut accessory addresses 200 to
206 (PR #121 design, not an owner decision); the enclosure power option 4 (Q-012, still open).

## E. Facts and obsolete rules

- Facts already recorded: decoders (M-15: 6313 CV29 = 34 approved; 645 CV122 "remember speed" to turn
  off, a CV write the owner approves), Pi peripherals (M-16), firmware backup (M-17), B1 detector
  uncommissioned (PR 75 merged), B5/B6 shorts (open, M-15).
- Obsolete with Mom: "owner instructions passed on by Mom are the owner's" (`mom-authority`), Mom's
  merge and version authority, Mom's 20-minute check and handbook rebuild (replaced by Ron's charter,
  D-219). "Only the owner's answers are approvals" (M-12) carries over unchanged.
- Chosen by a session, not the owner (Mom's own note): the MUTE default N. Left as built; raise only if
  a MUTE change comes up.

## What changes in the records

- `questions.md`: Q-067 (confirm six Mom-era design reports, multi-pick) and Q-068 (SAFETY: X13/X14
  and the widening path).
- `decisions.md`: unchanged until the owner answers. U- and M- statuses are updated then.
- Phase 2 (line-by-line review of `main`) checks `main` against M-01 to M-17 and the answers.
