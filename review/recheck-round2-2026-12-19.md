# Batch review of eight PR heads (2026-12-19)

## #99 at 102f7e6: ready

- All findings from the batch review are fixed. The I2C list at docs/fridge-research.md:50-58 now matches main's docs/block-lights.md:192-193 (0x40/0x41, 0x42, 0x43, 0x44/0x45, 0x46, 0x48 to 0x4B, 0x50 to 0x57, 0x58 to 0x5B, 0x70), and it says #121 and #129 may still change the turnout plan. The fridge row rule at :127-128 excludes the whole reserved list (0x40 to 0x4B, 0x50 to 0x5B, 0x70). 0x47 is also excluded, which only makes the rule stricter. The PWM-L-01/02 tags are described as #103's proposal, not yet in the inventory (:52); D-210 sets only the prefixes, so that matches. Section 7 has question 7, own controller (D-203), at :140-141.
- Changes since 234257f: one commit, 102f7e6, docs only (docs/fridge-research.md). Nothing unexpected. No open question is stated as decided, no M-/U- record is presented as approval, and no safety rule is touched.
- No new merge since the reviewed head. The earlier merge 2ce6352 (58d3a62 + 187c13b) was already checked. The PR is 0 behind main (187c13b), and git merge-tree with main gives the PR's own tree (5899eee), so the merge is clean.
- CI 'tests' passed twice on 102f7e6. The body records the update, says CI passed on 102f7e6, and ends with 'for-ron: ready for review at 102f7e6'.

Not verified:
- Sensor datasheet figures.
- PRs #121 and #129 themselves (the address list was checked against main only).
- Did not run the tests locally; relied on CI.
- Owner approval of this head.

## #101 at 2477cd7: needs changes

- Not fully fixed (batch finding on Mom-era board choices). The lines the batch review named are fixed: :102 'that block's board (type open)', :108-110 main and siding sharing one board marked as Mom's handbook record, unproven, board type open, :163 'that hut's controller', :198 LED drivers marked as a Mom-era record. The same assumption is still in other lines this PR adds (the whole file is new against main): docs/full-size-layout.md:15 'one Arduino per block, with a turnout's main and siding sharing one' (states the Mom record as the plan, without the label :109-110 now has), :125 'with one Arduino per block', :202 heading 'Pi to many Arduinos', and :208 'one Arduino per block means 20-plus boards'. This contradicts the same doc at :236-237 ('The board type per hut is open until Phase 1 compares the proposals') and the body's own open questions ('the board type per hut', no Q-id yet). The body's first line also says 'one Arduino per block'. Suggest 'one board per block (type open, D-203)' at :15, :125 and :208, and the Mom-record label on the main/siding sharing at :15.
- The other batch findings are fixed. docs/README.md:40 reads 'about 100 ft now, room for 170 ft, D-224'. M-03 is 'superseded by D-218' (:157). M-01 is stated as recorded: 6313 forward only, cap 24, 645 cap 60, reverse only at speed 0 with a separate approval (:373-374). The ground wording is bus-neutral with Q-044 (:253). The Pi supply is 'model open, Q-047' (:275). Section 7 says each power-on needs a yes of the owner or the person at the hardware (D-215, :268-269). The fridge stock rule is Mom's record, unproven (:301-302).
- Changes since 8cb8de8: one commit, 2477cd7, docs/full-size-layout.md and docs/README.md only. The new wording matches decisions.md (D-215, M-01, D-218, D-224). No unproven M-/U- record is presented as approval. No safety rule is weakened; section 12 keeps D-001.
- No new merge. The earlier merge 314f962 (8a43302 + 187c13b) was already checked. The PR is 0 behind main, and merge-tree with main gives the PR's own tree (6e3d975), so it is clean.
- CI 'tests' passed twice on 2477cd7. The body names the README line, says CI passed on 2477cd7, and ends with 'for-ron: ready for review at 2477cd7'.

Not verified:
- Section 7 numbers (5 A trip, 80 % rule) and the BD20 12 A rating.
- PR #121 and feature/block-hut, so the summarised hut proposal (for example :238-239, :254 RS-485 adapter attributed to PR 121) was not re-read against the source.
- Which boards BD-FLOW's proposals name, so whether 'Arduino' would turn out right is unknown; the finding is that the doc states it while saying the type is open.
- Did not run the tests locally; relied on CI.
- Owner approval of this head.

## #102 at 83e8238: ready

