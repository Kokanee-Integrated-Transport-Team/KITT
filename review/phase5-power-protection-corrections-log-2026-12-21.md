# Corrections log: Power and protection (Phase 5, step 1)

Input: review/phase5-power-protection-draft-2026-12-21.md (coordination). Output: power-protection-corrected.md (same folder). Main 8ba3993; coordination 3aeff2d; PR heads re-read 2026-12-21 and unchanged (#143 b029ec3, #147 5def1ed, #160 a6d956c, #189 681375a, #193 f984900, #196 7557c20).

## Corrections

1. P5-2: first sentence now cites main docs/supervised-drive.md:203-204 (quote "Your hand on the track power cut is the stop") and :95-96 for the hand cut; CLAUDE.md:53-54 and SAFETY.md:63 kept only for "one person and no e-stop on the test track". Confirmed on main 8ba3993. Also gave the POWER.md cite its full path (hardware/3d/control-enclosure/POWER.md:58-61 at e4b7fd5), confirmed.
2. P5-38: removed "J2 is not described"; now states J2 is a motor-supply switch, not the stop, per PR #160 a6d956c README.md:20 (confirmed), that no e-stop wiring into J2 is designed, and that review/pr160-revH-2026-12-20.md:21 predates the head. Action now "Make J2 the e-stop entry where the power-loss hold allows (P5-40)".
3. P5-53: dropped "27 W supply"; states H6:18 already lists the Pi supply and bar; missing items listed as Active Cooler, SSD, Turbine case (decisions.md:198) and the hut 0 sensor shield (H6:13 lists the Mega only); added the H2 dependency at H6:4. All confirmed. The shield is named "the hut 0 Mega's sensor shield" citing main inventory.toml:129 ("Mega Sensor Shield v1.3"); the check's "KS0006" model for hut 0 is not confirmed and is not written.
4. P5-19: replaced the 1.91:1 statement with 3.83:1 at 12 V and 5.10:1 at 16 V at four per car (wheelset-3k3-plan:9, D-386), 14 V or more only for two per car or one open resistor (turnout-interlock:219); replaced the 1/8 W statement with the 0.25 W RC1206 rating (147 mW at 22 V, 59 %); kept 14 to 16 V (resistive-wheelsets:138). Evidence list now drops resistive-wheelsets:160 and adds decisions.md:183 and wheelset-3k3-plan:9. All confirmed.
5. P5-3: CV122 sentence replaced with the saved-roster wording (safe-start-design.md:117-119, confirmed). Checklist step 17 now reads CV122 from the decoder before turning it off. PQ-9: saved CV29 values marked as DecoderPro roster values, possibly JMRI defaults (:117-120, :125).
6. P5-3: retry-pulse sentence marked "inference, unverified; bench check"; continuous-DCC delay sized longer than the CSB1 retry-on time; bench check of the dynamic read added to the action and to Unverified items. No source found that states it.
7. P5-5: RailSync-loss response now depends on the ONRAILSYNCOFF handler (must POWEROFF), citing turnout-interlock:57, :279 (confirmed); output state with the handler missing or ESP32 hung stated as undocumented; handler content added to the booster bench check; Unverified items updated.
8. P5-15: relay statement now "closes the track relay at boot (:213) and on the top-limit read (:179) without confirming the lock" (confirmed in lift_controller.ino on main 8ba3993; RAISE branch :138-146 does not touch track power); action marked a proposal, since phase2-batch2-fix-prs.md:476 records F1 only as a pointer (confirmed). Main ref changed 70f5e07 to 8ba3993 (file unchanged).
9. P5-18: regulator sentence rewritten with about 1.7 A total and servo up to about 1 A (turnout-wiring.html:257, :246, confirmed); :246 added to evidence. Deviation: the verb in the fix is on the banned-word list, so the text says "cannot supply logic plus a servo stall".
10. P5-16: dropped "track cut in place"; now cites handoff/owner-work-list-2026-12-20.md:33 only (joiners and solder). Confirmed :32 is the GUI requirement.
11. P5-21: row 1 (turnout-wiring.html:201) cites "D-327 item 1" and the mains box (:132) reads "GFCI protected (D-327)"; both should cite D-331 (confirmed). The 4.5 mA sum is labelled a 240 VAC upper bound. Action wording "Correct both diagram citations to D-331".
12. P5-17, P5-21, P5-22 (and the supply table and Unverified items): GST40A citations now give GST40A-SPEC 2026-04-03, the URL (confirmed in main docs/hardware-reference.md:143) and "read 2026-12-21 by the check". Class I marked as inferred from the FG terminal and C14 inlet. Not confirmed by Ron XI: the datasheet itself was not downloaded or re-read in this pass; its content rests on the check's reading of 2026-12-21.
13. P5-24: 6N137 now 5,300 V rms citing review/q033-open-facts-2026-12-19.md:167 and main optocoupler-6n137.toml:16 (confirmed; the part file also gives 5000 VAC rms for the onsemi part, noted in P5-24 and Unverified items). ADuM3160 2500 V rms now cites system-review.md:41 with its "equipment isolation, not a certified barrier for people" limit (confirmed).
14. P5-26: quotes the D-242 decision text (decisions.md:293) and attributes "one certified adapter per board" to Ron's answer recorded in D-242 (confirmed).
15. P5-30: added "with a wheel on the frog" (turnout-wiring.html:62 confirmed); rest unchanged.
16. P5-38 (and P5-11 evidence): torque cited to #172 riley316 21:53 UTC 2026-12-20, "stepper off at rest" to 22:49 UTC (both confirmed with gh). The 22:49 comment also repeats the 0.92 against 0.59 N.m figure.
17. Summary: CSB1 sole authority cited to D-001 (decisions.md:23), BD20 per block on the red feeder to D-213 (:83), lift relay to D-257 (:112). All confirmed.
18. Basis rewritten with the two labels and their meaning. Labels: verified (read 2026-12-21) on 41 findings: the check's list (P5-1, P5-4 to P5-10, P5-12, P5-13, P5-17, P5-20, P5-23, P5-25, P5-28, P5-29, P5-36, P5-41, P5-44, P5-45, P5-52) plus those Ron XI re-read today (P5-2, P5-3, P5-11, P5-14, P5-15, P5-16, P5-18, P5-19, P5-21, P5-22 in part, P5-24, P5-26, P5-30, P5-31, P5-37, P5-38, P5-46, P5-47, P5-49, P5-53). Read in the area pass, not re-read on 13: P5-27, P5-32, P5-33, P5-34, P5-35, P5-39, P5-40, P5-42, P5-43, P5-48, P5-50, P5-51, P5-54 (listed in Unverified items for re-read before issue). P5-22: the Raspberry Pi 27 W product page was not re-read. Sub-items already marked unverified inside a finding stay unverified.

## Missing items

- M1: P5-11 now flags both #153 03:35 UTC statements for correction ("GFCI protected (D-331)" in the present tense with no GFCI fitted, D-319 (b), H-GFCI-check, D-327; and the D-377 condition omitted, decisions.md:174), with an action to draft a correction that needs the owner's yes. P5-37 points to P5-11. Summary gap line added. Confirmed: posted comment lines and review/issue153-revh-reuse-reply-draft-2026-12-21.md:13.
- M2: H2 and the display cord check added as conditions in P5-1, PQ-1 option (b), PQ-2 (note under the advice) and checklist step 2; summary gap line updated. Cites family/H6-check-connected-equipment.md:4, :22; family/H2-find-120v-fault.md:3; system-review.md:25-28, :59 (confirmed). Unverified items: display cord line expanded.
- M3: Summary now states that no barrier protects people, citing system-review.md:31-33, :41 (confirmed).
- M4: PR #193 f984900 added to the Basis; P5-6 now states that on the #147 arrangement a raw `<T id 1>` or `<a>` bypasses the EX-RAIL IR check (docs/turnout-clearance-sensors.md:220, confirmed). Only :220 of #193 was read.
- M5: Evidence column added to the supply table, one cite set per row (including system-review.md:41; nano-node-lamps-i2c-can-2026-12-21.md:192; #160 README.md:19, :67; raspberry-pi-5.toml:21). Each cite opened and confirmed except the GST40A datasheet (check's reading, see correction 12).
- M6: P5-45 now records the perfboard build (#189 firmware/bos1/main.py:6, :9-11: station GND to the adapter GND, no isolator, own 5 V outlet) as a D-267 departure (decisions.md:122) for the perfboard build as well as board v1; action keeps it off the Pi until the adapter is behind a USB isolator. Unverified items: adapter isolation added.
- M7: psu_acc ground join (main hardware/wiring/inventory.toml:298, confirmed) added to P5-24 domain 4, to P5-23, and to the supply table's EPICAC row.

## Other changes

- R1: decisions.md line numbers renumbered to coordination 3aeff2d. D-428 (efb86d6) and D-429 (8913274) were added after the draft, moving rows at old line 225 and later down by two: :226 to :228 (D-331), :230 to :232 (D-327), :234 to :236 (D-323), :237 to :239 (D-320), :238 to :240 (D-319), :246 to :248 (D-311), :250-251 to :252-253 (D-307, D-306), :283 to :285 (D-249), :291 to :293 (D-242), :333 to :335 (M-15). Rows at :224 and earlier are unchanged.
- R2: handoff/ron.md line numbers renumbered after e3b5fe4, efb86d6 and b7f6578 inserted lines: :42 to :43, :44 to :45, :159 to :172, :186 to :200 (content confirmed identical).
- R3: P5-38 said "D-426 lists a 4 mm lead fallback". D-426 (decisions.md:223) does not; the 4 mm lead fallback is asked in the #173 owner-login comment at 05:25 UTC, item 5. Text corrected to cite that comment.
- R4: PQ-12 reworded to "USB is used for data only" (the draft used a banned word).
- R5: main ref changed to 8ba3993 in the heading and P5-15; `git diff --stat 70f5e07 8ba3993` touches none of the main files cited.

## Left unverified

- GST40A datasheet content (correction 12): rests on the check's read of 2026-12-21; not re-read by Ron XI.
- Hut 0 shield model (correction 3): KS0006 not confirmed; inventory names "Mega Sensor Shield v1.3".
- Retry pulses passing the D-412 dynamic read (correction 6): inference, bench check.
- Raspberry Pi 27 W product page (P5-22): not re-read.
- 13 findings labelled "read in the area pass, not re-read".

## Second pass

Input: the checker report on the first pass (items 1 to 17 and M1 to M7 applied; item 18 partly). Only item 18 is acted on. Sources re-read on 2026-12-21: coordination 485547e (decisions.md unchanged since 3aeff2d), main 8ba3993, PR #147 5def1ed docs/om/installation.md, PR #160 a6d956c pcb/board.py, PR #196 7557c20 docs/beer-delivery-runs.md, the #173 comments, and the Raspberry Pi 27 W product page.

1. P5-27, P5-32, P5-33, P5-34, P5-39, P5-40, P5-48, P5-50: every citation re-read and confirmed; label changed to "Verified (read 2026-12-21)". Sub-items already marked unverified (B5/B6 cause, R1SX figures, reverser and BOOST_AUTO) stay unverified. No fact changed.
2. P5-35: confirmed; added decisions.md:205 (D-408) for "the Nano RAM check no longer applies after D-408" (D-395 at :192 lists the Nano RAM check). Relabelled verified.
3. P5-42: confirmed; added elevator_controller.ino:64 (e-stop Pin.PULL_UP) and fridge_controller.ino:111-134 (update_cooling, no minimum off time). Relabelled verified.
4. P5-43: confirmed; added decisions.md:197 (D-400) for the safe-direction statement. Relabelled verified for the repo citations; draw figures stay unverified.
5. P5-51: "The RailSync-to-output delay is unpublished" changed to "No source read states the RailSync-to-output delay"; no cited line states the delay is unpublished (dcc-feed-to-nodes and turnout-interlock searched). Relabelled verified; delay and Table 1 stay unverified.
6. P5-54: confirmed; added decisions.md:197 (D-400) for the removed gateway heartbeat. Relabelled verified.
7. P5-22: Raspberry Pi 27 W page re-read 2026-12-21. The page is the official Raspberry Pi supply, not CanaKit; the draft's "CanaKit 27 W page" is corrected. It lists "US (Type A)", names no certification mark and no earth or class, and links certificates and conformity documents at pip.raspberrypi.com (not read). The old CanaKit unit's model is not recorded (main hardware/wiring/inventory.toml:245). Relabelled verified; the conformity documents are unverified.
8. Unverified items: the CanaKit 27 W line split into the old CanaKit unit (model not recorded) and the official 27 W unit (page names no mark; conformity documents not read). The line deferring the 13 area-pass findings is removed.
9. Basis: one sentence added recording the second pass; every finding now has the "verified (read 2026-12-21)" label (54 of 54).

Left unverified after the second pass: GST40A datasheet content (check's read, not re-read by Ron XI); Raspberry Pi conformity documents; the sub-items marked unverified inside findings.
