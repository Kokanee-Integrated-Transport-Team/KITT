# KITT trackside signals under CROR

**Status: DESIGN, MAJOR, waiting for the owner.** Task `T-cror-signals` (D-245, D-611). Nothing is printed,
wired, flashed or powered (D-215). This document replaces the draft in PR #129 (head `8e3769e`), which was
written for the hut Mega and PCA9685 boards; the turnout controller decisions since then (D-305, D-320, D-387,
D-395, D-397, D-408, D-412, D-413) change where aspects are chosen and shown, so sections 3 to 5 are new.

Parts:

1. The CROR signal rules in KITT's own words (done means 1).
2. The light configuration at every signal location (done means 2).
3. The aspect logic and its inputs (done means 3).
4. Where it runs (done means 4).
5. Installation on the test oval and the full layout; what is UNVERIFIED; owner questions.

## Sources and copyright

- **Authority:** Transport Canada, Canadian Rail Operating Rules, version of January 28, 2025 (Government of
  Canada catalogue T33-51/2025E-PDF), as the owner chose in D-614, which amends D-245.
  https://tc.canada.ca/en/rail-transportation/rules/2024-2025/canadian-rail-operating-rules. Part 1 was
  checked rule by rule against notes Ron XX wrote in KITT's own words from that PDF's text and page images
  (2026-12-23): rules 401 to 440, every pictured form, and the speed definitions. Two points stay open: the
  state of the yellow lamps in 425A, and the meaning of the base bar drawn under some forms (5.3).
- **Visual aid:** "CROR (Canadian Rail Operating Rules).gif" by Signalfanjack, Wikimedia Commons,
  licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0). The first reading of the light patterns
  came from it (both frames decoded; a lamp that differs between the frames is a flashing lamp); where it
  differs from the Transport Canada pictures (438, the green-top 408, the short-mast 412 and 413), Part 1
  follows Transport Canada. The chart itself is not copied into the repository.
- Nothing in this document copies Transport Canada text or a third-party chart; it gives rule numbers, names
  and its own descriptions.

## Part 1. The CROR 400-series signal rules

### 1.1 General rules (401 to 404)

| Rule | Subject | In KITT's words |
|---|---|---|
| 401 | Location | Where practicable a fixed signal (other than a switch) stands above or to the right of the track it governs; any other placing is announced by general bulletin order or special instructions. A block or interlocking signal may stand on the left without notice, as long as that does not put it to the right of another signalled track. |
| 401.1 | Limits | A block or interlocking indication applies up to the next signal or block end sign. A signal leading off the main track applies until the block end sign, or until the head end is through the controlled location onto the other track. A turnout speed holds until the last of the movement is past the turnout. |
| 401.2 | No advance signal | Where a signal governing entry into CTC has no advance signal, or a movement returns to CTC from a siding, the movement approaches prepared to stop until it sees that signal showing better than Stop. |
| 402 | Positioning | Heads are placed, where conditions allow, so each relates to the track it controls; bridges, cantilevers, dummy masts and similar structures are shown in company instructions. |
| 403 | Appearance | An aspect is made from lamp colour, position, flashing or a mix of these; arrows and plates can qualify it; lamps may be on either side of the mast, and number plates may mark the location. No flash rate is given. |
| 404 | Standard indications | The pictures for rules 405 to 440 are the standard aspects; any other aspect a railway needs is set in special instructions. |

### 1.2 Speeds the aspects use

The CROR definitions give: Limited up to 45 mph, Medium up to 30 mph, Diverging up to 25 mph, Slow up to
15 mph. Restricted has no figure: slow enough to stop within half the range of vision of equipment ahead and
short of a switch not properly lined, and never above Slow; the crew also watches for broken rails and stops at
one. Reduced speed (used by 430) is slow enough to stop within half the range of vision of equipment, with no
Slow cap. Turnout speed is up to 15 mph unless a signal or special instructions allow more. KITT does not use
mph: it maps each speed to its own speed step (section 3.8).

### 1.3 Aspects (405 to 440)

Notation: lamps are listed by head, top to bottom, with "/" between heads. R red, Y yellow, G green; "f"
before a colour means that lamp flashes. "DV" means the signal has a DV plate. Every aspect below is
the main three-head form (heads in line on one mast). The last column gives the other pictured forms: one-head,
two-head (in line, or "staggered" with the lower head offset to the other side of the mast), short-mast (dwarf),
and forms with a triangular "L" plate in place of a flashing green or yellow lamp (Limited). Checked against the
Transport Canada pictures (Sources).

"Through" in the meaning column means: past the signal and through the turnouts it governs.

