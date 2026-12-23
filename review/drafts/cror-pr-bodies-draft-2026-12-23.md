# Draft PR bodies for #263, #264, #265 (not posted; owner sees first, D-608)

Written by session local_d5a133e9 (KITT T-cror-signals), 11:36 UTC 2026-12-23, after Ron XXII's re-check d6d74c7.
Heads: #263 43b769e, #264 08d7c38, #265 88d5da1. Titles unchanged here; #265's SAFETY retitle is Ron XXI's after
the owner sees the text.

---

## #263 body

**MAJOR, owner approval needed.** Task T-cror-signals (D-245, D-611, D-614, D-626, D-635, D-639, D-648, D-649, D-651 to D-653, D-655, D-656, D-662). Design only: nothing printed, wired, flashed or powered (D-215).

Replaces draft #129 (head `8e3769e`), which was written for the hut Mega and its PCA9685 boards. Closing #129 is Ron's, after the owner sees the closing note (D-608).

Companion PRs: #264 (SAFETY, `cror_aspects.py`, the reference model of the aspect logic) and #265 (SAFETY, `cror_layout.py`, signal locations and routes). File references in the doc resolve once all three are merged.

`docs/cror-signals.md`:

1. **The CROR 400-series rules in KITT's own words**, from the CROR version of January 28, 2025 (catalogue T33-51/2025E-PDF, D-614): rule numbers, names, short meanings and the lamps of every pictured form for rules 401 to 440, covered once, plus rule 27 for dark signals and the speed definitions (Limited 45, Medium 30, Diverging 25, Slow 15 mph). Checked against Ron XX's notes from the PDF and reviewed against the text by Ron XXI. The first reading came from the CC BY 4.0 Wikimedia chart (Signalfanjack); where it differs (438, the green-top 408, the short-mast 412 and 413), the doc follows Transport Canada. Nothing from Transport Canada or the chart is copied. Still open: whether 425A's yellow lamps flash (KITT never uses 425A). This session did not read the PDF itself.
2. **One light configuration for every signal location:** three heads of red, yellow and green in line on one mast, 9 lamps, three locations per turnout, 27 lamps per turnout. Against D-396's 12: the D-396 count, laid out with CROR forms, shows every aspect the logic uses except 434 (shown as 435) and 409 at the main-leg signal (shown as 411), and a main-leg signal's Slow route (none on the oval) is never signalled. Q1 sets out both, with the pin and driver costs.
3. **The aspect logic:** 439 unless every input is known, fresh and met; the aspect from route speed and the next signal; route and approach locking in EX-RAIL and on the turnout controller, with the stated gap for turnouts another controller leads over (Q11); beer special instructions under rule 438; how each rule is used or why not.
4. **Trains and hand drivers obey the signals (D-626, D-635, section 3.9):** one speed rule for automatic moves and the hand-drive cap: the lowest of the first signal ahead not yet passed (439: stop at a sensed stop point where one exists, else on entry; Slow aspects: Slow; 438: creep to the stop-spot beam; Clear family: normal) and any Slow kept until a passed signal's points clear. A signal counts as passed only on a fresh IR foul, after the train can have covered the distance to the beam since it last started, with the block beyond going occupied in bounded time (at a trailing signal, the route's first block going occupied); until then the train creeps, and anything else is a stop and an alert. A train past a 438 keeps creep to the spot or past the next signal. Margins cover every reduction (reaction plus slowing distance, bench values). Direction from RFID read order; a newly placed loco is confirmed by a person and still runs under both signals' cap until its first RFID pair. Stop beams are supervised. While the signals are lit, hand driving is only from the Pi's Throttle, whose drive process refuses a speed above the cap (D-635), and it starts the generated sequence for its route, never a serial RESERVE or FREE. Open and UNVERIFIED: the bench values, beam places, how the Pi learns EX-RAIL's decision, a stopped Pi during a hand drive (Q15), keeping other throttles out (Q13).
5. **Beer zone barrier arms (section 3.10):** what D-639, D-648, D-649 and D-651 to D-657 change: the zone-entrance route shows only 439 or 438 (Q16, card Q-232, asks whether per route or per signal), need 11 (arm proven up by a fresh zone frame and the dead section fed for this train, necessary but never sufficient; servo-only arms stay put on any loss, D-662), arm signals with no turnout (a later round, with the redrawn arm design note), and hand-driven beer runs (D-648).
6. **Where it runs (D-320):** EX-RAIL on the CSB1 chooses each aspect and sends one extended accessory packet per location, codes 0 to 29 (0 = Stop), within DCC-EX's 0 to 31 (5.2.35 or later, H3). The turnout controller only lowers an aspect to 439, on its own checks, including whether the aspect's speed fits the location (Q12).
7. **Installation notes, what is UNVERIFIED, what waits on the D-525 report, and owner questions Q1 to Q16** (Q14 decided by D-635), each tagged SAFETY or MAJOR where it applies, each with "Wait for stakeholder report".