- The current head is 83e8238, not 54a4680. Commit 83e8238 'EPICAC: huts row title neutral while the bus is open (Q-044)' changes only kitt/epicac.toml:51-53: the title is now 'Pi - block huts (bus open, Q-044)', with a neutral comment above it. This matches docs/epicac.md:268. No test checks the title (tests/unit/test_epicac.py:74 checks group ids only), and git grep finds no other use of the old string. CI 'tests' passed twice on 83e8238.
- All findings from the batch review are fixed at 83e8238. Section 3.2a is bus-neutral, with M-04, D-207 and Q-044, and D-203 is noted (docs/epicac.md:135-143). kitt/epicac.toml no longer says the Maestro was dropped from every design; it says D-218 supersedes M-03 (:56-58). The epicac.py docstring is neutral (services/pi_services/epicac.py:3-4). Section 7.4 gives 79f29bb as on feature/control-enclosure, not main, with the owner's approval as 'Mom recorded ... U-05, unproven' (docs/epicac.md:257). The enclosure Mega is marked as U-07, superseded by D-203 (:291). 0x48 to 0x4B are given as reserved per block-lights.md:192-193 (:106). D4 is subtracted in the pin table (:91-96), and the arithmetic 34, 33, 32, 25, 24 is consistent.
- Changes since 6f57186: two commits (54a4680 and 83e8238), linear, no merge. Docs, comments, a docstring and one displayed string. No behaviour change beyond the title, no port, no command path. The D-203 and D-218 paraphrases match decisions.md. No unproven M-/U- record is presented as approval, and no safety rule is touched.
- No new merge since the reviewed head (2143afa was already checked). The PR is 0 behind main, and merge-tree with main gives the PR's own tree (6ec3570), so it is clean.
- The PR body has been updated since the draft was written: it now records the title change in 83e8238 and ends with 'for-ron: ready for review at 83e8238'. Remaining, not blocking: its Tested line still names only the CI run on 54a4680 (runs 50532648885); CI on 83e8238 did pass.

Not verified:
- Did not run kitt_inventory --pins, so the free-pin figure of 34 (and the hand-subtracted 33/32/25/24) is unchecked.
- Did not run the tests locally; relied on CI on 83e8238.
- Did not re-read beer_signal.py and the code paths of epicac.py; only the diff since 6f57186 (docstring, toml comment and title).
- PRs #121 and #129 for their 0x48 to 0x4B plans.
- Owner approval of this head.

## #107 at 70a0325: ready

- The blocking-level item and the first two nits from the batch review are fixed. CV29 = 34 is cited as M-15, Mom's record, unproven, not on main, in both places (docs/safe-start-design.md:125, :242). The login autostart line is in the past tense, and the replacement Pi has none yet (:58). The <t> 'prints nothing' line is limited to a loco the CSB1 did not know or whose speed does not change, and says a loco left at e-stop does answer (:145-147). This matches main's docs/lap-test.md:100-101. The body's 'Decisions relied on' now includes M-15 and R-23.
- Two nits from the batch review remain, neither misstates a decision: the table's 'Today' column at :165-172 still describes the state before PR #124 (eb7c37e, on main), and the body still cites docs/lap-test.md:95-101 for question 1 while the doc cites :98-104 (both ranges include the approval at :98-99).
- Changes since 24f8d2a: one commit, 70a0325, docs/safe-start-design.md only. Nothing unexpected. No open question is stated as decided. M-15 is now labelled unproven. No safety rule is weakened.
- No new merge. The earlier merge e9af595 (0f5605f + 187c13b) was already checked. The PR is 0 behind main, and merge-tree with main gives the PR's own tree (8e81197), so it is clean.
- CI 'tests' passed twice on 70a0325. The body says CI passed on 70a0325 and ends with 'for-ron: ready for review at 70a0325'.

Not verified:
- CommandStation-EX 5.6.6 source claims (LocoSlot, DCC::estopAll, issueReminders).
- Decoder findings (645 CV122, 6313 CV29) from files on the failed Pi.
- Did not run the tests locally; relied on CI.
- Owner approval of this head.

## #113 at 3d1ccb5 (current GitHub head and tip of origin feature/hardware-reference, same as named; single commit on 3c693fe; merge base with origin/main 187c13b = main tip): needs changes