| Rule | Name | Meaning | Three-head lights | Other forms pictured |
|---|---|---|---|---|
| 405 | Clear | Proceed. | G/R/R | one head G; two heads G/R; dwarf G/G |
| 406 | Clear to Limited | Proceed; approach the next signal at Limited speed. | Y/fG/R | three heads G/R/fG; two heads Y/fG; dwarf Y/fG; forms with a triangle plate and steady lamps |
| 407 | Clear to Medium | Proceed; approach the next signal at Medium speed. | Y/G/R | three heads G/R/G; two heads Y/G; dwarf Y/G |
| 408 | Clear to Diverging | Proceed; approach the next signal at Diverging speed. | Y/Y/R, DV | three heads G/R/fY, DV; two heads Y/Y or staggered Y/fY, DV; dwarf Y/Y, DV |
| 409 | Clear to Slow | Proceed; approach the next signal at Slow speed. | Y/Y/R | three heads G/R/fY; two heads Y/Y or staggered Y/fY; dwarf Y/Y |
| 410 | Clear to Restricting | Proceed; the next signal shows Restricting. | Y/R/fR | two heads Y/fR |
| 411 | Clear to Stop | Proceed, prepared to stop at the next signal. | Y/R/R | one head Y; two heads Y/R |
| 412 | Advance Clear to Limited | Proceed; approach the second signal ahead at Limited speed. | fY/fG/R | two heads fY/fG |
| 413 | Advance Clear to Medium | Proceed; approach the second signal ahead at Medium speed. | fY/G/R | two heads fY/G |
| 414 | Advance Clear to Slow | Proceed; approach the second signal ahead at Slow speed. | fY/Y/R | two heads fY/Y |
| 414A | Advance Clear to Diverging | Proceed; approach the second signal ahead at Diverging speed. | fY/Y/R, DV | two heads fY/Y, DV |
| 415 | Advance Clear to Stop | Proceed, prepared to stop at the second signal ahead. | fY/R/R | one head fY; two heads fY/R |
| 416 | Limited to Clear | Limited speed through. | R/fG/R | "L"-plate form R/G/R; dwarf fG/R; "L"-plate dwarf G/R |
| 417 | Limited to Limited | Limited speed through; approach the next signal at Limited speed. | R/fG/fG | |
| 418 | Limited to Medium | Limited speed through; approach the next signal at Medium speed. | R/fG/G | |
| 419 | Limited to Slow | Limited speed through; approach the next signal at Slow speed. | R/fG/fY | dwarf fG/fY |
| 419A | Limited to Diverging | Limited speed through; approach the next signal at Diverging speed. | R/fG/fY, DV | dwarf fG/fY, DV |
| 420 | Limited to Restricting | Limited speed through; the next signal shows Restricting. | R/fY/fR | two heads fG/fR; dwarf fY/fR; triangle-plate forms R/Y/fR and dwarf Y/fR |
| 421 | Limited to Stop | Limited speed through, prepared to stop at the next signal. | R/fY/R | dwarf fY/R; triangle-plate forms R/Y/R and dwarf Y/R |
| 422 | Medium to Clear | Medium speed through. | R/G/R | dwarf G/R |
| 423 | Medium to Limited | Medium speed through; approach the next signal at Limited speed. | R/G/fG | dwarf G/fG |
| 424 | Medium to Medium | Medium speed through; approach the next signal at Medium speed. | R/G/G | |
| 425 | Medium to Slow | Medium speed through; approach the next signal at Slow speed. | R/G/fY | dwarf G/fY |
| 425A | Medium to Diverging | Medium speed through; approach the next signal at Diverging speed. | R/G/fY, DV (yellow flashing UNCLEAR in the Transport Canada picture; flashing on the chart and in 425) | dwarf G/fY, DV |
| 426 | Medium to Restricting | Medium speed through; the next signal shows Restricting. | R/Y/fR | two heads G/fR; dwarf Y/fR |
| 427 | Medium to Stop | Medium speed through, prepared to stop at the next signal. | R/Y/R | dwarf Y/R |
| 428 | Diverging to Clear | Diverging speed through. | R/R/G, DV | two heads R/G (in line or staggered), DV; dwarf R/G, DV; one-lamp dwarf G, DV |
| 429 | Diverging to Stop | Diverging speed through, prepared to stop at the next signal. | R/R/fY, DV | two heads R/fY, DV; dwarf R/fY, DV; one-lamp dwarfs fY with DV, and Y with A and DV |
| 430 | Diverging | Proceed at Reduced speed, not above Diverging speed, through. | R/R/Y, DV | two heads R/Y, DV; dwarf R/Y, DV; one-lamp dwarf Y, DV |
| 431 | Slow to Clear | Slow speed through. | R/R/G | two heads R/G (in line or staggered); dwarf R/G; one-lamp dwarf G |
| 432 | Slow to Limited | Slow speed through; approach the next signal at Limited speed. | R/fY/fG | |
| 432A | Diverging to Limited | Diverging speed through; approach the next signal at Limited speed. | R/fY/fG, DV | |
| 433 | Slow to Medium | Slow speed through; approach the next signal at Medium speed. | R/fY/G | |
| 433A | Diverging to Medium | Diverging speed through; approach the next signal at Medium speed. | R/fY/G, DV | |
| 434 | Slow to Slow | Slow speed through; approach the next signal at Slow speed. | R/fY/fY | |
| 434A | Diverging to Diverging | Diverging speed through; approach the next signal at Diverging speed. | R/fY/fY, DV | |
| 435 | Slow to Stop | Slow speed through, prepared to stop at the next signal. | R/R/fY | two heads R/fY; dwarf R/fY; one-lamp dwarfs fY, and steady Y with an A plate |
| 436 | Restricting | Proceed at Restricted speed. | R/R/Y | one head R with an R plate; two heads R/Y, or staggered R/R with an R plate; dwarf R/Y; one-lamp dwarf Y |
| 437 | Stop and Proceed | Stop, then proceed at Restricted speed. | (none) | one head R without an A plate; two heads R/R, staggered |
| 438 | Take or Leave Siding or Other Track | The indication is set by special instructions for each place it is used. | R/R/fR | two heads R/fR; dwarf R/fR; one-lamp dwarf fR |
| 439 | Stop | Stop. An optional clause, which a railway may adopt, has a movement without other authority stop at least 300 ft short of the signal, with exceptions. | R/R/R | one head R with an A plate; two heads R/R, in line; dwarf R/R; one-lamp dwarf R |
| 440 | Direction Indicator | A flashing arrow, fitted with block signals: the next controlled location's route has a permissive signal and is lined and secured toward the side the arrow points. | (a lit arrow of dots, not a colour-light aspect) | |

