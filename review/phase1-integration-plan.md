# Phase 1 integration plan (2026-12-19)

From the verified Phase 1 review (`review/phase1-2026-12-19.md`, 63 items at `main` `247f7bf`). Every
merge still needs the owner's approval at the PR's current head, and Ron merges one PR at a time with
`--match-head-commit`. Nothing here moves hardware, and nothing on this list makes a power decision.

## 1. Merge now (review clean; only the owner's approval at the head is missing)

Independent of each other unless noted:

| Order | PR | What | Note |
|---|---|---|---|
| 1 | #95 | Cirkitt: safe temp-file writes | small fix the Cirkitt audit asked for |
| 2 | #89, then #90, #91, #92, #93 | Cirkitt stack A (circuit, animation, scope, DCC decode, LIVE panel) | stacked: each retargets to `main` after the one below merges; who rebases is Q-032 |
| 3 | #117 | Block occupancy lights, Pi side | must land before #139 |
| 4 | #74 | `mega_feed` autostart unit | merging enables nothing; before enabling on the new Pi, replace the hard-coded `/dev/ttyACM0` with the Mega's by-id path (safety note in the review) |
| 5 | #146, #148 | `BD-FLOW`'s Mega pin test and BD20 bench test sketches | bench-only, consistent with D-213 and the power ban |
| 6 | #136, #140, #138 | KITT LINK Sensors lights (view only), Statistics peaks, Alarms tab design | need CI on the current head first |

## 2. Rebase, then merge

| PR | Do first |
|---|---|
| #109 | after #74: rebase (52 behind), resolve the `mega_feed.py` and README conflict with #74, keep the READY gate that keeps bar letters away from bench sketches |
| #139 | after #109 and #117: rebase so its diff is only its own commit |
| #102 | retarget from `feature/epicac` (merged) to `main`, run CI |
| #133 | after #132's final head |
| #120 | after #96 and #98 are fixed |

## 3. Close as superseded (owner's yes, one batch)

Nothing is lost: each is contained in another item or already on `main` (ancestry checked).

- #85, #104, #110, #119, #128: all contained in #132, which becomes the single inventory PR.
- #100, #125: contained in #127.
- `feature/kitt-mega-pca-bar`: contained in #109.
- `wip/power-lamp`, `backup/local-main-lamp-2026-12-12`: content on `main` since 699b045, later replaced by `kitt_mega`.
- `feature/bos1-rfid-housing`: contained in `feature/bos-1`.
- `feature/rfid-reader-jmri`: sketch already on `main`; its JMRI bridge was rejected (D-004); its udev rule could give the RFID name to the CSB1's port (safety note).

Salvage, then close (keep the useful part in a new small PR first):
- #106: keep the routing checker and its tests; the wiring facts contradict D-213 and D-214.
- `feature/turnout-signal`: keep the printable signal CAD; the aspect doc is replaced by #129.
- `wip/block-signals`: keep the three RFID bench sketches; the Pi package breaks D-002 and D-003.

## 4. Needs changes (each becomes a handoff packet)

| Area | Items | Main change |
|---|---|---|
| Inventory | #132 (single vehicle), #108, #114, #113, #123 | retarget #132 to `main`, mark destroyed hardware (D-206), relabel Mom-era design choices as M- records, apply D-203 and D-210 |
| Cirkitt | #94, #96, #97, #98 | #94: detector commissioning is a developer-level, audited action (permission-modes X12); #96: temperature bar to PCA9685 0x43 (Q-035); #97/#98: refresh against D-203, D-204, M-03 |
| KITT LINK | #127, #144, #130, #107 | #127: retarget and rebase the BMS stack; #144: night mode option B (D-102); #130: developer-mode gating and `admin` word; #107: update for merged steps and the new Pi |
| Track and wiring docs | #99, #101, #103, #118, #147 | apply D-213 (BD20 on the red feeder), D-214 (double gaps), D-210 (PWM-L-/PWM-S-); #147: align the incident record with D-206 and D-215 and do not show GFCI as decided |
| Mega lights | #118 | missing `preview.png`; light wiring matches the PCA9685 design |
| BOS-1 | `feature/bos-1` | split into separate PRs (BOS-1 reader, beer elevator, turnout node board); **safety**: the elevator protocol restarts the train on LOADED while the cart is still down, so hold the train until the elevator reports BOTTOM; elevator signals wired straight to Pi GPIO can back-feed an unpowered Pi (relevant to Q-011) |
| Fault notes | `feature/test-track-sensor-design` | its fault section conflicts with D-206; update for D-213, D-214, D-215 |

## 5. Held for the owner

| Item | Waits on |
|---|---|
| #143 | Q-014 (watchdog); then the bench test on the surviving Mega |
| #134 | the throttle lap widening (U-09, unproven) against the M-01 caps |
| #135 | LIVE TEST light design answers |
| #137, #141 | **safety**: timing-only separation of two trains as an exception to D-001, to be confirmed in the Ron era |
| #105, #121, #122, #129, `feature/control-enclosure` | Q-033 default controller, Q-044 bus, D-203 scope, Q-011/Q-012 power |

## 6. Questions for the owner

The reviewers raised 137 questions across the 63 items. Ron consolidates them into a short list mapped
to the existing Q-numbers before putting any on the dashboard (Workflow 2).

## 7. Next

Workflow 2: consolidate the owner questions; write the handoff packets for sections 2 and 4 and the
interim packets (Cirkitt stack, BOS-1 split, `BD-FLOW` follow-ups, Mom's up-for-grabs designs); a
completeness check. Then the dashboard merge queue shows section 1 as ready for approval.
