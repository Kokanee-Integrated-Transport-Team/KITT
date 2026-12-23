# T-cror-signals status (session local_d5a133e9, KITT T-cror-signals)

01:51 UTC 2026-12-23 (18:51 Vancouver, UTC-7).

- Worktree: C:\Users\matt\Ron\KITT\.claude\worktrees\cror-signals-6a6f26, branch
  member/matthew-wahl-FLOW/cror-signals-design (from origin/main 2c4fc6d), nothing committed yet.
- Written (uncommitted): docs/cror-signals.md (Parts 1 to 5), services/pi_services/cror_aspects.py,
  services/pi_services/cror_layout.py, tests/unit/test_cror_aspects.py, tests/unit/test_cror_layout.py
  (58 tests pass locally).
- Planned PRs, each from origin/main:
  1. docs: docs/cror-signals.md (MAJOR; supersedes draft PR #129).
  2. SAFETY code: cror_aspects.py + tests (reference model, aspect table, DCC code table, controller check).
  3. code: cror_layout.py + tests (signal locations, routes, next-signal chain, D-581 district check).
- Key design choices: 3 heads x R/Y/G (9 LEDs) at every location, optional lit DV marker; 3 locations per
  turnout (F, M, S); aspects chosen by EX-RAIL, one extended address per location, codes 0..29 (0 = 439);
  controller lowers to 439 on stale aspect, dead district, IR, unproven or mismatched points, unknown code.
- tc.canada.ca blocked by Cloudflare check; owner clicking it via Ron XX. Light patterns from the CC BY 4.0
  Wikimedia chart (transcription in T-cror-signals-chart-transcription.md), all UNVERIFIED against TC text.
- Reader findings (node design, DCC-EX facts, history): workflow output at
  C:\Users\matt\AppData\Local\Temp\claude\416624d900e899ab\4c7890c8-851e-4a54-b9d3-7bf7bfc5cca7\tasks\wla6ow0wy.output
- Adversarial verification workflow running (run wf_e82977a1-1f7).

## 02:02 UTC update

- PRs open: #263 MAJOR docs (head 02ba109, member/matthew-wahl-FLOW/cror-signals-design), #264 SAFETY
  cror_aspects (head 054f89a, member/matthew-wahl-FLOW/cror-aspects), #265 cror_layout (head df279d3,
  member/matthew-wahl-FLOW/cror-layout). CI pending at open. Sent to Ron XX for review.
- Adversarial check findings all fixed: empty-block routes, next set+reported, node refuses unused aspects
  (436), 438 only for 431/435, strict types and limits; layout: no route for unconnected legs, per-path loop
  counter, turnout twice refused, overlap field; doc: 437 staggered heads, green-top forms, DCC-EX 5.2.35,
  fail-dark conditional (PQ-121, PA-3), D-587 supervision and D-315/D-317 (Q7), Q8 to Q10.
- Finding: D-581 (b) cannot be met by gap placement alone with signals on every leg (Q9).
- Waiting: Ron's TC notes (rules 401 to 440 and speed definitions) to check Part 1; then fix #263/#264.

## 02:17 UTC update

- Checked against Ron XX's CROR 2025 notes (D-614): fixed 438 = R/R/fR, 408 green-top G/R/fY DV, no short-mast
  412/413, triangle = L plate, speeds verified, 401 to 404 from 2025 text, 440 permissive condition, A plate
  dropped (in-line heads mark 439), 401.1 Slow until tail clears. Open: 425A yellow, base bar.
- Heads: #263 deb1144, #264 80a162b, #265 df279d3 (CI passed on #265). Final report sent to Ron XX.
- PR bodies of #263/#264 still say UNVERIFIED against TC; not edited (D-608).

## 02:54 UTC update (fix round for Ron XXI's review, review/cror-263-265-review-2026-12-23.md)

- Heads: #263 2579c94, #264 7ace0c2 (62 tests), #265 b2b7bee (28 tests). Sent to Ron XXI
  (local_03533011-8a0e-42e9-9d47-30bbe27dab0c) with the full draft PR bodies (T-cror-signals-pr-bodies-draft.md).