Two readings that matter for the design:

- The **Diverging** family (408, 414A, 419A, 425A, 428, 429, 430, 432A, 433A, 434A) uses the same lamps as a
  non-DV aspect (409, 414, 419, 425, 431, 435, 436, 432, 433, 434) and differs only by the DV plate (408 and 409
  match form for form). A signal shows one family or the other, by whether it has the plate.
- **437 Stop and Proceed** shows only red lamps, like 439 Stop. The pictures tell them apart by plate and head
  arrangement: 439's one-head form has an A plate and its multi-head forms are in line; 437 has no plate and its
  two-head form is staggered. KITT's signals have their three heads in line, so all-red on them is always 439.

## Part 2. The light configuration at every signal location

### 2.1 One configuration for every location

Every KITT signal location gets the same mast:

| Item | What | Count |
|---|---|---|
| Heads | three colour-light heads, one above the other on one high mast | 3 |
| Lamps | a red, a yellow and a green lamp in every head; each lamp can be dark, steady or flashing | 9 |
| Arrangement | heads in line on one side of the mast, so all-red reads 439 (absolute), never 437 (section 3.7); no A plate is needed on a multi-head signal | |
| DV lamp | optional: a lit "DV" marker, dark unless a Diverging aspect is shown (owner question Q2) | 0 or 1 |

**LED count per location: 9** (10 with the DV lamp). No dwarf signals and no one-head or two-head masts: one
mast type keeps the printed parts, the wiring and the node firmware the same everywhere.

Why three heads of three lamps: every three-head aspect in Part 1 lights exactly one lamp in each head, and
across all of them each head uses all three colours (top head: R, Y, G; middle: R, Y, G; bottom: R, Y, G), with
flashing on any lamp. So the nine lamps can show every colour-light aspect from 405 to 439. What they cannot
show is set by plates, not lamps:

- the **Diverging** family needs the DV marker (the optional tenth lamp, or a fixed DV plate on a location that
  only ever shows that family);
- **437 Stop and Proceed** needs a permissive signal (no A plate, or staggered heads); KITT's heads are in line,
  because it has no permissive signals (section 3.7);
- **440** is an arrow indicator, not a colour light; KITT does not use it (section 3.7).