Findings for the owner:
- **Q9 (SAFETY):** with a signal on every turnout leg, D-581 (b) cannot be met by gap placement alone on any layout with two or more districts; on the oval all four facing signals lead into a booster district. Options: a second DCC-presence input per controller (UNVERIFIED, a new card), or EX-RAIL using D-440's CSB1-side district detectors.
- **Q7 (SAFETY):** under D-626 the supervised drive (D-317) and supervised lap (D-315) would have to stop at every signal, which all show 439 during those moves; the conflict needs an owner answer.
- **Q10 (MAJOR):** block signals between turnouts cannot go on the turnout Megas' plain pins, which conflicts with D-305 as worded.

Reviewed: an adversarial workflow in the authoring session, then Ron XXI's adversarial review and re-check (review/cror-263-265-review-2026-12-23.md on the coordination branch). The findings of both are answered in this head, subject to the lead Ron's check of this round.

Generated with [Claude Code](https://claude.com/claude-code)

---

## #264 body

**SAFETY** (own PR under D-235). Task T-cror-signals (D-245, D-611, D-614, D-626, D-635). A pure reference model: no I/O, no port and no command path, and nothing imports it yet. The live aspects come from EX-RAIL on the CSB1, and the turnout controller shows them (D-228, D-320). Under D-626 trains and hand drivers obey the signals, so the aspect chosen here is meant to gate movement; the gate and the hand-drive cap are designed in #263 3.9 (D-635) and are not built in this module. The design is `docs/cror-signals.md` Parts 3 and 4 in #263; the routes the model checks come from #265.

`services/pi_services/cror_aspects.py`:
- **Aspect table:** the 40 three-head aspects, first read from the CC BY 4.0 Wikimedia chart (Signalfanjack), then checked against the CROR version of January 28, 2025 (D-614). **438 is corrected to R/R/fR** (bottom lamp flashing), a used aspect. Still open: whether 425A's yellow flashes (never used by KITT). KITT uses eight aspects: 405, 409, 411, 431, 434, 435, 438 and 439. Lamps, names and DCC codes are pinned by tests.
- **`choose()`** (exact input types only; 438 only on a route that leaves the signal's own turnout by the diverging leg; a route into a beer zone shows only 439 or 438, D-649) returns 439 unless every need is fresh and met: route requested and reserved; every turnout lined as wanted, IR clear and route-locked; every block clear and every district live; no conflicting signal off; route speed matching the turnouts; at least one turnout and one block; no turnout listed twice. The next signal is the more restrictive of the aspect set and the aspect reported. 438 only in place of 431 or 435. Never 436 or 437. Malformed input gives 439 with a reason; age limits are capped at 10 s and the future tolerance at 1 s.
- **DCC code table:** 0 = 439, then 1 to 29 in rule order, within DCC-EX's 0 to 31.
- **`node_shows()`:** the turnout controller's own checks, which only lower an aspect to 439: a stale, unknown or unused code; Stop sent; a district not proven live; IR not clear; a normal-speed aspect over diverging points; and, from a per-location `NodeConfig` (exact types only) built from the layout's routes and checked by `config_problems()`, an aspect whose speed does not fit the location or the proven points, or 438 where no special instruction names the signal (and, at a facing signal, without its points diverging), or anything but 439 or 438 with its points set into a beer zone (D-649; a zone position only on a facing signal's diverging leg that a route uses). A configuration no KITT route can have, or one built from tuple or str subclasses, is refused.

Tests in `tests/unit/test_cror_aspects.py` (75, the default freshness values pinned, every input checked at its own limit, faults on first and later elements): every row of the table; every missing, stale, future, NaN, bool-typed, wrong-typed, str-subclass, duplicated, duck-typed, contradictory or malformed input, each with a reason; window edges for every input and the 10 s ceiling; the lamp, name and code tables pinned; the controller checks by location, bad configurations and 438 with unproven points; and a static check that the module imports only `__future__`, `math`, `dataclasses` and `typing` and names no I/O call.

Reviewed: Ron XXI's adversarial review and re-check (mutation runs included). The findings are answered in this head, subject to the lead Ron's check of this round.

`python -m unittest tests.unit.test_cror_aspects`: 75 tests OK locally (Windows). CI runs the full suite.

Generated with [Claude Code](https://claude.com/claude-code)

---

## #265 body

**SAFETY.** Task T-cror-signals (D-245, D-611, D-626). A pure module with no command path; nothing imports it yet. Under D-626 trains and hand drivers obey the signals, and these routes and the next-signal chain decide what the aspect logic checks before a move may pass a signal, so this PR is SAFETY and needs the owner's approval (D-605). The design is `docs/cror-signals.md` 2.3, 5.1 and 5.2 in #263; the aspect logic is in #264.

`services/pi_services/cror_layout.py` reads the `connections` of a layout's `block_signals.toml` (validated by `link_signals.parse_signals`) and works out:
- **Signal locations:** one per turnout leg that joins a block. F on the trunk, M on the straight leg, S on the diverging leg. A location with no route is dropped.
- **Routes:** turnouts and positions in order, blocks up to the next signal, the next signal, the overlap (the next signal's turnout and every turnout a train running past it could reach through direct joints, in its direction of travel) and the speed (Slow when any turnout on the route is diverging).
- **Crossovers and back-to-back turnouts:** no signal between them; the route runs through both.
- **Refused until designed (Q10):** a turnout met twice on one path, and any track that reverses a train's running direction (balloon, reversing loop, wye), found by `reversing()`.
- **`incomplete()`:** legs with nothing connected and turnouts with no signal.
- **`chain()`:** the signals a train meets.
- **`district_errors()`:** signals whose routes or overlap reach outside their controller's district (D-581), each line once.

On the test oval: 12 locations; clockwise T1F, T2M, T3F, T4M, counter-clockwise T2F, T1M, T4F, T3M. A test shows every two-district split of the oval lists at least one signal, which backs the D-581 finding in #263 (Q9).

`python -m unittest tests.unit.test_cror_layout`: 38 tests OK locally (Windows), including reversing shapes (balloons closed at every joint class, simple and compact wyes, a turnout joined to itself) and the oval checked under seeded renamings, a reversing part in a separate piece of track, a balloon through a block-to-block joint, mixed straight and diverging routes in both orders, a 25-turnout fan of directly joined turnouts, 300 blocks of plain track, a balloon with and without a turnout inside, a wye, a passing loop that is not refused, the overlap in the direction of travel, and district errors on a second turnout, an overlap turnout and an unknown block district.

Reviewed: Ron XXI's adversarial review and re-check (mutation runs included). The findings are answered in this head, subject to the lead Ron's check of this round.

Generated with [Claude Code](https://claude.com/claude-code)