- docs/hardware-reference.md:17-20 is now false. It says 'the USB hub and the Logitech receiver were also on the Pi but are not on H6's list'. Ron's coordination commit 2280066 (12:56:43, about three minutes after 3d1ccb5) added both to family/H6-check-connected-equipment.md (:19-20). H6 also marks it as 'to confirm' whether each was plugged in at the time, so the doc's 'were also on the Pi' states as fact something H6 leaves open. The owner's rule for this doc is 'can't have any errors in this'. Fix: cite H6's list with the hub and receiver included, and say whether they were connected is to be confirmed in H6 (or say only that everything connected during the fault is checked in H6). The body's batch-review bullet ('which is H6's to add') needs the same fix.
- Body: the 'for-ron: ready for review at 3d1ccb5' line sits in the middle of the description and the older '## What' section follows it, so the body does not end with the for-ron line. The body was laid out the same way at 3c693fe.
- Fixed from the batch review: the Maestro row (docs/hardware-reference.md:50) now says Mom reported one kept as a spare (M-03 record), PR #132's inventory lists it that way, and main's inventory has it as planned until #132 merges. That is true whichever PR merges first and matches #132's maestro item. raspberry-pi-5.toml has the new title and a first post-fault note (D-206, H1, H3, Q-047). nce-bd20.toml:13 gives the 5 A rating as the EX-CSB1's, says KITT's CSB1 was lost and asks for a recheck against the replacement (Q-047). The Pi USB socket question is marked moot for the lost Pi (:103). Body nits fixed: the PR #114/D-226 line and the merge order statement.
- Diff 3c693fe..3d1ccb5 touches only docs/hardware-reference.md, nce-bd20.toml and raspberry-pi-5.toml. Nothing unexpected. No open question is stated as decided (Q-033 and Q-047 are open), no Mom record is presented as owner approval, and no safety rule is touched.
- Merges: no new merge this round (c3c7468 was checked before). merge-tree of 3d1ccb5 with origin/main and with #132 (a881488) is clean.
- CI: both 'tests' runs on 3d1ccb5 are SUCCESS. My local run of test_hardware_parts on an export of 3d1ccb5: 21 tests, OK (1 skipped).

Not verified:
- Full suite not run locally; relied on CI.
- No part-file fact checked against its datasheet or URL.
- README conflict with #89 not checked (left for whichever merges second).
- Did not re-read the full 2,896-line part-file diff; only this round's 3-file diff.

## #123 at dd4d253 (current GitHub head and tip of origin feature/hardware-reference-2, same as named; parent 3147fa5, a merge of 7c9efaa and #113's 3d1ccb5; base feature/hardware-reference = 3d1ccb5 = merge base): needs changes

- Inherited from #113: docs/hardware-reference.md:17-20 says the USB hub and the Logitech receiver 'were also on the Pi but are not on H6's list'. Since coordination 2280066 added both to H6, that is false, and H6 marks whether they were connected at the time as to be confirmed. Fix it in #113 and merge #113's new head in again.
- Body: as in #113, the 'for-ron: ready for review at dd4d253' line is followed by the older '## What' section, so the body does not end with it. In that older section, the bullet 'servos and lights run on PCA9685 boards (M-03, U-01)' sits under 'It follows what Mom reported ... as owner decisions' and still reads as a choice the PR follows for servos. The doc's PCA9685 row (:85) now says the turnout servo controller type is open (Q-033), M-03 is superseded by D-218, and U-01 is not a decision (D-204). The body bullet should say the same.
- Fixed from the batch review: the PCA9685 chip row (docs/hardware-reference.md:85) no longer says 'were chosen'. It bases the lights on what is on main (0x43 at docs/pi-temp-bar.md:86-88 on origin/main, Q-035; Mega I2C, Q-037; both answered by Ron) and on D-210's prefixes, and says the turnout servo controller type is open (Q-033). The records intro (:61-64) says the M- and U- records are Mom-reported, names later D- records and names Mom once. The candidate supplies table points to Q-012 and Q-011 and says nothing is chosen (:135). The inherited Maestro line (:50) is fixed through the 3d1ccb5 merge.
- Merge 3147fa5 has parents 7c9efaa and 3d1ccb5. git merge-tree --write-tree 7c9efaa 3d1ccb5 gives f2dde21, the same as the commit's tree, so it is a clean normal merge with no hidden edits. dd4d253 touches only docs/hardware-reference.md. merge-tree of dd4d253 with #113 and with #132 is clean.
- The diff 7c9efaa..dd4d253 weakens no safety rule, states no open question as decided and presents no M- or U- record as owner approval.
- CI: both 'tests' runs on dd4d253 are SUCCESS. My local run of test_hardware_parts on an export of dd4d253: 25 tests, OK (1 skipped).