With the optional DV lamp the configuration shows every colour-light aspect of Part 1 at every location, which is
D-245's wording. Without it, it shows every aspect except the Diverging family, and every aspect the logic in
Part 3 uses (the task packet's done-means 2). Which reading applies is owner question Q2.

### 2.2 Lamp rules for the node

These rules belong to whatever drives the lamps (the turnout controller, D-305, D-320). The lamp driver itself
(item K, KQ-1) waits for the D-525 report, so drivers, pins and currents are left open here.

1. **One lamp per head.** Each aspect lights exactly one lamp in each of the three heads. Two lamps in one head
   are never lit together.
2. **Dark is Stop.** The lamp wiring must be dark when undriven (D-397 addition 2: driver off = dark, lamp rail
   cut by the keep-alive). A dark head is read as Stop. This holds only once the TBD62083 input pull-downs are
   confirmed from the datasheet (D-585 PQ-121) and a keep-alive switch able to switch the lamp rail is chosen (the 2N7000 on the
   order list cannot, physical audit PA-3): both open (5.3).
3. **Power-up:** every lamp dark, then 439 (R/R/R) on every head until a fresh aspect arrives (D-320).
4. **Flashing:** a flashing lamp is on and off in equal halves. The CROR states no flash rate (rules 401 to 440
   were read for it); the chart's frames give about 0.45 Hz. Proposed: 1 s on, 1 s off, all flashing lamps on one
   node in step (owner question Q3).
5. **Failed lamp:** a burnt-out LED cannot be sensed by the planned drivers (UNVERIFIED until item K is chosen).
   A head that should be lit but is dark reads as Stop to a person; the design does not rely on sensing it.

### 2.3 Locations per turnout

A turnout has three legs (`trunk`, `straight`, `diverging` in `kitt/layouts/oval-4x8/block_signals.toml`), and a
train can approach the points from each, so a turnout has up to three signal locations:

| Signal | Stands | Faces trains | Governs |
|---|---|---|---|
| `<turnout>F` | on the trunk side, before the points | coming from the trunk (facing move) | the route through the points onto the straight or the diverging leg |
| `<turnout>M` | on the straight leg, before the clearance point | coming off the straight leg toward the points (trailing move) | the move through the points onto the trunk |
| `<turnout>S` | on the diverging leg, before the clearance point | coming off the diverging leg toward the points (trailing move) | the move through the points onto the trunk |

Names follow PR #129 (`T2F`, `T2M`, `T2S`). The block lights of `docs/block-lights.md` are status lights for
people and are not signals (owner, M-14, D-244).

### 2.4 Counts

| | Locations | LEDs (9 per location) | LEDs with the DV lamp (10) |
|---|---|---|---|
| Per turnout | 3 | 27 | 30 |
| Test oval, T1 to T4 | 12 | 108 | 120 |
| Full layout, 14 turnouts at most (D-554) | 42 at most | 378 at most | 420 at most |

The full-layout count is an upper bound: where two turnouts of an interlocked pair face each other with no room
for a train between them, the signals between them are not needed (section 5.2).

**This is more than the owner's sizing figure** (D-396: 4 three-lamp heads, 12 lamps, per turnout). The
difference comes from D-245, which asks that each location can show every aspect: the D-396 heads (a two-head
facing signal and one head on each trailing leg) cannot show, of the aspects the logic uses: 434 on the facing
signal, 409 on the main-leg signal, and any proceed aspect at all on the siding-leg signal (431, 434, 435 and
438 all need two heads), so no move off a siding could ever be signalled. The choice, and its effect on item K's
channel count, is owner question Q1 and goes to the D-525 report.

## Part 3. The aspect logic

### 3.1 Principle

Every signal shows **439 Stop** unless every proceed need below is known, fresh and met for the move it governs.
Stale, missing, unknown, unrecognised or future-dated input counts as not met: unknown occupancy is occupied and
unknown IR is fouled (D-001), an unknown district is dead (D-412, D-589), an unknown point position is not lined
(D-249, D-395). A signal never shows a proceed aspect on a guess.

KITT's signals tell people what the interlocking has decided. Trains are moved by the same authority (EX-RAIL on
the CSB1) from the same inputs; no move waits for a lamp to change. So a late or lost aspect packet can make a
signal more restrictive than the interlocking, and the node's own checks (Part 4.3) make sure it is never less
restrictive for longer than the freshness window.

