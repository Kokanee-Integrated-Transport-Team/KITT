# Phase 2 batch 2: proposed fix PRs

From the three batch 2 notes (`kitt-link.md`, `motion-dispatch.md`, `cirkitt.md`), all reviewed at main `6c363dc`; proposed by Ron on 2026-12-20; nothing opened yet. Main is now `b380b22` (PR #161 merged at 20:17 UTC, D-335), which changed only `CLAUDE.md`, so the code line numbers below still hold; `CLAUDE.md` citations are to `b380b22`. Batch 1 is `phase2-batch1-fix-prs.md` (S1 to S16, C1 to C11, D1 to D8, B1 to B4); batch 1 S2 is open as #174. S17 and S18 are the held follow-ups from batch 1 (`bassam/log.md`, 2026-12-20): S17 is folded into #169 and S18 is open as #175 (stacked on #170). The new ids therefore start at S19, C12, D9 and B5.

## How the grouping follows D-235 and D-236

Documentation changes in one area are grouped into one bundle PR (dispatch design, lap test, supervised drive, Throttle and permission modes, the KITT LINK guide and comments, block lights and alarms, Cirkitt docs). Each SAFETY item, each code change, anything that touches a serial port, the drive, lap or dispatch paths, an autostart unit or `CLAUDE.md` has its own small PR, so a bundle never waits on a safety review and a safety change is reviewed alone (D-235). Where a fix needs a test change to pass CI, the test change is in the same PR. A test-gap finding that covers several fixes is listed once, in the group that holds most of it, and the change text of each other group names the test it takes from that finding.

Some groups from different areas that touch the same lines were merged into one PR. Proposed PRs that still share lines, edit lines next to each other, or remove lines another edits are ordered, and each entry gives the merge order. Four merges were made, each stated in its entry: S39 takes KITT LINK findings 7, 8 and 87 (the halt file) with motion finding 16 (the halt record in the report); S49 takes C20 (`refuse_automatic`, the same lines of `occupancy.py`); C49 takes KITT LINK finding 36 (the Cirkitt tab gate and the `--tab` help, the same lines as the Cirkitt fix); D12 takes the KITT LINK permission-modes bundle (the same file as the motion permission-modes bundle). Two additions were made to the extracted groups: C44 holds `kitt-link.md` findings 31 and 34, which no group had placed, and S50 takes the prog_reader.port_holders sibling of finding 9, which each note had left to the other.

The ids follow one sequence: motion and dispatch first (S19 to S45, C12 to C23, D9 to D12, B7 to B12), then KITT LINK (S46 to S57, C24 to C44, D13 and D14, B13 and B14), then Cirkitt (S58 to S60, C45 to C55, D15, B15 and B16). Two SAFETY PRs were added after the review: S61 (the Cirkitt thresholds, formerly B15, unblocked by D-334) and S62 (the drive half of batch 1 S13, which D-302 does not defer). C20 is kept as a pointer to S49 and B15 as a pointer to S61 so the cross-references stay valid. B5 and B6 are not used, so no PR id reads as blocks B5 and B6 of M-15 and D-323.

Every area here is at or near the D-236 limit of 5 open PRs, so the PRs open in waves and the next PR in an area opens only when the area is under 5:

- Motion and dispatch: S19 first, then S26, S29, S31 and S37 (one per sub-area: dispatch, right of way, Throttle, occupancy), then the rest as each sub-area drops under 5 open PRs, in the merge orders given in the entries. Batch 1 S15 and S16 open early in this wave: S22, S47, S48, C19, C33, D10, D12 and B11 wait on them. D-298 put them in round 5 only if time allowed, and neither was opened.
- KITT LINK: open PRs #127, #144, #139, #109, #166, #167 and #170 already touch its files. SAFETY PRs open first in number order, then the code PRs, then D13 and D14; B14 opens last in the area.
- Cirkitt: the area has 10 open stack PRs (#89 to #94, #96 to #98, #120), over the limit. S58 to S61 open first as the stack merges or closes, then the code PRs, then D15. All Cirkitt files are owned by the Cirkitt contributor under D-229, and Ron decides order and assignment (D-230).

Sections: SAFETY unblocked (S19 to S43, S46 to S56, S58 to S62), SAFETY waiting on an owner question (S44, S45, S57), code and bundle PRs blocked on no owner question (C12 to C55, D9 to D15), and PRs waiting on an owner question or the D-209 vote (B7 to B14, B16). None of the proposed PRs needs hardware or power.

Findings are cited as note file and finding number from each note's section "Findings for later PRs", with the reviewer ids in brackets.

## SAFETY, blocked on no owner question

### S19. Lap and drive: refuse live runs while D-302 and D-323 stand

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 40 (laps-5).
- Files: `services/pi_services/lap_scheduler.py` (:631-640, cmd_supervised, before the drive branch at :635-636), `tests/unit/test_lap_scheduler.py`, `tests/unit/test_supervised_drive.py` (live-path tests patch the refusal off).
- Change: cmd_supervised refuses a live supervised lap (D-302: test laps blocked until lined confirmation, D-249, is built) and any live lap or drive round the oval (D-323: nothing through the south straight, B5, B6, T3, T4, until the M-15 shorts are fixed and recorded), before any port opens, naming the decision ids. `--drive --simulate` stays allowed (it opens nothing). KITT LINK's developer-mode lap button (`link_monitor_gui.py:3804-3816`) runs this CLI, so it gets the refusal with no change there. The refusal is lifted only by a later PR the owner approves at its head, once D-249 is built (lap) and the shorts fix is recorded (both). For the drive it is lifted only after S62 (the drive checklist names T1 to T4) has merged. Tests: live lap and live drive refused before any open; simulate still runs.
- Blocked on: nothing.
- Decisions: D-302, D-323, D-317, D-249, D-215.
- Overlaps: C1 edits `lap_scheduler.py` :353-355 and :701-703, S20 :789-790, C14 :714-731, S28 the serve path: all other lines. S45 edits :609-628, next to :631-640: S19 first. First PR of the motion wave.
- Size: small.

### S20. Supervised lap: test oval only (D-316)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 43 (laps-12).
- Files: `services/pi_services/lap_scheduler.py` (:652-653, :789-790), `services/pi_services/supervised_lap.py` (:6-7 docstring, :446-494 preflight), `tests/unit/test_supervised_lap.py`, `tests/unit/test_lap_scheduler.py`.
- Change: `--layout full` is refused for the supervised lap, as the drive already refuses it, with a message citing D-316 and M-01, before any port opens. The option and preflight's full-layout branch (:478-494) stay in place, unreachable while refused; removing them is a removal under D-209 (3 of 4 core users; D-313 shows that an owner-ordered removal still waits for the vote) and goes in B9. The docstring stops offering the full-size layout. A full-layout lap returns only with the owner's approval of one, with `CLAUDE.md:49`'s two people and e-stop. The `lap-test.md` lines that offer it change in D10.
- Blocked on: nothing.
- Decisions: D-316, M-01, D-297, D-315, D-209.
- Overlaps: :489, which finding 6 cites, stays until B9. S24 adds a checklist item in the same function, and S13 (:486-488) rebases on both: S20 first.
- Size: small.

### S21. Supervised lap: a stop signal is never lost

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 7 (laps-1).
- Files: `services/pi_services/supervised_lap.py` (:501-518, :594-598, :768, :855-878), `tests/unit/test_supervised_lap.py` (KeyboardInterrupt raised inside say() mid-lap).
- Change: the lap records a caught stop signal and checks `_run_signals.caught` after every print and in each wait, as the drive does (`supervised_drive.py:799-817`). Ctrl-C, STOP LAP (SIGINT), SIGHUP and SIGTERM then end the watch at once and run the stop sequence, and stop the clear step and power-on reads before the ON and GO prompts. `except BaseException` round `_say` no longer swallows the signal. Matches `:25-29` and `docs/lap-test.md:129-133`.
- Blocked on: nothing.
- Decisions: D-001.
- Overlaps: S22 and C14 edit the watch and its end (:855-885): S21 first. `supervised_drive.py` subclasses the lap (:758), so its tests run in the same PR.
- Size: small.

### S22. Supervised lap: stop on a speed or direction breach during the watch

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 72 (laps-14).
- Files: `services/pi_services/supervised_lap.py` (watch :855-878, FaultWatch), `tests/unit/test_supervised_lap.py`.
- Change: during the watch the lap reads the CSB1's `<l cab ...>` reports for the lap loco and runs the stop sequence, logging the reason, if the reported speed step is above the loco's cap or the direction is not the allowed one (M-01 for 6313 and 645, D-301 for 3176 and 688, from S16's per-loco table). This checks the flashed build, which reading the repo sketch cannot.
- Blocked on: S16 (the per-loco cap and direction table, D-301), which no longer waits on S13 (different lines of `supervised_lap.py`; D-302 defers S13); after S21 (same lines).
- Decisions: M-01, D-297, D-301, D-255.
- Overlaps: S21 and C14 edit the watch region; S16 owns the table.
- Size: small.

### S23. Supervised drive: stop on another loco's motion report

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 18 (SD-5).
- Files: `services/pi_services/supervised_drive.py` (:853-866), `tests/unit/test_supervised_drive.py`.
- Change: an `<l>` report showing speed above 0 for any loco other than the driven one is unexplained motion: the drive runs its stop sequence and says which loco moved (`CLAUDE.md:47-48`). Test with FakeCSB1 sending another loco's report.
- Blocked on: nothing.
- Decisions: D-001.
- Overlaps: C22 adds other tests to `test_supervised_drive.py` after this.
- Size: small.

### S24. Lap and drive checklists: only roster locos on the track; safe-start questions closed

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 69 (lamp-prog-temp-8).
- Files: `services/pi_services/supervised_lap.py` (checklist_items :378-389), `services/pi_services/supervised_drive.py` (checklist :306-320), `docs/safe-start-design.md` (:266-274), `tests/unit/test_supervised_lap.py`, `tests/unit/test_supervised_drive.py`.
- Change: both checklists add the typed item "Only roster locos are on the track" (D-307). The safe-start design's open questions are closed with their rows: 2 by D-306 (CHECKED typed before every lap and drive until the unclean-end signals are built and tested; this sets how step 5 is built), 5 by D-307, 3 by D-258 (KITT LINK writes the snapshot), 4 recorded under M-15 and R-24 (waits for D-215). The guides' checklist lists follow in D10 and D11.
- Blocked on: nothing; after S20 (same function).
- Decisions: D-306, D-307, D-258, M-15, M-09.
- Overlaps: S13 (lap :378-388) is deferred to the D-249 work and rebases on this. S62 (the drive checklist, :306-320) follows this, and S44 adds a 645 item to the drive list after S62: order S24, S62, S44. S25 edits other lines of `safe-start-design.md`.
- Size: small.

### S25. Safe-start design: the programming-track read powers PROG

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 47 (lamp-prog-temp-4).
- Files: `docs/safe-start-design.md` (:39, :55, :179).
- Change: the table row and the planned rule name the programming-track read. Each `<R>` from prog_reader has the CSB1 energise the programming output (`prog_reader.py:12-13`), so the row says it powers the programming track for each read and holds the port for up to READ_TIMEOUT_S (10 s), and the rule that no login-started program powers the track names this read as the approved autostart borrower (`CLAUDE.md:68`, `deploy.md` deploy-16). Matches :28, which already counts a decoder read as a live step.
- Blocked on: nothing; after S24 (same file, other lines).
- Decisions: D-215, D-002.
- Overlaps: B7 (finding 68) decides `CLAUDE.md:68` or the timeout and leaves this row to S25.
- Size: small.

### S26. Dispatcher: refuse a live target with no occupancy check

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 1 (dispatch-1).
- Files: `services/pi_services/dispatcher.py` (:207-263 evaluate, P6 at :226-229), `tests/unit/test_dispatch.py`, `docs/dispatch-design.md` (:111, P6 line).
- Change: in live mode P6 refuses (`refused:no_occupancy_sensor`) a target whose `blocks` list is empty and every `ex_kind = 'sequence'` target, so no target is dispatched live without an occupancy check on its blocks (D-001, D-222). Dry run unchanged. Tests: a live sequence target (ex_id 201) and a live route with `blocks = []` are refused (part of finding 81).
- Blocked on: nothing.
- Decisions: D-001, D-222, D-315.
- Overlaps: C12 (P5 :223-225), S27 (new rule in evaluate) and B8 (:244-262) edit the same function: S26 first. #170 (S11) edits `test_dispatch.py`; rebase after it merges.
- Size: small.

### S27. Dispatcher and map: refuse targets that pass turnouts; lap_test disabled under D-302

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 2 (dispatch-3).
- Files: `services/pi_services/dispatch_map.py` (target schema and load rules, :169-170), `services/pi_services/dispatcher.py` (evaluate, new rule after P6), `services/dispatch/map.example.toml` (:38-44, targets.lap_test), `tests/unit/test_dispatch.py`, `tests/unit/test_lap_scheduler.py`, `docs/dispatch-design.md` (:40-47, :99-120).
- Change: each target lists the turnouts its route passes (`turnouts = [...]`); a missing list counts as unknown. In live mode the dispatcher refuses a target with a missing or non-empty list (`refused:turnout_unchecked`) until the IR foul check (unknown counts as fouled, `CLAUDE.md:35-36`) and D-249's lined confirmation reach the dispatcher. `lap_test` (ROUTE 101) is set `enabled = false` citing D-302; Ron confirms at review whether dry-run `run-now` and `serve` follow D-302 too or tests use a test map. P7's routes 1 to 3 stay refused. The sketch side stays with S14.
- Blocked on: nothing; after #170 (S11) and C11 (same map file), and after S26 (same function).
- Decisions: D-302, D-249, D-204, D-001.
- Overlaps: S28 edits `map.example.toml:16` and `dispatch-design.md:48` next to these lines; order S26, S27, S28.
- Size: medium.

### S28. Dispatcher: a yes at the console for each live serve (D-324)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 70 (dispatch-17).
- Files: `services/pi_services/dispatch_map.py` (:26, :227-229), `services/pi_services/dispatcher.py` (:304-305), `services/pi_services/lap_scheduler.py` (:336-358, :772-775), `services/dispatch/map.example.toml` (:16), `docs/dispatch-design.md` (:10, :48, :145, :204), `tests/unit/test_dispatch.py`, `tests/unit/test_lap_scheduler.py`.
- Change: the map's `live_signoff` no longer authorises live running; the `dispatch_map.py:26` check is replaced, as D-324 names this PR. `Dispatcher(live=True)` needs a yes typed at the dispatcher's console at that time by the owner or the person at the hardware, with the name logged; `serve --live` asks before anything opens and refuses live without a terminal. Design open question 10 is closed citing D-324, to be revisited only when a persistent approval record meets `CLAUDE.md`'s approval rule. Applies only after D-215; live also stays refused for the missing store.
- Blocked on: nothing; after C1 (`lap_scheduler.py:353-355` inside build_dispatcher) and S27.
- Decisions: D-324, D-215, D-002.
- Overlaps: C12 edits `dispatch-design.md:207` near :204; #170 and C11 edit other lines of `map.example.toml`.
- Size: medium.

### S29. Right of way: IR foul check on every turnout a route passes

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 3 (ROW-1).
- Files: `services/pi_services/right_of_way.py` (:753-762), `tests/unit/test_right_of_way.py` (:38-59 check_plan, :197-205).
- Change: the planner applies the IR foul check to every turnout a route passes, set or assumed, not only to throws: with IR fouled or unknown the train gets no PROCEED through it (`CLAUDE.md:35-36`). The test at :197-205 is reversed and check_plan checks IR for routed turnouts (that part of finding 85). On the oval, with every turnout assumed STRAIGHT and no IR sensor, the dry-run Throttle then refuses travel through T1 to T4 until IR sensors exist.
- Blocked on: nothing.
- Decisions: D-249, D-204, D-263.
- Overlaps: S30 (:749) and C21 (:766-778) are next to these lines: S29 first. S15 now also edits `right_of_way.py` :20-24, :138-139, :418-423, :797-800 (finding 41). S46 (`kitt-link.md` finding 1) is a separate PR in other files and reads the same `_turnout_positions`.
- Size: small.

### S30. Right of way and Throttle: lost-train blocks for rules-off debug locos, with a warning (D-308)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 28 (ROW-3).
- Files: `services/pi_services/right_of_way.py` (:479-485, :749), `services/pi_services/throttle_gui.py` (:553-556), `tests/unit/test_right_of_way.py`, `tests/unit/test_throttle.py`.
- Change: when a lost train cannot be placed, a rules-off loco in throttle debug may enter a block the lost train may be in only with a clear warning naming the lost train, which is audited (D-308); the plan note stops saying every train holds. Semi-auto, full control and anything automatic keep treating those blocks as occupied (D-001). The Throttle shows the warning on the rules-off path at :553-556.
- Blocked on: nothing; after S29 (next lines).
- Decisions: D-308, D-296, D-001.
- Overlaps: S15 edits `throttle_gui.py` :603-614 and :466; S46 edits :522-525: other lines.
- Size: small.

### S31. Throttle: speed 0 for extra locos whenever debug ends

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 8 (throttle-1).
- Files: `services/pi_services/throttle_gui.py` (:245-256, :654-656, :665-671, :682-687, :1387-1389), `tests/unit/test_throttle.py`.
- Change: every way out of throttle debug (Hand back, idle timeout, choosing semi-auto or full control, admin ended) sends speed 0 to each extra loco before the list is cleared, through the path `_drop_debug` uses, and the window keeps an extra loco's scale until its stop is sent. Test: 645 at step 20 gets speed 0 on leave(), timeout and choose(). Matches `docs/throttle-design.md:318-320`.
- Blocked on: nothing.
- Decisions: none beyond `CLAUDE.md`.
- Overlaps: S32 (tick), S33 (choose, leave, scales), S34 (raw) and S35 (set_speed, scales) touch the same or next lines: order S31, S32, S33, S34, S35. S15 edits other lines.
- Size: small.

### S32. Throttle: stop a running loco on a HALT or an occupied block ahead

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 9 (throttle-2).
- Files: `services/pi_services/throttle_gui.py` (:306-310, :673-691, :723, :1542-1552), `tests/unit/test_throttle.py`.
- Change: when a HALT latches, or the block ahead of a running driven loco becomes known occupied, the Throttle stops it: it sends `<!>` as `docs/throttle-design.md:109-110` names, latches the stop and shows why (D-001: ambiguous sensor state, STOP and alert). The GTK timer runs the check each tick; the existing HALT override rules are unchanged. Closes open gap 4 (recorded in D12).
- Blocked on: nothing; after S31 (tick lines).
- Decisions: D-001.
- Overlaps: S33 and S35 edit set_speed (:709-738) next. S47 edits `_block_occupancy` at :318-322, next to :306-310.
- Size: small.

### S33. Throttle: the wanted speed follows what was sent

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 10 (throttle-m1), 29 (throttle-6), 33 (throttle-11).
- Files: `services/pi_services/throttle_gui.py` (:455-458, :579, :657-660, :665-671, :709, :723, :798-808, :876-885, :1341-1348, :1375-1389, :1502-1508), `tests/unit/test_throttle.py`.
- Change: `wanted` records what was last sent, raw commands included: an accepted raw `<t>` speed and a raw stop set it (finding 29), and Hand back marks it unknown when automation may drive. Any non-zero speed is checked for block, HALT and right of way unless the loco is known to be at that speed or faster, so a stopped loco is never restarted unchecked (finding 10: 6313 stopped by raw `<t 6313 0 1>` under a HALT is refused at step 10). The main and extra-loco sliders follow the session after refusals and raw stops (finding 33).
- Blocked on: nothing; after S32.
- Decisions: D-001.
- Overlaps: S34 edits raw() :798-808 after this; S35 edits set_speed after this. S51 may edit :842-858 (the raw-command gate), between this PR's lines.
- Size: medium.

### S34. Throttle raw gate: nothing resumes at power-on (M-09)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 11 (throttle-m2), 46 (throttle-8).
- Files: `services/pi_services/throttle_modes.py` (:214-218, :260, :264, :266-268, :429-436), `services/pi_services/throttle_gui.py` (:798-801, :864-866), `tests/unit/test_throttle_raw.py`, `tests/unit/test_throttle.py`.
- Change: raw `<0>` latches the stop as the EMERGENCY STOP button does. Raw `<1 ...>` after CONFIRM first sends speed 0 to every roster loco (M-09), or is refused while that cannot be sent. CV122 joins PROTECTED_CVS, so throttle debug cannot set 645's Remember Current Speed (M-15). The CSB1's resume behaviour is checked on the bench after D-215, as a separate yes.
- Blocked on: nothing; after S33 (raw() lines).
- Decisions: M-09, M-15, D-215.
- Overlaps: S35 edits `throttle_modes.py` :51, :184-186, :253, :338, other lines.
- Size: small.

### S35. Throttle: drive limits in every mode (D-309)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 12 (throttle-5).
- Files: `services/pi_services/throttle_modes.py` (:51, :184-186, :253, :338), `services/pi_services/throttle_gui.py` (:694-738, :1108, :1379), `tests/unit/test_throttle.py`, `tests/unit/test_throttle_raw.py`.
- Change: when armed, the Throttle applies the M-01 and D-301 limits in every mode, raw `<t>` commands and extra locos included (D-309): 6313 forward only to step 24; 645 to step 60 with reverse only as M-01 allows; 3176 and 688 forward only to step 24; any other loco refused. The limits come from the same per-loco table as S16 and DRIVE_LIMITS (`supervised_drive.py:120-129`), or from a table with a test that it matches them if S16 has not merged. Slider ranges follow the cap. Widening needs a new owner approval (D-255).
- Blocked on: nothing; after S33 and S34 (same set_speed and raw lines).
- Decisions: D-309, M-01, D-301, D-255.
- Overlaps: S16 owns the lap's table; B11 removes the always-true test at :723 after this. S48 edits `throttle_gui.py` :347-354 and `throttle_modes.py` :495-496, other lines.
- Size: medium.

### S36. Throttle: no debug action without an audit record

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 13 (throttle-3).
- Files: `services/pi_services/throttle_gui.py` (:946-956), `tests/unit/test_throttle.py`.
- Change: a failed audit write refuses the debug action and says why, as kitt_admin's strict audit does; a stop or speed 0 still goes out. `CLAUDE.md:42-43`: debug is always logged. Closes open gap 5 (recorded in D12).
- Blocked on: nothing.
- Decisions: none beyond `CLAUDE.md`.
- Overlaps: B11 removes the duplicate import at :964 after this.
- Size: small.

### S37. Occupancy: a new unexplained detection ends the override

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 14 (occ-1).
- Files: `services/pi_services/occupancy.py` (:754-761, :1184-1211), `tests/unit/test_occupancy.py`.
- Change: a second unexplained detection always gives the Halt a new serial, even when its reason text matches one already latched, so an active throttle-debug override no longer covers it and the banner changes, as the Override docstring (:1186-1187) and `throttle_gui.py:496-497` say.
- Blocked on: nothing.
- Decisions: D-001.
- Overlaps: S38 edits :1161-1181, next to :1184: S37 first. S49 edits :1230 of the same file.
- Size: small.

### S38. Occupancy: acknowledging a halt anchors no ghost on a clear detector

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 15 (occ-2).
- Files: `services/pi_services/occupancy.py` (:826-830, :1161-1181), `tests/unit/test_occupancy.py`.
- Change: acknowledge_halt anchors an unidentified train only in a halt block whose detector does not read CLEAR, so a later detection in a block that read CLEAR raises a halt again, as the message at :1181 says.
- Blocked on: nothing; after S37.
- Decisions: D-001.
- Overlaps: B10 (:845-856) is near.
- Size: small.

### S39. Halt records: a damaged halt file or report keeps the halt (merged)

- Area: motion and dispatch, and KITT LINK. Merged: motion finding 16 and KITT LINK findings 7, 8 and 87 both fix a halt that is lost when its record is damaged, in `link_occupancy.py` lines next to each other (:94-96 and :98-108), and each note proposed pairing them.
- Findings: `motion-dispatch.md` 16 (occ-3); `kitt-link.md` 7 (LSS-1), 8 (LSS-M1), 87 (LSS-16).
- Files: `services/pi_services/occupancy.py` (:1404-1411, :1426-1441), `services/pi_services/link_occupancy.py` (:21-22, :70-78, :94-96, :98-108, :159-161, :315-316, :332-345), `tests/unit/test_occupancy.py` (:812-848 and new tests), `tests/unit/test_block_lights.py` (:215-237).
- Change: report_from_dict raises on a damaged or missing halt record instead of returning an unhalted report, and link_occupancy.read_report turns that into no report (every block UNKNOWN), so the Throttle and block lights never get a fail-open report. When `occupancy_halt.json` exists but cannot be read, load_halt restores a halt ("halt record unreadable"), and KITT LINK warns. As with any halt, only an admin acknowledges it. A stale report blinded by read_report keeps a halt reason ("occupancy report not updated"), so the Throttle's halt gate and banner show, and it clears when a fresh report arrives. A failed _save shows in KITT LINK's banner. The docstring at :21-22 matches. Tests: a damaged halt record in the report; from finding 87, a damaged and a partial halt file, a failed report write, the lost-events branch, and the block_lights exception path and CLI. Finding 87's link_signals cases go with C37.
- Blocked on: nothing (`CLAUDE.md:47-48`, D-001).
- Decisions: D-001, D-310.
- Overlaps: #139 (`link_occupancy.py`). S49 (:357-362), S55 (:272-292) and S15 (:125, `kitt-link.md` finding 37) edit other lines of `link_occupancy.py`.
- Size: small.

### S40. Occupancy: RFID readers need commissioning

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 17 (occ-4).
- Files: `services/pi_services/occupancy.py` (:110-116, :900-939, :1366-1373), `kitt/layouts/oval-4x8/occupancy.toml` (reader entries, if any), `tests/unit/test_occupancy.py`.
- Change: RFID readers get a commissioned flag like detectors; a read from an uncommissioned reader is logged but anchors no train; the checklist can mark a reader COMMISSIONED once its step passes (`docs/commissioning.md:5`). No reader is placed today. A reader step in `docs/commissioning.md` lands after #164 (S4) and S15.
- Blocked on: nothing.
- Decisions: D-001.
- Overlaps: #164 and S15 edit `docs/commissioning.md` :10-11 and :47-56.
- Size: medium.

### S41. CLAUDE.md: name the drive's Pi-offline gap

- Area: motion and dispatch (`CLAUDE.md`).
- Findings: `motion-dispatch.md` 45 (SD-4).
- Files: `CLAUDE.md` (:14-15, or the named test-oval exceptions at :52-61).
- Change: `CLAUDE.md` names the drive's accepted Pi-offline gap (a dead Pi leaves the loco at up to its cap until track power is cut; the drill in `docs/supervised-drive.md:192-210`) beside X13, X14, D-223 and the named test-oval exceptions that #161 added (D-335). Wording only; in force already as merged on main (`decisions.md:187-189`).
- Blocked on: nothing; the owner approves at its head. Opens after #174 (S2) merges (each `CLAUDE.md` edit is its own PR). #161 merged at 20:17 UTC (D-335).
- Decisions: D-317, D-002, D-335.
- Overlaps: #174 (S2) and B7 (if `CLAUDE.md:68` changes) edit `CLAUDE.md`.
- Size: small.

### S42. Supervised drive: record the D-317 named exception

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 4 (SD-1).
- Files: `services/pi_services/supervised_drive.py` (:5-10 docstring, drive log writer), `docs/supervised-drive.md` (:26-28), `tests/unit/test_supervised_drive.py`.
- Change: the drive cites the named test-oval exception (`CLAUDE.md:52-55`). The docstring and the guide say the typed by-eye turnout checklist stands in for the IR foul check and lined confirmation on the test oval only, within M-01, and `supervised_drives.log` records each use as that exception (who, when). The refusals already keep it to the test track (:290-291). D-323 still keeps the drive off the oval (S19).
- Blocked on: nothing; after S24 and D11. #161 merged with the D-317 wording (D-335), and the owner's approval at #161's head covers that wording; D-317's own dashboard row (Q-088) is a record formality.
- Decisions: D-317, D-335, D-263, D-323, M-01.
- Overlaps: D11 edits other lines of the guide.
- Size: small.

### S43. Supervised lap: the sensorless main loop as the D-315 named exception

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 6 (laps-13).
- Files: `services/pi_services/supervised_lap.py` (:4-5 docstring, run log :889-900), `tests/unit/test_supervised_lap.py`.
- Change: the lap records the typed "main loop is clear" as the D-315 named exception (`CLAUDE.md:56-57`): test oval only (S20), logged each use with who typed it, when and which loop. It applies only after D-249 is built and D-302 is lifted; until then S19 refuses the lap. The dispatcher keeps refusing no_occupancy_sensor (S26).
- Blocked on: nothing; after S20 and S24 (same file). #161 merged with the D-315 wording (D-335).
- Decisions: D-315, D-335, D-302, D-249, D-001.
- Overlaps: C14 and D10 (log field list) touch the log. :489, which finding 6 cites, stays until B9 (S20 refuses `--layout full` and leaves the branch).
- Size: small.

### S46. Turnout positions: assumed or commanded is not set

- Area: KITT LINK.
- Findings: `kitt-link.md` 1 (llp-2, LLS-1, LSS-3), 11 (llp-m1), 51 (llp-11), 84 (llp-14).
- Files: `services/pi_services/link_layout.py` (:7-19, :396, :424-427, :445-451, :563-565), `services/pi_services/link_locos.py` (:715-717), `services/pi_services/throttle_gui.py` (:522-525), `tests/unit/test_link_layout.py`, `tests/unit/test_link_locos.py`, `tests/unit/test_throttle.py`.
- Change: ASSUMED_CLOSED maps to unknown, not STRAIGHT, in signal_aspects, link_locos._turnouts and throttle_gui._turnout_positions. path_ahead and paths therefore stop at an assumed turnout, as next_block already does, and the Throttle window does not allow speed through it. A CSB1 `<H id 0|1>` reply is recorded as the commanded state and never sets assumed=False, whatever turnouts_reported says. Only a sensed, fresh, positive position (D-249, D-329) may count as set, and none exists on main. The module docstring lists the Mega OCC lines and states that a commanded position is not a confirmed one. Tests: signal_aspects, path_ahead (finding 86's ASSUMED_CLOSED case) and the Throttle's block choice with assumed turnouts and a FREE block (the first half of finding 84; the linkdown half is in S47); `<H>` with turnouts_reported true stays assumed.
- Blocked on: nothing (existing rules settle it: D-001, D-204, D-249, the `CLAUDE.md` IR foul check). Rebase after #166 (S8), which edits other lines of `link_layout.py`.
- Decisions: D-001, D-204, D-249, D-302, D-329.
- Overlaps: #166 S8 (`link_layout.py` :549-553 and load_layout, other lines). S47 (`link_layout.py` :433-437 and docstring :25-26, between and next to this PR's lines): S46 first. S29 (`motion-dispatch.md` finding 3: `right_of_way.py` passes assumed turnouts with no IR check; its own PR, which reads `_turnout_positions`). S15 (`throttle_gui.py` :603-614, not edited here). S30 (`throttle_gui.py` :553-556, other lines). S48 (`link_locos.py` :686-707). C37 (link_signals) follows this PR.
- Size: medium.

### S47. Throttle with no usable occupancy report: last-seen FREE is not CLEAR

- Area: KITT LINK.
- Findings: `kitt-link.md` 2 (llp-1).
- Files: `services/pi_services/throttle_gui.py` (:318-322 `_block_occupancy`, :475-478), `services/pi_services/link_layout.py` (:25-26 docstring, :433-437), `tests/unit/test_link_layout.py` (:135-142), `tests/unit/test_throttle.py`.
- Change: when the Throttle window has no usable report (file missing or damaged, or no data folder), `_block_occupancy` returns UNKNOWN in place of None, and the right-of-way plan at :475-478 maps every block not read OCCUPIED to UNKNOWN. With S15 merged first, only D-296's by-hand path in throttle debug can then enter it, with a warning. The `link_layout.py` docstring at :25-26 calls the state "LAST SEEN, not live truth" while the Throttle uses it for protection; it states what the Throttle may take from it (an OCCUPIED reading counts; FREE is not CLEAR on its own). The window's own OCCUPIED reading still counts. LayoutState drops FREE to unknown on CSB1 close or linkdown and on Mega link loss. The history replay at `throttle_gui.py:1011-1013` goes through MonitorState.ingest and is fixed by S55. Tests: block state after CSB1 and Mega/rfid linkdown (the second half of finding 84), and the Throttle's choice with no report.
- Blocked on: after S15 (D-296's throttle-debug-only limit; until S15 merges, refuse_speed allows UNKNOWN by hand in every mode, motion finding 42). After #166 (S8, same file `link_layout.py`, other lines) and S46 (`link_layout.py` :424-427 and :445-451, either side of :433-437). The history part comes with S55.
- Decisions: D-001, D-296, D-310.
- Overlaps: S15 (`throttle_gui.py` :603-614; this PR leaves those lines alone, and its UNKNOWN result goes into S15's rule). S32 (`throttle_gui.py` :306-310, next to :318-322). S46 (`link_layout.py` :424-427 and :445-451, either side of :433-437; S46 first). S55 (history replay). C28 reads csb1_link but does not edit these lines.
- Size: small.

### S48. Loco placement: assumed only in throttle debug, never copied from another loco

- Area: KITT LINK.
- Findings: `kitt-link.md` 3 (LLS-2), 4 (LLS-M1), 86 (LLS-10).
- Files: `services/pi_services/link_locos.py` (:9, :536, :686-707), `services/pi_services/throttle_gui.py` (:347-354, warnings list), `services/pi_services/throttle_modes.py` (:495-496), `tests/unit/test_link_locos.py` (:39-56, :311-367), `tests/unit/test_throttle.py`.
- Change: locate() assumes a placement only for the loco that is itself the only active loco. It never writes block or previous_block into another loco's record (finding 4, fixed in every mode). An UNKNOWN or NO_DETECTOR block, or an inactive loco on the track, prevents the assumption. A previous_block taken from an assumed placement is not a heading. The Throttle reads Location.how: an assumed placement counts only in throttle debug, by hand, with a warning that names it as assumed. In every other mode the loco is not placed and its block is UNKNOWN (D-326). The docstrings at :9 and :536 say the Throttle uses this placement for drive permission. Tests from finding 86: locate with UNKNOWN and NO_DETECTOR blocks, a parked loco, and a loco not in the active list. Finding 86's other cases go with S46 (ASSUMED_CLOSED), C24 (two-number START) and C34 (duplicate roster ids).
- Blocked on: after S15 (D-326 answered Q-085; the throttle-debug-only limit for an UNKNOWN block is S15's, D-296, and until S15 merges refuse_speed allows UNKNOWN by hand in every mode).
- Decisions: D-001, D-296, D-308, D-326.
- Overlaps: S46 (`link_locos.py` :715-717). C24 (:70, :644-648). C34 (:553-572). S15 and S35 (`throttle_gui.py`, other lines). `throttle_modes.py` :495-496 is inside refuse_speed, where S15 edits :484-486 and :499 and B11 later removes the automatic path (:481-501): order S15, S48, then B11 rebases on both.
- Size: medium.

### S49. Checked by eye: hand driving in developer mode only, recorded, expiring, no preselection; automatic runs need a block list (merged)

- Area: KITT LINK, and motion and dispatch. Merged: C20 (`motion-dispatch.md` finding 37) changes `occupancy.py` :1283-1293, the same lines of refuse_automatic that this PR changes for D-321, so it is folded in here as C20 itself proposed.
- Findings: `kitt-link.md` 5 (link-gui-2-2), 6 (link-gui-1-1); `motion-dispatch.md` 37 (occ-9).
- Files: `services/pi_services/occupancy.py` (:1106-1107, :1230, :1283-1293), `services/pi_services/link_occupancy.py` (:357-362), `services/pi_services/link_monitor_gui.py` (:1270-1358, :3671-3718), `tests/unit/test_occupancy.py`, `tests/unit/test_link_admin.py`.
- Change: per D-321, an "empty, checked by eye" for a block with no detector is recorded only in developer mode, with a strict audit line (who, which block, when) written first. It expires at the end of the session or after a short fixed time, whichever comes first; the PR proposes the time and the owner approves it at the head. The engine keeps it as its own source. signal_states, refuse_automatic, semi-auto, full control and every automatic path see the block as UNKNOWN; only hand driving in developer mode counts it as CLEAR. The dialog opens with nothing chosen (no set_active(0)), and Record does nothing until a block, loco or train is chosen. refuse_automatic also refuses an automatic run with an empty block list, as its docstring and D-001 say (finding 37). Tests include the eye_apply re-check and the no-preselection check, which are the eye_apply part of `kitt-link.md` finding 81, and the empty block list. Placing a loco and dropping a train keep their admin gate.
- Blocked on: nothing (D-321 answered Q-084).
- Decisions: D-001, D-296, D-321.
- Overlaps: S39 (`link_occupancy.py` other lines). S37 (:1184-1211), S38, S40 and C19 (`occupancy.py`, other lines; C19's :1116-1121 is next to :1106-1107, so C19 opens after this). B10 (:1298-1335, next; B10 keeps refuse_automatic). D12 (permission-modes rows A8 and P21 follow this gate). C40 and C41 (`test_link_admin.py`). C49 (`link_monitor_gui.py` :1363-1365, next to :1270-1358). #127 and #144 (`link_monitor_gui.py`).
- Size: medium.

### S50. Lap start gate and prog_reader: the port is free only when every holder could be read

- Area: KITT LINK (with one `prog_reader.py` function).
- Findings: `kitt-link.md` 9 (lmc-2).
- Files: `services/pi_services/link_monitor.py` (:270-274, :1008-1015), `services/pi_services/link_debug.py` (:159), `services/pi_services/prog_reader.py` (:57-72, port_holders), `tests/unit/test_link_monitor.py` (:664-690), `tests/unit/test_prog_reader.py`.
- Change: scan_holders sets port_free[link] false when any /proc/<pid>/fd entry could not be read, and start_check names the unreadable count as the reason for refusing. Test: port_free with unreadable entries (finding 80's port_free part). The same fail-open skip is in prog_reader.port_holders (`prog_reader.py:57-72`, `except OSError: continue`); it reports an unreadable fd directory as an unknown holder, so prog_reader does not take the port then, with a test. The KITT LINK group left that sibling to the motion prog_reader PR and the motion note's per-file entry left it to this finding, so it is placed here.
- Blocked on: nothing (D-002); after S55 (`test_link_monitor.py` :664-690 is inside S55's :546-799).
- Decisions: D-002.
- Overlaps: S55 (`test_link_monitor.py`): S55 first. C1 (exclusive open on both lap paths, `lap_scheduler.py`). C16 and B7 (`prog_reader.py` :13-16, :48, :51-53, :177-186) and C44 (:127-145, :255): other lines; C16 also edits `test_prog_reader.py` :15-35, :166-170. C28 (`link_monitor.py` :305-318). #127 and #144 (`link_monitor.py`).
- Size: small.

### S51. read_sketch follows sequences or calls the route unknown

- Area: KITT LINK.
- Findings: `kitt-link.md` 10 (llp-3), 85 (llp-15).
- Files: `services/pi_services/link_routes.py` (:38, :114-128), `services/pi_services/throttle_gui.py` (:842-858) only if the gate needs an "unknown" value, `tests/unit/test_link_debug.py` (:97-118).
- Change: read_sketch follows START, CALL and FOLLOW into SEQUENCEs, as link_xref already does for SENDLOCO (`link_xref.py:613-614`), and reads SETLOCO with FWD or REV as driving a loco. A route it cannot resolve is marked unknown, and the Throttle's debug-mode raw-command gate refuses a raw `</ START n>` for an unknown route. Tests: indirection, SETLOCO with FWD and REV, and an unresolvable route. Finding 85's other cases go with C24 (two-number START) and C31 (malformed routes.toml); why ROUTE 101 is LAP stays with S12 and S14.
- Blocked on: nothing (latent; the `CLAUDE.md` IR foul check, D-249).
- Decisions: D-249.
- Overlaps: S12 (`link_routes.py` :195). C2 (:206-207). C24 (:45, :230-236, :278-286). C31 (:143-155). #170 S11 (`test_link_debug.py`, other lines). S33 and S34 (`throttle_gui.py` :798-808, :864-866, :876-885, either side of :842-858).
- Size: small.

### S52. Developer idle counts only developer activity

- Area: KITT LINK.
- Findings: `kitt-link.md` 12 (LAU-1), 88 (LAU-17).
- Files: `services/pi_services/kitt_admin.py` (:173-176, :195-201), `services/pi_services/link_monitor_gui.py` (:4444-4445), `tests/unit/test_kitt_admin.py` (:315-335).
- Change: AdminSession keeps a developer last-activity time apart from admin's. Only Console input and the developer banner refresh it (`docs/permission-modes.md:373-376`). A key typed elsewhere in KITT LINK, the Orders tab for example, refreshes admin idle only. Test: developer idle against non-developer activity. Finding 88's other cases go with S53 (failed proof unlink), C29 (restore then a new order) and C30 (load without next_id).
- Blocked on: nothing.
- Decisions: D-244.
- Overlaps: S57, S53, C42 and B14 (`kitt_admin.py`, other lines). #127 and #144 (`link_monitor_gui.py`).
- Size: small.

### S53. Leaving admin mode always ends the Throttle proof

- Area: KITT LINK.
- Findings: `kitt-link.md` 14 (LAU-14).
- Files: `services/pi_services/kitt_admin.py` (:315-319), `services/pi_services/admin_token.py` (:176-179), `tests/unit/test_admin_token.py`, `tests/unit/test_kitt_admin.py`.
- Change: if the proof file cannot be unlinked, remove() overwrites it with an expired record that check() refuses. KITT LINK retries each tick and shows a warning until the file is gone. Test: a failed unlink and a failed rewrite (finding 88's proof part).
- Blocked on: nothing.
- Decisions: D-241.
- Overlaps: S52 and S57 (`kitt_admin.py`, other lines). B13 (:329-330, next).
- Size: small.

### S54. --log and --replay refuse device paths

- Area: KITT LINK.
- Findings: `kitt-link.md` 15 (lmc-5).
- Files: `services/pi_services/link_monitor.py` (:537, :584-585, :1044, :1051), `tests/unit/test_link_monitor.py`.
- Change: a `--log` or `--replay` path that is a character or block device, or that lies under /dev, is refused before anything opens it, as link_usbmon._open_readonly does. The module docstring (:7-8) and `docs/link-monitor.md:726-727` then hold. Test: a behaviour test with a device path, in addition to test_no_open_of_a_device's text check (finding 80's device part).
- Blocked on: nothing (D-002).
- Decisions: D-002.
- Overlaps: S50, S55 and C27 (`link_monitor.py`, other lines; C27's :539-542 is next to :537, so this PR first). #127 and #144 (`link_monitor.py`).
- Size: small.

### S55. KITT LINK start: every block UNKNOWN until a live report; history shown dimmed

- Area: KITT LINK.
- Findings: `kitt-link.md` 39 (lmc-3), 64 (lmc-16), 80 (lmc-15).
- Files: `services/pi_services/link_monitor.py` (:161-171, :1147-1153), `services/pi_services/link_occupancy.py` (:272-292), `docs/link-monitor.md` (:808, :862, :1192), `tests/unit/test_link_monitor.py` (:493-503, :546-799), `tests/unit/test_occupancy.py`.
- Change: per D-310, history events reloaded from the log are shown in the panes and plan dimmed, as history, but never change LayoutState, the occupancy engine's readings, or link_locos paths and next_block. Every block starts UNKNOWN until a live report arrives. The Throttle window's replay (`throttle_gui.py:1011-1013`) goes through MonitorState.ingest and gets the same rule. The doc at :862 and :1192 says reloaded lines are history only. Test: history at start-up changes neither the layout nor occupancy (finding 80's first part). Finding 80's other parts go with S50 (port_free), S54 (device open), C27 (non-finite ts and pid) and C25 (usbmon prog).
- Blocked on: nothing (D-310 answered Q-082). #166 S8 left this half of D-310 to this PR.
- Decisions: D-001, D-310.
- Overlaps: #166 S8. S47 (relies on this for the Throttle's history replay). S39 and S49 (`link_occupancy.py`, other lines). C25 (`link_monitor.py` :1163-1174, next to :1147-1153: this PR first). In `test_link_monitor.py` this PR goes before S56 (:445-500, which holds :493-503), S50 (:664-690) and C27 (:579-583), both inside :546-799. #127, #144 and #139 (`link_monitor.py`, `link_occupancy.py`, `link-monitor.md`). D13 (other `link-monitor.md` lines).
- Size: medium.

### S56. Viewer pins: only the allowed messages, the lap gate and lap input

- Area: KITT LINK.
- Findings: `kitt-link.md` 82 (link-gui-2-7, link-debug-inventory-4), 83 (link-gui-2-8).
- Files: `tests/unit/test_link_debug.py` (:478-613), `tests/unit/test_link_monitor.py` (:445-500).
- Change: static AST tests fail CI if any viewer module adds a sendto, connect or socket other than kitt_mute.send_request's on/off mute payload, calls feed_child on the embedded lap terminal (`link_monitor_gui.py:3057`), or adds a process start or signal beyond the pinned ones. Further AST checks: start_lap refuses outside developer mode (`link_monitor_gui.py:3807-3810`), and lap terminal input passes only in developer mode (:3608-3609, :4434-4443). GTK snapshot tests skip in CI, so these checks do not depend on them. The test docstring at :479-480 names the mute datagram. When the panel build PR adds hello and heartbeat (D-295), it adds them to the pinned list.
- Blocked on: nothing (D-318 asks for this test); after S55 (`test_link_monitor.py` :493-503, inside :445-500). #161 named these paths in `CLAUDE.md` (merged, D-335; `CLAUDE.md:21-26` on `b380b22`).
- Decisions: D-223, D-295, D-318, D-335.
- Overlaps: S55 (`test_link_monitor.py`): S55 first. #170 S11 (`test_link_debug.py`, other lines). S51 (`test_link_debug.py` :97-118). C33 (`test_link_debug.py` :375-376). B14 (removes the mute_command test at :372-380). C39 (the start_lap audit line must stay inside the pinned shape).
- Size: small.

### S58. Cirkitt DCC protection checks: short current over the whole feeder path, and trip against the wire

- Area: Cirkitt.
- Findings: `cirkitt.md` 1, 2.
- Files: `services/pi_services/cirkitt_checks.py` (:199-215, :218-219, :233-245, :260-286, :289-309), `services/pi_services/cirkitt_wirechecks.py` (:84-100), `tests/unit/test_cirkitt_checks.py` (:224-231, new tests), `tests/unit/test_cirkitt_wirechecks.py` (new tests).
- Change: the predicted short current and the DCC drop at trip use the loop resistance summed along the chain of DCC links from the booster (csb1 -> track_main -> bd20 and detectors) to the far end of each link, as `docs/cirkitt-designer.md:537` asks. A link is no longer judged on its own wire. A new check compares each DCC link's trip_a, and each DCC conductor's trip_a, with the wire's ampacity, because the booster trip is the only overcurrent protection there (designer :536). It uses the 9.5 values now in the code (WARN above the 60 degC ampacity, FAIL above the 75 degC ampacity), and the result is CANNOT CHECK when awg is not recorded. Tests: the chained-feeder test asserts the short current and drop through both links (probe: 11.0 A per link alone, about 5.5 A through both, trip 5 A), and a 28 AWG 0.2 m feeder behind a 5 A trip reads FAIL. The real `kitt-system.toml` records no awg on its DCC links, so it reads CANNOT CHECK and the "real file has no FAIL" test holds. No change to `kitt-system.toml`.
- Blocked on: nothing. D-334 (Q-097) makes the thresholds adjustable settings, which S61 builds; D-334 says the short and trip fixes go ahead regardless, and this PR is correct under any values.
- Decisions: D-229 (Cirkitt is advice only), D-334 (thresholds become settings with the 9.5 values as defaults; S61), D-215 (nothing powered).
- Overlaps: #120 edits the header docstring of `cirkitt_checks.py` (:8-10), adds check_regulator after check_supply, and edits `test_cirkitt_checks.py`. #89 to #94 add module names to the safety lists in `test_cirkitt_checks.py` :278-330. These are different lines; Ron checks merge order. S59, C47 and S61 edit `cirkitt_wirechecks.py` after this PR; S61 also turns the ampacity thresholds this PR uses into settings. C53 and C54 follow it in `cirkitt_checks.py` and `test_cirkitt_checks.py`. First in the Cirkitt wave (D-236).
- Size: medium.

### S59. Cirkitt per-wire checks: mains wires are NOT CHECKED

- Area: Cirkitt.
- Findings: `cirkitt.md` 3.
- Files: `services/pi_services/cirkitt_wirechecks.py` (check_wire, :66-147; the edit is an AC branch at :70-71, after net_kind is read and before the terminal-gauge check), `tests/unit/test_cirkitt_wirechecks.py` (new test).
- Change: a wire whose link has net "ac" gets NOT CHECKED (mains, outside Cirkitt's low-voltage AWG table), as `cirkitt_checks.py:411-413` already does for the link. No current or drop row reads OK for it, and worst_by_wire never colours a mains wire OK. The test has an AC wire with current_a and volts set.
- Blocked on: S58 (same function in `cirkitt_wirechecks.py`; merge main in). No owner question: the fix is correct under any answer to the open part of Q-012.
- Decisions: D-331 (Q-012: GFCI for the whole layout; the rest of Q-012, including no home-built mains wiring, stays open), D-327.
- Overlaps: C47 (:48-51) and S61 (:18-19, :22, :37-39, :103-109, the last inside check_wire) edit the same file after this PR; S61 merges after S58 and S59. The three AC links (`kitt-system.toml:330-355`) are not changed.
- Size: small.

### S60. Cirkitt D-267: a wire to a Pi header pin is an ERC error and the draft editor refuses it

- Area: Cirkitt.
- Findings: `cirkitt.md` 4, 18.
- Files: `services/pi_services/cirkitt_erc.py` (a new rule, outside the pull-up rule at :85-94), `services/pi_services/cirkitt_edit.py` (:105-116 _apply, :235-240 export_patch), `docs/cirkitt-designer.md` (:540-541), `tests/unit/test_cirkitt_erc.py` (new test), `tests/unit/test_cirkitt_edit.py` (new test).
- Change: the ERC reports an ERROR citing D-267 for any wire end on a Raspberry Pi part pin other than its USB ports (the header pins in `hardware/parts/raspberry-pi-5.toml`, for example :209 and :228). The draft editor refuses such a change (EditError, nothing changes) and refuses to export a draft that holds one, so it cannot leave as a patch. The design doc's board-pin and logic-level rows drop the "Pi GPIO 3.3 V only" check and state that nothing is wired to the Pi header; on the layout the Pi connects only through USB (D-267, J5 and a USB-to-serial adapter per D-333). `cirkitt_model.py:286-290` is unchanged, so the repository files still load and the error is shown.
- Blocked on: nothing.
- Decisions: D-267, D-333.
- Overlaps: #168 (S6) adds the same rule to `kitt_inventory.py`; this PR uses the same wording. D5 (batch 1) adds the D-267 note to `raspberry-pi-5.toml`; that file is not touched here. C45 and C47 edit `cirkitt_erc.py` after this PR. C50 edits `cirkitt_edit.py` :230-231 next to :235-240 after it. D15 edits designer :543 next to :540-541. No stack PR wires a Pi pin (#96 and #98 were checked).
- Size: small.

### S61. Cirkitt check thresholds as adjustable settings, and the wire colour check (D-334)

- Area: Cirkitt.
- Findings: `cirkitt.md` 27, and the note's "Questions for the owner" item (SAFETY, thresholds), recorded as Q-097 and answered by D-334 (20:08 UTC). Formerly B15.
- Files: `services/pi_services/cirkitt_checks.py` (:18-19 docstring, :44-50 thresholds), `services/pi_services/cirkitt_wirechecks.py` (:18-19, :22, :37-39, :103-109), `docs/cirkitt-designer.md` (:505-506, :859-861), `tests/unit/test_cirkitt_checks.py`, `tests/unit/test_cirkitt_wirechecks.py`.
- Change: per D-334, Cirkitt's check thresholds become adjustable settings, not fixed values. The defaults are the `docs/cirkitt-designer.md` 9.5 values: wire heat WARN above the 60 degC and FAIL above the 75 degC rating; DC drop 3 % / 5 %; DCC drop 0.5 V / 1 V at trip; predicted short at least 2x the CSB1 trip current; wire colours a warning. Each setting shows its recommended range, and this PR proposes the ranges for the owner's approval at its head. A value set outside its range is flagged on every report. The colour check becomes a WARN for track and accessory wires, not an INFO for DCC wires only. The code and the design doc cite D-334 instead of saying the owner has not decided, and the wirechecks docstring stops calling 9.5 "decision 9.5". Cirkitt stays advice only. Tests: the defaults equal the 9.5 values, an out-of-range setting is flagged on the report, and a track or accessory wire in another colour gives a WARN.
- Blocked on: nothing (D-334 answered Q-097); after S58 and S59 (:103-109 is inside check_wire, :66-147, which both edit; merge main in). The owner approves the proposed ranges at the head.
- Decisions: D-334, D-229.
- Overlaps: S58 adds the trip-against-wire check, whose thresholds this PR also makes settings. C53 edits the `cirkitt_checks.py` docstring at :13-16, next to :18-19. D15 edits designer :508-513, next to :505-506.
- Size: medium.

### S62. Supervised drive checklist: T1 to T4 and the south straight (D-323)

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 5 (SD-2). Split from batch 1 S13: D-323 put the drive checklist in S13, and D-302 defers S13 to the D-249 work, but the drive does not wait on D-249 (D-317, `CLAUDE.md:54-55`).
- Files: `services/pi_services/supervised_drive.py` (checklist :306-320), `docs/supervised-drive.md` (:86-92, :257-258), `tests/unit/test_supervised_drive.py`.
- Change: the drive's typed checklist names the oval's turnouts T1 to T4, not turnouts 1 and 2 (scaffold addresses), and its items no longer conflict with M-15 (a matching T3/T4 pair shorts B5 when closed and B6 when thrown). It states D-323: no drive through the south straight (B5, B6, T3, T4) until the B5/B6 shorts are fixed and the fix is recorded. Test: the checklist names T1 to T4.
- Blocked on: nothing; after S24 (same checklist lines). S19's drive refusal is lifted only after this PR merges.
- Decisions: D-323, D-317, M-15, D-302.
- Overlaps: order S24, S62, S44 (all edit `supervised_drive.py` :306-320). D11 goes first in the guide and leaves :86-92 and :257-258 to this PR. Batch 1 S13 keeps the lap checklist and the Loco selector tooltip.
- Size: small.

- Pointer, not a batch 2 PR: F1 (firmware, Phase 2 batch 3). `firmware/lift_controller/lift_controller.ino:168-170` reads the track lift limits active-LOW (a normally open contact), against the normally closed contacts #169 (S17) records under D-265's fail-safe STOP principle, and has no e-stop input.

## SAFETY, blocked on an owner question

### S44. Supervised drive: 645's speed memory and the power-cut drill

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 19 (SD-M1).
- Files: `services/pi_services/supervised_drive.py` (checklist :306-320, or DRIVE_LIMITS :124-128), `docs/supervised-drive.md` (:212-221, :274), `tests/unit/test_supervised_drive.py`.
- Change: the drill and the oval step stop promising the train stays stopped for 645: with CV122 bit 1 on (M-15) it may resume its remembered speed at the next power-on. The code follows the owner's answer: either a 645 drive is refused until R-24's CV122 read is recorded with Remember Current Speed off, or a typed 645 checklist item stands in.
- Blocked on: an owner question Ron raises (Q-098 to Q-101, ids assigned when raised), SAFETY: whether a 645 drive waits for the CV122 read or a typed item stands in; D-255 says drive limits change only through their own design. After S24 and S62 (same checklist).
- Decisions: M-15, M-01, M-09, D-255, D-215.
- Overlaps: order S24, S62, S44 (`supervised_drive.py` :306-320). D11 goes first and leaves the :274 sentence to this PR.
- Size: small.

### S45. Supervised lap: no pre-typed answers

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` Unsure laps-11.
- Files: `services/pi_services/supervised_lap.py` (:373-375, :834-835), `services/pi_services/lap_scheduler.py` (:609-628), `tests/unit/test_supervised_lap.py` (:1316), `docs/lap-test.md` (:90-91).
- Change: if the owner reads `CLAUDE.md:50-51` ("never pre-answer them") as covering a default accepted with Enter, every lap checklist item and the ON and GO prompts are asked with nothing typed in, as the drive does (`ask(prompt, "")`), with the test and doc. Otherwise the reading is recorded and nothing changes.
- Blocked on: an owner question Ron raises (Q-098 to Q-101, ids assigned when raised), SAFETY: the owner's reading of `CLAUDE.md:50-51`. D-306 points the same way but does not decide it. After S19 (`lap_scheduler.py` :631-640, next to :609-628).
- Decisions: D-306.
- Overlaps: S19 (`lap_scheduler.py` :631-640): S19 first. S24 edits checklist_items next to :373-375; D10 edits other `lap-test.md` lines.
- Size: small.

### S57. Developer mode refused from a remote session (N14)

- Area: KITT LINK.
- Findings: `kitt-link.md` 13 (LAU-2).
- Files: `services/pi_services/kitt_admin.py` (:209-234), `tests/unit/test_kitt_admin.py`.
- Change: entering developer mode is refused when KITT LINK's environment shows SSH, when a parent process is sshd, tmux, screen or mosh (reusing the parent walk in `supervised_drive.py:241-280`), or when a known screen-sharing server is running, as N14 describes (`docs/permission-modes.md:330`, :355-361). It has to be in place before any live run after D-215.
- Blocked on: an owner question Ron raises (Q-098 to Q-101, ids assigned when raised), SAFETY: confirming N14. The row has no owner mark (`permission-modes.md:330`, "new; best effort"), and the doc lists it as still to build (:515-516).
- Decisions: D-215, D-241.
- Overlaps: S52 and S53 (`kitt_admin.py`, other lines). B14 removes AdminSession.since at :223 and :237, inside and next to this PR's lines: B14 opens after this. D12 edits the build-plan status lines in `permission-modes.md`; this PR does not touch that file.
- Size: small.

## Code and bundle PRs, blocked on nothing

### C12. Dispatcher: the CSB1's real replies and state after a link loss

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 20 (dispatch-4), 21 (dispatch-5), 23 (dispatch-6), 81 (dispatch-16).
- Files: `services/pi_services/dispatcher.py` (:156-182, :223-225, :328, :517-528, :571-600), `services/pi_services/dccex_serial.py` (:120-126), `docs/dispatch-design.md` (:33, :127-128, :207, :333), `tests/unit/test_dispatch.py`.
- Change: power is read from the CSB1's recorded replies (`<p1 MAIN>`, `<p1 JOIN>` on; `<p0>`, `<p0 MAIN>`, `<p0 JOIN>` and the main output's line off), with per-output lines no longer malformed, using the same rules as supervised_lap.main_power_lost (finding 20). Ordinary status lines (`<l>`, `<H>`, `<iDCC-EX>`, `<@>`) are not framing errors, which answers design open question 21 (finding 21). The declared-sensor set is rebuilt after a link loss or CSB1 restart (finding 23). DryRunTransport answers probes as the recorded CSB1 lines do; tests add real power and status lines, `_declared` after link loss, the sensor_uncertain and command_refused paths and ack with a blank operator (finding 81; the cases for findings 1, 22 and 24 come with S26 and C13).
- Blocked on: nothing; after S26 (P5 is next to P6).
- Decisions: D-001.
- Overlaps: C14 and C15 read the same power lines; C1 owns `dccex_serial.py:353-359`.
- Size: medium.

### C13. Dispatch map: sketch parser and ex_id range

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 22 (dispatch-2), 24 (dispatch-7), 57 (dispatch-15).
- Files: `services/pi_services/dispatch_map.py` (:112-113, :133-150, :290, :385, main()), `services/pi_services/dispatcher.py` (:725-735), `tests/unit/test_dispatch.py`.
- Change: the parser keeps numeric RESERVE(n), strips `/* */` comments, and either matches definitions at column 0 as its comment says or the comment is corrected so an indented two-argument ROUTE no longer ends an AUTOMATION body. RESERVE of a non-ALIAS name is a MapError, so the CLI exits 2. An ex_id above 99999 is refused at load, and a format_start error before any write is recorded as a refusal, not unknown_outcome. Tests for each.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: S27 (target schema), S28 (:26, :227-229) and B8 (:95-100) edit other lines; #170 changes the sketch the map is checked against.
- Size: medium.

### C14. Supervised lap: stop confirmation, hang-up record, open fault at the end

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 25 (laps-2), 26 (laps-3), 27 (laps-4), 84 (laps-15).
- Files: `services/pi_services/supervised_lap.py` (:259-266, :675-676, :811-816, :879-885), `services/pi_services/lap_scheduler.py` (:714-731, :830-832), `tests/unit/test_supervised_lap.py`, `tests/unit/test_lap_scheduler.py`.
- Change: stop() drains input before `<0>` and accepts only `<p0>`, `<p0 MAIN>`, `<p0 JOIN>` or the main output's line (finding 25), so the drive's guardian is released only on a real confirmation. A lap ended by SIGHUP still writes `supervised_laps.log` and closes the lamp (finding 26). A fault still open when the watch ends is logged as open with a non-zero exit (finding 27). Tests: a stale `<p0 B>`, stdout failing after Hangup, an open fault at the end, cmd_serve's loop, _console, EventPrinter, _finish and ask_with_default (finding 84; the KeyboardInterrupt case is S21's).
- Blocked on: nothing; after S21 (:879 is next to the watch).
- Decisions: none.
- Overlaps: S43 edits the run log :889-900; S19 the top of cmd_supervised; the drive tests run here because the drive uses the lap's stop.
- Size: medium.

### C15. Power lamp: per-output and JOIN power lines

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 38 (lamp-prog-temp-1), 89 (lamp-prog-temp-2).
- Files: `services/pi_services/power_lamp.py` (:5, :36, :49-65), `tests/unit/test_power_lamp.py` (:17-33, :100-107, :252-258).
- Change: the lamp reads per-output and JOIN power-off lines and lower-case names as supervised_lap.main_power_lost does, so it never shows G or B after main power off. Tests for those lines, the "open" reset branch and the /run/user and /tmp socket fallbacks.
- Blocked on: nothing.
- Decisions: D-267.
- Overlaps: same rules as C12 and C14.
- Size: small.

### C16. prog_reader: the drive in the driver list, and tests

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 39 (lamp-prog-temp-5), 90 (lamp-prog-temp-6).
- Files: `services/pi_services/prog_reader.py` (:15-16, :51-53), `tests/unit/test_prog_reader.py` (:15-35, :166-170).
- Change: `_KITT_DRIVERS_RE` includes supervised_drive, so prog_reader leaves the port alone while a drive starts. Tests for the deadline loop, TransportError, the `<r -1>` message, a PROG change in watch(), _single_instance, `--arm-live` and `--once`; unittest.main() moves below ExclusiveOpenTests.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: B7 edits :13-14 and :48 next to these lines: C16 first. S50 edits port_holders (:57-72) and C44 edits :127-145 and :255, other lines. C8 edits only the desktop entry.
- Size: small.

### C17. Throttle: a debug throw re-checks admin mode

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 30 (throttle-7).
- Files: `services/pi_services/throttle_gui.py` (:752-765), `tests/unit/test_throttle.py`.
- Change: a turnout throw in throttle debug calls check_admin(force=True) first, like every other debug-only action. The IR check still applies.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: B11 removes the always-empty lookup at :757 after this.
- Size: small.

### C18. Throttle window: log rotation and the password check off the main thread

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 31 (throttle-9), 32 (throttle-10), 88 (throttle-17).
- Files: `services/pi_services/throttle_gui.py` (:91-146, :1398-1412, :1466-1470), `tests/unit/test_throttle.py`.
- Change: LogTail reads the old file to its end before switching on rotation, and history() keeps the position it read to, so no detector line is lost (finding 31). Switching the interlock off runs the PAM check in a thread, as unlock does, so STOP and EMERGENCY STOP stay live (finding 32). Tests add rotation and reload_roster; finding 88's other cases come with S31, S32, S36, S33, C17, S34 and S15.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: other `throttle_gui.py` PRs edit other lines.
- Size: small.

### C19. Occupancy: config checks, placeholder siding sensor and demo text

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 34 (occ-6), 35 (occ-7), 36 (occ-8), 59 (occ-12), 82 (occ-13).
- Files: `services/pi_services/occupancy.py` (:165-173, :230-246, :293-305, :567, :1116-1121, :1322-1335), `tests/unit/test_occupancy.py` (:693-708 and new tests).
- Change: parse_config raises OccupancyConfigError for a section or entry that is not a table, so KITT LINK shows "occupancy not tracked" instead of stopping (35), and refuses one sensor on two blocks (36). siding_rule does not treat a placeholder IR reading as verified and the test at :703-706 is reversed (34). with_demo_detectors and the TrainReport.block comment match the code (59). Tests for these; the cases for findings 14 to 17 and 37 come with S37 to S40 and S49 (82).
- Blocked on: nothing.
- Decisions: D-001.
- Overlaps: S15 edits :1126-1129 (finding 58) and S49 edits :1106-1107, either side of :1116-1121: C19 opens after both. If the B10 vote removes siding_rule, the finding 34 part is dropped.
- Size: medium.

### C20. Merged into S49

`motion-dispatch.md` finding 37 (refuse_automatic refuses an empty block list) edits `occupancy.py` :1283-1293, the same lines S49 changes for D-321. It is part of S49, and C20 does not open as its own PR.

### C21. Right of way: field meanings, tail docstring and untested branches

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 61 (ROW-4), 62 (ROW-5), 85 (ROW-8).
- Files: `services/pi_services/right_of_way.py` (:27-28, :150, :440-443, :766-778, :854-866), `tests/unit/test_right_of_way.py` (new tests).
- Change: speed_allowed is False while a needed throw is only authorised, so it means what its doc says (D-249), and simulate() throws and moves in separate steps (61). The tail docstring says the block behind a stopped train also counts, with a test (62). New tests: the two-calls HOLD and track-ends-ahead branches, a topology other than the oval, and finding 28 and 62 cases (85; the check_plan routed-turnout IR part is S29's).
- Blocked on: nothing; after S29 and S30.
- Decisions: D-249.
- Overlaps: S15 edits :797-800; B11 :334.
- Size: medium.

### C22. Drive and guardian tests

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 83 (SD-8), 86 (DG-1), 87 (DG-2).
- Files: `tests/unit/test_supervised_drive.py`, `tests/unit/test_drive_guardian.py`.
- Change: drive: _set_momentum and _go abort on a fault or `<p0` line, the CLI stall result, MUTE listener and mute-state write failures, a live port from the map without `--port` (83; another loco's report is S23's). Guardian: the stale-reply flush tested on a real pty with `<p0>` queued after the stop sequence (86); the write deadline, a failed write, the early return when `<0>` failed, the failed-count log text, SIGTTIN, SIGTTOU and SIGPIPE (87). Tests only.
- Blocked on: nothing; after S23 (same test file).
- Decisions: none.
- Overlaps: S19, S24, S42, S44 and S62 add drive tests elsewhere in the file.
- Size: medium.

### C23. Pi temp bar test: the PCA9685 READY form

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 91 (lamp-prog-temp-10).
- Files: `tests/unit/test_pi_temp_bar.py` (:241-246).
- Change: parse_bar_pins is tested with the PCA9685 READY form of `docs/pi-temp-bar.md:74`.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: D8 changes `pi_temp_bar.py:46` and `pi_temp_bar.toml`, not this test.
- Size: small.

### C24. Two-number START form: the lap's loco shown as on an automation

- Area: KITT LINK.
- Findings: `kitt-link.md` 17 (LLS-3, llp-5).
- Files: `services/pi_services/link_locos.py` (:70, :644-648), `services/pi_services/link_routes.py` (:45, :230-236, :278-286), `tests/unit/test_link_locos.py`, `tests/unit/test_link_debug.py`.
- Change: both `_START_RE` patterns accept `</ START <loco> <n>>` as well as `</ START n>`, as `throttle_modes.py:370` already does. LocoBook marks that loco as on an automation, so the Throttle refuses full control on it, as it does for 6313. RouteHistory records the run with its loco, so a stopped or refused 645, 3176 or 688 lap appears under "last run". Tests: the two-number form, from findings 85 and 86.
- Blocked on: nothing.
- Decisions: D-297.
- Overlaps: S48 and S46 (`link_locos.py`, other lines). S51 and C31 (`link_routes.py`, other lines). S16 (the lap's loco list).
- Size: small.

### C25. usbmon copies keep the program that sent the line

- Area: KITT LINK.
- Findings: `kitt-link.md` 16 (lmc-1).
- Files: `services/pi_services/link_monitor.py` (:1163-1174), `docs/link-monitor.md` (:905-906), `tests/unit/test_link_usbmon.py` (:155-191), `tests/unit/test_link_locos.py`.
- Change: when pump() replaces the tap's csb1 tx and rx lines with usbmon copies, each copy keeps the tapped program name and records usbmon as its source in a separate field. link_locos then recognises the supervised lap's safe start, link_occupancy stops feeding the four roster locos in as possibly moving trains, and link_routes records the real starter. The docstring at :1163-1165 states this. Test: the downstream effect on link_locos and link_routes (finding 80's usbmon part).
- Blocked on: nothing; after S55 (:1147-1153 is next to :1163).
- Decisions: none.
- Overlaps: S55, C27 and C28 (`link_monitor.py`, other lines). C44 (`test_link_usbmon.py`, new tests in other lines). #127 and #144 (`link_monitor.py`).
- Size: small.

### C26. Test & routes: find and stop the real lap

- Area: KITT LINK.
- Findings: `kitt-link.md` 18 (link-gui-2-6), 68 (link-debug-inventory-7).
- Files: `services/pi_services/link_monitor_gui.py` (:3578-3582, :3797-3802, :4095), `services/pi_services/link_debug.py` (:17-18, :115-150), `tests/unit/test_link_debug.py`.
- Change: scan_laps reads /proc in demo and replay too, so STOP LAP, the Test & routes view, the Console and MUTE see a supervised lap started from a terminal. stop_laps re-reads the command line and then signals through a pidfd (os.pidfd_open and signal.pidfd_send_signal), so a recycled PID is never signalled. Where pidfd is not available, the docstring states the remaining window. It still sends SIGINT only.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: C39 (`link_monitor_gui.py` :3804-3845, next to :3797-3802: this PR first). C33, C42 and B14 (`link_debug.py`, other lines). S16 amendment (`link_debug.py` :10-11, :88-95). S56 (pins the signal call).
- Size: small.

### C27. Monitor events: refuse non-finite or out-of-range ts and pid

- Area: KITT LINK.
- Findings: `kitt-link.md` 19 (lmc-6).
- Files: `services/pi_services/link_monitor.py` (:93-107, :411-414, :539-542), `tests/unit/test_link_monitor.py` (:579-583).
- Change: Event.from_dict rejects NaN, infinite and out-of-range ts and pid. SocketSource.drain and read_jsonl skip a bad record, with a count, instead of raising. Nothing that fmt_ts cannot render is logged, so a restart no longer reloads it. Tests: NaN, Infinity and out-of-range ts and pid (finding 80's part).
- Blocked on: nothing; after S54 (:537 is next to :539-542) and S55 (`test_link_monitor.py` :579-583 is inside S55's :546-799).
- Decisions: none.
- Overlaps: S54, S55, C25 and C28 (`link_monitor.py`, other lines). S55 (`test_link_monitor.py`): S55 first.
- Size: small.

### C28. KITT LINK header: whether the CSB1 is watched, from live holders

- Area: KITT LINK.
- Findings: `kitt-link.md` 20 (lmc-7), 21 (lmc-4).
- Files: `services/pi_services/link_monitor.py` (:134, :175-176, :305-318, :911-916), `services/pi_services/link_monitor_gui.py` (:582-595), `docs/link-monitor.md` (:1037-1039), `tests/unit/test_link_monitor.py`.
- Change: a pid leaves tapped_pids when its process exits or closes the port. counts_as_tapped applies the DecoderPro check first, as describe_holders does. The terminal subtitle and the GUI's watch_markup follow blind_reason and usbmon instead of layout.csb1_link, so a logged "open" or a holder killed without "close" no longer shows "replies are live". `link_layout.py`'s csb1_link lines are not edited. The doc describes the subtitle as built.
- Blocked on: nothing.
- Decisions: D-002.
- Overlaps: S50 (`link_monitor.py` :270-274, :1008-1015). S55 (:161-171, next to :175-176). S47 (`link_layout.py` link lines). #127 and #144 (`link_monitor.py`, `link_monitor_gui.py`). D13 (other `link-monitor.md` lines).
- Size: small.

### C29. Backup restore keeps the beer queue in step with orders.db

- Area: KITT LINK.
- Findings: `kitt-link.md` 22 (LAU-3).
- Files: `services/pi_services/kitt_backup.py` (:3-5, :50, :277-297), `services/pi_services/link_monitor_gui.py` (:3400-3402), `tests/unit/test_kitt_backup.py` (:72-95).
- Change: the backup includes `beer_queue.json`, and a restore restores it with orders.db under the queue lock from C3. If Ron prefers, a restore instead moves the orders.db AUTOINCREMENT sequence past the highest queued id. The restore confirm names the queue, and the docstring says what is backed up. Test: a restore followed by a new order while the queue holds later ids (finding 88's restore part). `beer_orders.py` is not edited.
- Blocked on: C3 (the queue lock in `beer_orders.py`).
- Decisions: none.
- Overlaps: C3 and C4 (`beer_orders.py`; not edited here). #127 and #144 (`link_monitor_gui.py`).
- Size: small.

### C30. User registry: next_id checked on load, dropped entries reported

- Area: KITT LINK.
- Findings: `kitt-link.md` 23 (LAU-4).
- Files: `services/pi_services/kitt_users.py` (:482-487, :512-513, :604, :755-756), `tests/unit/test_kitt_users.py`.
- Change: load() sets next_id past the highest id in use when the field is missing or too low. Entries dropped by the filter at :482 are reported, not removed silently on the next save. Test: load() without next_id (finding 88's part).
- Blocked on: nothing.
- Decisions: none.
- Overlaps: B13 (`kitt_users.py` :216-221, other lines).
- Size: small.

### C31. routes.toml: malformed data is one problem line, not a crash

- Area: KITT LINK.
- Findings: `kitt-link.md` 24 (llp-6), 25 (llp-7).
- Files: `services/pi_services/link_routes.py` (:143-155), `services/pi_services/link_xref.py` (:320-322, :330, :570), `tests/unit/test_link_debug.py`, `tests/unit/test_link_xref.py`.
- Change: read_names returns a problem when routes is not an array of tables. KITT LINK and the Throttle window therefore start and report the problem. link_xref.build reports a `[[routes]]` id that is not a whole number as one problem and keeps the rest of the where-used index. Tests: a structurally malformed routes.toml (finding 85's part).
- Blocked on: nothing.
- Decisions: none.
- Overlaps: S51 and C24 (`link_routes.py`, other lines). C32, C33 and B14 (`link_xref.py`, other lines). #127 (`link_xref.py`). #170 S11 (routes.toml and `test_link_xref.py`, other lines).
- Size: small.

### C32. Sensors tab: safety facts stated as they are

- Area: KITT LINK.
- Findings: `kitt-link.md` 26 (llp-8), 40 (llp-4).
- Files: `services/pi_services/link_xref.py` (:550-559, :685-699, :755), `tests/unit/test_link_xref.py`.
- Change: a foul_ir or siding_ir entry with no placeholder key is shown as a placeholder, the engine's default (`occupancy.py:283`, :292), never as fitted and in use. The note on each turnout and IR sensor states the Throttle window's rule as the Throttle's. It also says that EX-RAIL in the flashed sketch throws and closes turnouts with no foul check, and links those sketch lines.
- Blocked on: nothing. The sketch lines the note links change with S11 (#170) and S14; the note links them as they are on main when this PR opens.
- Decisions: D-001, D-249.
- Overlaps: C31, C33 and B14 (`link_xref.py`, other lines). #127 (`link_xref.py`). #170 S11 (`test_link_xref.py`).
- Size: small.

### C33. Lap views follow the loco the lap runs

- Area: KITT LINK.
- Findings: `kitt-link.md` 30 (link-debug-inventory-2), 41 (llp-9), 42 (LLS-4).
- Files: `services/pi_services/link_debug.py` (:46-48, :225-241), `services/pi_services/link_monitor_gui.py` (:674-681), `services/pi_services/link_xref.py` (:710-711), `services/pi_services/link_schedule.py` (:46-47, :159-160, :242), `services/pi_services/link_stats.py` (:184-185), `tests/unit/test_link_debug.py` (:375-376), `tests/unit/test_link_schedule_stats.py`, `tests/unit/test_link_xref.py`.
- Change: MUTE reach uses the roster mute function of the loco the lap runs (`supervised_lap.py:155-157`), not `LAP_MUTE = {6313: 8}`. The lap's code view shows ROUTE 101 for 6313, and `</ RESERVE 1>` with `</ START <loco> 201>` for the others (`supervised_lap.py:141-150`). The Schedule tab and the statistics read the loco= field the lap log writes (`supervised_lap.py:896`), so 645, 3176 and 688 laps show as their own.
- Blocked on: nothing. Rebase after S16 if S16 changes how the lap names its loco.
- Decisions: D-297, D-301.
- Overlaps: S16 amendment (`link_debug.py` :10-11, :88-95; `link_monitor_gui.py` :3031-3038). C26 and C42 (`link_debug.py`, other lines). B14 removes the mute_command test (`test_link_debug.py` :372-380), which holds this PR's :375-376: this PR first. C31, C32 and B14 (`link_xref.py`). C35 (`link_stats.py` :342-350). S56 (`test_link_debug.py`, other lines). #170 S11 (`test_link_schedule_stats.py`, `test_link_xref.py`).
- Size: medium.

### C34. Roster: a duplicate DCC id is refused

- Area: KITT LINK.
- Findings: `kitt-link.md` 32 (LLS-7).
- Files: `services/pi_services/link_locos.py` (:553-572), `tests/unit/test_link_locos.py`.
- Change: load_roster reports a duplicate DCC id as a problem and returns no roster, as link_roster.load_writeups already refuses repeats. The supervised lap's "no lap without the roster" check then refuses, and a later entry never replaces the earlier entry's mute function. Test: duplicate roster ids (finding 86's part).
- Blocked on: nothing.
- Decisions: D-297.
- Overlaps: S48, S46 and C24 (`link_locos.py`, other lines). S16 (the allowlist kept apart from the roster, D-297).
- Size: small.

### C35. Statistics: the "Not in the peaks" count matches the totals

- Area: KITT LINK.
- Findings: `kitt-link.md` 33 (LLS-6).
- Files: `services/pi_services/link_stats.py` (:342-350), `tests/unit/test_link_consumption.py`.
- Change: the consumption "Not in the peaks" line skips correction records with no valid ts, as kitt_users.totals does (`kitt_users.py:808-815`), so the two figures agree. Test with a malformed adjustments line.
- Blocked on: nothing.
- Decisions: D-103.
- Overlaps: C33 (`link_stats.py` :184-185). B14 (`link_stats.py` :21, :123).
- Size: small.

### C36. Sensors tab and System page: no OK without a reading

- Area: KITT LINK.
- Findings: `kitt-link.md` 27 (LSS-13), 28 (LSS-14).
- Files: `services/pi_services/link_sensors.py` (:218-226, :248-251), `services/pi_services/link_system.py` (:366-369, :391-398), `tests/unit/test_link_system.py` (:211-216, :223-227).
- Change: a detector that `occupancy.toml` marks uncommissioned (B1) shows as UNCOMMISSIONED, never OK with value CLEAR from the unwired pull-up. The RFID reader row goes STALE under the same age rule as the Mega rows. The tests that assert the old behaviour change.
- Blocked on: after #166 (S8), which adds the commissioned flag to Diagram for this PR to reuse.
- Decisions: D-001.
- Overlaps: #166 S8 (same root, `layouts-exrail.md` finding 6). #167 S5 (`test_link_system.py` :82-83, other lines). #127 (one System tab, `link_monitor_gui.py`).
- Size: small.

### C37. Signal aspects: no GREEN through an unknown turnout

- Area: KITT LINK.
- Findings: `kitt-link.md` 66 (LSS-4), 52 (LSS-5).
- Files: `services/pi_services/link_signals.py` (:4-6, :15-19, :114-118, :150-160), `tests/unit/test_link_signals.py` (:3, :95-97).
- Change: a facing turnout of unknown or assumed position gives RED whichever leg it is entered from, as the planned lamp logic says (`family/T-cror-signals.md:15-17`, D-001). The docstring says the module is KITT LINK's advisory display with no IR input; IR belongs to the CROR design (D-245, Q-055). The docstring and the test drop the citation of `services/pi_services/block_signals/logic.py`, which is not on main. Tests: an assumed-closed turnout and a turnout loop (finding 87's link_signals cases), and the GREEN-at-trunk test changes to RED.
- Blocked on: after S46 (assumed turnouts then reach link_signals as unknown).
- Decisions: D-001, D-245, D-305, D-320.
- Overlaps: S46 (link_layout.signal_aspects). B14 (`link_signals.py` :68-69, Track.head). #129 (CROR signals design, docs only).
- Size: small.

### C38. Firmware check: the `<s>` banner and the replacement board

- Area: KITT LINK.
- Findings: `kitt-link.md` 29 (link-debug-inventory-5), 60 (link-debug-inventory-9), 89 (link-debug-inventory-13).
- Files: `services/pi_services/link_decode.py` (:169-170, :339-342), `services/pi_services/link_firmware.py` (:39-40, :229-233, :242-245), `tests/unit/test_link_firmware.py` (:59, :191-193), `tests/unit/test_link_decode.py`.
- Change: an `<iDCC-EX ...>` banner that answers an `<s>` seen on tx shortly before it is not a restart. The header keeps power and the route list. The expected CSB1 build is labelled as that of the board damaged on 2026-12-15 (D-206); a different build reads "not the checked build: check per H3" in place of "reflashed". The sketch-version test fails if the file is missing, not skips. New tests: the `<s>` case, and LATCH and UNLATCH decoded through link_decode (D-249). The expected build value changes when Q-047 is answered, in a later PR.
- Blocked on: nothing for this text and these tests. The expected build value waits for Q-047 (replacement CSB1 not chosen) and H3.
- Decisions: D-206, D-249.
- Overlaps: #109 and #139 (`link_decode.py`, `link_firmware.py`, `test_link_firmware.py`). #170 S11 (`test_link_firmware.py`, other lines).
- Size: small.

### C39. A lap started from KITT LINK writes an audit line

- Area: KITT LINK.
- Findings: `kitt-link.md` 67 (link-gui-2-11).
- Files: `services/pi_services/link_monitor_gui.py` (:3804-3845), `tests/unit/test_link_debug.py`.
- Change: start_lap writes a strict admin audit line (who, loco, port) before it spawns the lap, and refuses the start if the audit write fails, as `permission-modes.md:276` (A3, gap 10) says. The record uses the kitt_admin shape (Q-036 interim). Laps stay blocked by D-302 (and refused in the CLI by S19), so this adds a record only.
- Blocked on: nothing. A3 is marked decided 2026-12-12; its Mom-era basis (M-10) is unproven, but an audit line widens nothing.
- Decisions: D-302, D-244.
- Overlaps: C26 (`link_monitor_gui.py` :3797-3802, next: C26 first). S56 (pins start_lap). B13 (audit shape). #127 and #144 (`link_monitor_gui.py`).
- Size: small.

### C40. Orders tab: cancelling a released order needs admin

- Area: KITT LINK.
- Findings: `kitt-link.md` 48 (link-gui-1-2).
- Files: `services/pi_services/link_monitor_gui.py` (:1064-1075, :1176-1180), `tests/unit/test_link_admin.py`.
- Change: Cancel on an order released mid-order is admin only, re-checked after the confirm, with a strict audit line, as requeue does. This follows `docs/permission-modes.md` A6 and A7 (Q7, decided 2026-12-11). An AST test pins the check.
- Blocked on: nothing.
- Decisions: `docs/permission-modes.md` A6 and A7 (Q7, decided 2026-12-11). D-312 (which order counts as open for beer right of way) is context only; it does not decide who may cancel.
- Overlaps: C41, S49 and C49 (`test_link_admin.py`, other lines). C3 and C4 (`beer_orders.py`; not edited here). #127 and #144 (`link_monitor_gui.py`).
- Size: small.

### C41. Admin gate tests for the KITT LINK dialogs

- Area: KITT LINK.
- Findings: `kitt-link.md` 81 (link-gui-1-9, link-gui-2-9).
- Files: `tests/unit/test_link_admin.py` (:83-99).
- Change: AST checks that halt_ack_clicked (`link_monitor_gui.py:3649`), OrdersTab.requeue's second check and strict audit (:1085-1095), and add_user_dialog's allowed() (:1228) re-check admin after their dialogs. The eye_apply and preselection checks are written in S49, and the released-order cancel check in C40.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: S49, C40 and C49 (`test_link_admin.py`, other lines). #127 (`test_link_admin.py`).
- Size: small.

### C42. KITT LINK text: Test & routes named as a developer tab

- Area: KITT LINK.
- Findings: `kitt-link.md` 58 (LAU-8), 59 (link-debug-inventory-6).
- Files: `services/pi_services/kitt_admin.py` (:3-4), `services/pi_services/link_debug.py` (:1).
- Change: the kitt_admin and link_debug docstrings name Test & routes a developer tab (D-244). The extracted group also held `kitt-link.md` finding 36 (the `--tab` help at `link_monitor.py:1066-1071` and the Cirkitt tab gate); finding 36 is now in C49 with the Cirkitt fix, which edits the same lines, so this PR is docstrings only.
- Blocked on: nothing. If C2 has not opened yet, Ron may fold these lines into C2 (same concern, mode names).
- Decisions: D-244.
- Overlaps: C2 (mode names in the route help text, other files). C49 (finding 36). S52, S53, S57 and B14 (`kitt_admin.py`, other lines). C26, C33 and B14 (`link_debug.py`, other lines).
- Size: small.

### C43. Inventory: the pullup fact parsed strictly

- Area: KITT LINK (inventory).
- Findings: `kitt-link.md` 79 (link-debug-inventory-12).
- Files: `services/pi_services/kitt_inventory.py` (:98, :225), `tests/unit/test_kitt_inventory.py`.
- Change: the per-pin pullup fact is parsed like shared (:221-223): a non-boolean such as the string "false" is a problem, not True. It stays a recorded fact, because S7 makes the detector inputs fail-safe and their pull-up matters. Nothing is removed, so D-209 does not apply.
- Blocked on: after S6 (#168, same file). Opens when the inventory area is under 5 open PRs (D-236; #108, #114, #133, #168 and #169 are open).
- Decisions: D-236.
- Overlaps: #168 S6 (`kitt_inventory.py` :56, :202-204). C10 (:530-533). #133 and #108 (`test_kitt_inventory.py`).
- Size: small.

### C44. usbmon: watch only the CSB1, and one CUT line per break

- Area: KITT LINK (with two `prog_reader.py` lines).
- Findings: `kitt-link.md` 31 (link-debug-inventory-10), 34 (link-debug-inventory-11). Neither finding was placed by the extracted groups; this group is added for them.
- Files: `services/pi_services/link_usbmon.py` (:51-54, :76-81, :111-127), `services/pi_services/prog_reader.py` (:127-145, :255), `tests/unit/test_link_usbmon.py` (new tests), `tests/unit/test_prog_reader.py` (new test).
- Change: find_device takes the CSB1 port and returns the USB device behind it (from the tty's sysfs path), or none when it cannot tell, in place of the first 1a86:7523 device in sysfs order. A clone Mega or a USB-to-serial adapter (D-266, D-267) is then never captured and shown as CSB1 traffic. prog_reader passes its `--port` to UsbmonCapture at :255, so rx lines from another adapter never set a PROG read due in watch() (:127-145) (finding 31). The Framer keeps each broken-off start as its own CUT line, as its docstring says, so two breaks before a closing `>` give two CUT lines (finding 34, display only). Tests: two CH340 devices with the CSB1 second, no device behind the port, and two broken-off starts.
- Blocked on: nothing (latent: the Mega is a genuine 2341:0042).
- Decisions: D-266, D-267.
- Overlaps: C16 and B7 (`prog_reader.py` :13-16, :48, :51-53, :177-186) and S50 (:57-72): other lines; C16 and S50 also add tests to `test_prog_reader.py`. C25 (`test_link_usbmon.py` :155-191, other lines).
- Size: small.

### C45. Cirkitt ERC: a pull-up must return to a supply

- Area: Cirkitt.
- Findings: `cirkitt.md` 5, 37.
- Files: `services/pi_services/cirkitt_erc.py` (:9, :85-94), `tests/unit/test_cirkitt_erc.py` (:152-157).
- Change: the open-collector rule counts a resistor as a pull-up only when its other pin is on a net that a supply or power_out pin drives. A resistor with a free end is reported as "no pull-up", so a BD20 LOGIC input with no real pull-up no longer passes. A resistor returned to GND is reported as a pull-down. A place's pullups entry (INPUT_PULLUP) still counts. The docstring at :9 matches. The test at :152-157 changes from OK to the new finding. The other gaps in finding 37 are tested with their own fixes: the AC wire in S59, the Pi header wire in S60, the duplicate link pair in C47.
- Blocked on: S60 (same file; merge main in).
- Decisions: D-001 (detector output feeds occupancy).
- Overlaps: #96 edits _joined (:107-121) and `test_cirkitt_erc.py` :192-197, and puts the BD20 LOGIC on mega D24 with a pullups entry, which still counts. #89 adds resistor ohms, which a later rule can use for the value. C47 edits :125-128 and :137.
- Size: small.

### C46. Cirkitt: chained bridges make one net and one reachable path

- Area: Cirkitt.
- Findings: `cirkitt.md` 6, 7.
- Files: `services/pi_services/cirkitt_model.py` (:20, :349-355), `services/pi_services/cirkitt_inventory.py` (:66-74), `tests/unit/test_cirkitt_erc.py` (new test), `tests/unit/test_cirkitt_inventory.py` (new test).
- Change: build_nets joins every bridge pin into one set (union over all bridges, not only those touching a wired pin), so the Mega grounds and the PCA9685 GND and V+ chains are one net for the ERC and the build netlist. The inventory reachability graph joins bridges the same way, so an item pin reached through a multi-pin bridged part reads OK. The docstring at :20 matches. Tests use a three-pin chained bridge for both. The bug is latent on main and becomes live when #96 places the Mega.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: C47 edits `cirkitt_model.py` :238-242 and :297-299. C48 edits `cirkitt_inventory.py` on other lines and follows this PR. #89 and #96 edit `cirkitt_model.py` in parse_part and parse_wiring, not build_nets.
- Size: small.

### C47. Cirkitt: a wire's link names the link, not only the device pair

- Area: Cirkitt.
- Findings: `cirkitt.md` 8.
- Files: `services/pi_services/cirkitt_model.py` (:238-242, :297-299), `services/pi_services/cirkitt_wirechecks.py` (:48-51), `services/pi_services/cirkitt_erc.py` (:125-128, :137), `docs/cirkitt-designer.md` (the wire link field in section 4.3), `tests/unit/test_cirkitt_wirechecks.py`, `tests/unit/test_cirkitt_erc.py`.
- Change: a wire's link can give the link kind (for example "mega -> rfid (logic)"). When `kitt-system.toml` has more than one link between the same devices, a link reference without the kind is a ModelError. A logic wire is then never checked against the power link's current, voltage and bundle, and check_links counts only the link the wire names. Tests use a duplicate pair. `kitt-system.toml` is not changed; the pi -> mega power link may go under D-242 (D7), but mega -> rfid still has two links.
- Blocked on: nothing. After S58 and S59 (`cirkitt_wirechecks.py`) and C45 (`cirkitt_erc.py`): different lines; merge main in.
- Decisions: D-242.
- Overlaps: #96 edits `cirkitt_erc.py` _joined (:107-121), next to :125-128. #98's wiring files may tag these pairs. #167 (S5) and D7 change links in `kitt-system.toml`. C46 edits `cirkitt_model.py` :349-355. D15 edits the designer doc in other sections.
- Size: small.

### C48. Cirkitt inventory cross-checks: retired items, unreadable inventory, missing detector items

- Area: Cirkitt.
- Findings: `cirkitt.md` 10, 12, 16, 33.
- Files: `services/pi_services/cirkitt_inventory.py` (:55, :91, :142, :159-168, :181-182), `services/pi_services/cirkitt_gui.py` (:67-68, :100-103, :543-545, :553, :686-692), `services/pi_services/cirkitt_scene.py` (:203-205), `tests/unit/test_cirkitt_inventory.py` (:110-112, :132-136), `tests/unit/test_cirkitt_scene.py` (simulate_rows).
- Change: stage lookups, check_items and _detector_item use inv.active(). A retired item (csb1, D-206) shows as retired with its reason in the badge and in place_details, never as confirmed, and the Devices header count matches its breakdown. An unreadable `inventory.toml` gives a CANNOT CHECK row and a status line in Simulate, as designer :64-66 asks, so the commissioned-but-not-confirmed ERROR is never dropped in silence. A detector that `occupancy.toml` marks commissioned but that has no inventory item is ERROR, like one below confirmed (the module's rule at :12-13). Tests: :136 expects retired, :110-112 expects ERROR, and simulate_rows is tested with an unreadable inventory. The chained-bridge test that finding 33 asks for is in C46.
- Blocked on: nothing. After C46 (`cirkitt_inventory.py`, different lines).
- Decisions: D-001 (a commissioned detector is trusted to say CLEAR), D-206.
- Overlaps: #93 edits `cirkitt_gui.py` around :41-48 and :529-563. C49 edits `cirkitt_gui.py` :13-15 and :46-49. B16 edits `cirkitt_inventory.py:101`, `cirkitt_scene.py:209` and `cirkitt_gui.py` :427-428 and :729-730. #166 (S8) applies the same commissioned rule in `link_layout.py`; no shared file. `batch-review-2026-12-19.md:144` lists finding 16 as a follow-up.
- Size: medium.

### C49. Cirkitt tab under developer mode (D-217), with the --tab help, its text and tests (merged)

- Area: Cirkitt and KITT LINK. Merged: `kitt-link.md` finding 36 changes the same gate and the same lines (`link_monitor.py:1066-1071`, `link_admin.py`, `link_monitor_gui.py`, `test_link_admin.py:48-50`, `docs/link-monitor.md`), and `cirkitt.md` says the text, test and gate code must change in one PR. Finding 36 has no second PR in the KITT LINK groups (C42 is docstrings only).
- Findings: `cirkitt.md` 17; `kitt-link.md` 36 (lmc-13, link-gui-1-3, link-gui-2-3, LAU-5).
- Files: `services/pi_services/cirkitt_gui.py` (:13-15, :46-49), `services/pi_services/cirkitt_editor_gui.py` (:9-10), `tests/unit/test_cirkitt_gui_start.py` (:2, :69, :84), `services/pi_services/link_admin.py` (:40-44, :62-68, :114-115), `services/pi_services/link_monitor_gui.py` (:1363-1365, :3558-3563, :3598), `services/pi_services/link_monitor.py` (:1066-1071), `tests/unit/test_link_admin.py` (:48-50), `docs/link-monitor.md` (:22-24, :56, :596-599).
- Change: the Cirkitt tab is shown only in developer mode (AdminSession.is_developer()), replacing the `--cirkitt-preview` gate (D-217). The `--cirkitt-preview` option itself stays and no longer opens the tab outside developer mode; deleting the option is a removal under D-209 and waits for that vote (with B16 or its own PR). The on-screen header and both docstrings say developer mode (`kitt_admin.py:155`) and drop `kitt_modes.py`, which does not exist. The tests pin the developer-mode gate. The `--tab` help calls test a developer tab (`link_admin.py:39-44`).
- Blocked on: nothing (D-217 decided).
- Decisions: D-217, D-229, D-244.
- Overlaps: this is contributor backlog 7, and backlog 2 covers the `cirkitt_gui.py:14-15` docstring (flowylinds); `link_admin.py` and `link_monitor_gui.py` are shared files under the scope (section 4). #93 edits `cirkitt_gui.py` :41-48, `link_monitor_gui.py`, `test_cirkitt_gui_start.py` :85 and later, and `docs/link-monitor.md`. #90 to #94 edit the `docs/link-monitor.md` Cirkitt row. #98 edits `test_cirkitt_gui_start.py`. The #94 rework (W-cirkitt-stack-a) uses the same session check. #127 and #144 edit `link_admin.py`, `link_monitor_gui.py`, `link_monitor.py` and `link-monitor.md`. KITT LINK PRs on other lines of the same files: S49 (`link_monitor_gui.py` :1270-1358, next to :1363-1365), B14 (`link_admin.py` :333-357, :533-535), C40 and C41 (`test_link_admin.py`), S50, S54 and C28 (`link_monitor.py`), D13 (`link-monitor.md` :29-31, next to :22-24). C48 edits `cirkitt_gui.py` on other lines. C55 follows in `test_cirkitt_gui_start.py`.
- Size: small.

### C50. Cirkitt draft editor: the changed-repository warning survives saves, and drafts read as UTF-8

- Area: Cirkitt.
- Findings: `cirkitt.md` 9, 14, 34.
- Files: `services/pi_services/cirkitt_edit.py` (:217-231, :325, :342, :362, :369-376, :379), `tests/unit/test_cirkitt_edit.py` (:86-88, :94-109, new tests).
- Change: save() keeps the base digest from when the draft was started, not the current repository text. The warning that the repository file changed then repeats on every resume until the draft is discarded, and the GUI shows it before an export, which would otherwise revert the other change without notice. This matches the docstring at :9-11. Draft and meta files are read with encoding="utf-8", as they are written. Tests: two save and resume cycles with a changed repository file; a non-ASCII round trip; successful update_place, remove_place and remove_wire; redo cleared by a new change; resume with an unreadable saved .toml; resume with a draft that no longer reads.
- Blocked on: nothing. After S60 (same file; export_patch at :235-240).
- Decisions: D-293 (atomic writes, PR 95).
- Overlaps: #89 and #96 edit PLACE_FIELDS (:40) and `test_cirkitt_edit.py` (:46-69, :113-117, :182-191). B16 edits :77-79 and test lines :55, :63 and :69. C51 adds parser tests at :229 and later.
- Size: small.

### C51. Cirkitt editor: length and current entries refuse what they cannot read

- Area: Cirkitt.
- Findings: `cirkitt.md` 11.
- Files: `services/pi_services/cirkitt_editor_gui.py` (:34-72), `tests/unit/test_cirkitt_edit.py` (parser tests from :229).
- Change: parse_length either reads a compound length as a sum (6' 2", 6 ft 2 in, 1.8 m 20 cm) or refuses it; it never shortens it, which made the drop checks optimistic. The inch mark is split like the foot mark (:36), so 30" reads. parse_current refuses extra words. Tests cover each case.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: #89 adds parse_number between parse_length and parse_current (around :55-58) and edits _edit. C49 edits the docstring at :9-10. C50 edits `test_cirkitt_edit.py` on other lines.
- Size: small.

### C52. Cirkitt solver: transient() checks its start argument

- Area: Cirkitt.
- Findings: `cirkitt.md` 15.
- Files: `services/pi_services/cirkitt_mna.py` (:303-332), `tests/unit/test_cirkitt_mna.py`.
- Change: transient() refuses a start other than the accepted values (ValueError), as it already does for method, and every accepted start keeps the t=0 point in the trace. A test covers start validation.
- Blocked on: nothing.
- Decisions: none.
- Overlaps: #89 (`cirkitt_circuit.py`) and #91 (`cirkitt_scope.py`) call transient(); check the start values they pass. Finding 30 is covered by #89 and #91 (see Coverage).
- Size: small.

### C53. Cirkitt load checks: the report names its assumptions

- Area: Cirkitt.
- Findings: `cirkitt.md` 26.
- Files: `services/pi_services/cirkitt_checks.py` (:13-16, :124-126, :136-149, and the short-check text at :274 after S58), `tests/unit/test_cirkitt_checks.py`.
- Change: the docstring lists every assumption, not only the LED Vf range. A kind=power pass-through device with no draw_a (the e-stop, `kitt-system.toml:73-85`) gives a named assumption or a CANNOT CHECK row instead of counting as 0 A without notice. The DCC short and drop rows say that the upstream supply_v is taken as the peak track voltage. Tests assert both texts.
- Blocked on: S58 (check_short text) and #120 (header docstring :8-16); merge main in.
- Decisions: none.
- Overlaps: S61 edits the docstring at :18-19 and the thresholds at :44-50, next to :13-16.
- Size: small.

### C54. Cirkitt tests: load-check and drawing gaps

- Area: Cirkitt.
- Findings: `cirkitt.md` 35, 36.
- Files: `tests/unit/test_cirkitt_checks.py` (:120-256), `tests/unit/test_cirkitt_scene.py` (:29-32, new tests).
- Change: new tests: check_supply WARN and FAIL (`cirkitt_checks.py:379-381`); check_trip_vs_supply OK and CANNOT (:391-398, :404-405); the DCC drop WARN band (:242); check_led led_if_a FAIL (:337-339) and resistor_w WARN (:341-343); the content of the CANNOT grouping (:441-456). Drawing: two wiring-only items on one device do not overlap, and the pin side is chosen correctly (`cirkitt_scene.py:137-152`). The spare-column test is written only if the code still has the spare column after #96, which removes it. The short and drop assertions on the chained feeder are in S58.
- Blocked on: S58 (same test file); #96 merged or closed (it rewrites the layout of wiring-only items).
- Decisions: none.
- Overlaps: #89 to #94 and #120 edit `test_cirkitt_checks.py`. #96 edits `test_cirkitt_scene.py` :68-79.
- Size: small.

### C55. Cirkitt GTK tests run in CI

- Area: Cirkitt.
- Findings: `cirkitt.md` 38.
- Files: `.github/workflows/ci.yml` (:15-20), `tests/unit/test_cirkitt_gui_start.py` (:51-62, :72-85).
- Change: CI installs PyGObject, GTK 3 and pycairo and runs the GTK tests under a virtual display, so the start and render tests for this area are no longer skipped. The start test checks that the saved draft was resumed (the editor's status text), not only the exit code and the absence of a traceback. New tests cover the tab's error text, the export re-check (`cirkitt_gui.py:649-652`) and the editor handlers that run headless. The simulate_rows test with an unreadable inventory is in C48.
- Blocked on: C49 (same test lines :69 and :84).
- Decisions: none.
- Overlaps: `ci.yml` is repo-wide and adds CI time to every PR; batch 1's C7 adds tests but does not edit `ci.yml`. #93 and #98 edit `test_cirkitt_gui_start.py`.
- Size: medium.

### D9. Dispatch design docs bundle

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 53 (dispatch-11), 54 (dispatch-12), 55 (dispatch-13), 56 (dispatch-14), 64 (TO-1).
- Files: `docs/dispatch-design.md` (:3, :14, :22, :36, :160, :165-167, :182, :193-196, :232, :313), `services/pi_services/train_orchestrator.py` (:6, :8, :78-90, comments only).
- Change: `serve --live` exists and is refused only by the missing store (53); `<R>` is allowed by `dccex_serial.py:39` and never formatted by the dispatcher (54); stale facts and line numbers corrected at the PR's head (97 tests, sketch lines after #170, myConfig.h, README, `train_orchestrator.py:135`) (55); require-ON is stated as a fail-closed choice of the review fixes with no owner row (56). train_orchestrator's header says it only logs and :88 is a log argument (64).
- Blocked on: nothing; after S26, S27, S28 and C12 (other lines of the same file).
- Decisions: none.
- Overlaps: #170 moves the sketch lines cited.
- Size: medium.

### D10. Lap test docs bundle

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 48 (laps-6), 49 (laps-7), 50 (laps-8), 51 (laps-9), 52 (laps-10).
- Files: `docs/lap-test.md` (:3-5, :9, :31, :33-34, :47-49, :67-68, :124-126, :137-139, :221, :262-300, :345-346, :414-416).
- Change: the lap is always live and a live lap ran; D-215 and D-302 are stated; the flashed-build sections describe the CSB1 lost in the 2026-12-15 fault (D-206, Q-047) (48). The lap sends throttle and function commands (49). Only a bare sequence 201 start with no loco is barred; `</ START <cab> 201>` is the lap's form (50). The button needs developer mode (D-244) (51). Test counts and the log fields loco=, checklist=, mute= (52). Also the `--layout full` lines (S20) and the roster-only item (S24).
- Blocked on: after #175 (S18, same flashed-build lines) and S16 (:141-144). S16 no longer waits on S13 (different lines of `supervised_lap.py`; D-302 defers S13).
- Decisions: D-215, D-302, D-206, D-244.
- Overlaps: S45 edits :90-91.
- Size: medium.

### D11. Supervised drive docs bundle

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 44 (SD-3), 60 (SD-6), 71 (SD-9).
- Files: `docs/supervised-drive.md` (:48-60, :83-84, :230-235, :266-277 except :274), `services/pi_services/supervised_drive.py` (:21-23, docstring only).
- Change: live commands and the bench and oval steps state the D-215 ban, the per-power-on yes and that D-323 keeps the drive off the oval; "645 is on the track now" gives way to D-206 (44). The mute answer is saved only when the control listener opened (60). The docstring's "at the layout" refusal names what it detects and says remote desktops are caught only by checklist item 5 (71). The checklist list follows S24.
- Blocked on: nothing; after S24.
- Decisions: D-215, D-206, D-323.
- Overlaps: S42 (:26-28), S44 (:212-221, :274) and S62 (:86-92, :257-258) rebase on this.
- Size: small.

### D12. Throttle and permission-modes docs bundle (merged)

- Area: motion and dispatch, and KITT LINK. Merged: the KITT LINK permission-modes bundle and the motion Throttle and permission-modes bundle both edit `docs/permission-modes.md`, so they are one bundle and the file has one docs PR.
- Findings: `motion-dispatch.md` 63 (ROW-7), 65 (throttle-12), 66 (throttle-14), 67 (throttle-15); `kitt-link.md` 61 (link-gui-1-5, link-gui-2-4), 62 (LAU-9, LAU-10, LAU-11, LAU-12).
- Files: `docs/permission-modes.md` (:76-79, :116-123, :154-166, :176, :183, :186-187, :190, :200-203, :209-220, :227-228, :281, :323, :362-363, :477, :492-494, :512-517), `docs/throttle-design.md` (:79-80, :165, :288-289), `services/pi_services/throttle_auth.py` (:121-149, docstring only).
- Change: from the motion note: table rows S12, S15 and S16 cite the ranges that hold the checks, and row S16 says the IR check covers routed turnouts (63). Gaps 1 and 12 are marked closed, table row S19 stops saying unrecognised commands go to CONFIRM, gap citations are updated, and gaps 4 and 5 are closed (67). The 3-try lock is per Throttle window (65). "Stop before a red" is marked not built (66). From the KITT LINK note: rows P21 and A8 describe the built by-eye dialog and the D-321 gate. The table's `link_monitor_gui.py` references point to main (requeue :1077-1102, cancel :1064-1075, halt_ack_clicked :3646-3661, MUTE :1587 and :3896-3939). The supervised drive is described as on main with limits for 6313 and 645 (M-01). The pointer to a "section 8" is removed. Ron assigns versions (`CLAUDE.md:139-141`). Step 4's to-build list matches what is built. The doc states that the dev <reason> is not recorded today (`kitt_admin.py:652`, :231). Row ids here (S12, S16, S19, A8, P21) are the table's own, not PR ids.
- Blocked on: nothing; after S49 (rows A8 and P21 describe its gate), C2 (:223-224), S15 (:226 and its `throttle-design.md` lines), and S29, S32 and S36, so the table describes main at its head. No owner question.
- Decisions: D-296, D-321, D-244.
- Overlaps: S57 (N14; this bundle edits the build-plan status lines and S57 does not touch the file).
- Size: medium.

### D13. KITT LINK guide and code comments bundle

- Area: KITT LINK.
- Findings: `kitt-link.md` 43 (lmc-8), 45 (lmc-9, link-gui-1-4), 46 (lmc-10), 47 (lmc-11, lmc-12), 49 (link-gui-1-8), 50 (llp-10), 63 (LAU-15).
- Files: `docs/link-monitor.md` (:29-31, :757-761, :814, :1123-1124, :1160-1161), `services/pi_services/link_monitor_gui.py` (comments only: :3-4, :63-67, :234-236, :1684-1691, :1702, :1755, :1777-1781, :1966-1984 except :1971-1973), `services/pi_services/link_plan.py` (docstring :8-12, :19-20), `services/pi_services/kitt_mute.py` (comments only: :1-2, :8-11, :16-19, :99, :147-165).
- Change: the guide drops the computed signal lamps (none are drawn). It lists a third control that reaches another program: double-clicking a loco starts the Throttle window and, in admin mode, passes the proof token. It lists the extra keys in the terminal and the GUI, the drive guardian and rfid mega_feed holder exemptions, and that `--data-dir` leaves the JSONL log at `services/data/link_monitor.jsonl`. The GUI comments describe the loco panel as always shown and the two-line key in a popover. The link_plan docstring gives the colours the code draws. The kitt_mute docstring names the supervised drive as a listener, says privacy comes from the 0600 chmod, notes that on the /tmp fallback another account can deny MUTE, and calls MUTE a sound-only request (D-318).
- Blocked on: nothing.
- Decisions: D-318.
- Overlaps: #127, #144, #139 and #109 (`docs/link-monitor.md`, `link_monitor_gui.py`). C8 (`link-monitor.md` :1014) and B7 (:1005). S54, S55, C25, C28 and C49 own other lines of `link-monitor.md`, which this bundle leaves alone. B14 removes :1971-1973 (the unreachable branch), which this bundle does not edit.
- Size: medium.

### D14. Block lights and alarms docs bundle

- Area: KITT LINK.
- Findings: `kitt-link.md` 53 (LSS-6), 54 (LSS-7), 55 (LSS-8), 56 (LSS-11), 57 (LSS-12).
- Files: `docs/block-lights.md` (:3-5, :100-103, :121-124, :132-134, :185-187, :245), `services/pi_services/block_lights.py` (comments only: :31-32, :235-242), `docs/kitt-link-alarms.md` (:3, :40-41), `services/pi_services/link_lights.py` (:169).
- Change: the doc and the docstring say nothing on main calls LightsSource.next_command; the hook is in unmerged PR #139. The hut-0 map with PCA9685 0x46 and OE on D4 is approved only as part of #139's head, while D-262 confirmed U-03's five allocations only. Lights 2 to 5 next to a turnout move onto that turnout's controller (NODE-TC), with light 2 and light 5 reworded (D-320, D-305). The watchdog question is answered by D-216. The alarms doc's status reflects #138 merged (D-271) and equipment tags on main (D-251); its section 7 questions stay deferred to the build PR. The link_lights placeholder names #139 (Mega side) and #118 (fixture), not merged #117.
- Blocked on: Ron's decision on #139 and #133 under D-320 (whether the hut-0 0x46 plan stays). If #139 merges first, finding 53's text changes. No owner question.
- Decisions: D-216, D-251, D-262, D-271, D-305, D-320.
- Overlaps: #139 and #133 (`block-lights.md`, `block_lights.py`). #118 (fixture).
- Size: small.

### D15. Cirkitt docs bundle

- Area: Cirkitt.
- Findings: `cirkitt.md` 19, 20, 21, 22, 23, 24, 25.
- Files: `docs/cirkitt-designer.md` (:3, :60, :176, :289-292, :508-513, :543, :582, :612-616, :704-705, :711-712, :750, :773, :790, :808-811), `docs/cirkitt/CIRKITT_SCOPE.md` (:3-5, :35, :58, :63-71), `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` (:3, :9-13, :45, :63-71, :75).
- Change: designer doc: (19) the Level 2 solver runs in the GUI process (a thread or idle-time chunks), not in a multiprocessing worker, as the accepted scope and the launch safety tests require, and the ngspice line says it would be a new process start that needs the owner's yes. (20) Test results go to a draft exported as a patch, never written into `inventory.toml` or `occupancy.toml`. (21) Ron decides versions, tags and icons (`CLAUDE.md:98-99`, :139-141; C-001, D-006); Mom's rules no longer apply. (22) The status line, the schedule, adding wires by dialog, the PNG drawing, pycairo being optional and the missing PDF wire list are described as built; the tab gate text matches main. (23) The lamp-pin gap is removed (`kitt-system.toml:529` has 33/32/31, and mega_io is on main). Scope: (25) accepted under D-229; the turnout controller line follows D-204 and D-330 (NODE-TC, hut 0 Mega on the test oval first, the D-329 fail-safe gate), with D-330 cited as Ron's reading to confirm while it is unconfirmed; the IR foul check cite is `CLAUDE.md:35-41`; the developer-mode contract matches the gate as built; (21) Mom removed at :35. Status file: (24) Q1 to Q9 answered (`questions.md:104-112`), D-217 instead of "keep the flag", the .tmp fix merged (D-293), the branch with no PR removed, and the Mom lines at :64 and :70 removed.
- Blocked on: nothing. Better after C49, so that :790 and the scope's developer-mode contract describe the gate on main.
- Decisions: D-229, D-217, D-293, D-204, D-329, D-330, D-006.
- Overlaps: #92 edits designer :674-682 and :701-711, which covers finding 19's lines. #97 inserts at :455. #120 inserts at :532. The #94 rework (W-cirkitt-stack-a) edits section 5.4 (:593-625), which covers finding 20's :612-616; whichever lands second merges main in. Contributor backlog 2 (designer :3, :289-292, :767) does part of this. The status file is the contributor's own resume file; tell flowylinds. S60 edits :540-541, C47 edits section 4.3, and S61 edits :505-506 and :859-861. The scope was accepted by the owner (D-229); its substance does not change, and the owner approves at the head as usual.
- Size: medium.

## Blocked on an owner question or the D-209 vote

### B7. prog_reader port hold time against CLAUDE.md

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 68 (lamp-prog-temp-3).
- Files: `services/pi_services/prog_reader.py` (:13-14, :48, :177-186), `docs/link-monitor.md` (:1005), `CLAUDE.md` (:68), in a `CLAUDE.md`-only PR if the wording changes.
- Change: either READ_TIMEOUT_S and the deadline loop are cut so a read holds the port about a second, as `CLAUDE.md:68` says (a bench read after D-215 must show a read fits), or `CLAUDE.md:68` says "up to 10 s" in a `CLAUDE.md`-only PR the owner approves at its head. The docstring and `link-monitor.md:1005` follow; the safe-start row is S25's.
- Blocked on: an owner question Ron raises (Q-098 to Q-101, ids assigned when raised): the choice between the `CLAUDE.md` wording and a shorter timeout; `CLAUDE.md` is the owner's text (D-002). A wording PR opens after #174 (S2) and S41; #161 merged (D-335).
- Decisions: D-002, D-215.
- Overlaps: C16 edits :15-16 and :51-53: C16 first. S50 (:57-72) and C44 (:127-145, :255) edit other lines. D13 edits other `link-monitor.md` lines.
- Size: small.

### B8. Dispatcher and map: unused T7 and target()

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 73 (dispatch-9), 74 (dispatch-10).
- Files: `services/pi_services/dispatcher.py` (:244-245, :261-262, :444-447), `services/pi_services/dispatch_map.py` (:95-100), `tests/unit/test_dispatch.py` (:458-459).
- Change: T7 (block_claimed), which T4 always pre-empts, and its snapshot-only test are removed; DispatchMap.target() is removed.
- Blocked on: the D-209 core-user vote (3 of 4); after S26 and S27 (same function).
- Decisions: D-209.
- Overlaps: C13 edits other `dispatch_map.py` lines.
- Size: small.

### B9. Drive and lap: unused names

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 76 (SD-7), 77 (laps-16).
- Files: `services/pi_services/supervised_drive.py` (:131, :154, :747), `services/pi_services/supervised_lap.py` (:165-167; :478-494 if the vote covers the full-layout branch), `services/pi_services/lap_scheduler.py` (:789-790, the same condition), `tests/unit/test_supervised_lap.py` (the supervised_commands test), `tests/unit/test_lap_scheduler.py`.
- Change: the module logger log, NOTCH, _Pending.new, and supervised_commands() with its test are removed. If the vote covers it, the supervised lap's `--layout full` option (`lap_scheduler.py:789-790`) and preflight's full-layout branch (`supervised_lap.py:478-494`), which S20 refuses and leaves in place (D-316 allows "removed or refused"), are removed too, with their tests.
- Blocked on: the D-209 core-user vote; after S20 and S43 for the full-layout part.
- Decisions: D-209, D-316, D-313.
- Overlaps: S20 (`lap_scheduler.py` :789-790 refusal) and S43 (`supervised_lap.py` :4-5, run log) edit next to the full-layout lines.
- Size: small.

### B10. Occupancy: unused route sets and helpers

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 75 (occ-10).
- Files: `services/pi_services/occupancy.py` (:404-405, :410-438, :464, :488, :491, :845-856, :1298-1335), `tests/unit/test_occupancy.py`.
- Change: the vote decides each item: route sets (the off-route halt that cannot fire goes, or is wired to a caller), siding_rule and its config fields, Topo.neighbours, anchor_how and facing_how. refuse_automatic stays: D-321 names it and S49 fixes it.
- Blocked on: the D-209 core-user vote.
- Decisions: D-209, D-321.
- Overlaps: C19 (siding_rule :1322-1335) and S38 (:826-830) are near, and S49 ends at :1293, next to :1298; if siding_rule goes, C19 drops its finding 34 part.
- Size: medium.

### B11. Right of way and Throttle: unused names and paths

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 78 (ROW-6), 79 (throttle-16).
- Files: `services/pi_services/right_of_way.py` (:334), `services/pi_services/throttle_gui.py` (:723, :757, :964), `services/pi_services/throttle_modes.py` (:53, :481-501 automatic path, :523-527), `docs/throttle-design.md` (:60-61).
- Change: HEAD_ON, FOLLOW, UNKNOWN_DIRECTION, the always-empty BlockInfo.turnouts lookup, the second link_signals import, the always-true block_protection test, REPO, and refuse_automation with the automatic=True path are removed; `throttle-design.md:60-61` names occupancy.refuse_automatic (D-321) as the check for anything automatic.
- Blocked on: the D-209 core-user vote; after S15, S29 to S36, S48, C17 and C21 (same lines).
- Decisions: D-209, D-321.
- Overlaps: S15 edits refuse_speed :484-486 and :499, and S48 edits :495-496 of the same function.
- Size: small.

### B12. sensor_gateway scaffold removal

- Area: motion and dispatch.
- Findings: `motion-dispatch.md` 80 (lamp-prog-temp-9).
- Files: `services/pi_services/sensor_gateway.py`.
- Change: the unused scaffold (no importer, no tests, only logs topic strings) is deleted. If the vote keeps it, its docstring and run command stay with D1 (F037, `deploy.md` 6).
- Blocked on: the D-209 core-user vote.
- Decisions: D-209.
- Overlaps: D1 (deploy docs) cites its run command.
- Size: small.

### B13. Audit lines: one record shape

- Area: KITT LINK.
- Findings: `kitt-link.md` 69 (LAU-16).
- Files: `services/pi_services/kitt_users.py` (:216-221), `services/pi_services/link_locos.py` (:386), `services/pi_services/link_admin.py` (:476-500), `services/pi_services/kitt_admin.py` (:329-330), `tests/unit/test_kitt_admin.py`, `tests/unit/test_link_admin.py`.
- Change: new audit lines from kitt_users and link_locos use the shape Ron confirms for Q-036, the kitt_admin shape {ts, user, event} plus fields under the interim answer. audit_lines keeps reading the three old shapes already in `admin_audit.jsonl`.
- Blocked on: Ron's Phase 2 confirmation of Q-036's interim answer.
- Decisions: none.
- Overlaps: C30 (`kitt_users.py`, other lines). S48, C24 and C34 (`link_locos.py`, other lines). S53 (`kitt_admin.py` :315-319, next). C39 (writes a new line in this shape).
- Size: small.

### B14. KITT LINK: remove dead code

- Area: KITT LINK.
- Findings: `kitt-link.md` 71 (link-gui-1-6, link-gui-1-7), 72 (llp-12), 73 (llp-13), 74 (LLS-5), 75 (LLS-8), 76 (LSS-15), 77 (LAU-13), 78 (link-debug-inventory-8).
- Files: `services/pi_services/link_monitor_gui.py` (:141, :1971-1973), `services/pi_services/link_plan.py` (:33, :75), `services/pi_services/link_xref.py` (:71, :742-747), `services/pi_services/link_stats.py` (:21, :123), `services/pi_services/link_locos.py` (:64, :806), `services/pi_services/link_signals.py` (:68-69), `services/pi_services/link_admin.py` (:333-357, :533-535), `services/pi_services/kitt_admin.py` (:122, :223, :237), `services/pi_services/link_tap.py` (:69-76, :89, :105), `services/pi_services/link_debug.py` (:244-245), `tests/unit/test_link_admin.py`, `tests/unit/test_link_xref.py` (:204-206), `tests/unit/test_link_monitor.py` (:80), `tests/unit/test_link_debug.py` (:372-380).
- Change: removes STOP_RED and the unreachable "Throttle window is not built yet" branch, the unused sig import and _loco_icon's side parameter, GROUP_TITLES and the test-only code_line_for, load_stats's unused sketch parameter, TYPE_LABELS and LEFT (facing() stays), Track.head, link_admin.place_order (a second order path that skips the fridge rules and the queue) and type_choices, AdminSession.since, NullTap/NULL_TAP and LinkTap.dropped, and link_debug.mute_command, with the tests that only exercise them. The comment-only parts (`link_tap.py:70` calling NullTap the default, `link_stats.py:21` naming the sketch) can land first without the vote if Ron splits them out.
- Blocked on: the D-209 core-user vote (3 of 4) for the removals.
- Decisions: D-209.
- Overlaps: touches files that most KITT LINK PRs also edit, on other lines, and opens last in the KITT LINK area. Lines it removes that another PR edits first: `kitt_admin.py` :223 and :237 (S57), `link_monitor_gui.py` :1971-1973 (inside D13's comment range, which D13 leaves alone), `test_link_debug.py` :375-376 (C33, inside the mute_command test at :372-380). S56 (the mute_command test). C37 (`link_signals.py`). C49 (`link_admin.py`, other lines).
- Size: medium.

### B15. Moved to S61

D-334 (20:08 UTC) answered Q-097: the Cirkitt thresholds become adjustable settings with the 9.5 values as defaults. `cirkitt.md` finding 27 and the thresholds question are now the SAFETY PR S61, which is not blocked, and B15 does not open as its own PR.

### B16. Cirkitt dead code: unreachable branches, Draft.dirty, an unused import, unused return values

- Area: Cirkitt.
- Findings: `cirkitt.md` 28, 29, 31, 32.
- Files: `services/pi_services/cirkitt_inventory.py` (:101), `services/pi_services/cirkitt_scene.py` (:209), `services/pi_services/cirkitt_edit.py` (:77-79), `tests/unit/test_cirkitt_edit.py` (:55, :63, :69), `services/pi_services/cirkitt_build.py` (:35), `services/pi_services/cirkitt_gui.py` (:427-428, :729-730).
- Change: remove the empty item_pin branches (`kitt_inventory.py:225` requires item_pin), Draft.dirty and its test uses, the unused cirkitt_wire import, and the build_page return values that nothing reads (only open is used, `link_monitor_gui.py:3558-3561`).
- Blocked on: the D-209 core-user vote (3 of 4) for the removals; Ron raises one vote for all four.
- Decisions: D-209.
- Overlaps: contributor backlog 3 does finding 31 and the :101 branch (flowylinds; contributor audit F173, F174). C48 edits `cirkitt_inventory.py`, `cirkitt_scene.py` and `cirkitt_gui.py` on nearby lines. C50 edits `cirkitt_edit.py` and `test_cirkitt_edit.py` on other lines. #93 edits `cirkitt_gui.py` near :1000 and later.
- Size: small.

## Summary table

| PR | Title | Area | Kind | Blocked on | Size |
|----|-------|------|------|-----------|------|
| S19 | Lap and drive: refuse live runs while D-302 and D-323 stand | motion and dispatch | safety code fix | nothing | small |
| S20 | Supervised lap: test oval only (D-316) | motion and dispatch | safety code fix | nothing | small |
| S21 | Supervised lap: a stop signal is never lost | motion and dispatch | safety code fix | nothing | small |
| S22 | Supervised lap: stop on a speed or direction breach | motion and dispatch | safety code fix | S16, S21 | small |
| S23 | Supervised drive: stop on another loco's motion report | motion and dispatch | safety code fix | nothing | small |
| S24 | Lap and drive checklists: only roster locos; safe-start questions closed | motion and dispatch | safety code fix | S20 | small |
| S25 | Safe-start design: the programming-track read powers PROG | motion and dispatch | safety docs fix | S24 | small |
| S26 | Dispatcher: refuse a live target with no occupancy check | motion and dispatch | safety code fix | nothing | small |
| S27 | Dispatcher and map: refuse targets that pass turnouts | motion and dispatch | safety code fix | #170, C11, S26 | medium |
| S28 | Dispatcher: a yes at the console for each live serve (D-324) | motion and dispatch | safety code fix | C1, S27 | medium |
| S29 | Right of way: IR foul check on every turnout a route passes | motion and dispatch | safety code fix | nothing | small |
| S30 | Right of way and Throttle: lost-train blocks with a warning (D-308) | motion and dispatch | safety code fix | S29 | small |
| S31 | Throttle: speed 0 for extra locos whenever debug ends | motion and dispatch | safety code fix | nothing | small |
| S32 | Throttle: stop a running loco on a HALT or an occupied block ahead | motion and dispatch | safety code fix | S31 | small |
| S33 | Throttle: the wanted speed follows what was sent | motion and dispatch | safety code fix | S32 | medium |
| S34 | Throttle raw gate: nothing resumes at power-on (M-09) | motion and dispatch | safety code fix | S33 | small |
| S35 | Throttle: drive limits in every mode (D-309) | motion and dispatch | safety code fix | S33, S34 | medium |
| S36 | Throttle: no debug action without an audit record | motion and dispatch | safety code fix | nothing | small |
| S37 | Occupancy: a new unexplained detection ends the override | motion and dispatch | safety code fix | nothing | small |
| S38 | Occupancy: acknowledging a halt anchors no ghost | motion and dispatch | safety code fix | S37 | small |
| S39 | Halt records: a damaged halt file or report keeps the halt (merged) | motion and dispatch, KITT LINK | safety code fix | nothing | small |
| S40 | Occupancy: RFID readers need commissioning | motion and dispatch | safety code fix | nothing | medium |
| S41 | CLAUDE.md: name the drive's Pi-offline gap | motion and dispatch | safety docs fix (`CLAUDE.md`) | nothing (owner approves at head; after #174 (S2)) | small |
| S42 | Supervised drive: record the D-317 named exception | motion and dispatch | safety code fix | nothing (after S24, D11) | small |
| S43 | Supervised lap: the sensorless main loop as the D-315 exception | motion and dispatch | safety code fix | S20, S24 | small |
| S46 | Turnout positions: assumed or commanded is not set | KITT LINK | safety code fix | nothing (after #166) | medium |
| S47 | Throttle with no usable occupancy report | KITT LINK | safety code fix | S15 (after #166, S46) | small |
| S48 | Loco placement: assumed only in throttle debug | KITT LINK | safety code fix | S15 | medium |
| S49 | Checked by eye in developer mode only; automatic runs need a block list (merged) | KITT LINK, motion and dispatch | safety code fix | nothing | medium |
| S50 | Lap start gate and prog_reader: free only when every holder was read | KITT LINK | safety code fix | nothing (after S55) | small |
| S51 | read_sketch follows sequences or calls the route unknown | KITT LINK | safety code fix | nothing | small |
| S52 | Developer idle counts only developer activity | KITT LINK | safety code fix | nothing | small |
| S53 | Leaving admin mode always ends the Throttle proof | KITT LINK | safety code fix | nothing | small |
| S54 | --log and --replay refuse device paths | KITT LINK | safety code fix | nothing | small |
| S55 | KITT LINK start: every block UNKNOWN until a live report | KITT LINK | safety code fix | nothing | medium |
| S56 | Viewer pins: only the allowed messages, the lap gate and lap input | KITT LINK | safety tests | nothing (after S55) | small |
| S58 | Cirkitt DCC protection checks over the whole feeder path | Cirkitt | safety code fix | nothing | medium |
| S59 | Cirkitt per-wire checks: mains wires are NOT CHECKED | Cirkitt | safety code fix | S58 | small |
| S60 | Cirkitt D-267: a wire to a Pi header pin is an ERC error | Cirkitt | safety code fix | nothing | small |
| S61 | Cirkitt check thresholds as adjustable settings, and the wire colour check (D-334) | Cirkitt | safety code fix | nothing (after S58, S59; owner approves the ranges at head) | medium |
| S62 | Supervised drive checklist: T1 to T4 and the south straight (D-323) | motion and dispatch | safety code fix | nothing (after S24) | small |
| S44 | Supervised drive: 645's speed memory and the power-cut drill | motion and dispatch | safety code fix | owner question Ron raises (Q-098 to Q-101), S24, S62 | small |
| S45 | Supervised lap: no pre-typed answers | motion and dispatch | safety code fix | owner question Ron raises (Q-098 to Q-101) on `CLAUDE.md:50-51`; after S19 | small |
| S57 | Developer mode refused from a remote session (N14) | KITT LINK | safety code fix | owner question Ron raises (Q-098 to Q-101) on N14 | small |
| C12 | Dispatcher: the CSB1's real replies and state after a link loss | motion and dispatch | code fix, tests | S26 | medium |
| C13 | Dispatch map: sketch parser and ex_id range | motion and dispatch | code fix, tests | nothing | medium |
| C14 | Supervised lap: stop confirmation, hang-up record, open fault | motion and dispatch | code fix, tests | S21 | medium |
| C15 | Power lamp: per-output and JOIN power lines | motion and dispatch | code fix, tests | nothing | small |
| C16 | prog_reader: the drive in the driver list, and tests | motion and dispatch | code fix, tests | nothing | small |
| C17 | Throttle: a debug throw re-checks admin mode | motion and dispatch | code fix | nothing | small |
| C18 | Throttle window: log rotation and the password check off the main thread | motion and dispatch | code fix, tests | nothing | small |
| C19 | Occupancy: config checks, placeholder siding sensor and demo text | motion and dispatch | code fix, tests | nothing (after S15, S49) | medium |
| C20 | Merged into S49 | | | | |
| C21 | Right of way: field meanings, tail docstring and untested branches | motion and dispatch | code fix, tests | S29, S30 | medium |
| C22 | Drive and guardian tests | motion and dispatch | tests | S23 | medium |
| C23 | Pi temp bar test: the PCA9685 READY form | motion and dispatch | tests | nothing | small |
| C24 | Two-number START form: the lap's loco on an automation | KITT LINK | code fix | nothing | small |
| C25 | usbmon copies keep the program that sent the line | KITT LINK | code fix | S55 | small |
| C26 | Test & routes: find and stop the real lap | KITT LINK | code fix | nothing | small |
| C27 | Monitor events: refuse non-finite or out-of-range ts and pid | KITT LINK | code fix | S54, S55 | small |
| C28 | KITT LINK header: whether the CSB1 is watched | KITT LINK | code fix | nothing | small |
| C29 | Backup restore keeps the beer queue in step with orders.db | KITT LINK | code fix | C3 | small |
| C30 | User registry: next_id checked on load | KITT LINK | code fix | nothing | small |
| C31 | routes.toml: malformed data is one problem line | KITT LINK | code fix | nothing | small |
| C32 | Sensors tab: safety facts stated as they are | KITT LINK | code fix | nothing | small |
| C33 | Lap views follow the loco the lap runs | KITT LINK | code fix | nothing (rebase after S16) | medium |
| C34 | Roster: a duplicate DCC id is refused | KITT LINK | code fix | nothing | small |
| C35 | Statistics: the "Not in the peaks" count matches the totals | KITT LINK | code fix | nothing | small |
| C36 | Sensors tab and System page: no OK without a reading | KITT LINK | code fix | #166 (S8) | small |
| C37 | Signal aspects: no GREEN through an unknown turnout | KITT LINK | code fix | S46 | small |
| C38 | Firmware check: the `<s>` banner and the replacement board | KITT LINK | code fix, tests | nothing | small |
| C39 | A lap started from KITT LINK writes an audit line | KITT LINK | code fix | nothing | small |
| C40 | Orders tab: cancelling a released order needs admin | KITT LINK | code fix | nothing | small |
| C41 | Admin gate tests for the KITT LINK dialogs | KITT LINK | tests | nothing | small |
| C42 | KITT LINK text: Test & routes named as a developer tab | KITT LINK | code fix (docstrings) | nothing | small |
| C43 | Inventory: the pullup fact parsed strictly | KITT LINK (inventory) | code fix | S6 (#168), inventory under 5 open | small |
| C44 | usbmon: watch only the CSB1, and one CUT line per break | KITT LINK | code fix | nothing | small |
| C45 | Cirkitt ERC: a pull-up must return to a supply | Cirkitt | code fix | S60 | small |
| C46 | Cirkitt: chained bridges make one net and one reachable path | Cirkitt | code fix | nothing | small |
| C47 | Cirkitt: a wire's link names the link | Cirkitt | code fix | nothing (after S58, S59, C45) | small |
| C48 | Cirkitt inventory cross-checks | Cirkitt | code fix | nothing (after C46) | medium |
| C49 | Cirkitt tab under developer mode, with the --tab help (merged) | Cirkitt, KITT LINK | code fix | nothing | small |
| C50 | Cirkitt draft editor: warning survives saves; UTF-8 drafts | Cirkitt | code fix | nothing (after S60) | small |
| C51 | Cirkitt editor: length and current entries | Cirkitt | code fix | nothing | small |
| C52 | Cirkitt solver: transient() checks its start argument | Cirkitt | code fix | nothing | small |
| C53 | Cirkitt load checks: the report names its assumptions | Cirkitt | code fix | S58, #120 | small |
| C54 | Cirkitt tests: load-check and drawing gaps | Cirkitt | tests | S58, #96 | small |
| C55 | Cirkitt GTK tests run in CI | Cirkitt | tests, CI | C49 | medium |
| D9 | Dispatch design docs bundle | motion and dispatch | docs bundle | nothing (after S26 to S28, C12) | medium |
| D10 | Lap test docs bundle | motion and dispatch | docs bundle | #175 (S18), S16 | medium |
| D11 | Supervised drive docs bundle | motion and dispatch | docs bundle | nothing (after S24) | small |
| D12 | Throttle and permission-modes docs bundle (merged) | motion and dispatch, KITT LINK | docs bundle | nothing (after S49, C2, S15, S29, S32, S36) | medium |
| D13 | KITT LINK guide and code comments bundle | KITT LINK | docs bundle | nothing | medium |
| D14 | Block lights and alarms docs bundle | KITT LINK | docs bundle | Ron's decision on #139 and #133 (D-320) | small |
| D15 | Cirkitt docs bundle | Cirkitt | docs bundle | nothing (better after C49) | medium |
| B7 | prog_reader port hold time against CLAUDE.md | motion and dispatch | code fix or `CLAUDE.md` | owner question Ron raises (Q-098 to Q-101); wording PR after #174 (S2), S41 | small |
| B8 | Dispatcher and map: unused T7 and target() | motion and dispatch | removal | D-209 vote | small |
| B9 | Drive and lap: unused names | motion and dispatch | removal | D-209 vote (after S20, S43 for the full-layout part) | small |
| B10 | Occupancy: unused route sets and helpers | motion and dispatch | removal | D-209 vote | medium |
| B11 | Right of way and Throttle: unused names and paths | motion and dispatch | removal | D-209 vote | small |
| B12 | sensor_gateway scaffold removal | motion and dispatch | removal | D-209 vote | small |
| B13 | Audit lines: one record shape | KITT LINK | code fix | Q-036 confirmation (Ron) | small |
| B14 | KITT LINK: remove dead code | KITT LINK | removal | D-209 vote | medium |
| B15 | Moved to S61 | | | | |
| B16 | Cirkitt dead code | Cirkitt | removal | D-209 vote | small |

Counts: 44 SAFETY PRs (41 unblocked, 3 waiting on an owner question: S44, S45, S57), 43 code PRs (C12 to C55, with C20 merged into S49), 7 docs bundles (D9 to D15), 9 blocked PRs (B7 to B14 and B16; B15 moved to S61). 103 PRs in all.

## Coverage

The three notes list 218 confirmed findings (`kitt-link.md` 89, `motion-dispatch.md` 91, `cirkitt.md` 38) and 1 Unsure (`motion-dispatch.md` laps-11). The PRs above cover 207 of the findings and the Unsure item; 10 are already covered by batch 1 PRs (S13, S15 and S16, as amended in `phase2-batch1-fix-prs.md`), by merged PR #161 or by open stack PRs; 1 is dropped as a note only. The notes record 14 Refuted findings (`kitt-link.md` 5, `motion-dispatch.md` 5, `cirkitt.md` 4); none is in a PR.

### kitt-link.md (89 findings, 5 refuted)

- In PRs (83): 1, 11, 51, 84 in S46; 2 in S47; 3, 4, 86 in S48; 7, 8, 87 in S39 (merged); 5, 6 in S49; 9 in S50; 10, 85 in S51; 12, 88 in S52; 13 in S57; 14 in S53; 15 in S54; 39, 64, 80 in S55; 82, 83 in S56; 17 in C24; 16 in C25; 18, 68 in C26; 19 in C27; 20, 21 in C28; 22 in C29; 23 in C30; 24, 25 in C31; 26, 40 in C32; 30, 41, 42 in C33; 32 in C34; 33 in C35; 27, 28 in C36; 66, 52 in C37; 29, 60, 89 in C38; 67 in C39; 48 in C40; 81 in C41; 58, 59 in C42; 79 in C43; 31, 34 in C44 (added; the extracted groups had not placed them); 36 in C49 (merged with the Cirkitt fix); 43, 45, 46, 47, 49, 50, 63 in D13; 61, 62 in D12 (merged); 53, 54, 55, 56, 57 in D14; 69 in B13; 71, 72, 73, 74, 75, 76, 77, 78 in B14.
- Already covered (5):
  - 35 (link-gui-2-1, LAU-6, link-debug-inventory-3): MUTE as a viewer path is named in `CLAUDE.md` by PR #161 (D-318), merged at 20:17 UTC (D-335; `CLAUDE.md:23-25` on `b380b22`). The static test D-318 asks for is S56 (finding 82).
  - 65 (LLS-9): `roster_overrides.json` as a viewer-to-drive configuration file is named in `CLAUDE.md` by PR #161 (D-325), merged (D-335; `CLAUDE.md:25-26`). No code change.
  - 37 (LSS-2): batch 1 S15 (not yet open), whose content D-296 set; the amendment below is now in S15's entry in `phase2-batch1-fix-prs.md`. S15's file list gains `services/pi_services/link_occupancy.py:125` (unknown_text) and `services/pi_services/throttle_gui.py:337` (occupancy_warnings) so both say "throttle debug only, with a warning". `motion-dispatch.md` finding 58 adds `occupancy.py:1126-1129` to the same PR.
  - 38 (link-gui-2-5): batch 1 S13 (D-302; D-323 adds the south straight), amended in `phase2-batch1-fix-prs.md`. S13's file list gains `services/pi_services/link_monitor_gui.py:3039-3042`, the Loco selector tooltip, which must name T1 to T4 and drop "as before".
  - 44 (link-debug-inventory-1, link-gui-2-10, lmc-14): batch 1 S16, amended in `phase2-batch1-fix-prs.md`. Under D-297 and D-301, S16's file list gains `services/pi_services/link_debug.py` (:10-11, :88-95), `link_monitor_gui.py` (:3031-3038), `tests/unit/test_link_debug.py` (:252-254) and `tests/unit/test_link_monitor.py` (:320-328). Its text must say 6313, 645, 3176 and 688 with a cap and direction per loco, not 6313 and 645. The selector reads the allowlist, and the test asserts that any other roster loco is refused.
- Dropped (1): 70 (llp-16), a note only with no change. The layout, plan and xref tests do not import on Windows because dccex_serial imports fcntl; CI is Linux and passes.
- Refuted (5): LSS-9 (`docs/block-lights.md:183-187` is a dated record of the owner's words on 2026-12-12; D-218 re-allows the Maestro for turnouts only), LSS-10 (`docs/kitt-link-alarms.md` already defers resets and light commands to a separate design and builds nothing), LSS-meta (a process note about the review's own test runs), LAU-7 (Throttle debug opening on an admin-level proof is the interim stage `permission-modes.md:77-78` states, and it meets `CLAUDE.md:42-43`), LAU-18 (undelete keeping the admin-set category is deliberate, pinned by `test_kitt_users.py:332-338`, and audited).
- Added in this file: the prog_reader.port_holders sibling of finding 9 (`prog_reader.py:57-72`), which each note had left to the other, is in S50.
- Also noted with no finding (per-file sections): the `link_layout.py:25-26` docstring ("LAST SEEN, not live truth") while the Throttle uses the state for protection, placed in S47; a stray line describing `--snapshot` in the `--pick-loco` comment (`link_monitor.py:1075`); the `test_link_monitor.py:4-5` docstring says a fake `/proc` while `test_real_proc_scan_opens_no_device` (:795-799) scans the real one; `docs/link-monitor.md:1331-1335` ("never open /dev/tty*") is wider than the textual static test; `link_roster.missing_writeups` (:185-193) is used only by a test; in `test_link_roster.py` the classes after the `__main__` guard (:294-359) still run under discovery; `test_link_xref.py:162` uses `List` without importing it (harmless under postponed annotations). None of these is in a PR.
- Owner questions dropped by the checker: how the Throttle treats hand-set turnouts until point feedback exists (`CLAUDE.md`, D-001, D-249 and D-302 already make an assumed position unknown; S46, finding 1), and whether signal lamps show RED through an unknown or unconfirmed facing turnout (the planned lamp logic and D-001 settle it; C37, finding 66).

### motion-dispatch.md (91 findings, 1 Unsure, 5 refuted)

- In PRs (88 and the Unsure item): 5 in S62 (split from batch 1 S13); 40 in S19; 43 in S20; 7 in S21; 72 in S22; 18 in S23; 69 in S24; 47 in S25; 1 in S26; 2 in S27; 70 in S28; 3 in S29; 28 in S30; 8 in S31; 9 in S32; 10, 29, 33 in S33; 11, 46 in S34; 12 in S35; 13 in S36; 14 in S37; 15 in S38; 16 in S39 (merged); 17 in S40; 45 in S41; 4 in S42; 6 in S43; 19 in S44; Unsure laps-11 in S45; 20, 21, 23, 81 in C12; 22, 24, 57 in C13; 25, 26, 27, 84 in C14; 38, 89 in C15; 39, 90 in C16; 30 in C17; 31, 32, 88 in C18; 34, 35, 36, 59, 82 in C19; 37 in S49 (merged from C20); 61, 62, 85 in C21; 83, 86, 87 in C22; 91 in C23; 53, 54, 55, 56, 64 in D9; 48, 49, 50, 51, 52 in D10; 44, 60, 71 in D11; 63, 65, 66, 67 in D12; 68 in B7; 73, 74 in B8; 76, 77 in B9; 75 in B10; 78, 79 in B11; 80 in B12.
- Already covered (3), each amended in `phase2-batch1-fix-prs.md` S15:
  - 41 (ROW-2): batch 1 S15 (D-296, Q-074 answered). Its file list adds `services/pi_services/right_of_way.py:20-24`, :138-139, :418-423, :797-800 and `tests/unit/test_right_of_way.py:435-450`.
  - 42 (throttle-4): batch 1 S15 (D-296). Its file list adds `throttle_modes.py:454-459`, :499, `throttle_gui.py:32-34`, :466, `test_throttle.py:106-118`, :524-544, `docs/throttle-design.md:38-45`, :57-58, :162, :204-207, :236-238, and its change text drops the pre-D-296 alternatives.
  - 58 (occ-5): batch 1 S15 (D-296). Its file list adds `services/pi_services/occupancy.py:1126-1129`.
- Per-file notes already placed: `supervised_lap.py:1-2` roster wording and `docs/lap-test.md:143-144` in S16 (D-297, D-301); wrong turnouts in the lap checklist, the `lap_scheduler.py:799-802` help text and the `test_supervised_lap.py:998` comment in S13 (`layouts-exrail.md` 2, D-302, D-323); missing SEQUENCE 201 and AUTOSTART checks in `test_lap_scheduler.py` in S11, open as #170 (`layouts-exrail.md` 26); the sketch side of finding 2 and the incidental gate in S12 (`docs.md` 1) and S14 (`layouts-exrail.md` 1, 4); the `throttle_gui.py:1023` read-only comment in C3 (`orders-beer.md` 27); `throttle_gui.py:337` in S15 (`kitt-link.md` finding 37); the drive MUTE path in #161 (D-318, merged, D-335) and D13 (`kitt-link.md` findings 35 and 63); prog_reader unreadable /proc in S50 and the usbmon device in C44 (`kitt-link.md` findings 9 and 31), prog_reader autostart ruled in `deploy.md` deploy-16; pi_temp_bar dead code and drift in D3 and D8 (`docs.md` 28, `docs.md` line 155, `layouts-exrail.md` 23); sensor_gateway docstring drift and run command in D1 (audit F037, `deploy.md` 6); the `throttle-design.md:161` reserved-route interlock in C2 (`permission-modes.md` gap 11). Owner questions in the note are answered by D-324 (S28), D-317 (S42, #161 merged), D-323 (S19, S62, S13), D-316 (S20), D-315 (S43, #161 merged), D-308 (S30), D-309 (S35), D-307 and D-306 (S24).
- Refuted (5): dispatch-8 (`dispatcher.py:366-368` only points at `DEPLOYMENT_READINESS.md` section 10, whose text is `deploy.md` deploy-m1), occ-11 (unknown-as-fouled is a property of the throw gate, `throttle_modes.refuse_turnout` :505-508; an unplugged-sensor commissioning check is only a possible improvement), TO-2 (the CI half repeats `docs.md` 29; the rest is placeholder fields in a declared scaffold), throttle-13 (the deadman and stop on fault belong to the throttle service, which is not built), lamp-prog-temp-7 (D-215's H6 checks include inspecting 6313 and testing its decoder; defaults follow M-01 and D-297).
- Owner questions dropped by the checker: the drive's Pi-offline exception (S41), the prog_reader power-on wording (S25), reading and clearing 645's CV122 (M-15, waits for D-215; S24 records it), KITT LINK as snapshot writer (D-258; S24 records it). Also noted with no finding: the `dispatcher.py:314` self._store placeholder, `dispatcher.py:266-275` reconcile_after_restart with no caller, and `dispatch_map.py:3-4` against load_map skipping the cross-check without a manifest (:353, `link_layout.py:362`).

### cirkitt.md (38 findings, 4 refuted)

- In PRs (36): 1, 2 in S58; 3 in S59; 4, 18 in S60; 5, 37 in C45; 6, 7 in C46; 8 in C47; 10, 12, 16, 33 in C48; 17 in C49 (merged with `kitt-link.md` 36); 9, 14, 34 in C50; 11 in C51; 15 in C52; 26 in C53; 35, 36 in C54; 38 in C55; 19, 20, 21, 22, 23, 24, 25 in D15; 27 and the thresholds owner question (Q-097, answered by D-334) in S61 (formerly B15); 28, 29, 31, 32 in B16.
- Already covered (2):
  - 13 (two wiring-only items on one device get the same box): open PR #96 (stack B) rewrites `cirkitt_scene.py:112-135`, places wiring-only items in stacked columns by distance from the system devices and adds a test that no two boxes overlap on the real test track. If #96 closes without merging, this comes back as a code PR.
  - 30 (`cirkitt_mna.py` has no production reader on main): its readers are open stack A PRs #89 (`cirkitt_circuit.py` imports cirkitt_mna) and #91 (`cirkitt_scope.py`), which merge in order under D-230 and W-cirkitt-stack-a. No fix PR. If #89 and #91 close instead, removing the solver is a D-209 vote.
- Refuted (4): cirkitt-model-9 (v_min is a positive minimum supply voltage in every part file, and the fields have no reader; `hardware-toml.md` finding 21), cirkitt-checks-13 (only two of the five checks-unit test files fail to import on Windows; CI and the target are Linux; already `batch-review-2026-12-19.md:155`), cgd-9 (the Test panel is not built, `CLAUDE.md` with D-215 and the per-power-on yes binds every powered step, and D-302 and D-323 are enforced in the lap process), cgd-12 (Build's default export folder `build/cirkitt/` is gitignored and chosen by design, `CIRKITT_SCOPE.md:61` and :82; no tracked file can be overwritten).
- Owner question dropped by the checker: whether Cirkitt may start a solver worker process. D-229 already answers it ("starts no program"); the design fix is finding 19 in D15.
- Also noted with no finding (per-file sections): `Wiring.pin` relies on `assert` (`cirkitt_model.py:127`); `wire_details` raises StopIteration for an unknown id (`cirkitt_scene.py:228`, `next()` with no default), and no caller passes one. Neither is in a PR.
