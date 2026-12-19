# Batch review of eight PR heads (2026-12-19)

## #99 at 234257f: needs changes

- Head matches 234257f. Base main, merge base 187c13b, 0 behind. The diff is the one file docs/fridge-research.md. No unexpected files.
- Merge 2ce6352 (58d3a62 + main 187c13b) is a normal merge. git merge-tree --write-tree gives 537f385, the same as the commit's tree. No conflict resolution. Merging into main is clean.
- Fixed: D-203, the ESP32 is no longer against a rule and the board is open, NODE- per D-225 (docs/fridge-research.md:89-92). Maestro allowed again per D-218, servo controller open (:93-95). D-206, the Mega's USB came from the destroyed Pi, Q-011 open (:97-99). Mom-era routing replaced by Ron's process (:4, :108).
- Partly fixed, I2C plan: :50-54 and :123 list only 0x40/0x41, 0x58-0x5B and 0x44/0x45. Main already reserves more in docs/block-lights.md:192-193: 0x42 turnout servos, 0x43 Pi temperature bar, 0x46 block lights, 0x48-0x4B turnout stop lights, 0x50-0x57 EEPROMs, 0x70 all-call (0x42/0x43 also in docs/pi-temp-bar.md:88). So the rule at :123 for the fridge row's PCA9685 address would allow addresses that are already taken. :52-53 also says 0x48-0x4B are only in the held PRs #121 and #129, but main already reserves them. Add these addresses to :123.
- Minor: :51 says 0x40/0x41 are 'tagged PWM-L-01 and PWM-L-02'. Those tags are #103's proposal; main's inventory has no PWM-L tags yet.
- Minor: Phase 1 owner question 2 (with D-203, may the fridge have its own controller) is not in section 7. The doc only says the board is open (:91), which matches the packet's answer.
- Docs only. No port, power or motion. No safety rule affected.
- The description has what changed, tested, not verified, decisions relied on (D-203, D-206, D-210, D-218, D-225), open questions and 'for-ron: ready for review at 234257f'. CI 'tests' passed twice on 234257f.

Not verified:
- Did not check the sensor datasheet figures.
- Did not read PRs #121 and #129 themselves; used main's address list in docs/block-lights.md.
- Did not run the tests locally. Relied on CI.
- Did not check owner approval at this head.

## #101 at 8cb8de8: needs changes