Runs through turnouts stay supervised until a Pi-independent source of "lined" exists (D-587 PQ-103). During the
two named test-oval exceptions (the supervised drive, D-317, and the supervised lap's main loop, D-315) lined
confirmation or occupancy is replaced by the operator's typed checks, not by sensors, so by this logic every
signal on the route shows 439 while the train moves lawfully past it. Whether the signals should show something
else then is owner question Q7.

### 3.2 Inputs, for each signal and route

| # | Input | Meets the need when | Source (first build) |
|---|---|---|---|
| 1 | Route requested | a move over this signal is wanted and set up | EX-RAIL's route or automation |
| 2 | Turnouts lined | every turnout from this signal to the next is sensed at the position the route needs: both point contacts agree, fresh (D-249, D-395, JQ-4) | node CAN report, set in EX-RAIL as a lined latch by the Pi with the D-400 expiry (D-587) |
| 3 | IR foul check | every turnout on the route reads CLEAR, fresh; unknown is fouled | node |
| 4 | Route locked | no turnout on the route can be thrown while the route is set (3.5) | EX-RAIL reservation; node refuses throws (Part 4.3) |
| 5 | Blocks clear | every block from this signal to the next is known clear by a fresh, commissioned detector; a block with a turnout that is not lined, a dead frog or a silent node counts occupied (D-567 JQ-5) | BD20 on the node, CAN, expiring "block clear" latch set by the Pi (D-587 PQ-115) |
| 6 | Districts live | every district the route runs through has valid decoded DCC packets, fresh (D-412, D-589 PQ-116) | node |
| 7 | Reserved | the route's blocks, and the overlap past the next signal (the next turnout's points and foul zone), are reserved for this move and direction | EX-RAIL `RESERVE` |
| 8 | No conflict | no conflicting or opposing signal into the same blocks is off Stop | EX-RAIL |
| 9 | Next signal | the aspect the next signal shows: the more restrictive of what EX-RAIL set for it and what its node last reported shown | EX-RAIL, node report on CAN |
| 10 | Special instruction | for 438 only: the beer special instruction for this signal is met (3.6) | beer run logic |

Route speed comes with the route: **normal** when every turnout on it is straight, **Slow** when any is diverging.
A normal-speed request over a diverging turnout is refused (439).

### 3.3 Choosing the aspect

With needs 1 to 8 met, the aspect comes from the route speed and the next signal:

| Next signal shows | Normal route | Slow route |
|---|---|---|
| 405, 409 or 411 (passed at normal speed) | 405 Clear | 431 Slow to Clear |
| 431, 434 or 435 (passed at Slow speed) | 409 Clear to Slow | 434 Slow to Slow |
| anything else: 439, 438, 436, dark, unknown, stale, no next signal (a dead end) | 411 Clear to Stop | 435 Slow to Stop |

- The next signal's aspect is the more restrictive of what EX-RAIL set for it and what its controller reports
  shown (input 9); either one missing or stale counts as Stop.
- 438 replaces only 431 or 435 from the table, and only when need 10 is met as well (3.6).
- The table never produces 436, 437 or any aspect KITT does not use.

The reference implementation is `services/pi_services/cror_aspects.py` (`choose`), with tests for every row and for
every missing, stale, unknown, contradictory and future-dated input.

### 3.4 Freshness

| Input | Oldest acceptable (proposed) | Basis |
|---|---|---|
| Lined, IR, route lock | 2.5 s | 2.5 x a 1 s report period; a proposal for the D-400 latch expiry, which D-400 requires but does not set |
| Block occupancy | 2.0 s, measured from the detector's reading | stricter than KITT LINK's 10 s |
| District live | 1.0 s | D-589: valid packets, not edges |
| Reservation, conflicts, next signal, 438 authority | 2.5 s | |
| A reading time in the future | more than 0.5 s ahead is a clock fault | |

These are proposals, to be set against the P5-34 stopping-distance check and the bench measurements in Part 4.4.

### 3.5 Route locking and approach locking

This replaces PR #129 section 4 and PR #121 section 6, which put the lock in the hut.

- **The lock is held by EX-RAIL** (D-228): a route's blocks are reserved, and EX-RAIL never throws a turnout in a
  reserved route. The node has no lock command of its own.
- **The node's own lock** (TI, D-548): the node refuses every throw, from EX-RAIL or from a hand throw at the Pi's
  screen, while any signal over its points shows anything but 439, and while its IR reads fouled or unknown.