- Key changes: Q1 rewritten (D-396 count shows all used aspects except 434 and 409, both more restrictive; pin
  costs); Q1 to Q12 severity-tagged; Q11 (overlap/crossover gap) and Q12 (node check by location) new; node_shows
  takes NodeConfig per location; reversing loops refused; overlap tuple.
- Not done: Ron's notes line 348 (440) is in another session's folder; PR bodies and #265 title wait for the owner.
- D-625 (Q-199) was withdrawn by the owner at 03:08 UTC; Q-199 (whether hand drivers must obey the signals) is
  open again. No wording change for it; #265 body draft stays as is until the owner answers.
- D-626 (Q-199, 03:08 UTC): "the trains and mannual drive must follow the signals". Queued for the next round,
  to start only when Ron XXI sends the re-check results with it:
  1. #263 3.1 and every "no move waits for a lamp": an EX-RAIL move must not pass a signal not showing a proceed
     aspect for it; say how EX-RAIL waits (same decision feeds lamp and move, or move waits on reported aspect);
     stale or lost aspect = train stops at the signal (439); mark DCC-EX parts UNVERIFIED.
  2. A person driving by hand obeys the signals: state it; new SAFETY owner question on how Stop is enforced for
     hand moves from the CSB1 console or a hand throttle (no route check there today).
  3. #265 becomes SAFETY in its body draft (title change is Ron's after the owner sees it).
  4. #264: aspect choice now gates train movement; docstrings and body draft to say so.
  5. Owner addition (about 03:09 UTC): "speed caps as needed when a manual drive is on". #263: design how KITT caps
     a hand-driven train's speed to what its next signal permits (aspect speed; Restricted where required; zero at
     Stop): where applied (EX-RAIL on the CSB1, the Throttle on the Pi, or both), what happens to a throttle
     setting above the cap, stale aspect behaviour, UNVERIFIED in DCC-EX (whether EX-RAIL can limit a loco a hand
     throttle drives). Mechanism choice as a SAFETY owner question.

## 03:17 UTC update (D-626 and re-check round done)

- Heads: #263 5b4d89a, #264 1312672 (64 tests), #265 4f63947 (34 tests). Sent to Ron XXI with the updated
  bodies draft (T-cror-signals-pr-bodies-draft.md). Items 1 to 5 above all done: 3.9 (movement gated, hand caps),
  Q13 and Q14 (SAFETY), Q7 conflict, config_problems, reversing(), travel-direction overlap.

## Next round: queued, starts only after the 06:30 UTC reset (Ron XXI, re-check 5e47440)

Read '## Re-check of the D-626 round' in review/cror-263-265-review-2026-12-23.md (origin/coordination) first.
- BLOCKING r3-263-hand-stop-unsensed and V r4-263-auto-gate-passed-unknown: block detectors only, signals mid-block:
  KITT cannot stop a train at a 439 or know it passed the signal; DCC-EX 5.6.6 cannot cap a hand throttle
  (WAIT_WHILE_RED re-sends 0 every 500 ms to one known loco). Owner question Q-206 (stop-point sensors, D-626 for
  automatic trains only, or Pi-Throttle-only hand driving with a clamp). Mark 3.9's gate and cap UNVERIFIED with
  this limit and point to Q-206; do not pick an option.
- SHOULD: never-passes wording; unknown block = STOP per D-001 (not creep); cap not re-sent when it falls; 409/434
  approach at Slow; option (b) facts from the 5.6.6 source; R3-2 approach blocks have no direction.
