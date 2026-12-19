# Phase 1 completeness check (2026-12-19)

Checked: the 63 items in `review/phase1-2026-12-19.md` (at `main` `247f7bf`) against
`review/phase1-integration-plan.md`, the 13 new packets in `family/`, `decisions.md` (to D-221),
`questions.md` (to Q-045) and `review/phase1-owner-questions.md`. Read only on the KITT clone
(`git show`, `git log`, `git grep`). Packets edited only for the small defects listed in section 4.

## 1. Result

| Check | Result |
|---|---|
| Items placed in the plan | 63 of 63 (section 1: 13, section 2: 5, section 3: 15, section 4: 20, section 5: 10) |
| Items that need work with a packet | 28 of 28 (needs-changes 20, rebase-then-merge 5, salvage-then-close 3) |
| Follow-up work on other items with no packet | 2: #74 (by-id path before enabling), #143 (D-216 bench test, then rebase) |
| Packets with all 10 sections | 13 of 13 |
| Line ranges spot-checked with `git show` | 3 to 7 per packet, about 65 in all; all matched |
| Personal names, em or en dashes, the banned word | none in the 13 packets (logins only) |
| Safety findings in the records | 34 that need an action or a decision: 30 acted on in a packet, the plan or the owner questions; 2 gaps (#74, #143); 2 left to Ron (#109 coupling, force-push rule) |
| Stale against `decisions.md` | packets fixed for D-216, D-217, D-218; the plan and the owner questions file still stale (section 5) |

## 2. Items, plan place and packet

Plan section numbers refer to `review/phase1-integration-plan.md`. "None needed" means the item needs
only the owner's approval or the owner's close yes.

| # | Item | Recommendation | Plan | Packet |
|---|---|---|---|---|
| 1 | PR #89 | merge-candidate | 1 | `W-cirkitt-stack-a` (check and report) |
| 2 | PR #90 | merge-candidate | 1 | `W-cirkitt-stack-a` |
| 3 | PR #91 | merge-candidate | 1 | `W-cirkitt-stack-a` |
| 4 | PR #92 | merge-candidate | 1 | `W-cirkitt-stack-a` |
| 5 | PR #93 | merge-candidate | 1 | `W-cirkitt-stack-a` |
| 6 | PR #94 | needs-changes | 4 | `W-cirkitt-stack-a` |
| 7 | PR #95 | merge-candidate | 1 | `W-cirkitt-stack-a` |
| 8 | PR #96 | needs-changes | 4 | `W-cirkitt-stack-b` |
| 9 | PR #97 | needs-changes | 4 | `W-cirkitt-stack-b` |
| 10 | PR #98 | needs-changes | 4 | `W-cirkitt-stack-b` |
| 11 | PR #120 | rebase-then-merge | 2 | `W-cirkitt-stack-b` |
| 12 | PR #74 | merge-candidate | 1 | **none**: the by-id change before enabling has no packet (R-12 in the owner questions) |
| 13 | PR #109 | rebase-then-merge | 2 | `W-mega-firmware-chain` |
| 14 | PR #117 | merge-candidate | 1 | none needed; doc labels are optional step 6 of `W-mega-firmware-chain` |
| 15 | PR #118 | needs-changes | 4 | `W-mega-firmware-chain` |
| 16 | PR #139 | rebase-then-merge | 2 | `W-mega-firmware-chain` |
| 17 | PR #143 | hold-for-owner | 5 (stale: Q-014 answered, D-216) | **none**: bench test and rebase have no packet |
| 18 | PR #146 | merge-candidate | 1 | none needed |
| 19 | PR #148 | merge-candidate | 1 | none needed |
| 20 | `feature/kitt-mega-pca-bar` | superseded-close | 3 | none needed (Q-059 batch) |
| 21 | `wip/power-lamp` | superseded-close | 3 | none needed |
| 22 | `backup/local-main-lamp-2026-12-12` | superseded-close | 3 | none needed |
| 23 | `feature/test-track-sensor-design` | needs-changes | 4 | `W-track-docs-refresh` part B |
| 24 | PR #85 | superseded-close | 3 | none needed (named in `W-inventory-132`) |
| 25 | PR #104 | superseded-close | 3 | none needed |
| 26 | PR #108 | needs-changes | 4 | `W-inventory-132` |
| 27 | PR #110 | superseded-close | 3 | none needed |
| 28 | PR #114 | needs-changes | 4 | `W-inventory-132` |
| 29 | PR #119 | superseded-close | 3 | none needed |
| 30 | PR #128 | superseded-close | 3 | none needed |
| 31 | PR #132 | needs-changes | 4 | `W-inventory-132` |
| 32 | PR #133 | rebase-then-merge | 2 | `W-inventory-132` |
| 33 | PR #113 | needs-changes | 4 | `W-inventory-132` |
| 34 | PR #123 | needs-changes | 4 | `W-inventory-132` |
| 35 | PR #100 | superseded-close | 3 | none needed (named in `W-kitt-link-bms`) |
| 36 | PR #125 | superseded-close | 3 | none needed (named in `W-kitt-link-bms`) |
| 37 | PR #127 | needs-changes | 4 | `W-kitt-link-bms` |
| 38 | PR #136 | merge-candidate | 1 (CI on head first) | none needed |
| 39 | PR #138 | merge-candidate | 1 | none needed |
| 40 | PR #140 | merge-candidate | 1 (CI on head first) | none needed |
| 41 | PR #144 | needs-changes | 4 | `W-kitt-link-bms` |
| 42 | PR #102 | rebase-then-merge | 2 | `W-kitt-link-bms` |
| 43 | PR #130 | needs-changes | 4 | `W-kitt-link-bms` |
| 44 | PR #134 | hold-for-owner | 5 | none until Q-049 |
| 45 | PR #135 | hold-for-owner | 5 | none until Q-052 |
| 46 | PR #137 | hold-for-owner | 5 | none until Q-050 |
| 47 | PR #141 | hold-for-owner | 5 | none until Q-050 |
| 48 | PR #107 | needs-changes | 4 | `W-kitt-link-bms` |
| 49 | PR #99 | needs-changes | 4 | `W-track-docs-refresh` part B |
| 50 | PR #101 | needs-changes | 4 | `W-track-docs-refresh` part B |
| 51 | PR #103 | needs-changes | 4 | `W-track-docs-refresh` part B; `G-equipment-tag-rules` feeds it |
| 52 | PR #105 | hold-for-owner | 5 | none until Q-054, Q-033, Q-044 |
| 53 | PR #106 | salvage-then-close | 3 | `W-salvage-three` |
| 54 | PR #121 | hold-for-owner | 5 | none; its IR parts feed `G-turnout-clearance` |
| 55 | PR #122 | hold-for-owner | 5 | none |
| 56 | PR #129 | hold-for-owner | 5 | none until Q-055 |
| 57 | PR #147 | needs-changes | 4 | `W-track-docs-refresh` part A |
| 58 | `feature/control-enclosure` | hold-for-owner | 5 | none; `G-certified-psu` feeds it |
| 59 | `feature/turnout-signal` | salvage-then-close | 3 | `W-salvage-three` |
| 60 | `wip/block-signals` | salvage-then-close | 3 | `W-salvage-three` |
| 61 | `feature/bos-1` | needs-changes | 4 | `W-bos1-split` |
| 62 | `feature/bos1-rfid-housing` | superseded-close | 3 | `W-bos1-split` item 6 (contained check) |
| 63 | `feature/rfid-reader-jmri` | superseded-close | 3 | none needed |

The five `G-` packets cover Mom-era hand-offs, not review items; each names the review items it draws on.

## 3. Packet checks

| Packet | Sections | Line ranges spot-checked (all matched) | Names, dashes, banned word |
|---|---|---|---|
| `W-cirkitt-stack-a` | 10 | `CLAUDE.md:14-22, 84-86`; `docs/permission-modes.md:23, 289`; `kitt_admin.py` `audit` and `is_developer`; `cirkitt_test.py:252, 289-293` and `cirkitt_test_gui.py:28-32` on `feature/cirkitt-test` | clean |
| `W-cirkitt-stack-b` | 10 | `docs/pi-temp-bar.md:80-104`; `kitt_mega/README.md:31-35`; `kitt-system.toml:328-334, 592-599` on `feature/cirkitt-temp-bar`; `cirkitt_edit.py:40`; `kitt-system.toml:148-153` on `feature/cirkitt-regulator-check` | clean |
| `W-inventory-132` | 10 | `inventory.toml` at `3a8f4ac` lines 49, 59, 70, 108-112, 706, 1321, 1336, 1716; `kitt_inventory.py:739`; `docs/equipment-tags.md:155-157` at `9d6242a`; `docs/hardware-reference.md:50` at `9e9134e` | clean |
| `W-kitt-link-bms` | 10 | `link_admin.py:34-60`; `docs/link-monitor.md:224, 257`; `docs/kitt-link-throttle-panels.md:195, 214`; `link_plan.py:38-43`; `docs/kitt-link-bms.md:181` on `feature/bms-tab` | clean |
| `W-mega-firmware-chain` | 10 | `mega_feed.py:288-293, 655-670` and `test_mega_feed.py:646-649, 662` at `96d61c5`; `mega_pin_test.ino:515` at `cbc6471`; block-lights `README.md:8, 13-15` at `97b0ac6` | clean |
| `W-track-docs-refresh` | 10 | `docs/om/full-layout.md:36-37`, `incident-2026-12-15.md:5, 33`, `commissioning.md:87` at `5def1ed`; `equipment-tags.md:70`; `full-size-layout.md:60-63, 334-337`; test-track `README.md:25-30` | clean (the test-track README itself has a personal name; the packet tells the worker to replace it) |
| `W-bos1-split` | 10 | `PI_PROTOCOL.md:21, 36`; elevator `main.py:49, 135, 673, 705, 711, 721`; `main_breadboard.py:53-55`; `rfid_test_standalone.py:125`; `pcb/README.md:5, 7`; `pcb_v1/README.md:5` | clean |
| `W-salvage-three` | 10 | `table_routing.py:40, 513-524`; `test_table_routing.py:62-64, 100, 167`; `inventory.toml:321`; `docs/link-monitor.md:754`; turnout-signal `README.md:9, 58` | clean |
| `G-turnout-clearance` | 10 | `docs/permission-modes.md:291`; `right_of_way.py:34-36`; `occupancy.py:1381-1383`; `docs/commissioning.md:66-67` | clean |
| `G-delivery-runs` | 10 | `docs/routes.md:45`; `docs/SAFETY.md:7-8, 19`; `myAutomation.ino` alias 42 at line 20 | clean |
| `G-equipment-tag-rules` | 10 | `equipment-tags.md:24-25, 70, 81, 100` at `9d6242a`; `inventory.toml:1321, 1716` at `3a8f4ac` | clean |
| `G-pca9685-research` | 10 | `docs/hardware-reference.md:61, 84` at `9e9134e`; `inventory.toml:1494` at `7074bc9`; `docs/cror-signals.md:221-223`; `docs/dcc-accessory-turnouts.md:153, 186, 451` | clean |
| `G-certified-psu` | 10 | `docs/SAFETY.md:12`; `ex-csb1.toml:15-26` and `docs/hardware-reference.md:104-114` at `9e9134e`; `POWER.md:4-5, 46-49`; `control_panel/README.md:20-28`; `docs/om/products.md:15-19`; `inventory.toml:151-181` on `main` | clean |

All 13 give model, effort, `ultracode` and a token estimate in section 7, and a branch in section 6.

## 4. Fixed in the packets

1. **D-216, D-217, D-218 were not applied.** The owner answered Q-014 (watchdog yes after the
   `wdt_bench` bench test), Q-034 (Cirkitt tab requires developer mode) and Q-043 (Maestro allowed
   again, superseding M-03) at 06:52 to 06:55 UTC; the packets still called them open.
   - `W-mega-firmware-chain`: header, reading list, overlaps, section 9 and report-back now cite
     D-216; #143 stays out of this task as the owner's hardware step; step 6 cites D-218.
   - `W-cirkitt-stack-a`: the tab gate is D-217's change (Cirkitt backlog 7, `T-cirkitt`), not this
     task; the per-record X12 check stays; Q-034 removed from open questions; D-217 added to section 4.
   - `W-cirkitt-stack-b`, `W-inventory-132`, `W-kitt-link-bms`, `W-track-docs-refresh`,
     `W-bos1-split`, `G-turnout-clearance`, `G-equipment-tag-rules`: Q-043 "open" replaced by D-218
     in done-means, decisions, likely questions and report-back.
   - `W-kitt-link-bms`: D-217 recorded; Cirkitt tab gate row updated.
   - `G-pca9685-research`: watchdog answer cites D-216.
2. **Safety findings missing from packets, added:**
   - `W-kitt-link-bms`: #102 stays read only; a later EPICAC letter path needs the owner's yes, goes
     through the one port owner and does not reuse the temperature-bar letters.
   - `W-kitt-link-bms`: 6313 retest answer points to R-20 (H6 before any drive or lap).
   - `W-track-docs-refresh`: #101 lines 334-337 (X13/X14, Mom-era M-10) to point at
     `docs/permission-modes.md` on `main`.
   - `W-bos1-split`: `pcb_v1/README.md:5` links the missing `render_top.png`.
3. **Cross-references:** `G-equipment-tag-rules` names `W-track-docs-refresh` part B as the #103
   rework and points to the `retired` fields that `W-inventory-132` adds.
4. **Wording:** `G-certified-psu` "power storey" corrected to "power design".

## 5. Safety findings and where each is acted on

| Item | Finding | Acted on in |
|---|---|---|
| #92 | demo packets for 6313 at step 28, above M-01's 24 (nothing sent) | `W-cirkitt-stack-a` section 9: no push to #92; a later PR may lower it |
| #93 | Cirkitt tab gated only by `--cirkitt-preview` | D-217; `W-cirkitt-stack-a` points to Cirkitt backlog 7 |
| #94 | commissioning not developer-gated, own audit file, OS user as `who` | `W-cirkitt-stack-a` done-means 2 |
| #96 | direct-pin 220 ohm bar could mislead a person wiring the bench | `W-cirkitt-stack-b` done-means 2 |
| #98 | RFID pin 17 or 19 open; turnout note keeps IR rule | `W-cirkitt-stack-b` section 9; `W-salvage-three` PR C |
| #120 | `regulator_w` used as a rating, 40 C assumption | `W-cirkitt-stack-b` done-means 4 |
| #74 | `/dev/ttyACM0` hard-coded; enabling is a separate owner yes | plan section 1; R-12. **No packet holds the code change** |
| #109 | `BarFeed` lost with the lamp socket (silent coupling) | `W-mega-firmware-chain` section 9: not fixed, noted in the PR. The review called it a finding to fix: **Ron to confirm** |
| #109, #139 | READY gate keeps bar and light letters from bench sketches | `W-mega-firmware-chain` section 2 and done-means |
| #139, #143 | stall other than I2C freezes the lights; watchdog bench test must pass first | D-216. **No packet for the `wdt_bench` run (backup first, owner's yes) or the #143 rebase** |
| #146, #148 | unplug hut wiring before bench sketches | their READMEs; no change needed |
| `feature/kitt-mega-pca-bar`, `wip/power-lamp`, `backup/local-main-lamp-2026-12-12` | never merge or flash | plan section 3; Q-059 |
| `feature/test-track-sensor-design` | direct Pi links need one port owner | `W-track-docs-refresh` sections 2 and 5 |
| #114 | re-survey read only; two names for one NVMe | `W-inventory-132` (#114 done-means; section 8) |
| #132 | lift relays vs D-001; "via Mom"; RS-485 off Serial0 | `W-inventory-132` items 9 and 4; Q-054 |
| #127 | do not bring Test & routes back as an admin tab | `W-kitt-link-bms` sections 1 and 9 |
| #144 | night colours keep occupied, clear and unknown apart | `W-kitt-link-bms` #144 row |
| #102 | later write path needs the owner's yes, avoid bar letters | `W-kitt-link-bms` section 9 (added) |
| #130 | new command path (owner, new era); 6313 untested; D-215 | `W-kitt-link-bms` #130 row; Q-051; R-20 |
| #134 | widening vs M-01; lamp needs a reflash without a backup; Pi-death gap vs `CLAUDE.md:15`; untested locos | plan section 5; Q-049, Q-048, R-16, R-20 |
| #135 | unpowered-enclosure gap | plan section 5; Q-052 |
| #137, #141 | timing-only separation as a D-001 exception | plan section 5; Q-050 |
| #105 | lift relay re-connects power | plan section 5; Q-054; `W-inventory-132` item 9 |
| #121 | Pi-offline refusal, ROUTE(101), mid-move foul, hold vs release, watchdog | plan section 5; `G-turnout-clearance` (Q1, Q4); R-26, R-28 |
| #129 | laps ignore signals until commissioning (its question 6) | plan section 5; Q-055 |
| #147 | test-oval turnouts with no IR check; nodes must refuse on unknown; powered checks vs the ban and D-208 | `W-track-docs-refresh` part A items 2, 4, 5 |
| #101 | X13/X14 text is Mom-era | `W-track-docs-refresh` part B (added) |
| `wip/block-signals` | run path drives lamps and takes another program's port | `W-salvage-three` (not salvaged) |
| `feature/bos-1` | restart on LOADED before BOTTOM; GPIO back-feed; STOP pull-up reads run; breadboard local mode | `W-bos1-split` PR 2; plan section 4; Q-053 |
| `feature/rfid-reader-jmri` | second reader on the Mega's port; udev rule; would drop CLAUDE.md safety section | plan section 3 (close) |
| Packets in general | force pushes | `W-inventory-132` and `W-mega-firmware-chain` allow `--force-with-lease` on PR branches; `FAMILY.md` step 7 and the other packets say never force-push. **Ron to decide one rule** |

## 6. Still missing

1. **#143 under D-216.** No packet or H-task covers the `wdt_bench` bench run (firmware backup first,
   owner's yes in that session, R-16) and the later rebase of #143 onto the merged #139. H4 does not
   mention `wdt_bench`. Plan section 5 still lists #143 as waiting on Q-014.
2. **#74 by-id path.** The unit uses `/dev/ttyACM0`. No packet owns the change to the Mega's
   `/dev/serial/by-id` path before the service is enabled on the new Pi (R-12). `W-mega-firmware-chain`
   points to it as "#74's follow-up". Options: a small packet, or add it to that packet after #74 merges.
3. **Plan and owner questions are stale against D-216 to D-218.** Plan section 5 row #143 (Q-014);
   `phase1-owner-questions.md` section 2 rows Q-014, Q-034, Q-043 and section 6 items 8, 9, 44, 45,
   65, 69, 72. Not edited here (outside this task's one file).
4. **Q-046 to Q-059 are not in `questions.md`.** Packets say "owner question, no Q-id yet" for
   questions that now have proposed ids (for example Q-047 replacement models, Q-054 lift relays,
   Q-056 layout length, Q-057 tag swap and node prefix, Q-058 Wiring tab vote). Once Ron adds them,
   the packets should cite the ids.
5. **Q-032 is circular.** Plan section 1 row 2 says "who rebases is Q-032"; Q-032 says "who rebases the
   stack is set in Ron's Phase 1 plan". `W-cirkitt-stack-a` and `-b` wait on it. Ron can answer it
   (order and assignment of work are Ron's) to unblock both packets.
6. **Cirkitt tab gate (D-217).** Only the contributor's own backlog 7 (`T-cirkitt`, last checkpoint
   2026-12-18) holds the change; `T-cirkitt` does not mention D-217.