- **Approach locking.** When a cleared signal is taken back to 439 with a train possibly approaching, the route
  stays reserved in EX-RAIL until one of: the train is known past (the block beyond goes occupied and the blocks
  over the points then read clear); the approach block was known clear when the signal was taken back and stayed
  clear; or the approach time has run (proposed 30 s, PR #121 Q11). On the node, the same approach time runs after
  any proceed aspect over its points drops to 439: throws stay refused until it ends. Unknown never releases a lock.
- **Pi offline:** the lined and block-clear latches expire (D-400, D-587), so every signal goes to 439 and nothing
  runs. Proposed: reservations already held stay held until a person releases them (owner question Q8).

### 3.6 Beer special instructions (rule 438)

Rule 438's indication is set by special instructions at each place it is used. KITT's are:

- **SI-1, Take Siding.** On the signal leading into a loading or unloading siding (D-506, D-522 L4), 438 replaces
  435 when the beer run is in progress for this train, needs 1 to 8 hold for the route into the siding, the siding
  is known clear, and for the loading siding the elevator reports BOTTOM (D-265, D-510) and its track cut-out has
  power (D-506). Indication: enter at Restricted speed (the creep speed, D-517 DR6) and stop at the spot.
- **SI-2, held while loading or unloading.** The signal leading out of the siding shows 439 from the moment the train
  is spotted until loading or unloading is complete: for loading, the can is confirmed on the car; for unloading,
  the release sensor and the TAKEN entry (D-511, D-574, D-583).
- **SI-3, Leave Siding.** Then 438 replaces 431 or 435 on that signal for the beer train only, with needs 1 to 8
  met for the move back to the main. Indication: leave at Restricted speed to the next signal.

A facing signal shows 438 only when its points are reverse (Part 4.3), so each beer siding must leave its
turnout by the diverging leg. The spots are named parameters (D-517 DR1). On the test oval they are not chosen; the south straight is barred
while its shorts are unfixed (D-323). On the full layout the sidings are on the room side of the east leg (D-549).

### 3.7 Rules covered and not used

Every 400-series rule is covered once (D-245): Part 1 summarises it, Part 2 shows it can be displayed, and this
table says how the logic uses it.

| Rules | Use in KITT | Why |
|---|---|---|
| 405, 409, 411, 431, 434, 435 | Used: chosen by the table in 3.3 | KITT has two running speeds through a turnout: normal (straight) and Slow (diverging) |
| 438 | Used: beer special instructions (3.6) | M-14, D-244 |
| 439 | Used: the default | |
| 406, 407, 412, 413, 416 to 427, 432, 433 | Not used | Limited and Medium speeds need turnouts or routes faster than Slow and slower than normal; KITT has none |
| 408, 414A, 419A, 425A, 428, 429, 430, 432A, 433A, 434A | Not used unless the owner picks the Diverging family for diverging routes (Q2) | the same lamps as the Slow aspects plus the DV marker |
| 410 | Not used | it warns of 436 ahead; KITT never shows 436 automatically, so 411 is shown instead (more restrictive) |
| 414, 415 | Not used | "Advance" aspects warn two signals ahead where signals are closer than the stopping distance; KITT's stopping distances are short (to confirm in the P5-34 check) |
| 436 | Not used automatically | nothing automatic enters an occupied block (D-001); the developer exception X13 is not built. When X13 is built, its design decides whether a signal shows 436 for that hand-driven move |
| 437 | Not used | KITT has no permissive signals: every signal is absolute (heads in line), because a train may never pass a red without the interlocking's proceed (D-001) |
| 440 | Not used | 440 needs a permissive signal on the route at the next controlled location; KITT has none |

### 3.8 Speeds in KITT

KITT does not run in mph. Each CROR speed maps to a speed step, set on the bench within the existing caps (M-01,
D-256, D-309: step 24 on the test track):

| CROR speed | KITT meaning | Step |
|---|---|---|
| Normal (the aspect says Clear or proceed) | the run's normal step | the run's bench value |
| Slow | through a diverging turnout and to the next signal | a lower bench value (owner question Q4) |
| Restricted | creep, able to stop short of anything seen | the creep speed of D-517 DR6 |

As rule 401.1 has it, a Slow move through a diverging turnout keeps Slow until the last of the train is past
the turnout: KITT keeps the Slow step until the train's tail is known clear of the points (the blocks over
them read clear), not when the head passes the next signal.

## Part 4. Where it runs

### 4.1 Decision path (D-320, D-228)

1. **EX-RAIL on the CSB1 chooses every aspect** from inputs 1 to 10, with the table in 3.3. It is the only place a
   proceed aspect can come from. The Python module is the reference model: the tests prove the table, and a later
   PR generates the EX-RAIL code from the layout. Neither the Pi nor KITT LINK sends aspects.
2. **The aspect travels to the turnout controller as a DCC signal packet** on the controller's own district bus
   (D-412): an extended accessory packet, `ASPECT(address, code)` in EX-RAIL. A dead district therefore delivers no
   proceed aspect.
3. **The turnout controller shows it,** after its own checks (4.3). It can lower an aspect to 439; it never raises
   one.
4. **The controller reports on CAN** what each signal really shows, back to the Pi and from there to the
   next-signal input of the signals behind it (input 9).

Q-033 is decided for this (turnout controllers, D-330). Q-044 (CAN or RS-485 for the huts) does not change it: the
aspects travel on the track bus, and CAN only reports.

### 4.2 One address per signal location, one code per aspect

DCC-EX sends extended accessory aspects 0 to 31 only (5 bits; `DCC.cpp` in 5.6.6), and EX-RAIL's `ASPECT()` keeps
only the low 5 bits of a larger value without warning, so the code table must stay within 0 to 31. NMRA S-9.2.1
makes 0 the absolute stop aspect. Sending one address per head would take three packets per signal; one address per
**location**, with one code for the whole three-head aspect, takes one.