- #264: tuple subclasses in config_problems and the other minors. #265: R3-1 tests, R3-3 doc 3.2 overlap.
- Update the PR body drafts (still not posted).
- Owner answered Q-206 (D-635, 04:17 UTC): (c) while signals are lit, hand driving only from the Pi's Throttle,
  the Pi refusing a speed above the block's cap; (a) a stop-point sensor before each signal later, on the full
  layout. So in this round: write 3.9 to D-635 (the Pi Throttle clamp is the hand-drive cap; the automatic gate
  stops in the approach block with a stated margin until (a)); settle Q13 and Q14 per D-635, keeping only what is
  still open (for example how the other hand throttles are kept out, UNVERIFIED); mark the stop-point sensor
  design as a later item with its D-527 checks; unknown block stays STOP (D-001). Do not mark 3.9 as waiting on
  Q-206 any more: it is answered.

## 04:24 UTC: D-635 round done (started early under D-636)

- Heads: #263 e4df88a, #264 4138887 (65 tests), #265 c5d86f2 (36 tests). Sent to Ron XXI with updated drafts.
- Left for later: r3-264-purity (allowlist of imported names and attributes), MINOR.
- The 06:33 UTC resume job (0b10e762) was cancelled.

## 06:57 UTC: D-635 re-check round done (Ron XXI, review 8afa75b)

- Heads: #263 dac323c, #264 69cd45e (69 tests), #265 5394cf1 (37 tests). Sent to Ron XXI (still the lead; no
  Ron XXII in the KITT section) with updated drafts.
- 3.9 rewritten: passing = own turnout IR fouls under the reserved route; one speed rule keyed to the signal ahead;
  direction from RFID read order; margin = reaction + stopping distance; "lit" from first lamp; stopped Pi limited
  to the CLAUDE.md gap.
- Left for later: r4-264-purity (MINOR), optional approach-end field on Location.
## 08:25 UTC: Ron XXII re-check round done (4ae0c93); lead is Ron XXII (local_095deee4-b220-4e39-ba87-a37dacd07fa7)

- Heads: #263 adbd50f, #264 38d6716 (75 tests), #265 83dea65 (37 tests). Sent to Ron XXII and Bassam II.
- Done: pass rule (fresh foul + time + block beyond), new-loco creep dropped (typed confirmation), speed rule as the
  lowest of first-not-passed and kept Slow, sensed stop points, 438 creep to the stop-spot beam, margins for every
  reduction, Q15 (stopped Pi, CLAUDE.md gap is D-317's), Q16 (D-649 per route or per signal), 3.10 zone arms,
  zone_entrance / zone_position in #264, more reversing shapes in #265. D-648 queued item below is covered in 3.9
  and 3.10.
- Next: arm signal location kind (no turnout) in #264 and #265, with Ron XXII's redrawn arm design note.
- 08:41 UTC: #263 a6a3e35 (D-662 in 3.10), #264 5ee5954 (Q16 comment), #265 83dea65.

## 11:36 UTC: d6d74c7 round DONE (weekly 90 % throughout)

- Heads: #263 43b769e (blocking fixes at 723aed9), #264 08d7c38 (75 tests), #265 88d5da1 (38 tests). Reported to
  Ron XXII and Bassam II; drafts updated. Next: Ron XXII's re-check; arm signals with the redrawn D-662 note.

## Queued at 12:32 UTC: next round NOT started (weekly 92 %, D-668 stop 93 %); wait for weekly reset 12:00 UTC 2026-12-25

Ron XXII re-check e34f651, section 'Re-check of the round at #263 43b769e, #264 08d7c38, #265 88d5da1'. No BLOCKING.
- #263 SHOULD: r7-263-pass-window-residual (persistent foul or stale IR inside a long momentum ramp, coast_s up to
  10 s, can let a train creep past a facing 439), r7-263-trailing-rule, r7-263-lift-residual, V-r8-cross-need11;
  MINORs as listed there.
- #264 (tests only): r7-264-zone-tests-residual, V-r8-264-zone-need-tests (SHOULD); r7-264-config-malformed-zone,
  r7-263-43-zone-rule (MINOR).
- #265 review ready; one MINOR r7-265-self-join-reason.
- Heads now: #263 43b769e, #264 08d7c38, #265 88d5da1. PR bodies: post nothing (D-608).
- This session's context is at 81 %; a fresh session (or the next Ron's worker) may do this round more cheaply from
  these notes, the review file and the three branches.