- Head matches 8cb8de8. Base main, merge base 187c13b, 0 behind. The diff is docs/full-size-layout.md and one line in docs/README.md. The current description does not mention the README line.
- Merge 314f962 (8a43302 + main 187c13b) is a normal merge. git merge-tree --write-tree gives e85b7ea, the same as the commit's tree. No conflict resolution. Merging into main is clean.
- Fixed: D-214 double gaps (docs/full-size-layout.md:67-70, :103). D-213 BD20 on the red feeder (:101-102). D-224 100 ft with room for 170 ft (:7-8, :15, :51-52, :208, :357). Turnout path no longer 'decided': authority D-228, controller type open Q-033 (:143-158, row 4 at :393). Bus open Q-044 (:212-214, row 7 at :396). Fault and D-215 power status (:262-269). X13/X14 point to permission-modes.md (:366-368).
- Not fixed, D-224: docs/README.md:40 still says 'Scaling plan for the full-size layout (about 170 ft)'.
- Mom-era choices stated as decided, against D-203 and the open Q-033: :108-109 says turnout main and siding 'share one Arduino, as the owner decided' (source is only Mom's handbook, history/mom-handbook-2026-12-12.md:418, no D- entry). :197 'LED drivers (decided 2026-12-12): lights go on their own PCA9685 boards on the hut's Mega'. :102 'that block's Arduino' and :162 'that hut's Mega' assume the board type. :15 does say the board count is open. Suggest marking :108-109 and :197 as Mom-era records with the board type open.
- M-01 misstated: :371 gives the test-track drive limits as '(6313 only, forward, cap 24)'. M-01 and main's docs/supervised-drive.md:17 also allow 645 up to step 60. It does not weaken anything because the doc says the limits do not carry over, but it should match M-01.
- Minor: :252-253 states the hut ground answer in terms of the 'RS-485 signal ground' while the bus is open (Q-044). :273 assumes a Pi 5 supply while Q-047 is open. Section 7 (:262-269) gives the D-215 conditions but not that each power-on needs a yes. :156 says 'M-03 as refined by D-204'; M-03 is superseded by D-218. :299 'as decided 2026-12-11' is Mom-era.
- Safety: section 12 keeps D-001 unchanged (two people and e-stop on the full layout, CSB1 sole authority, unknown = occupied or fouled, dry run). No weakening.
- The description has what changed, tested, not verified, decisions relied on, open questions and 'for-ron: ready for review at 8cb8de8'. CI 'tests' passed twice on 8cb8de8.

Not verified:
- Did not check the section 7 numbers (5 A trip, 80 % rule) or the BD20 12 A rating.
- Did not read PR #121 or feature/block-hut to confirm the summarised hut proposal.
- Did not run the tests locally. Relied on CI.
- Did not check owner approval at this head.

## #102 at 6f57186: needs changes

- Head matches 6f57186. Base main, merge base 187c13b (main tip), 0 behind. The diff against the merge base is the 6 files the description names (docs/epicac.md, kitt/epicac.toml, services/pi_services/beer_signal.py, services/pi_services/epicac.py, tests/unit/test_beer_signal.py, tests/unit/test_epicac.py). No unexpected files. The 5 code, config and test files have the same blobs as at f93f8a1; only docs/epicac.md changed after the merge 2143afa.
- Merge 2143afa (f93f8a1 + main 187c13b) is a normal two-parent merge. git merge-tree --write-tree gives 6758fb0, the same as the commit's tree. No conflict resolution. Merging into main is clean (rc 0).
- Earlier findings fixed: D-203 at docs/epicac.md:115 (3.2 heading), :179 (decision 1), :294-296 (M-07/U-07 superseded), and D-203 is in Decisions relied on. Temperature bar on PCA9685 0x43 with OE D5, free pins 33/26/25 at :92-97. Full reason for avoiding 0x42-0x47 at :105. Option A adapter wording made neutral at :48.
- Not fixed: neutral hut bus wording while Q-044 is open. docs/epicac.md:134-142 (3.2a, 'Later: a controller on the hut RS-485 bus') still says 'the RS-485 chain' and 'the Pi's RS-485 adapter'. The last commit to touch those lines is 75664e3 (Mom era). The PR body says 3.2a now follows D-203, and that is wrong: 3.2a has no D-203 wording.
- Contradicts D-218 and states Q-044 as decided, in this PR's diff against main: kitt/epicac.toml:51 title 'Pi - block huts (RS-485 bus)', :52 'the isolated USB-RS-485 adapter', :54-55 says the Mini Maestro was 'dropped from every design by the owner on 2026-12-12', which D-218 supersedes. services/pi_services/epicac.py:3 says 'the block huts' RS-485 bus'. The body says the code is unchanged since the last head and lists only doc fixes, so these lines were never brought in line, although Phase 1 and the PR map asked for the Maestro and RS-485 wording to change.
- New: states an unproven Mom record as approved. docs/epicac.md:255-256 says the enclosure panel was drawn in 'commit 79f29bb, approved by the owner'. That is U-05 (unproven), and 79f29bb is only on origin/feature/control-enclosure, not on main. Section 7.4 is new in this PR (main's epicac.md ends at section 6). :290 'MAX7219 on the enclosure Mega' also assumes the Mom-era enclosure Mega (U-07, superseded by D-203). Suggest 'Mom recorded the owner's approval (U-05, unproven)'.
- New, minor: docs/epicac.md:105 says 0x48-0x4B are planned only in the held PRs #121 and #129 '(not on main, so the plan is open)'. Main already reserves 0x48-0x4B for turnout stop lights in docs/block-lights.md:192-193.
- Minor: docs/epicac.md:91-94, the pin table subtracts D5 (bar OE) but not D4, the block lights' OE on main (docs/block-lights.md:5). Main's hardware/wiring/inventory.toml has no D4 or D5 row, so the free-today figure of 34 counts both as free. The description says 34 was not re-run.
- Safety: read only. beer_signal.py imports only stdlib and beer_orders/kitt_users, never writes the queue and opens no port. No change to EX-CSB1 authority, dry run, occupancy, the IR foul check, D-215, M-01 or D-002. Stdlib only (tomllib, dataclasses). Tests use temp dirs and fakes.
- The description has what changed, tested, not verified, decisions relied on, open questions and 'for-ron: ready for review at 6f57186'. CI 'tests' passed twice on 6f57186.

Not verified:
- Did not run the test suite locally. Relied on CI on 6f57186.
- Did not re-read beer_signal.py and epicac.py line by line. Confirmed their blobs are unchanged since f93f8a1 (reviewed in Phase 1) and scanned beer_signal.py for writes, ports and non-stdlib imports.
- Did not run kitt_inventory --pins, so the free-pin figure of 34 is unchecked.
- Did not read PRs #121 and #129 for their 0x48-0x4B plans.
- Did not check whether the owner has approved this head.

## #103 at 5d53033: ready

- Head matches 5d53033. Base main, merge base 187c13b, 0 behind. The diff is the one file docs/equipment-tags.md. No unexpected files.
- Merge 8359947 (9d6242a + main 187c13b) is a normal merge. git merge-tree --write-tree gives fa5468a, the same as the commit's tree. No conflict resolution. Merging into main is clean.
- Fixed: ESP32 under NODE- with no ESP- class (docs/equipment-tags.md:74, D-225). CROR is PR 129's proposal with Q-055 open (:130-133). LDRV- replaced by PWM-L-/PWM-S- (:72-73, D-210). PI-01/CSB-01 kept for the replacements (:26-27, :68, :70, D-225, D-206). Maestro tag class open (:86-89, D-218). The like-for-like swap rule stays open (:24-25).
- U-04: fixed as Ron's earlier review asked. The ask on record was 'U-04 confirmed by approval' / 'U-04 in the body' (handoff/ron.md, joe/log.md:28, family/W-track-docs-refresh.md:177), and family/G-equipment-tag-rules.md:105, :155 say the owner's approval of PR #103 at its new head is the proof. The body says U-04 is Mom's unproven record and that approving this head confirms it. Once the owner approves and it merges, :3 and :46 ('approved by the owner') are proven.
- Nit: the doc itself has no U-04 caveat, and :3 still dates the status 2026-12-12. Optional: 'recorded by Mom (U-04), confirmed by the owner's approval of PR #103' at :3 and :46, and update the status date.
- Nit: :72 PWM-L-01 (0x40) and PWM-L-02 (0x41) match main's inventory rows for the 0x40/0x41 boards; :80 HUT-01 to HUT-06 rests on U-04 and M-06 (six huts), which the owner's approval covers.
- Nothing else contradicts a decision or states an open question as decided.
- Docs only. No safety rule affected.
- The description has what changed (Updated 2026-12-19), tested, not verified, decisions relied on (D-206, D-207, D-210, D-218, D-225) and 'for-ron: ready for review at 5d53033'. CI 'tests' passed twice on 5d53033.

Not verified:
- Did not check that the inventory rows in #132 match these prefixes.
- Did not check the owner quotes against the original Mom-era transcripts.
- Did not run the tests locally. Relied on CI.
- Did not check owner approval at this head.

## #107 at 24f8d2a: ready

- Head matches 24f8d2a. Base main, merge base 187c13b, 0 behind. The diff is the one file docs/safe-start-design.md, as described. No unexpected files.
- Merge e9af595 (0f5605f + main 187c13b) is a normal merge. git merge-tree --write-tree gives 9179685, the same as the commit's tree. No conflict resolution. Merging into main is clean.
- Earlier findings fixed. Section 1 (docs/safe-start-design.md:137-150) matches main's docs/lap-test.md:98-104 and docs/supervised-drive.md:100-103, 241-245: <t LOCO 0 1> before <!>, the CSB1 prints nothing for a fresh entry, each loco's forward e-stop report is checked after <!>, and the message is 'Every roster loco is stopped in the CSB1 ...'. Lead-in fixed at :13-16. Failed Pi in the past tense at :22-23, :60, :109. D-215 with a yes per power-on at :26-28 and :45-47. R-24 called Ron's recommendation at :271.
- Phase 1 and PR map items fixed: status partly built (PR #124) at :3-7, question 1 answered (M-09) at :261-263, 'main at f00509c' gone (:18 now 187c13b), 6313 untested (D-206, R-20) at :30-31.
- Should fix before or after merge (not blocking): :125 'The owner already approved CV29 = 34' and :241 'still open for the CV29 = 34 change'. The only record is M-15, Mom's record, and CV29 = 34 is not on main. It is a decoder write, gated by D-215 and a yes at the hardware, so it does not weaken a rule, but the doc should cite it as M-15, Mom's record, not proven.
- Nit: :58 'The login autostart runs only KITT LINK and prog_reader' is present tense about the failed Pi; the replacement Pi has none yet.
- Nit: :145 'The <t> strings print nothing' is unconditional. Main's docs/lap-test.md:100-101 limits it to a loco the CSB1 did not know or whose speed does not change; without a CSB1 restart a loco left at e-stop (129) does answer <t LOCO 0 1>.
- Nit: :164-171, the table's 'Today' column ('nowhere', 'add to the lap's') and 'Every lap and drive would send all four' describe the state before PR #124; :162 frames it as what each change was, so it is readable but dated.
- Nit: the body's Decisions relied on lists D-206, D-215, M-09, R-20, R-24 but the doc also uses R-23 (:272) and M-15 (:125). The body cites docs/lap-test.md:95-101; the doc cites :98-104, which is where the approval is.
- Safety: strengthens the rules. Nothing auto-resumes, ON is typed only, the snapshot is never fed to any decision, blocks stay UNKNOWN. No weakening of CSB1 authority, dry run, D-215 or M-01.
- The description has what changed, tested, not verified, decisions relied on and 'for-ron: ready for review at 24f8d2a'. CI 'tests' passed twice on 24f8d2a.

Not verified:
- Did not check the CommandStation-EX 5.6.6 source claims (LocoSlot, DCC::estopAll, issueReminders).
- Did not check the decoder findings (645 CV122, 6313 CV29). They came from files on the failed Pi.
- Did not run the tests locally. Relied on CI.
- Did not check owner approval at this head.

## #113 at 3c693fe: needs changes

- Head matches: refs/pull/113/head = 3c693fe20e4b, which is also the tip of origin feature/hardware-reference. The merge base with origin/main is 187c13b (main's tip), so the branch is up to date. The diff against the merge base touches 16 files, all in docs/hardware-reference.md, hardware/parts/* and tests/unit/test_hardware_parts.py, and the description covers all of them. No unexpected files.
- Blocking, and small. docs/hardware-reference.md:48 says 'The inventory lists one as a spare (`maestro`, Mom-reported)'. That is false on this head and on origin/main: hardware/wiring/inventory.toml:85-95 has maestro with title 'Pololu Mini Maestro 12 (servo controller)', stage 'planned' and no spare wording. Only PR #132 (fcd8200, inventory.toml:145-157, still open and not approved) lists it as 'spare / bench tool only'. The W-inventory-132 task asked for this line to be 'made consistent with the inventory'. PR map item 6 orders #132 first, but nothing enforces that order: the same task says #113 and #123 can run in parallel with the inventory PRs. The body says only 'This matches PR #132's maestro item' and does not state the dependency. The owner's rule for this doc is 'can't have any errors in this'. Fix: either state 'merge after #132' in the body (no new head needed), or reword to something like 'PR #132's inventory lists one as a spare (Mom-reported); main's inventory has it as planned'. The reviewer found this but kept 'ready'. I changed the verdict because, if #113 merges first, main states a fact that is wrong.
- The other Phase 1 and PR map items are fixed. The post-fault note is on the survey (docs/hardware-reference.md:15-20, citing D-206, H1, H3, H6 and Q-047) and is the first note in hardware/parts/ex-csb1.toml:17, which names the 1a86:7523 and /dev/ttyUSB0 lines as pre-fault evidence. Apart from the inventory sentence, the Maestro row at :48 follows D-218: allowed again under D-204, not the default, Q-033 open, and whether KITT has one on hand stays open. The body states the README conflict with #89 and leaves it for whichever PR merges second. merge-tree against ed6d2e7 (#89) still shows the one conflict, in hardware/parts/README.md. There is no conflict with origin/main, and merging #132 (fcd8200) is clean.
- Nit (new): docs/hardware-reference.md:17-18 says everything connected during the fault, listed as '(the Mega, the hub, the display, the supplies)', is checked in H6. family/H6-check-connected-equipment.md on coordination does not list the USB hub or the Logitech receiver. It does list the BD20, loco 6313, the track and feeders, and the USB cables. Either cite H6's list as it is, or add the hub to H6.
- Nit, outside the Phase 1 ask: hardware/parts/raspberry-pi-5.toml:2 still has the title 'KITT's: Rev 1.1, 16 GB, revision code e04171', and :12 cites the survey of KITT's Pi. The file has no post-fault note, although that Pi is lost just as the CSB1 is. hardware/parts/nce-bd20.toml:13 says 'KITT's CSB1 is rated 5 A per output: at most 4 turns'. That CSB1 is lost, and the replacement is not chosen (Q-047). The same applies to arduino-mega-2560.toml:24 and the hub and receiver files, but that hardware is in H6, not lost. The open-questions list at docs/hardware-reference.md:96-102 still asks which Pi USB socket each plug is in, which is moot for the dead Pi. H3 does keep the case, fan and adapter questions relevant.
- Nit, description: the older part of the body still says labels were 'asked of the owner through Mom', and that peripheral inventory items come in a follow-up PR 'on top of PR 104'. #104 was closed under D-226, and #114 is now that follow-up.
- No decision is contradicted, and no open question is stated as decided: Q-033 and Q-047 are shown open. Safety: the PR is data and docs only. The test imports only pathlib, re, sys, tomllib, unittest and repo modules, reads files only and opens no port. No change touches track power, motion, the power ban, M-01 or port ownership.
- Merge c3c7468 has parents 3af0419 and 187c13b (origin/main). git merge-tree --write-tree 3af0419 187c13b gives tree da1567d, clean and identical to the commit's tree. It is a normal merge with no hidden edits.
- The description has what changed, tests, what was not verified (no hardware checks), decisions relied on (D-204, D-206, D-212, D-218; D-212 is not needed but does no harm), open Q-033 and Q-047, and 'for-ron: ready for review at 3c693fe'. It is missing the merge-order dependency on #132 (see above).
- CI: two 'tests' check runs on 3c693fe, both success (155915740049, 155915730365). I also ran tests.unit.test_hardware_parts on an exported copy of 3c693fe and of the merge-tree of 3c693fe with #132 (fcd8200): 21 tests, OK (1 skipped, Arduino core not installed) in both.

Not verified:
- Did not run the full suite locally. I ran only test_hardware_parts (Windows, on git-archive exports in the scratchpad) and relied on CI for the rest.
- Did not check any part-file fact against its cited datasheet or URL.
- Did not check the README text merged with #89 (left to whichever PR merges second).
- Did not read every line of the 2,896-line part-file diff. Searched it for owner, Mom, decision, spare and Q-/D-/M-/U- wording and read the doc in full.

## #123 at 7c9efaa: needs changes

- docs/hardware-reference.md:82 (PCA9685 chip row) says 'Not a candidate: PCA9685 boards were chosen (Mom-reported, M-03, U-01)'. M-03 is superseded by D-218, and D-204 says U-01 'is not a decision and does not limit this'. For turnout servos the controller type is open (Q-033, needs-owner again), so 'chosen' rests on a superseded record and a non-decision and reads as if Q-033 were settled. Line 67 already marks M-03 as superseded, but this row does not. Suggested fix: for lights, cite what is on main (docs/pi-temp-bar.md:81-88 at origin/main, PCA9685 0x43 merged in #131; Q-035, Q-037) and D-210 (owner-written PWM-L-/PWM-S- tags). Then say the turnout servo controller is open (Q-033), or at least mark M-03 as superseded on this row.
- Inherited from #113: docs/hardware-reference.md:48 says 'The inventory lists one as a spare'. That is true only with PR #132's inventory; on this head and on main, inventory.toml:85-95 has maestro as 'planned'. The body says the kept line 'already names the spare Maestro' and does not state the dependency on #132. Fix it with #113.
- Head matches: refs/pull/123/head = 7c9efaa, which is also the tip of origin feature/hardware-reference-2. The base, feature/hardware-reference, is at 3c693fe = #113's head, which is the merge base. The diff against #113 touches 11 files, all named in the description: the doc, the README candidate and xy fields, adafruit-pca9685-815, nxp-pca9685, optocoupler-6n137, optocoupler-h11l1, diode-1n4148, max485, resistor, the Mega part file and the test. No unexpected files.
- Fixed from the Phase 1 record and PR map. The section is retitled 'Mom-reported records this reference follows' (docs/hardware-reference.md:57-73). Own supply is labelled M-08, U-02, unproven, with Q-011 and Q-012. No Maestro is labelled M-03, superseded by D-218, with D-204, not the default, and Q-033. DCC accessory turnouts are labelled M-02 and match D-228. The supply line at :126 is relabelled. max485 notes Q-044 open at :87 and in hardware/parts/max485.toml:10, with M-04 as Mom-reported and D-207. The post-fault note comes in from #113. The body states the README conflict with #89. merge-tree against ed6d2e7 shows the one README conflict, and there is none with origin/main.
- cdd5a57 conflict resolution checked. Parents are 9e9134e and 3c693fe. git merge-tree --write-tree 9e9134e 3c693fe reports the one conflict, in docs/hardware-reference.md. The conflicted tree is 75769aa with SHA labels; the hash depends on the marker labels, so the reviewer's 82545c5 is likely the same tree with other labels. The only difference between it and the committed tree 230216f is the Maestro row, resolved to #113's D-218 line exactly. The #123 side dropped 'Owner 2026-12-12: dropped from the design; the Maestro KITT owns is a spare/bench tool only' and 'Open: 1352 or 1353'. That is M-03 wording, which D-218 supersedes, and the spare and the 1352/1353 question are still in #113's line. Nothing else from #123 was lost; the post-fault note came in cleanly. 7c9efaa is an ordinary single-parent commit on top (2 files: the doc and max485.toml).
- Nit: docs/hardware-reference.md:59-61 says 'None has an owner-written record', but the M-02 item at :71 points to D-228, which is owner-written. The sentence should say the M- records themselves are Mom-reported. The same sentence says Mom reported them 'through Mom and Block Controller Hut', which names Mom twice.
- Nit: the candidate supplies table (docs/hardware-reference.md:130-142) lists chassis and DIN-rail supplies (RS-25, LRS-*, HDR-60) that need mains wiring and earth. Q-012 (open, MAJOR) proposes certified plug-in supplies only, with no home-built mains wiring. Q-011 (open) considers floating supplies with USB isolators. Nothing is stated as decided ('the owner chooses'), but the table does not point to Q-011 or Q-012.
- No safety rule is weakened. 'USB stays data only' (:128) is a derived switch-over fact, and the own-supply rule is labelled unproven. Candidates are flagged and tested as candidates. The tests use stdlib tomllib plus repo modules (kitt_inventory) and read files only. No code path, port, power or motion change.
- The description has what changed, tests, what was not verified (no hardware checks), decisions relied on (D-204, D-207, D-218, D-228), open questions (Q-011, Q-012, Q-033, Q-044) and 'for-ron: ready for review at 7c9efaa'. Small nit: the older 'docs/hardware-reference.md adds: the owner decisions;' line was not relabelled.
- CI: two 'tests' check runs on 7c9efaa, both success (155916218100, 155916212303). I also ran tests.unit.test_hardware_parts on an exported copy of 7c9efaa and of its merge-tree with #132 (fcd8200): 25 tests, OK (1 skipped) in both.

Not verified:
- Did not run the full suite locally. I ran only test_hardware_parts on exported trees and relied on CI for the rest.
- Did not check the PCA9685, optocoupler, diode, MAX485, resistor, LD1117 or Mean Well facts against their datasheets.
- Did not check the README text merged with #89, or the retarget to main after #113 merges.
- Did not check whether 'Mom (the coordinator lost with the Pi)' at docs/hardware-reference.md:59 matches people.md.

## #132 at fcd8200: needs changes

- Blocking, Ron's condition not met for one row: dip_h0 (hardware/wiring/inventory.toml:1460-1478) is a planned hut-bus row (title 'Bus address DIP switch, hut 0'; note :1474 'Needed once hut 0 moves to RS-485 (later, D-101)') and does not name Q-044, while its sibling rs485_h0 does (:1494) and dip_h1..h6 do. It reserves live Mega pins A0-A5 and so lowers the reported free count (25 of 70). It came from 4649c84 (PR #105's lift proposal, held on Q-054), not from the U-03 map (decisions.md U-03 lists DCC in D2, IR D23, 0x43, 0x42, RS-485 pins free; no DIP). It is also missing from the body's planned-rows section. Fix: add 'Planned, not decided: Q-044' to dip_h0, list it (and say how the hut-0 rows rs485_h0, dip_h0 are treated) in the body, and extend the test.
- Same root, docs: docs/inventory.md:147-171 'The hut map' sits under the U-03 label ('The owner's approval of PR #132 at its head confirms it') but its table and the hut-0 line include allocations U-03 does not record: the A0-A5 bus DIP (:163, from PR #105) and EPICAC pins D44, D50-D53, 0x58-0x5B (:171, from #108, whose driver choice is an open owner question). Present since 3a8f4ac. The body should say approval confirms U-03 as recorded, or mark these as proposals naming Q-044 and the EPICAC question, so the owner's approval does not silently cover them.
- Nit: the new test (tests/unit/test_kitt_inventory.py:110-120) selects rows by a hut* or lift board or a lift_ id prefix, so it misses the four board='none' rows psu_huts, rs485_pi, cat5e_hut_bus and psu_lift, and dip_h0 (board mega). All but dip_h0 have the note today; the body's 'a test keeps it that way' covers 38 of the 42 listed rows.
- Head and scope verified: refs/kitt-pr/132 = fcd8200a52, parent 4e74d7b; merge base with origin/main is 187c13b (origin/main itself). Diff against main: docs/inventory.md, hardware/wiring/inventory.toml, services/pi_services/kitt_inventory.py, tests/unit/test_kitt_inventory.py, all named in the body. fcd8200 itself touches only inventory.toml and the test. No unexpected files.
- Hut and lift rows otherwise meet Ron's conditions: all 25 listed hut and hut-bus rows and all 17 lift rows are stage planned with first note 'Planned, not decided: Q-044' or '... Q-054' (checked by loading the head). lift_relays (inventory.toml:798-799) cites D-001 and D-228 and says the relay itself waits on Q-054. The body lists them in their own section.
- Live-use check holds at the head: --shopping gives to buy 0; pi_2, csb1_2, every hut and lift row are under CONFIRM FIRST; the rows with a part_choice (hut_h1..h6, pca9685_servo_h1/h2) have no choice_confirmed. capacity() and free_pins() read board 'mega' pins and count needs only on mega or ? items; no hut or lift row has needs. Pin checks run per board. Only csb1 (:69) and bd20_b1 (:363) have a Cirkitt place. link_bms is not on main.
- D-225 done as notes: pi_2 and csb1_2 carry PI-01 and CSB-01 (inventory.toml:88, :103); retired pi and csb1 say their tags pass on (:63, :77). No tag field, as the packet asks.
- Packet items 2 to 11 present: retired/retired_reason with Inventory.active() (kitt_inventory.py:166-175, used by mega_uses, check, capacity, stage_counts, device_rows, procurement_counts, shopping_text, pin_map_text; docs/inventory.md 'Retired items'); pi and csb1 retired 2026-12-15 with the packet's reasons (:61-62, :74-75); pi_2 and csb1_2 planned with Q-047, Q-011, Q-012 confirms and no part_choice; psu_pi and psu_csb1 acquired with H6 notes (:236, :253); mega tested 2026-12-16 with the PR #146 evidence (:117-119); bd20_b1 note (:373); M-03 superseded by D-218 (:151-153); M-08/U-02 on mega, psu_mega, psu_acc, psu_lift, psu_huts; M-06 and D-203 on the hut comment (:478-481); M-07 and D-203 on enclosure_mega (:995); fridge line 'not in decisions.md' (:1677); D-101 on rs485_h0, rs485_pi, dip_h0; D-203 option text (kitt_inventory.py:763-765); PWM-L-/PWM-S- notes (:188, :211, :622, :662, :1452, :1846); D-213 on det_b2..b6 (:389 to :457); 'via Mom' gone (:1450). Body corrects the pin count and names the superseded PRs.
- Cirkitt follow-up is written up in the body and does not make #132 unsafe: cirkitt_inventory.py:51-55 stage_by_place reads every item and test_cirkitt_inventory.py:136 asserts retired csb1 is 'confirmed'. View-only badge, no hardware or port path; KITT LINK and Cirkitt are not safety devices (D-001). Nit for the same follow-up: cirkitt_gui.py:553 prints len(inv.items) (retired included) beside stage_counts (retired excluded), so the Devices header count is 2 higher than its breakdown.
- No open question stated as decided elsewhere: Q-044, Q-054, Q-047, Q-011, Q-012 stated open; Q-059 described as pending; Q-042 treated as answered by D-228; U-03 labelled Mom-reported. #85, #104, #110, #119 are CLOSED and #128 OPEN on GitHub, matching the body.
- Nit: lift_relays note (:799) summarizes D-228 as 'no node and no Pi service acts on its own'; D-228 says no node and no Pi service commands a turnout on its own. The restriction is safe-side, but the paraphrase widens the decision's wording.
- Nit for Ron: lamp_green, lamp_red, lamp_yellow (from :321) stay stage confirmed on 'owner by eye, 2026-12-11, with kitt_mega 1' while mega is now tested and runs mega_pin_test, and they were on the Mega that sat on the Pi's USB during the fault. Outside the packet's item 3 list (H6 covers it), but the inventory now shows confirmed devices on a less-than-confirmed board.
- Nit (packet-exempt): the temperature-bar comment at inventory.toml:1824 still reads 'Owner 2026-12-12 approved the hut-0 map' without a U-03 label. Packet section 4 says to leave it.
- Safety rules not weakened: data, checker and tests only; no new imports (stdlib only), no port or device access in code or tests. pi_2 and csb1_2 say no power until D-215; csb1_2 restates D-001. RS-485 rows keep never Serial0 (M-05). pca9685_servo_h0 stays a reservation needing the owner's explicit go and the IR foul-check gate.
- Merges recomputed with git merge-tree --write-tree: 0046a7d (main into the branch, this round) gives aefad5cb, identical, so clean. 644dd31, b391afb, 555c668, 06146d8 also identical. 3a8f4ac, 599ef3c and 684d7aa differ (hand conflict resolutions), all inside the Phase 1 head 3a8f4ac; the body does not mention them.
- Description has what changed, tests, not verified, decisions relied on, open questions and 'for-ron: ready for review at fcd8200'.
- CI: both 'tests' check runs on fcd8200 SUCCESS. Local rerun on a git-archive export of fcd8200 (Windows, Python 3.12): checker 'OK no problems found', 'Mega pins: 41 used, 4 taken by a bus or USB, 25 free of 70'; test_kitt_inventory 92 tests OK.

Not verified:
- The full suite and the Cirkitt tests were not run locally (they do not import on Windows); relied on CI for those.
- The hand conflict resolutions in 3a8f4ac, 599ef3c and 684d7aa were not re-reviewed line by line; they are in the Phase 1 head 3a8f4ac.
- Not every Mom-era attribution line was checked against the packet's relabel table one by one; a grep of owner, memory, approved and via Mom lines found only labelled lines, restrictions, owner-seen facts and the packet-exempt :1824.
- Nothing was checked on hardware, and post-fault states were not checked against H3 or H6 records.
- Whether #127 (link_bms) will treat planned rows as not live when it lands was not checked.