| Code | Aspect |
|---|---|
| 0 | 439 Stop |
| 1 to 29 | the other 29 aspects without a DV plate, in rule order (405 = 1 ... 438 = 29); table in `cror_aspects.CODES` |
| 30, 31 | not assigned: the node shows 439 |

- Any code the node does not know is shown as 439.
- The DV marker, if fitted (Q2), is a second address at the same location: 0 dark, 1 lit; dark unless the location's
  aspect is in the Diverging family.
- **Address plan:** one table for turnouts and signals together, with the signal range apart from the turnout range,
  because DCC-EX's basic address N and extended address N reach the same decoder address (N + 3). Avoid 2041 to 2044.
  The plan itself is P5-128, open.
- **Firmware:** `ASPECT()` and `<A>` arrived in DCC-EX 5.2.34, and 5.2.35 made extended accessory addresses
  follow RCN-213; KITT needs 5.2.35 or later. The replacement CSB1's version is H3, open.
- With the DV marker (Q2) a location uses two addresses, so the full layout's refresh cycle doubles (about 2.6 s
  at most); the refresh period in 4.4 follows Q2.

### 4.3 What the turnout controller does

Lamps shown = EX-RAIL's aspect AND the controller's permit. The controller shows 439 on a signal, at once and
without the Pi, when any of these holds:

1. no fresh aspect for that signal within the window (4.4), and at power-up until the first one;
2. the district has no valid decoded DCC packets within its window (D-412, D-589);
3. the turnout's IR reads fouled or unknown (every signal at a turnout leads over its points);
4. the point position is not proven (moving, unknown, fault, D-413), or does not match the aspect: an F signal's
   normal aspects (405, 409, 411) need straight, its Slow aspects and 438 need diverging; an M signal needs straight;
   an S signal needs diverging;
5. the code is not in the table, or is an aspect KITT never chooses (Part 3.7), 436 included.

The keep-alive is to cut the lamp rail in hardware when the controller stops, so that a hung controller is dark,
and dark is Stop (D-397, D-585 PQ-121). That is conditional: the pull-down check and the keep-alive switch part
are open (2.2 rule 2, 5.3). The node's rules are written as a reference in `cror_aspects.node_shows` with tests;
the firmware is not written (the controller board is not final, D-408, and the lamp driver waits for KQ-1).

### 4.4 Refresh, window and track time (UNVERIFIED, bench check)

- DCC-EX sends each accessory packet as a short burst (by the source, four times on the CSB1's ESP32; KITT's notes
  say three) and never refreshes it. A burst is not a heartbeat: EX-RAIL must resend every signal's aspect in a loop
  (an `AUTOSTART` sequence that recomputes each aspect, sends it, waits, and repeats), and send at once on a change.
- Estimated track time: about 8 ms per extended packet, so about 31 ms per aspect burst. The test oval's 12
  locations take about 0.4 s per refresh cycle; the full layout's 42 at most take about 1.3 s.
- Proposed: refresh every 1 s on the test oval (2 s on the full layout), node window 2.5 refresh periods. A change
  is sent at once, downgrades first.
- To measure on the bench before any build (Part 5.4): packets per burst, the delay of a signal packet behind
  locomotive packets, the cycle time, and whether the window holds the P5-34 stopping distance.

## Part 5. Installation, open items and questions

### 5.1 Test oval

- 12 locations (`cror_layout.load`): T1F, T1M, T1S ... T4S. Clockwise on the mains a train meets T1F, T2M, T3F,
  T4M; counter-clockwise T2F, T1M, T4F, T3M.
- The turnouts are wired with their curve blocks (layout README): a train waiting at T1F stands in the west curve,
  which also holds T1's points. So the curve's detector cannot prove T1's points clear while the train waits; the
  IR beams and the point contacts do that, and the route into north main or the bypass needs only that block clear.
- Routes 11 to 14 set both turnouts of a straight together, so a facing signal's route always matches the trailing
  turnout at the far end.
- Nothing runs on the south straight while its shorts are unfixed (D-323): T3 and T4's signals stay at 439.

### 5.2 Full layout

- One location per turnout leg that joins a block; turnouts joined directly to each other (a crossover) get no
  signals between them, and the route through both is governed by the signal before the first.
- **D-581 cannot be met by gap placement alone with this design.** D-581 (b) places the district gaps so that no
  signal leads across a district boundary. With a signal on every turnout leg, the track between two turnouts is
  signalled in one direction by the first turnout's controller and in the other by the second's, so both
  controllers, and that track, must be in one district; across the layout that means one district. Any split
  into two or more districts leaves at least one signal whose route enters a district its controller cannot prove
  live (tested on the oval: every two-district split lists signals). Each such signal needs D-581's fallback (a): a
  second DCC-presence input on its controller, which D-581 says comes back as a new card, or the owner decides
  otherwise. This is the same on the test oval with the D-440 districts. `cror_layout.district_errors` lists the
  signals for a given block-to-district map. This affects the D-525 report's expansion notes (D-569) and goes to
  Ron as a finding (question Q9).