## (done) Queued at 09:11 UTC, start after the 11:30 UTC reset (5-hour 92 %, weekly 89 %, weekly stop 95 % D-563)

Ron XXII re-check d6d74c7, section 'Re-check of the round at #263 a6a3e35, #264 5ee5954, #265 83dea65'.
- #263 BLOCKING: r6-263-pass-window (condition 2 is time in the approach block; a train that waited at the signal
  meets it at once, and until 3 the rule gives Slow toward a turnout at 439); V-r7-263-si3-exit-speed.
  SHOULD: r6-263-trailing-pass-order, -arm-up-necessary, -parser-reserve-forced, -stop-beam-failsafe,
  -marker-stop-unsensed, -typed-orientation, V-r7-263-reserve-no-owner. MINOR: -5-3-gaps, -minor,
  V-r7-263-d656-wording. Q15 and Q16 become cards Q-231 and Q-232: keep in doc, point to the card ids.
- #264 (no BLOCKING): r6-264-zone-tests, V-r7-cross-zone-adapter (SHOULD); r6-264-zone-config, -zone-backstop-scope,
  -zone-434, V-r7-264-later-elements-residual, V-r7-264-comment-438 (MINOR).
- #265 review ready: two MINOR r6-265-trunk-margin, r6-265-self-join (fix if cheap).
- Report heads to Ron XXII and Bassam II. Owner D-668 (09:17 UTC, replaces D-666's 98 % for this account): new work
  stops at 94 % weekly to keep a reserve. Do not start if weekly >= 92 %; at 93 % push what is done (the two #263
  BLOCKING items first) and tell Ron XXII what is left. Resume job 11:33 UTC (id b57001ed, session-only).

- (done 08:25) Queued for the next #263 round (not started; wait for Ron's go with the re-check results): owner D-648 (07:06
  UTC): a hand-driven train may make a beer run (semi-automatic, from the Pi Throttle under the D-635 cap), and
  the zone arm (D-639, review/zone-barrier-arms-design-2026-12-23.md on coordination) rises for it on the same
  proof as an automatic run. 3.9 must give a Pi Throttle drive a way to request and hold a route into a beer zone
  (UNVERIFIED where DCC-EX facts are not read), and the zone-entrance signal (438) logic (3.6 SI-1 to SI-3) must
  cover it.


## Added by Ron XXII, 18:14 UTC 2026-12-23 (11:14 Vancouver, UTC-7): #265 final review findings (do in the same round)

- F265-1 (SHOULD): A route can name a next signal that locations() has dropped, and nothing reports it. Fix: Make the result self-consistent and test it. Either (a) locations() raises CrorLayoutError when a route's next signal is not a location, or (b) a route that ends at a dropped location is not produced (repeat until stable, since that can empty another location), or (c) keep a location with no route so a signal stands there and always shows 439. Add a test that every route's next_signal is None or a key of the result on the shape tests, and have incomplete() list each such route. Say in the load() docstring that a caller must treat a non-empty incomplete() as not usable, or have load() refuse.
- F265-2 (MINOR): chain() is not tested on a route with two turnouts, and lists names that are not locations. Fix: Add a chain test over the crossover shape with only the first turnout set (expect it to stop at the first signal), and stop chain() before appending a name that is not in locs, or say in its docstring that the last name may not be a location.
- F265-3 (MINOR): The module and the draft body do not say that zone arm signals (D-649) are outside it. Fix: Add one line to the module docstring and the body: arm signals (D-649, #263 3.10) and block signals are not produced here and wait for Q10; the zone-entrance limit of D-669 is applied in #264 (zone_entrance, zone_position), not in this module.
- PR body (draft, unposted): tighten the wording the final review lists in review/cror-263-265-review-2026-12-23.md section '#265 D-659 Fable final review at 88d5da1'.
- D-669 (Q-232 per route): remove the 'provisional pending Q16' marks. D-670 (Q-231): #263 3.9 and Q15 drop the 'while lit' framing, stopped-Pi case only; D-626 stands.