Not verified:
- Full suite not run locally; relied on CI.
- PCA9685, optocoupler, diode, MAX485, resistor, LD1117 and Mean Well facts not checked against datasheets.
- README conflict with #89 and the retarget to main after #113 merges not checked.

## #132 at a881488 (current GitHub head, same as named; one commit on fcd8200; merge base with origin/main 187c13b = main tip): needs changes

- hardware/wiring/inventory.toml:1448 (pca9685_servo_h0) still reads 'Hut-0 map (Mom-reported, unproven (U-03); the owner's approval of PR #132 at its head confirms it): 0x42 is the servo board on every hut; its own OE on D46 with a pull-up'. docs/inventory.md:163 marks 'OE on D46: proposal', the body says approval does not cover the servo OE on D46, and U-03 in decisions.md:150 records only '0x42 reserved'. Merged as written, main says the owner's approval confirmed D46. The same D46 claim appears without any U-03 label at :619 (pca9685_servo_h1) and :659 (pca9685_servo_h2): 'Hut map: servo board 0x42 with its own OE on D46'. That also makes the body's sentence 'every "Hut map" and "Hut-0 map" line says Mom-reported, unproven (U-03)' false. Under the same label, :1495 (rs485_h0) says approval confirms 'every hut has RS-485 on Serial1 + DE/RE on D22', but U-03 records only 'RS-485 pins free' and the bus is open (Q-044, needs-owner). Fix: keep only 0x42 under the U-03 label on :1448, mark D46 as a proposal there and on :619 and :659, and on :1495 say U-03 keeps the pins free and the bus is open (Q-044).
- hardware/wiring/inventory.toml:1747 (turnout_motors) reads 'Mom-reported (M-02, M-03, U-01). Owner 2026-12-12 (...): servos on a PCA9685 at 50 Hz on the Mega's I2C'. M-03 is superseded by D-218 (decisions.md:124), D-204 says U-01 is not a decision, and the turnout servo controller type is open (Q-033, needs-owner again in questions.md:75). The maestro row (:153) and #123's PCA9685 row now say this; this row does not. It follows the packet's relabel table (W-inventory-132.md:188), so Ron may choose to accept it. Suggested fix: add 'M-03 superseded by D-218; the controller type is open (Q-033)'.
- For Ron, a coordination fix and not a change to this PR: inventory.toml:263 (psu_csb1) says 'check in H6 before reuse' as the packet asked (W-inventory-132.md:272). family/H6-check-connected-equipment.md on coordination has no row for the CSB1's supply; it lists only the Pi power supply and power bar. Add it to H6, as 2280066 did for the hub and receiver.
- Fixed from the batch review: dip_h0 has first note 'Planned, not decided: Q-044' and a note that it is a PR #105 proposal outside U-03 (inventory.toml:1474-1475). rs485_h0 has the Q-044 first note (:1494). The body lists both under 'Hut-0 bus rows' and explains the nine reserved pins. docs/inventory.md:147-178 gives U-03's five allocations as decisions.md U-03 records them, adds a Basis column to every table row, and moves block lights, stop lights and EPICAC to 'Proposals from other PRs, not approved by this one'. The body states 'Approving this PR at its head confirms U-03 as recorded, and nothing more'. tests/unit/test_kitt_inventory.py:110-129 names psu_huts, rs485_pi, cat5e_hut_bus, rs485_h0, dip_h0 and psu_lift and asserts the first note. lift_relays (:799) now quotes D-228 correctly.
- Diff fcd8200..a881488 touches only docs/inventory.md, hardware/wiring/inventory.toml and the test. No safety rule is weakened. Q-035 is listed under decisions relied on and Ron answered it in questions.md:77.
- Merges: no new merge commit this round. merge-tree of a881488 with origin/main, with 3d1ccb5 (#113) and with dd4d253 (#123) is clean.
- CI: both 'tests' runs on a881488 are SUCCESS. The body ends with 'for-ron: ready for review at a881488', then the attribution line. My local rerun on an export of a881488: test_kitt_inventory ran 92 tests, OK; the checker gave 'OK no problems found', 25 free of 70.

Not verified:
- Full suite and Cirkitt tests not run locally (they do not import on Windows); relied on CI.
- Older hand conflict resolutions in 3a8f4ac, 599ef3c, 684d7aa not re-reviewed (unchanged this round).
- Notes outside the Hut map, U-03 and M-03 lines were not re-read line by line for other superseded Mom-era wording.
- Did not check whether psu_mega or other supplies on the fault path also need H6 rows.
- Nothing checked on hardware.