- A turnout leg with nothing connected gets no route, so its signal never clears onto undescribed track.
- Not yet covered, for the full layout: block signals between turnouts (D-305 puts "all block signals" on the
  turnout controllers; this design has signals only at turnouts), the three-turnout wye, and the D-554 wellness
  reversing section with its auto-reverser (signal direction and district proof across the polarity change). Owner
  question Q10.
- The beer sidings get SI-1 to SI-3 at their signals.

### 5.3 What is UNVERIFIED

1. Part 1 was checked against notes in KITT's own words from the Transport Canada PDF, not by this session
   reading the PDF itself (its site's browser check blocked this session). Open in those notes: whether the yellow
   lamps of 425A flash (the code assumes they do; KITT never uses 425A), and what the base bar drawn under some
   forms means.
2. (closed: the triangle plate is the "L" plate for Limited.)
3. (closed: the CROR gives no flash rate; Q3 sets KITT's.)
4. The DCC-EX burst count, packet track time and queue delay (4.4); measured on the bench only, after D-215.
5. That the replacement CSB1 runs DCC-EX 5.2.35 or later (H3).
6. That NmraDcc on the controller decodes the extended packets at the addresses chosen (read from source, not
   tested).
7. The lamp driver can switch 27 lamps per turnout within the controller's free pins (item K, D-525).
8. The TBD62083 input pull-downs (D-585 PQ-121, datasheet not yet read) and a keep-alive switch able to cut the
   lamp rail (the 2N7000 cannot, PA-3): until both are settled, "a hung controller is dark" is not established.
9. (closed: the Transport Canada pictures show 437's two-head form staggered and 439's in line.)

### 5.4 Waiting on the D-525 report or on hardware

- Lamp driver, pins and currents (item K, KQ-1).
- Controller board (D-408 not final).
- The address plan (P5-128) and the CSB1 firmware version (H3).
- Bench checks: packet bursts, track time, node window, lamp flashing, keep-alive lamp rail (PA-3).
- The EX-RAIL generator, once the address plan and H3 are settled.
- Printing and fitting the masts (the CAD on main under `hardware/3d/turnout-signal/` has the one-head and
  stacked heads; a three-head mast is a new print).

### 5.5 Questions for the owner

1. **Q1, lamps per location.** Three heads of three lamps at every location (27 per turnout, this design, so each
   location can show every aspect as D-245 asks), or the D-396 count (a two-head facing signal and one head on each
   trailing leg, 12 per turnout, which cannot show 434 on the facing signal, 409 on the main-leg signal, or any
   proceed aspect on the siding-leg signal). Advice: three heads everywhere. Effect: about 15 more lamp outputs per controller, which uses most of the 15 to 19 free pins;
   goes to the D-525 report with item K.
2. **Q2, Diverging family.** Use the Slow aspects for diverging routes (no DV marker, 9 lamps per location), or the
   Diverging aspects with a lit DV marker (10 lamps). Advice: Slow, no DV marker. This departs from D-245's
   wording ("can show every aspect"): without the marker the 10 Diverging aspects cannot be shown, and 437 cannot
   be shown on any KITT signal. Please confirm the reading "every aspect KITT uses", or choose the DV marker.
3. **Q3, flash rate.** 1 s on, 1 s off, all lamps on one controller in step, until the CROR rate is read.
4. **Q4, Slow step.** The speed step for Slow, set on the bench below the normal step.
5. **Q5, approach time.** 30 s after a cleared signal drops, before its route may be released by time alone.
6. **Q6, until commissioned.** Every input is unknown until the sensors are commissioned, so every signal shows 439.
   Laps stay refused anyway (D-302, D-323). Confirm that the lamps may be fitted and show 439 before then, once
   D-215 is met and with the owner's yes in that session for the power-on.
7. **Q7, supervised moves.** During the supervised drive (D-317) and the supervised lap (D-315) every signal on the
   route shows 439. Keep that, or show something else (for example dark) while a supervised move is under way.
8. **Q8, Pi offline.** Reservations held when the Pi goes offline stay held until a person releases them.
9. **Q9, D-581.** With signals on every turnout leg, D-581 (b) cannot be met on a layout with more than one
   district (5.2). Accept fallback (a) (a second DCC-presence input on the controllers that need it, a new card),
   or another answer.
10. **Q10, full-layout signals.** Block signals between turnouts, the wye and the reversing section: design them
    with the full-layout track plan.
