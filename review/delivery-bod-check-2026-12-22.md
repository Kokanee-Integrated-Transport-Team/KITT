# Check findings on the delivery basis of design (for Ron's record)

Document: `review/delivery-basis-of-design-2026-12-22.md` (written at coordination `05fa58d`). Two independent checks, re-read against coordination `ac4ea60`, main `3aeddf1`, `feature/bos-1` `681375a`, `member/riley316/beer-elevator` `a6d956c`, #153 and #173 comments. Duplicates between the two checks are merged. Line numbers in decisions.md are at `ac4ea60`.

## SAFETY

1. **Unloader safe state conflicts.** D-267 (decisions.md:122) stops the board in place on a lost link; D-425 (:222) wants it retracted and locked out; D-482 (:279) wants a release. A stop in place leaves the plates shut on the can or a hand. Position on board power loss undefined (system-review.md:279, P5-38). Holds. Card Q-153.
2. **D-425 "retracted" does not fit the plates.** The plates hang from carriages over the track (#173 riley316 2026-12-22T00:07); 45 x 80 mm outline assumed, not measured. No S7-equivalent for the plates. Holds. Card Q-153.
3. **"Train stopped" has no source; a console train can move mid-grip.** system-review.md:281 (P5-39), :463. Holds. Card Q-153.
4. **No e-stop anywhere in the document.** main docs/full-size-layout.md:363, :420-424; docs/SAFETY.md:56; Rev H README.md:20 (J2 not the stop circuit); system-review.md:283 (P5-40 assigned it to this document). Holds (both checks). Card Q-152. Correction: the second check cited full-size-layout.md:423-425; the text is at :420-424.
5. **Debug mode may bypass the station interlocks.** docs/SAFETY.md:39-41, CLAUDE.md:49; every decided station interlock is Pi software (D-265, D-425). Holds. Card Q-154.
6. **D-441 not cited.** decisions.md:238 (Pi-alive expiry, latching TRACK POWER STOP, latch off after a trip). The "Pi offline" column of 6.3 rests on #196 text that predates it. Holds.
7. **Question 20 shown as undecided.** D-425 (:222) routes S7 and the other interlocks through the Pi, "not straight to the CSB1"; a CSB1 or station node input amends D-425. Partly holds: the HOME contact in the block feed is not a CSB1 input and D-425's wording does not cover it; D-257 (:112) is its precedent. Card Q-153 frames it as an amendment.
8. **Phase 5 machine findings missing.** P5-13 (self-homing, system-review.md:212), P5-14 (firmware-only STOP, :214), P5-38 (power-off hold, :279), P5-39 (:281), P5-42 (:287). Holds. Power-up motion in card Q-154.

## MAJOR

1. **Bought break-beams not shown to meet D-416.** #173 BOM: Adafruit 3 mm pairs for S6 and the towers; D-416 (:213) needs modulated beams that read blocked on a broken wire or dead emitter. Whether the Adafruit parts are modulated was not checked. Holds as "not shown". For riley316.
2. **Hatch option B overstated; option A cannot stop a running leg.** DR8 claims routes only (main docs/beer-delivery-runs.md:253-255); D-425 names throttle driving from the console. Holds. Card Q-155.
3. **Uncommanded motion on power-up.** firmware/beer_elevator/PI_PROTOCOL.md:28, :52 at `681375a`; D-413 (:210). Holds. Card Q-154.
4. **Elevator has the same console bypass as the unloader.** PI_PROTOCOL.md:32 (STOPPED waits for RESET, cart where it stopped); D-265 (:120). Holds. Card Q-154.
5. **Bench order omits decided preconditions** for the unloader, lift, fridge and hatch: D-267 and D-287 stops, local STOP, broken-wire tests, D-425 lockout (D-426 :223, D-437 :234, D-333 :130). Also missing: D-440 booster checks and ONRAILSYNCOFF (:237), D-441 stop switch (:238), D-438 CV29 (:235), D-400 latch expiry (:197), relay box off on low (#153 Ron 2026-12-21T03:35). 11.1 item 4 tests the superseded pusher (car tipping). Holds.
6. **Full-layout test order lacks the two-person rule and e-stop access.** docs/SAFETY.md:61-62, CLAUDE.md:56-58. Holds.
7. **Checker correction 3 was wrong.** D-427 (:224): the 24 V supply "still wait[s] for the #173 design review". Line 306 now misleads. Holds.
8. **Question 24 already answered.** #153 riley316 2026-12-21T03:24 (board 2 fridge), Ron 03:35 ("No objection to one Rev H board per machine"), D-437 (:234, on D-333's conditions), D-344 (:141). Dropped. The same reply's relay-box and shared-hub conditions are missing from section 8. Holds.
9. **Question 23 already answered** by D-313 (:314, KITT LINK keeps the user registry) and D-005 (:27). Dropped. **Question 22** ignored D-313; its Wi-Fi part overlapped Q-147, which D-497 (:294) has since answered (every remote KITT LINK session view only, orders included). Card Q-157.
10. **DR2 "never (unattended)" conflicts with the live-test rule** (CLAUDE.md:56-58; docs/beer-delivery-runs.md:165) and overlaps open Q-150. Holds. Card Q-152.
11. **Question 11 adds a gate the owner set aside** (D-399 note, decisions.md:196). Holds. Card Q-156 asks for the rating as a record only.
12. **Wellness room not treated as a room in use.** No occupancy, supervision or e-stop reach question. Holds. Card Q-152.
13. **BOS-1 `DONE` timing.** BOS1_PROTOCOL.md at `681375a`: `DONE` follows the elevator's `DONE` (loading), the green chase stops after 2 min; the document sends `DONE` after pickup. Beers per tap and order-id mapping not stated. Holds. For riley316 through Ron.

## MINOR

1. Question 13 omits D-482's reasoning for a hand in the opening. Holds. Card Q-156.
2. Question 16's Pi option needs its own SAFETY decision (docs/SAFETY.md:13-14). Holds. Card Q-155.
3. D-257 is the precedent for a series contact; BD20 position relative to the cut decides it. Holds. Card Q-153.
4. Wall lift gaps (2.5 mm, 3.3 mm) not said to be measured to the train; can roll into the gondola gated only through the Pi. Holds. For riley316.
5. Summary overstates "every station is Pi-commanded ... USB-only" (D-344 :141 covers elevator, fridge, lifts; hatch path open; BOS-1 v1 on Pi USB power; track lift on a CSB1 output). Holds (both checks).
6. Fridge barrel back-drive (0.92 N.m against 0.59 N.m) is an uncommanded-release path, not only a torque problem (P5-38). Holds.
7. "Proof of OPEN and CLOSED, interlocked like a turnout" is in Ron's plan row I (handoff/owner-work-list-2026-12-20.md:73), not the owner's verbatim text (:3). Holds.
8. Rev H README.md:15 says the Zero's USB-C "is the link to the Pi"; :36-37 say J5 only on the layout (D-333 :130). Holds.
9. Questions 7 and 10 duplicate (merged, D-480 :277 limits stated). DR6 and question 17 are design notes; question 14 is a D-001 statement; questions 12 and 16 overlap; question 21 part 1 is riley316's under D-311. Holds. No card had Ron's advice. Applied in Q-151 to Q-158.
10. Curve limit: the owner's 22 in diameter warning (owner-work-list-2026-12-20.md:32) is on record. Holds. Card Q-158.
11. No owner named on each open item (#190 "Suggested contents" item 7). Not re-read; taken from the check.
12. Power gaps: Rev H 24 V supply model left to the owner (README.md:30), up to six 24 V supplies on the GFCI (P5-21, system-review.md:228), Q-130 deferred. Holds. Card Q-158.
13. Fridge section thinner than #172 (refrigerant and spark sources, stalled-can interlock, 0.4 N.m with friction). #172 comments not re-read; taken from the check.
14. #173 risks 6 (wet cans) and 8 (pickup opening guard) left out. #173 body not re-read; taken from the check.
15. Decided list omits D-244 (:358), D-313 (:314), D-440 (:237), D-441 (:238), D-301 and D-297 (:326, :330), D-225, D-241 and D-263. Holds.
16. The elevator protocol has no Pi-to-board heartbeat (PI_PROTOCOL.md:49-54 lists GO, STOP, RESET, STATUS, PING), so D-267's stop also needs a protocol change. Holds.
17. Stale read. Coordination is now `ac4ea60`; D-491 to D-497 and Q-145 to Q-150 came after the document's read. The second check's own line numbers (D-313 at :308, D-244 at :352) are also stale: :314 and :358 now. beer-delivery-runs.md:26-27 should be :28. Holds.

## Questions dropped or reduced

- Question 23: answered by D-313 and D-005.
- Question 24: answered by D-437 with D-333 and D-344, and Ron's #153 reply of 2026-12-21T03:35.
- DR6 and question 17: design notes. Question 14: Ron's statement under D-001. Question 11: record only (D-399 note).
